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
 static final Map<net.minecraft.entity.LivingEntity,Lamp> lights=new WeakHashMap<>();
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
   boolean spirit=p instanceof Beast;
   Lamp old=lights.get(p);
   if((spirit&&!Rules.current.spiritLight)||p.isRemoved()||!p.isAlive()||p.getServer()!=server){clear(lights.remove(p));continue;}
   ServerWorld w=(ServerWorld)p.getWorld();
   BlockPos here=spirit?p.getBlockPos().up():BlockPos.ofFloored(p.getEyePos());
   if(!w.getBlockState(here).isAir()&&!w.getBlockState(here).isOf(light))here=here.up();
   if(old==null||old.world!=w||!here.equals(old.pos)||!w.getBlockState(here).isOf(light)){
    lights.put(p,null);clear(old);
    if(w.getBlockState(here).isOf(Blocks.AIR)||w.getBlockState(here).isOf(Blocks.CAVE_AIR)||w.getBlockState(here).isOf(light)){
     w.setBlockState(here,light.getDefaultState(),Block.NOTIFY_LISTENERS);
     w.scheduleBlockTick(here,light,20);lights.put(p,new Lamp(w,here));
    }
   }
   if(spirit)continue;
   if(p.age%16==0)Minerals.reveal(w,here);
   if(p.age%3==0){
    Vec3d v=p.getEyePos().add(Vec3d.fromPolar(0,p.getYaw()+56).multiply(.57)).add(0,.18,0);
    Wand.dot(w,v,Wand.dust(Wand.RGB[4],1.22f));
    Wand.dot(w,v,Wand.dust(0xf1fbff,.7f));
   }
  }
 }
 static void cast(ServerWorld w,PlayerEntity p,int m,Vec3d d,double power,boolean friendly){
  if(m==4){
   Vec3d spark=p.getEyePos().add(d.multiply(1.3));
   w.spawnParticles(Wand.dust(Wand.RGB[4],.8f),spark.x,spark.y,spark.z,14,.13,.13,.13,.04);
   WandNet.burst(w,p,m,d,spark,false,lights.containsKey(p));
   if(lights.containsKey(p)){clear(lights.remove(p));p.sendMessage(Text.literal("光源已熄灭"),true);}
   else{lights.put(p,null);p.sendMessage(Text.literal("光源已点亮"),true);}
  }else{
   Vec3d at=p.getEyePos();
   final double range=Rules.current.incendioRange;
   SmallFireballEntity f=new SmallFireballEntity(w,p,d.x,d.y,d.z){
    public void tick(){
     double remaining=range-at.distanceTo(getPos());
     if(remaining<=.001){discard();return;}
     if(getVelocity().length()>remaining)setVelocity(getVelocity().normalize().multiply(remaining));
     super.tick();
     if(!isRemoved()&&at.distanceTo(getPos())>=range-.001){discard();return;}
     if(isRemoved())return;
     Vec3d c=getPos().subtract(d.multiply(.23));
     Vec3d side=d.crossProduct(new Vec3d(0,1,0)).normalize(),up=side.crossProduct(d);
     for(int j=0;j<2;j++){
      double a=age*.88+j*Math.PI;
      Vec3d ember=c.add(side.multiply(.23*Math.cos(a))).add(up.multiply(.23*Math.sin(a)));
      Wand.dot(w,ember,Wand.dust(j==0?0xff5511:0xffcb52,1.16f));
     }
     w.spawnParticles(ParticleTypes.FLAME,c.x,c.y,c.z,3,.07,.07,.07,.035);
     w.spawnParticles(Wand.dust(age%2==0?0xff8d17:0xffdc61,1.28f),c.x,c.y,c.z,3,.11,.11,.11,.01);
    }
    void flare(Vec3d c){
     w.spawnParticles(ParticleTypes.FLAME,c.x,c.y,c.z,20,.24,.18,.24,.12);
     w.spawnParticles(ParticleTypes.LAVA,c.x,c.y,c.z,5,.12,.14,.12,.01);
    }
    protected boolean canHit(net.minecraft.entity.Entity target){
     return Wand.hittable(p,target,friendly);
    }
    protected void onEntityHit(net.minecraft.util.hit.EntityHitResult hit){
     var target=hit.getEntity();
     var where=target.getBoundingBox().raycast(getPos(),getPos().add(getVelocity().multiply(1.5))).orElse(target.getBoundingBox().getCenter());
     if(at.distanceTo(where)>range+.001)return;
     flare(where);
     if(!canHit(target)||target.isFireImmune())return;
     boolean ally=friendly&&target instanceof PlayerEntity other&&!p.shouldDamagePlayer(other);
     var source=ally?w.getDamageSources().onFire():w.getDamageSources().fireball(this,p);
     if(target.damage(source,(float)(Rules.current.fireDamage*power))){
      target.setOnFireFor(Rules.current.fireSeconds);
      WandNet.burst(w,p,m,d,where,true,false);Wand.impact(w,where,11,1.22f);
     }
    }
    protected void onBlockHit(BlockHitResult hit){WandNet.burst(w,p,m,d,hit.getPos(),false,true);flare(hit.getPos());Wand.impact(w,hit.getPos(),12,.84f);discard();}
   };
   f.setPosition(at);f.setVelocity(d.multiply(Rules.current.fireSpeed));w.spawnEntity(f);

  }
 }
}