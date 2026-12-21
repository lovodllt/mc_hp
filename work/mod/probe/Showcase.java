package hp;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.*;
import net.minecraft.world.*;
import net.minecraft.item.*;
import net.minecraft.entity.*;
import net.minecraft.block.*;
public class Showcase{
 static BlockPos at(int x,int y,int z){return new BlockPos(x,y-59,z);}
 static void place(ServerWorld w,int x,int y,int z,Block b){w.setBlockState(at(x,y,z),b.getDefaultState());}
 static void specimen(ServerWorld w,String k,double x,double z,float yaw){
  Beast b=Magic.types.get(k).create(w);b.refreshPositionAndAngles(x,-59,z,yaw,0);b.setAiDisabled(true);b.setHeadYaw(yaw);b.setBodyYaw(yaw);b.setInvulnerable(true);b.setSilent(true);w.spawnEntity(b);
 }
 static void create(ServerPlayerEntity p){
  ServerWorld w=p.getServerWorld();w.setTimeOfDay(2100);w.setSpawnPos(at(0,0,-1),0);
  for(var rule:java.util.List.of(GameRules.DO_MOB_SPAWNING,GameRules.DO_WEATHER_CYCLE,GameRules.DO_DAYLIGHT_CYCLE,GameRules.DO_MOB_GRIEFING))w.getGameRules().get(rule).set(false,w.getServer());
  w.getGameRules().get(GameRules.ANNOUNCE_ADVANCEMENTS).set(false,w.getServer());
  w.getGameRules().get(GameRules.SPAWN_RADIUS).set(0,w.getServer());
  for(var e:w.iterateEntities())if(e instanceof net.minecraft.entity.mob.MobEntity)e.discard();
  for(int x=-16;x<=16;x++)for(int z=-18;z<=22;z++){
   int a=Math.abs(x),b=Math.abs(z-2);
   if(a+b>30)continue;
   Block floor=Blocks.GRASS_BLOCK;
   if(a<=11&&b<=11){
    floor=Blocks.SMOOTH_STONE;
    int q=Math.max(a,b);
    if(q==11||q==10||a==7||b==7)floor=Blocks.POLISHED_DEEPSLATE;
    if((q==10||q==7)&&(a%5==0&&b%5==0||a==b||x==0||b==0))floor=Blocks.GOLD_BLOCK;
    if(q<7&&(a+b==6||a+b==7))floor=Blocks.STONE_BRICKS;
   }
   place(w,x,-1,z,floor);
  }
  for(int x:new int[]{-10,10})for(int z:new int[]{-8,2,12}){
   place(w,x,0,z,Blocks.CHISELED_STONE_BRICKS);
   for(int y=1;y<=3;y++)place(w,x,y,z,Blocks.DARK_OAK_FENCE);
   place(w,x,4,z,Blocks.LANTERN);
  }
  for(int i=0;i<9;i++){
   String species=new String[]{"willow","hawthorn","holly"}[i%3];
   int ox=new int[]{11,0,-11,15,15,15,-15,-15,-15}[i],oz=new int[]{17,18,17,6,-4,-14,6,-4,-14}[i];
   for(String line:Magic.lines("trees/"+species+"_"+(i/3+1)+".txt")){
    String[] f=line.split(" ");
    BlockState st=Magic.blocks.get(f[3]).getDefaultState();
    if(st.contains(LeavesBlock.PERSISTENT))st=st.with(LeavesBlock.PERSISTENT,true);
    w.setBlockState(at(ox+Integer.parseInt(f[0]),Integer.parseInt(f[1]),oz+Integer.parseInt(f[2])),st);
   }
  }
  for(int x:new int[]{-4,4}){
   place(w,x,0,10,Blocks.CHISELED_STONE_BRICKS);place(w,x,1,10,Blocks.LANTERN);
  }
  Expansion.setup(p);
  p.teleport(w,.5,-59,-1,0,7);p.getInventory().clear();p.getInventory().selectedSlot=0;
  int i=0;
  for(String s:new String[]{"wand_hawthorn_phoenix_double","wand_willow_unicorn_single","wand_holly_dragon_none","butterbeer","broom_oak","cauldron","fireworks","puffskein_spawn_egg","yueyue_spawn_egg","thestral_spawn_egg","hippogriff_spawn_egg","willow_sapling","hawthorn_sapling","holly_sapling","werewolf_spawn_egg","wraith_spawn_egg","dark_wizard_spawn_egg","mimic_spawn_egg","mooncalf_spawn_egg","niffler_spawn_egg","pygmy_puff_pink_spawn_egg","pygmy_puff_purple_spawn_egg"})p.getInventory().setStack(i++,new ItemStack(Magic.items.get(s)));
  specimen(w,"thestral",6.5,7.5,162);specimen(w,"hippogriff",-5.4,7.5,205);
  specimen(w,"mooncalf",3.35,5.9,171);specimen(w,"dark_wizard",-2.6,5.9,196);
  specimen(w,"puffskein",2.22,3.9,172);specimen(w,"pygmy_puff_pink",1.49,3.72,173);
  specimen(w,"pygmy_puff_purple",1,3.64,180);
  specimen(w,"yueyue",.0,4.16,180);specimen(w,"niffler",-1.37,4.8,186);
  place(w,4,0,4,Magic.blocks.get("cauldron"));
  String[] others={"apothecary","librarian","watch","coinpine","mimic","werewolf","wraith"};
  for(int q=0;q<others.length;q++)specimen(w,others[q],-8.5,8-2*q,-90);
  for(int x=4;x<9;x++)for(int h=0;h<3;h++)place(w,x,h,-7,Blocks.STONE_BRICKS);
  for(int x:new int[]{4,6,8}){
   var dummy=EntityType.HUSK.create(w);dummy.refreshPositionAndAngles(x+.5,-59,-5,0,0);dummy.setAiDisabled(true);dummy.setSilent(true);dummy.setPersistent();dummy.equipStack(EquipmentSlot.MAINHAND,new ItemStack(Items.IRON_SWORD));w.spawnEntity(dummy);
  }
  for(String s:new String[]{"wand_bench","willow_planks","unicorn","dragon","phoenix","brass_ring","ledger","sickle","mandrake_seeds","earmuffs","cutting_board","mortar","pestle","mandrake_root"})
   p.getInventory().setStack(i++,new ItemStack(Workshop.item(s),s.equals("sickle")?17:s.equals("brass_ring")?2:s.equals("willow_planks")?8:1));
  place(w,-3,0,-3,Magic.blocks.get("wand_bench"));
  place(w,-8,0,-4,Magic.blocks.get("willow_sign"));
  var sign=(net.minecraft.block.entity.SignBlockEntity)w.getBlockEntity(at(-8,0,-4));
  sign.setText(sign.getFrontText().withMessage(1,net.minecraft.text.Text.literal("草药工坊")),true);
  place(w,-8,3,-5,Magic.blocks.get("holly_planks"));
  place(w,-8,2,-5,Magic.blocks.get("holly_hanging_sign"));
  place(w,-8,0,-5,Magic.blocks.get("hawthorn_fence"));
  place(w,-8,1,-5,Magic.blocks.get("hawthorn_fence"));
  int col=-7;
  for(String s:new String[]{"potion_shelf","cutting_board","mortar","ledger","scroll_stack","candle_cluster","brass_lantern"}){
   place(w,col,0,-5,Magic.blocks.get("hawthorn_planks"));place(w,col++,1,-5,Magic.blocks.get(s));
  }
  for(int x=-7;x<=-4;x++)for(int z=-3;z<=-2;z++){
   w.setBlockState(at(x,-1,z),Blocks.FARMLAND.getDefaultState().with(FarmlandBlock.MOISTURE,7));
   w.setBlockState(at(x,0,z),Magic.blocks.get("mandrake").getDefaultState().with(CropBlock.AGE,(x+7)*2+z+3));
  }
  place(w,-6,-1,-4,Blocks.WATER);
  System.out.println("SHOWCASE_READY");
 }
}