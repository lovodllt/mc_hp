package hp;
import net.minecraft.entity.*;
import net.minecraft.entity.projectile.SmallFireballEntity;
import net.minecraft.item.*;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.util.Hand;
import net.minecraft.util.math.*;
import net.minecraft.world.GameMode;
import static hp.Checks.test;

final class SpellTest {
 static ItemEntity item;
 static Beast catcher;
 static LivingEntity dummy;
 static final Beast[] group=new Beast[3];
 static final double[] dist=new double[3];
 static final Vec3d forward=new Vec3d(0,0,1);
 static Vec3d aim(ServerPlayerEntity p,Entity e){
  return e.getBoundingBox().getCenter().subtract(p.getEyePos()).normalize();
 }
 static ItemEntity drop(ServerPlayerEntity p,ItemStack stack,double z){
  var w=p.getServerWorld();
  var it=new ItemEntity(w,p.getX(),-60,z,stack);
  it.setVelocity(Vec3d.ZERO);it.setPickupDelay(0);w.spawnEntity(it);return it;
 }
 static void accio(int t,ServerPlayerEntity p){
  var w=p.getServerWorld();
  switch(t){
   case 0->{p.getMainHandStack().getOrCreateNbt().putInt("Spell",6);WandNet.sync(p);}
   case 43->item=drop(p,new ItemStack(Items.DIAMOND,3),21);
   case 51->{
    Wand.cast(w,p,6,aim(p,item),1,false);
    test("LAUNCH",item.getVelocity().z<-.5);
   }
   case 58->test("FLIGHT",item.isAlive()&&item.getZ()>7&&item.getZ()<20);
   case 73->{
    test("CATCH",item.isRemoved()&&p.getInventory().count(Items.DIAMOND)==3);
    item.discard();item=drop(p,new ItemStack(Items.EMERALD),19);
    Wand.cast(w,p,6,aim(p,item),1,false);
    catcher=GearTest.spawn(w,"librarian",50.5);catcher.setAiDisabled(false);
    catcher.equipWizard();catcher.setPosition(50.5,-60,16);
   }
   case 89->{
    test("INTERCEPT",catcher.getMainHandStack().isOf(Items.EMERALD)&&item.isRemoved()&&p.getInventory().count(Items.EMERALD)==0);
    item.discard();catcher.discard();
    String[] ids={"pygmy_puff_pink","dark_wizard","hippogriff"};
    for(int i=0;i<3;i++){
     var b=group[i]=GearTest.spawn(w,ids[i],50.5+5*(i-1));
     b.setPosition(b.getX(),-60,21);
     dist[i]=p.distanceTo(b);
     Wand.cast(w,p,6,aim(p,b),1,false);
    }
   }
   case 106->{
    for(int i=0;i<3;i++){dist[i]-=p.distanceTo(group[i]);group[i].discard();}
    System.out.println("HP_PULL "+java.util.Arrays.toString(dist));
    test("SIZE",dist[0]>dist[1]&&dist[1]>dist[2]&&dist[2]>1);
    item=drop(p,new ItemStack(Items.GOLD_INGOT),19);
    Wand.cast(w,p,6,aim(p,item),1,false);
    ImpactTest.wall(w,50,13,1,true);
   }
   case 123->{
    test("BLOCKED",item.isAlive()&&item.getZ()>=14&&item.getZ()<18);
    item.discard();ImpactTest.wall(w,50,13,1,false);
    catcher=GearTest.spawn(w,"dark_wizard",55.5);catcher.equipWizard();
    var wand=catcher.getMainHandStack();
    catcher.setStackInHand(Hand.MAIN_HAND,ItemStack.EMPTY);
    item=drop(p,wand,16);RecoverGear.onLoss(catcher,EquipmentSlot.MAINHAND,item);
    Wand.cast(w,p,6,aim(p,item),1,false);
   }
   case 142->{
    boolean found=false;
    for(int i=0;i<p.getInventory().size();i++)found|=RecoverGear.owns(catcher,p.getInventory().getStack(i));
    test("BOUND_RETURN",found&&item.isRemoved()&&!catcher.armed());item.discard();catcher.discard();
   }
  }
 }
 static void ranges(int t,ServerPlayerEntity p){
  var w=p.getServerWorld();var r=Rules.current;
  if(t==4){
   boolean correct=true;
   for(int i:new int[]{0,1,3,6}){
    int limit=r.range(i);
    var e=ImpactTest.dummy(w,p.getX(),6+limit+1);
    var hit=Wand.trace(w,p,p.getEyePos(),forward,limit,false);
    correct&=hit.target()==null&&Math.abs(hit.end().distanceTo(p.getEyePos())-limit)<.01;
    e.setPosition(p.getX(),-60,6+limit-.5);
    correct&=Wand.trace(w,p,p.getEyePos(),forward,limit,false).target()==e;
    e.discard();
   }
   test("LIMIT",correct);
   item=drop(p,new ItemStack(Items.REDSTONE),7+r.accioRange);
   Wand.cast(w,p,6,aim(p,item),1,false);
   test("TOO_FAR",item.getVelocity().length()<.001);item.discard();
   ImpactTest.wall(w,50,12,1,true);
   item=drop(p,new ItemStack(Items.DIAMOND),16);
   Wand.cast(w,p,6,aim(p,item),1,false);
   test("COVER",item.getVelocity().length()<.001);item.discard();
   ImpactTest.wall(w,50,12,1,false);
   Wand.cast(w,p,4,forward,1,false);boolean lit=Spells.lights.containsKey(p);
   Wand.cast(w,p,4,forward,1,false);
   test("SELF",lit&&!Spells.lights.containsKey(p));
   Wand.cast(w,p,2,forward,1,false);
   var stags=w.getEntitiesByClass(Beast.class,p.getBoundingBox().expand(5),b->b.getCommandTags().contains("mc_hp_temporary"));
   test("SUMMON",stags.size()==1&&Math.abs(stags.get(0).getZ()-p.getZ()-r.patronusRange)<.01);
   stags.forEach(Entity::discard);
  }
  if(t==9){
   dummy=ImpactTest.dummy(w,p.getX(),7+r.incendioRange);
   Wand.cast(w,p,5,forward,1,false);
   test("FIRE_SPAWN",!w.getEntitiesByClass(SmallFireballEntity.class,p.getBoundingBox().expand(2),e->e.isAlive()).isEmpty());
  }
  if(t==42){
   test("FIRE_LIMIT",!dummy.isOnFire()&&dummy.getHealth()==dummy.getMaxHealth()
    &&w.getEntitiesByClass(SmallFireballEntity.class,p.getBoundingBox().expand(40),e->e.isAlive()).isEmpty());
   dummy.discard();
  }
 }
 static void loadout(int t,ServerPlayerEntity p){
  var s=p.getMainHandStack();
  if(t==0){
   int[] ids=Loadout.prepare(s);
   test("SLOTS",ids.length==5&&java.util.Arrays.stream(ids).distinct().count()==5);
   test("DENY",!Loadout.select(s,2,-1)&&!Loadout.select(s,0,1)&&!Loadout.select(s,2,3));
   var old=CastingTest.wand("dragon");old.getOrCreateNbt().putInt("Spell",3);
   test("MIGRATE",Loadout.slot(Loadout.prepare(old),3)>=0&&Wand.mode(old)==3);
   WandNet.sync(p);
  }
  if(t==24){
   var copy=s.copy();
   test("SWAP",Loadout.slot(Loadout.read(copy),2)>=0&&Loadout.slot(Loadout.read(copy),5)<0&&Wand.mode(copy)==2);
   test("SEPARATE",Loadout.slot(Loadout.prepare(CastingTest.wand("unicorn")),5)>=0);
   Loadout.select(s,5,2);Loadout.select(s,4,-1);WandNet.sync(p);
   p.getServerWorld().setTimeOfDay(17000);Wand.cast(p.getServerWorld(),p,4);
  }
  if(t==47){
   test("LUMOS",Spells.lights.get(p)!=null&&Wand.RGB[4]==0x9adfff);
   Wand.cast(p.getServerWorld(),p,4);p.getServerWorld().setTimeOfDay(3000);
  }
 }
 static void creative(int t,ServerPlayerEntity p){
  if(t!=5)return;
  var s=p.getMainHandStack();var data=WandState.data(p);
  long until=WandState.now(p)+200;
  data.putDouble("mana",0);data.putLong("global",until);data.putLong("accio",until);
  boolean free=true;
  for(int i=0;i<Rules.ids.size();i++){
   var stats=WandState.stats(p,s,i);
   free&=stats.mana()==0&&stats.cooldown()==0&&stats.ticks()>0&&WandState.allowed(p,i,stats);
  }
  test("FREE",free);
  s.getOrCreateNbt().putInt("Spell",6);
  var wand=(Wand)s.getItem();var w=p.getServerWorld();
  for(int j=0;j<2;j++){
   item=drop(p,new ItemStack(Items.GOLD_INGOT),20);
   free&=wand.use(w,p,Hand.MAIN_HAND).getResult().isAccepted();
   wand.usageTick(w,p,s,wand.getMaxUseTime(s)-WandState.stats(p,s,6).ticks());
   free&=item.getVelocity().z<-.5;item.discard();
  }
  test("REPEAT",free&&WandState.mana(p)==0&&data.getLong("global")==until&&data.getLong("accio")==until);
  p.changeGameMode(GameMode.SURVIVAL);
  boolean restricted=!WandState.allowed(p,6,WandState.stats(p,s,6))&&WandState.waitTicks(p,6)>0;
  data.remove("global");data.remove("accio");
  restricted&=!WandState.allowed(p,6,WandState.stats(p,s,6));
  data.putDouble("mana",100);WandState.finish(w,p,s,6,WandState.stats(p,s,6));
  test("SURVIVAL",restricted&&WandState.mana(p)<100&&WandState.waitTicks(p,6)>0);
  p.changeGameMode(GameMode.CREATIVE);data.remove("global");data.remove("accio");data.putDouble("mana",100);WandNet.sync(p);
 }
}