package hp;

import java.util.*;
import net.minecraft.item.ItemStack;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraftforge.network.*;
import net.minecraftforge.network.simple.SimpleChannel;

final class WandNet {
 static final SimpleChannel channel=NetworkRegistry.newSimpleChannel(Magic.id("casting"),()->"5","5"::equals,"5"::equals);
 record Select(int mode,int replace){Select(int mode){this(mode,-1);}}
 record Profile(NbtCompound values){}
 static volatile NbtCompound snapshot=new NbtCompound();
 static final Map<ServerPlayerEntity,NbtCompound> last=new WeakHashMap<>();
 static final Queue<Meteor.Flight> incoming=new ArrayDeque<>();
 record Burst(int spell,int caster,net.minecraft.util.math.Vec3d from,net.minecraft.util.math.Vec3d to,boolean hit,boolean block){}
 static final Queue<Burst> bursts=new ArrayDeque<>();
 static void burst(net.minecraft.server.world.ServerWorld w,net.minecraft.entity.player.PlayerEntity p,int m,net.minecraft.util.math.Vec3d dir,net.minecraft.util.math.Vec3d end,boolean hit,boolean block){
  var from=p.getEyePos().add(dir.multiply(.76)).add(0,-.19,0);
  for(var player:w.getPlayers())if(player.squaredDistanceTo(p)<128*128)
   channel.send(PacketDistributor.PLAYER.with(()->player),new Burst(m,p.getId(),from,end,hit,block));
 }
 record Riding(int id,double[] values){}
 static final Map<ServerPlayerEntity,java.lang.ref.WeakReference<Beast>> riders=new WeakHashMap<>();
 static volatile Riding settings;
 static void ride(ServerPlayerEntity p){
  if(!(p.getVehicle() instanceof Beast b)||!b.mount()){riders.remove(p);return;}
  if(riders.containsKey(p)&&riders.get(p).get()==b)return;
  riders.put(p,new java.lang.ref.WeakReference<>(b));
  double[] values=new double[12];for(int i=0;i<values.length;i++)values[i]=b.option(i);
  channel.send(PacketDistributor.PLAYER.with(()->p),new Riding(b.getId(),values));
 }
 record Quick(int step){}
 record Attack(){}
 static final Map<net.minecraft.entity.player.PlayerEntity,Integer> cycled=Collections.synchronizedMap(new WeakHashMap<>());
 static boolean recentCycle(net.minecraft.entity.player.PlayerEntity p){return cycled.getOrDefault(p,-1)>=p.age;}
 static void cycle(ServerPlayerEntity p,int step){
  if(p==null||!p.isAlive()||p.isUsingItem()||p.isSpectator()||step< -1||step>1)return;
  var stack=held(p);if(stack.isEmpty())return;
  var ids=Loadout.prepare(stack);
  int mode=step==0?6:ids[Math.floorMod(Loadout.slot(ids,Wand.mode(stack))+step,ids.length)];
  if(!Loadout.select(stack,mode,-1)){Workshop.note(p,"该咒语未装备");return;}
  cycled.put(p,p.age+20);sync(p);
 }
 static void register(){
  channel.messageBuilder(Quick.class,5,NetworkDirection.PLAY_TO_SERVER)
   .encoder((s,b)->b.writeVarInt(s.step)).decoder(b->new Quick(b.readVarInt()))
   .consumerMainThread((s,ctx)->cycle(ctx.get().getSender(),s.step)).add();
  channel.messageBuilder(Attack.class,6,NetworkDirection.PLAY_TO_SERVER)
   .encoder((s,b)->{}).decoder(b->new Attack())
   .consumerMainThread((s,ctx)->{var p=ctx.get().getSender();if(p!=null)Bolt.fire(p);}).add();
  channel.messageBuilder(Riding.class,4,NetworkDirection.PLAY_TO_CLIENT)
   .encoder((s,b)->{b.writeVarInt(s.id);for(double d:s.values)b.writeDouble(d);})
   .decoder(b->{int id=b.readVarInt();double[] v=new double[12];for(int i=0;i<v.length;i++)v[i]=b.readDouble();return new Riding(id,v);})
   .consumerMainThread((s,ctx)->{settings=s;}).add();
  channel.messageBuilder(Burst.class,3,NetworkDirection.PLAY_TO_CLIENT)
   .encoder((s,b)->{b.writeVarInt(s.spell);b.writeVarInt(s.caster);b.writeDouble(s.from.x);b.writeDouble(s.from.y);b.writeDouble(s.from.z);b.writeDouble(s.to.x);b.writeDouble(s.to.y);b.writeDouble(s.to.z);b.writeBoolean(s.hit);b.writeBoolean(s.block);})
   .decoder(b->new Burst(b.readVarInt(),b.readVarInt(),new net.minecraft.util.math.Vec3d(b.readDouble(),b.readDouble(),b.readDouble()),new net.minecraft.util.math.Vec3d(b.readDouble(),b.readDouble(),b.readDouble()),b.readBoolean(),b.readBoolean()))
   .consumerMainThread((s,ctx)->{bursts.add(s);}).add();
  channel.messageBuilder(Select.class,0,NetworkDirection.PLAY_TO_SERVER)
   .encoder((s,b)->{b.writeVarInt(s.mode);b.writeVarInt(s.replace);}).decoder(b->new Select(b.readVarInt(),b.readVarInt()))
   .consumerMainThread((s,ctx)->{
    var p=ctx.get().getSender();
    if(p==null||!p.isAlive()||p.isSpectator()||p.isUsingItem()||s.mode<0||s.mode>=Wand.SPELL.length)return;
    var stack=held(p);if(stack.isEmpty())return;
    if(Loadout.select(stack,s.mode,s.replace)&&s.replace==4)Spells.clear(Spells.lights.remove(p));
    sync(p);
   }).add();
  channel.messageBuilder(Profile.class,1,NetworkDirection.PLAY_TO_CLIENT)
   .encoder((s,b)->b.writeNbt(s.values)).decoder(b->new Profile(b.readNbt()))
   .consumerMainThread((s,ctx)->{snapshot=s.values;}).add();
  channel.messageBuilder(Meteor.Flight.class,2,NetworkDirection.PLAY_TO_CLIENT)
   .encoder((s,b)->{b.writeVector3f(s.from().toVector3f());b.writeDouble(s.to().x);b.writeDouble(s.to().y);b.writeDouble(s.to().z);b.writeVarInt(s.ticks());b.writeVarInt(s.tail());b.writeLong(s.start());})
   .decoder(b->new Meteor.Flight(new net.minecraft.util.math.Vec3d(b.readVector3f()),new net.minecraft.util.math.Vec3d(b.readDouble(),b.readDouble(),b.readDouble()),b.readVarInt(),b.readVarInt(),b.readLong()))
   .consumerMainThread((s,ctx)->{incoming.add(s);}).add();
 }
 static ItemStack held(net.minecraft.entity.player.PlayerEntity p){
  if(p.getMainHandStack().getItem() instanceof Wand&&!RecoverGear.bound(p.getMainHandStack()))return p.getMainHandStack();
  if(p.getOffHandStack().getItem() instanceof Wand&&!RecoverGear.bound(p.getOffHandStack()))return p.getOffHandStack();
  return ItemStack.EMPTY;
 }
 static boolean ready(ItemStack stack){
  if(RecoverGear.bound(stack)||!(stack.getItem() instanceof Wand w)||!snapshot.getString("core").equals(w.core)||!snapshot.getString("wood").equals(w.wood))return false;
  int m=Wand.mode(stack);int[] s=snapshot.getIntArray("s"+m);
  return Loadout.slot(snapshot.getIntArray("slots"),m)>=0&&!snapshot.getBoolean("dazed")&&s.length==6&&s[5]==0&&snapshot.getDouble("mana")>=s[0]&&snapshot.getInt("mode")==m;
 }
 static void sync(ServerPlayerEntity p){
  var stack=held(p);
  if(!(stack.getItem() instanceof Wand wand)){last.remove(p);return;}
  var n=new NbtCompound();
  n.putIntArray("slots",Loadout.prepare(stack));
  n.putBoolean("free",p.isCreative());
  n.putBoolean("lit",Spells.lights.containsKey(p));
  n.putInt("mode",Wand.mode(stack));n.putInt("base",WandState.innate(p,wand.wood));
  n.putDouble("training",WandState.training(p,stack));n.putInt("cap",Rules.current.trainingMax);
  n.putDouble("mana",WandState.mana(p));n.putDouble("max",Rules.current.maxMana);
  n.putBoolean("hints",Rules.current.showHints);n.putBoolean("marker",Rules.current.hitMarker);
  n.putBoolean("dazed",Wand.stunned(p));
  for(int i=0;i<Wand.SPELL.length;i++){
   var s=WandState.stats(p,stack,i);n.putInt("range"+i,Rules.current.range(i));
   n.putIntArray("s"+i,new int[]{s.mana(),s.ticks(),s.cooldown(),(int)Math.round(s.power()*100),(int)Math.round(s.chance()*100),WandState.waitTicks(p,i)});
  }
  n.putString("core",wand.core);n.putString("wood",wand.wood);
  if(!n.equals(last.put(p,n)))channel.send(PacketDistributor.PLAYER.with(()->p),new Profile(n));
 }
}