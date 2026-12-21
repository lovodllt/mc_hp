package hp;
import net.minecraft.entity.player.*;
import net.minecraft.inventory.SimpleInventory;
import net.minecraft.item.*;
import net.minecraft.registry.Registries;
import net.minecraft.screen.*;
import net.minecraft.screen.slot.Slot;
import net.minecraft.sound.*;
import java.util.List;

class Bench extends ScreenHandler{
 final SimpleInventory parts=new SimpleInventory(3);
 final ScreenHandlerContext context;
 final Property remaining=Property.create(), affinity=Property.create(), hints=Property.create();
 final PlayerEntity owner;
 public void sendContentUpdates(){
  if(!owner.getWorld().isClient){
   remaining.set(WandState.remaining(owner));
   String wood=material(parts.getStack(0),0);
   affinity.set(wood==null?-1:WandState.innate(owner,wood));
   hints.set(Rules.current.showHints?1:0);
  }
  super.sendContentUpdates();
 }
 static String material(ItemStack stack,int slot){
  var id=Registries.ITEM.getId(stack.getItem());
  String k=id.getPath();
  if(slot==1)return Workshop.cores.contains(k)&&stack.isOf(Workshop.item(k))?k:null;
  if(slot==2)return stack.isOf(Workshop.item("brass_ring"))||stack.isOf(Workshop.item("moonsilver_ring"))?k:null;
  if(!List.of("minecraft","mc_hp").contains(id.getNamespace()))return null;
  if(k.equals("pale_oak_blank"))return "pale_oak";
  if(k.equals("bamboo"))return k;
  k=k.replaceFirst("^stripped_","");
  String wood=k.replaceFirst("_(planks|log|wood|stem|hyphae|block)$","");
  return !wood.equals(k)&&Magic.items.containsKey("wand_"+wood+"_dragon_none")?wood:null;
 }
 Bench(int id,PlayerInventory inv,ScreenHandlerContext ctx){
  super(Workshop.type,id);context=ctx;owner=inv.player;addProperty(remaining);addProperty(affinity);addProperty(hints);
  for(int i=0;i<3;i++)addSlot(new Slot(parts,i,30+i*46,42){
   public boolean canInsert(ItemStack s){return material(s,getIndex())!=null;}
   public int getMaxItemCount(){return getIndex()==2?2:1;}
  });
  for(int i=0;i<36;i++)addSlot(new Slot(inv,(i+9)%36,20+i%9*18,i<27?132+i/9*18:190));
 }
 ItemStack result(){
  String w=material(parts.getStack(0),0),core=material(parts.getStack(1),1);
  int n=parts.getStack(2).getCount();
  if(parts.getStack(0).getCount()!=1||parts.getStack(1).getCount()!=1||w==null||core==null||n>2||n>0&&material(parts.getStack(2),2)==null)return ItemStack.EMPTY;
  Item item=Workshop.item("wand_"+w+"_"+core+"_"+List.of("none","single","double").get(n));
  if(item==null)return ItemStack.EMPTY;
  var wand=new ItemStack(item);
  if(n>0&&parts.getStack(2).isOf(Workshop.item("moonsilver_ring"))){
   wand.getOrCreateNbt().putBoolean("MoonRing",true);
   wand.setCustomName(net.minecraft.text.Text.literal(wand.getName().getString().replace("双环","月银双环").replace("单环","月银单环")));
  }
  return wand;
 }
 public boolean canUse(PlayerEntity p){return canUse(context,p,Magic.blocks.get("wand_bench"));}
 public boolean onButtonClick(PlayerEntity p,int id){
  var s=result();if(id!=0||s.isEmpty()||!canUse(p)||p.isSpectator()||p.getWorld().isClient)return false;
  if(p!=owner||p.currentScreenHandler!=this||WandState.remaining(p)==0)return false;
  WandState.crafted(p);
  parts.clear();p.getInventory().offerOrDrop(s);
  context.run((w,pos)->w.playSound(null,pos,SoundEvents.BLOCK_ENCHANTMENT_TABLE_USE,SoundCategory.BLOCKS,.8f,1.2f));
  sendContentUpdates();return true;
 }
 public void onClosed(PlayerEntity p){super.onClosed(p);context.run((w,pos)->dropInventory(p,parts));}
 public ItemStack quickMove(PlayerEntity p,int i){
  Slot from=getSlot(i);var s=from.getStack();var old=s.copy();
  if(s.isEmpty())return ItemStack.EMPTY;
  if(i<3){if(!insertItem(s,3,39,true))return ItemStack.EMPTY;}
  else{
   int dest=0;while(dest<3&&!getSlot(dest).canInsert(s))dest++;
   if(dest==3)return ItemStack.EMPTY;
   Slot to=getSlot(dest);int n=Math.min(s.getCount(),to.getMaxItemCount()-to.getStack().getCount());
   if(n<=0||(!to.getStack().isEmpty()&&!ItemStack.canCombine(to.getStack(),s)))return ItemStack.EMPTY;
   if(to.getStack().isEmpty())to.setStack(s.split(n));else{to.getStack().increment(n);s.decrement(n);to.markDirty();}
  }
  if(s.isEmpty())from.setStack(ItemStack.EMPTY);else from.markDirty();
  from.onTakeItem(p,s);return old;
 }
}