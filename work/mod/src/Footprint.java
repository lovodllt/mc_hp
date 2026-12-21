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