package hp;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.util.*;
import net.minecraft.block.*;
import net.minecraft.entity.*;
import net.minecraft.entity.attribute.EntityAttributes;
import net.minecraft.entity.mob.MobEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.*;
import net.minecraft.registry.*;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.text.Text;
import net.minecraft.util.*;
import net.minecraft.util.math.*;
import net.minecraft.world.World;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.sound.*;
import net.minecraft.util.shape.VoxelShape;

@net.minecraftforge.fml.common.Mod("mc_hp")
public class Magic {
 public Magic(){
  var bus=net.minecraftforge.fml.javafmlmod.FMLJavaModLoadingContext.get().getModEventBus();
  WandNet.register();
  net.minecraftforge.common.MinecraftForge.EVENT_BUS.addListener(Drain::preventHealing);
  net.minecraftforge.common.MinecraftForge.EVENT_BUS.addListener(Wand::noMining);
  net.minecraftforge.common.MinecraftForge.EVENT_BUS.addListener(Rules::load);
  net.minecraftforge.common.MinecraftForge.EVENT_BUS.addListener(WandState::hurt);
  net.minecraftforge.common.MinecraftForge.EVENT_BUS.addListener(Wand::preventAttack);
  net.minecraftforge.common.MinecraftForge.EVENT_BUS.addListener(RecoverGear::joined);
  bus.addListener(this::register);
  bus.addListener(this::attributes);
  bus.addListener(Herbs::spawns);
  net.minecraftforge.common.MinecraftForge.EVENT_BUS.addListener(this::tick);
 }
 void tick(net.minecraftforge.event.TickEvent.ServerTickEvent e){if(e.phase==net.minecraftforge.event.TickEvent.Phase.END){Wand.tick(e.getServer());Spells.tick(e.getServer());Meteor.tick(e.getServer());
  e.getServer().getPlayerManager().getPlayerList().forEach(WandState::tick);}}
 static void block(String key,Block b){blocks.put(key,Registry.register(Registries.BLOCK,id(key),b));}
 static class RenderItem extends Item{
  RenderItem(Settings s){super(s);}
  public void initializeClient(java.util.function.Consumer<net.minecraftforge.client.extensions.common.IClientItemExtensions> accept){Client.renderer(accept);}
 }
 static final Map<String,Item> items=new LinkedHashMap<>();
 static final Map<String,EntityType<Beast>> types=new LinkedHashMap<>();
 static final Map<String,Block> blocks=new LinkedHashMap<>();
 static final Map<String,String> cores=new LinkedHashMap<>();
 static final Set<String> hostile=Set.of("dark_wizard","mimic","werewolf","wraith","ashwinder");
 static Identifier id(String s){return new Identifier("mc_hp",s);}
 static List<String> lines(String s){
  try(var r=new BufferedReader(new InputStreamReader(Magic.class.getResourceAsStream("/assets/mc_hp/"+s),StandardCharsets.UTF_8))){return r.lines().toList();}
  catch(IOException ex){throw new UncheckedIOException(ex);}
 }
 static void add(String key,Item i){items.put(key,Registry.register(Registries.ITEM,id(key),i));}
 static EntityType<Beast> entity(String key,float width,float height){
  var type=EntityType.Builder.<Beast>create(Beast::new,hostile.contains(key)?SpawnGroup.MONSTER:SpawnGroup.CREATURE).setDimensions(width,height).maxTrackingRange(9).trackingTickInterval(2).build("mc_hp:"+key);
  types.put(key,Registry.register(Registries.ENTITY_TYPE,id(key),type));return type;
 }
 void attributes(net.minecraftforge.event.entity.EntityAttributeCreationEvent event){
  types.forEach((key,type)->event.put(type,MobEntity.createMobAttributes()
    .add(EntityAttributes.GENERIC_MAX_HEALTH,key.equals("ashwinder")?12:key.equals("wraith")?44:hostile.contains(key)?28:type.getHeight()<1?10:24)
    .add(EntityAttributes.GENERIC_MOVEMENT_SPEED,key.equals("yueyue")?.118:hostile.contains(key)?.29:.205)
    .add(EntityAttributes.GENERIC_ATTACK_DAMAGE,key.equals("ashwinder")?3:5).build()));
 }
 static final SoundEvent[] sounds=java.util.stream.Stream.of("disarm","stun","patronus","avada","lumos","incendio","gather","meteor","wheel_tick","flick","unarm","impact","fizzle","accio","bolt")
  .map(k->SoundEvent.of(id(k))).toArray(SoundEvent[]::new);
 void register(net.minecraftforge.registries.RegisterEvent event){
  var registry=event.getRegistryKey();
  if(registry.equals(RegistryKeys.STATUS_EFFECT))Drain.register();
  if(registry.equals(RegistryKeys.SOUND_EVENT))for(var sound:sounds)Registry.register(Registries.SOUND_EVENT,sound.getId(),sound);
  if(registry.equals(RegistryKeys.BLOCK)){
   block("cauldron",new Brewing());block("dittany",new Brewing.Dittany());Herbs.blocks();Workshop.blocks();
  }
  if(registry.equals(RegistryKeys.ENTITY_TYPE)){
   for(String row:lines("index.tsv")){
    String[] f=row.split("\t");
    if(f[0].equals("mob"))entity(f[1],Float.parseFloat(f[2]),Float.parseFloat(f[3]));
    if(f[0].equals("broom"))entity(f[1],.75f,.6f);
   }
   Workshop.entities();
  }
  if(registry.equals(RegistryKeys.BLOCK_ENTITY_TYPE)){Signs.entities();Snare.register();}
  if(registry.equals(RegistryKeys.SCREEN_HANDLER))Workshop.menu();
  if(registry.equals(RegistryKeys.ITEM)){
   blocks.forEach((k,b)->{if(!k.equals("wand_light")&&!k.equals("mandrake")&&!k.equals("snare_runner")&&!Herbs.plants.contains(k)&&!k.equals("dittany")&&!k.endsWith("_sign"))add(k,b instanceof DoorBlock ? new TallBlockItem(b,new Item.Settings()):new BlockItem(b,new Item.Settings()));});
   for(String row:lines("index.tsv")){
    String[] f=row.split("\t");String k=f[1];
    switch(f[0]){
     case "wand"->{cores.put(k,f[2]);add(k,new Wand(f[2],f[3]));}
     case "mob"->add(k+"_spawn_egg",new net.minecraftforge.common.ForgeSpawnEggItem(()->types.get(k),0x2e3544|((k.hashCode()>>4)&0x915090),0xf9cb78,new Item.Settings()));
     case "broom"->add(k,new Broom(k));
     case "tool"->add(k,k.equals("fireworks")?new Fireworks():new Drink());
    }
   }
   Workshop.items();add("meteor_caller",new Meteor());
   System.out.println("HP_ITEMS "+items.size()+" BLOCKS "+blocks.size());
  }
  if(registry.equals(RegistryKeys.ITEM_GROUP)){group("main","mooncalf_spawn_egg",false);group("wands","wand_hawthorn_phoenix_double",true);}
 }
 static void group(String name,String icon,boolean wands){
  Registry.register(Registries.ITEM_GROUP,id(name),ItemGroup.builder().displayName(Text.translatable("itemGroup.mc_hp."+name))
   .icon(()->new ItemStack(items.get(icon))).entries((ctx,e)->items.forEach((k,i)->{if(cores.containsKey(k)==wands)e.add(i);})).build());
 }
 static class Drink extends RenderItem{
  Drink(){super(new Settings().maxCount(16).food(new FoodComponent.Builder().hunger(4).saturationModifier(.5f).alwaysEdible().build()));}
  public UseAction getUseAction(ItemStack s){return UseAction.DRINK;}
 }
 static class Fireworks extends RenderItem{
  Fireworks(){super(new Settings());}
  public ActionResult useOnBlock(ItemUsageContext c){
   if(c.getWorld() instanceof ServerWorld w){
    Vec3d v=c.getHitPos();w.playSound(null,c.getBlockPos(),SoundEvents.ENTITY_FIREWORK_ROCKET_LAUNCH,SoundCategory.PLAYERS,.8f,1);
    for(int i=0;i<4;i++){
     var rocket=new ItemStack(Items.FIREWORK_ROCKET);
     var fire=rocket.getOrCreateSubNbt("Fireworks");fire.putByte("Flight",(byte)1);
     var exp=new net.minecraft.nbt.NbtCompound();exp.putIntArray("Colors",new int[]{0xffd774,0xc282ff,0xfd4857});exp.putByte("Type",(byte)(i%3));exp.putBoolean("Trail",true);
     var list=new net.minecraft.nbt.NbtList();list.add(exp);fire.put("Explosions",list);
     var rocketEntity=new net.minecraft.entity.projectile.FireworkRocketEntity(w,v.x,v.y+.22,v.z,rocket);
     rocketEntity.setVelocity((i%2-.5)*.12,.12,(i/2-.5)*.12);w.spawnEntity(rocketEntity);
    }
    if(c.getPlayer()!=null&&!c.getPlayer().isCreative())c.getStack().decrement(1);
   }
   return ActionResult.SUCCESS;
  }
 }
 static class Broom extends RenderItem{
  final String key;
  Broom(String s){super(new Settings().maxCount(1));key=s;}
  public TypedActionResult<ItemStack> use(World w,PlayerEntity p,Hand hand){
   if(!w.isClient&&!p.hasVehicle()){
    Beast mob=types.get(key).create(w);mob.refreshPositionAndAngles(p.getX(),p.getY()+.3,p.getZ(),p.getYaw(),0);
    if(w.isSpaceEmpty(mob)&&w.spawnEntity(mob))p.startRiding(mob,true);
   }
   return TypedActionResult.success(p.getStackInHand(hand));
  }
 }
}
