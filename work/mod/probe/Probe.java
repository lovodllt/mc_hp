package hp;
import net.minecraft.client.gui.screen.TitleScreen;
import net.minecraft.client.util.ScreenshotRecorder;
import net.minecraft.world.*;
import net.minecraft.world.level.LevelInfo;
import net.minecraft.resource.DataConfiguration;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.world.gen.*;
import net.minecraft.item.ItemStack;
import net.minecraft.util.math.BlockPos;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.block.Blocks;
import net.minecraft.util.Hand;
@net.minecraftforge.fml.common.Mod.EventBusSubscriber(modid="mc_hp",value=net.minecraftforge.api.distmarker.Dist.CLIENT)
public class Probe{
 static Probe runner=new Probe();
 @net.minecraftforge.eventbus.api.SubscribeEvent
 public static void run(net.minecraftforge.event.TickEvent.ClientTickEvent e){if(e.phase==net.minecraftforge.event.TickEvent.Phase.END) runner.tick(net.minecraft.client.MinecraftClient.getInstance());}
 int n;boolean started;boolean check=new java.io.File("check.flag").exists();boolean showcase=new java.io.File("showcase.flag").exists();
 void setup(ServerPlayerEntity p){
  ServerWorld w=p.getServerWorld();w.setTimeOfDay(1000);
  for(var e:w.iterateEntities())if(e instanceof Beast)e.discard();
  w.getGameRules().get(GameRules.DO_MOB_SPAWNING).set(false,w.getServer());
  for(int i=-13;i<=13;i++)for(int j=-7;j<=15;j++)w.setBlockState(new BlockPos(i,-60,j),Blocks.SMOOTH_STONE.getDefaultState());
  p.teleport(w,.5,-59,-.35,0,7);p.getInventory().clear();
  int i=0;
  for(String s:new String[]{"wand_hawthorn_phoenix_double","wand_willow_unicorn_single","wand_holly_dragon_none","butterbeer","broom_oak","cauldron","fireworks","puffskein_spawn_egg","yueyue_spawn_egg"})p.getInventory().setStack(i++,new ItemStack(Magic.items.get(s)));
  i=0;
  for(String k:new String[]{"thestral","mooncalf","puffskein","pygmy_puff_pink","yueyue","niffler","dark_wizard","hippogriff"}){
   Beast b=Magic.types.get(k).create(w);
   double x=new double[]{5.6,3.35,2.12,1.20,.05,-1.36,-2.65,-5.15}[i];
   b.refreshPositionAndAngles(x,-59,(i==0||i==7)?8:i==1||i==6?5.8:4.15,180,0);b.setAiDisabled(true);b.setHeadYaw(180);b.setBodyYaw(180);w.spawnEntity(b);i++;
  }
  w.setBlockState(new BlockPos(3,-59,4),Magic.blocks.get("cauldron").getDefaultState());
  for(String tree:new String[]{"willow","hawthorn","holly"}){
   int tx=tree.equals("willow")?7:tree.equals("holly")?-6:0;
   for(String line:Magic.lines("trees/"+tree+"_1.txt")){
     String[] f=line.split(" ");
     w.setBlockState(new BlockPos(tx+Integer.parseInt(f[0]),-59+Integer.parseInt(f[1]),14+Integer.parseInt(f[2])),Magic.blocks.get(f[3]).getDefaultState());
   }
  }
  System.out.println("HP_PROBE_WORLD_OK "+Magic.items.size()+" "+Magic.types.size());
 }
 void tick(net.minecraft.client.MinecraftClient c){
  if(!started&&c.currentScreen instanceof TitleScreen&&c.getOverlay()==null){
   started=true;String id=check&&Focus.enabled()?"Focus":check?"Retest":showcase?"Workshop":"Verify";
   if(new java.io.File(c.runDirectory,"saves/"+id+"/level.dat").isFile())c.createIntegratedServerLoader().start(c.currentScreen,id);
   else c.createIntegratedServerLoader().createAndStart(id,new LevelInfo(showcase?"魔杖试验场":id,GameMode.CREATIVE,false,Difficulty.NORMAL,true,new GameRules(),DataConfiguration.SAFE_MODE),new GeneratorOptions(1234567,false,false),m->m.get(RegistryKeys.WORLD_PRESET).get(WorldPresets.FLAT).createDimensionsRegistryHolder());
  }
  if(c.player==null||c.world==null||c.getServer()==null)return;
  ++n;
  if(check&&Focus.enabled()){Focus.tick(n,c);return;}
  if(check){if(n==25){for(var k:Magic.items.keySet())if(Magic.cores.containsKey(k)||k.startsWith("broom_")||k.equals("butterbeer")||k.equals("fireworks"))Rig.get(k);for(var k:Magic.types.keySet())Rig.get(k);System.out.println("HP_RIGS "+Rig.cache.size());}if(n==65||n==86||n==96||n==112||n==141||n==160||n==175||n==210||n==235||n==254||n==263||n==297||n==352){int i=n;var server=c.getServer();server.execute(()->Checks.step(i,server.getPlayerManager().getPlayerList().get(0)));}if(n==200)c.options.hudHidden=true;if(n==203)ScreenshotRecorder.saveScreenshot(c.runDirectory,c.getFramebuffer(),t->{});if(n==205)c.options.hudHidden=false;if(n==268)c.options.hudHidden=true;if(n==289)ScreenshotRecorder.saveScreenshot(c.runDirectory,c.getFramebuffer(),t->{});if(n==293)c.options.hudHidden=false;if(n>=360)CastingTest.tick(n,c);return;}
  if(n==25){
   var server=c.getServer();server.execute(()->{var p=server.getPlayerManager().getPlayerList().get(0);if(showcase)Showcase.create(p);else setup(p);});
  }
  if(n==99||n==129||n==157||n==190)ScreenshotRecorder.saveScreenshot(c.runDirectory,c.getFramebuffer(),t->{});
  if(showcase&&n==135){
   var server=c.getServer();server.execute(()->{
    var p=server.getPlayerManager().getPlayerList().get(0);var w=p.getServerWorld();
    var pos=Showcase.at(-3,0,-3);
    w.getBlockState(pos).onUse(w,p,Hand.MAIN_HAND,new net.minecraft.util.hit.BlockHitResult(pos.toCenterPos(),net.minecraft.util.math.Direction.UP,pos,false));
    Bench h=(Bench)p.currentScreenHandler;
    for(int i:new int[]{23,26,27})h.quickMove(p,i-6);
    System.out.println("HP_BENCH "+h.result());h.sendContentUpdates();
   });
  }
  if(showcase&&n==196)c.player.closeHandledScreen();
  if(n==145&&!showcase){
   var server=c.getServer();server.execute(()->{var p=server.getPlayerManager().getPlayerList().get(0);Wand.cast(p.getServerWorld(),p,2);});
  }
  if(n==205)c.scheduleStop();
 }
}
