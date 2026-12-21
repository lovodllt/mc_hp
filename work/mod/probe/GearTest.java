package hp;

import net.minecraft.entity.ItemEntity;
import net.minecraft.item.*;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.*;
import net.minecraft.util.math.Vec3d;
import static hp.Checks.*;

final class GearTest {
 static Beast guard,chemist,clerk;
 static ItemEntity drop,returned;
 static Beast spawn(ServerWorld w,String id,double x){
  var b=Magic.types.get(id).create(w);
  b.setAiDisabled(true);b.refreshPositionAndAngles(x,-60,11,180,0);
  b.setYaw(180);b.setHeadYaw(180);b.setBodyYaw(180);
  w.spawnEntity(b);return b;
 }
 static void run(int t,ServerPlayerEntity p){
  var w=p.getServerWorld();var dir=Vec3d.fromPolar(6,0);
  if(t==1036){
   p.teleport(w,50.5,-60,6,0,6);p.setStackInHand(Hand.MAIN_HAND,CastingTest.wand("phoenix"));
   guard=spawn(w,"watch",50.5);chemist=spawn(w,"apothecary",48.5);clerk=spawn(w,"librarian",52.5);
  }else if(t==1060){
   test("EQUIPMENT",guard.armed()&&guard.getOffHandStack().isOf(Workshop.item("brass_lantern"))&&chemist.getOffHandStack().isOf(Items.POTION)&&clerk.getOffHandStack().isOf(Items.BOOK));
   test("PROPS",Wand.eligible(chemist,chemist.getOffHandStack())&&Wand.eligible(clerk,clerk.getOffHandStack()));
   var rng=net.minecraft.util.math.random.Random.create(1521);
   int left=0;
   for(int i=0;i<256;i++)if(Wand.chooseHand(guard,rng)==net.minecraft.entity.EquipmentSlot.OFFHAND)left++;
   test("RANDOM_HAND",left>95&&left<161);
   guard.getMainHandStack().getOrCreateNbt().putInt("probe",811);
   Wand.cast(w,p,0,dir,1,false);
   test("GUARD",guard.armed()==guard.getOffHandStack().isEmpty());
  }else if(t==1067){
   // A separate cast in the opposite direction can only dislodge the remaining item.
   test("SECOND_HAND",Wand.disarm(w,guard,dir.multiply(-1),1)&&guard.getMainHandStack().isEmpty()&&guard.getOffHandStack().isEmpty());
   drop=w.getEntitiesByClass(ItemEntity.class,guard.getBoundingBox().expand(4),e->RecoverGear.owns(guard,e.getStack())).stream().findFirst().orElse(null);
   test("DROP",drop!=null&&!guard.armed());
   p.setStackInHand(Hand.MAIN_HAND,ItemStack.EMPTY);guard.setAiDisabled(false);
  }else if(t==1075&&drop!=null){
   p.teleport(w,drop.getX(),drop.getY(),drop.getZ(),180,9);drop.onPlayerCollision(p);
   var s=p.getMainHandStack();
   boolean denied=RecoverGear.owns(guard,s)&&WandNet.held(p).isEmpty()&&s.use(w,p,Hand.MAIN_HAND).getResult()==ActionResult.FAIL&&!p.isUsingItem();
   test("DENIED",denied&&drop.isRemoved());
  }else if(t==1087){
   var saved=new net.minecraft.nbt.NbtCompound();guard.writeNbt(saved);
   var copy=Magic.types.get("watch").create(w);copy.readNbt(saved);copy.equipWizard();
   test("KEPT",!guard.armed()&&!copy.armed()&&RecoverGear.owns(copy,p.getMainHandStack())&&copy.getOffHandStack().isEmpty()==guard.getOffHandStack().isEmpty());
   p.teleport(w,50.5,-60,6,0,6);
  }else if(t==1110){
   var s=p.getMainHandStack();
   if(RecoverGear.owns(guard,s)){
    p.setStackInHand(Hand.MAIN_HAND,ItemStack.EMPTY);returned=p.dropItem(s,false);
   }
   p.setStackInHand(Hand.MAIN_HAND,CastingTest.wand("phoenix"));
   if(Focus.enabled())return;
   p.teleport(w,52.5,-60,6,0,6);
   float hp=clerk.getHealth();Wand.cast(w,p,1,dir,1,false);
   test("STUN_DAMAGE",hp-clerk.getHealth()==Rules.current.stunDamage&&clerk.getOffHandStack().isOf(Items.BOOK));
  }else if(t==1125){
   p.teleport(w,50.5,-60,3,0,6);
  }else if(t==1140||t==1170||t==1200||t==1215){
   if(returned!=null)System.out.println("HP_PICKUP "+t+" distance="+guard.distanceTo(returned)+" recovered="+guard.armed());
   if(t!=1215)return;

   var rules=Rules.current;
   rules.disarmNpcProps=false;
   try{
    test("PROP_OPTION",!Wand.disarm(w,chemist,dir,2)&&!chemist.getOffHandStack().isEmpty());
   }finally{rules.disarmNpcProps=true;}
   chemist.discard();clerk.discard();
  }else if(t==1370){
   test("RETURNED",guard.armed()&&guard.getMainHandStack().getNbt().getInt("probe")==811&&returned!=null&&returned.isRemoved());
   test("TWO_HAND_RECOVER",guard.getOffHandStack().isOf(Workshop.item("brass_lantern")));
   guard.discard();
  }
 }
}