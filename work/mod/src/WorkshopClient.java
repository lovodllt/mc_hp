package hp;
import net.minecraft.client.gui.*;
import net.minecraft.client.gui.screen.ingame.*;
import net.minecraft.client.render.entity.*;
import net.minecraft.client.render.entity.model.CompositeEntityModel;
import net.minecraft.entity.vehicle.BoatEntity;
import net.minecraft.entity.player.PlayerInventory;
import net.minecraft.text.Text;
import net.minecraft.util.Identifier;
import com.mojang.datafixers.util.Pair;

class WorkshopClient extends HandledScreen<Bench>{
 static void boats(net.minecraftforge.client.event.EntityRenderersEvent.RegisterRenderers event){
  Woods.boats.forEach((k,type)->event.registerEntityRenderer(type,ctx->new BoatEntityRenderer(ctx,k.contains("chest")){
   public Pair<Identifier,CompositeEntityModel<BoatEntity>> getModelWithLocation(BoatEntity e){
    return Pair.of(Magic.id("textures/entity/"+k+".png"),super.getModelWithLocation(e).getSecond());
   }
  }));
 }
 static void registerMenu(){HandledScreens.register(Workshop.type,WorkshopClient::new);}
 WorkshopClient(Bench h,PlayerInventory inv,Text t){super(h,inv,t);backgroundWidth=202;backgroundHeight=218;}
 boolean over(double mx,double my){return mx>=x+69&&mx<x+133&&my>=y+90&&my<y+108;}
 public boolean mouseClicked(double mx,double my,int btn){
  if(btn==0&&over(mx,my)&&!handler.result().isEmpty()){client.interactionManager.clickButton(handler.syncId,0);return true;}
  return super.mouseClicked(mx,my,btn);
 }
 public void render(DrawContext c,int mx,int my,float delta){
  renderBackground(c);super.render(c,mx,my,delta);drawMouseoverTooltip(c,mx,my);
  if(mx>=x+158&&mx<x+184&&my>=y+37&&my<y+63&&!handler.result().isEmpty())c.drawItemTooltip(textRenderer,handler.result(),mx,my);
 }
 void rect(DrawContext c,int a,int b,int w,int h,int color){c.fill(x+a,y+b,x+a+w,y+b+h,color|0xff000000);}
 void star(DrawContext c,int a,int b){
  rect(c,a-4,b,9,1,0xc99148);rect(c,a,b-4,1,9,0xc99148);rect(c,a-1,b-1,3,3,0xf6d787);rect(c,a,b,1,1,0xfffbe6);
 }
 void label(DrawContext c,String s,int a,int b,int col){c.drawText(textRenderer,s,x+a-textRenderer.getWidth(s)/2,y+b,col,false);}
 protected void drawForeground(DrawContext c,int mx,int my){}
 protected void drawBackground(DrawContext c,float delta,int mx,int my){
  int gold=0xc79650,dark=0x141726,navy=0x263348,ink=0x4b3028,ivory=0xffebad;
  rect(c,0,0,202,218,0x130f18);rect(c,2,2,198,214,gold);rect(c,3,3,196,212,navy);
  rect(c,6,6,190,206,0x836044);rect(c,7,7,188,204,dark);
  rect(c,8,112,186,99,0x9f734b);rect(c,9,113,184,96,0xefd49c);rect(c,10,114,182,1,0xffedbd);
  for(int a:new int[]{9,192})for(int b:new int[]{9,208})star(c,a,b);
  for(int a:new int[]{20,139}){rect(c,a,17,43,1,0x926644);star(c,a+21,17);}
  label(c,"星纹制杖台",101,13,ivory);
  rect(c,32,49,142,1,gold);
  for(int i=0;i<4;i++){
   int a=i==3?171:38+i*46;
   label(c,new String[]{"木材","杖芯","箍环","成品"}[i],a,27,i<3?0xd0c6b8:ivory);
   rect(c,a-12,38,24,24,i==3?ivory:gold);rect(c,a-11,39,22,22,ink);
   rect(c,a-10,40,20,20,i==3?0xf9e2b2:0xc6af91);
   rect(c,a-9,41,18,1,0x95745a);if(i<3)star(c,a+23,49);
  }
  var result=handler.result();boolean ready=!result.isEmpty();
  if(ready)c.drawItem(result,x+163,y+42);
  label(c,ready?result.getName().getString():"放入木材与杖芯，可选 0～2 枚同材箍环",101,72,ready?ivory:0xb8c2d2);
  rect(c,69,90,64,18,ready?gold:0x606378);rect(c,70,91,62,16,ready?(over(mx,my)?0xffda86:0xe5ad5f):navy);
  label(c,"制 作",101,95,ready?ink:0x929ab0);
  label(c,"背包",30,119,ink);rect(c,47,123,135,1,0xc49763);
  for(int i=0;i<36;i++){
   int a=19+i%9*18,b=i<27?131+i/9*18:189;
   rect(c,a,b,18,18,0xffeabc);rect(c,a,b,17,17,0x815c43);rect(c,a+1,b+1,16,16,i<27?0xc5a477:0xb69978);
  }
 }
}