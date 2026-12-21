package hp;
import java.util.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.option.KeyBinding;
import net.minecraft.client.util.InputUtil;
import net.minecraft.entity.*;
import net.minecraft.item.ItemStack;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.util.Hand;
import net.minecraft.util.math.*;
import net.minecraft.world.GameMode;
import net.minecraftforge.client.event.InputEvent;
import static hp.Checks.*;

final class CombatTest {
 static final Set<Integer> seen=new TreeSet<>();
 static final int[] releases={31,65,104,164,201,232,269};
 static boolean roll;
 static Beast wizard;
 static LivingEntity target;
 static void press(KeyBinding key){
  KeyBinding.onKeyPressed(InputUtil.fromTranslationKey(key.getBoundKeyTranslationKey()));
 }
 static boolean client(String name,int t,MinecraftClient c){
  if(name.equals("combo")){
   if(t==9||t==14){
    var event=new InputEvent.MouseScrollingEvent(t==9?-1:1,false,false,false,0,0);
    c.options.sneakKey.setPressed(true);WandUI.roll(event);c.options.sneakKey.setPressed(false);
    roll=event.isCanceled();
   }
   if(t==22)WandUI.quick(c,0);
   if(t==40)WandUI.quick(c,0);
   return t==39||t==52;
  }
  if(name.equals("bolt")){
   if(t==11||t==29)press(c.options.attackKey);
   return t==14||t==34||t==39;
  }
  if(!name.equals("effects"))return false;
  if(t==0)seen.clear();
  for(var shot:CastingEffects.shots)if(shot.packet().caster()==c.player.getId())seen.add(shot.packet().spell());
  if(t==291){System.out.println("HP_VISUAL "+seen);test("FX_RECEIVED",seen.containsAll(List.of(0,1,2,3,4,5,6)));}
  boolean capture=false;
  for(int i=0;i<releases.length;i++){
   int at=releases[i];int n=at-t;
   if(n==new int[]{10,16,17,32,4,8,3}[i]){
    c.options.useKey.setPressed(true);press(c.options.useKey);
   }
   if(n==1)c.options.useKey.setPressed(false);
   if(n==4||n==-4||n==-8||i==3&&(n==12||n==-18)||i==5&&n==-12)capture=true;
  }
  return capture;
 }
 static void run(String name,int t,ServerPlayerEntity p){
  var w=p.getServerWorld();
  if(t==0){
   p.changeGameMode(GameMode.CREATIVE);
   p.teleport(w,184.5,-60,6,0,0);
   p.clearActiveItem();WandNet.sync(p);
  }
  if(name.equals("combo"))combo(t,p);
  if(name.equals("bolt"))bolt(t,p);
  if(name.equals("effects"))effects(t,p);
 }
 static void combo(int t,ServerPlayerEntity p){
  var w=p.getServerWorld();var s=p.getMainHandStack();var data=WandState.data(p);
  if(t==12)test("ROLL",roll&&Wand.mode(s)==1&&p.getInventory().selectedSlot==0);
  if(t==17)test("BACK",Wand.mode(s)==0&&p.getInventory().selectedSlot==0);
  if(t==26){
   test("QUICK",Wand.mode(s)==6&&p.getInventory().selectedSlot==0);
   Loadout.select(s,0,-1);
   p.changeGameMode(GameMode.SURVIVAL);p.setHealth(p.getMaxHealth());
   data.remove("global");data.remove("disarm");data.remove("accio");
   var r=Rules.current;
   test("CD",r.globalCooldown==2&&r.avadaRange==24&&r.accio.warmup()==4&&
    java.util.Arrays.equals(Rules.ids.stream().mapToInt(id->r.spell(Rules.ids.indexOf(id)).cooldown()).toArray(),new int[]{30,50,200,600,5,20,6}));
   wizard=GearTest.spawn(w,"dark_wizard",p.getX());
   wizard.setPosition(p.getX(),-60,15);wizard.equipWizard();WandNet.sync(p);
  }
  if(t==36){
   WandState.finish(w,p,s,0,WandState.stats(p,s,0));
   test("DISARMED",!wizard.armed()&&Accio.marks.containsKey(p)&&WandState.waitTicks(p,0)>0);
  }
  if(t==44){
   System.out.println("HP_CHAIN mode="+Wand.mode(s)+" cost="+WandState.mana(p)+" target="+wizard.getPos());
   if(Wand.mode(s)==6)s.use(w,p,Hand.MAIN_HAND);
   if(p.isUsingItem())((Wand)s.getItem()).usageTick(w,p,s,71980);
  }
  if(t==78){
   boolean found=false;
   for(int j=0;j<p.getInventory().size();j++)found|=RecoverGear.owns(wizard,p.getInventory().getStack(j));
   test("SUMMONED",found&&!wizard.armed()&&WandState.mana(p)<85);
   wizard.discard();p.changeGameMode(GameMode.CREATIVE);
  }
 }
 static void bolt(int t,ServerPlayerEntity p){
  var w=p.getServerWorld();var data=WandState.data(p);
  var pos=new BlockPos(184,-59,9);
  if(t==5){
   data.remove("basicNext");data.remove("basicTick");
   ImpactTest.wall(w,184,9,1,true);
   target=ImpactTest.dummy(w,p.getX(),18);
  }
  if(t==20){
   test("CLICK_WALL",data.contains("basicTick")&&target.getHealth()==target.getMaxHealth()&&!w.isAir(pos));
   var event=new net.minecraftforge.event.entity.player.PlayerInteractEvent.LeftClickBlock(p,pos,Direction.NORTH);
   Wand.noMining(event);
   test("MINE_BAN",event.isCanceled()&&!p.getMainHandStack().getItem().canMine(w.getBlockState(pos),w,pos,p));
   ImpactTest.wall(w,184,9,1,false);
  }
  if(t==33)test("FLYING_BOLT",!Bolt.flying.isEmpty()&&target.getHealth()==target.getMaxHealth());
  if(t==43){
   test("BOLT_HIT",target.getHealth()<target.getMaxHealth()&&WandState.mana(p)==100);
   target.discard();target=ImpactTest.dummy(w,p.getX(),p.getZ()+Rules.current.boltRange+1);
   p.changeGameMode(GameMode.SURVIVAL);Bolt.fire(p);
  }
  if(t==47)test("BOLT_GAP",!Bolt.fire(p));
  if(t==67){
   test("BOLT_LIMIT",target.getHealth()==target.getMaxHealth()&&Bolt.flying.isEmpty());
   target.discard();
   var owner=GearTest.spawn(w,"dark_wizard",184.5);owner.equipWizard();
   p.setStackInHand(Hand.MAIN_HAND,owner.getMainHandStack().copy());
   test("BOLT_BOUND",!Bolt.fire(p));owner.discard();p.changeGameMode(GameMode.CREATIVE);
  }
 }
 static void effects(int t,ServerPlayerEntity p){
  var w=p.getServerWorld();var s=p.getMainHandStack();
  if(t==0){w.setTimeOfDay(13100);target=null;}
  for(int i=0;i<7;i++){
   int at=releases[i],dt=at-t;
   if(dt==new int[]{25,20,26,40,15,16,15}[i]){
    var slots=Loadout.prepare(s);
    Loadout.select(s,i,Loadout.slot(slots,i)<0?slots[0]:-1);WandNet.sync(p);
    if(i==0||i==1||i==3||i==5)target=ImpactTest.dummy(w,p.getX(),15);
    if(i==6)target=ImpactTest.dummy(w,p.getX(),19);
   }
   if(dt==0){
    p.clearActiveItem();Wand.cast(w,p,i,new Vec3d(0,0,1),1,false);
   }
   if(dt==-13){
    if(i==2){
     test("FX_STAG",!Wand.spirits.isEmpty());
     for(var b:Wand.spirits.keySet())if(b.distanceTo(p)<10)b.discard();
    }
    if(i==4){test("FX_LIGHT",Spells.lights.containsKey(p));Wand.cast(w,p,4);}
    if(i==3)test("FX_CURSE",target!=null&&!target.isAlive());
    if(i==5)test("FX_FIRE",target!=null&&target.isOnFire());
    if(target!=null){target.discard();target=null;}
   }
  }
 }
}