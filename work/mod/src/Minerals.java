package hp;
import net.minecraft.block.*;
import net.minecraft.item.*;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.random.Random;
import net.minecraft.world.World;
import java.util.List;

class Minerals {
 static final String[] ores={"amber","moonsilver","dragonfire","shadow"};
 static final String[] hearths={"cottage_fireplace","college_fireplace","manor_fireplace"};
 static void register(){
  for(String ore:ores){
   for(String base:List.of("","deepslate_"))Magic.block(base+ore+"_ore",new Vein(ore,!base.isEmpty()));
   Magic.block(ore+"_block",new Block(AbstractBlock.Settings.copy(Blocks.IRON_BLOCK).luminance(s->glow(ore))));
  }
  Magic.block("meteorite",new Block(AbstractBlock.Settings.copy(Blocks.DEEPSLATE).strength(4,8)));
  Magic.block("stardust_ore",new Vein("stardust",true));
  Magic.block("stardust_block",new Block(AbstractBlock.Settings.copy(Blocks.AMETHYST_BLOCK).luminance(s->8)));
  for(String k:List.of("dragonfire","shadow")){
   Magic.block(k+"_cluster",new AmethystClusterBlock(14,2,AbstractBlock.Settings.copy(Blocks.AMETHYST_CLUSTER).requiresTool().luminance(s->glow(k))){
    public void randomDisplayTick(BlockState s,World w,BlockPos pos,Random r){spark(w,pos,k,r);}
   });
  }
  for(String k:hearths)Magic.block(k,new Fireplace());
 }
 static int glow(String k){return switch(k){case "dragonfire"->10;case "stardust"->6;case "shadow"->2;default->0;};}
 static class Vein extends Block{
  final String ore;
  Vein(String k,boolean deep){
   super(Settings.copy(deep?Blocks.DEEPSLATE_IRON_ORE:Blocks.IRON_ORE).luminance(s->glow(k)));
   ore=k;
  }
  public void randomDisplayTick(BlockState s,World w,BlockPos pos,Random r){spark(w,pos,ore,r);}
 }
 static void spark(World w,BlockPos p,String k,Random r){
  if(k.equals("amber")||r.nextInt(4)!=0)return;
  boolean moon=k.equals("moonsilver");
  if(moon&&(!w.isNight()||!w.isSkyVisible(p.up())||w.getMoonPhase()!=0&&r.nextInt(4)!=0))return;
  double x=p.getX()+r.nextDouble(),y=p.getY()+1.06,z=p.getZ()+r.nextDouble();
  if(k.equals("shadow"))w.addParticle(ParticleTypes.REVERSE_PORTAL,x,y,z,0,.025,0);
  else w.addParticle(k.equals("dragonfire")?ParticleTypes.SMALL_FLAME:ParticleTypes.END_ROD,x,y,z,0,.015,0);
 }
 // Reveal only exposed shadow crystal while Lumos is active.
 static void reveal(ServerWorld w,BlockPos origin){
  for(BlockPos q:BlockPos.iterateOutwards(origin,4,3,4)){
   Block b=w.getBlockState(q).getBlock();
   if(b instanceof Vein v&&v.ore.equals("shadow")||b==Magic.blocks.get("shadow_cluster")){
    for(var d:net.minecraft.util.math.Direction.values())if(w.getBlockState(q.offset(d)).isAir()){
     var at=q.toCenterPos().add(d.getOffsetX()*.56,d.getOffsetY()*.56,d.getOffsetZ()*.56);
     w.spawnParticles(Wand.dust(0xbe8aff,.8f),at.x,at.y,at.z,3,.17,.17,.17,0);
    }
   }
  }
 }
 static void items(){
  for(String k:List.of("raw_amber","amber_powder","raw_moonsilver","moonsilver_ingot","moonsilver_ring","dragonfire_crystal","shadow_crystal","stardust","meteoric_iron","star_core","floo_powder","floo_permit"))
   Magic.add(k,new Item(new Item.Settings().rarity(k.equals("star_core")?net.minecraft.util.Rarity.EPIC:net.minecraft.util.Rarity.COMMON)));
  Magic.add("floo_box",new Item(new Item.Settings().maxCount(16)){
   public net.minecraft.util.TypedActionResult<ItemStack> use(World w,net.minecraft.entity.player.PlayerEntity p,net.minecraft.util.Hand h){
    var s=p.getStackInHand(h);
    if(!w.isClient){if(!p.isCreative())s.decrement(1);Workshop.give(p,"floo_powder",16);}
    return net.minecraft.util.TypedActionResult.success(p.getStackInHand(h),w.isClient);
   }
  });
 }
}