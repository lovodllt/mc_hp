package hp;
import net.minecraft.entity.*;
import net.minecraft.entity.mob.*;
import net.minecraft.entity.ai.goal.*;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.registry.Registries;
import net.minecraft.util.*;
import net.minecraft.util.math.*;
import net.minecraft.world.World;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.particle.DustParticleEffect;
import org.joml.Vector3f;
public class Beast extends PathAwareEntity{
 public Beast(EntityType<? extends PathAwareEntity> t,World w){super(t,w);setPersistent();}
 String key(){return Registries.ENTITY_TYPE.getId(getType()).getPath();}
 boolean broom(){return key().startsWith("broom_");}
 boolean mount(){return broom()||key().equals("hippogriff")||key().equals("thestral");}
 protected void initGoals(){
  if(broom())return;
  goalSelector.add(0,new SwimGoal(this));
  if(Magic.hostile.contains(key())){
   goalSelector.add(1,new MeleeAttackGoal(this,1.14,false));
   targetSelector.add(1,new ActiveTargetGoal<>(this,PlayerEntity.class,true));
  }
  goalSelector.add(4,new WanderAroundFarGoal(this,1));
  goalSelector.add(5,new LookAtEntityGoal(this,PlayerEntity.class,6));
  goalSelector.add(6,new LookAroundGoal(this));
 }
 public boolean isPushable(){return !broom()&&super.isPushable();}
 protected ActionResult interactMob(PlayerEntity player,Hand hand){
  if(!mount()||player.isSneaking())return super.interactMob(player,hand);
  if(!getWorld().isClient)player.startRiding(this);return ActionResult.SUCCESS;
 }
 public double getMountedHeightOffset(){return broom()?.54:1.54;}
 public LivingEntity getControllingPassenger(){return mount()&&getFirstPassenger() instanceof PlayerEntity p?p:super.getControllingPassenger();}
 protected void tickControlled(PlayerEntity p,Vec3d input){
  setYaw(p.getYaw());bodyYaw=getYaw();headYaw=getYaw();setPitch(p.getPitch()*.35f);
  fallDistance=0;
 }
 protected float getSaddledSpeed(PlayerEntity p){return broom()?.55f:.39f;}
 protected Vec3d getControlledMovementInput(PlayerEntity p,Vec3d input){
  return new Vec3d(p.sidewaysSpeed*.65,0,p.forwardSpeed);
 }
 public void travel(Vec3d in){
  if(mount()&&getControllingPassenger() instanceof PlayerEntity p){
   setNoGravity(true);
   if(isLogicalSideForUpdatingMovement()){
    Vec3d front=p.getRotationVector().multiply(p.forwardSpeed*getSaddledSpeed(p));
    Vec3d side=Vec3d.fromPolar(0,p.getYaw()-90).multiply(p.sidewaysSpeed*.22);
    setVelocity(getVelocity().lerp(front.add(side),.36));move(MovementType.SELF,getVelocity());fallDistance=0;
   }
   return;
  }
  if(mount())setNoGravity(false);
  super.travel(in);
 }
 public boolean handleFallDamage(float h,float m,net.minecraft.entity.damage.DamageSource d){return !mount()&&super.handleFallDamage(h,m,d);}
 public void tick(){
  super.tick();
  if(getWorld() instanceof ServerWorld w){
   if(getCommandTags().contains("mc_hp_temporary")&&!Wand.spirits.containsKey(this))discard();
   if(broom()&&!hasPassengers()&&age>10)discard();
   if(key().equals("astral_stag")&&age%10==0){
    for(Beast other:w.getEntitiesByClass(Beast.class,getBoundingBox().expand(8),m->m.key().equals("wraith"))){
     other.setVelocity(other.getPos().subtract(getPos()).normalize().multiply(.8).add(0,.15,0));other.velocityModified=true;other.setTarget(null);
    }
   }
   if(key().equals("dark_wizard")&&getTarget()!=null&&age%75==0&&canSee(getTarget())&&distanceTo(getTarget())<14){
    swingHand(Hand.MAIN_HAND);
    Wand.beam(w,getEyePos(),getTarget().getEyePos(),0xec447a,false);
    getTarget().damage(getDamageSources().indirectMagic(this,this),3);
   }
  }
 }
}