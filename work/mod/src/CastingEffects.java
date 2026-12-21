package hp;
import java.util.*;
import com.mojang.blaze3d.systems.RenderSystem;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.render.*;
import net.minecraft.util.math.Vec3d;
import static java.lang.Math.*;

final class CastingEffects {
 record Shot(WandNet.Burst packet,double time,Vec3d origin){}
 static double lastKick=-1000,lastHit=-1000;
 static int lastColor,lastSpell;
 static double elapsed(double start){
  var c=MinecraftClient.getInstance();
  return c.world==null?9999:c.world.getTime()+c.getTickDelta()-start;
 }
 static float recoil(){
  double t=elapsed(lastKick);
  return t>=0&&t<=6?(float)(Math.sin((t+.65)*.69)*Math.exp(-.38*t)):0;
 }
 static final List<Shot> shots=new ArrayList<>();
 static void update(double now){
  var mc=MinecraftClient.getInstance();
  for(var s=WandNet.bursts.poll();s!=null;s=WandNet.bursts.poll()){
   Vec3d origin=s.from();
   if(mc.player!=null&&s.caster()==mc.player.getId()){
    if(s.spell()==7?s.from().squaredDistanceTo(mc.player.getEyePos())<1:(s.spell()!=5||!s.hit()&&!s.block())){lastKick=now;lastSpell=s.spell();}
    if(s.hit()){lastHit=now;lastColor=Wand.RGB[s.spell()];}
    if(mc.options.getPerspective().isFirstPerson()&&(s.spell()!=7||s.from().squaredDistanceTo(mc.player.getEyePos())<1)){
     var eye=mc.gameRenderer.getCamera().getPos();
     var forward=s.to().subtract(eye).normalize();
     var across=forward.crossProduct(new Vec3d(0,1,0)).normalize();
     double distance=Math.min(1.35,eye.distanceTo(s.to())*.62);
     double hand=mc.player.getMainArm()==net.minecraft.util.Arm.RIGHT?1:-1;
     origin=eye.add(forward.multiply(distance)).add(across.multiply(.14*distance*hand)).add(0,-.03*distance,0);
    }
   }
   shots.add(new Shot(s,now,origin));
  }
  shots.removeIf(s->now-s.time>(s.packet.spell()==3?40:s.packet.spell()==2?22:14)||now<s.time-1);
 }
 final MeteorRenderer r;
 final Vec3d side,up;
 final double now;
 CastingEffects(MeteorRenderer r,double time){this.r=r;side=r.right;up=r.up;now=time;}
 void line(Vec3d p,Vec3d q,double radius,int color,double alpha){
  Vec3d d=q.subtract(p);var across=d.crossProduct(p.subtract(r.camera)).normalize().multiply(radius);
  r.quad(p.lerp(q,.5),d.multiply(.51),across,color,alpha);
 }
 void glow(Vec3d center,double radius,int color,double alpha){
  // Stepped circular falloff with a hot core.
  for(int k=6;k>0;k--){
   double size=radius*k/6;
   for(int j=-4;j<=4;j++){
    double half=size*sqrt(1-j*j/21.);
    r.quad(center.add(up.multiply(j*size/4.5)),side.multiply(half),up.multiply(size/9),color,alpha*(7-k)*.035);
   }
  }
 }
 void flash(Vec3d p,double f,int color){
  if(f<=0)return;
  glow(p,1.46*f,color,.92);
  glow(p,.65*f,0xdffffa,1);
  r.pixel(p,.16*f,0xf8ffff,1);
  r.quad(p,side.multiply(f*1.85),up.multiply(.026*f),0xebfff9,.94*f);
  r.quad(p,up.multiply(f*1.04),side.multiply(.025*f),0xebfff9,.92*f);
 }
 // Arcs use either the camera plane or a world-space horizontal plane.
 void arc(Vec3d center,Vec3d x,Vec3d y,double radius,double start,double sweep,double width,int col,double alpha){
  if(radius<.002||alpha<=0)return;
  int count=(int)ceil(abs(sweep)*5);
  Vec3d prev=null;
  for(int j=0;j<=count;j++){
   double a=start+sweep*j/count;
   Vec3d q=center.add(x.multiply(radius*cos(a))).add(y.multiply(radius*sin(a)));
   if(j>0)line(prev,q,width,col,alpha);
   prev=q;
  }
 }
 void star(Vec3d at,double size,int col,double alpha){
  glow(at,size*.86,col,.63*alpha);
  r.quad(at,side.multiply(size),up.multiply(size*.031),col,alpha);
  r.quad(at,up.multiply(size*1.35),side.multiply(size*.031),col,alpha);
  r.pixel(at,.104*size,0xf8ffff,alpha);
 }
 void bolt(Shot s,double t,int color){
  var b=s.packet;var end=b.to();double f=max(0,1-t/2.25);
  if(f>0){
   Vec3d q=s.origin.lerp(end,min(1,t+.14));
   line(s.origin,q,.095*f,color,.33*f);
   line(s.origin,q,.034*f,0xffe4b3,.98*f);
   if(t<1.1){glow(q,.24,color,.86);r.pixel(q,.056,0xffffee,1);}
  }
  if(!(b.hit()||b.block())||t<.65||t>6)return;
  double v=(t-.65)/5.35;
  star(end,(b.hit()?.50:.30)*(1-v),color,1-v);
  for(int i=0;i<9;i++){
   var d=side.multiply(cos(2.4*i)).add(up.multiply(sin(2.4*i)));
   var a=end.add(d.multiply((.26+.09*(i%4))*sqrt(v)));
   line(a,a.add(d.multiply(.12*(1-v))),.014,0xffe3ad,1-v);
  }
 }
 void drain(Beast mob,net.minecraft.entity.Entity victim,float delta){
  double t=mob.drainAge+delta,open=min(1,t/16),fade=min(1,max(0,(70-t)/5));
  var mouth=mob.getLerpedPos(delta).add(0,2.95+.055*sin(t*.27),0);
  var chest=victim.getLerpedPos(delta).add(0,victim.getHeight()*.61,0);
  var axis=mouth.subtract(chest).normalize();
  mouth=mouth.subtract(axis.multiply(.26));
  var across=axis.crossProduct(new Vec3d(0,1,0)).normalize();
  var lift=across.crossProduct(axis);
  for(int j=0;j<3;j++){
   double a=t*.11+j*PI*2/3;
   arc(mouth,across,lift,.18+.38*(1-open),a,1.68,.021,0xa6c2d1,.8*fade);
  }
  if(t<16)return;
  double pulse=(t-16)%12/12;
  for(int j=0;j<5;j++){
   Vec3d last=null;
   for(int i=0;i<=26;i++){
    double u=i/26.,a=7*u-t*.17+j*PI*2/5;
    double width=.07+.22*sin(PI*u)+.06*sin(13*u+j+t*.21);
    var q=chest.lerp(mouth,u).add(across.multiply(width*cos(a))).add(lift.multiply(width*sin(a)+.16*sin(u*PI)));
    if(last!=null){
     line(last,q,.047,0x101321,.57*fade);
     line(last,q,.009,j%2==0?0x8099a4:0xbacada,.49*fade);
    }
    if(abs(u-(pulse+j*.2)%1)<.024)r.pixel(q,.026,j%2==0?0xbfe6ef:0xc8b2b5,fade);
    last=q;
   }
  }
  glow(mouth,.37*(1-pulse),0x96bbd1,.62*fade);
 }
 void ward(Vec3d a,Vec3d end,double t){
  if(t>21)return;
  double u=min(1,t/4.),f=max(0,1-t/21);
  Vec3d x=new Vec3d(1,0,0),z=new Vec3d(0,0,1);
  if(t<6)for(int j=-1;j<=1;j++){
   var prev=a;
   for(int i=1;i<=16;i++){
    double v=i*u/16;
    var q=a.lerp(end,v).add(side.multiply(.41*j*sin(v*PI))).add(0,.58*sin(v*PI),0);
    line(prev,q,.023,0xbcfaff,1-t/6);prev=q;
   }
  }
  double size=1.28*min(1,sqrt(t/6));
  arc(end,x,z,size,0,2*PI,.025,0xe2ffff,f);
  arc(end,x,z,.84*size,0,2*PI,.015,0x80caff,f);
  for(int j=0;j<14;j++){
   double angle=j*PI/7+t*.085;
   var p=end.add(size*cos(angle),0,size*sin(angle));
   var q=p.add(0,(.42+.36*(j%4))*(1-f*f)*2,0);
   line(q,q.add(0,-.48*f,0),.014,0xa1edff,f*.8);
   if(j%3==0)star(q,.145*f,0xb9edff,f);
  }
 }
 void lumos(Vec3d a,Vec3d end,double t,boolean off){
  if(t>=10)return;
  double f=t/10,h=off?1-f:min(1,t/3);
  var p=a.lerp(end,h);double alpha=1-f;
  star(p,.19*(1+sin(f*PI))*alpha,0xaddefe,alpha);
  for(int i=0;i<10;i++){
   double k=i*PI/5+t*.07;
   var v=side.multiply(cos(k)).add(up.multiply(sin(k)));
   r.pixel(p.add(v.multiply(.29*(off?1-f:sqrt(f)))),.013*alpha,0xeaffff,alpha);
  }
 }
 void control(Vec3d a,Vec3d end,double t,boolean stun,int col,boolean contact){
  double length=a.distanceTo(end),travel=min(stun?3:2.3,.5+length*.125);
  double head=min(1,t/travel),tail=max(0,(t-1.72)/travel);
  Vec3d d=end.subtract(a).normalize(),x=d.crossProduct(new Vec3d(0,1,0)).normalize();
  if(x.lengthSquared()<.1)x=side;
  var y=x.crossProduct(d).normalize();
  if(tail<head){
   for(int j=-1;j<=1;j++){
    Vec3d prev=null;
    for(int i=0;i<=18;i++){
     double u=tail+(head-tail)*i/18,theta=17*u+j*PI*.5;
     double w=sin(PI*u)*min(1,length*.2);
     Vec3d p=a.lerp(end,u).add(x.multiply(stun?j*.125*w*cos(theta):w*j*.22))
      .add(y.multiply(stun?j*.125*w*sin(theta):w*(.16*j-.19)));
     if(prev!=null){
      line(prev,p,.057,col,.27);
      line(prev,p,j==0?.023:.014,j==0?0xfff4f5:col,.93);
     }
     prev=p;
    }
   }
   var q=a.lerp(end,head);glow(q,.36,col,.89);
   if(stun)for(int j=0;j<3;j++)arc(a.lerp(q,1-j*.17),x,y,.24-.042*j,0,2*PI,.015,0xe0adff,.84);
  }
  if(!contact||t<travel)return;
  double v=(t-travel)/10;if(v>=1)return;
  double f=1-v,scale=sqrt(v);
  if(stun){
   for(int j=0;j<3;j++){
    double radius=1.84*sqrt(max(0,v-.12*j));
    arc(end.add(d.multiply(radius*.25)),x,y,radius,0,PI*2,.037*f,j==1?0xf2dfff:col,f);
   }
   star(end,.82*f,0xe6adff,f);
  }else{
   for(int j=-1;j<=1;j+=2){
    var center=end.add(x.multiply(j*.29*scale)).add(0,.68*scale,0);
    arc(center,x,y,.91*scale,j*.92+v*2,PI*1.28,.047*f,col,f);
    arc(center,x,y,.85*scale,j*.92+v*2,PI,.015*f,0xffcbae,f);
   }
   var slash=x.add(y.multiply(1.34)).normalize();
   line(end.subtract(slash.multiply(.78*f)),end.add(slash.multiply(1.38*f)),.035*f,0xffe6c8,f);
  }
  for(int i=0;i<16;i++){
   var axis=x.multiply(cos(2.4*i)).add(y.multiply(sin(2.4*i)));
   var q=end.add(axis.multiply((.4+.27*(i%4))*scale)).add(0,stun?0:v*1.4,0);
   line(q,q.add(axis.multiply(.18*f)),.018*f,i%3==0?0xfff1db:col,f);
  }
 }
 void fire(Vec3d a,Vec3d end,double t,boolean impact){
  if(!impact){
   if(t<4){var p=a.lerp(end,t/4);glow(p,.36,0xff7624,1-t/4);r.pixel(p,.09,0xffef91,1-t/4);}
   return;
  }
  if(t>=13)return;
  double f=1-t/13;
  star(end,.9*f*f,0xffb353,f);
  for(int i=0;i<24;i++){
   double k=i*2.4,v=(.4+i%5*.21)*(1-f*f);
   var p=end.add(cos(k)*v,(.15+i%4*.5)*(1-f),sin(k)*v);
   var q=p.add(.1*sin(k+t),(.13+.095*(i%3))*f,.08*cos(k+t));
   line(p,q,.064*f,i%2==0?0xff5521:0xff9f26,f);
   if(i%3==0)r.pixel(q,.038*f,0xffed99,f);
  }
 }
 void shot(Shot s){
  var b=s.packet;var mc=MinecraftClient.getInstance();
  double age=now-s.time;int color=Wand.RGB[b.spell()];
  Vec3d a=s.origin,end=b.to();boolean self=mc.player!=null&&b.caster()==mc.player.getId()&&mc.options.getPerspective().isFirstPerson();
  double t=age;
  if(t<0)return;
  switch(b.spell()){
   case 0,1->{control(a,end,t,b.spell()==1,color,b.hit()||b.block());return;}
   case 2->{ward(a,end,t);return;}
   case 4->{lumos(a,end,t,b.block());return;}
   case 5->{fire(a,end,t,b.hit()||b.block());return;}
   case 7->{bolt(s,t,color);return;}
  }
  if(b.spell()==6){
   // Inward ribbons and bright arrowheads run from the selected object back to the wand.
   if(t<8){
    double fade=1-t/8;
    for(int j=0;j<3;j++){
     Vec3d prev=end;
     for(int k=0;k<=24;k++){
      double u=k/24.,radius=.20*sin(PI*u),angle=10*u-1.3*t+j*2*PI/3;
      Vec3d q=end.lerp(s.origin,u).add(side.multiply(radius*cos(angle))).add(up.multiply(radius*sin(angle)));
      if(k>0)line(prev,q,.012,color,fade*.76);
      if(abs(u-(t*.18+j*.33)%1)<.025)r.pixel(q,.036,0xcefffb,fade);
      prev=q;
     }
    }
    if(b.hit()){
     glow(end,.46*fade,color,fade);
     arc(end,side,up,.55*fade,t,PI*1.75,.026,color,fade);
     for(int j=0;j<3;j++){
      double v=min(1,max(0,(t-j*.7)/5));
      if(v>0&&v<1)star(end.lerp(a,v),.17,color,sin(PI*v));
     }
    }
   }
   return;
  }
  if(t<3.4){
   double f=min(1,.14+t*.72),tail=Math.pow(t/3.4,1.7),alpha=1-tail;
   int count=42;
   double length=min(1,a.distanceTo(end)*.16);
   for(int strand=0;strand<(self?3:6);strand++){
    Vec3d prev=a;
    for(int i=0;i<=count;i++){
     double u=tail+(f-tail)*i/count,phase=u*29+strand*1.61+age*.67;
     double w=length*sin(u*PI)*(self?.135:.28)*(strand==0?1:1+.12*strand);

     double zig=.32*sin(117*u+strand);
     var p=a.lerp(end,u).add(side.multiply(w*(sin(phase)+zig))).add(up.multiply(w*(.73*cos(phase*.88)+zig)));
     if(i>0){
      if(strand==0){
       line(prev,p,.105*alpha,color,.19*alpha);line(prev,p,.048*alpha,color,.8*alpha);
       line(prev,p,.016*alpha,0xeaffff,alpha);
      }else line(prev,p,.006+(strand%3)*.004,color,.45*alpha);
     }
     prev=p;
    }

   }
  }
  if(!b.hit()&&!b.block()||t<1.16)return;
  t-=1.16;
  double amp=1.25*(b.hit()?1:.4);
  if(t<6)for(int j=0;j<5;j++)
   arc(end,side,up,(.36+j*.17)*sqrt(t),j*1.257+t*.41,1.08,.036*(1-t/6),0x63ff97,1-t/6);
  flash(end,amp*max(0,1-t/3.4),color);
  if(t<10){
   double fade=pow(1-t/10,1.9);
   var rng=new Random(b.caster()*31L+color);
   for(int i=0;i<86;i++){
    double angle=2*PI*rng.nextDouble(),speed=(.35+1.9*rng.nextDouble())*amp;
    Vec3d dir=side.multiply(cos(angle)).add(up.multiply(.73*sin(angle))).add(0,rng.nextDouble()*.3,0);
    Vec3d q=end.add(dir.multiply(speed*(1-exp(-t*.31)))).add(0,-.003*t*t,0);
    line(q,q.add(dir.multiply(.18*speed*fade)),.012+.016*fade,i%3==0?0xf3fff1:color,fade);
    if(i%3==0)r.pixel(q,.035*fade,color,fade);
   }
   for(int i=0;i<52;i++){
    double u=i*PI/26;Vec3d axis=side.multiply(cos(u)).add(up.multiply(sin(u)*.64));
    Vec3d tangent=side.multiply(-sin(u)).add(up.multiply(cos(u)*.64));double radius=(1-fade*fade)*1.8*amp;
    r.quad(end.add(axis.multiply(radius)),tangent.multiply(radius*.061),axis.multiply(.027*fade),color,fade*.69);
   }
  }
  if(!b.hit()||t<2.5||t>35)return;
  double u=(t-2.5)/32.5;
  var center=soul(end,u);
  for(int j=0;j<12;j++){
   var p=end;
   for(int k=1;k<=19;k++){
    double f=k/19.,w=.27*sin(PI*f)+.23*f;
    var q=end.lerp(center,f).add(side.multiply(w*sin(j*1.4+f*6+age*.25))).add(up.multiply(w*cos(f*7+age*.16+j)));
    line(p,q,.012+.043*(1-f),j%2==0?0x29ff89:0x12bb74,.27*sin(PI*u));p=q;
   }
  }
  glow(center,1.3,0x03734b,.5*sin(PI*u));
 }
 Vec3d soul(Vec3d end,double u){
  return end.add(side.multiply(-.63*sin(PI*u)-u*u)).add(0,1.45*(1-exp(-4.2*u))+.72*u*u,0);
 }
 void ghosts(){
  RenderSystem.setShader(GameRenderer::getPositionTexColorProgram);
  RenderSystem.setShaderTexture(0,Magic.id("textures/effect/apparition.png"));
  RenderSystem.blendFunc(770,1);
  for(Shot shot:shots){
   var b=shot.packet;double u=(now-shot.time-3.66)/32.5;
   if(b.spell()!=3||!b.hit()||u<=0||u>=1)continue;
   var center=soul(b.to(),u).subtract(r.camera);
   double size=.42+1.22*min(1,u*3)+u*.46,roll=-.17+.18*sin(u*6.48);
   double fade=min(1,min(u*7,(1-u)*3));
   double frame=u*49;
   r.buffer.begin(VertexFormat.DrawMode.QUADS,VertexFormats.POSITION_TEXTURE_COLOR);
   for(int j=0;j<2;j++){
    int id=(int)frame+j;
    for(int i=0;i<4;i++){
     int x=i==1||i==2?1:0,y=i>=2?1:0;
     double dx=(2*x-1)*size,dy=(1-2*y)*size;
     var v=center.add(side.multiply(dx*cos(roll)-dy*sin(roll))).add(up.multiply(dy*cos(roll)+dx*sin(roll)));
     r.buffer.vertex(r.matrix,(float)v.x,(float)v.y,(float)v.z).texture((id%8+x)/8f,(id/8+y)/7f)
      .color(205,255,220,(int)(255*fade*(1-abs(frame-id)))).next();
    }
   }
   BufferRenderer.drawWithGlobalProgram(r.buffer.end());
  }
  RenderSystem.defaultBlendFunc();
 }
}