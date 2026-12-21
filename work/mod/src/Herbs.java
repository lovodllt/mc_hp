package hp;
import java.util.Set;
import net.minecraft.block.*;
import net.minecraft.entity.*;
import net.minecraft.entity.effect.*;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.fluid.*;
import net.minecraft.item.*;
import net.minecraft.registry.tag.*;
import net.minecraft.sound.*;
import net.minecraft.util.*;
import net.minecraft.util.hit.BlockHitResult;
import net.minecraft.util.math.*;
import net.minecraft.util.shape.VoxelShape;
import net.minecraft.world.*;
import net.minecraftforge.event.entity.SpawnPlacementRegisterEvent;
import static hp.Workshop.*;

final class Herbs {
 static final Set<String> plants=Set.of("fluxweed","wild_fluxweed","wild_gillyweed","tentacula","devils_snare");
 static void blocks(){
  Magic.block("fluxweed",new Fluxweed());
  for(String k:plants.stream().sorted().toList())if(!k.equals("fluxweed"))Magic.block(k,k.equals("devils_snare")?new Snare.Centre():new Wild(k));
  Magic.block("snare_runner",new Snare.Runner());
 }
 static void items(){
  Magic.add("fluxweed_seeds",new AliasedBlockItem(Magic.blocks.get("fluxweed"),new Item.Settings()));
  for(String k:new String[]{"fluxweed_sprig","tentacula_leaf","snare_fibre","ashwinder_egg"})Magic.add(k,new Item(new Item.Settings()));
  Magic.add("gillyweed",new Item(new Item.Settings().food(new FoodComponent.Builder().alwaysEdible().hunger(1).saturationModifier(.1f).build())){
   public ItemStack finishUsing(ItemStack stack,World w,LivingEntity user){
    if(!w.isClient)for(var effect:new StatusEffect[]{StatusEffects.WATER_BREATHING,StatusEffects.DOLPHINS_GRACE})
     user.addStatusEffect(new StatusEffectInstance(effect,Rules.current.gillyTicks));
    return super.finishUsing(stack,w,user);
   }
  });
 }
 static void spawns(SpawnPlacementRegisterEvent e){
  for(String id:new String[]{"ashwinder","horklump"})
   e.register(Magic.types.get(id),SpawnRestriction.Location.ON_GROUND,Heightmap.Type.MOTION_BLOCKING_NO_LEAVES,
    (type,w,reason,pos,rng)->{
     if(id.equals("horklump"))return w.getBlockState(pos.down()).isIn(BlockTags.DIRT);
     if(w.getDifficulty()==Difficulty.PEACEFUL)return false;
     for(BlockPos q:BlockPos.iterate(pos.add(-4,-2,-4),pos.add(4,2,4))){
      var s=w.getBlockState(q);
      if(s.isIn(BlockTags.FIRE)||s.getFluidState().isIn(FluidTags.LAVA)||s.contains(Brewing.BURNER)&&s.get(Brewing.BURNER)>0)return true;
     }
     return false;
    },SpawnPlacementRegisterEvent.Operation.REPLACE);
 }
 static void pick(World w,BlockPos pos,PlayerEntity p,String key){
  give(p,key,key.equals("fluxweed_sprig")&&w.isNight()&&w.getMoonPhase()==0?2:1);
  w.playSound(null,pos,SoundEvents.BLOCK_SWEET_BERRY_BUSH_PICK_BERRIES,SoundCategory.BLOCKS,.85f,1);
 }
 static class Fluxweed extends CropBlock {
  Fluxweed(){super(Settings.copy(Blocks.WHEAT));}
  protected ItemConvertible getSeedsItem(){return item("fluxweed_seeds");}
  public ActionResult onUse(BlockState s,World w,BlockPos pos,PlayerEntity p,Hand hand,BlockHitResult hit){
   if(!p.getStackInHand(hand).isEmpty())return ActionResult.PASS;
   if(!w.isClient&&isMature(s)){
    pick(w,pos,p,"fluxweed_sprig");w.setBlockState(pos,withAge(1),Block.NOTIFY_LISTENERS);
   }
   return ActionResult.SUCCESS;
  }
 }
 static class Wild extends PlantBlock {
  final String kind;
  Wild(String k){super(Settings.copy(Blocks.FERN).strength(.4f).nonOpaque().dropsNothing());kind=k;}
  boolean water(){return kind.equals("wild_gillyweed");}
  boolean net(){return kind.equals("devils_snare");}
  boolean thorn(){return kind.equals("tentacula");}
  protected boolean canPlantOnTop(BlockState floor,BlockView w,BlockPos pos){
   return water()||net()?floor.isSideSolidFullSquare(w,pos,Direction.UP):super.canPlantOnTop(floor,w,pos);
  }
  public boolean canPlaceAt(BlockState s,WorldView w,BlockPos pos){
   if(water()&&!w.getFluidState(pos).isOf(Fluids.WATER))return false;
   return canPlantOnTop(w.getBlockState(pos.down()),w,pos.down());
  }
  public FluidState getFluidState(BlockState s){return water()?Fluids.WATER.getStill(false):super.getFluidState(s);}
  public BlockState getStateForNeighborUpdate(BlockState s,Direction side,BlockState other,WorldAccess w,BlockPos pos,BlockPos q){
   if(water())w.scheduleFluidTick(pos,Fluids.WATER,Fluids.WATER.getTickRate(w));
   if(!canPlaceAt(s,w,pos))return (water()?Blocks.WATER:Blocks.AIR).getDefaultState();
   return s;
  }
  public VoxelShape getOutlineShape(BlockState s,BlockView w,BlockPos pos,ShapeContext ctx){return Block.createCuboidShape(1,0,1,15,net()?8:15,15);}
  public void onEntityCollision(BlockState s,World w,BlockPos pos,Entity e){
   if(!(e instanceof LivingEntity u)||e.isSpectator()||u instanceof PlayerEntity p&&p.isCreative())return;
   if(thorn())u.slowMovement(s,new Vec3d(.46,.86,.46));
   if(w.isClient)return;
   if(thorn()&&!u.hasStatusEffect(StatusEffects.POISON)){
    u.damage(w.getDamageSources().sweetBerryBush(),2);
    u.addStatusEffect(new StatusEffectInstance(StatusEffects.POISON,Rules.current.venomTicks));
   }
  }
  public ActionResult onUse(BlockState s,World w,BlockPos pos,PlayerEntity p,Hand hand,BlockHitResult hit){
   var in=p.getStackInHand(hand);
   if(thorn()){
    if(!in.isOf(Items.SHEARS))return ActionResult.PASS;
   }else if(!in.isEmpty())return ActionResult.PASS;
   if(!w.isClient){
    if(!p.isCreative()&&!in.isEmpty())in.damage(1,p,x->x.sendToolBreakStatus(hand));
    pick(w,pos,p,water()?"gillyweed":thorn()?"tentacula_leaf":"fluxweed_sprig");
    w.setBlockState(pos,(water()?Blocks.WATER:Blocks.AIR).getDefaultState());
   }
   return ActionResult.SUCCESS;
  }
 }
}