package hp;
import net.minecraft.block.*;
import net.minecraft.entity.*;
import net.minecraft.entity.effect.*;
import net.minecraft.item.*;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.state.property.Properties;
import net.minecraft.util.Hand;
import net.minecraft.util.math.*;
import net.minecraft.world.*;
import static hp.Checks.*;

final class BrewTest {
 static final BlockPos a=new BlockPos(281,-59,10),b=a.east(2),crop=a.west(2).down();
 static final Hand hand=Hand.MAIN_HAND;
 static Beast caster;
 static float before;
 static int saved;
 static boolean regen;
 static boolean shot(String name,int t){
  return name.equals("drain")&&(t==38||t==64||t==90||t==130)||name.equals("brewing")&&(t==103||t==133||t==200||t==321);
 }
 static int phase(ServerWorld w,BlockPos pos){return w.getBlockState(pos).get(Brewing.PHASE);}
 static void set(ServerWorld w,BlockPos pos,Block block){w.setBlockState(pos,block.getDefaultState());}
 static void use(ServerPlayerEntity p,BlockPos pos,ItemStack s){p.setStackInHand(hand,s);Checks.use(p,pos);}
 static void run(String name,int t,ServerPlayerEntity p){
  var w=p.getServerWorld();
  if(t==0){
   p.changeGameMode(GameMode.SURVIVAL);p.setHealth(p.getMaxHealth());
   regen=w.getGameRules().getBoolean(GameRules.NATURAL_REGENERATION);
   w.getGameRules().get(GameRules.NATURAL_REGENERATION).set(false,w.getServer());
   p.teleport(w,name.equals("drain")?315.5:281.5,-60,6,0,name.equals("brewing")?11:-9);
  }
  if(name.equals("brewing"))brew(w,t,p);else drain(w,t,p);
 }
 static void finish(ServerWorld w,ServerPlayerEntity p){
  w.getGameRules().get(GameRules.NATURAL_REGENERATION).set(regen,w.getServer());
  p.changeGameMode(GameMode.CREATIVE);p.setHealth(p.getMaxHealth());
 }
 static void brew(ServerWorld w,int t,ServerPlayerEntity p){
  if(t==5){
   test("ROSTER",Magic.types.containsKey("niffler")&&Magic.types.keySet().stream().filter(k->!k.startsWith("broom_")).count()==18);
   set(w,a.down(),Blocks.STONE);set(w,b.down(),Blocks.CAMPFIRE);
   for(var q:new BlockPos[]{a,b}){
    set(w,q,Magic.blocks.get("cauldron"));
    use(p,q,new ItemStack(Items.WATER_BUCKET));
   }
   set(w,crop.down(),Blocks.FARMLAND);
   var plant=(Brewing.Dittany)Magic.blocks.get("dittany");
   w.setBlockState(crop,plant.withAge(7));
   var data=p.getPersistentData();data.putInt("mc_hp_offer",12);
   p.setStackInHand(hand,stack("knut",6));Workshop.shop(p,hand);
   test("TRADE",p.getInventory().count(Workshop.item("horklump_juice"))==1&&Workshop.value(p)==0);
  }
  if(t==32){
   test("COLD",phase(w,a)==Brewing.WATER&&w.getBlockState(a).get(Brewing.SECONDS)==0);
   set(w,a.down(),Blocks.LAVA);
   boolean lava=Brewing.heated(w,a);
   set(w,a.down().down(),Blocks.NETHERRACK);set(w,a.down(),Blocks.FIRE);
   test("HEAT_SOURCE",lava&&Brewing.heated(w,a)&&Brewing.heated(w,b));
  }
  if(t==109){
   test("BOIL",phase(w,a)==Brewing.HOT&&phase(w,b)==Brewing.HOT);
   use(p,crop,ItemStack.EMPTY);
   test("DITTANY",p.getInventory().count(Workshop.item("dittany_leaf"))>0&&w.getBlockState(crop).get(Properties.AGE_7)<=3);
   use(p,a,stack("horklump_juice",1));
   test("ORDER",phase(w,a)==Brewing.JUICE&&p.getMainHandStack().isOf(Items.GLASS_BOTTLE));
   use(p,a,stack("dittany_leaf",1));use(p,b,stack("root_powder",1));
  }
  if(t==122){
   use(p,a,ItemStack.EMPTY);
   test("NO_HAND",phase(w,a)==Brewing.MIX);
   use(p,a,stack("stirring_spoon",1));use(p,b,stack("stirring_spoon",1));
   test("STIR",phase(w,a)==Brewing.COOK&&phase(w,b)==Brewing.STEEP);
  }
  if(t==154){
   w.setBlockState(a.down(),Blocks.CAMPFIRE.getDefaultState().with(Properties.LIT,false));
   saved=w.getBlockState(a).get(Brewing.SECONDS);
  }
  if(t==210){
   test("PAUSE",saved>0&&w.getBlockState(a).get(Brewing.SECONDS)==saved&&phase(w,a)==Brewing.COOK&&!Brewing.heated(w,a));
   set(w,a.down(),Blocks.CAMPFIRE);
  }
  if(t==326){
   test("DONE",phase(w,a)==Brewing.GREEN&&phase(w,b)==Brewing.AMBER);
   use(p,b,new ItemStack(Items.GLASS_BOTTLE));var remedy=p.getMainHandStack();
   boolean bottled=remedy.isOf(Workshop.item("restorative"))&&phase(w,b)==Brewing.EMPTY;
   Wand.dazed.put(p,w.getTime()+60);p.addStatusEffect(new StatusEffectInstance(StatusEffects.SLOWNESS,60,10));
   var result=remedy.finishUsing(w,p);
   test("REMEDY",bottled&&!Wand.stunned(p)&&!p.hasStatusEffect(StatusEffects.SLOWNESS)&&result.isOf(Items.GLASS_BOTTLE));
   use(p,a,new ItemStack(Items.GLASS_BOTTLE));var drink=p.getMainHandStack();
   test("BOTTLE",phase(w,a)==Brewing.EMPTY&&drink.isOf(Workshop.item("wiggenweld")));
   p.setHealth(8);
   test("DRINK",drink.finishUsing(w,p).isOf(Items.GLASS_BOTTLE)&&p.getHealth()==14);
   p.setStackInHand(hand,ItemStack.EMPTY);finish(w,p);
  }
 }
 static void drain(ServerWorld w,int t,ServerPlayerEntity p){
  if(t==3){
   w.setTimeOfDay(12900);p.setHealth(20);
   WandState.data(p).putDouble("mana",100);
   caster=MotionTest.spawn(w,"wraith",p.getX(),p.getZ()+4.9);
   caster.setTarget(p);
  }
  if(t==14)test("WINDUP",caster.victimId()==p.getId()&&p.getHealth()==20);
  if(t==48){
   System.out.println("HP_DRAIN_MID "+p.getHealth()+" "+WandState.mana(p));
   float health=p.getHealth();p.heal(5);
   test("NO_HEAL",health<20&&p.getHealth()==health&&Drain.locked(p));
   var drink=stack("wiggenweld",1);
   test("MANA_LOCK",WandState.mana(p)<100&&drink.finishUsing(w,p)==drink&&drink.getCount()==1&&p.getHealth()==health);
  }
  if(t==79){
   System.out.println("HP_DRAIN_END "+p.getHealth()+" "+WandState.mana(p)+" channel="+caster.victimId());
   test("SIPHON",p.getHealth()<=10&&WandState.mana(p)==0&&caster.getMaxHealth()==44&&caster.victimId()==0&&Drain.locked(p));
   p.setHealth(20);caster.setPosition(p.getX(),p.getY(),p.getZ()+1.45);caster.setTarget(p);
  }
  if(t==103){
   test("MELEE",p.getHealth()<20&&caster.victimId()==0&&caster.getAttributeValue(net.minecraft.entity.attribute.EntityAttributes.GENERIC_ATTACK_DAMAGE)==7);caster.discard();p.setHealth(10);WandState.data(p).putLong("combat",0);WandState.data(p).putLong("resume",0);
  }
  if(t==145){
   test("NO_REGEN",WandState.mana(p)==0&&Drain.locked(p)&&p.hasStatusEffect(Drain.MANA_LOCK));
   p.removeStatusEffect(Drain.HEAL_LOCK);p.heal(1);
   test("SPLIT_HEAL",p.getHealth()==11&&p.hasStatusEffect(Drain.MANA_LOCK)&&!Drain.locked(p));
   p.setHealth(10);Drain.apply(p,Drain.HEAL_LOCK,37);
  }
  if(t==176){
   p.heal(2);test("SPLIT_MANA",WandState.mana(p)>0&&p.getHealth()==10&&Drain.locked(p)&&!p.hasStatusEffect(Drain.MANA_LOCK));
  }
  if(t==192){
   p.heal(2);test("RELEASE",p.getHealth()==12&&!Drain.locked(p)&&WandState.mana(p)>0);finish(w,p);
  }
 }
 static void ready(ServerPlayerEntity p){
  var w=p.getServerWorld();
  p.teleport(w,281.5,-60,6,0,10);
  set(w,a.down(),Blocks.STONE);set(w,b.down(),Blocks.STONE);
  var pot=Magic.blocks.get("cauldron").getDefaultState();
  w.setBlockState(a,pot.with(Brewing.BURNER,1));
  w.setBlockState(b,pot.with(Brewing.BURNER,2).with(Brewing.PHASE,Brewing.HOT));
  set(w,crop.down(),Blocks.FARMLAND);
  w.setBlockState(crop,((Brewing.Dittany)Magic.blocks.get("dittany")).withAge(7));
  var inv=p.getInventory();
  inv.setStack(2,new ItemStack(Items.WATER_BUCKET));inv.setStack(3,stack("dittany_leaf",5));
  inv.setStack(4,stack("horklump_juice",5));inv.setStack(5,stack("root_powder",5));
  inv.setStack(6,stack("stirring_spoon",1));inv.setStack(7,new ItemStack(Items.GLASS_BOTTLE,6));
  inv.setStack(8,stack("wraith_spawn_egg",1));
  int i=9;
  for(String k:new String[]{"fluxweed_sprig","snare_fibre","tentacula_leaf","ashwinder_egg","ashwinder_spawn_egg","horklump_spawn_egg","fluxweed_seeds","gillyweed","unknown_brew","cauldron"})
   inv.setStack(i++,stack(k,4));
  for(Item k:new Item[]{Items.FLINT_AND_STEEL,Items.SOUL_SAND,Items.SHEARS,Items.IRON_SHOVEL})inv.setStack(i++,new ItemStack(k));
 }
}