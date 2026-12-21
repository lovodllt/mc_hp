package hp;
import java.util.Arrays;
import net.minecraft.item.ItemStack;

// Server-side. Spell indices are the stable IDs already used by older wands.
final class Loadout {
 static final String KEY="EquippedSpells";
 static int slot(int[] ids,int mode){
  for(int i=0;i<ids.length;i++)if(ids[i]==mode)return i;
  return -1;
 }
 static int[] read(ItemStack stack){
  int[] raw=stack.hasNbt()?stack.getNbt().getIntArray(KEY):new int[0];
  int[] out=new int[Rules.current.spellSlots];
  Arrays.fill(out,-1);
  int count=0;
  for(int id:raw)if(count<out.length&&id>=0&&id<Wand.SPELL.length&&slot(out,id)<0)out[count++]=id;
  for(int id:new int[]{0,1,6,4,5,2,3})if(count<out.length&&slot(out,id)<0)out[count++]=id;
  // Keep the selected spell when converting a pre-loadout wand.
  int current=Wand.mode(stack);
  if(raw.length==0&&slot(out,current)<0)out[out.length-1]=current;
  return out;
 }
 static int[] prepare(ItemStack stack){
  int[] ids=read(stack);
  var tag=stack.getOrCreateNbt();
  if(!Arrays.equals(tag.getIntArray(KEY),ids))tag.putIntArray(KEY,ids);
  if(slot(ids,Wand.mode(stack))<0)tag.putInt("Spell",ids[0]);
  return ids;
 }
 static boolean select(ItemStack stack,int mode,int replace){
  if(mode<0||mode>=Wand.SPELL.length)return false;
  int[] ids=prepare(stack);
  int index=slot(ids,mode);
  if(replace==-1){
   if(index<0)return false;
  }else{
   int old=slot(ids,replace);
   if(old<0||index>=0)return false;
   ids[old]=mode;stack.getOrCreateNbt().putIntArray(KEY,ids);
  }
  stack.getOrCreateNbt().putInt("Spell",mode);
  return true;
 }
}