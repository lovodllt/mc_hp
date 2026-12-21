package hp;

import com.mojang.blaze3d.systems.RenderSystem;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.render.*;
import net.minecraft.util.math.Vec3d;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.client.event.RenderLevelStageEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import java.util.*;
import org.joml.Matrix4f;
import org.joml.Vector3f;

@Mod.EventBusSubscriber(modid="mc_hp",value=Dist.CLIENT)
public final class MeteorRenderer {
 static final List<Meteor.Flight> flights=new ArrayList<>();
 static Object dimension;
 final Vec3d camera,right,up;
 final Matrix4f matrix;
 final BufferBuilder buffer=Tessellator.getInstance().getBuffer();
 MeteorRenderer(RenderLevelStageEvent e){
  var c=e.getCamera();camera=c.getPos();
  matrix=e.getPoseStack().peek().getPositionMatrix();
  right=new Vec3d(new Vector3f(1,0,0).rotate(c.getRotation()));
  up=new Vec3d(new Vector3f(0,1,0).rotate(c.getRotation()));
 }
 @SubscribeEvent public static void render(RenderLevelStageEvent e){
  if(e.getStage()!=RenderLevelStageEvent.Stage.AFTER_PARTICLES)return;
  var w=MinecraftClient.getInstance().world;if(w==null)return;
  if(dimension!=w.getRegistryKey()){dimension=w.getRegistryKey();flights.clear();CastingEffects.shots.clear();}
  for(Meteor.Flight f;(f=WandNet.incoming.poll())!=null;)flights.add(f);
  double time=w.getTime()+(double)e.getPartialTick();
  flights.removeIf(f->time-f.start()>f.ticks()+34||time-f.start() < -60);
  CastingEffects.update(time);
  var mc=MinecraftClient.getInstance();
  boolean lit=mc.player!=null&&WandNet.snapshot.getBoolean("lit")&&!WandNet.held(mc.player).isEmpty()&&mc.options.getPerspective().isFirstPerson();
  var nearby=w.getEntitiesByClass(Beast.class,new net.minecraft.util.math.Box(e.getCamera().getPos(),e.getCamera().getPos()).expand(40),
   mob->mob.victimId()!=0&&mob.isAlive());
  if(flights.isEmpty()&&CastingEffects.shots.isEmpty()&&!lit&&nearby.isEmpty())return;
  var renderer=new MeteorRenderer(e);
  RenderSystem.enableBlend();RenderSystem.defaultBlendFunc();RenderSystem.disableCull();RenderSystem.depthMask(false);
  RenderSystem.setShader(GameRenderer::getPositionColorProgram);
  renderer.buffer.begin(VertexFormat.DrawMode.QUADS,VertexFormats.POSITION_COLOR);
  for(var f:flights)renderer.draw(f,Math.max(0,time-f.start()));
  CastingEffects effects=new CastingEffects(renderer,time);
  for(var mob:nearby){
   var victim=w.getEntityById(mob.victimId());
   if(victim!=null)effects.drain(mob,victim,e.getPartialTick());
  }
  if(lit){
   var eye=renderer.camera;
   var spot=eye.add(Vec3d.fromPolar(e.getCamera().getPitch(),e.getCamera().getYaw()).multiply(.76))
    .add(renderer.right.multiply(-.38)).add(renderer.up.multiply(.112+.012*Math.sin(time*.13)));
   double radius=.096+.006*Math.cos(time*.16);
   effects.glow(spot,radius,0x60bfff,.64);
   effects.glow(spot,radius*.53,Wand.RGB[4],1);
   renderer.pixel(spot,.012,0xf4ffff,1);
   renderer.quad(spot,renderer.right.multiply(.046),renderer.up.multiply(.002),0xd4f7ff,.9);
   renderer.quad(spot,renderer.up.multiply(.064),renderer.right.multiply(.002),0xe5faff,.9);
  }
  for(var s:CastingEffects.shots)effects.shot(s);
  BufferRenderer.drawWithGlobalProgram(renderer.buffer.end());
  if(!CastingEffects.shots.isEmpty())effects.ghosts();
  RenderSystem.depthMask(true);RenderSystem.enableCull();RenderSystem.disableBlend();
 }
 void vertex(Vec3d p,int rgb,double alpha){
  Vec3d v=p.subtract(camera);
  buffer.vertex(matrix,(float)v.x,(float)v.y,(float)v.z).color(rgb>>16&255,rgb>>8&255,rgb&255,(int)(255*Math.min(1,Math.max(0,alpha)))).next();
 }
 void quad(Vec3d p,Vec3d a,Vec3d b,int color,double opacity){
  vertex(p.subtract(a).subtract(b),color,opacity);vertex(p.subtract(a).add(b),color,opacity);
  vertex(p.add(a).add(b),color,opacity);vertex(p.add(a).subtract(b),color,opacity);
 }
 void pixel(Vec3d p,double radius,int col,double opacity){quad(p,right.multiply(radius),up.multiply(radius),col,opacity);}
 void flare(Vec3d p,double size,double strength){
  for(int i=12;i>0;i--)pixel(p,size*i*.31,0xff9554,strength*.052);
  quad(p,right.multiply(size*2.9),up.multiply(size*.06),0xffe590,strength*.72);
  quad(p,right.multiply(size*.06),up.multiply(size*2.9),0xffedb8,strength*.72);
  for(int i=0;i<2;i++){
   double a=(i==0?.68:.96)*size,b=(i==0?.96:.68)*size;
   quad(p,right.multiply(a),up.multiply(b),0xffb244,strength);
   quad(p,right.multiply(a*.76),up.multiply(b*.76),0xfff4b8,strength);
  }
  pixel(p,size*.52,0xfffef6,strength);
 }
 void draw(Meteor.Flight f,double age){
  double since=age-f.ticks();
  Vec3d head=f.at(age),delta=f.to().subtract(f.from()).normalize();
  Vec3d side=delta.crossProduct(camera.subtract(head)).normalize();
  // Broad violet afterglow, copper wake and white-hot spine along the same accelerated path.
  double[] widths={1.6,.84,.45,.19};
  int[] colors={0x976be4,0xfb6450,0xffb943,0xfff5bd};
  for(int layer=0;layer<4;layer++){
   for(int k=0;k<60;k++){
    double t=k/60.0,a=age-t*f.tail(),b=age-(k+1)*f.tail()/60.0;
    if(a<=0||b>f.ticks())continue;
    double fade=1-t;
    double size=widths[layer]*(.09+.91*fade)*(1+.055*Math.cos(25*t+age));
    Vec3d x=f.at(a),y=f.at(b),d=side.multiply(size);
    double alpha=(layer==0?.28:layer==1?.7:1)*Math.pow(fade,.85)*Math.max(0,1-Math.max(0,since)/9);
    vertex(x.add(d),colors[layer],alpha);vertex(x.subtract(d),colors[layer],alpha);
    vertex(y.subtract(d),colors[layer],alpha);vertex(y.add(d),colors[layer],alpha);
   }
  }
  Random rand=new Random(f.start());
  for(int i=0;i<156;i++){
   double birth=f.ticks()*rand.nextDouble(),life=age-birth;
   Vec3d drift=side.multiply(rand.nextGaussian()*.09).add(0,rand.nextDouble()*.08,0);
   if(life<0||life>f.tail())continue;
   var pos=f.at(birth).add(drift.multiply(life)).add(0,-.004*life*life,0);
   double fade=1-life/f.tail();
   quad(pos,delta.multiply(.11+.34*fade),side.multiply(.04+.05*fade),i%4==0?0xffedad:0xff994b,fade);
  }
  if(since<0){flare(head,1+.08*Math.sin(age*1.3),1);return;}
  Vec3d center=f.to().add(0,.15,0);
  if(since<10)flare(center.add(0,.75,0),1+since*.51,1-since/10);
  double fade=Math.max(0,1-since/27),radius=1+7*(1-fade*fade);
  for(int i=0;i<92;i++){
   double a=i*2*Math.PI/92;
   Vec3d out=new Vec3d(Math.cos(a),0,Math.sin(a));
   Vec3d tangent=new Vec3d(-out.z,0,out.x);
   quad(center.add(out.multiply(radius)),tangent.multiply(.036*radius),out.multiply(.2*fade),0xffcf82,fade);
   double t=since/20,s=rand.nextDouble();
   Vec3d pos=center.add(out.multiply(t*(3+s*6))).add(0,t*(6+rand.nextDouble()*12)-10*t*t,0);
   if(pos.y>=center.y)pixel(pos,.055+s*.12,i%3==0?0xff9148:0xffeeac,1-t*.56);
  }
 }
}