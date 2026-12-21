package hp;
import java.util.*;
import net.minecraft.block.*;
import net.minecraft.entity.*;
import net.minecraft.entity.player.*;
import net.minecraft.entity.effect.*;
import net.minecraft.item.*;
import net.minecraft.registry.*;
import net.minecraft.screen.*;
import net.minecraft.sound.*;
import net.minecraft.text.Text;
import net.minecraft.util.*;
import net.minecraft.util.hit.BlockHitResult;
import net.minecraft.util.math.*;
import net.minecraft.util.shape.*;
import net.minecraft.world.*;
import net.minecraft.server.world.ServerWorld;
import net.minecraftforge.common.extensions.IForgeMenuType;

class Workshop {
 static ScreenHandlerType<Bench> type;
 static final List<String> cores=List.of("unicorn","dragon","phoenix");
 static final String[] money={"knut","sickle","galleon"};
 static final String[] offers={"unicorn","dragon","phoenix","mandrake_seeds","willow_sapling","holly_sapling","hawthorn_sapling","pale_oak_blank","floo_powder","floo_box","floo_permit","dittany_seeds","horklump_juice","fluxweed_seeds"};
 static final int[] prices={29,87,493,4,9,9,9,12,58,928,493,5,6,12};
 static void blocks(){
  Woods.blocks();Signs.blocks();Spells.register();Minerals.register();Decoration.register();
  Magic.block("mandrake",new Mandrake());
  for(String k:List.of("wand_bench","cutting_board","mortar","ledger","candle_cluster","scroll_stack","potion_shelf","brass_lantern"))
   Magic.block(k,new Fixture(k));
 }
 static void entities(){Woods.entities();}
 static void items(){
  Signs.items();Minerals.items();
  Magic.add("dittany_seeds",new AliasedBlockItem(Magic.blocks.get("dittany"),new Item.Settings()));
  Magic.add("dittany_leaf",new Item(new Item.Settings()));
  Magic.add("horklump_juice",new Item(new Item.Settings()));
  Herbs.items();
  Magic.add("stirring_spoon",new Item(new Item.Settings().maxCount(1)));
  for(String k:Brewing.products)Magic.add(k,new Brewing.Draught(k));
  for(String k:List.of("unicorn","dragon","phoenix","brass_ring","pale_oak_blank","mandrake_root","root_slices","root_powder","pestle"))Magic.add(k,new Item(new Item.Settings()));
  for(int i=0;i<3;i++)Magic.add(money[i],new Coin(i));
  for(String s:Woods.species)for(String suffix:List.of("_boat","_chest_boat"))Magic.add(s+suffix,new Woods.Vessel(s+suffix));
  Magic.add("mandrake_seeds",new AliasedBlockItem(Magic.blocks.get("mandrake"),new Item.Settings()));
  Magic.add("earmuffs",new ArmorItem(ArmorMaterials.LEATHER,ArmorItem.Type.HELMET,new Item.Settings()){
   public String getArmorTexture(ItemStack s,Entity e,EquipmentSlot slot,String hint){return "mc_hp:textures/models/armor/earmuffs.png";}
  });
 }
 static void menu(){
  type=Registry.register(Registries.SCREEN_HANDLER,Magic.id("wand_bench"),IForgeMenuType.create((id,inv,data)->new Bench(id,inv,ScreenHandlerContext.EMPTY)));
 }
 static Item item(String k){return Magic.items.get(k);}
 static void give(PlayerEntity p,String k,int n){
  while(n>0){int count=Math.min(n,64);p.getInventory().offerOrDrop(new ItemStack(item(k),count));n-=count;}
 }
 static void hint(PlayerEntity p,String s){if(Rules.current.showHints)note(p,s);}
 static String instructions(String s){return Rules.current.showHints?s:"";}
 static void note(PlayerEntity p,String s){p.sendMessage(Text.literal(s),true);}
 static int quantity(PlayerEntity p,Item item){
  int n=0;for(ItemStack s:p.getInventory().main)if(s.isOf(item))n+=s.getCount();return n;
 }
 static void take(PlayerEntity p,Item item,int n){
  for(ItemStack s:p.getInventory().main)if(s.isOf(item)){int d=Math.min(n,s.getCount());s.decrement(d);n-=d;if(n==0)break;}
  p.getInventory().markDirty();
 }
 static int value(PlayerEntity p){return quantity(p,item("knut"))+29*quantity(p,item("sickle"))+493*quantity(p,item("galleon"));}
 static class Coin extends Item{
  int i;Coin(int i){super(new Settings());this.i=i;}
  public TypedActionResult<ItemStack> use(World w,PlayerEntity p,Hand hand){
   var s=p.getStackInHand(hand);if(hand!=Hand.MAIN_HAND)return TypedActionResult.pass(s);
   if(!w.isClient){
    boolean split=p.isSneaking();int to=i+(split?-1:1);
    if(to<0||to>2){hint(p,"右键合并，潜行右键拆分");return TypedActionResult.fail(s);}
    int rate=Math.min(i,to)==0?29:17,need=split?1:rate;
    if(quantity(p,this)<need){note(p,"数量不足 · 需要 "+need+" 枚");return TypedActionResult.fail(s);}
    take(p,this,need);give(p,money[to],split?rate:1);note(p,"兑换完成 · 总值 "+value(p)+" 纳特");
    p.getItemCooldownManager().set(item(money[to]),8);
   }
   return TypedActionResult.success(p.getMainHandStack());
  }
 }
 static ActionResult shop(PlayerEntity p,Hand hand){
  if(hand!=Hand.MAIN_HAND)return ActionResult.PASS;
  if(p.getWorld().isClient)return ActionResult.SUCCESS;
  ItemStack held=p.getMainHandStack();
  String key="mc_hp_offer";var data=p.getPersistentData();int i=Math.floorMod(data.getInt(key),offers.length);
  if(held.isOf(Items.EMERALD)||held.isOf(item("root_powder"))){
   boolean gem=held.isOf(Items.EMERALD);held.decrement(1);give(p,gem?"sickle":"knut",gem?1:9);
   note(p,"兑换完成 · 总值 "+value(p)+" 纳特");return ActionResult.SUCCESS;
  }
  if(held.getItem() instanceof Coin){
   int cost=prices[i],balance=value(p);
   if(balance<cost){note(p,"余额不足 · 需要 "+cost+" 纳特，现有 "+balance);return ActionResult.SUCCESS;}
   int left=balance-cost;
   for(String k:money)take(p,item(k),quantity(p,item(k)));
   give(p,"galleon",left/493);give(p,"sickle",left%493/29);give(p,"knut",left%29);
   give(p,offers[i],1);note(p,"购入 "+item(offers[i]).getName().getString()+" · 找零后余 "+left+" 纳特");return ActionResult.SUCCESS;
  }
  if(held.isEmpty()){
   if(data.contains(key))i=(i+1)%offers.length;
   data.putInt(key,i);
  }
  note(p,item(offers[i]).getName().getString()+" · "+prices[i]+" 纳特"+instructions(" | 空手换页 · 持币购买 · 持货兑换"));
  return ActionResult.SUCCESS;
 }
 static class Fixture extends Block{
  final String key;
  Fixture(String key){super(Settings.copy(Blocks.OAK_PLANKS).nonOpaque().luminance(s->key.equals("brass_lantern")?14:key.equals("candle_cluster")?11:0));this.key=key;}
  public VoxelShape getOutlineShape(BlockState state,BlockView w,BlockPos pos,ShapeContext c){
   int h=switch(key){case "cutting_board"->2;case "ledger","scroll_stack"->5;case "mortar","candle_cluster"->10;case "brass_lantern"->15;default->16;};
   int a=h==16?0:key.equals("cutting_board")?1:3;
   return createCuboidShape(a,0,a,16-a,h,16-a);
  }
  public ActionResult onUse(BlockState state,World w,BlockPos pos,PlayerEntity p,Hand hand,BlockHitResult hit){
   if(hand!=Hand.MAIN_HAND)return ActionResult.PASS;
   if(key.equals("ledger"))return shop(p,hand);
   if(key.equals("wand_bench")){
    if(!w.isClient)p.openHandledScreen(new SimpleNamedScreenHandlerFactory((id,inv,player)->new Bench(id,inv,ScreenHandlerContext.create(w,pos)),getName()));
    return ActionResult.SUCCESS;
   }
   boolean cut=key.equals("cutting_board");
   if(!cut&&!key.equals("mortar"))return ActionResult.PASS;
   if(!w.isClient){
    ItemStack s=p.getMainHandStack();
    var recipes=cut?Rules.current.cutting:Rules.current.grinding;
    var match=recipes.stream().filter(r->s.isOf(item(r.input()))&&
      (r.tool().isEmpty()||p.getOffHandStack().isOf(item(r.tool())))).findFirst();
    if(match.isEmpty()){
     hint(p,cut?"主手持适用原料右键加工":"主手持原料，副手持适用工具");return ActionResult.SUCCESS;
    }
    var recipe=match.get();s.decrement(1);give(p,recipe.output(),recipe.count());
    w.playSound(null,pos,cut?SoundEvents.BLOCK_WOOD_HIT:SoundEvents.BLOCK_GRINDSTONE_USE,SoundCategory.BLOCKS,.65f,1.2f);
   }
   return ActionResult.SUCCESS;
  }
 }
 static class Mandrake extends CropBlock{
  Mandrake(){super(Settings.copy(Blocks.WHEAT));}
  protected ItemConvertible getSeedsItem(){return item("mandrake_seeds");}
  void cry(World w,BlockPos pos,boolean mature){
   w.playSound(null,pos,SoundEvents.ENTITY_GHAST_SCREAM,SoundCategory.BLOCKS,.65f,1.7f);
   for(PlayerEntity listener:w.getEntitiesByClass(PlayerEntity.class,new Box(pos).expand(6),p->!p.isSpectator())){
    if(listener.getEquippedStack(EquipmentSlot.HEAD).isOf(item("earmuffs")))continue;
    if(mature)listener.damage(w.getDamageSources().magic(),1000);
    else {listener.addStatusEffect(new StatusEffectInstance(StatusEffects.BLINDNESS,100,0));listener.addStatusEffect(new StatusEffectInstance(StatusEffects.SLOWNESS,100,8));}
   }
  }
  public ActionResult onUse(BlockState state,World w,BlockPos pos,PlayerEntity p,Hand hand,BlockHitResult hit){
   if(p.getStackInHand(hand).isOf(Items.BONE_MEAL))return ActionResult.PASS;
   if(!w.isClient){
    if(!isMature(state)){note(p,"生长进度 · "+getAge(state)+" / "+getMaxAge()+instructions(" · 成熟后做好防护再采收"));return ActionResult.SUCCESS;}
    if(!p.getStackInHand(hand).isEmpty()){hint(p,"空手采收 · 周围六格内所有人需做好听力防护");return ActionResult.SUCCESS;}
    boolean safe=p.getEquippedStack(EquipmentSlot.HEAD).isOf(item("earmuffs"));
    cry(w,pos,true);w.removeBlock(pos,false);
    if(safe){give(p,"mandrake_root",1);give(p,"mandrake_seeds",1+w.random.nextInt(2));}
   }
   return ActionResult.SUCCESS;
  }
  public void onBreak(World w,BlockPos pos,BlockState s,PlayerEntity p){
   if(!w.isClient&&!p.isCreative()&&getAge(s)>0)cry(w,pos,isMature(s));
   super.onBreak(w,pos,s,p);
  }
 }
}