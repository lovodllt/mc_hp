package hp;

import java.util.*;
import net.minecraft.entity.*;
import net.minecraft.entity.effect.*;
import net.minecraft.entity.mob.MobEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.*;

// One push resolves at its first contact. Test the swept body, not a radius around the target.
final class Knockback {
 private static final Map<LivingEntity,Knockback> active=new WeakHashMap<>();
 private final PlayerEntity caster;
 private final Vec3d direction;
 private final double power;
 private final boolean friendly;
 private Box previous;
 private int steps;
 private Knockback(LivingEntity e,PlayerEntity p,Vec3d direction,double power,boolean friendly){
  this.caster=p;this.direction=direction;this.power=power;this.friendly=friendly;
  previous=e.getBoundingBox();
 }
 static void begin(LivingEntity e,PlayerEntity p,Vec3d dir,double power,boolean friendly){
  active.put(e,new Knockback(e,p,dir,power,friendly));
 }
 static void tick(MinecraftServer server){
  active.entrySet().removeIf(pair->{
   var e=pair.getKey();
   return e.isRemoved()||e.getServer()!=server||!e.isAlive()||pair.getValue().step(e);
  });
 }
 private LivingEntity contact(LivingEntity e,Box from,Box to){
  Vec3d a=from.getCenter(),b=to.getCenter();
  if(b.subtract(a).dotProduct(direction)<1e-6)return null;
  LivingEntity first=null;double nearest=Double.POSITIVE_INFINITY;
  for(var v:e.getWorld().getEntitiesByClass(LivingEntity.class,from.union(to).expand(.001),
    v->v!=e&&!v.isConnectedThroughVehicle(e)&&Wand.hittable(caster,v,friendly)&&!v.isInvulnerable())){
   Box box=v.getBoundingBox();
   if(box.getCenter().subtract(a).dotProduct(direction)<=0)continue;
   var expanded=box.expand(from.getXLength()/2+.0001,from.getYLength()/2+.0001,from.getZLength()/2+.0001);
   var q=expanded.contains(a)?a:expanded.raycast(a,b).orElse(null);
   if(q==null)continue;
   double d=a.squaredDistanceTo(q);
   if(d<nearest){first=v;nearest=d;}
  }
  return first;
 }
 private boolean step(LivingEntity e){
  if(caster.isRemoved()||caster.getWorld()!=e.getWorld())return true;
  var r=Rules.current;steps++;
  var start=e.getBoundingBox();
  LivingEntity other=contact(e,previous,start);
  if(other==null&&!(e instanceof PlayerEntity)){
   // Entity.move clips against real block shapes, including partial blocks.
   e.move(MovementType.SELF,direction.multiply(r.pushDistance*power*(27-2*steps)/169));
   other=contact(e,start,e.getBoundingBox());
  }
  var now=e.getBoundingBox();
  boolean wall=e.horizontalCollision&&(steps>1||!(e instanceof PlayerEntity)||!now.equals(previous));
  previous=now;
  if(other==null&&!wall)return steps>=13;
  double amount=power*(other==null?r.wallDamage:r.collisionDamage);
  crash(e,amount);
  if(other!=null)crash(other,amount);
  e.playSound(Magic.sounds[11],(float)r.spellVolume,other==null?.73f:1.08f);
  return true;
 }
 private void crash(LivingEntity e,double amount){
  var w=(ServerWorld)e.getWorld();
  if(amount>0){
   // The impact is a second hit even during the initial spell's hurt cooldown.
   int saved=e.timeUntilRegen;
   e.timeUntilRegen=0;
   try{
    boolean ally=friendly&&e instanceof PlayerEntity p&&!caster.shouldDamagePlayer(p);
    e.damage(ally?w.getDamageSources().magic():w.getDamageSources().indirectMagic(caster,caster),(float)amount);
   }finally{e.timeUntilRegen=Math.max(saved,e.timeUntilRegen);}
  }
  w.spawnParticles(ParticleTypes.CRIT,e.getX(),e.getEyeY(),e.getZ(),15,.25,.12,.25,.08);
  if(!e.isAlive())return;
  e.setVelocity(0,Math.min(0,e.getVelocity().y),0);e.velocityModified=true;
  int duration=(int)Math.round(Rules.current.stunTicks*power);
  if(duration<=0)return;
  Wand.dazed.merge(e,w.getTime()+duration,Math::max);
  e.clearActiveItem();
  if(e instanceof MobEntity mob)mob.getNavigation().stop();
  e.addStatusEffect(new StatusEffectInstance(StatusEffects.SLOWNESS,duration,10));
  e.addStatusEffect(new StatusEffectInstance(StatusEffects.WEAKNESS,duration,10));
 }
}