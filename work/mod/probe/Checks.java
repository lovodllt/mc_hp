package hp;
import net.minecraft.entity.*;
import net.minecraft.entity.effect.StatusEffects;
import net.minecraft.item.*;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.*;
import net.minecraft.util.math.*;
import net.minecraft.block.Blocks;
class Checks {
 static LivingEntity fireTarget;
 static BlockPos oldLamp;
 static ItemStack stack(String key,int n){return new ItemStack(Workshop.item(key),n);}
 static void test(String what,boolean pass){System.out.println("HP_CHECK "+what+" "+pass);}
 static void use(ServerPlayerEntity p,BlockPos q){
  var w=p.getServerWorld();w.getBlockState(q).onUse(w,p,Hand.MAIN_HAND,new net.minecraft.util.hit.BlockHitResult(q.toCenterPos(),Direction.UP,q,false));
 }
 static void workshop(ServerPlayerEntity p){
  var w=p.getServerWorld();var inv=p.getInventory();p.teleport(w,-2.5,-59,-1.5,180,8);
  var sign=(net.minecraft.block.entity.SignBlockEntity)w.getBlockEntity(Showcase.at(-8,0,-4));
  test("SIGNS",sign!=null&&sign.getFrontText().getMessage(1,false).getString().equals("草药工坊")&&w.getBlockEntity(Showcase.at(-8,2,-5)) instanceof net.minecraft.block.entity.HangingSignBlockEntity);
  inv.clear();inv.selectedSlot=0;
  var at=Showcase.at(-3,0,-3);
  use(p,at);Bench h=(Bench)p.currentScreenHandler;
  int variants=0;
  for(var record:Magic.lines("index.tsv")){
   var row=record.split("\t");if(!row[0].equals("wand"))continue;
   String k=row[3];String plank=k.equals("pale_oak")?"mc_hp:pale_oak_blank":(java.util.Arrays.asList(Woods.species).contains(k)?"mc_hp:":"minecraft:")+k+"_planks";
   h.parts.setStack(0,new ItemStack(net.minecraft.registry.Registries.ITEM.get(new Identifier(plank))));
   h.parts.setStack(1,stack(row[2],1));h.parts.setStack(2,stack("brass_ring",java.util.List.of("none","single","double").indexOf(row[4])));
   if(h.result().isOf(Workshop.item(row[1])))variants++;
  }
  var result=h.result();test("BENCH_135",variants==135&&h.onButtonClick(p,0)&&h.parts.isEmpty()&&!h.onButtonClick(p,0)&&Workshop.quantity(p,result.getItem())==1);
  h.parts.setStack(0,new ItemStack(Items.OAK_PLANKS));h.parts.setStack(1,stack("dragon",1));
  test("LIMIT",!h.result().isEmpty()&&!h.onButtonClick(p,0)&&h.parts.getStack(1).getCount()==1&&h.parts.getStack(0).getCount()==1&&WandState.remaining(p)==0);
  p.closeHandledScreen();inv.clear();inv.setStack(0,stack("sickle",17));p.getMainHandStack().use(w,p,Hand.MAIN_HAND);
  test("COINS",Workshop.value(p)==493&&p.getMainHandStack().isOf(Workshop.item("galleon")));
  Workshop.shop(p,Hand.MAIN_HAND);
  test("TRADE",Workshop.value(p)==464&&Workshop.quantity(p,Workshop.item("unicorn"))==1);
  inv.clear();p.equipStack(EquipmentSlot.HEAD,stack("earmuffs",1));var crop=Showcase.at(-4,0,-2);
  use(p,crop);test("HARVEST",Workshop.quantity(p,Workshop.item("mandrake_root"))==1&&w.getBlockState(crop).isAir());
  use(p,Showcase.at(-6,1,-5));p.equipStack(EquipmentSlot.OFFHAND,stack("pestle",1));use(p,Showcase.at(-5,1,-5));
  test("GRIND",Workshop.quantity(p,Workshop.item("root_slices"))==1&&Workshop.quantity(p,Workshop.item("root_powder"))==1);
  int recipes=0;var manager=w.getRecipeManager();
  for(var e:Magic.items.entrySet())if(manager.get(Magic.id(e.getKey())).isPresent())recipes++;
  System.out.println("HP_RECIPES "+recipes);
  int decorations=0;
  for(String row:Magic.lines("decor.tsv")){
   String key=row.split("\t")[0];
   if(Magic.blocks.get(key) instanceof Decoration b&&Magic.items.get(key)==b.asItem()
      &&b.getStateManager().getStates().size()==4&&manager.get(Magic.id(key)).isPresent())decorations++;
  }
  test("DECOR",decorations==12);
  int boats=0;
  for(var e:Woods.boats.entrySet()){
   var b=e.getValue().create(w);
   if(b.asItem()==Workshop.item(e.getKey())&&b instanceof net.minecraft.entity.vehicle.ChestBoatEntity==e.getKey().contains("chest"))boats++;
   b.setPosition(-5,-59,1);w.spawnEntity(b);
  }
  test("BOATS",boats==6);
  int trees=0;var rng=net.minecraft.util.math.random.Random.create(715);
  for(int i=0;i<6;i++){
   String key=Woods.species[i%3];
   var q=Showcase.at((i%3-1)*17,0,-28-16*(i/3));w.getChunk(q);w.setBlockState(q.down(),Blocks.DIRT.getDefaultState());
   var sap=(Woods.Sapling)Magic.blocks.get(key+"_sapling");w.setBlockState(q,sap.getDefaultState());
   sap.grow(w,rng,q,w.getBlockState(q));w.setBlockState(q.up(),Blocks.STONE.getDefaultState());
   sap.grow(w,rng,q,w.getBlockState(q));if(!w.getBlockState(q).isOf(sap)||!w.getBlockState(q.up()).isOf(Blocks.STONE))continue;
   w.removeBlock(q.up(),false);sap.grow(w,rng,q,w.getBlockState(q));
   if(w.getBlockState(q).isOf(Magic.blocks.get(key+"_log")))trees++;
  }
  test("TREES",trees==6);
  p.teleport(w,4.5,-59,0,180,3);fireTarget=w.getEntitiesByClass(LivingEntity.class,new Box(4,-59,-6,5,-56,-4),e->true).get(0);
  System.out.println("AIM "+p.getEyePos()+" "+p.getRotationVec(1)+" "+fireTarget+" "+fireTarget.getBoundingBox());
  Wand.cast(w,p,4);oldLamp=BlockPos.ofFloored(p.getEyePos());Wand.cast(w,p,5);
  for(Entity e:w.iterateEntities())if(e instanceof net.minecraft.entity.projectile.SmallFireballEntity)System.out.println("FIREBALL "+e.getPos()+" "+e.getVelocity());
 }
 static LivingEntity dummy;
 static void step(int n,ServerPlayerEntity p){
  ServerWorld w=p.getServerWorld();
  if(n==263){Expansion.start(p);}
  else if(n==297){Expansion.enter(p);}
  else if(n==352){Expansion.finish(p);}
  else if(n==175){
   p.teleport(w,-2.0,-59,2.0,151,16);
  }else if(n==210){
   workshop(p);
  }else if(n==235){
   System.out.println("HEALTH "+fireTarget.getHealth()+" FIRE_TICKS "+fireTarget.getFireTicks());test("FIRE",fireTarget.isOnFire());
   test("LIGHT",w.getBlockState(oldLamp).isOf(Spells.light)&&w.getLightLevel(net.minecraft.world.LightType.BLOCK,oldLamp)>=14);
   p.teleport(w,1.5,-59,0,180,0);
  }else if(n==254){
   var q=BlockPos.ofFloored(p.getEyePos());
   test("FOLLOW",!w.getBlockState(oldLamp).isOf(Spells.light)&&w.getBlockState(q).isOf(Spells.light));
   Wand.cast(w,p,4);
   test("DARK",!w.getBlockState(q).isOf(Spells.light)&&!Spells.lights.containsKey(p));
  }else if(n==65){
   System.out.println("HP_SPAWN "+p.getMainHandStack()+" AT "+p.getPos());
   System.out.println("HP_SAMPLES "+w.getEntitiesByClass(Beast.class,p.getBoundingBox().expand(24),e->true).size());
   p.teleport(w,6.5,-59,0,180,2);
   dummy=w.getEntitiesByClass(LivingEntity.class,new Box(6,-59,-6,7,-56,-4),e->true).get(0);
  }else if(n==86){
   for(int j=0;j<15&&!dummy.getMainHandStack().isEmpty();j++)Wand.cast(w,p,0);
   System.out.println("HP_DISARM "+dummy.getMainHandStack().isEmpty());
   Wand.cast(w,p,1);
  }else if(n==96){
   System.out.println("HP_STUN "+dummy.hasStatusEffect(StatusEffects.SLOWNESS)+" "+dummy.getPos());
   Wand.cast(w,p,3);
   System.out.println("HP_AVADA "+!dummy.isAlive());
  }else if(n==112){
   Wand.cast(w,p,2);
   System.out.println("HP_STAG "+Wand.spirits.size());
  }else if(n==141){
   var broom=Magic.items.get("broom_oak");p.getInventory().selectedSlot=4;
   broom.use(w,p,Hand.MAIN_HAND);
   System.out.println("HP_RIDE "+p.hasVehicle());
  }else if(n==160){
   p.stopRiding();p.getInventory().selectedSlot=0;
   System.out.println("HP_DISMOUNT "+!p.hasVehicle());
  }
 }
}