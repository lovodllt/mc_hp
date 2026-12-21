package hp;

import net.minecraft.block.*;
import net.minecraft.item.ItemPlacementContext;
import net.minecraft.state.StateManager;
import net.minecraft.state.property.Properties;
import net.minecraft.util.BlockMirror;
import net.minecraft.util.BlockRotation;
import net.minecraft.util.math.*;
import net.minecraft.util.shape.VoxelShape;
import net.minecraft.world.*;

final class Decoration extends Block {
 enum Mount { FLOOR, WALL, CEILING }
 private final Mount mount;
 private final double height;
 static void register(){
  for(String row:Magic.lines("decor.tsv")){
   String[] f=row.split("\t");
   Magic.block(f[0],new Decoration(Mount.valueOf(f[1]),Double.parseDouble(f[2]),Integer.parseInt(f[3])));
  }
 }
 private Decoration(Mount mount,double height,int light){
  super(Settings.copy(Blocks.OAK_PLANKS).nonOpaque().noCollision().strength(.7f).luminance(s->light));
  this.mount=mount;this.height=height;
  setDefaultState(getDefaultState().with(Properties.HORIZONTAL_FACING,Direction.SOUTH));
 }
 protected void appendProperties(StateManager.Builder<Block,BlockState> b){b.add(Properties.HORIZONTAL_FACING);}
 public BlockState getPlacementState(ItemPlacementContext ctx){
  Direction face=ctx.getHorizontalPlayerFacing().getOpposite();
  if(mount==Mount.WALL&&ctx.getSide().getAxis().isHorizontal())face=ctx.getSide();
  return getDefaultState().with(Properties.HORIZONTAL_FACING,face);
 }
 private Direction support(BlockState state){
  return switch(mount){
   case CEILING->Direction.UP;
   case WALL->state.get(Properties.HORIZONTAL_FACING).getOpposite();
   case FLOOR->Direction.DOWN;
  };
 }
 public boolean canPlaceAt(BlockState state,WorldView w,BlockPos pos){
  var d=support(state);var q=pos.offset(d);
  return w.getBlockState(q).isSideSolidFullSquare(w,q,d.getOpposite());
 }
 public BlockState getStateForNeighborUpdate(BlockState state,Direction side,BlockState neighbor,WorldAccess w,BlockPos p,BlockPos q){
  if(side==support(state)&&!canPlaceAt(state,w,p))return Blocks.AIR.getDefaultState();
  return super.getStateForNeighborUpdate(state,side,neighbor,w,p,q);
 }
 public VoxelShape getOutlineShape(BlockState state,BlockView w,BlockPos pos,ShapeContext context){
  if(mount==Mount.WALL)return Fireplace.shape(state.get(Properties.HORIZONTAL_FACING),.5,1,8,15.5,height,16);
  return createCuboidShape(1,0,1,15,height,15);
 }
 public BlockState rotate(BlockState s,BlockRotation r){return s.with(Properties.HORIZONTAL_FACING,r.rotate(s.get(Properties.HORIZONTAL_FACING)));}
 public BlockState mirror(BlockState s,BlockMirror m){return rotate(s,m.getRotation(s.get(Properties.HORIZONTAL_FACING)));}
}