package hp;
import net.minecraft.entity.*;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.entity.effect.*;
import net.minecraft.entity.projectile.ProjectileUtil;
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
 final String core;
 static final String[] SPELL={"除你武器","昏昏倒地","呼神护卫","阿瓦达索命","荧光闪烁","火焰熊熊"};
 static final int[] TICKS={15,24,28,36,6,12},RGB={0xff0014,0x831aff,0xa4edff,0x11ff54,0xfff2c5,0xff7124};
 Wand(String core){super(new Settings().maxCount(1));this.core=core;}
 static int mode(ItemStack s){return s.hasNbt()?Math.floorMod(s.getNbt().getInt("Spell"),SPELL.length):0;}
 public TypedActionResult<ItemStack> use(World w,PlayerEntity p,Hand hand){
  ItemStack s=p.getStackInHand(hand);int m=mode(s);
  if(p.isSneaking()){
   if(!w.isClient){
    m=(m+1)%SPELL.length;s.getOrCreateNbt().putInt("Spell",m);
    p.sendMessage(Text.literal("✦ "+SPELL[m]+"   ·   "+TICKS[m]/20f+" 秒"),true);
    p.getItemCooldownManager().set(this,6);
   }
   return TypedActionResult.success(s);
  }
  if(!w.isClient&&m<2)w.playSound(null,p.getBlockPos(),Magic.sounds[m],SoundCategory.PLAYERS,.65f,1);
  p.setCurrentHand(hand);return TypedActionResult.consume(s);
 }
 public UseAction getUseAction(ItemStack s){return UseAction.BOW;}
 public int getMaxUseTime(ItemStack s){return 72000;}
 static DustParticleEffect dust(int c,float size){return new DustParticleEffect(new Vector3f((c>>16&255)/255f,(c>>8&255)/255f,(c&255)/255f),size);}
 static void dot(ServerWorld w,Vec3d p,ParticleEffect d){w.spawnParticles(d,p.x,p.y,p.z,1,0,0,0,0);}
 public void usageTick(World world,LivingEntity e,ItemStack stack,int left){
  if(!(world instanceof ServerWorld w)||!(e instanceof PlayerEntity p))return;
  int m=mode(stack),n=getMaxUseTime(stack)-left;double f=Math.min(1,n/(double)TICKS[m]);
  Vec3d tip=p.getEyePos().add(p.getRotationVec(1).multiply(1.15)).add(0,-.16,0);
  var d=dust(RGB[m],.95f);
  for(int j=0;j<4;j++){
   double angle=n*.49+j*Math.PI/2,r=(1-f)*.38+.045;
   dot(w,tip.add(Math.cos(angle)*r,Math.sin(angle)*r,r*Math.cos(angle*2)),d);
  }
  if(n%3==0)p.sendMessage(Text.literal(SPELL[m]+"   "+(int)(100*f)+"%"),true);
  if(n>=TICKS[m]){
   p.clearActiveItem();p.getItemCooldownManager().set(this,m==3?65:16);
   cast(w,p,m);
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
 static final class Push{int steps;final Vec3d direction;Push(Vec3d d){direction=d;}}
 static final Map<LivingEntity,Push> pushed=new WeakHashMap<>();
 static final Map<LivingEntity,Integer> spirits=new WeakHashMap<>();
 static void tick(MinecraftServer server){
  pushed.entrySet().removeIf(pair->{
   LivingEntity e=pair.getKey();
   Push hit=pair.getValue();int step=++hit.steps;
   if(e.isRemoved()||e.getServer()!=server||step>13||!e.isAlive())return true;
   if(!(e instanceof PlayerEntity)){
    // No-AI targets do not integrate their velocity. Move against the actual voxel shapes.
    e.move(MovementType.SELF,hit.direction.multiply(4.0*(27-2*step)/169));
   }
   if(!e.horizontalCollision)return step>=13;
   e.addStatusEffect(new StatusEffectInstance(StatusEffects.SLOWNESS,30,10));
   e.addStatusEffect(new StatusEffectInstance(StatusEffects.WEAKNESS,30,10));
   ((ServerWorld)e.getWorld()).spawnParticles(ParticleTypes.CRIT,e.getX(),e.getEyeY(),e.getZ(),15,.25,.12,.25,.08);return true;
  });
  spirits.entrySet().removeIf(pair->{
   LivingEntity e=pair.getKey();
   if(e.isRemoved()||e.getServer()!=server)return true;
   if(e.age<pair.getValue())return false;
   e.discard();return true;
  });
 }
 static void cast(ServerWorld w,PlayerEntity p,int m){
  Vec3d start=p.getEyePos(),dir=p.getRotationVec(1),end=p.raycast(30,1,false).getPos();
  if(m>=2)w.playSound(null,p.getBlockPos(),SoundEvents.ENTITY_EVOKER_CAST_SPELL,SoundCategory.PLAYERS,.8f,m==3?.63f:1.3f);
  if(m>=4){Spells.cast(w,p,m);return;}
  if(m==2){
   Vec3d at=p.getPos().add(Vec3d.fromPolar(0,p.getYaw()).multiply(2.7));
   Beast stag=Magic.types.get("astral_stag").create(w);
   stag.refreshPositionAndAngles(at.x,at.y+.15,at.z,p.getYaw(),0);
   if(!w.isSpaceEmpty(stag)){p.sendMessage(Text.literal("守护神需要开阔空间"),true);return;}
   stag.addCommandTag("mc_hp_temporary");stag.setInvulnerable(true);w.spawnEntity(stag);spirits.put(stag,300);
   w.spawnParticles(ParticleTypes.END_ROD,at.x,at.y+1,at.z,56,.58,.85,.58,.06);return;
  }
  EntityHitResult hit=ProjectileUtil.getEntityCollision(w,p,start,end,p.getBoundingBox().stretch(end.subtract(start)).expand(1),
   e->e instanceof LivingEntity l && l.isAlive()&&!e.isSpectator()&&e!=p.getVehicle()&&!(e instanceof PlayerEntity other&&(!p.shouldDamagePlayer(other)||other.isCreative())),.1f);
  if(hit!=null)end=hit.getPos();
  beam(w,start.add(dir.multiply(.65)).add(0,-.18,0),end,RGB[m],m==3);
  w.spawnParticles(dust(RGB[m],1.55f),end.x,end.y,end.z,40,.26,.26,.26,.1);
  if(hit==null)return;
  LivingEntity target=(LivingEntity)hit.getEntity();
  if(m==0){
   ItemStack weapon=target.getMainHandStack();
   if(!weapon.isEmpty()&&(weapon.getItem() instanceof ToolItem||weapon.getItem() instanceof RangedWeaponItem||weapon.getItem() instanceof TridentItem||weapon.getItem() instanceof Wand)&&w.random.nextBoolean()){
    var drop=target.dropStack(weapon.copy(),1);
    if(drop!=null){target.equipStack(EquipmentSlot.MAINHAND,ItemStack.EMPTY);drop.setVelocity(dir.multiply(.58).add(0,.5,0));}
   }
  }else if(m==1){
   Vec3d horizontal=new Vec3d(dir.x,0,dir.z).normalize();
   if(target instanceof PlayerEntity){target.setVelocity(horizontal.multiply(1.22).add(0,.36,0));target.velocityModified=true;}
   pushed.put(target,new Push(horizontal));
  }else{
   w.spawnParticles(ParticleTypes.FLASH,end.x,end.y,end.z,1,0,0,0,0);
   w.spawnParticles(ParticleTypes.SOUL,end.x,end.y,end.z,18,.2,.2,.2,.07);
   String[] skull={"0111110","1111111","1001001","1001001","1110111","0111110","0101010"};
   Vec3d side=Vec3d.fromPolar(0,p.getYaw()-90);
   for(int i=0;i<7;i++)for(int j=0;j<7;j++)if(skull[i].charAt(j)=='1'){
    Vec3d v=end.add(side.multiply((j-3)*.14)).add(0,1.32-i*.14,0);
    w.spawnParticles(dust(0x72ff99,1.12f),v.x,v.y,v.z,0,0,.65,0,.09);
   }
   target.damage(w.getDamageSources().indirectMagic(p,p),1000);
  }
 }
}
