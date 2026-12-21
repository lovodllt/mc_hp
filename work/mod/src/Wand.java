package hp;
import net.minecraft.entity.*;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.entity.effect.*;
import net.minecraft.world.RaycastContext;
import net.minecraft.item.*;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.world.World;
import net.minecraft.text.Text;
import net.minecraft.util.*;
import net.minecraft.util.math.*;
import net.minecraft.util.hit.*;
import net.minecraft.particle.*;
import net.minecraft.sound.*;
import java.util.*;
import org.joml.Vector3f;
public class Wand extends Magic.RenderItem {
 final String core,wood;
 static final String[] SPELL={"除你武器","昏昏倒地","呼神护卫","阿瓦达索命","荧光闪烁","火焰熊熊","飞来咒"};
 static final int[] RGB={0xff0014,0x831aff,0xa4edff,0x11ff54,0x9adfff,0xff7124,0x39ffdb,0xffc376};
 Wand(String core,String wood){super(new Settings().maxCount(1));this.core=core;this.wood=wood;}
 public void appendTooltip(ItemStack s,World w,List<Text> lines,net.minecraft.client.item.TooltipContext context){
  super.appendTooltip(s,w,lines,context);
  if(RecoverGear.bound(s))lines.add(Text.literal("已认主 · 无法施法").formatted(Formatting.GRAY));
 }
 static int mode(ItemStack s){return s.hasNbt()?Math.floorMod(s.getNbt().getInt("Spell"),SPELL.length):0;}
 @Override public boolean canMine(net.minecraft.block.BlockState state,World world,BlockPos pos,PlayerEntity player){return false;}
 static void noMining(net.minecraftforge.event.entity.player.PlayerInteractEvent.LeftClickBlock e){
  if(e.getEntity().getMainHandStack().getItem() instanceof Wand)e.setCanceled(true);
 }
 public TypedActionResult<ItemStack> use(World w,PlayerEntity p,Hand hand){
  ItemStack s=p.getStackInHand(hand);
  if(RecoverGear.bound(s))return TypedActionResult.fail(s);
  int[] ids=w.isClient?null:Loadout.prepare(s);
  int m=mode(s);
  if(p.isSneaking()&&!WandNet.recentCycle(p)){
   if(!w.isClient&&!p.isUsingItem()){
    m=ids[(Loadout.slot(ids,m)+1)%ids.length];s.getOrCreateNbt().putInt("Spell",m);
    p.sendMessage(Text.literal("✦ "+SPELL[m]+"   ·   "+WandState.stats(p,s,m).ticks()/20f+" 秒"),true);
    if(p instanceof net.minecraft.server.network.ServerPlayerEntity sp)WandNet.sync(sp);
   }
   return TypedActionResult.success(s);
  }
  if(w.isClient?!WandNet.ready(s):!WandState.allowed(p,m,WandState.stats(p,s,m))){
   if(p instanceof net.minecraft.server.network.ServerPlayerEntity sp)WandNet.sync(sp);
   return TypedActionResult.fail(s);
  }

  p.setCurrentHand(hand);return TypedActionResult.consume(s);
 }
 public UseAction getUseAction(ItemStack s){return UseAction.BOW;}
 public int getMaxUseTime(ItemStack s){return 72000;}
 static DustParticleEffect dust(int c,float size){return new DustParticleEffect(new Vector3f((c>>16&255)/255f,(c>>8&255)/255f,(c&255)/255f),size);}
 static void dot(ServerWorld w,Vec3d p,ParticleEffect d){w.spawnParticles(d,p.x,p.y,p.z,1,0,0,0,0);}
 public void usageTick(World world,LivingEntity e,ItemStack stack,int left){
  if(!(e instanceof PlayerEntity p))return;
  if(RecoverGear.bound(stack)){p.clearActiveItem();return;}
  if(!(world instanceof ServerWorld w)){
   if(!WandNet.ready(stack))p.clearActiveItem();
   return;
  }
  int m=mode(stack),n=getMaxUseTime(stack)-left;var stats=WandState.stats(p,stack,m);
  if(Loadout.slot(Loadout.read(stack),m)<0||!WandState.allowed(p,m,stats)){p.clearActiveItem();return;}
  double f=Math.min(1,n/(double)stats.ticks());
  Vec3d tip=p.getEyePos().add(Vec3d.fromPolar(p.getPitch(),p.getYaw()).multiply(1.15)).add(0,-.16,0);
  if(m==3&&n%9==0&&f<.97)w.playSound(null,p.getBlockPos(),Magic.sounds[6],SoundCategory.PLAYERS,(float)(Rules.current.spellVolume*(.22+f*.44)),(float)(.77+f*.4));
  var d=dust(RGB[m],.65f);
  Vec3d side=Vec3d.fromPolar(0,p.getYaw()+90);
  for(int j=0;j<(m==3?6:3);j++){
   double angle=n*.49+j*2.094,r=(1-f)*.38+.045;
   double x=Math.cos(angle),y=Math.sin(angle);
   Vec3d v=switch(m){
    case 0->tip.add(side.multiply(.30*x)).add(0,.16*y,0);
    case 1->tip.add(side.multiply(r*x)).add(0,r*y,0);
    case 2->tip.add(r*x,f*.46-.24,r*y);
    case 3->tip.add(2*r*x,1.5*r*Math.sin(angle*2),2*r*y);
    case 4->tip.add(0,f*.17,0).add(side.multiply(x*.07));
    case 5->tip.add(.14*x,f*.22,.14*y);
    default->tip.add(Vec3d.fromPolar(p.getPitch(),p.getYaw()).multiply(1-f)).add(side.multiply(r*x)).add(0,r*y,0);
   };
   dot(w,v,m==5&&j==0?ParticleTypes.FLAME:d);
  }
  if(n>=stats.ticks()){
   p.clearActiveItem();
   WandState.finish(w,p,stack,m,stats);
  }
 }

