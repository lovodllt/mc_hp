package hp;

import net.minecraft.client.MinecraftClient;
import net.minecraft.client.util.ScreenshotRecorder;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.util.Hand;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.mob.HuskEntity;
import static hp.Checks.*;

final class VisualTest{
 static Beast stag,ride,wizard;
 static double top,cruise;
 static HuskEntity target;
 static void step(ServerPlayerEntity p,int t){
  var w=p.getServerWorld();
  if(t==622){
   w.setTimeOfDay(3000);p.teleport(w,28.5,-57,28,0,43);
  }else if(t==645||t==667||t==689){
   if(ride!=null){p.stopRiding();ride.discard();}
   p.getAbilities().flying=false;p.sendAbilitiesUpdate();w.setTimeOfDay(3000);
   p.teleport(w,28.5,-60,8,180,4);
   String k=new String[]{"broom_oak","hippogriff","thestral"}[(t-645)/22];
   p.setStackInHand(Hand.MAIN_HAND,t==645?stack("broom_oak",1):net.minecraft.item.ItemStack.EMPTY);
   ride=Magic.types.get(k).create(w);
   ride.refreshPositionAndAngles(28.5,-60,8,180,0);
   w.spawnEntity(ride);p.startRiding(ride,true);
  }else if(t==713){
   p.stopRiding();ride.discard();
   p.teleport(w,28.5,-60,6,0,2);
   p.setStackInHand(Hand.MAIN_HAND,net.minecraft.item.ItemStack.EMPTY);
   w.setTimeOfDay(16000);stag=Magic.types.get("astral_stag").create(w);
   stag.setAiDisabled(true);stag.refreshPositionAndAngles(28.5,-60,11,125,0);stag.setYaw(125);stag.setHeadYaw(125);stag.setBodyYaw(125);w.spawnEntity(stag);
  }else if(t==749){
   var lamp=stag.getBlockPos().up();
   test("STAG_LIGHT",w.getBlockState(lamp).isOf(Spells.light)&&w.getLightLevel(net.minecraft.world.LightType.BLOCK,lamp)>=14);
   stag.discard();
   var s=CastingTest.wand("unicorn");s.getOrCreateNbt().putInt("Spell",3);
   p.setStackInHand(Hand.MAIN_HAND,s);WandState.data(p).putDouble("mana",100);
   p.teleport(w,28.5,-60,6,0,2);p.setHeadYaw(0);
   target=EntityType.HUSK.create(w);target.setAiDisabled(true);
   target.refreshPositionAndAngles(28.5,-60,14,180,0);w.spawnEntity(target);WandNet.sync(p);
  }else if(t==823)test("SNAP",!target.isAlive()&&WandState.waitTicks(p,3)==0);
  else if(t==836){
   WandState.data(p).putDouble("mana",100);w.setTimeOfDay(3000);p.teleport(w,28.5,-60,6,0,6);
   p.setStackInHand(Hand.MAIN_HAND,CastingTest.wand("phoenix"));
   wizard=Magic.types.get("dark_wizard").create(w);
   wizard.setAiDisabled(true);wizard.refreshPositionAndAngles(28.5,-60,11,180,0);
   wizard.setYaw(180);wizard.setHeadYaw(180);wizard.setBodyYaw(180);w.spawnEntity(wizard);
  }else if(t==860){
   var dir=net.minecraft.util.math.Vec3d.fromPolar(6,0);
   var q=new net.minecraft.util.math.BlockPos(28,-59,9);
   w.setBlockState(q,net.minecraft.block.Blocks.STONE.getDefaultState());
   var wall=Wand.trace(w,p,p.getEyePos(),dir,12,false);
   w.setBlockState(q,net.minecraft.block.Blocks.AIR.getDefaultState());
   var miss=Wand.trace(w,p,p.getEyePos(),net.minecraft.util.math.Vec3d.fromPolar(6,16),12,false);
   test("AIM",wall.block()&&wall.target()==null&&miss.target()==null&&Wand.trace(w,p,p.getEyePos(),dir,12,false).target()==wizard);
   boolean armed=wizard.armed();float hp=wizard.getHealth();
   wizard.getMainHandStack().getOrCreateNbt().putInt("probe",735);Wand.cast(w,p,0,dir,1,false);
   test("DISARM_DAMAGE",hp-wizard.getHealth()==Rules.current.disarmDamage);
   test("DISARM",armed&&!wizard.armed()&&!w.getEntitiesByClass(net.minecraft.entity.ItemEntity.class,wizard.getBoundingBox().expand(3),e->e.getStack().getItem() instanceof Wand).isEmpty());
  }else if(t==893){
   var saved=new net.minecraft.nbt.NbtCompound();wizard.writeCustomDataToNbt(saved);
   var other=Magic.types.get("dark_wizard").create(w);other.readCustomDataFromNbt(saved);other.equipWizard();
   test("NO_REARM",!wizard.armed()&&!other.armed());wizard.setAiDisabled(false);
   if(Focus.enabled())return;
   p.teleport(w,28.5,-60,8,180,0);
   p.setStackInHand(Hand.MAIN_HAND,net.minecraft.item.ItemStack.EMPTY);
   ride=Magic.types.get("thestral").create(w);ride.refreshPositionAndAngles(28.5,-60,8,180,0);
   w.spawnEntity(ride);p.startRiding(ride,true);
  }else if(t==1030){
   test("RECOVER",wizard.armed()&&wizard.getMainHandStack().getNbt().getInt("probe")==735);
   wizard.discard();if(Focus.enabled())return;
   test("TOUCHDOWN",p.getVehicle()==ride&&Math.abs(ride.getY()+60)<.01&&ride.getZ()<-6);
   p.stopRiding();ride.discard();
  }
 }
 static void tick(int t,MinecraftClient c){
  switch(t){
   case 622,645,667,689,713,749,823,836,860,893,1030->{
    var server=c.getServer();server.execute(()->step(server.getPlayerManager().getPlayerList().get(0),t));
   }
   case 661,683,705->{
    test("RIDER_"+((t-661)/22),c.player.getVehicle() instanceof Beast b&&Client.riderView(b,c));
    ScreenshotRecorder.saveScreenshot(c.runDirectory,c.getFramebuffer(),m->{});
   }
   case 644,751->c.options.hudHidden=false;
   case 763->c.options.useKey.setPressed(true);
   case 813->c.options.useKey.setPressed(false);
   case 895->c.options.forwardKey.setPressed(true);
   case 910->{
    var b=(Beast)c.player.getVehicle();
    test("WALK",!b.airborne&&Math.abs(b.getY()+60)<.01&&b.getZ()<7);
    c.options.forwardKey.setPressed(false);
   }
   case 913->c.options.jumpKey.setPressed(true);
   case 918->{c.options.forwardKey.setPressed(true);c.options.sprintKey.setPressed(true);}
   case 926->c.options.setPerspective(net.minecraft.client.option.Perspective.THIRD_PERSON_BACK);
   case 941->c.options.jumpKey.setPressed(false);
   case 947->{
    var b=(Beast)c.player.getVehicle();top=b.getY();cruise=b.getVelocity().horizontalLength();
    System.out.println("HP_ASCENT "+b.getPos()+" "+b.getVelocity());
    test("TAKEOFF",b.airborne&&top>-54&&cruise>.5&&b.getZ()<0);
    c.player.setPitch(26);c.player.setYaw(225);
   }
   case 959->{
    var b=(Beast)c.player.getVehicle();System.out.println("HP_DIVE "+b.getPos()+" "+b.getVelocity()+" bank="+b.bank);
    test("DIVE",b.getY()<top-.45&&b.getVelocity().length()>cruise&&b.getVelocity().x>.19);
    c.player.setPitch(0);c.options.forwardKey.setPressed(false);c.options.sprintKey.setPressed(false);
   }
   case 961,965->c.options.forwardKey.setPressed(true);
   case 963,967->c.options.forwardKey.setPressed(false);
   case 973->{
    var b=(Beast)c.player.getVehicle();
    test("CRUISE",b.cruise&&b.getVelocity().horizontalLength()>.33);
    c.options.backKey.setPressed(true);
   }
   case 982->{
    var b=(Beast)c.player.getVehicle();
    test("BRAKE",!b.cruise&&b.getVelocity().horizontalLength()<.06);
    c.options.backKey.setPressed(false);c.options.setPerspective(net.minecraft.client.option.Perspective.FIRST_PERSON);WandUI.descend.setPressed(true);}
   case 993->c.player.setPitch(18);
   case 1021->WandUI.descend.setPressed(false);
   case 850,863,882,937,953,971,1017,638,739,779,796,805,809,811,814,816,822,828->ScreenshotRecorder.saveScreenshot(c.runDirectory,c.getFramebuffer(),m->{});
  }
 }
}