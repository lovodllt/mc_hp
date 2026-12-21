package hp;
import java.util.*;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.Hand;
import net.minecraft.util.math.Vec3d;
import net.minecraftforge.network.PacketDistributor;

// A swept segment per server tick. Moving entities can dodge or intercept a bolt after release.
final class Bolt {
 static final List<Bolt> flying=new ArrayList<>();
 final ServerPlayerEntity caster;
 final ServerWorld world;
 final Vec3d dir;
 Vec3d pos;
 double left;
 Bolt(ServerPlayerEntity p){
  caster=p;world=p.getServerWorld();pos=p.getEyePos();
  dir=Vec3d.fromPolar(p.getPitch(),p.getYaw()).normalize();left=Rules.current.boltRange;
 }
 static boolean fire(ServerPlayerEntity p){
  var hand=p.getMainHandStack();
  if(!(hand.getItem() instanceof Wand)||RecoverGear.bound(hand)||!p.isAlive()||p.isSpectator()||p.isUsingItem()||Wand.stunned(p))return false;
  var tag=WandState.data(p);long now=WandState.now(p);
  if(!p.isCreative()&&tag.getLong("basicNext")>now)return false;
  if(tag.getLong("basicTick")==now+1)return false;
  tag.putLong("basicTick",now+1);
  if(!p.isCreative())tag.putLong("basicNext",now+Rules.current.boltInterval);
  p.swingHand(Hand.MAIN_HAND,true);
  var bolt=new Bolt(p);
  Wand.impact(bolt.world,bolt.pos,14,.94f+bolt.world.random.nextFloat()*.14f);
  flying.add(bolt);return true;
 }
 static void tick(MinecraftServer server){
  flying.removeIf(b->b.world.getServer()!=server||b.caster.getWorld()!=b.world||!b.caster.isAlive()
   ||b.caster.isSpectator()||b.step());
 }
 boolean step(){
  double length=Math.min(left,Rules.current.boltSpeed);
  var trace=Wand.trace(world,caster,pos,dir,length,false);
  var target=trace.target();Vec3d end=trace.end();
  boolean hit=target!=null&&target.damage(world.getDamageSources().indirectMagic(caster,caster),(float)Rules.current.boltDamage);
  boolean stop=target!=null||trace.block();
  boolean first=left==Rules.current.boltRange;
  Vec3d start=first?pos.add(dir.multiply(Math.min(.74,end.distanceTo(pos)*.45))).add(0,-.14,0):pos;
  var frame=new WandNet.Burst(7,caster.getId(),start,end,hit,stop&&!hit);
  for(var viewer:world.getPlayers())if(viewer.squaredDistanceTo(pos)<48*48)
   WandNet.channel.send(PacketDistributor.PLAYER.with(()->viewer),frame);
  if(stop)Wand.impact(world,end,hit?11:12,hit?1.45f:1.22f);
  pos=end;left-=length;return stop||left<.001;
 }
}