 static void beam(ServerWorld w,Vec3d a,Vec3d b,int color,boolean snake){
  int count=Math.min(145,Math.max(2,(int)(a.distanceTo(b)*5)));
  var d=dust(color,snake?1.45f:1.1f);var bright=dust(0xeaffff,.58f);
  Vec3d side=b.subtract(a).crossProduct(new Vec3d(0,1,0)).normalize();
  for(int i=0;i<=count;i++){
   double f=i/(double)count;Vec3d p=a.lerp(b,f);
   if(snake){
    double k=.34*Math.sin(Math.PI*f);
    p=p.add(side.multiply(k*Math.sin(27*f))).add(0,k*Math.cos(24*f),0);
    dot(w,p.add(0,.04,0),bright);
   }
   dot(w,p,d);
  }
 }
 static final Map<LivingEntity,Long> dazed=new WeakHashMap<>();
 static boolean stunned(LivingEntity target){return dazed.getOrDefault(target,0L)>target.getWorld().getTime();}
 static void preventAttack(net.minecraftforge.event.entity.living.LivingAttackEvent event){
  if(!event.getEntity().getWorld().isClient&&event.getSource().getSource() instanceof LivingEntity attacker&&stunned(attacker))event.setCanceled(true);
 }
 static final Map<LivingEntity,Integer> spirits=new WeakHashMap<>();
 static void tick(MinecraftServer server){
  dazed.entrySet().removeIf(pair->{
   var e=pair.getKey();
   if(e.isRemoved()||!e.isAlive()||e.getServer()!=server||!stunned(e))return true;
   if(e instanceof net.minecraft.entity.mob.MobEntity mob)mob.getNavigation().stop();
   if(!(e.getActiveItem().getItem() instanceof Brewing.Draught draught&&!draught.healing))e.clearActiveItem();
   if(e.age%3==0){
    var at=e.getPos().add(0,e.getHeight()+.17,0);
    for(int j=0;j<3;j++)dot((ServerWorld)e.getWorld(),at.add(Vec3d.fromPolar(0,e.age*14+120*j).multiply(.29)),dust(0xfbc859,.87f));
   }
   return false;
  });
  Bolt.tick(server);
  Accio.tick(server);
  Knockback.tick(server);
  RecoverGear.tick(server);
  spirits.entrySet().removeIf(pair->{
   LivingEntity e=pair.getKey();
   if(e.isRemoved()||e.getServer()!=server)return true;
   if(e.age<pair.getValue())return false;
   e.discard();return true;
  });
 }
 static void cast(ServerWorld w,PlayerEntity p,int m){
  cast(w,p,m,Vec3d.fromPolar(p.getPitch(),p.getYaw()),1,false);
 }
 static boolean hittable(PlayerEntity p,Entity e,boolean friendly){
  if(!(e instanceof LivingEntity l)||!l.isAlive()||e.isSpectator()||e==p||e==p.getVehicle())return false;
  if(e instanceof PlayerEntity other)
   return !other.isCreative()&&p.getServer().isPvpEnabled()&&(friendly||p.shouldDamagePlayer(other));
  return friendly||!p.isTeammate(e);
 }
 record Trace(Vec3d end,LivingEntity target,boolean block){}
 // The rendering endpoint and effect use the same nearest intersection, with no hitbox inflation.
 static Trace trace(ServerWorld w,PlayerEntity p,Vec3d start,Vec3d dir,double range,boolean friendly){
  var wall=w.raycast(new RaycastContext(start,start.add(dir.normalize().multiply(range)),RaycastContext.ShapeType.COLLIDER,RaycastContext.FluidHandling.NONE,p));
  Vec3d limit=wall.getPos(),at=limit;
  LivingEntity target=null;
  double best=start.squaredDistanceTo(limit);
  for(var e:w.getEntitiesByClass(LivingEntity.class,new Box(start,limit).expand(.02),v->hittable(p,v,friendly))){
   var box=e.getBoundingBox();
   Vec3d q=box.contains(start)?start:box.raycast(start,limit).orElse(null);
   if(q==null)continue;
   double d=start.squaredDistanceTo(q);
   if(d<best){target=e;best=d;at=q;}
  }
  return new Trace(at,target,target==null&&wall.getType()==HitResult.Type.BLOCK);
 }
 static boolean disarm(ServerWorld w,LivingEntity target,Vec3d dir,double power){
  return disarm(w,target,dir,power,null);
 }
 static boolean disarm(ServerWorld w,LivingEntity target,Vec3d dir,double power,PlayerEntity caster){
  if(target instanceof Beast b)b.equipWizard();
  var r=Rules.current;
  boolean npc=target instanceof Beast b&&b.recovery!=null;
  var slot=chooseHand(target,w.random);
  if(slot==null)return false;
  ItemStack weapon=target.getEquippedStack(slot);
  // Decide whether the cast succeeds once. The selected hand must not change the odds.
  if(w.random.nextDouble()>=(npc?r.disarmWandChance:Math.min(1,r.disarmChance*power)))return false;
  var drop=target.dropStack(weapon.copy(),target.getHeight()*.63f);
  if(drop==null)return false;
  target.clearActiveItem();target.equipStack(slot,ItemStack.EMPTY);
  var side=dir.crossProduct(new Vec3d(0,1,0)).normalize().multiply(w.random.nextBoolean()?.38:-.38);
  drop.setVelocity(dir.multiply(r.disarmLaunch*.68).add(side).add(0,.51,0));
  if(caster!=null)Accio.mark(caster,target,drop);
  drop.setPickupDelay(r.disarmPickupDelay);drop.velocityModified=true;
  if(target instanceof net.minecraft.entity.mob.MobEntity mob)RecoverGear.onLoss(mob,slot,drop);
  w.spawnParticles(ParticleTypes.CRIT,drop.getX(),drop.getY(),drop.getZ(),13,.12,.13,.12,.22);
  return true;
 }
 static boolean eligible(LivingEntity e,ItemStack stack){
  if(stack.isEmpty())return false;
  if(!(e instanceof Beast b)||b.recovery==null||Rules.current.disarmNpcProps)return true;
  var it=stack.getItem();
  return it instanceof ToolItem||it instanceof RangedWeaponItem||it instanceof TridentItem||it instanceof Wand;
 }
 static EquipmentSlot chooseHand(LivingEntity e,net.minecraft.util.math.random.Random rng){
  boolean main=eligible(e,e.getMainHandStack()),off=eligible(e,e.getOffHandStack());
  if(main&&off)return rng.nextBoolean()?EquipmentSlot.MAINHAND:EquipmentSlot.OFFHAND;
  return main?EquipmentSlot.MAINHAND:off?EquipmentSlot.OFFHAND:null;
 }
 static void impact(ServerWorld w,Vec3d point,int sound,float pitch){
  w.playSound(null,point.x,point.y,point.z,Magic.sounds[sound],SoundCategory.PLAYERS,(float)Rules.current.spellVolume,pitch);
 }
 static boolean cast(ServerWorld w,PlayerEntity p,int m,Vec3d dir,double power,boolean friendly){
  Rules r=Rules.current;
  Vec3d start=p.getEyePos();
  p.swingHand(p.getActiveHand(),true);
  w.playSound(null,p.getBlockPos(),Magic.sounds[m==6?13:m],SoundCategory.PLAYERS,(float)r.spellVolume,1);
  if(m!=4)impact(w,start,9,m==3?.68f:m==1?.93f:1.18f);
  if(m==6)return Accio.cast(w,p,dir.normalize(),power,friendly);
  if(m==5)WandNet.burst(w,p,m,dir,start.add(dir.multiply(1.7)),false,false);
  if(m>=4){Spells.cast(w,p,m,dir,power,friendly);return true;}
  if(m==2){
   Vec3d at=p.getPos().add(Vec3d.fromPolar(0,p.getYaw()).multiply(r.patronusRange));
   if(w.raycast(new RaycastContext(start,at.add(0,1,0),RaycastContext.ShapeType.COLLIDER,RaycastContext.FluidHandling.NONE,p)).getType()!=HitResult.Type.MISS)return false;
   Beast stag=Magic.types.get("astral_stag").create(w);
   stag.refreshPositionAndAngles(at.x,at.y+.15,at.z,p.getYaw(),0);
   if(!w.isSpaceEmpty(stag)){Workshop.note(p,"施法空间不足");return false;}
   WandNet.burst(w,p,m,dir,at.add(0,.1,0),false,false);
   stag.addCommandTag("mc_hp_temporary");stag.setInvulnerable(true);w.spawnEntity(stag);spirits.put(stag,(int)Math.round(r.spiritTicks*power));
   w.spawnParticles(ParticleTypes.END_ROD,at.x,at.y+1,at.z,56,.58,.85,.58,.06);return true;
  }
  Trace hit=trace(w,p,start,dir,r.range(m),friendly);
  var target=hit.target();Vec3d end=hit.end();
  WandNet.burst(w,p,m,dir,end,target!=null,hit.block());
  if(target==null){
   if(hit.block())impact(w,end,12,.86f);
   return true;
  }
  if(m==0||m==1){
   double amount=power*(m==0?r.disarmDamage:r.stunDamage);
   if(amount>0){
    // Keep vanilla damage attribution, but let the spell determine the direction and distance.
    Vec3d before=target.getVelocity();
    boolean ally=friendly&&target instanceof PlayerEntity other&&!p.shouldDamagePlayer(other);
    target.damage(ally?w.getDamageSources().magic():w.getDamageSources().indirectMagic(p,p),(float)amount);
    if(!target.isAlive())return true;
    target.setVelocity(before);
   }
  }
  if(m==0){
   boolean success=disarm(w,target,dir,power,p);
   impact(w,end,success?10:12,success?1.12f:1.35f);
   target.takeKnockback(.26*power,-dir.x,-dir.z);
   target.velocityModified=true;
  }else if(m==1){
   impact(w,end,11,1);
   target.clearActiveItem();
   Vec3d horizontal=new Vec3d(dir.x,0,dir.z).normalize();
   if(target instanceof PlayerEntity){target.setVelocity(horizontal.multiply(r.playerImpulse*power).add(0,.36,0));target.velocityModified=true;}
   Knockback.begin(target,p,horizontal,power,friendly);
  }else{
   impact(w,end,11,.7f);
   boolean ally=friendly&&target instanceof PlayerEntity other&&!p.shouldDamagePlayer(other);
   target.damage(ally?w.getDamageSources().magic():w.getDamageSources().indirectMagic(p,p),(float)r.lethalDamage);
  }
  return true;
 }
}
