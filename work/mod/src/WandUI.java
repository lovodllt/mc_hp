package hp;

import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.DrawContext;
import net.minecraft.client.gui.screen.Screen;
import net.minecraft.client.option.KeyBinding;
import net.minecraft.client.util.InputUtil;
import net.minecraft.item.ItemStack;
import net.minecraft.text.Text;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.client.event.RenderGuiEvent;
import net.minecraftforge.event.TickEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import java.util.Locale;

@Mod.EventBusSubscriber(modid="mc_hp",value=Dist.CLIENT)
public class WandUI extends Screen {
 static final KeyBinding next=new KeyBinding("key.mc_hp.next",-1,"key.categories.mc_hp");
 static final KeyBinding previous=new KeyBinding("key.mc_hp.previous",-1,"key.categories.mc_hp");
 static final KeyBinding summon=new KeyBinding("key.mc_hp.summon",-1,"key.categories.mc_hp");
 static final KeyBinding wheel=new KeyBinding("key.mc_hp.wheel",82,"key.categories.mc_hp");
 static final KeyBinding descend=new KeyBinding("key.mc_hp.descend",88,"key.categories.mc_hp");
 static final KeyBinding book=new KeyBinding("key.mc_hp.book",75,"key.categories.mc_hp");
 static final int gold=0xffe5af66, paper=0xffffebbe, muted=0xffadbace, navy=0xf3141727, blue=0xff8fddf8;
 final boolean radial;
 int selected,pending=-1;
 WandUI(boolean radial){
  super(Text.literal(radial?"法术轮盘":"法术书"));this.radial=radial;
  selected=WandNet.snapshot.getInt("mode");
 }
 static int[] stats(int i){return WandNet.snapshot.getIntArray("s"+i);}
 static int duration(ItemStack stack){int[] s=stats(Wand.mode(stack));return s.length==6?s[1]:20;}
 static String seconds(int ticks){return String.format(Locale.ROOT,"%.2f",ticks/20.0).replaceAll("0$","").replaceAll("\\.0$","")+"s";}
 static void line(DrawContext g,String s,int x,int y,int col){
  var f=MinecraftClient.getInstance().textRenderer;g.drawText(f,s,x-f.getWidth(s)/2,y,col,false);
 }
 static void texture(DrawContext g,String name,int x,int y,int w,int h){
  com.mojang.blaze3d.systems.RenderSystem.enableBlend();
  com.mojang.blaze3d.systems.RenderSystem.defaultBlendFunc();
  g.drawTexture(Magic.id("textures/gui/"+name+".png"),x,y,0,0,w,h,w,h);
  com.mojang.blaze3d.systems.RenderSystem.disableBlend();
 }
 static void icon(DrawContext g,int x,int y,int i,int edge){
  texture(g,"spells/"+Rules.ids.get(i),x-edge/2,y-edge/2,edge,edge);
 }
 static void countdown(DrawContext g,int x,int y,int i,int r){
  var s=stats(i);
  if(s[5]<=0)return;
  double fraction=Math.min(1,s[5]/(double)Math.max(1,s[2]));
  for(int j=0;j<64*fraction;j++){
   int u=x+(int)Math.round(r*Math.sin(j*Math.PI/32)),v=y-(int)Math.round(r*Math.cos(j*Math.PI/32));
   g.fill(u-1,v-1,u+1,v+1,0xfffcdf9e);
  }
 }
 static void quick(MinecraftClient c,int step){
  var p=c.player;
  if(c.currentScreen!=null||p==null||p.isSpectator()||p.isUsingItem()||WandNet.held(p).isEmpty())return;
  WandNet.cycled.put(p,p.age+20);
  WandNet.channel.sendToServer(new WandNet.Quick(step));
  p.playSound(Magic.sounds[8],.22f,1.2f);
 }
 @SubscribeEvent public static void roll(net.minecraftforge.client.event.InputEvent.MouseScrollingEvent event){
  var c=MinecraftClient.getInstance();
  if(c.currentScreen!=null||c.player==null||c.player.isSpectator()||event.getScrollDelta()==0
     ||!(Screen.hasShiftDown()||c.options.sneakKey.isPressed())||WandNet.held(c.player).isEmpty())return;
  event.setCanceled(true);quick(c,event.getScrollDelta()>0?-1:1);
 }
 static boolean attackDown;
 @SubscribeEvent public static void attack(net.minecraftforge.client.event.InputEvent.InteractionKeyMappingTriggered event){
  var c=MinecraftClient.getInstance();
  if(!event.isAttack()||c.currentScreen!=null||c.player==null||c.player.isSpectator()
     ||!(c.player.getMainHandStack().getItem() instanceof Wand))return;
  event.setCanceled(true);event.setSwingHand(false);
  if(attackDown||c.player.isUsingItem()||RecoverGear.bound(c.player.getMainHandStack()))return;
  attackDown=c.options.attackKey.isPressed();
  WandNet.channel.sendToServer(new WandNet.Attack());
 }
 @SubscribeEvent public static void open(TickEvent.ClientTickEvent event){
  var c=MinecraftClient.getInstance();
  if(event.phase==TickEvent.Phase.START){
   if(c.player!=null&&c.player.getVehicle() instanceof Beast b&&b.mount()){
    if(WandNet.settings!=null&&WandNet.settings.id()==b.getId())b.motion=WandNet.settings.values();
    b.boosting=c.currentScreen==null&&c.options.sprintKey.isPressed();
    b.lift=c.currentScreen!=null?0:(c.options.jumpKey.isPressed()?1:0)-(descend.isPressed()?1:0);
    b.controls(c.options.forwardKey.isPressed(),c.options.backKey.isPressed(),c.currentScreen!=null);
   }
   return;
  }
  if(!c.options.attackKey.isPressed()||c.currentScreen!=null)attackDown=false;
  while(next.wasPressed())quick(c,1);
  while(previous.wasPressed())quick(c,-1);
  while(summon.wasPressed())quick(c,0);
  boolean r=wheel.wasPressed(),k=book.wasPressed();
  if(c.player==null){WandNet.snapshot=new net.minecraft.nbt.NbtCompound();return;}
  if((r||k)&&c.currentScreen==null&&!WandNet.held(c.player).isEmpty()&&!c.player.isUsingItem()&&stats(0).length==6)c.setScreen(new WandUI(r));
 }
 @SubscribeEvent public static void hud(RenderGuiEvent.Post event){
  var c=MinecraftClient.getInstance();
  if(c.options.hudHidden||c.player==null||c.currentScreen!=null||c.player.isSpectator())return;
  if(c.player.getVehicle() instanceof Beast mount&&mount.cruise){
   var graphics=event.getGuiGraphics();int x=c.getWindow().getScaledWidth()/2,y=c.getWindow().getScaledHeight()/2+10;
   for(int j=0;j<2;j++)for(int i=-3;i<=3;i++){
    int h=y+4*j+Math.abs(i);graphics.fill(x+i,h,x+i+1,h+3,0xb0201325);
    graphics.fill(x+i,h,x+i+1,h+2,j==0?paper:gold);
   }
  }
  var stack=WandNet.held(c.player);if(stack.isEmpty())return;
  int m=Wand.mode(stack);int[] s=stats(m);if(s.length!=6)return;
  var g=event.getGuiGraphics();var n=WandNet.snapshot;
  double age=CastingEffects.elapsed(CastingEffects.lastHit);
  if(age>=0&&age<6&&n.getBoolean("marker")){
   int cx=c.getWindow().getScaledWidth()/2,cy=c.getWindow().getScaledHeight()/2;
   int radius=5+(int)age;
   for(int dx:new int[]{-1,1})for(int dy:new int[]{-1,1})for(int k=0;k<4;k++){
    int a=cx+dx*(radius+k),b=cy+dy*(radius+k);
    g.fill(a-1,b-1,a+1,b+1,((int)(255*(1-age/6))<<24)|(k<2?0xffffff:CastingEffects.lastColor));
   }
  }
  int y=c.getWindow().getScaledHeight()-78;
  double mana=n.getDouble("mana"),max=n.getDouble("max");
  texture(g,"meter",5,y,107,32);
  icon(g,21,y+16,m,20);countdown(g,21,y+16,m,13);
  boolean using=c.player.isUsingItem()&&c.player.getActiveItem()==stack;
  String cd=s[5]>0?(s[5]>=60?(int)Math.ceil(s[5]/20.)+"s":String.format(Locale.ROOT,"%.1fs",s[5]/20.)):mana<s[0]?"不足":"−"+s[0];
  var f=c.textRenderer;
  if(n.getBoolean("free"))cd="创造";
  String amount=(int)mana+"/"+(int)max;
  if(f.getWidth(amount)+f.getWidth(cd)>54)amount=String.valueOf((int)mana);
  if(f.getWidth(amount)+f.getWidth(cd)>57)cd="";
  g.drawText(f,amount,40,y+9,paper,false);
  g.drawText(f,cd,102-f.getWidth(cd),y+9,s[5]>0?gold:muted,false);
  g.fill(40,y+19,102,y+22,0xff35455a);
  int stop=40+(int)(62*mana/max);
  g.fill(40,y+19,stop,y+22,0xff4387a6);g.fill(40,y+19,stop,y+20,blue);
  if(using){
   int x=c.getWindow().getScaledWidth()/2,b=c.getWindow().getScaledHeight()/2+13;
   g.fill(x-22,b,x+22,b+3,navy);
   g.fill(x-22,b,x-22+Math.min(44,44*c.player.getItemUseTime()/s[1]),b+3,Wand.RGB[m]|0xff000000);
  }
 }
 public boolean shouldPause(){return false;}
 void select(int i){WandNet.channel.sendToServer(new WandNet.Select(i));close();}
 public void tick(){
  if(client.player==null||WandNet.held(client.player).isEmpty()||stats(0).length!=6){close();return;}
  if(radial){
   var key=InputUtil.fromTranslationKey(wheel.getBoundKeyTranslationKey());
   long window=client.getWindow().getHandle();
   boolean down=key.getCategory()==InputUtil.Type.MOUSE?org.lwjgl.glfw.GLFW.glfwGetMouseButton(window,key.getCode())==1:InputUtil.isKeyPressed(window,key.getCode());
   if(!down)select(selected);
  }
 }
 public boolean keyPressed(int key,int scan,int mods){
  if(!radial&&book.matchesKey(key,scan)){close();return true;}
  return super.keyPressed(key,scan,mods);
 }
 public boolean mouseClicked(double x,double y,int button){
  if(button==1&&!radial&&pending>=0){pending=-1;return true;}
  if(button==0&&!radial&&Math.abs(x-width/2)<124&&y>=height/2-51&&y<height/2+89){
   int i=(int)((y-(height/2-51))/20);
   if(Loadout.slot(WandNet.snapshot.getIntArray("slots"),i)<0)pending=pending==i?-1:i;
   else if(pending<0)select(i);
   else{WandNet.channel.sendToServer(new WandNet.Select(pending,i));pending=-1;}
   return true;
  }
  return super.mouseClicked(x,y,button);
 }
 public void render(DrawContext g,int mx,int my,float delta){
  if(stats(0).length!=6||client.player==null)return;
  int x=width/2,y=height/2;var n=WandNet.snapshot;
  g.fill(0,0,width,height,radial?0x4108101a:0x6207101c);
  int[] ids=n.getIntArray("slots");if(ids.length==0)return;
  if(radial){
   int prior=selected;
   if(Math.hypot(mx-x,my-y)>16)
    selected=ids[Math.floorMod((int)Math.round(Math.atan2(mx-x,y-my)*ids.length/(Math.PI*2)),ids.length)];
   if(prior!=selected)client.player.playSound(Magic.sounds[8],.22f,1+selected*.045f);
   texture(g,"wheel",x-88,y-88,176,176);
   for(int index=0;index<ids.length;index++){
    int i=ids[index];
    double a=index*2*Math.PI/ids.length;int u=x+(int)Math.round(64*Math.sin(a)),v=y-(int)Math.round(64*Math.cos(a));
    texture(g,"socket",u-24,v-24,48,48);
    if(i==selected){
     texture(g,"pointer",u-24,v-24,48,48);
     for(int j=0;j<4;j++){
      int px=x+(int)Math.round((24+j*2)*Math.sin(a)),py=y-(int)Math.round((24+j*2)*Math.cos(a));
      int size=j==3?2:1;
      g.fill(px-size,py-size,px+size,py+size,j==3?paper:gold);
     }
    }
    boolean locked=stats(i)[5]>0||n.getDouble("mana")<stats(i)[0];
    if(locked)com.mojang.blaze3d.systems.RenderSystem.setShaderColor(.38f,.4f,.48f,1);
    icon(g,u,v,i,32);
    if(locked)com.mojang.blaze3d.systems.RenderSystem.setShaderColor(1,1,1,1);
    if(stats(i)[5]>0){
     int remaining=(int)Math.ceil(26.0*stats(i)[5]/Math.max(1,stats(i)[2]));
     g.fill(u-13,v+11,u+13,v+14,0xdd0c101c);
     g.fill(u-13,v+12,u-13+Math.min(26,remaining),v+14,paper);
    }
   }
  }else{
   texture(g,"folio",x-144,y-109,288,218);
   line(g,WandNet.held(client.player).getName().getString(),x,y-93,paper);
   int base=n.getInt("base"),train=(int)n.getDouble("training");
   line(g,"契合度 "+Math.min(100,base+train)+"    先天 "+base+"    磨合 "+train+"/"+n.getInt("cap"),x,y-77,blue);
   int[] cols={-77,-38,-10,19,51,84,115};
   line(g,"槽",x-121,y-62,gold);
   String[] labels={"法术","射程","魔力","吟唱","冷却","效力","稳定"};
   for(int j=0;j<cols.length;j++)line(g,labels[j],x+cols[j],y-62,gold);
   for(int i=0;i<Wand.SPELL.length;i++){
    int b=y-51+i*20;int[] s=stats(i);
    boolean hover=mx>=x-124&&mx<x+124&&my>=b&&my<b+20;
    if(hover||i==n.getInt("mode")||i==pending){
     g.fill(x-128,b+1,x+128,b+19,pending==i?0x61478395:hover?0x426490a8:0x2ac79c53);
     g.fill(x-129,b+2,x-128,b+19,gold);
    }
    int slot=Loadout.slot(ids,i);
    line(g,slot<0?"·":""+(slot+1),x-121,b+6,slot<0?muted:gold);
    icon(g,x-106,b+10,i,18);
    String[] row={Wand.SPELL[i],i==4?"自身":n.getInt("range"+i)+"格",""+s[0],seconds(s[1]),seconds(s[5]>0?s[5]:s[2]),i==3||i==4?"—":s[3]+"%",s[4]+"%"};
    for(int j=0;j<cols.length;j++)line(g,row[j],x+cols[j],b+6,j==4&&s[5]>0?gold:j==0&&slot>=0?paper:muted);
   }
   if(pending>=0)line(g,Wand.SPELL[pending]+"   选择要替换的槽位  ·  右键取消",x,y+91,blue);
   else line(g,"已装备 "+ids.length+"/"+ids.length+"    点击选咒  ·  点击未装备的咒语换装",x,y+91,gold);
  }
 }
}