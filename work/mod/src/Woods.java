package hp;
import net.minecraft.block.*;
import net.minecraft.item.*;
import net.minecraft.entity.*;
import net.minecraft.entity.vehicle.*;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.registry.*;
import net.minecraft.registry.tag.BlockTags;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.*;
import net.minecraft.util.hit.*;
import net.minecraft.util.math.*;
import net.minecraft.util.math.random.Random;
import net.minecraft.world.*;
import java.util.*;

class Woods {
 static final String[] species={"willow","holly","hawthorn"};
 static final Map<String,EntityType<? extends BoatEntity>> boats=new LinkedHashMap<>();
 static final Map<Block,Block> stripped=new HashMap<>();
 static void add(String k,Block b){Magic.block(k,b);}
 static AbstractBlock.Settings copy(Block b){return AbstractBlock.Settings.copy(b);}
 static void blocks(){
  for(String wood:species){
   String p=wood+"_";
   var planks=new Block(copy(Blocks.OAK_PLANKS));
   add(p+"planks",planks);
   for(String type:List.of("log","wood")){
    var b=new Log();var s=new PillarBlock(copy(Blocks.STRIPPED_OAK_LOG));
    add(p+type,b);add("stripped_"+p+type,s);stripped.put(b,s);
   }
   add(p+"leaves",new LeavesBlock(copy(Blocks.OAK_LEAVES)));
   add(p+switch(wood){case "holly"->"berry_leaves";case "willow"->"fronds";default->"blossom_leaves";},new LeavesBlock(copy(Blocks.OAK_LEAVES)));
   add(p+"sapling",new Sapling(wood));
   add(p+"slab",new SlabBlock(copy(Blocks.OAK_SLAB)));
   add(p+"stairs",new StairsBlock(planks::getDefaultState,copy(Blocks.OAK_STAIRS)));
   add(p+"fence",new FenceBlock(copy(Blocks.OAK_FENCE)));
   add(p+"fence_gate",new FenceGateBlock(copy(Blocks.OAK_FENCE_GATE),WoodType.OAK));
   add(p+"door",new DoorBlock(copy(Blocks.OAK_DOOR),BlockSetType.OAK){});
   add(p+"trapdoor",new TrapdoorBlock(copy(Blocks.OAK_TRAPDOOR),BlockSetType.OAK){});
   add(p+"button",new ButtonBlock(copy(Blocks.OAK_BUTTON),BlockSetType.OAK,30,true){});
   add(p+"pressure_plate",new PressurePlateBlock(PressurePlateBlock.ActivationRule.EVERYTHING,copy(Blocks.OAK_PRESSURE_PLATE),BlockSetType.OAK){});
  }
 }
 static class Log extends PillarBlock{
  Log(){super(copy(Blocks.OAK_LOG));}
  public BlockState getToolModifiedState(BlockState state,ItemUsageContext context,net.minecraftforge.common.ToolAction action,boolean simulate){
   if(action==net.minecraftforge.common.ToolActions.AXE_STRIP&&context.getStack().canPerformAction(action))
    return stripped.get(this).getDefaultState().with(AXIS,state.get(AXIS));
   return super.getToolModifiedState(state,context,action,simulate);
  }
 }
 static class Sapling extends SaplingBlock{
  final String wood;
  Sapling(String s){super(new net.minecraft.block.sapling.OakSaplingGenerator(),copy(Blocks.OAK_SAPLING));wood=s;}
  // Keep the vanilla light test, random tick probability, bone-meal roll and two stages.
  public void generate(ServerWorld w,BlockPos pos,BlockState state,Random r){
   if(state.get(STAGE)==0){w.setBlockState(pos,state.with(STAGE,1),4);return;}
   if(!w.getBlockState(pos.down()).isIn(BlockTags.DIRT))return;
   int first=r.nextInt(3),rot=r.nextInt(4),stretch=r.nextInt(3);boolean mirror=r.nextBoolean();
   for(int t=0;t<3;t++){
    if(growTree(w,pos,wood,(first+t)%3+1,rot,mirror,stretch))return;
   }
  }
 }
 static boolean growTree(ServerWorld w,BlockPos pos,String wood,int variant,int rot,boolean mirror,int stretch){
  Map<BlockPos,BlockState> shape=new LinkedHashMap<>();
  for(String line:Magic.lines("trees/"+wood+"_"+variant+".txt")){
   String[] f=line.split(" ");int x=Integer.parseInt(f[0]),y=Integer.parseInt(f[1]),z=Integer.parseInt(f[2]);
   if(mirror)x=-x;
   for(int i=0;i<rot;i++){int a=x;x=z;z=-a;}
   BlockState b=Magic.blocks.get(f[3]).getDefaultState();
   for(int j=y==0?0:stretch;j<=stretch;j++)shape.put(pos.add(x,y+j,z),b);
  }
  if(!shape.containsKey(pos))return false;
  // Reject unsupported, clipped or obstructed trees before writing any cells.
  for(var entry:shape.entrySet()){
   BlockPos q=entry.getKey();
   if(!w.isInBuildLimit(q)||!w.getWorldBorder().contains(q)||!w.isChunkLoaded(q))return false;
   BlockState old=w.getBlockState(q);
   if(!q.equals(pos)&&!old.isAir()&&!old.isIn(BlockTags.LEAVES)&&!(old.isReplaceable()&&old.getFluidState().isEmpty()))return false;
   if(!entry.getValue().contains(LeavesBlock.DISTANCE)&&!w.getOtherEntities(null,new Box(q)).isEmpty())return false;
  }
  // Compute vanilla leaf distances from the generated wood. Retain designed long fronds.
  Set<BlockPos> edge=new HashSet<>(),leaves=new HashSet<>();
  shape.forEach((q,s)->{if(s.contains(LeavesBlock.DISTANCE))leaves.add(q);else edge.add(q);});
  for(int distance=1;distance<7;distance++){
   Set<BlockPos> next=new HashSet<>();
   for(BlockPos q:edge)for(Direction d:Direction.values()){
    BlockPos dest=q.offset(d);
    if(leaves.remove(dest)){shape.put(dest,shape.get(dest).with(LeavesBlock.DISTANCE,distance));next.add(dest);}
   }
   edge.clear();edge.addAll(next);
  }
  for(BlockPos q:leaves)shape.put(q,shape.get(q).with(LeavesBlock.PERSISTENT,true));
  shape.forEach((q,s)->w.setBlockState(q,s,Block.NOTIFY_LISTENERS));
  return true;
 }
 static void entities(){
  for(String s:species)for(boolean chest:new boolean[]{false,true}){
   String id=s+(chest?"_chest_boat":"_boat");
   var b=EntityType.Builder.<BoatEntity>create((t,w)->chest?new Carrier(t,w):new Skiff(t,w),SpawnGroup.MISC)
     .setDimensions(1.375f,.5625f).maxTrackingRange(10).build("mc_hp:"+id);
   boats.put(id,Registry.register(Registries.ENTITY_TYPE,Magic.id(id),b));
  }
 }
 static Item boatItem(Entity e){return Magic.items.get(Registries.ENTITY_TYPE.getId(e.getType()).getPath());}
 static class Skiff extends BoatEntity{
  Skiff(EntityType<? extends BoatEntity> t,World w){super(t,w);}
  public Item asItem(){return boatItem(this);}
 }
 static class Carrier extends ChestBoatEntity{
  Carrier(EntityType<? extends BoatEntity> t,World w){super(t,w);}
  public Item asItem(){return boatItem(this);}
 }
 static class Vessel extends Item{
  final String id;
  Vessel(String id){super(new Settings().maxCount(1));this.id=id;}
  public TypedActionResult<ItemStack> use(World w,PlayerEntity p,Hand hand){
   var stack=p.getStackInHand(hand);
   var hit=raycast(w,p,RaycastContext.FluidHandling.ANY);
   if(hit.getType()!=HitResult.Type.BLOCK||!w.canPlayerModifyAt(p,hit.getBlockPos()))return TypedActionResult.pass(stack);
   var ship=boats.get(id).create(w);ship.setPosition(hit.getPos());ship.setYaw(p.getYaw());
   if(!w.isSpaceEmpty(ship))return TypedActionResult.fail(stack);
   if(!w.isClient&&w.spawnEntity(ship)&&!p.isCreative())stack.decrement(1);
   return TypedActionResult.success(stack,w.isClient);
  }
 }
}