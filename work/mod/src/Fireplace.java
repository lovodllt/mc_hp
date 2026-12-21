package hp;
import java.util.*;
import net.minecraft.block.*;
import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.*;
import net.minecraft.nbt.*;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.*;
import net.minecraft.state.StateManager;
import net.minecraft.state.property.*;
import net.minecraft.text.Text;
import net.minecraft.util.*;
import net.minecraft.util.hit.BlockHitResult;
import net.minecraft.util.math.*;
import net.minecraft.util.math.random.Random;
import net.minecraft.util.shape.*;
import net.minecraft.world.*;

class Fireplace extends Block {
 static final IntProperty PART=IntProperty.of("part",0,8);
 static final DirectionProperty FACE=net.minecraft.state.property.Properties.HORIZONTAL_FACING;
 static final BooleanProperty GREEN=BooleanProperty.of("green");
 Fireplace(){
  super(Settings.copy(Blocks.STONE_BRICKS).nonOpaque().strength(2.5f,6).pistonBehavior(net.minecraft.block.piston.PistonBehavior.BLOCK)
    .luminance(s->s.get(PART)==1||s.get(PART)==4?s.get(GREEN)?15:12:0));
  setDefaultState(getDefaultState().with(PART,1).with(FACE,Direction.NORTH).with(GREEN,false));
 }
 protected void appendProperties(StateManager.Builder<Block,BlockState> b){b.add(PART,FACE,GREEN);}
 static BlockPos cell(BlockPos base,Direction d,int i){return base.up(i/3).offset(d.rotateYClockwise(),i%3-1);}
 static BlockPos base(BlockPos p,BlockState s){int i=s.get(PART);return p.down(i/3).offset(s.get(FACE).rotateYClockwise(),1-i%3);}
 static VoxelShape shape(Direction f,double a,double b,double c,double x,double y,double z){
  return switch(f){
   case SOUTH->createCuboidShape(16-x,b,16-z,16-a,y,16-c);
   case EAST->createCuboidShape(16-z,b,a,16-c,y,x);
   case WEST->createCuboidShape(c,b,16-x,z,y,16-a);
   default->createCuboidShape(a,b,c,x,y,z);
  };
 }
 public VoxelShape getOutlineShape(BlockState s,BlockView w,BlockPos pos,ShapeContext c){
  int i=s.get(PART);Direction d=s.get(FACE);
  if(i>=6)return VoxelShapes.fullCube();
  var back=shape(d,0,0,13,16,16,16);
  if(i%3==1)return i==1?VoxelShapes.union(back,shape(d,0,0,0,16,2,16)):back;
  return VoxelShapes.union(back,shape(d,i%3==0?0:5,0,0,i%3==0?11:16,16,16));
 }
 public BlockState getPlacementState(ItemPlacementContext ctx){
  BlockPos p=ctx.getBlockPos();World w=ctx.getWorld();Direction d=ctx.getHorizontalPlayerFacing().getOpposite();
  for(int i=0;i<9;i++){
   var q=cell(p,d,i);
   if(!w.isInBuildLimit(q)||!w.getWorldBorder().contains(q)||!w.getBlockState(q).isAir()||!w.getOtherEntities(null,new Box(q),e->e instanceof LivingEntity).isEmpty()
      ||ctx.getPlayer()!=null&&!w.canPlayerModifyAt(ctx.getPlayer(),q)){
    if(!w.isClient&&ctx.getPlayer()!=null)Workshop.hint(ctx.getPlayer(),"请在底排正中放置，预留宽 3、高 3、深 1 的空位");
    return null;
   }
  }
  return getDefaultState().with(FACE,d);
 }
 public void onPlaced(World w,BlockPos p,BlockState s,LivingEntity placer,ItemStack stack){
  for(int i=0;i<9;i++)if(i!=1)w.setBlockState(cell(p,s.get(FACE),i),s.with(PART,i),Block.NOTIFY_ALL);
 }
 public void onStateReplaced(BlockState s,World w,BlockPos p,BlockState next,boolean moved){
  if(!next.isOf(this)&&w instanceof ServerWorld sw){
   BlockPos origin=base(p,s);Direction d=s.get(FACE);
   var net=Network.of(sw);
   if(net.removing.add(origin))try{
    if(net.entries.remove(origin)!=null)net.markDirty();
    net.trips.remove(origin);
    for(int i=0;i<9;i++){
     var q=cell(origin,d,i);var cur=w.getBlockState(q);
     if(!q.equals(p)&&cur.isOf(this)&&cur.get(PART)==i&&cur.get(FACE)==d)w.removeBlock(q,false);
    }
   }finally{net.removing.remove(origin);}
  }
  super.onStateReplaced(s,w,p,next,moved);
 }
 record Stop(String name,UUID owner){}
 static class Trip {
  UUID who;BlockPos to;long deadline;int progress;
  Trip(UUID id,BlockPos to,long deadline){who=id;this.to=to;this.deadline=deadline;}
 }
 static class Network extends PersistentState {
  final Map<BlockPos,Stop> entries=new LinkedHashMap<>();
  final Map<BlockPos,Trip> trips=new HashMap<>();
  final Set<BlockPos> removing=new HashSet<>();
  static Network of(ServerWorld w){return w.getPersistentStateManager().getOrCreate(Network::read,Network::new,"mc_hp_floo");}
  static Network read(NbtCompound n){
   var net=new Network();
   for(NbtElement v:n.getList("hearths",10)){
    NbtCompound t=(NbtCompound)v;
    net.entries.put(BlockPos.fromLong(t.getLong("pos")),new Stop(t.getString("name"),t.getUuid("owner")));
   }
   return net;
  }
  public NbtCompound writeNbt(NbtCompound n){
   var list=new NbtList();
   entries.forEach((p,s)->{var t=new NbtCompound();t.putLong("pos",p.asLong());t.putString("name",s.name);t.putUuid("owner",s.owner);list.add(t);});
   n.put("hearths",list);return n;
  }
 }
 static void flame(ServerWorld w,BlockPos p,boolean on){
  BlockState s=w.getBlockState(p);if(!(s.getBlock() instanceof Fireplace)||s.get(PART)!=1)return;
  for(int i:new int[]{1,4}){
   var q=cell(p,s.get(FACE),i);var b=w.getBlockState(q);
   if(b.isOf(s.getBlock())&&b.get(PART)==i)w.setBlockState(q,b.with(GREEN,on),Block.NOTIFY_LISTENERS);
  }
  if(on)w.scheduleBlockTick(p,s.getBlock(),1);
 }
 static void burst(ServerWorld w,BlockPos p){
  w.spawnParticles(ParticleTypes.HAPPY_VILLAGER,p.getX()+.5,p.getY()+.8,p.getZ()+.5,24,.36,.45,.32,.04);
  w.playSound(null,p,SoundEvents.ITEM_FIRECHARGE_USE,SoundCategory.BLOCKS,.65f,1.3f);
 }
 static final String CHOICE="mc_hp_floo_dest";
 static ActionResult msg(PlayerEntity p,String line){Workshop.note(p,line);return ActionResult.SUCCESS;}
 public ActionResult onUse(BlockState s,World world,BlockPos at,PlayerEntity p,Hand h,BlockHitResult hit){
  if(h!=Hand.MAIN_HAND)return ActionResult.PASS;
  if(!(world instanceof ServerWorld w))return ActionResult.SUCCESS;
  var root=base(at,s).toImmutable();var n=Network.of(w);var held=p.getMainHandStack();var here=n.entries.get(root);
  if(here==null){
   if(!held.isOf(Workshop.item("floo_permit")))return msg(p,"尚未联网"+Workshop.instructions(" · 持有效凭证登记，可提前命名"));
   String label=held.hasCustomName()?held.getName().getString():"壁炉 "+root.toShortString();
   if(n.entries.values().stream().anyMatch(v->v.name.equals(label)))return msg(p,"名称已占用，请更换名称");
   n.entries.put(root,new Stop(label,p.getUuid()));n.markDirty();if(!p.isCreative())held.decrement(1);
   return msg(p,"已接入飞路网 · "+label);
  }
  if(held.isOf(Items.PAPER)&&held.hasCustomName()){
   if(!p.getUuid().equals(here.owner)&&!p.hasPermissionLevel(2))return msg(p,"只有登记人可以改名");
   String name=held.getName().getString();if(n.entries.values().stream().anyMatch(v->v.name.equals(name)))return msg(p,"名称已占用");
   n.entries.put(root,new Stop(name,here.owner));n.markDirty();return msg(p,"更名为 "+name);
  }
  if(n.trips.containsKey(root))return msg(p,"传送已启动");
  var options=new ArrayList<>(n.entries.keySet());options.remove(root);
  if(options.isEmpty())return msg(p,here.name+" · 当前维度没有其他目的地");
  var tag=p.getPersistentData();int index=tag.contains(CHOICE)?options.indexOf(BlockPos.fromLong(tag.getLong(CHOICE))):-1;
  boolean powder=held.isOf(Workshop.item("floo_powder"));
  if(!powder){
   if(held.isEmpty()||index<0)index=(index+1)%options.size();
   var to=options.get(index);tag.putLong(CHOICE,to.asLong());
   return msg(p,here.name+" → "+n.entries.get(to).name+Workshop.instructions("  ·  空手换站，持适用材料启动"));
  }
  if(index<0&&options.size()>1)return msg(p,"尚未选择目的地"+Workshop.instructions(" · 空手右键切换"));
  var to=options.get(Math.max(0,index));
  if(exit(w,to,p)==null)return msg(p,"目的地缺少安全落脚点");
  n.trips.put(root,new Trip(p.getUuid(),to,w.getTime()+300));
  flame(w,root,true);burst(w,root);
  return msg(p,"前往 "+n.entries.get(to).name+Workshop.instructions(" · 15 秒内进入，传送时消耗一份材料"));
 }
 static BlockPos exit(ServerWorld w,BlockPos to,PlayerEntity p){
  BlockState s=w.getBlockState(to);if(!(s.getBlock() instanceof Fireplace)||s.get(PART)!=1)return null;
  BlockPos q=to.offset(s.get(FACE));
  if(!w.getWorldBorder().contains(q)||!w.getBlockState(q.down()).isSideSolidFullSquare(w,q.down(),Direction.UP))return null;
  for(var t:List.of(q,q.up()))if(!w.getBlockState(t).isAir()||!w.getFluidState(t).isEmpty())return null;
  if(!w.isSpaceEmpty(p,new Box(q).stretch(0,1,0).contract(.05,.01,.05)))return null;
  return q;
 }
 public void scheduledTick(BlockState s,ServerWorld w,BlockPos root,Random r){
  var n=Network.of(w);var tr=n.trips.get(root);
  if(tr!=null&&w.getTime()<tr.deadline&&n.entries.containsKey(tr.to)){
   var player=w.getServer().getPlayerManager().getPlayer(tr.who);
   if(player!=null&&player.getWorld()==w&&player.isAlive()&&!player.hasVehicle()&&player.squaredDistanceTo(root.toCenterPos())<64){
    double dx=player.getX()-root.getX()-.5,dz=player.getZ()-root.getZ()-.5;
    boolean inside=dx*dx+dz*dz<.30&&Math.abs(player.getY()-root.getY())<.6;
    tr.progress=inside?tr.progress+1:0;
    if(inside){
     for(int i=0;i<7;i++){
      double angle=.4*tr.progress+i*2.4,y=((tr.progress+5*i)%21)/10.0;
      Wand.dot(w,player.getPos().add(.51*Math.cos(angle),y,.51*Math.sin(angle)),Wand.dust(i%2==0?0x25ffaa:0xd3ff97,1.45f));
     }
    }
    if(tr.progress<30){w.scheduleBlockTick(root,this,1);return;}
    var q=exit(w,tr.to,player);
    if(q==null)msg(player,"出口受阻，未消耗材料");
    else if(!player.isCreative()&&Workshop.quantity(player,Workshop.item("floo_powder"))==0)msg(player,"缺少传送材料");
    else{
     if(!player.isCreative())Workshop.take(player,Workshop.item("floo_powder"),1);
     burst(w,root);burst(w,tr.to);
     player.teleport(w,q.getX()+.5,q.getY(),q.getZ()+.5,w.getBlockState(tr.to).get(FACE).asRotation(),0);
     player.fallDistance=0;msg(player,"已抵达 · "+n.entries.get(tr.to).name);
    }
   }
  }
  n.trips.remove(root);flame(w,root,false);
 }
 public void randomDisplayTick(BlockState s,World w,BlockPos p,Random r){
  if(s.get(PART)!=1)return;
  for(int i=0;i<2;i++)w.addParticle(s.get(GREEN)?Wand.dust(0x48ffac,1.15f):ParticleTypes.SMALL_FLAME,
   p.getX()+.15+r.nextDouble()*.7,p.getY()+.48+r.nextDouble()*(s.get(GREEN)?1.5:.52),p.getZ()+.15+r.nextDouble()*.7,0,.04,0);
  if(r.nextInt(10)==0)w.playSound(p.getX()+.5,p.getY()+.5,p.getZ()+.5,SoundEvents.BLOCK_FIRE_AMBIENT,SoundCategory.BLOCKS,.35f,1,false);
 }
}