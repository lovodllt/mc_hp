package hp;
import net.minecraft.block.*;
import net.minecraft.entity.*;
import net.minecraft.entity.effect.*;
import net.minecraft.item.*;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.Hand;
import net.minecraft.util.math.*;
import net.minecraft.world.*;
import static hp.Checks.*;
import static hp.BrewTest.*;

final class HerbTest{
 static final BlockPos origin=new BlockPos(304,-60,10),left=origin.west(),right=origin.east(),bad=origin.east(3);
 static Beast fungus,snake;
 static boolean bitten;
 static final String[] herbs={"wild_fluxweed","wild_gillyweed","tentacula","devils_snare"};
 static BlockPos plant(int n){return origin.south(3).west(3).east(n*2).down(n==1?1:0);}
 static void prepare(ServerWorld w,ServerPlayerEntity p,BlockPos pos,boolean soul){
  set(w,pos,Blocks.AIR);set(w,pos,Magic.blocks.get("cauldron"));
  use(p,pos,new ItemStack(Items.FLINT_AND_STEEL));
  if(soul)use(p,pos,new ItemStack(Items.SOUL_SAND));
  use(p,pos,new ItemStack(Items.WATER_BUCKET));
 }
 static void run(int t,ServerPlayerEntity p){
  var w=p.getServerWorld();
  if(t==0){
   p.teleport(w,304.5,-60,7,0,21);
   for(BlockPos q:BlockPos.iterate(plant(1).up().add(-7,0,-7),plant(1).up().add(7,0,7)))
    if(w.getBlockState(q).isOf(Blocks.WATER))set(w,q,Blocks.AIR);
   set(w,plant(1).up(),Blocks.AIR);
   set(w,plant(1),Blocks.GRASS_BLOCK);
   for(BlockPos q:new BlockPos[]{left,right,bad})set(w,q,Blocks.AIR);p.changeGameMode(GameMode.SURVIVAL);p.setHealth(20);
  }
  if(t==7){
   prepare(w,p,left,false);prepare(w,p,right,true);prepare(w,p,bad,false);
   test("STAND",Brewing.heat(w,left)==1&&Brewing.heat(w,right)==2&&Brewing.heat(w,bad)==1);
   boolean ok=true;
   for(int i=0;i<4;i++){
    BlockPos pos=plant(i);
    set(w,pos.down(),Blocks.GRASS_BLOCK);
    set(w,pos,i==1?Blocks.WATER:Blocks.AIR);
    var gen=w.getRegistryManager().get(RegistryKeys.CONFIGURED_FEATURE).get(Magic.id(herbs[i]));
    var patch=w.getRegistryManager().get(RegistryKeys.PLACED_FEATURE).get(Magic.id(herbs[i]));
    ok&=patch!=null&&gen!=null&&gen.generate(w,w.getChunkManager().getChunkGenerator(),w.random,pos)&&w.getBlockState(pos).isOf(Magic.blocks.get(herbs[i]));
    System.out.println("HP_PLANT "+herbs[i]+" "+w.getBlockState(pos));
   }
   test("GROW",ok);
   test("PATCH",w.getBiome(origin).value().getGenerationSettings().getFeatures().stream()
    .flatMap(x->x.stream()).filter(x->x.getKey().map(k->k.getValue().getNamespace().equals("mc_hp")).orElse(false)).count()>=4);
   set(w,bad.north(),Blocks.SOUL_CAMPFIRE);
   var q=bad.north().up();set(w,q,Magic.blocks.get("cauldron"));
   test("SOUL",Brewing.heat(w,q)==2);
   set(w,q,Blocks.AIR);set(w,q.down(),Blocks.AIR);
   test("HABITAT",SpawnRestriction.canSpawn(Magic.types.get("ashwinder"),w,SpawnReason.NATURAL,left.north(),w.random)&&
    !SpawnRestriction.canSpawn(Magic.types.get("ashwinder"),w,SpawnReason.NATURAL,left.north(8),w.random));
  }
  if(t==35){
   use(p,plant(0),ItemStack.EMPTY);
   int picked=p.getInventory().count(Workshop.item("fluxweed_sprig"));
   use(p,plant(1),ItemStack.EMPTY);
   System.out.println("HP_GATHER flux="+picked+" gilly="+p.getInventory().count(Workshop.item("gillyweed"))+" water="+w.getBlockState(plant(1)));
   test("GATHER",p.getInventory().count(Workshop.item("gillyweed"))==1&&picked==1&&w.getBlockState(plant(1)).isOf(Blocks.WATER));
   stack("gillyweed",1).finishUsing(w,p);
   test("GILLS",p.hasStatusEffect(StatusEffects.DOLPHINS_GRACE)&&p.hasStatusEffect(StatusEffects.WATER_BREATHING));p.clearStatusEffects();
   var th=plant(2);
   w.getBlockState(th).onEntityCollision(w,th,p);test("THORNS",p.hasStatusEffect(StatusEffects.POISON)&&p.getStatusEffect(StatusEffects.POISON).getDuration()==40);p.clearStatusEffects();
   boolean spread=true;
   for(int i=0;i<8;i++){
    var q=plant(3).add(Snare.DX[i],0,Snare.DZ[i]);var state=w.getBlockState(q);
    spread&=state.getBlock() instanceof Snare.Runner&&Snare.origin(state,q).equals(plant(3));
   }
   test("SPREAD",spread);
   use(p,th,new ItemStack(Items.SHEARS));use(p,plant(3).east(),new ItemStack(Items.SHEARS));
   test("CLEAN",w.getBlockState(plant(3)).isAir()&&w.getBlockState(plant(3).west()).isAir());
   test("CUT",p.getInventory().count(Workshop.item("snare_fibre"))==1&&p.getInventory().count(Workshop.item("tentacula_leaf"))==1);
   var pocket=origin.east(9).down(2);
   set(w,pocket,Magic.blocks.get("devils_snare"));
   set(w,pocket.up(),Blocks.STONE);
  }
  if(t==50){
   var pocket=origin.east(9).down(2);
   use(p,pocket,new ItemStack(Items.SHEARS));test("TRAP",w.getBlockState(pocket).isOf(Magic.blocks.get("devils_snare")));
   set(w,pocket.up(),Spells.light);
  }
  if(t==70){
   var pocket=origin.east(9).down(2);
   use(p,pocket,new ItemStack(Items.SHEARS));test("FREE_NET",w.getBlockState(pocket).isAir());
   set(w,pocket,Blocks.DIRT);set(w,pocket.up(),Blocks.GRASS_BLOCK);
   for(String k:new String[]{"tentacula_leaf","ashwinder_egg","stirring_spoon"})use(p,left,stack(k,1));
   for(String k:new String[]{"fluxweed_sprig","snare_fibre","stirring_spoon"})use(p,right,stack(k,1));
   for(String k:new String[]{"snare_fibre","fluxweed_sprig","stirring_spoon"})use(p,bad,stack(k,1));
   test("FIRE_TYPE",phase(w,bad)==Brewing.RUINED&&phase(w,right)==Brewing.NIGHT_COOK&&phase(w,left)==Brewing.FIRE_COOK);
  }
  if(t==96){
   use(p,bad,new ItemStack(Items.GLASS_BOTTLE));var bottle=p.getMainHandStack();
   test("CURSED",bottle.isOf(Workshop.item("unknown_brew"))&&bottle.finishUsing(w,p).isOf(Items.GLASS_BOTTLE)&&!p.getStatusEffects().isEmpty());
   p.clearStatusEffects();
   w.setBlockState(bad,w.getBlockState(bad).with(Brewing.PHASE,Brewing.HOT));
   use(p,bad,stack("dittany_leaf",1));use(p,bad,stack("root_powder",1));
   test("SPOIL",phase(w,bad)==Brewing.RUINED&&p.getMainHandStack().isEmpty());
   use(p,bad,new ItemStack(Items.IRON_SHOVEL));test("OUT",!Brewing.heated(w,bad));p.setStackInHand(hand,ItemStack.EMPTY);
  }
  if(t==107)w.setTimeOfDay(15000);
  if(t==115){
   var cropPos=plant(0);
   set(w,cropPos.down(),Blocks.FARMLAND);
   var plant=(Herbs.Fluxweed)Magic.blocks.get("fluxweed");

   w.setBlockState(cropPos,plant.withAge(7));
   int count=p.getInventory().count(Workshop.item("fluxweed_sprig"));
   use(p,cropPos,ItemStack.EMPTY);
   test("MOON",p.getInventory().count(Workshop.item("fluxweed_sprig"))==count+2&&plant.getAge(w.getBlockState(cropPos))==1);
   w.setTimeOfDay(4000);
   set(w,cropPos.down(),Blocks.GRASS_BLOCK);
   for(int i=0;i<4;i++)set(w,plant(i),Magic.blocks.get(herbs[i]));
  }
  if(t==130)p.teleport(w,305,-60,7.2,0,20);
  if(t==196){
   use(p,left,new ItemStack(Items.GLASS_BOTTLE));p.getMainHandStack().finishUsing(w,p);
   use(p,right,new ItemStack(Items.GLASS_BOTTLE));p.getMainHandStack().finishUsing(w,p);
   test("BUFFS",p.hasStatusEffect(StatusEffects.NIGHT_VISION)&&p.hasStatusEffect(StatusEffects.FIRE_RESISTANCE));
   p.clearStatusEffects();p.setHealth(20);p.teleport(w,304.5,-60,1,0,24);
   fungus=MotionTest.spawn(w,"horklump",305.4,3.7);
   snake=MotionTest.spawn(w,"ashwinder",303.6,3.7);snake.setAiDisabled(true);
   p.setStackInHand(hand,new ItemStack(Items.GLASS_BOTTLE));
  }
  if(t==240){
   fungus.interactMob(p,hand);
   boolean first=p.getMainHandStack().isOf(Workshop.item("horklump_juice"));
   p.setStackInHand(hand,new ItemStack(Items.GLASS_BOTTLE));fungus.interactMob(p,hand);
   test("JUICE",first&&p.getMainHandStack().isOf(Items.GLASS_BOTTLE)&&fungus.refill>w.getTime());
   bitten=false;snake.setAiDisabled(false);snake.setTarget(p);
  }
  if(t>=240&&t<=310&&p.getHealth()<20)bitten=true;
  if(t==310){
   System.out.println("HP_BITE health="+p.getHealth()+" target="+(snake.getTarget()==p)+" dist="+snake.distanceTo(p));
   test("BITE",bitten);p.teleport(w,304.5,-60,-10,0,0);
  }
  if(t==331){
   System.out.println("HP_SNAKE range="+snake.getAttributeValue(net.minecraft.entity.attribute.EntityAttributes.GENERIC_FOLLOW_RANGE)+" target="+(snake.getTarget()!=null)+" distance="+snake.distanceTo(p));
   test("LEASH",snake.getTarget()==null&&snake.getAttributeValue(net.minecraft.entity.attribute.EntityAttributes.GENERIC_FOLLOW_RANGE)==6);
   snake.discard();fungus.discard();p.changeGameMode(GameMode.CREATIVE);p.setHealth(20);
  }
 }
}