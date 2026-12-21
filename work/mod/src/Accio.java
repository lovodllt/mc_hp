package hp;

import java.util.*;
import net.minecraft.entity.*;
import net.minecraft.entity.mob.MobEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.*;

final class Accio {
 private static final Map<Entity,Accio> active=new WeakHashMap<>();
 // Only a followup aimed at the same victim can lock onto their recently lost item.
 record Mark(UUID victim,UUID item,long until){}
 static final Map<PlayerEntity,Mark> marks=new WeakHashMap<>();
 static void mark(PlayerEntity p,LivingEntity victim,ItemEntity drop){
  if(Rules.current.accioAssistTicks>0)marks.put(p,new Mark(victim.getUuid(),drop.getUuid(),WandState.now(p)+Rules.current.accioAssistTicks));
 }
 private final PlayerEntity caster;
 private double left;
 private int age;
 private Vec3d last;
 private Accio(PlayerEntity p,Entity e,double travel){
  caster=p;last=e.getPos();left=travel;
 }
 static double pull(LivingEntity e,double power){
  var r=Rules.current;
  double size=Math.cbrt(e.getWidth()*e.getWidth()*e.getHeight());
  return MathHelper.clamp(r.accioPull*power*Math.pow(.88/Math.max(.1,size),1.35),r.accioMinPull,r.accioMaxPull);
 }
 static boolean cast(ServerWorld w,PlayerEntity p,Vec3d dir,double power,boolean friendly){
  int range=Rules.current.accioRange;
  var start=p.getEyePos();
  var hit=Wand.trace(w,p,start,dir,range,friendly);
  Vec3d end=hit.end();
  Entity target=hit.target();
  double best=start.squaredDistanceTo(end);
  for(var item:w.getEntitiesByClass(ItemEntity.class,new Box(start,end).expand(.22),it->it.isAlive()&&!it.getStack().isEmpty())){
   // Allow a few pixels of aim tolerance on a tiny drop but never extend range or reach around a wall.
   if(start.distanceTo(item.getBoundingBox().getCenter())>range||!p.canSee(item))continue;
   var box=item.getBoundingBox().expand(.15);
   var pos=box.contains(start)?start:box.raycast(start,hit.end()).orElse(null);
   if(pos!=null&&start.squaredDistanceTo(pos)<best){
    best=start.squaredDistanceTo(pos);target=item;end=pos;
   }
  }
  Mark mark=marks.get(p);
  if(mark!=null&&w.getTime()<mark.until&&target!=null&&target.getUuid().equals(mark.victim)
     &&w.getEntity(mark.item) instanceof ItemEntity it&&it.isAlive()&&!it.getStack().isEmpty()
     &&p.canSee(it)&&start.distanceTo(it.getBoundingBox().getCenter())<=range){
   target=it;end=it.getBoundingBox().getCenter();
  }
  if(mark!=null&&(w.getTime()>=mark.until||target!=null&&target.getUuid().equals(mark.item)))marks.remove(p);
  boolean valid=target!=null&&!target.hasVehicle()&&!target.hasPassengers()&&!target.isInvulnerable();
  WandNet.burst(w,p,6,dir,end,valid,hit.block()&&target==null);
  if(!valid)return true;
  double travel=target instanceof LivingEntity l?pull(l,power):range;
  var effect=new Accio(p,target,travel);
  active.put(target,effect);
  if(target instanceof ItemEntity it)effect.steer(it);
  return true;
 }
 private Vec3d aim(){return caster.getPos().add(0,caster.getHeight()*.49,0);}
 private void steer(ItemEntity it){
  var d=aim().subtract(it.getPos());
  it.setVelocity(d.normalize().multiply(Math.min(d.length(),Rules.current.accioSpeed)).add(0,.04,0));
  it.velocityModified=true;
 }
 static void tick(MinecraftServer server){
  active.entrySet().removeIf(pair->{
   var e=pair.getKey();var f=pair.getValue();
   return e.isRemoved()||!e.isAlive()||e.getServer()!=server||f.caster.isRemoved()||!f.caster.isAlive()
    ||e.getWorld()!=f.caster.getWorld()||e.hasVehicle()||e.hasPassengers()||f.step((ServerWorld)e.getWorld(),e);
  });
 }
 private boolean step(ServerWorld w,Entity e){
  var now=e.getPos();
  if(e instanceof ItemEntity it){
   left-=last.distanceTo(now);
   if(!it.cannotPickup()&&intercept(w,it,last,now))return true;
   if(++age>Rules.current.accioRange/Rules.current.accioSpeed+10||left<=0||now.distanceTo(aim())<.55
      ||age>1&&(it.horizontalCollision||now.squaredDistanceTo(last)<.0001)){
    it.setVelocity(Vec3d.ZERO);it.velocityModified=true;return true;
   }
   last=now;steer(it);
  }else{
   var mob=(LivingEntity)e;
   var delta=caster.getPos().subtract(now);
   double gap=delta.length()-(caster.getWidth()+e.getWidth())*.5-.45;
   if(gap<=.025||age>=10)return true;
   if(mob instanceof MobEntity m)m.getNavigation().stop();
   double step=Math.min(gap,left*(19-2*age)/Math.pow(10-age,2));
   Vec3d motion=delta.normalize().multiply(step);
   if(mob instanceof PlayerEntity){mob.setVelocity(motion);mob.velocityModified=true;}
   else mob.move(MovementType.SELF,motion);
   left-=step;age++;
   if(mob.horizontalCollision)return true;
  }
  var at=e.getBoundingBox().getCenter();
  Vec3d along=aim().subtract(at).normalize(),side=along.crossProduct(new Vec3d(0,1,0)).normalize();
  for(int i=0;i<3;i++){
   double a=age*.88+i*2.094;
   var spot=at.add(side.multiply(.22*Math.sin(a))).add(0,.18*Math.cos(a),0);
   Wand.dot(w,spot,Wand.dust(i==0?0xecfffd:Wand.RGB[6],.73f));
  }
  return left<=.001;
 }
 private boolean intercept(ServerWorld w,ItemEntity it,Vec3d from,Vec3d now){
  var contacts=w.getEntitiesByClass(LivingEntity.class,new Box(from,now).expand(.65),v->v.isAlive()&&!v.isSpectator()&&
    (v instanceof PlayerEntity||v instanceof Beast b&&b.recovery!=null));
  contacts.sort(Comparator.comparingDouble(v->v.getPos().squaredDistanceTo(from)));
  for(var person:contacts){
   var box=person.getBoundingBox().expand(.24);
   if(!box.contains(now)&&!box.contains(from)&&box.raycast(from,now).isEmpty())continue;
   if(!person.canSee(it))continue;
   if(person instanceof PlayerEntity player){
    it.onPlayerCollision(player);
    if(it.isRemoved()||it.getStack().isEmpty())return true;
   }else{
    // Let the original owner's recovery goal enforce its delay. Never bypass reserved drops.
    var b=(Beast)person;
    if(RecoverGear.bound(it.getStack())||b.recovery.tracks(it)||Wand.stunned(b)||b.isAiDisabled()
       ||it.writeNbt(new NbtCompound()).contains("Owner"))continue;
    var slot=b.getMainHandStack().isEmpty()?EquipmentSlot.MAINHAND:EquipmentSlot.OFFHAND;
    if(!b.getEquippedStack(slot).isEmpty()||b.recovery.awaiting(slot))continue;
    b.sendPickup(it,it.getStack().getCount());b.equipStack(slot,it.getStack().copy());it.discard();return true;
   }
  }
  return false;
 }
}