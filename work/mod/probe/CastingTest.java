package hp;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.util.ScreenshotRecorder;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.world.GameMode;
import net.minecraft.item.ItemStack;
import net.minecraft.util.Hand;
import static hp.Checks.*;

class CastingTest{
 static ItemStack wand(String core){return stack("wand_willow_"+core+"_double",1);}
 static void run(int i,ServerPlayerEntity p){
  var w=p.getServerWorld();var r=Rules.current;
  if(i==360){
   p.teleport(w,.5,-59,3,0,1);
   var dragon=wand("dragon");var phoenix=wand("phoenix");var unicorn=wand("unicorn");
   var d=WandState.stats(p,dragon,5);var ph=WandState.stats(p,phoenix,5);var u=WandState.stats(p,unicorn,5);
   test("CORES",Math.abs(d.power()/ph.power()-1.25*1.15)<1e-5&&d.chance()==.85&&u.chance()==1&&ph.chance()==.95&&u.ticks()<ph.ticks()&&u.power()<ph.power()&&WandState.stats(p,unicorn,2).power()>WandState.stats(p,phoenix,2).power());
   var failed=new WandState.Stats(10,2,40,1,0);
   var pool=r.misfires;double chance=r.misfireChance;r.misfires=java.util.List.of("incendio");r.misfireChance=1;
   WandState.finish(w,p,dragon,0,failed);
   boolean ball=false;
   for(var e:w.iterateEntities())if(e instanceof net.minecraft.entity.projectile.SmallFireballEntity&&e.getVelocity().distanceTo(p.getRotationVec(1))>.001)ball=true;
   test("MISFIRE",ball&&WandState.mana(p)==95&&WandState.waitTicks(p,0)==20&&WandState.training(p,dragon)==0);
   r.misfires=pool;r.misfireChance=chance;
   test("SHARED",!WandState.allowed(p,0,WandState.stats(p,unicorn,0)));
   p.setStackInHand(Hand.MAIN_HAND,unicorn);
  }else if(i==399){
   test("SELECT",Wand.mode(p.getMainHandStack())==4);
   var s=p.getMainHandStack();s.use(w,p,Hand.MAIN_HAND);
   ((Wand)s.getItem()).usageTick(w,p,s,71900);
   test("CAST",WandState.training(p,s)==1&&Spells.lights.containsKey(p)&&WandState.waitTicks(p,4)==10);
   test("SERVER_LOCK",s.use(w,p,Hand.MAIN_HAND).getResult()==net.minecraft.util.ActionResult.FAIL&&!p.isUsingItem());
  }else if(i==425){
   Wand.cast(w,p,4);
   var item=stack("meteor_caller",1);p.setStackInHand(Hand.MAIN_HAND,item);
   item.use(w,p,Hand.MAIN_HAND);test("CREATIVE_ONLY",!p.isCreative()&&Meteor.active.isEmpty());
   p.changeGameMode(GameMode.CREATIVE);p.teleport(w,28.5,-54,1,0,-14);
   p.getAbilities().flying=true;p.sendAbilitiesUpdate();
   w.setTimeOfDay(4000);w.getChunk(1,2);
  }else if(i==437||i==535){
   if(i==535)w.setTimeOfDay(15000);
   p.teleport(w,28.5,-54,1,0,-14);p.setHeadYaw(0);
   var s=p.getMainHandStack();s.use(w,p,Hand.MAIN_HAND);s.use(w,p,Hand.MAIN_HAND);
   System.out.println("HP_FLIGHT "+i+" "+Meteor.active+" item "+s+" aim "+p.getPitch()+" yaw "+p.getYaw());
   test(i==437?"METEOR_DAY":"METEOR_NIGHT",Meteor.active.size()==1&&s.getCount()==1);
  }else if(i==612){
   test("IMPACT",Meteor.active.isEmpty());
   int ore=0,rock=0;
   for(var q:net.minecraft.util.math.BlockPos.iterate(25,-63,30,31,-59,36)){
    if(w.getBlockState(q).isOf(Magic.blocks.get("stardust_ore")))ore++;
    if(w.getBlockState(q).isOf(Magic.blocks.get("meteorite")))rock++;
   }
   var center=new net.minecraft.util.math.BlockPos(28,-61,33);
   System.out.println("HP_CRATER rock="+rock+" ore="+ore+" center="+w.getBlockState(center));
   test("DEPOSIT",ore==1&&rock>0&&w.isAir(center)&&w.getBlockState(center.down(3)).isOf(net.minecraft.block.Blocks.BEDROCK));
  }
 }
 static void tick(int n,MinecraftClient c){
  var server=c.getServer();
  VisualTest.tick(n,c);
  switch(n){
   case 360,399,425,437,535,612->server.execute(()->run(n,server.getPlayerManager().getPlayerList().get(0)));
   case 377->c.setScreen(new WandUI(false));
   case 386->{c.setScreen(null);WandNet.channel.sendToServer(new WandNet.Select(4));}
   case 403->{
    var p=c.player;
    test("CLIENT_LOCK",p.getMainHandStack().use(c.world,p,Hand.MAIN_HAND).getResult()==net.minecraft.util.ActionResult.FAIL&&!p.isUsingItem());
   }
   case 407->c.setScreen(new WandUI(true){public void tick(){}});
   case 418->c.setScreen(null);
   case 432->c.options.hudHidden=true;
   case 475,575,594,605,610,382,414,395->ScreenshotRecorder.saveScreenshot(c.runDirectory,c.getFramebuffer(),t->{});
   case 1036,1060,1067,1075,1087,1110,1125,1140,1170,1200,1215,1370->server.execute(()->GearTest.run(n,server.getPlayerManager().getPlayerList().get(0)));
   case 1056,1064,1102,1209->ScreenshotRecorder.saveScreenshot(c.runDirectory,c.getFramebuffer(),t->{});
   case 1220,1234,1240,1255,1270,1285,1380->server.execute(()->ImpactTest.run(n,server.getPlayerManager().getPlayerList().get(0)));
   case 1247,1277,1374->ScreenshotRecorder.saveScreenshot(c.runDirectory,c.getFramebuffer(),t->{});
   case 1400->{
    if(new java.io.File(c.runDirectory,"keep.flag").isFile()){
     c.options.hudHidden=false;
     server.execute(()->{
      var p=server.getPlayerManager().getPlayerList().get(0);
      p.stopRiding();p.changeGameMode(GameMode.CREATIVE);
      p.getInventory().selectedSlot=0;
      int i=0;
      for(var s:new ItemStack[]{wand("unicorn"),wand("phoenix"),stack("meteor_caller",1),wand("dragon")})
       p.getInventory().setStack(i++,s);
      Loadout.select(p.getInventory().getStack(0),6,-1);
      Loadout.select(p.getInventory().getStack(1),2,5);
      Loadout.select(p.getInventory().getStack(3),3,4);
      p.getInventory().setStack(7,stack("dark_wizard_spawn_egg",1));
      p.getInventory().setStack(8,stack("watch_spawn_egg",1));
      p.getInventory().setStack(4,stack("broom_oak",1));
      p.getInventory().setStack(5,stack("thestral_spawn_egg",1));p.getInventory().setStack(6,stack("hippogriff_spawn_egg",1));
      WandState.data(p).putDouble("mana",Rules.current.maxMana);
      WandState.data(p).remove("avada");WandState.data(p).putInt("crafted",0);
      p.getAbilities().flying=false;p.sendAbilitiesUpdate();p.teleport(p.getServerWorld(),28.5,-60,6,0,6);p.getServerWorld().setTimeOfDay(4000);
      if(Focus.runCase("herbs")||Focus.runCase("brewing")||Focus.runCase("drain"))if(Focus.enabled())BrewTest.ready(p);
      System.out.println("HP_READY_FOR_PLAY");
     });
    }else c.scheduleStop();
   }
  }
 }
}