package hp;

import java.util.*;
import net.minecraft.item.*;
import net.minecraft.block.*;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.*;
import net.minecraft.util.*;
import net.minecraft.util.hit.HitResult;
import net.minecraft.util.math.*;
import net.minecraft.world.*;
import net.minecraftforge.network.PacketDistributor;

// Test-only trigger. Flight and impact can also be reused by a later world event.
final class Meteor extends Item {
 record Flight(Vec3d from,Vec3d to,int ticks,int tail,long start){
  Vec3d at(double age){
   double t=MathHelper.clamp(age/ticks,0,1);
   return from.lerp(to,t*(.65+.35*t));
  }
 }
 record Event(ServerWorld world,Flight flight){}
 static final List<Event> active=new ArrayList<>();
 Meteor(){super(new Settings().maxCount(1).rarity(Rarity.EPIC));}
 public TypedActionResult<ItemStack> use(World world,PlayerEntity p,Hand hand){
  ItemStack stack=p.getStackInHand(hand);
  if(!p.isCreative()||p.isSpectator()||p.getItemCooldownManager().isCoolingDown(this))return TypedActionResult.fail(stack);
  if(world instanceof ServerWorld w){
   Rules r=Rules.current;
   var dir=Vec3d.fromPolar(p.getPitch(),p.getYaw());
   var hit=w.raycast(new RaycastContext(p.getEyePos(),p.getEyePos().add(dir.multiply(r.meteorReach)),
     RaycastContext.ShapeType.OUTLINE,RaycastContext.FluidHandling.NONE,p));
   var forward=Vec3d.fromPolar(0,p.getYaw());
   var aim=hit.getType()==HitResult.Type.MISS?p.getPos().add(forward.multiply(r.meteorDistance)):hit.getPos().add(dir.multiply(.01));
   var col=BlockPos.ofFloored(aim);
   if(!w.isChunkLoaded(col)||!w.getWorldBorder().contains(col)||w.getDimension().hasCeiling()){
    Workshop.note(p,"目标区域不可用");return TypedActionResult.fail(stack);
   }
   var above=w.getTopPosition(Heightmap.Type.MOTION_BLOCKING,col);
   if(above.getY()<=w.getBottomY()||hit.getType()!=HitResult.Type.MISS&&above.getY()>aim.y+2){
    Workshop.note(p,"落点上方有遮挡");return TypedActionResult.fail(stack);
   }
   Vec3d end=Vec3d.ofBottomCenter(above);
   Vec3d side=Vec3d.fromPolar(0,p.getYaw()+90);
   Vec3d from=end.add(side.multiply(r.meteorOffset)).add(forward.multiply(r.meteorOffset*.55)).add(0,r.meteorHeight,0);
   if(!launch(w,from,end)){Workshop.note(p,"同时进行的事件已达上限");return TypedActionResult.fail(stack);}
   p.getItemCooldownManager().set(this,r.meteorCooldown);
  }
  return TypedActionResult.success(stack,world.isClient);
 }
 static boolean launch(ServerWorld w,Vec3d from,Vec3d end){
  var r=Rules.current;
  if(active.stream().filter(e->e.world==w).count()>=r.meteorLimit)return false;
  Flight f=new Flight(from,end,r.meteorTicks,r.meteorTail,w.getTime());
  active.add(new Event(w,f));
  for(var p:w.getPlayers())if(p.getPos().squaredDistanceTo(end)<192*192){
   WandNet.channel.send(PacketDistributor.PLAYER.with(()->p),f);
   p.playSound(SoundEvents.ITEM_TRIDENT_THUNDER,SoundCategory.WEATHER,.42f,1.7f);
  }
  return true;
 }
 // Cut only a shallow bowl in exposed terrain. No explosions or inventories.
 static final Set<Block> soil=Set.of(Blocks.GRASS_BLOCK,Blocks.DIRT,Blocks.COARSE_DIRT,Blocks.ROOTED_DIRT,
   Blocks.PODZOL,Blocks.MYCELIUM,Blocks.STONE,Blocks.GRAVEL,Blocks.SAND,Blocks.RED_SAND,Blocks.SANDSTONE,
   Blocks.SNOW_BLOCK,Blocks.SNOW,Blocks.MUD,Blocks.DEEPSLATE,Blocks.ANDESITE,Blocks.DIORITE,Blocks.GRANITE,
   Blocks.TUFF,Blocks.CLAY,Blocks.MOSS_BLOCK,Blocks.TERRACOTTA,Blocks.END_STONE);
 static boolean natural(ServerWorld w,BlockPos p){
  var state=w.getBlockState(p);
  return !state.hasBlockEntity()&&soil.contains(state.getBlock())&&state.getFluidState().isEmpty();
 }
 static int deposit(ServerWorld w,Vec3d end){
  Rules r=Rules.current;
  if(!r.meteorDeposits)return 0;
  BlockPos center=BlockPos.ofFloored(end);
  if(!w.isChunkLoaded(center)||!natural(w,center.down()))return 0;
  int radius=r.meteorRadius;
  var debris=new ArrayList<BlockPos>();
  BlockPos core=null;
  for(int x=-radius;x<=radius;x++)for(int z=-radius;z<=radius;z++){
   double d=Math.hypot(x,z);
   if(d>radius-.45+w.random.nextDouble()*.85)continue;
   var at=center.add(x,0,z);
   if(!w.isChunkLoaded(at)||!w.getWorldBorder().contains(at))continue;
   var surface=w.getTopPosition(Heightmap.Type.MOTION_BLOCKING,at);
   int diff=surface.getY()-center.getY();
   if(Math.abs(diff)>1||!natural(w,surface.down()))continue;
   int depth=Math.min(r.meteorDepth,Math.max(1,(int)Math.round(r.meteorDepth*(1-d*d/(radius*radius+.1))+diff)));
   if(!w.isInBuildLimit(surface.down(depth+1)))continue;
   boolean allowed=true;
   for(int j=1;j<=depth;j++)if(!natural(w,surface.down(j)))allowed=false;
   if(!allowed||!w.getBlockState(surface.down(depth+1)).isSideSolidFullSquare(w,surface.down(depth+1),Direction.UP))continue;
   for(int j=1;j<=depth;j++)w.setBlockState(surface.down(j),Blocks.AIR.getDefaultState());
   var floor=surface.down(depth+1);
   if(d<=1.1||d<radius*.69&&w.random.nextBoolean()){
    if(!natural(w,floor))continue;
    w.setBlockState(floor,Magic.blocks.get("meteorite").getDefaultState());
    if(x==0&&z==0)core=floor;else debris.add(floor);
   }else if(natural(w,floor)&&w.random.nextFloat()<.6)
    w.setBlockState(floor,(w.random.nextBoolean()?Blocks.COARSE_DIRT:Blocks.TUFF).getDefaultState());
  }
  if(core!=null){
   var q=core.up();
   if(r.meteorDepth>=2&&w.getBlockState(q).isAir()&&w.getOtherEntities(null,new Box(q),e->e instanceof net.minecraft.entity.LivingEntity).isEmpty()){
    w.setBlockState(q,Magic.blocks.get("meteorite").getDefaultState());debris.add(q);
   }else debris.add(core);
  }
  int count=Math.min(r.meteorOre,Math.max(0,debris.size()-1));
  for(int n=0;n<count;n++)w.setBlockState(debris.remove(w.random.nextInt(debris.size())),Magic.blocks.get("stardust_ore").getDefaultState());
  if(core!=null)w.spawnParticles(new net.minecraft.particle.BlockStateParticleEffect(ParticleTypes.BLOCK,Magic.blocks.get("meteorite").getDefaultState()),
    end.x,end.y+.3,end.z,64,.95,.25,.95,.32);
  return count;
 }
 static void tick(MinecraftServer server){
  active.removeIf(e->{
   ServerWorld w=e.world;Flight f=e.flight;
   if(w.getServer()!=server||server.getWorld(w.getRegistryKey())!=w)return true;
   long age=w.getTime()-f.start;
   if(age<f.ticks)return false;
   Vec3d end=f.to;
   deposit(w,end);
   w.playSound(null,end.x,end.y,end.z,Magic.sounds[7],SoundCategory.WEATHER,(float)(5*Rules.current.spellVolume),.72f);
   w.spawnParticles(ParticleTypes.FLASH,end.x,end.y+.5,end.z,1,0,0,0,0);
   w.spawnParticles(ParticleTypes.END_ROD,end.x,end.y+.5,end.z,42,.5,.2,.5,.23);
   return true;
  });
 }
}