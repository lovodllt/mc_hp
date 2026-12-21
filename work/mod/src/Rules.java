package hp;

import com.google.gson.*;
import java.nio.file.*;
import java.util.*;
import net.minecraftforge.fml.loading.FMLPaths;

final class Rules {
 static Rules current = new Rules();
 static final List<String> ids = List.of("disarm","stun","patronus","avada","lumos","incendio","accio");
 boolean showHints=true;
 int spellSlots=5, craftLimit=1, globalCooldown=2, combatDelay=100, regenDelay=40;
 double maxMana=100, regenPerSecond=4, interruptChance=.25;
 double failedMana=.5, failedCooldown=.5, misfireChance=.1, misfirePitch=45;
 boolean friendlyMisfire=true;
 List<String> misfires=List.of("disarm","stun","avada","incendio");
 int innateMax=60, trainingMax=40, repeatTicks=100;
 double repeatGain=.25;
 record Tier(int min,double cost,double speed,double power){}
 List<Tier> tiers=List.of(new Tier(0,1.25,.85,.85),new Tier(20,1.10,.95,.95),
  new Tier(40,1,1,1),new Tier(60,.95,1.05,1.05),new Tier(80,.9,1.1,1.1),
  new Tier(95,.85,1.15,1.15),new Tier(100,.8,1.2,1.2));
 record Core(double attackPower,double castTime,double stability,double bonus,List<String> specialty){}
 Core phoenix=new Core(1,1,.95,0,List.of());
 Core unicorn=new Core(.85,.75,1,.15,List.of("defense","healing"));
 Core dragon=new Core(1.25,1,.85,.15,List.of("attack","fire"));
 Core core(String id){return switch(id){case "dragon"->dragon; case "unicorn"->unicorn; default->phoenix;};}
 record Spell(int mana,int warmup,int cooldown,double gain,boolean reliable,List<String> tags){}
 Spell disarm=new Spell(12,15,30,1,false,List.of("attack","control"));
 Spell stun=new Spell(18,24,50,1,false,List.of("attack","control"));
 Spell patronus=new Spell(35,28,200,3,false,List.of("defense"));
 Spell avada=new Spell(80,50,600,3,false,List.of("attack","dark"));
 Spell lumos=new Spell(2,6,5,1,true,List.of("utility"));
 Spell incendio=new Spell(10,12,20,1,false,List.of("attack","fire"));
 Spell accio=new Spell(8,4,6,1,false,List.of("control","utility"));
 int disarmRange=24,stunRange=18,patronusRange=3,avadaRange=24,incendioRange=20,accioRange=24;
 int boltRange=18,boltInterval=10,accioAssistTicks=30;
 double boltSpeed=1.6,boltDamage=3;
 double accioSpeed=1.15,accioPull=6,accioMaxPull=10,accioMinPull=1.5;
 int range(int m){return switch(m){case 0->disarmRange;case 1->stunRange;case 2->patronusRange;case 3->avadaRange;case 4->0;case 5->incendioRange;case 6->accioRange;default->throw new IllegalArgumentException();};}
 Spell spell(int m){return switch(m){case 0->disarm;case 1->stun;case 2->patronus;case 3->avada;case 4->lumos;case 5->incendio;case 6->accio;default->throw new IllegalArgumentException();};}
 double wraithMelee=7,drainRange=7,drainDamage=2,wraithHealth=44,brewHeal=6;
 int snakeRange=6,juiceTicks=2400,gillyTicks=1200,snareLight=9,venomTicks=40,brewBuffTicks=1800,mysteryTicks=160;
 int drainCooldown=160,manaLockTicks=100,healLockTicks=100,heatSeconds=3,brewSeconds=5;
 double disarmChance=.5, pushDistance=4, playerImpulse=1.22, fireDamage=7, fireSpeed=1.05, lethalDamage=1000;
 int stunTicks=30, spiritTicks=300, fireSeconds=5;
 boolean meteorDeposits=true,spiritLight=true;
 int meteorOre=1,meteorRadius=3,meteorDepth=2;
 double groundSpeed=.21, flightSpeed=.42, broomSpeed=.52, verticalSpeed=.31, turnDegrees=11, acceleration=.16;
 double sprintMultiplier=1.46,diveBonus=.48,glideDrag=.071,lookDeadZone=6,bankDegrees=21;
 double disarmDamage=2,stunDamage=3,wallDamage=3,collisionDamage=3,recoverSpeed=1.4,recoverRadius=24;
 int disarmPickupDelay=4,recoverDelay=30;
 boolean disarmNpcProps=true;
 double disarmWandChance=1, disarmLaunch=.71;
 int wizardInterval=75,cruiseTapTicks=7;
 boolean hitMarker=true;
 double spellVolume=.85;
 int meteorTicks=64, meteorCooldown=85, meteorTail=24, meteorLimit=6;
 double meteorHeight=44, meteorOffset=42, meteorDistance=32, meteorReach=72;
 record Recipe(String input,String tool,String output,int count){}
 List<Recipe> cutting=List.of(new Recipe("mandrake_root","","root_slices",2));
 List<Recipe> grinding=List.of(new Recipe("root_slices","pestle","root_powder",1),new Recipe("raw_amber","pestle","amber_powder",2));

