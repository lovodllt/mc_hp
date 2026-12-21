package hp;
import net.minecraft.client.render.*;
import net.minecraft.client.render.block.entity.BlockEntityRenderer;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.util.math.*;

final class SnareRenderer implements BlockEntityRenderer<Snare.Root> {
 static final double[][][] PATHS=new com.google.gson.Gson().fromJson(String.join("",Magic.lines("snare.json")),double[][][].class);
 static final RenderLayer SKIN=RenderLayer.getEntityCutout(Magic.id("textures/block/snare_vine.png"));
 static final int[][] QUADS={{4,5,7,6},{1,0,2,3},{5,1,3,7},{0,4,6,2},{6,7,3,2},{0,1,5,4}};
 static final int[][] NORMAL={{0,0,1},{0,0,-1},{1,0,0},{-1,0,0},{0,1,0},{0,-1,0}};
 static double ease(double v){v=MathHelper.clamp(v,0,1);return v*v*(3-2*v);}
 static void stem(MatrixStack m,VertexConsumer vc,int light,Vec3d p,Vec3d q,double r,int tone){
  Vec3d d=q.subtract(p);
  double h=d.length()/2+r*.36;
  m.push();m.translate(p.x+d.x*.5,p.y+d.y*.5,p.z+d.z*.5);
  m.multiply(RotationAxis.POSITIVE_Y.m_252977_((float)Math.toDegrees(Math.atan2(d.x,d.z))));
  m.multiply(RotationAxis.POSITIVE_X.m_252977_((float)-Math.toDegrees(Math.atan2(d.y,d.horizontalLength()))));
  var matrix=m.peek().getPositionMatrix();var normal=m.peek().getNormalMatrix();
  for(int i=0;i<6;i++){
   var n=NORMAL[i];
   for(int j=0;j<4;j++){
    int c=QUADS[i][j];
    vc.vertex(matrix,(float)((c&1)==0?-r:r),(float)((c&2)==0?-r:r),(float)((c&4)==0?-h:h))
     .color(255,255,255,255).texture((tone+((j==1||j==2)?.91f:.09f))/8,j<2?.92f:.08f)
     .overlay(OverlayTexture.DEFAULT_UV).light(light).normal(normal,n[0],n[1],n[2]).next();
   }
  }
  m.pop();
 }
 public int getRenderDistance(){return 40;}
 public boolean rendersOutsideBoundingBox(Snare.Root root){return true;}
 public void render(Snare.Root root,float dt,MatrixStack m,VertexConsumerProvider buffers,int light,int overlay){
  if(root.getWorld()==null)return;
  var vc=buffers.m_6299_(SKIN);
  double t=(root.getWorld().getTime()+dt)/20,grip=MathHelper.lerp(dt,root.prevGrip,root.grip),open=MathHelper.lerp(dt,root.prevOpen,root.open);
  m.push();m.translate(.5,0,.5);m.scale(.0625f,.0625f,.0625f);
  for(int i=0;i<PATHS.length;i++){
   Vec3d last=null;
   var path=PATHS[i];
   for(int j=0;j<path.length;j++){
    double f=j/22.,lag=(i*3%8)*.043+f*.17;
    double k=ease((grip-lag)/.52),o=ease((open-lag)/.52)*(1-k);
    if(i>=8){k=0;o=0;}
    double[] a=path[j];
    double r=a[0]+(a[3]-a[0])*k+(a[6]-a[0])*o;
    if((root.mask&(1<<(i%8)))==0)r*=.35+.65*k;
    double angle=a[1]+(a[4]-a[1])*k+(a[7]-a[1])*o+.057*f*Math.sin(t*2+i-5*f);
    double y=a[2]+(a[5]-a[2])*k+(a[8]-a[2])*o+Math.sin(t*2+i+4*f)*f*.57+Math.sin(k*Math.PI)*f*2.8;
    double follow=k*ease(f*2.25)*16;
    Vec3d p=new Vec3d(r*Math.cos(angle)+follow*root.x,y,r*Math.sin(angle)+follow*root.z);
    if(last!=null){
     stem(m,vc,light,last,p,a[9],(i%2)*3+(j%6==1?2:1));
     if(j%5==3&&i<8)stem(m,vc,light,p,p.add(Math.cos(angle)*1.55,1.55,Math.sin(angle)*1.55),a[9]*.37,i%2==0?7:5);
    }
    last=p;
   }
  }
  m.pop();
 }
}