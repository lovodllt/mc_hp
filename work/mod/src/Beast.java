package hp;
import net.minecraft.entity.*;
import net.minecraft.entity.attribute.EntityAttributes;
import net.minecraft.item.Items;
import net.minecraft.entity.data.*;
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
 public Beast(EntityType<? extends PathAwareEntity> t,World w){super(t,w);if(!key().equals("ashwinder"))setPersistent();}
 String key(){return Registries.ENTITY_TYPE.getId(getType()).getPath();}
 boolean broom(){return key().startsWith("broom_");}
 boolean mount(){return broom()||key().equals("hippogriff")||key().equals("thestral");}
 static final TrackedData<Integer> DRAIN=DataTracker.registerData(Beast.class,TrackedDataHandlerRegistry.INTEGER);
 protected void initDataTracker(){super.initDataTracker();dataTracker.startTracking(DRAIN,0);}
 int drainAge,reaction;
 int duration(){return key().equals("ashwinder")?15:30;}
 public void handleStatus(byte status){
  if(status==90&&(key().equals("ashwinder")||key().equals("horklump")))reaction=duration();
  else super.handleStatus(status);
 }
 public boolean tryAttack(Entity target){
  if(key().equals("ashwinder")&&!getWorld().isClient)getWorld().sendEntityStatus(this,(byte)90);
  return super.tryAttack(target);
 }
 int victimId(){return dataTracker.get(DRAIN);}
 RecoverGear recovery;
 protected void initGoals(){
  if(broom()||key().equals("horklump"))return;
  goalSelector.add(0,new SwimGoal(this));
  if(RecoverGear.npc(key()))goalSelector.add(1,recovery=new RecoverGear(this));
  if(key().equals("wraith"))goalSelector.add(1,new Drain(this));
  if(Magic.hostile.contains(key())){
   goalSelector.add(2,new MeleeAttackGoal(this,1.14,false));
   targetSelector.add(1,new ActiveTargetGoal<>(this,PlayerEntity.class,true));
  }
  goalSelector.add(4,new WanderAroundFarGoal(this,1));
  goalSelector.add(5,new LookAtEntityGoal(this,PlayerEntity.class,6));
  goalSelector.add(6,new LookAroundGoal(this));
 }
 long refill;
 boolean attributesReady;
 public boolean isFireImmune(){return key().equals("ashwinder")||super.isFireImmune();}
 public boolean isPushable(){return !key().equals("horklump")&&!broom()&&super.isPushable();}
 protected ActionResult interactMob(PlayerEntity player,Hand hand){
  if(key().equals("horklump")&&player.getStackInHand(hand).isOf(Items.GLASS_BOTTLE)){
   if(!getWorld().isClient){
    if(refill>getWorld().getTime())Workshop.hint(player,"正在恢复");
    else{
     getWorld().sendEntityStatus(this,(byte)90);
     Brewing.exchange(player,hand,Workshop.item("horklump_juice"));refill=getWorld().getTime()+Rules.current.juiceTicks;
     playSound(net.minecraft.sound.SoundEvents.ITEM_BOTTLE_FILL,.8f,1.2f);
    }
   }
   return ActionResult.SUCCESS;
  }
  if(!mount()||player.isSneaking())return super.interactMob(player,hand);
  if(!getWorld().isClient)player.startRiding(this);return ActionResult.SUCCESS;
 }
 // The bottom of the seated player model sits ~10 model pixels above the feet.
 double seat(){return broom()?.744:key().equals("thestral")?1.93:1.86;}
 public double getMountedHeightOffset(){return seat()+.35-.62;}
 public LivingEntity getControllingPassenger(){return mount()&&getFirstPassenger() instanceof PlayerEntity p?p:super.getControllingPassenger();}
 int lift;
 boolean boosting,cruise,wasForward;
 int tapAge=-100;
 void controls(boolean forward,boolean brake,boolean blocked){
  if(blocked||!airborne||brake||lift<0||horizontalCollision){
   cruise=false;tapAge=-100;
  }else if(forward&&!wasForward){
   if(cruise){cruise=false;tapAge=-100;}
   else if(age-tapAge<=option(11)){cruise=true;tapAge=-100;}
   else tapAge=age;
  }
  wasForward=forward;
 }
 float glide,prevGlide;
 boolean airborne;
 float airMix,prevAirMix,tilt,prevTilt,bank,prevBank;
 float groundTime,prevGroundTime,wingTime,prevWingTime;
 double[] motion;
 double option(int index){
  if(motion!=null)return motion[index];
  var r=Rules.current;
  return switch(index){case 0->r.groundSpeed;case 1->r.flightSpeed;case 2->r.broomSpeed;case 3->r.verticalSpeed;case 4->r.turnDegrees;case 5->r.acceleration;case 6->r.sprintMultiplier;case 7->r.diveBonus;case 8->r.glideDrag;case 9->r.lookDeadZone;case 10->r.bankDegrees;default->r.cruiseTapTicks;};
 }
 protected void tickControlled(PlayerEntity p,Vec3d input){
  double speed=getVelocity().horizontalLength();
  float limit=(float)(option(4)/(airborne?1+speed*.95:1));
  float turn=MathHelper.clamp(MathHelper.wrapDegrees(p.getYaw()-getYaw()),-limit,limit);
  if(airborne&&!cruise&&p.forwardSpeed==0&&p.sidewaysSpeed==0&&speed>.12)turn=0;
  setYaw(getYaw()+turn);bodyYaw=getYaw();headYaw=getYaw();
  setNoGravity(true);fallDistance=0;
  setStepHeight(broom()?.6f:1);
  if(isLogicalSideForUpdatingMovement()){
   float roll=(float)(turn/limit*Math.min(1,speed*2.8)*option(10));
   bank+=.2f*((airborne?roll:0)-bank);
  }
 }
 protected float getSaddledSpeed(PlayerEntity p){return (float)option(airborne?(broom()?2:1):0);}
 protected Vec3d getControlledMovementInput(PlayerEntity p,Vec3d input){
  return new Vec3d(p.sidewaysSpeed,0,p.forwardSpeed);
 }
 public void travel(Vec3d in){
  if(mount()&&getControllingPassenger() instanceof PlayerEntity p){
   if(!isLogicalSideForUpdatingMovement())return;
   if(lift>0&&!airborne){airborne=true;setVelocity(getVelocity().x,.24,getVelocity().z);}
   Vec3d old=getVelocity();
   boolean braking=airborne&&p.forwardSpeed<0;
   double f=braking?0:cruise?1:MathHelper.clamp(p.forwardSpeed,-1,1),strafe=MathHelper.clamp(p.sidewaysSpeed,-1,1);
   double norm=Math.max(1,Math.hypot(f,strafe));
   double speed=getSaddledSpeed(p);
   // In the air, pitch feeds the flight path only under forward thrust. Preserve momentum in a dive.
   double pitch=0;
   if(airborne&&f>0&&lift==0){
    double angle=Math.max(0,Math.abs(p.getPitch())-option(9));
    pitch=Math.toRadians(Math.copySign(Math.min(72,angle*1.06),p.getPitch()));
   }
   double dive=Math.sin(pitch);
   if(airborne&&f>0){
    speed*=boosting?option(6):1;
    speed*=1+Math.max(0,dive)*option(7)+Math.min(0,dive)*.27;
    speed=Math.min(speed,1.2);
   }
   var forward=Vec3d.fromPolar(0,getYaw()).multiply(f*(f<0?.53:Math.cos(pitch)));
   var side=Vec3d.fromPolar(0,getYaw()-90).multiply(strafe*(airborne?.5:.72));
   var wanted=forward.add(side).multiply(speed/norm);
   double response=airborne?option(5):.38;
   if(wanted.lengthSquared()<.001)response=airborne?option(8):.5;
   if(braking)response=.31;
   var v=old.lerp(wanted,response);
   double climb=lift!=0?lift*option(3):-dive*speed*Math.max(0,f)/norm;
   if(airborne&&!braking&&lift==0&&f==0&&old.horizontalLength()>.21)climb=-old.horizontalLength()*.09;
   double y=airborne?MathHelper.lerp(lift!=0?.28:.17,old.y,climb):Math.max(-.9,old.y-.08);
   if(Math.abs(y)<.003)y=0;
   setVelocity(v.x,y,v.z);move(MovementType.SELF,getVelocity());
   if(verticalCollision&&y<0){cruise=false;airborne=false;setOnGround(true);}
   if(verticalCollision)setVelocity(getVelocity().multiply(1,0,1));
   fallDistance=0;return;
  }
  if(mount()){setNoGravity(false);airborne=false;lift=0;cruise=wasForward=boosting=false;tapAge=-100;}
  super.travel(in);
 }
 void pose(){
  double speed=Math.hypot(getX()-prevX,getZ()-prevZ);
  boolean controlled=getControllingPassenger() instanceof PlayerEntity;
  if(!isLogicalSideForUpdatingMovement()){
   airborne=controlled&&getWorld().isSpaceEmpty(this,getBoundingBox().offset(0,-.16,0));
   bank+=.18f*((airborne?MathHelper.clamp(-MathHelper.wrapDegrees(getYaw()-prevYaw)*1.6f,-19f,19f):0)-bank);
  }
  double dy=getY()-prevY;
  airMix=MathHelper.clamp(airMix+(airborne?.115f:-.14f),0,1);
  glide=MathHelper.clamp(glide+(airborne&&speed>.22&&dy<.025?.06f:-.12f),0,1);
  tilt+=.18f*((airborne?(float)MathHelper.clamp(-dy*58,-27,32):0)-tilt);
  groundTime+=Math.min(.16,speed*.53);
  wingTime+=(float)(.047+Math.max(0,dy)*.048-Math.min(.014,speed*.025));
 }
 boolean armed(){return RecoverGear.owns(this,getMainHandStack());}
 boolean hasLoadout;
 void issue(EquipmentSlot slot,net.minecraft.item.ItemStack stack){
  if(!getEquippedStack(slot).isEmpty())return;
  RecoverGear.bind(this,stack);
  equipStack(slot,stack);setEquipmentDropChance(slot,0);
 }
 void equipWizard(){
  if(recovery==null)return;
  if(!hasLoadout){
   hasLoadout=true;
   switch(key()){
    case "dark_wizard"->issue(EquipmentSlot.MAINHAND,new net.minecraft.item.ItemStack(Workshop.item("wand_hawthorn_dragon_none")));
    case "watch"->{
     issue(EquipmentSlot.MAINHAND,new net.minecraft.item.ItemStack(Workshop.item("wand_oak_phoenix_single")));
     issue(EquipmentSlot.OFFHAND,new net.minecraft.item.ItemStack(Workshop.item("brass_lantern")));
    }
    case "librarian"->issue(EquipmentSlot.OFFHAND,new net.minecraft.item.ItemStack(net.minecraft.item.Items.BOOK));
    case "apothecary"->issue(EquipmentSlot.OFFHAND,net.minecraft.potion.PotionUtil.setPotion(
      new net.minecraft.item.ItemStack(net.minecraft.item.Items.POTION),net.minecraft.potion.Potions.HEALING));
   }
  }
  // Adopt equipped wands from 0.6 saves without replacing an empty slot.
  RecoverGear.bind(this,getMainHandStack());RecoverGear.bind(this,getOffHandStack());
 }
 public void writeCustomDataToNbt(net.minecraft.nbt.NbtCompound n){
  super.writeCustomDataToNbt(n);
  if(refill!=0)n.putLong("mc_hp_refill",refill);
  if(hasLoadout)n.putBoolean("mc_hp_loadout",true);
  if(key().equals("watch"))n.putBoolean("mc_hp_brass",true);
  if(recovery!=null)recovery.write(n);
 }
 public void readCustomDataFromNbt(net.minecraft.nbt.NbtCompound n){
  super.readCustomDataFromNbt(n);refill=n.getLong("mc_hp_refill");hasLoadout=n.getBoolean("mc_hp_loadout");
  if(key().equals("watch")&&!n.getBoolean("mc_hp_brass")&&hasLoadout&&getOffHandStack().isOf(net.minecraft.item.Items.LANTERN))
   equipStack(EquipmentSlot.OFFHAND,new net.minecraft.item.ItemStack(Workshop.item("brass_lantern")));
  if(recovery!=null)recovery.read(n);
 }
 public boolean handleFallDamage(float h,float m,net.minecraft.entity.damage.DamageSource d){return !mount()&&super.handleFallDamage(h,m,d);}
 public void tick(){
  prevGlide=glide;prevAirMix=airMix;prevTilt=tilt;prevBank=bank;prevGroundTime=groundTime;prevWingTime=wingTime;
  if(!getWorld().isClient){
   equipWizard();
   if(!attributesReady&&key().equals("wraith")){
    boolean full=getHealth()>=getMaxHealth();
    getAttributeInstance(EntityAttributes.GENERIC_ATTACK_DAMAGE).setBaseValue(Rules.current.wraithMelee);
    getAttributeInstance(EntityAttributes.GENERIC_MAX_HEALTH).setBaseValue(Rules.current.wraithHealth);
    setHealth(full?getMaxHealth():Math.min(getHealth(),getMaxHealth()));
   }
   if(key().equals("ashwinder")){
    if(getWorld().getDifficulty()==net.minecraft.world.Difficulty.PEACEFUL){discard();return;}
    if(!attributesReady)getAttributeInstance(EntityAttributes.GENERIC_FOLLOW_RANGE).setBaseValue(Rules.current.snakeRange);
    if(getTarget()!=null&&distanceTo(getTarget())>Rules.current.snakeRange){setTarget(null);getNavigation().stop();}
   }
   attributesReady=true;
  }
  super.tick();
  if(reaction>0)reaction--;
  if(getWorld().isClient&&key().equals("wraith"))drainAge=victimId()==0?0:drainAge+1;
  if(mount()&&getWorld().isClient)pose();
  if(getWorld() instanceof ServerWorld w){
   if(getCommandTags().contains("mc_hp_temporary")&&!Wand.spirits.containsKey(this))discard();
   if(broom()&&!hasPassengers()&&age>10)discard();
   if(key().equals("astral_stag")&&Rules.current.spiritLight&&!Spells.lights.containsKey(this))Spells.lights.put(this,null);
   if(key().equals("astral_stag")&&age%10==0){
    for(Beast other:w.getEntitiesByClass(Beast.class,getBoundingBox().expand(8),m->m.key().equals("wraith"))){
     other.setVelocity(other.getPos().subtract(getPos()).normalize().multiply(.8).add(0,.15,0));other.velocityModified=true;other.setTarget(null);
    }
   }
   if(key().equals("dark_wizard")&&armed()&&!Wand.stunned(this)&&getTarget()!=null&&age%Rules.current.wizardInterval==0&&canSee(getTarget())&&distanceTo(getTarget())<14){
    swingHand(Hand.MAIN_HAND);
    Wand.beam(w,getEyePos(),getTarget().getEyePos(),0xec447a,false);
    getTarget().damage(getDamageSources().indirectMagic(this,this),3);
   }
  }
 }
}