 static void check(boolean valid,String field){if(!valid)throw new IllegalArgumentException("Invalid mc_hp setting: "+field);}
 static boolean within(double n,double low,double high){return n>=low&&n<=high;}
 void validate(){
  check(within(wraithMelee,0,100)&&within(drainRange,1,24)&&within(drainDamage,.1,100)&&within(manaLockTicks,0,72000)&&within(wraithHealth,1,1024)&&within(drainCooldown,0,72000)&&within(healLockTicks,0,72000),"drain");
  check(within(snakeRange,1,24)&&within(snareLight,1,15),"wildlife");
  for(int n:new int[]{juiceTicks,gillyTicks,venomTicks,brewBuffTicks,mysteryTicks})check(within(n,1,72000),"herbology");
  check(within(heatSeconds,1,15)&&within(brewSeconds,1,15)&&within(brewHeal,0,100),"brewing");
  check(within(spellSlots,1,ids.size()),"spellSlots");
  check(within(craftLimit,0,32767)&&within(innateMax,0,100)&&within(trainingMax,0,100),"craftLimit / affinity");
  check(within(maxMana,1,100000)&&within(regenPerSecond,0,100000),"mana");
  for(int v:new int[]{globalCooldown,combatDelay,regenDelay,repeatTicks,meteorCooldown})check(within(v,0,1728000),"ticks");
  for(double v:new double[]{interruptChance,failedMana,failedCooldown,misfireChance,repeatGain,disarmChance})check(within(v,0,1),"probability or fraction");
  check(within(misfirePitch,0,90)&&!misfires.isEmpty()&&List.of("disarm","stun","avada","incendio","accio").containsAll(misfires),"misfires");
  int prev=-1;
  check(tiers.get(0).min()==0,"tiers[0]");
  for(Tier t:tiers){
   check(t.min>prev&&t.min<=100&&within(t.cost,0,10)&&within(t.speed,.1,10)&&within(t.power,.01,10),"tiers");
   prev=t.min;
  }
  for(Core c:List.of(phoenix,unicorn,dragon))
   check(within(c.stability,0,1)&&within(c.castTime,.1,10)&&within(c.attackPower,.01,10)&&within(c.bonus,0,5)&&c.specialty!=null,"core");
  for(int i=0;i<ids.size();i++){
   Spell s=spell(i);
   check(within(s.mana,0,100000)&&within(s.warmup,1,719)&&within(s.cooldown,0,1728000)&&within(s.gain,0,100)&&s.tags!=null,ids.get(i));
  }
  for(int i=0;i<ids.size();i++)if(i!=4)check(within(range(i),1,96),"range "+ids.get(i));
  check(within(boltRange,1,96)&&within(boltInterval,1,100)&&within(boltSpeed,.25,5)&&within(boltDamage,0,1000)&&within(accioAssistTicks,0,100),"basic cast / accio");
  check(within(accioSpeed,.25,1.6)&&within(accioPull,.1,24)&&within(accioMinPull,0,accioPull)&&within(accioMaxPull,accioPull,32),"accio");
  check(within(playerImpulse,0,4)&&within(pushDistance,0,24)&&within(fireSpeed,.1,4)&&within(fireDamage,0,10000)&&within(lethalDamage,0,1000000),"spell effects");
  check(within(stunTicks,0,72000)&&within(spiritTicks,1,72000)&&within(fireSeconds,0,600),"duration");
  check(within(meteorDepth,1,4)&&within(groundSpeed,.02,.7)&&within(flightSpeed,.05,1.2)&&within(broomSpeed,.05,1.2)&&within(verticalSpeed,.04,.8)&&within(turnDegrees,1,90)&&within(acceleration,.02,1),"mounts");
  check(within(sprintMultiplier,1,2)&&within(diveBonus,0,1)&&within(glideDrag,.01,.5)&&within(lookDeadZone,0,24)&&within(bankDegrees,0,40),"flight");
  check(within(cruiseTapTicks,0,15),"cruiseTapTicks");
  check(within(wallDamage,0,1000)&&within(collisionDamage,0,1000)&&within(disarmDamage,0,1000)&&within(stunDamage,0,1000),"control damage");
  check(within(recoverSpeed,.1,3)&&within(recoverRadius,1,64)&&within(disarmPickupDelay,0,1000)&&within(recoverDelay,0,1000),"equipment recovery");
  check(within(wizardInterval,10,1200)&&within(disarmWandChance,0,1)&&within(disarmLaunch,.05,2),"wizard");
  check(within(meteorOre,0,12)&&within(meteorRadius,2,6)&&within(spellVolume,0,2),"meteor / sound");
  check(within(meteorTicks,10,400)&&within(meteorTail,1,100)&&within(meteorLimit,1,32)&&within(meteorHeight,4,160)&&within(meteorOffset,0,160)&&within(meteorDistance,5,96)&&within(meteorReach,5,96),"meteor");
  for(var list:List.of(cutting,grinding))for(Recipe r:list)
   check(Workshop.item(r.input)!=null&&(r.tool.isEmpty()||Workshop.item(r.tool)!=null)&&Workshop.item(r.output)!=null&&within(r.count,1,64),"processing recipe");
 }
 static void load(net.minecraftforge.event.server.ServerAboutToStartEvent event){
  Path path=FMLPaths.CONFIGDIR.get().resolve("mc_hp/wands.json");
  Gson gson=new GsonBuilder().setPrettyPrinting().create();
  try{
   Files.createDirectories(path.getParent());
   if(Files.notExists(path))Files.writeString(path,gson.toJson(new Rules())+"\n",StandardOpenOption.CREATE_NEW);
   Rules next=gson.fromJson(Files.readString(path),Rules.class);
   next.validate();current=next;
  }catch(Exception ex){throw new IllegalStateException("Check "+path,ex);}
 }
}