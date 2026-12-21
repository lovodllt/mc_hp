package hp;

import net.minecraft.client.MinecraftClient;
import net.minecraft.client.render.*;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.util.math.RotationAxis;
import static java.lang.Math.*;

// V5: draw down, sweep across, lift, gather, snap forward.
final class CastingPose {
 static final float[][] keys={
  {0,.46f,-.37f,105,24},{.15f,.46f,-.40f,111,9},{.24f,.29f,-.38f,125,3},
  {.34f,.17f,-.29f,138,18},{.43f,.15f,-.22f,132,39},{.53f,.26f,-.22f,115,50},
  {.65f,.42f,-.24f,94,57},{.84f,.45f,-.23f,92,57},{.948f,.48f,-.20f,77,66},
  {.973f,.44f,-.23f,88,46},{1,.34f,-.27f,105,16}
 };
 static float progress(ItemStack stack){
  var c=MinecraftClient.getInstance();var p=c.player;
  if(p==null||!p.isUsingItem()||!p.getActiveItem().isOf(stack.getItem()))return 0;
  return min(1,(p.getItemUseTime()+c.getTickDelta())/WandUI.duration(stack));
 }
 static float sample(float f,int k){
  for(int i=1;i<keys.length;i++)if(f<=keys[i][0]){
   float[] a=keys[i-1],b=keys[i];float t=(f-a[0])/(b[0]-a[0]);
   return a[k]+(b[k]-a[k])*t*t*(3-2*t);
  }
  return keys[keys.length-1][k];
 }
 // Offsets at the wind-up and release of each gesture, in grip space and degrees.
 static final float[][] gestures={
  {-.17f,-.055f,20,-14, -.06f,.10f,-6,13},  // hook and lift
  { .06f,-.04f,-6,16, -.19f,.025f,8,-8},  // draw back, thrust
  {-.21f,.02f,18,12, -.13f,.15f,-6,27},  // sweep upwards
  {}, // the curse has a longer choreography
  {-.05f,.09f,3,15, -.10f,.115f,1,18},   // turn up the tip
  { .02f,.05f,-12,23, -.18f,-.025f,10,-10}, // strike down
  {-.19f,.025f,14,-10, .005f,.085f,-4,20} // beckon
 };
 static float motion(ItemStack stack,float f,int axis){
  var g=gestures[Wand.mode(stack)];
  double a=min(1,f/.66),b=max(0,(f-.66)/.34);
  double u=a*a*(3-2*a),v=b*b*(3-2*b);
  return (float)(u*g[axis]*(1-v)+v*g[axis+4]);
 }
 static void hand(MatrixStack m,ItemStack stack,int side,float equip){
  float f=progress(stack);boolean curse=Wand.mode(stack)==3;
  float x=curse?sample(f,1):.46f+motion(stack,f,0);
  float y=curse?sample(f,2):-.37f+motion(stack,f,1);
  float kick=CastingEffects.recoil();
  m.translate(side*(x-.066*kick),y-equip*.42+.051*kick,-.68+(Wand.mode(stack)==6?.095*f:Wand.mode(stack)==1?.105*sin(f*PI)-.21*f:-.13*f)-.19*kick);
 }
 static void aim(MatrixStack m,ItemStack stack,boolean left){
  float f=progress(stack);boolean curse=Wand.mode(stack)==3;
  float yaw=curse?sample(f,3):105+motion(stack,f,2);
  float pitch=curse?sample(f,4):24+motion(stack,f,3);
  float kick=CastingEffects.recoil();
  pitch-=kick*(curse?17:13);yaw-=kick*6;
  m.multiply(RotationAxis.POSITIVE_Y.m_252977_(left?180-yaw:yaw));
  m.multiply(RotationAxis.POSITIVE_Z.m_252977_(pitch));m.scale(.84f,.84f,.84f);
 }
 static void light(VertexConsumer vc,MatrixStack m,double x,double y,double z,double r,int color,double alpha){
  var mat=m.peek().getPositionMatrix();
  for(int i=0;i<4;i++){
   int u=i==1||i==2?1:0,v=i>=2?1:0;
   vc.vertex(mat,(float)x,(float)(y+r*(1-2*v)),(float)(z+r*(2*u-1)))
    .color(color>>16&255,color>>8&255,color&255,(int)(min(1,alpha)*255)).texture(u,v)
    .overlay(OverlayTexture.DEFAULT_UV).light(0xf000f0).normal(0,1,0).next();
  }
 }
 static void charge(MatrixStack m,ItemStack stack,VertexConsumerProvider out){
  float f=progress(stack);if(f<=0)return;
  int mode=Wand.mode(stack),col=Wand.RGB[mode];boolean curse=mode==3;
  var vc=out.m_6299_(RenderLayer.getEntityTranslucentEmissive(Magic.id("textures/effect/glow.png")));
  m.push();m.translate(1.083,.048,0);
  float t=f*WandUI.duration(stack);
  for(int j=0;j<(curse?32:10);j++){
   double phase=j*2.399+t*.13;
   for(int i=0;i<(curse?7:3);i++){
    double a=(j*.618-t*.047+11)%1+i*.022;
    if(a>=1)continue;
    double theta=phase+a*3.2,r=(curse?.57:.32)*a*(.75+.25*sin(j));
    double alpha=(1-a)*min(1,f*6)*(1-i*.12);
    light(vc,m,r*sin(j*4),r*cos(theta),r*sin(theta),i==0?.034:.024,i==0&&j%4==0?0xe5ffff:col,alpha);
   }
  }
  // Local charge motifs stay attached to the tip through each wrist movement.
  for(int i=0;i<22;i++){
   double theta=i*2*PI/22+t*.19,k=.15*f,dx=0,dy=0,dz=0;
   switch(mode){
    case 0->{dx=k*sin(theta);dy=k*cos(theta)*.48;dz=k*cos(theta);}
    case 1->{dx=k*(i%2);dy=k*cos(theta);dz=k*sin(theta);}
    case 2->{dx=k*cos(theta);dy=k*sin(theta);dz=k*.35*sin(2*theta);}
    case 3->{dx=k*1.45*cos(theta);dy=k*sin(2*theta);dz=k*sin(theta);}
    case 4->{dy=i%2==0?k*1.35*cos(theta):0;dz=i%2==1?k*sin(theta):0;}
    case 5->{dy=k*(1+sin(theta));dz=k*.65*cos(theta);dx=.025*cos(4*theta);}
    case 6->{dx=k*i/11;dy=k*cos(2*theta);dz=k*sin(2*theta);}
   }
   light(vc,m,dx,dy,dz,.014,i%5==0?0xf5ffff:col,f*.85);
  }
  double radius=.13+f*(curse?.33:.14);
  light(vc,m,0,0,0,radius,col,.85);light(vc,m,0,0,0,radius*.56,col,1);
  light(vc,m,0,0,0,radius*.26,0xfaffff,1);m.pop();
 }
}