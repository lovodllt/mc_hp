package hp;
import java.util.*;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.Vec3d;
import net.minecraft.world.GameMode;
import static hp.Checks.test;

final class MotionTest {
 static final List<Beast> mobs=new ArrayList<>();
 static final Map<Beast,Vec3d> start=new HashMap<>();
 static final Set<String> walking=new TreeSet<>(),roaming=new TreeSet<>(),hunting=new TreeSet<>();
 static final List<Beast> demo=new ArrayList<>();
 static List<String> keys(){return Magic.types.keySet().stream().filter(k->!k.startsWith("broom_")&&!k.equals("horklump")).toList();}
 static Beast spawn(ServerWorld w,String id,double x,double z){
  var b=Magic.types.get(id).create(w);b.refreshPositionAndAngles(x,-60,z,180,0);
  b.setHeadYaw(180);b.setBodyYaw(180);w.spawnEntity(b);return b;
 }
 static void clear(){mobs.forEach(Beast::discard);mobs.clear();start.clear();}
 static void add(Beast b){mobs.add(b);start.put(b,b.getPos());}
 static void row(ServerWorld w,double x,double z,boolean path){
  int i=0;
  for(String id:keys()){
   Beast b=spawn(w,id,x+4*(i%6-2.5),z+8*(i/6));i++;add(b);
   if(path)b.getNavigation().startMovingTo(b.getX(),-60,b.getZ()-4,1);
  }
 }
 static void run(int t,ServerPlayerEntity p){
  var w=p.getServerWorld();
  if(t==0){
   clear();demo.forEach(Beast::discard);demo.clear();
   walking.clear();roaming.clear();hunting.clear();
   row(w,p.getX(),15,true);
   test("AI",mobs.size()==keys().size()&&mobs.size()>=16&&mobs.stream().noneMatch(Beast::isAiDisabled));
  }
  if(t<70){
   if(t==4)for(var b:mobs)b.getNavigation().startMovingTo(b.getX(),-60,start.get(b).z-4,1);
   for(var b:mobs)if(b.isAlive()&&start.get(b).z-b.getZ()>.65)walking.add(b.key());
  }
  if(t==70){
   System.out.println("HP_PATH "+walking);
   test("WALK",walking.containsAll(keys()));clear();
   // New actors, no injected goal or target. Watch their own navigation separately.
   row(w,p.getX(),13,false);row(w,p.getX(),-13,false);
  }
  if(t>=70&&t<390){
   for(var b:mobs)if(!b.getNavigation().isIdle()&&b.getPos().distanceTo(start.get(b))>.45&&roaming.add(b.key()))
    System.out.println("HP_WANDER "+b.key()+" tick="+b.age);
  }
  if(t==390){
   System.out.println("HP_ROAM "+roaming);
   test("WANDER",!roaming.isEmpty());clear();
   p.changeGameMode(GameMode.SURVIVAL);p.setHealth(p.getMaxHealth());
   int i=0;
   for(String id:Magic.hostile)add(id.equals("ashwinder")?spawn(w,id,p.getX(),p.getZ()+4):spawn(w,id,p.getX()+4*(i++-1.5),p.getZ()+10));
  }
  if(t>390&&t<520){
   p.setHealth(p.getMaxHealth());
   for(var b:mobs)if(b.isAlive()&&b.getTarget()==p&&start.get(b).distanceTo(p.getPos())-b.distanceTo(p)>.8){
    hunting.add(b.key());b.discard();
   }
  }
  if(t==520){
   System.out.println("HP_PURSUIT "+hunting);
   test("HOSTILE",hunting.containsAll(Magic.hostile));clear();
   p.changeGameMode(GameMode.CREATIVE);p.setHealth(p.getMaxHealth());
   int j=0;
   for(String id:keys()){
    int i=j++;
    var b=spawn(w,id,28.5+2.6*(i%6-2.5),14+4*(i/6));
    demo.add(b);
   }
   p.teleport(w,28.5,-60,6,0,5);
  }
 }
}