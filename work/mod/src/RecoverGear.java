package hp;

import java.util.*;
import net.minecraft.entity.*;
import net.minecraft.entity.ai.goal.Goal;
import net.minecraft.entity.mob.MobEntity;
import net.minecraft.server.MinecraftServer;
import net.minecraft.util.math.*;
import net.minecraft.util.hit.HitResult;
import net.minecraft.world.RaycastContext;
import net.minecraft.item.ItemStack;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundEvents;

// Track actual dropped entities. Only a bound wand can be recognised after going through an inventory.
final class RecoverGear extends Goal {
 static final String OWNER="mc_hp_npc_owner";
 static boolean bound(ItemStack s){return s.getItem() instanceof Wand&&s.hasNbt()&&s.getNbt().containsUuid(OWNER);}
 static boolean owns(MobEntity npc,ItemStack s){return bound(s)&&npc.getUuid().equals(s.getNbt().getUuid(OWNER));}
 static void bind(Beast npc,ItemStack s){
  if(s.getItem() instanceof Wand&&!bound(s))s.getOrCreateNbt().putUuid(OWNER,npc.getUuid());
 }
 static boolean npc(String key){
  return switch(key){case "dark_wizard","watch","librarian","apothecary"->true;default->false;};
 }
 private final MobEntity npc;
 private static final String DATA="mc_hp_recovery",LOOT="mc_hp_restore_loot";
 private static final Map<MobEntity,Long> lootTimers=new WeakHashMap<>();
 private static RecoverGear attach(MobEntity mob){
  if(mob instanceof Beast b&&b.recovery!=null)return b.recovery;
  for(var entry:mob.goalSelector.getGoals())if(entry.getGoal() instanceof RecoverGear g)return g;
  RecoverGear goal=new RecoverGear(mob);mob.goalSelector.add(0,goal);return goal;
 }
 static void joined(net.minecraftforge.event.entity.EntityJoinLevelEvent event){
  if(event.getLevel().isClient||!(event.getEntity() instanceof MobEntity m))return;
  var n=m.getPersistentData();
  if(n.contains(DATA))attach(m).read(n.getCompound(DATA));
  if(n.contains(LOOT))lootTimers.put(m,n.getLong(LOOT));
 }
 static void onLoss(MobEntity mob,EquipmentSlot slot,ItemEntity item){
  var recovery=attach(mob);recovery.lost(slot,item);
  // Vanilla auto-looting would otherwise let a mob bypass the player's head start.
  if(mob.canPickUpLoot()||lootTimers.containsKey(mob)){
   mob.setCanPickUpLoot(false);
   long end=mob.getWorld().getTime()+Rules.current.recoverDelay;
   lootTimers.put(mob,end);mob.getPersistentData().putLong(LOOT,end);
  }
 }
 static void tick(MinecraftServer server){
  lootTimers.entrySet().removeIf(entry->{
   var mob=entry.getKey();
   if(mob.isRemoved()||mob.getServer()!=server)return true;
   if(mob.getWorld().getTime()<entry.getValue())return false;
   mob.setCanPickUpLoot(true);mob.getPersistentData().remove(LOOT);return true;
  });
 }
 void save(){
  if(npc instanceof Beast b&&b.recovery==this)return;
  var tag=new NbtCompound();write(tag);
  if(lost.isEmpty())npc.getPersistentData().remove(DATA);else npc.getPersistentData().put(DATA,tag);
 }
 private final Map<EquipmentSlot,Long> ready=new EnumMap<>(EquipmentSlot.class);
 private final Map<EquipmentSlot,Integer> retry=new EnumMap<>(EquipmentSlot.class);
 private final Set<BlockPos> rejected=new HashSet<>();
 private BlockPos destination,plannedFor;
 private Vec3d lastPosition;
 private int lastProgress;

