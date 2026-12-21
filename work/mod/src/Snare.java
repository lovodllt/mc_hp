package hp;
import net.minecraft.block.*;
import net.minecraft.block.entity.*;
import net.minecraft.entity.*;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.Items;
import net.minecraft.registry.*;
import net.minecraft.state.StateManager;
import net.minecraft.state.property.IntProperty;
import net.minecraft.util.*;
import net.minecraft.util.hit.BlockHitResult;
import net.minecraft.util.math.*;
import net.minecraft.world.*;
import java.util.Set;

// Only the centre ticks. Each runner remembers which root owns it.
class Snare extends Herbs.Wild {
 static final IntProperty SLOT=IntProperty.of("slot",0,7);
 static final int[] DX={1,1,0,-1,-1,-1,0,1,0},DZ={0,1,1,1,0,-1,-1,-1,0};
 static BlockEntityType<Root> type;
 static void register(){
  type=Registry.register(Registries.BLOCK_ENTITY_TYPE,Magic.id("snare_root"),
   new BlockEntityType<Root>(Root::new,Set.of(Magic.blocks.get("devils_snare")),null));
 }
 Snare(){super("devils_snare");}
 static class Centre extends Snare implements BlockEntityProvider {
  public BlockEntity createBlockEntity(BlockPos p,BlockState s){return new Root(p,s);}
  public <T extends BlockEntity> BlockEntityTicker<T> getTicker(World w,BlockState s,BlockEntityType<T> t){
   return t==type?(world,p,state,b)->((Root)b).step(world):null;
  }
 }
 static class Runner extends Snare {
  protected void appendProperties(StateManager.Builder<Block,BlockState> b){b.add(SLOT);}
  public void onBlockAdded(BlockState s,World w,BlockPos p,BlockState old,boolean moved){
   if(!w.isClient)w.scheduleBlockTick(p,this,60);
  }
  public void scheduledTick(BlockState s,net.minecraft.server.world.ServerWorld w,BlockPos pos,net.minecraft.util.math.random.Random rng){
   var q=origin(s,pos);
   if(!w.isChunkLoaded(q))w.scheduleBlockTick(pos,this,60);
   else if(!(w.getBlockState(q).getBlock() instanceof Centre))w.removeBlock(pos,false);
  }
 }
 static BlockPos origin(BlockState s,BlockPos pos){
  int i=s.contains(SLOT)?s.get(SLOT):8;
  return pos.add(-DX[i],0,-DZ[i]);
 }
 public void onStateReplaced(BlockState s,World w,BlockPos pos,BlockState next,boolean moved){
  if(!next.isOf(this)&&this instanceof Centre&&!w.isClient){
   for(int i=0;i<8;i++){
    var q=pos.add(DX[i],0,DZ[i]);
    if(!w.isChunkLoaded(q))continue;
    var part=w.getBlockState(q);
    if(part.getBlock() instanceof Runner&&part.get(SLOT)==i)w.removeBlock(q,false);
   }
  }
  super.onStateReplaced(s,w,pos,next,moved);
 }
 public void onEntityCollision(BlockState s,World w,BlockPos pos,Entity e){
  if(!(e instanceof LivingEntity u)||e.isSpectator()||u instanceof PlayerEntity p&&p.isCreative()||u.getY()>pos.getY()+.37)return;
  var q=origin(s,pos);
  if(!w.isChunkLoaded(q)||!(w.getBlockEntity(q) instanceof Root root))return;
  root.touch(u);
  float hold=root.grip;
  if(hold>0)u.slowMovement(s,new Vec3d(1-.88*hold,1-.8*hold,1-.88*hold));
  if(!w.isClient&&!root.bright&&hold>.75&&u.age%20==0&&u.getBlockPos().equals(pos))u.damage(w.getDamageSources().inWall(),1);
 }
 public ActionResult onUse(BlockState s,World w,BlockPos pos,PlayerEntity p,Hand hand,BlockHitResult hit){
  if(!p.getStackInHand(hand).isOf(Items.SHEARS))return ActionResult.PASS;
  BlockPos q=origin(s,pos);
  if(!w.isClient&&w.isChunkLoaded(q)&&w.getBlockEntity(q) instanceof Root r){
   if(r.lit(w,pos)&&r.grip<.05){
    if(!p.isCreative())p.getStackInHand(hand).damage(1,p,a->a.sendToolBreakStatus(hand));
    Herbs.pick(w,q,p,"snare_fibre");w.removeBlock(q,false);
   }else Workshop.hint(p,"藤蔓仍在缠绕 · 保持光照");
  }
  return ActionResult.SUCCESS;
 }
 static class Root extends BlockEntity {
  boolean grown,bright;
  int contact,mask=-1;
  float grip,prevGrip,open,prevOpen;
  double x,z,tx,tz;
  Root(BlockPos p,BlockState s){super(type,p,s);}
  public Box getRenderBoundingBox(){return new Box(pos).expand(1.5,1.7,1.5);}
  boolean lit(World w,BlockPos q){
   int min=Rules.current.snareLight;
   return w.getLightLevel(pos)>=min||w.getLightLevel(q)>=min;
  }
  void touch(LivingEntity e){
   if(contact<4){
    tx=MathHelper.clamp(e.getX()-pos.getX()-.5,-1.15,1.15);tz=MathHelper.clamp(e.getZ()-pos.getZ()-.5,-1.15,1.15);
   }
   contact=4;
  }
  void step(World w){
   // Never replace existing terrain or force a neighbouring chunk to load.
   if(!grown&&!w.isClient&&(w.getTime()&3)==0){
    grown=true;
    var runner=Magic.blocks.get("snare_runner").getDefaultState();
    for(int i=0;i<8;i++){
     var q=pos.add(DX[i],0,DZ[i]);
     if(!w.isChunkLoaded(q)){grown=false;continue;}
     if(w.getBlockState(q).isAir()&&!w.getBlockState(q).isOf(Spells.light)&&runner.canPlaceAt(w,q))w.setBlockState(q,runner.with(SLOT,i));
    }
   }
   if(w.isClient&&(w.getTime()%10==0||mask<0)){
    mask=0;
    for(int i=0;i<8;i++){
     var q=pos.add(DX[i],0,DZ[i]);
     if(!w.isChunkLoaded(q))continue;
     var s=w.getBlockState(q);
     if(s.getBlock() instanceof Runner&&s.get(SLOT)==i)mask|=1<<i;
    }
   }
   if(contact==0&&!w.isClient&&grip==0)return;
   if(contact==0&&w.isClient&&grip==0&&open==0&&w.getTime()%5!=0){prevOpen=prevGrip=0;return;}
   bright=lit(w,contact==0?pos:BlockPos.ofFloored(pos.getX()+.5+tx,pos.getY(),pos.getZ()+.5+tz));
   prevGrip=grip;prevOpen=open;
   grip=MathHelper.clamp(grip+(contact>0&&!bright?.055f:-.04f),0,1);
   open=MathHelper.clamp(open+(bright?.034f:-.055f),0,1);
   x+=.27*(tx-x);z+=.27*(tz-z);
   if(contact>0)contact--;
  }
 }
}