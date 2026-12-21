package hp;

import java.util.EnumSet;
import net.minecraft.entity.effect.*;
import net.minecraft.registry.*;
import net.minecraft.entity.ai.goal.Goal;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundEvents;
import net.minecraft.util.math.Vec3d;
import net.minecraftforge.event.entity.living.LivingHealEvent;

// One finite cast. Retain the same victim throughout wind-up and channel.
final class Drain extends Goal {
 static final StatusEffect HEAL_LOCK=new Lock(0xb3435a), MANA_LOCK=new Lock(0x4584d0);
 private static final class Lock extends StatusEffect {
  Lock(int color){super(StatusEffectCategory.HARMFUL,color);}
 }
 static void register(){
  Registry.register(Registries.STATUS_EFFECT,Magic.id("heal_lock"),HEAL_LOCK);
  Registry.register(Registries.STATUS_EFFECT,Magic.id("mana_lock"),MANA_LOCK);
 }
 static void apply(PlayerEntity player,StatusEffect effect,int duration){
  if(duration<=0)return;
  var lock=new StatusEffectInstance(effect,duration,0,false,false,true);
  lock.setCurativeItems(new java.util.ArrayList<>());
  player.addStatusEffect(lock);
 }
 final Beast caster;
 PlayerEntity victim;
 long next;
 int age,hits;
 Drain(Beast caster){
  this.caster=caster;
  setControls(EnumSet.of(Control.MOVE,Control.LOOK));
 }
 boolean valid(PlayerEntity p){
  return p!=null&&p.isAlive()&&!p.isSpectator()&&!p.isCreative()&&p.getWorld()==caster.getWorld()
    &&caster.isAlive()&&!caster.isAiDisabled()&&!Wand.stunned(caster)&&caster.distanceTo(p)<=Rules.current.drainRange
    &&caster.canSee(p)&&caster.getWorld().getEntitiesByClass(Beast.class,caster.getBoundingBox().expand(8),
     b->b.isAlive()&&b.key().equals("astral_stag")).isEmpty();
 }
 public boolean canStart(){
  return caster.getWorld().getTime()>=next&&caster.getTarget() instanceof PlayerEntity p&&valid(p);
 }
 public boolean shouldContinue(){
  return age<70&&caster.getTarget()==victim&&valid(victim);
 }
 public boolean shouldRunEveryTick(){return true;}
 public void start(){
  age=hits=0;victim=(PlayerEntity)caster.getTarget();
  next=caster.getWorld().getTime()+70+Rules.current.drainCooldown;
  caster.getNavigation().stop();
  caster.getDataTracker().set(Beast.DRAIN,victim.getId());
  caster.playSound(SoundEvents.ENTITY_PHANTOM_AMBIENT,.7f,.61f);
 }
 public void stop(){
  caster.getDataTracker().set(Beast.DRAIN,0);victim=null;
 }
 public void tick(){
  if(victim==null)return;
  caster.getNavigation().stop();
  caster.getLookControl().lookAt(victim,50,50);
  int t=age++;
  if(t<16||(t-16)%12!=0||!valid(victim))return;
  var w=(ServerWorld)caster.getWorld();var r=Rules.current;
  Vec3d motion=victim.getVelocity();
  if(!victim.damage(caster.getDamageSources().indirectMagic(caster,caster),(float)r.drainDamage))return;
  victim.setVelocity(motion);victim.velocityModified=true;
  if(!victim.isAlive())return;
  var data=WandState.data(victim);
  data.putDouble("mana",++hits==5?0:Math.max(0,WandState.mana(victim)-r.maxMana/5));
  apply(victim,HEAL_LOCK,r.healLockTicks);
  apply(victim,MANA_LOCK,r.manaLockTicks);
  caster.playSound(SoundEvents.ENTITY_WITHER_SHOOT,.23f,.58f+t*.004f);
  if(victim instanceof ServerPlayerEntity p)WandNet.sync(p);
 }
 static boolean locked(PlayerEntity p){
  return !p.isCreative()&&!p.isSpectator()&&p.hasStatusEffect(HEAL_LOCK);
 }
 static void preventHealing(LivingHealEvent e){
  if(e.getEntity() instanceof ServerPlayerEntity p&&locked(p))e.setCanceled(true);
 }
}
