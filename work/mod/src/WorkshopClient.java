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
  if(btn==0&&handler.remaining.get()>0&&over(mx,my)&&!handler.result().isEmpty()){client.interactionManager.clickButton(handler.syncId,0);return true;}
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
  WandUI.texture(c,"atelier",x,y,202,218);
  label(c,"星纹制杖台",101,12,ivory);
  for(int i=0;i<4;i++)label(c,new String[]{"木材","杖芯","箍环","成品"}[i],i==3?171:38+i*46,25,i==3?ivory:0xc2cee3);
  var result=handler.result();boolean ready=!result.isEmpty();
  if(ready)c.drawItem(result,x+163,y+42);
  int left=handler.remaining.get(), score=handler.affinity.get();
  label(c,ready?result.getName().getString():handler.hints.get()>0?"放入适用材料，第三格可选":"",101,67,ready?ivory:0xb8c2d2);
  label(c,"先天契合  "+(score<0?"—":score)+"    ·    剩余制作次数  "+left,101,78,0xb8c2d2);
  ready&=left>0;
  rect(c,69,90,64,18,ready?gold:0x606378);rect(c,70,91,62,16,ready?(over(mx,my)?0xffda86:0xe5ad5f):navy);
  star(c,61,99);star(c,141,99);
  label(c,left==0?"次数用尽":"制 作",101,95,ready?ink:0x929ab0);
  label(c,"背包",101,119,ivory);
 }
}