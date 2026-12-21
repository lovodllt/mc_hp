package hp;
import java.util.*;
import net.minecraft.client.render.*;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.util.Identifier;
import net.minecraft.util.math.*;
import org.joml.Matrix4f;

// Client-only decals: keep old footprints in world space and never place actual blocks.
class Footprint {
 record Stamp(Vec3d pos,float tick,float yaw){}
 static final Identifier GEL=Magic.id("textures/model/slime_footprint.png"),MOON=Magic.id("textures/model/moonstep.png");
 static final Map<Beast,Footprint> map=new WeakHashMap<>();
 final Deque<Stamp> trail=new ArrayDeque<>();
 final Deque<Stamp> wisps=new ArrayDeque<>();
 static final Identifier GLOW=Magic.id("textures/effect/glow.png");
 void aura(Beast e,MatrixStack m,VertexConsumerProvider v,float tick,Vec3d pos,double step){
  var vc=v.m_6299_(RenderLayer.getEntityTranslucentEmissive(GLOW));
  if(!wisps.isEmpty()&&wisps.peekLast().pos.distanceTo(pos)>4)wisps.clear();
  if(step>.00001&&(wisps.isEmpty()||tick-wisps.peekLast().tick>.75))wisps.add(new Stamp(pos,tick,heading));
  while(!wisps.isEmpty()&&tick-wisps.peekFirst().tick>19)wisps.removeFirst();
  m.push();m.translate(0,1.34,0);
  m.multiply(net.minecraft.client.MinecraftClient.getInstance().gameRenderer.getCamera().getRotation());
  m.multiply(RotationAxis.POSITIVE_Y.m_252977_(90));
  CastingPose.light(vc,m,0,0,0,2.28,0x5cbfff,.42+.07*Math.sin(tick*.17));
  CastingPose.light(vc,m,0,.67,0,1.46,0xb9faff,.36);
  for(int i=0;i<16;i++){
   double f=(i*.618+tick*.023)%1;
   CastingPose.light(vc,m,.15,2.7*f-1.35,1.06*Math.cos(i*2.4+f),.065,0xd4fbff,Math.sin(f*Math.PI));
  }
  m.pop();
  for(int band=0;band<7;band++){
   Vec3d prev=null;
   for(Stamp s:wisps){
    double age=(tick-s.tick)/19.0,theta=band*1.76+age*3+tick*.09;
    Vec3d here=s.pos.subtract(pos).add(.23*Math.cos(theta),1.42+.45*Math.sin(theta)+age*.38,.27*Math.sin(theta));
    if(prev!=null){
     for(int j=0;j<4;j++){
      Vec3d q=j==0||j==3?prev:here;
      vc.vertex(m.peek().getPositionMatrix(),(float)q.x,(float)q.y+(j<2?.32f:-.32f),(float)q.z)
       .color(151,224,255,(int)(136*(1-age))).texture(.5f,j<2?0:1).overlay(OverlayTexture.DEFAULT_UV).light(0xf000f0).normal(0,1,0).next();
     }
    }
    prev=here;
   }
  }
 }
 float phase,last,heading;Vec3d prev;
 static float draw(Beast e,MatrixStack m,VertexConsumerProvider v,float tick,float dt,String key){
  Footprint f=map.computeIfAbsent(e,z->new Footprint());
  Vec3d pos=e.getLerpedPos(dt);
  if(f.prev==null||f.prev.squaredDistanceTo(pos)>4){f.prev=pos;f.last=tick;f.phase=0;f.trail.clear();}
  boolean jelly=key.equals("yueyue");Vec3d move=pos.subtract(f.prev);
  double step=move.horizontalLength();double stride=.64;
  float fraction=f.phase%1;
  if(step>.000001&&e.isOnGround()){
   float before=f.phase;
   f.phase+=step/stride;fraction=f.phase%1;
   f.heading=(float)Math.toDegrees(Math.atan2(-move.x,move.z));f.last=tick;
   if(jelly&&fraction>.5&&(f.trail.isEmpty()||f.trail.peekLast().pos.squaredDistanceTo(pos)>.018))
    f.trail.add(new Stamp(pos,tick,f.heading));
   if(!jelly&&Math.floor(before/3)!=Math.floor(f.phase/3))f.trail.add(new Stamp(pos,tick,f.heading));
  }
  if(!jelly)f.aura(e,m,v,tick,pos,step);
  f.prev=pos;
  float life=jelly?24:12;
  while(!f.trail.isEmpty()&&tick-f.trail.peekFirst().tick>=life)f.trail.removeFirst();
  for(Stamp s:f.trail){
   Vec3d r=s.pos.subtract(pos);float age=(tick-s.tick)/life;
   int frame=jelly?0:Math.min(15,(int)(age*16));float grid=jelly?1:4;
   m.push();m.translate(r.x,r.y+.014,r.z);m.multiply(RotationAxis.POSITIVE_Y.m_252977_(-s.yaw));
   float size=jelly?.754f:1.55f;
   var vc=v.m_6299_(RenderLayer.getEntityTranslucent(jelly?GEL:MOON));
   for(int i=0;i<4;i++){
    int u=i==1||i==2?1:0,w=i>=2?1:0;
    vc.vertex(m.peek().getPositionMatrix(),(2*u-1)*size,0,(1-2*w)*size)
     .color(255,jelly?201:255,jelly?42:255,(int)((1-age)*(jelly?103:255)))
     .texture((frame%4+u)/grid,(frame/4+w)/grid).overlay(OverlayTexture.DEFAULT_UV).light(0xf000f0).normal(0,1,0).next();
   }
   m.pop();
  }
  if(tick-f.last>2||!e.isOnGround()){f.phase=0;return -1;}
  if(jelly){
   float q=.5f-.5f*(float)Math.cos(fraction*2*Math.PI),advance=fraction<.5?.75f*q:1-.25f*q;
   Vec3d drift=Vec3d.fromPolar(0,f.heading).multiply((advance-fraction)*stride);
   m.translate(drift.x,0,drift.z);
  }
  return fraction;
 }
}