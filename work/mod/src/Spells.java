package hp;
import java.util.*;
import net.minecraft.block.*;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.entity.projectile.SmallFireballEntity;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.text.Text;
import net.minecraft.util.hit.BlockHitResult;
import net.minecraft.util.math.*;
import net.minecraft.world.World;
public class Spells{
 static final Map<PlayerEntity,Lamp> lights=new WeakHashMap<>();
 record Lamp(ServerWorld world,BlockPos pos){}
 static Block light;
 static void register(){
  light=new Block(AbstractBlock.Settings.create().air().noCollision().replaceable().nonOpaque().dropsNothing().luminance(s->14)){
   public net.minecraft.util.shape.VoxelShape getOutlineShape(BlockState s,net.minecraft.world.BlockView w,BlockPos pos,ShapeContext ctx){return net.minecraft.util.shape.VoxelShapes.empty();}
   public BlockRenderType getRenderType(BlockState state){return BlockRenderType.INVISIBLE;}
   public void scheduledTick(BlockState state,ServerWorld w,BlockPos p,net.minecraft.util.math.random.Random r){
    if(lights.containsValue(new Lamp(w,p)))w.scheduleBlockTick(p,this,20);
    else w.removeBlock(p,false);
   }
  };
  Magic.block("wand_light",light);
 }
 static void clear(Lamp lamp){
  if(lamp!=null&&!lights.containsValue(lamp)&&lamp.world.isChunkLoaded(lamp.pos)&&lamp.world.getBlockState(lamp.pos).isOf(light))lamp.world.removeBlock(lamp.pos,false);
 }
 static void tick(MinecraftServer server){
  for(var p:new ArrayList<>(lights.keySet())){
   if(p==null)continue;
   Lamp old=lights.get(p);
   if(p.isRemoved()||!p.isAlive()||p.getServer()!=server){clear(lights.remove(p));continue;}
   ServerWorld w=(ServerWorld)p.getWorld();
   BlockPos here=BlockPos.ofFloored(p.getEyePos());
   if(!w.getBlockState(here).isAir()&&!w.getBlockState(here).isOf(light))here=here.up();
   if(old==null||old.world!=w||!here.equals(old.pos)||!w.getBlockState(here).isOf(light)){
    lights.put(p,null);clear(old);
    if(w.getBlockState(here).isOf(Blocks.AIR)||w.getBlockState(here).isOf(Blocks.CAVE_AIR)||w.getBlockState(here).isOf(light)){
     w.setBlockState(here,light.getDefaultState(),Block.NOTIFY_LISTENERS);
     w.scheduleBlockTick(here,light,20);lights.put(p,new Lamp(w,here));
    }
   }
   if(p.age%16==0)Minerals.reveal(w,here);
   if(p.age%3==0){
    Vec3d v=p.getEyePos().add(Vec3d.fromPolar(0,p.getYaw()+56).multiply(.57)).add(0,.18,0);
    Wand.dot(w,v,Wand.dust(0xfff2c5,.72f));
   }
  }
 }
 static void cast(ServerWorld w,PlayerEntity p,int m){
  if(m==4){
   if(lights.containsKey(p)){clear(lights.remove(p));p.sendMessage(Text.literal("荧光闪烁 · 已熄灭"),true);}
   else{lights.put(p,null);p.sendMessage(Text.literal("荧光闪烁 · 再次施法熄灭"),true);}
  }else{
   Vec3d d=Vec3d.fromPolar(p.getPitch(),p.getYaw()),at=p.getEyePos().add(d.multiply(.48));
   SmallFireballEntity f=new SmallFireballEntity(w,p,d.x,d.y,d.z){
    protected void onBlockHit(BlockHitResult hit){discard();}
   };
   f.setPosition(at);f.setVelocity(d.multiply(1.05));w.spawnEntity(f);
   w.playSound(null,p.getBlockPos(),net.minecraft.sound.SoundEvents.ENTITY_BLAZE_SHOOT,net.minecraft.sound.SoundCategory.PLAYERS,.85f,1.15f);
  }
 }
}