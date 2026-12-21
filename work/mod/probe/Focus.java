package hp;

import java.nio.file.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.util.ScreenshotRecorder;
import net.minecraft.entity.LivingEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.util.Hand;
import net.minecraft.util.math.Vec3d;
import net.minecraft.world.GameRules;
import static hp.Checks.*;

final class Focus {
 private static String[] cases=load();
 private static final Path ticket=Path.of("focus.request");
 private static String request="";
 private static net.minecraft.server.MinecraftServer session;
 private static String requestId(){
  try{return Files.isRegularFile(ticket)?Files.readString(ticket).trim():"";}
  catch(java.io.IOException e){return request;}
 }
 private static String current;
 private static int index,at=25;
 private static LivingEntity target;
 static String[] load(){
  var path=Path.of("focus.flag");
  if(!Files.exists(path))return new String[0];
  try{return Files.readString(path).trim().split(" +");}
  catch(java.io.IOException e){throw new java.io.UncheckedIOException(e);}
 }
 static boolean enabled(){return cases.length>0;}
 static boolean runCase(String key){return !enabled()||key.equals(current);}
 static void tick(int n,MinecraftClient c){
  if(n<at)return;
  if(n%10==0&&Files.isRegularFile(Path.of("save_exit.request"))){
   try{Files.move(Path.of("save_exit.request"),Path.of("save_exit.done"),StandardCopyOption.REPLACE_EXISTING);c.scheduleStop();}
   catch(java.io.IOException err){System.err.println(err);}
   return;
  }
  if(session==null){
   session=c.getServer();request=requestId();System.out.println("HP_REQUEST "+request);
  }
  if(c.getServer()!=session)return;
  if(index>cases.length){
   if(n%10!=0||c.currentScreen!=null)return;
   String next=requestId();
   if(next.isEmpty()||next.equals(request))return;
   request=next;cases=load();index=0;at=n;
   System.out.println("HP_REQUEST "+request);
   session.execute(()->Rules.load(null));
  }
  if(index==cases.length){
   index++;System.out.println("HP_FOCUS_COMPLETE");CastingTest.tick(1400,c);return;
  }
  int t=n-at;
  String key=cases[index];
  if(t==0){
   // Saved worlds can reopen with a different client hotbar slot from the server fixture.
   c.player.getInventory().selectedSlot=0;
   System.out.println("HP_ONLY "+key);
  }
  int end=switch(key){
   case "herbs"->341;
   case "brewing"->348;
   case "drain"->203;
   case "combo"->86;
   case "bolt"->79;
   case "effects"->294;
   case "accio"->147;
   case "ranges"->45;
   case "loadout"->51;
   case "creatures"->544;
   case "gear"->340;
   case "wizard"->200;
   case "recovery"->168;
   case "impact"->42;
   default->28;
  };
  if(key.equals("drain")&&t==106)c.options.hudHidden=false;
  if(key.equals("herbs")&&t==201)c.options.hudHidden=true;
  if(key.equals("herbs")&&t==237)c.options.hudHidden=false;
  if(key.equals("accio")){
   if(t==10)c.setScreen(new WandUI(true){public void tick(){}});
   if(t==23||t==41)c.setScreen(null);
   if(t==27)c.setScreen(new WandUI(false));
  }
  if(key.equals("loadout")){
   if(t==6)c.setScreen(new WandUI(false));
   if((t==10||t==15)&&c.currentScreen instanceof WandUI ui)
    ui.mouseClicked(ui.width/2,ui.height/2-41+20*(t==10?2:5),0);
   if(t==22)c.setScreen(null);
  }
  if(key.equals("herbs")&&(t==86||t==182||t==221||t==233)||BrewTest.shot(key,t)||CombatTest.client(key,t,c)||t==18||key.equals("accio")&&(t==36||t==56||t==63)||key.equals("loadout")&&(t==13||t==41)||
     key.equals("creatures")&&(t==107||t==538)||key.equals("impact")&&t==27||key.equals("gear")&&t==28||key.equals("recovery")&&t==58)
   {System.out.println("HP_CAPTURE "+key+" "+t);ScreenshotRecorder.saveScreenshot(c.runDirectory,c.getFramebuffer(),m->{});}
  var server=c.getServer();
  server.execute(()->run(key,t,server.getPlayerManager().getPlayerList().get(0)));
  if(t>=end){index++;at=n+6;}
 }
 static void run(String key,int t,ServerPlayerEntity p){
  current=key;
  var w=p.getServerWorld();
  if(t==0){
   w.getGameRules().get(GameRules.DO_MOB_SPAWNING).set(false,w.getServer());
   w.setTimeOfDay(3000);p.getInventory().clear();p.getInventory().selectedSlot=0;
   p.getAbilities().flying=false;p.sendAbilitiesUpdate();
   p.teleport(w,50.5,-60,6,0,6);
   WandState.data(p).putDouble("mana",100);
   p.setStackInHand(Hand.MAIN_HAND,CastingTest.wand("unicorn"));
  }
  switch(key){
   case "herbs"->HerbTest.run(t,p);
   case "brewing","drain"->BrewTest.run(key,t,p);
   case "bolt","combo","effects"->CombatTest.run(key,t,p);
   case "accio"->SpellTest.accio(t,p);
   case "ranges"->SpellTest.ranges(t,p);
   case "creative"->SpellTest.creative(t,p);
   case "loadout"->SpellTest.loadout(t,p);
   case "creatures"->MotionTest.run(t,p);
   case "gear"->{switch(t+1036){
    case 1036,1060,1067,1075,1087,1110,1125,1140,1170,1200,1215,1370->GearTest.run(t+1036,p);
   }}
   case "wizard"->{switch(t+836){case 836,860,893,1030->VisualTest.step(p,t+836);}}
   case "impact","recovery"->{switch(t+1220){case 1220,1234,1240,1255,1380->ImpactTest.run(t+1220,p);}}
   case "lantern"->{
    if(t==0)target=GearTest.spawn(w,"watch",50.5);
    if(t==20)test("LANTERN",target.getOffHandStack().isOf(Workshop.item("brass_lantern")));
    if(t==26)target.discard();
   }
   case "fire"->{
    if(t==0)target=ImpactTest.dummy(w,50.5,11);
    if(t==10)Wand.cast(w,p,5,new Vec3d(0,0,1),1,false);
    if(t==21){
     float expected=net.minecraft.entity.DamageUtil.getDamageLeft((float)Rules.current.fireDamage,target.getArmor(),
      (float)target.getAttributeValue(net.minecraft.entity.attribute.EntityAttributes.GENERIC_ARMOR_TOUGHNESS));
     float dealt=target.getMaxHealth()-target.getHealth();
     System.out.println("HP_FIRE armor="+target.getArmor()+" expected="+expected+" dealt="+dealt);
     test("FIRE_DIRECT",target.isOnFire()&&Math.abs(expected-dealt)<.001);
     target.discard();
    }
   }
   default->{
    String id=key.substring(5);
    if(t==0)p.setStackInHand(Hand.MAIN_HAND,stack(id,1));
    if(t==22)test("ITEM_"+id,!p.getMainHandStack().isEmpty()&&p.getMainHandStack().isOf(Workshop.item(id)));
   }
  }
 }
}