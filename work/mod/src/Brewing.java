package hp;

import net.minecraft.block.*;
import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.effect.StatusEffects;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.*;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.registry.tag.*;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.*;
import net.minecraft.state.StateManager;
import net.minecraft.state.property.*;
import net.minecraft.util.*;
import net.minecraft.util.hit.BlockHitResult;
import net.minecraft.util.math.*;
import net.minecraft.util.math.random.Random;
import net.minecraft.util.shape.VoxelShape;
import net.minecraft.world.*;
import static hp.Workshop.*;

final class Brewing extends Block {
 // Keep 0..9 stable for existing worlds. Prefixes remember one ingredient, irrespective of order.
 static final IntProperty PHASE=IntProperty.of("phase",0,21),SECONDS=IntProperty.of("seconds",0,15),BURNER=IntProperty.of("burner",0,2);
 static final int EMPTY=0,WATER=1,HOT=2,LEAF=3,MIX=4,ROOT=5,COOK=6,STEEP=7,GREEN=8,AMBER=9,
   JUICE=10,FLUX=11,FIBRE=12,NIGHT_MIX=13,NIGHT_COOK=14,NIGHT=15,EGG=16,VENOM=17,FIRE_MIX=18,FIRE_COOK=19,FIRE=20,RUINED=21;
 static final String[] products={"wiggenweld","restorative","night_brew","ember_brew","unknown_brew"};
 static final java.util.Map<String,Integer> ingredients=java.util.Map.of("dittany_leaf",LEAF,"horklump_juice",JUICE,
  "root_powder",ROOT,"fluxweed_sprig",FLUX,"snare_fibre",FIBRE,"ashwinder_egg",EGG,"tentacula_leaf",VENOM,"gillyweed", -1);
 static int combine(int a,int b){
  if(b<0)return RUINED;
  if(a==HOT)return b;
  if(a==LEAF&&b==JUICE||a==JUICE&&b==LEAF)return MIX;
  if(a==FLUX&&b==FIBRE||a==FIBRE&&b==FLUX)return NIGHT_MIX;
  if(a==EGG&&b==VENOM||a==VENOM&&b==EGG)return FIRE_MIX;
  return RUINED;
 }
 static int cooked(int a){return switch(a){case WATER->HOT;case COOK->GREEN;case STEEP->AMBER;case NIGHT_COOK->NIGHT;case FIRE_COOK->FIRE;default->-1;};}
 static int stir(int a){return switch(a){case MIX->COOK;case ROOT->STEEP;case NIGHT_MIX->NIGHT_COOK;case FIRE_MIX->FIRE_COOK;default->RUINED;};}
 static int result(int a){return switch(a){case GREEN->0;case AMBER->1;case NIGHT->2;case FIRE->3;case RUINED->4;default->-1;};}
 static int color(int a){return switch(a){case GREEN,MIX->0x80f2ad;case NIGHT,NIGHT_MIX->0x94bcff;case FIRE,FIRE_MIX->0xf4683e;case RUINED->0xbb88ca;default->0xffc05b;};}
 Brewing(){
  super(Settings.copy(Blocks.CAULDRON).nonOpaque().luminance(s->s.get(BURNER)>0?11:result(s.get(PHASE))>=0?5:0));
  setDefaultState(getDefaultState().with(PHASE,EMPTY).with(SECONDS,0).with(BURNER,0));
 }
 protected void appendProperties(StateManager.Builder<Block,BlockState> b){b.add(PHASE,SECONDS,BURNER);}
 public VoxelShape getOutlineShape(BlockState s,BlockView w,BlockPos pos,ShapeContext ctx){return Block.createCuboidShape(1,0,1,15,15,15);}
 static int heat(World w,BlockPos pos){
  var pot=w.getBlockState(pos);
  if(pot.contains(BURNER)&&pot.get(BURNER)>0)return pot.get(BURNER);
  var s=w.getBlockState(pos.down());
  if(s.isOf(Blocks.SOUL_FIRE)||s.isOf(Blocks.SOUL_CAMPFIRE)&&s.get(Properties.LIT))return 2;
  return s.isIn(BlockTags.FIRE)||s.getFluidState().isIn(FluidTags.LAVA)||s.isIn(BlockTags.CAMPFIRES)&&s.get(Properties.LIT)?1:0;
 }
 static boolean heated(World w,BlockPos pos){return heat(w,pos)!=0;}
 static boolean brewing(int a){return cooked(a)>=0;}
 static boolean wrong(int a,int heat){return a!=WATER&&heat!=0&&heat!=(a==NIGHT_COOK?2:1);}
 static void change(World w,BlockPos pos,BlockState state,int phase,int seconds,SoundEvent sound){
  w.setBlockState(pos,state.with(PHASE,phase).with(SECONDS,seconds),Block.NOTIFY_LISTENERS);
  if(brewing(phase))w.scheduleBlockTick(pos,state.getBlock(),20);
  if(sound!=null)w.playSound(null,pos,sound,SoundCategory.BLOCKS,.68f,1.06f);
 }
 public void scheduledTick(BlockState s,ServerWorld w,BlockPos pos,Random random){
  int a=s.get(PHASE);if(!brewing(a))return;
  if(!heated(w,pos)){w.scheduleBlockTick(pos,this,20);return;}
  if(wrong(a,heat(w,pos))){change(w,pos,s,RUINED,0,SoundEvents.BLOCK_FIRE_EXTINGUISH);return;}
  int n=s.get(SECONDS)+1;
  if(n<(a==WATER?Rules.current.heatSeconds:Rules.current.brewSeconds)){
   change(w,pos,s,a,n,null);return;
  }
  int next=cooked(a);
  change(w,pos,s,next,0,a==WATER?SoundEvents.BLOCK_BUBBLE_COLUMN_BUBBLE_POP:SoundEvents.BLOCK_BREWING_STAND_BREW);
  w.spawnParticles(a==WATER?ParticleTypes.CLOUD:Wand.dust(color(next),.9f),pos.getX()+.5,pos.getY()+1.01,pos.getZ()+.5,10,.14,.07,.14,.024);
 }
 public void randomDisplayTick(BlockState s,World w,BlockPos pos,Random rng){
  int a=s.get(PHASE);if(a==EMPTY)return;
  double x=pos.getX()+.28+rng.nextDouble()*.44,z=pos.getZ()+.28+rng.nextDouble()*.44;
  if(result(a)>=0)w.addParticle(Wand.dust(color(a),.65f),x,pos.getY()+.96,z,0,.025,0);
  else if(heated(w,pos)){
   w.addParticle(ParticleTypes.BUBBLE_POP,x,pos.getY()+.89,z,0,.05,0);
   if(a!=WATER)w.addParticle(ParticleTypes.CLOUD,x,pos.getY()+.92,z,0,.035,0);
  }
 }
 static void exchange(PlayerEntity p,Hand hand,Item result){
  ItemStack input=p.getStackInHand(hand);
  if(p.isCreative()){
   if(!result.equals(Items.BUCKET))p.getInventory().offerOrDrop(new ItemStack(result));
  }else{
   input.decrement(1);
   if(input.isEmpty())p.setStackInHand(hand,new ItemStack(result));
   else p.getInventory().offerOrDrop(new ItemStack(result));
  }
 }
 public ActionResult onUse(BlockState s,World world,BlockPos pos,PlayerEntity p,Hand hand,BlockHitResult hit){
  if(world.isClient)return ActionResult.SUCCESS;
  var w=(ServerWorld)world;int a=s.get(PHASE);ItemStack in=p.getStackInHand(hand);
  int burner=s.get(BURNER);
  if(in.isOf(Items.FLINT_AND_STEEL)||in.isOf(Items.SOUL_SAND)||in.isOf(Items.SOUL_SOIL)||in.getItem() instanceof ShovelItem){
   int next=in.getItem() instanceof ShovelItem?0:in.isOf(Items.FLINT_AND_STEEL)?1:2;
   if(next==2&&burner==0){hint(p,"先点燃炉架");return ActionResult.SUCCESS;}
   if(next!=burner){
    if(!p.isCreative()){
     if(next==2)in.decrement(1);else in.damage(1,p,user->user.sendToolBreakStatus(hand));
    }
    change(w,pos,s.with(BURNER,next),a,s.get(SECONDS),next==0?SoundEvents.BLOCK_FIRE_EXTINGUISH:SoundEvents.ITEM_FLINTANDSTEEL_USE);
   }
  }else if(p.isSneaking()&&in.isEmpty()&&a!=EMPTY){
   change(w,pos,s,EMPTY,0,SoundEvents.ITEM_BUCKET_EMPTY);hint(p,"已清空");
  }else if(a==EMPTY){
   if(in.isOf(Items.WATER_BUCKET)){
    exchange(p,hand,Items.BUCKET);change(w,pos,s,WATER,0,SoundEvents.ITEM_BUCKET_EMPTY);
    hint(p,heated(w,pos)?"开始加热":"等待点火");
   }else hint(p,"先加水 · 点燃炉架");
  }else if(result(a)>=0){
   if(in.isOf(Items.GLASS_BOTTLE)){
    exchange(p,hand,item(products[result(a)]));
    change(w,pos,s,EMPTY,0,SoundEvents.ITEM_BOTTLE_FILL);
   }else hint(p,a==RUINED?"配方失效 · 可装瓶或清空":"熬制完成 · 可装瓶");
  }else if(!heated(w,pos))hint(p,"热源不足 · 进度保留");
  else if(brewing(a)){
   int total=a==WATER?Rules.current.heatSeconds:Rules.current.brewSeconds;
   hint(p,(a==WATER?"加热":"熬制")+" · "+s.get(SECONDS)+" / "+total+" 秒");
  }else{
   boolean spoon=in.isOf(item("stirring_spoon"));
   int next=stir(a);
   if(spoon){
    if(a==HOT){hint(p,"等待投料");return ActionResult.SUCCESS;}
    if(wrong(next,heat(w,pos)))next=RUINED;
   }else{
    var ingredient=ingredients.entrySet().stream().filter(e->in.isOf(item(e.getKey()))).findFirst();
    if(ingredient.isEmpty()){
     hint(p,next!=RUINED?"配料齐备 · 用勺搅拌":"可加入原料");return ActionResult.SUCCESS;
    }
    next=combine(a,ingredient.get().getValue());
    if(!p.isCreative()){
     if(in.isOf(item("horklump_juice")))exchange(p,hand,Items.GLASS_BOTTLE);
     else in.decrement(1);
    }
   }
   change(w,pos,s,next,0,next==RUINED?SoundEvents.BLOCK_FIRE_EXTINGUISH:spoon?SoundEvents.ITEM_BUCKET_FILL:SoundEvents.ENTITY_GENERIC_SPLASH);
   if(next==RUINED){
    w.spawnParticles(ParticleTypes.WITCH,pos.getX()+.5,pos.getY()+1,pos.getZ()+.5,16,.18,.08,.18,.05);
    hint(p,"配方失效 · 可装瓶或清空");
   }else if(spoon){
    for(int i=0;i<23;i++){
     double v=i*.55,r=.25-i*.008;
     Wand.dot(w,new Vec3d(pos.getX()+.5+r*Math.cos(v),pos.getY()+.9+i*.006,pos.getZ()+.5+r*Math.sin(v)),Wand.dust(color(a),.62f));
    }
    hint(p,"已搅拌 · 保持加热");
   }else hint(p,stir(next)==RUINED?"继续加入原料":"配料齐备 · 用勺搅拌");
  }
  return ActionResult.SUCCESS;
 }
 static class Draught extends Item {
  final boolean healing;
  final String key;
  Draught(String k){super(new Settings().maxCount(16));key=k;healing=k.equals("wiggenweld");}
  public UseAction getUseAction(ItemStack s){return UseAction.DRINK;}
  public int getMaxUseTime(ItemStack s){return healing?28:12;}
  public TypedActionResult<ItemStack> use(World w,PlayerEntity p,Hand h){
   if(!w.isClient&&healing&&Drain.locked(p)){
    return TypedActionResult.fail(p.getStackInHand(h));
   }
   return ItemUsage.consumeHeldItem(w,p,h);
  }
  public ItemStack finishUsing(ItemStack s,World w,LivingEntity user){
   if(w.isClient||!(user instanceof PlayerEntity p))return s;
   if(healing){
    if(Drain.locked(p)){return s;}
    p.heal((float)Rules.current.brewHeal);
   }else if(key.equals("unknown_brew")){
    var effects=new net.minecraft.entity.effect.StatusEffect[]{StatusEffects.POISON,StatusEffects.HUNGER,StatusEffects.BLINDNESS,StatusEffects.WEAKNESS,StatusEffects.SLOWNESS};
    p.addStatusEffect(new net.minecraft.entity.effect.StatusEffectInstance(effects[w.random.nextInt(effects.length)],Rules.current.mysteryTicks));
   }else if(key.equals("night_brew")||key.equals("ember_brew")){
    p.addStatusEffect(new net.minecraft.entity.effect.StatusEffectInstance(key.equals("night_brew")?StatusEffects.NIGHT_VISION:StatusEffects.FIRE_RESISTANCE,Rules.current.brewBuffTicks));
   }else{
    Wand.dazed.remove(p);p.removeStatusEffect(StatusEffects.SLOWNESS);
    var weakness=p.getStatusEffect(StatusEffects.WEAKNESS);
    if(weakness!=null&&weakness.getAmplifier()==10)p.removeStatusEffect(StatusEffects.WEAKNESS);
   }
   if(p.isCreative())return s;
   s.decrement(1);
   if(s.isEmpty())return new ItemStack(Items.GLASS_BOTTLE);
   p.getInventory().offerOrDrop(new ItemStack(Items.GLASS_BOTTLE));return s;
  }
 }
 static class Dittany extends CropBlock{
  Dittany(){super(Settings.copy(Blocks.WHEAT));}
  protected ItemConvertible getSeedsItem(){return item("dittany_seeds");}
  public ActionResult onUse(BlockState s,World world,BlockPos pos,PlayerEntity p,Hand hand,BlockHitResult hit){
   if(!p.getStackInHand(hand).isEmpty())return ActionResult.PASS;
   if(!world.isClient){
    if(!isMature(s))hint(p,"生长进度 · "+getAge(s)+" / "+getMaxAge());
    else{
     give(p,"dittany_leaf",1+world.random.nextInt(2));
     if(world.random.nextInt(3)==0)give(p,"dittany_seeds",1);
     world.setBlockState(pos,withAge(2),Block.NOTIFY_LISTENERS);
     world.playSound(null,pos,SoundEvents.BLOCK_SWEET_BERRY_BUSH_PICK_BERRIES,SoundCategory.BLOCKS,.78f,1.1f);
    }
   }
   return ActionResult.SUCCESS;
  }
 }
}