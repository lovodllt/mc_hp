package hp;

import java.util.*;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.*;
import net.minecraft.util.math.*;
import net.minecraftforge.event.entity.living.LivingDamageEvent;

// World player data survives cloning. No permissions or mana are trusted from the item.
final class WandState {
 static NbtCompound section(NbtCompound root,String key){
  if(!root.contains(key,10))root.put(key,new NbtCompound());
  return root.getCompound(key);
 }
 static NbtCompound data(PlayerEntity p){
  return section(section(p.getPersistentData(),PlayerEntity.PERSISTED_NBT_TAG),"mc_hp");
 }
 static int remaining(PlayerEntity p){return Math.max(0,Rules.current.craftLimit-data(p).getInt("crafted"));}
 static void crafted(PlayerEntity p){
  var n=data(p);n.putInt("crafted",n.getInt("crafted")+1);
 }
 static long now(PlayerEntity p){return p.getWorld().getTime();}
 static double mana(PlayerEntity p){
  var n=data(p);return n.contains("mana")?MathHelper.clamp(n.getDouble("mana"),0,Rules.current.maxMana):Rules.current.maxMana;
 }
 static int waitTicks(PlayerEntity p,int m){
  if(p.isCreative())return 0;
  var n=data(p);
  return (int)Math.max(0,Math.max(n.getLong("global"),n.getLong(Rules.ids.get(m)))-now(p));
 }
 static int innate(PlayerEntity p,String wood){
  var id=p.getUuid();
  return new java.util.Random(id.getLeastSignificantBits()^Long.rotateLeft(id.getMostSignificantBits(),13)^wood.hashCode()*0x9e3779b97f4a7c15L).nextInt(Rules.current.innateMax+1);
 }
 static double training(PlayerEntity p,ItemStack s){
  if(!s.hasNbt()||!s.getNbt().containsUuid("WandId"))return 0;
  return MathHelper.clamp(data(p).getCompound("training").getDouble(s.getNbt().getUuid("WandId").toString()),0,Rules.current.trainingMax);
 }
 static void learn(PlayerEntity p,ItemStack s,int m){
  var r=Rules.current;var n=data(p);
  double gain=r.spell(m).gain();
  if(n.getInt("lastSpell")==m+1&&now(p)-n.getLong("lastCast")<r.repeatTicks)gain*=r.repeatGain;
  n.putLong("lastCast",now(p));n.putInt("lastSpell",m+1);
  if(gain<=0)return;
  var tag=s.getOrCreateNbt();
  if(!tag.containsUuid("WandId"))tag.putUuid("WandId",UUID.randomUUID());
  section(n,"training").putDouble(tag.getUuid("WandId").toString(),Math.min(r.trainingMax,training(p,s)+gain));
 }
 record Stats(int mana,int ticks,int cooldown,double power,double chance){}
 static Stats stats(PlayerEntity p,ItemStack stack,int m){
  Rules r=Rules.current;Wand wand=(Wand)stack.getItem();
  int affinity=Math.min(100,innate(p,wand.wood)+(int)training(p,stack));
  var c=r.core(wand.core);var s=r.spell(m);
  var t=r.tiers.get(0);
  for(var tier:r.tiers)if(affinity>=tier.min())t=tier;
  double power=t.power()*(s.tags().contains("attack")?c.attackPower():1);
  if(!Collections.disjoint(s.tags(),c.specialty()))power*=1+c.bonus();
  boolean off=m==4&&Spells.lights.containsKey(p);
  return new Stats(p.isCreative()||off?0:(int)Math.round(s.mana()*t.cost()),Math.max(1,(int)Math.round(s.warmup()*c.castTime()/t.speed())),
    p.isCreative()?0:s.cooldown(),m==3||m==4?1:power,off||s.reliable()?1:c.stability());
 }
 static boolean allowed(PlayerEntity p,int m,Stats s){
  return !Wand.stunned(p)&&!p.isSpectator()&&p.isAlive()&&waitTicks(p,m)==0&&mana(p)>=s.mana();
 }
 static void combat(PlayerEntity p){data(p).putLong("combat",now(p)+Rules.current.combatDelay);}
 static void hurt(LivingDamageEvent event){
  if(event.getAmount()<=0||event.getEntity().getWorld().isClient)return;
  if(event.getSource().getAttacker() instanceof ServerPlayerEntity attacker)combat(attacker);
  if(event.getEntity() instanceof ServerPlayerEntity p){
   combat(p);
   if(p.isUsingItem()&&p.getActiveItem().getItem() instanceof Wand&&p.getRandom().nextDouble()<Rules.current.interruptChance){
    p.clearActiveItem();if(!p.isCreative())data(p).putLong("global",now(p)+Rules.current.globalCooldown);
    Workshop.note(p,"施法中断");
   }
  }
 }
 static void tick(ServerPlayerEntity p){
  WandNet.ride(p);
  var n=data(p);var r=Rules.current;
  if(!p.isCreative()&&now(p)>=n.getLong("combat")&&now(p)>=n.getLong("resume")&&!p.hasStatusEffect(Drain.MANA_LOCK)&&mana(p)<r.maxMana)
   n.putDouble("mana",Math.min(r.maxMana,mana(p)+r.regenPerSecond/20));
  if(p.age%4==0||n.getLong("global")==now(p)||p.isUsingItem()||!WandNet.held(p).isEmpty()&&n.getLong(Rules.ids.get(Wand.mode(WandNet.held(p))))==now(p))WandNet.sync(p);
 }
 static Vec3d randomAim(ServerWorld w){
  float pitch=(float)((w.random.nextDouble()*2-1)*Rules.current.misfirePitch);
  return Vec3d.fromPolar(pitch,w.random.nextFloat()*360);
 }
 static void finish(ServerWorld w,PlayerEntity p,ItemStack stack,int m,Stats s){
  if(RecoverGear.bound(stack)||Loadout.slot(Loadout.read(stack),m)<0||!allowed(p,m,s))return;
  var r=Rules.current;var n=data(p);
  boolean ok=w.random.nextDouble()<s.chance();
  if(!p.isCreative()){
   n.putDouble("mana",mana(p)-s.mana()*(ok?1:r.failedMana));
   n.putLong("resume",now(p)+r.regenDelay);
   n.putLong("global",now(p)+r.globalCooldown);
   n.putLong(Rules.ids.get(m),now(p)+Math.round(s.cooldown()*(ok?1:r.failedCooldown)));
  }
  if(ok){
   boolean off=m==4&&Spells.lights.containsKey(p);
   if(Wand.cast(w,p,m,Vec3d.fromPolar(p.getPitch(),p.getYaw()),s.power(),false)&&!off)learn(p,stack,m);
  }else{
   Vec3d tip=p.getEyePos().add(Vec3d.fromPolar(p.getPitch(),p.getYaw()));
   w.spawnParticles(net.minecraft.particle.ParticleTypes.SMOKE,tip.x,tip.y,tip.z,9,.08,.08,.08,.03);
   w.playSound(null,p.getBlockPos(),SoundEvents.BLOCK_FIRE_EXTINGUISH,SoundCategory.PLAYERS,.6f,1.6f);
   if(w.random.nextDouble()<r.misfireChance){
    int stray=Rules.ids.indexOf(r.misfires.get(w.random.nextInt(r.misfires.size())));
    Wand.cast(w,p,stray,randomAim(w),stats(p,stack,stray).power(),r.friendlyMisfire);
    Workshop.note(p,"魔力失控");
   }else Workshop.note(p,"施法失败");
  }
  if(p instanceof ServerPlayerEntity player)WandNet.sync(player);
 }
}