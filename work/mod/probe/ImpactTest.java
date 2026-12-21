package hp;

import net.minecraft.entity.*;
import net.minecraft.entity.mob.HuskEntity;
import net.minecraft.item.*;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.Hand;
import net.minecraft.util.math.*;
import net.minecraft.block.Blocks;
import static hp.Checks.*;

final class ImpactTest {
 static Beast walker,book;
 static ItemEntity potion;
 static HuskEntity mob;
 static LivingEntity target,second,side;
 static final Vec3d dir=new Vec3d(0,0,1);
 static HuskEntity dummy(ServerWorld w,double x,double z){
  var h=EntityType.HUSK.create(w);
  h.setAiDisabled(true);h.refreshPositionAndAngles(x,-60,z,180,0);w.spawnEntity(h);return h;
 }
 static void wall(ServerWorld w,int x,int z,int size,boolean place){
  for(int i=-size;i<=size;i++)for(int j=0;j<2;j++)w.setBlockState(new BlockPos(x+i,-60+j,z),(place?Blocks.STONE:Blocks.AIR).getDefaultState());
 }
 static void run(int t,ServerPlayerEntity p){
  var w=p.getServerWorld();
  boolean path=Focus.runCase("recovery"),impact=Focus.runCase("impact");
  if(t==1220){
   p.teleport(w,49.5,-60,4,0,5);
   if(path){
   walker=GearTest.spawn(w,"apothecary",39.5);book=GearTest.spawn(w,"librarian",33.5);
   walker.equipWizard();book.equipWizard();
   wall(w,39,14,2,true);
   Wand.disarm(w,walker,dir,1);
   potion=w.getEntitiesByClass(ItemEntity.class,walker.getBoundingBox().expand(3),x->x.getStack().isOf(Items.POTION)).get(0);
   potion.setPosition(39.5,-60,17.5);potion.setVelocity(Vec3d.ZERO);
   walker.setAiDisabled(false);
   Wand.disarm(w,book,dir,1);book.setAiDisabled(false);
   mob=dummy(w,59.5,11);mob.setStackInHand(Hand.MAIN_HAND,new ItemStack(Items.APPLE,3));mob.setCanPickUpLoot(true);
   Wand.disarm(w,mob,dir,2);mob.setAiDisabled(false);
   }
   if(!impact)return;
   wall(w,49,12,1,true);target=dummy(w,49.5,10);side=dummy(w,50.55,11);
   Wand.cast(w,p,1,dir,1,false);
  }else if(t==1234){
   if(path)test("WINDOW",!walker.recovery.canStart()&&potion.isAlive()&&!potion.cannotPickup()&&book.getOffHandStack().isEmpty()&&mob.getMainHandStack().isEmpty());
   if(!impact)return;
   test("WALL",target.getHealth()==14&&Wand.stunned(target));
   test("MISS_BODY",side.getHealth()==20&&!Wand.stunned(side));
   target.discard();side.discard();wall(w,49,12,1,false);
   target=dummy(w,49.5,9);second=dummy(w,49.5,11.4);
  }else if(t==1240&&impact){
   Wand.cast(w,p,1,dir,1,false);
   p.teleport(w,44.5,-60,10, -90,6);
  }else if(t==1255){
   if(impact){
   System.out.println("HP_BODY "+target.getHealth()+" "+second.getHealth()+" "+Wand.stunned(target)+" "+Wand.stunned(second));
   test("BODY",target.getHealth()==14&&second.getHealth()==17&&Wand.stunned(target)&&Wand.stunned(second));
   target.discard();second.discard();}
   if(!path)return;
   p.teleport(w,45.5,-56,14,-270,29);p.getAbilities().flying=true;p.sendAbilitiesUpdate();
  }else if(t==1380&&path){
   System.out.println("HP_PATH "+walker.getPos()+" potion="+potion.getPos()+" book="+book.getPos()+" husk="+mob.getMainHandStack());
   test("PATH",!potion.isAlive()&&walker.getOffHandStack().isOf(Items.POTION));
   test("RECOVER_BOOK",book.getOffHandStack().isOf(Items.BOOK));
   test("VANILLA_GEAR",mob.getMainHandStack().isOf(Items.APPLE)&&mob.getMainHandStack().getCount()==3&&mob.canPickUpLoot());
   wall(w,39,14,2,false);walker.discard();book.discard();mob.discard();
  }
 }
}