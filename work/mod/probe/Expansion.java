package hp;

import net.minecraft.block.*;
import net.minecraft.item.*;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.util.*;
import net.minecraft.util.hit.BlockHitResult;
import net.minecraft.util.math.*;
import net.minecraft.world.GameMode;
import static hp.Checks.*;
import static hp.Showcase.at;

class Expansion {
 static BlockPos station(int i){return at((i-1)*4,0,-16);}
 static boolean place(ServerPlayerEntity p,String k,BlockPos q,Direction side){
  var w=p.getServerWorld();var floor=q.offset(side.getOpposite());
  var held=stack(k,1);p.setStackInHand(Hand.MAIN_HAND,held);
  var hit=new BlockHitResult(floor.toCenterPos().add(side.getOffsetX()*.5,side.getOffsetY()*.5,side.getOffsetZ()*.5),side,floor,false);
  var item=(BlockItem)held.getItem();
  return item.place(new ItemPlacementContext(p,Hand.MAIN_HAND,held,hit)).isAccepted()&&w.getBlockState(q).isOf(item.getBlock());
 }
 static void setup(ServerPlayerEntity p){
  var w=p.getServerWorld();
  for(int x=-10;x<=10;x++)for(int z=-18;z<=-10;z++)w.setBlockState(at(x,-1,z),Blocks.STONE_BRICKS.getDefaultState());
  p.teleport(w,.5,-59,-12,180,1);p.setHeadYaw(180);
  int total=0;
  for(int i=0;i<3;i++){
   BlockPos root=station(i);
   if(!place(p,Minerals.hearths[i],root,Direction.UP))continue;
   for(int j=0;j<9;j++)if(w.getBlockState(Fireplace.cell(root,Direction.SOUTH,j)).isOf(Magic.blocks.get(Minerals.hearths[i])))total++;
   var permit=stack("floo_permit",1);
   permit.setCustomName(net.minecraft.text.Text.literal(new String[]{"乡村","学院","贵族"}[i]));
   p.setStackInHand(Hand.MAIN_HAND,permit);use(p,root.up());
  }
  test("HEARTHS",total==27&&Fireplace.Network.of(w).entries.size()==3);
  int n=0,placed=0;
  for(String row:Magic.lines("decor.tsv")){
   String[] fields=row.split("\t");int x=n%4*2-3;
   BlockPos q=at(x,1,24+(n/4)*3);var side=switch(fields[1]){case "WALL"->Direction.SOUTH;case "CEILING"->Direction.DOWN;default->Direction.UP;};
   w.setBlockState(q.offset(side.getOpposite()),Blocks.SMOOTH_STONE.getDefaultState());
   if(place(p,fields[0],q,side))placed++;n++;
  }
  test("PLACEMENT",placed==12);
  for(int i=0;i<5;i++){
   String ore=i<4?Minerals.ores[i]:"stardust";int x=(i-2)*2;
   w.setBlockState(at(x,0,-18),Magic.blocks.get(ore+"_block").getDefaultState());
   w.setBlockState(at(x,1,-18),Magic.blocks.get(ore+"_ore").getDefaultState());
  }
  p.getInventory().clear();
 }
 static void start(ServerPlayerEntity p){
  var w=p.getServerWorld();var net=Fireplace.Network.of(w);
  test("SAVED_STOPS",net.entries.size()==3&&net.entries.get(station(1)).name().equals("学院"));
  int drops=0;
  for(int i=0;i<5;i++){
   String k=new String[]{"raw_amber","raw_moonsilver","dragonfire_crystal","shadow_crystal","stardust"}[i];
   var q=at((i-2)*2,1,-18);var s=w.getBlockState(q);var tool=new ItemStack(Items.DIAMOND_PICKAXE);
   if(tool.isSuitableFor(s)&&Block.getDroppedStacks(s,w,q,null,p,tool).stream().anyMatch(e->e.isOf(Workshop.item(k))))drops++;
  }
  test("MINING",drops==5);
  test("SMELTING",w.getRecipeManager().get(Magic.id("moonsilver_smelting")).isPresent()&&w.getRecipeManager().get(Magic.id("moonsilver_blasting")).isPresent());
  p.teleport(w,.5,-59,-10.5,180,2);p.changeGameMode(GameMode.SURVIVAL);p.getInventory().clear();
  BlockPos from=station(1),to=station(0);
  use(p,from);
  p.setStackInHand(Hand.MAIN_HAND,stack("floo_powder",2));
  w.setBlockState(to.south(),Blocks.STONE.getDefaultState());use(p,from);
  test("BLOCKED_EXIT",net.trips.isEmpty()&&p.getMainHandStack().getCount()==2);
  w.removeBlock(to.south(),false);use(p,from);
  test("GREEN",w.getBlockState(from).get(Fireplace.GREEN)&&net.trips.containsKey(from));
 }
 static void enter(ServerPlayerEntity p){
  var q=station(1);p.teleport(p.getServerWorld(),q.getX()+.5,q.getY()+.125,q.getZ()+.52,180,0);
 }
 static void finish(ServerPlayerEntity p){
  var w=p.getServerWorld();var q=station(0).south();
  System.out.println("HP_TRAVEL "+p.getPos()+" "+p.getMainHandStack());
  test("FLOO",p.getBlockPos().equals(q)&&p.getMainHandStack().getCount()==1&&!w.getBlockState(station(1)).get(Fireplace.GREEN));
  var remove=station(2);w.breakBlock(remove.up(2).east(),true,p);
  int count=0;
  for(int i=0;i<9;i++)if(w.getBlockState(Fireplace.cell(remove,Direction.SOUTH,i)).isAir())count++;
  test("UNLINK",count==9&&!Fireplace.Network.of(w).entries.containsKey(remove));
 }
}