 private final Map<EquipmentSlot,UUID> lost=new EnumMap<>(EquipmentSlot.class);
 private ItemEntity item;
 private EquipmentSlot slot;
 private int searchAt,repathAt,tryUntil;
 RecoverGear(MobEntity mob){
  npc=mob;setControls(EnumSet.of(Control.MOVE,Control.LOOK));
 }
 boolean tracks(ItemEntity it){return lost.containsValue(it.getUuid());}
 boolean awaiting(EquipmentSlot slot){return lost.containsKey(slot);}
 void lost(EquipmentSlot hand,ItemEntity drop){
  lost.put(hand,drop.getUuid());searchAt=0;retry.remove(hand);
  ready.put(hand,npc.getWorld().getTime()+Rules.current.recoverDelay);save();
  npc.getNavigation().stop();
 }
 void write(NbtCompound n){
  lost.forEach((hand,id)->{
   n.putUuid("mc_hp_drop_"+hand.getName(),id);
   n.putLong("mc_hp_ready_"+hand.getName(),ready.getOrDefault(hand,0L));
  });
 }
 void read(NbtCompound n){
  lost.clear();ready.clear();retry.clear();
  for(var hand:List.of(EquipmentSlot.MAINHAND,EquipmentSlot.OFFHAND)){
   String key="mc_hp_drop_"+hand.getName();
   if(n.containsUuid(key)){
    lost.put(hand,n.getUuid(key));ready.put(hand,n.getLong("mc_hp_ready_"+hand.getName()));
   }
  }
 }
 boolean valid(ItemEntity e,EquipmentSlot hand){
  if(e==null||!e.isAlive()||e.getWorld()!=npc.getWorld()||e.getStack().isEmpty()||!npc.getEquippedStack(hand).isEmpty())return false;
  if(!e.getUuid().equals(lost.get(hand)))return false;
  if(bound(e.getStack())&&!owns(npc,e.getStack()))return false;
  double radius=Rules.current.recoverRadius;
  return npc.squaredDistanceTo(e)<=radius*radius;
 }
 public boolean canStart(){
  if(lost.isEmpty()||npc.age<searchAt||Wand.stunned(npc)||!(npc.getWorld() instanceof ServerWorld w))return false;
  searchAt=npc.age+10;
  for(var hand:List.of(EquipmentSlot.MAINHAND,EquipmentSlot.OFFHAND)){
   if(!lost.containsKey(hand))continue;
   if(!npc.getEquippedStack(hand).isEmpty()){lost.remove(hand);ready.remove(hand);save();continue;}
   if(npc.age<retry.getOrDefault(hand,0))continue;
   if(w.getTime()<ready.getOrDefault(hand,0L)){searchAt=npc.age+1;continue;}
   var entity=w.getEntity(lost.get(hand));
   if(entity instanceof ItemEntity drop&&valid(drop,hand)){slot=hand;item=drop;return true;}
   if(hand==EquipmentSlot.MAINHAND&&npc instanceof Beast b&&(b.key().equals("dark_wizard")||b.key().equals("watch"))){
    for(var e:w.getEntitiesByClass(ItemEntity.class,npc.getBoundingBox().expand(Rules.current.recoverRadius),v->owns(npc,v.getStack()))){
     lost.put(hand,e.getUuid());save();
     if(valid(e,hand)){slot=hand;item=e;return true;}
    }
   }
  }
  return false;
 }
 public boolean shouldContinue(){return npc.age<tryUntil&&!Wand.stunned(npc)&&valid(item,slot);}
 public boolean shouldRunEveryTick(){return true;}
 public void start(){
  repathAt=0;tryUntil=npc.age+160;lastProgress=npc.age;lastPosition=npc.getPos();
  rejected.clear();plannedFor=destination=null;npc.getNavigation().stop();
 }
 public void stop(){
  if(npc.age>=tryUntil)retry.put(slot,npc.age+20);
  searchAt=0;npc.getNavigation().stop();item=null;
 }
 private boolean visible(Vec3d from){
  var to=item.getBoundingBox().getCenter();
  return npc.getWorld().raycast(new RaycastContext(from,to,RaycastContext.ShapeType.COLLIDER,RaycastContext.FluidHandling.NONE,npc)).getType()==HitResult.Type.MISS;
 }
 // Aim for a reachable standing position beside the drop, including the far side of a corner.
 private boolean route(){
  var nav=npc.getNavigation();nav.stop();
  var center=item.getBlockPos();
  if(!center.equals(plannedFor)){rejected.clear();plannedFor=center;}
  Set<BlockPos> choices=new HashSet<>();
  for(var pos:BlockPos.iterate(center.add(-1,-1,-1),center.add(1,1,1))){
   if(rejected.contains(pos))continue;
   Vec3d feet=Vec3d.ofBottomCenter(pos);
   if(feet.squaredDistanceTo(item.getPos())>2.25||!visible(feet.add(0,.65,0)))continue;
   var bb=npc.getBoundingBox().offset(feet.subtract(npc.getPos()));
   if(!npc.getWorld().isSpaceEmpty(npc,bb))continue;
   choices.add(pos.toImmutable());
  }
  if(choices.isEmpty())return false;
  var path=nav.findPathTo(choices,0);
  if(path==null||!path.reachesTarget())return false;
  destination=path.getTarget();repathAt=npc.age+8;
  return nav.startMovingAlong(path,Rules.current.recoverSpeed);
 }
 public void tick(){
  if(!shouldContinue())return;
  npc.getLookControl().lookAt(item,35,35);
  var nav=npc.getNavigation();
  double distance=npc.squaredDistanceTo(item);
  boolean clear=distance<=5&&Math.abs(npc.getY()-item.getY())<=1&&visible(npc.getPos().add(0,.65,0));
  if(clear&&distance<=1.65){
   nav.stop();
   if(item.cannotPickup())return;
   var stack=item.getStack();
   npc.sendPickup(item,stack.getCount());npc.equipStack(slot,stack.copy());item.discard();
   lost.remove(slot);ready.remove(slot);save();searchAt=0;
   npc.swingHand(slot==EquipmentSlot.MAINHAND?net.minecraft.util.Hand.MAIN_HAND:net.minecraft.util.Hand.OFF_HAND);
   npc.playSound(SoundEvents.ENTITY_ITEM_PICKUP,.5f,1.1f);return;
  }
  if(npc.getPos().squaredDistanceTo(lastPosition)>.09){lastPosition=npc.getPos();lastProgress=npc.age;}
  if(npc.age-lastProgress>=16){
   if(destination!=null)rejected.add(destination);
   nav.stop();lastProgress=npc.age;repathAt=0;
  }
  var delta=item.getPos().subtract(npc.getPos());
  if(clear&&npc.getWorld().isSpaceEmpty(npc,npc.getBoundingBox().stretch(delta.x,0,delta.z))){
   nav.stop();npc.getMoveControl().moveTo(item.getX(),item.getY(),item.getZ(),Rules.current.recoverSpeed);
  }else if(npc.age>=repathAt&&(nav.isIdle()||!item.getBlockPos().equals(plannedFor))){
   if(!route())tryUntil=npc.age;
  }
 }
}
