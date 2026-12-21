package hp;
import java.io.*;
import java.util.*;
import org.joml.Matrix4f;
import org.joml.Matrix3f;
import net.minecraft.client.render.*;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.util.Identifier;
public class Rig {
 static final Map<String,Rig> cache=new HashMap<>();
 static Rig get(String name){return cache.computeIfAbsent(name,Rig::new);}
 record Clip(int n,float[] data){}
 final Map<String,Clip> clips=new LinkedHashMap<>();
 final Identifier texture;
 final int[] parents;
 final byte[] roles;
 final float[][] offsets,vertices;
 final boolean spirit,jelly,wand;
 final String core;
 static float[] read(DataInputStream in,int size)throws IOException{
  float[] arr=new float[size];for(int i=0;i<size;i++)arr[i]=in.readFloat();return arr;
 }
 Rig(String name){
  texture=Magic.id("textures/model/"+name+".png");
  jelly=name.equals("yueyue");spirit=name.equals("astral_stag");wand=name.startsWith("wand_");core=Magic.cores.get(name);
  try(DataInputStream in=new DataInputStream(new BufferedInputStream(getClass().getResourceAsStream("/assets/mc_hp/rig/"+name+".bin")))){
   int n=in.readInt();parents=new int[n];offsets=new float[n][];vertices=new float[n][];
   for(int i=0;i<n;i++){
    parents[i]=in.readInt();offsets[i]=read(in,3);vertices[i]=read(in,8*in.readInt());
   }
   int count=in.readInt();
   for(int j=0;j<count;j++){
    String k=in.readUTF();int end=in.readInt();clips.put(k,new Clip(end,read(in,9*n*(end+1))));
   }
   roles=new byte[n];in.readFully(roles);
   if(in.read()!=-1)throw new IOException(name);
  }catch(IOException e){throw new UncheckedIOException(e);}
 }
 void draw(MatrixStack matrices,VertexConsumerProvider buffers,int light,String action,float seconds,boolean hurt){
  draw(matrices,buffers,light,action,seconds,hurt,false);
 }
 void draw(MatrixStack matrices,VertexConsumerProvider buffers,int light,String action,float seconds,boolean hurt,boolean silver){
  draw(matrices,buffers,light,action,seconds,hurt,silver,null,0,false);
 }
 static float sample(Clip clip,float seconds,int n,int i,int j){
  float t=Math.max(0,seconds*24)%clip.n;int frame=(int)t,k=(frame*n+i)*9+j;
  return clip.data[k]+(t-frame)*(clip.data[k+n*9]-clip.data[k]);
 }
 void draw(MatrixStack matrices,VertexConsumerProvider buffers,int light,String action,float seconds,boolean hurt,boolean silver,Beast entity,float delta,boolean rider){
  float mix=0,wing=0;
  Clip flight=null,gliding=null;float glide=0;
  if(entity!=null&&entity.mount()&&!entity.broom()){
   mix=net.minecraft.util.math.MathHelper.lerp(delta,entity.prevAirMix,entity.airMix);
   wing=net.minecraft.util.math.MathHelper.lerp(delta,entity.prevWingTime,entity.wingTime);
   if(action.equals("walk"))seconds=net.minecraft.util.math.MathHelper.lerp(delta,entity.prevGroundTime,entity.groundTime);
   flight=clips.get("flight");gliding=clips.get("glide");
   glide=net.minecraft.util.math.MathHelper.lerp(delta,entity.prevGlide,entity.glide);
  }
  Clip clip=clips.get(action);
  if(clip==null&&!clips.isEmpty())clip=clips.values().iterator().next();

  var vc=buffers.m_6299_(spirit?RenderLayer.getEntityTranslucentEmissive(texture):jelly?RenderLayer.getEntityTranslucent(texture):RenderLayer.getEntityCutoutNoCull(texture));
  int n=parents.length;Matrix4f[] bones=new Matrix4f[n];Matrix3f[] normals=new Matrix3f[n];
  float[] pose=new float[9];
  for(int i=0;i<n;i++){
   int p=parents[i];float[] o=offsets[i];
   Matrix4f m=bones[i]=new Matrix4f(p<0?matrices.peek().getPositionMatrix():bones[p]);
   Matrix3f normal=normals[i]=new Matrix3f(p<0?matrices.peek().getNormalMatrix():normals[p]);
   m.translate(o[0],o[1],o[2]);
   int lum=spirit||jelly?0xf000f0:light;
   if(clip!=null){
    for(int j=0;j<9;j++){
     pose[j]=sample(clip,seconds,n,i,j);
     if(mix>0&&flight!=null){
      float airborne=sample(flight,wing,n,i,j);
      // The hippogriff uses a spread-wing key from its flight cycle for coasting.
      if(glide>0)airborne+=glide*((gliding==null?sample(flight,.40f+.024f*(float)Math.sin(wing*3),n,i,j):sample(gliding,wing,n,i,j))-airborne);
      pose[j]+=mix*(airborne-pose[j]);
     }
    }
    if(roles[i]==2&&rider&&entity.getControllingPassenger()!=null){
     float down=Math.max(0,entity.getControllingPassenger().getPitch());
     pose[3]+=(float)Math.toRadians((entity.key().equals("thestral")?19:20)+Math.min(44,down*1.24)-mix*3);
    }
    m.translate(pose[0],pose[1],pose[2]).rotateZYX(pose[5],pose[4],pose[3]).scale(pose[6],pose[7],pose[8]);
    normal.rotateZYX(pose[5],pose[4],pose[3]);
   }else if(wand&&i>0&&!(i==1&&!texture.getPath().endsWith("_none.png"))){
    double a=seconds*6.283/(core.equals("dragon")?2:core.equals("phoenix")?2.5:3);
    double x=switch(core){
     case "dragon" -> .16+.84*(Math.pow(.5+.5*Math.cos(a-1.6),17)+.55*Math.pow(.5+.5*Math.cos(a-2.95),21));
     case "phoenix" -> .14+.86*Math.pow(.5+.5*Math.cos(a-((i-1)/2)*.71),3);
     default -> .56-.37*Math.cos(a);
    };
    m.scale((float)(.55+.63*x),(float)(.6+.5*x),1);lum=0xf000f0;
   }
   float[] v=vertices[i];int overlay=hurt?OverlayTexture.getUv(0,true):OverlayTexture.DEFAULT_UV;
   if(silver&&i==1)vc=buffers.m_6299_(RenderLayer.getEntityCutoutNoCull(Magic.id("textures/block/moonsilver_block.png")));
   if(silver&&i==2)vc=buffers.m_6299_(RenderLayer.getEntityCutoutNoCull(texture));
   boolean ash=texture.getPath().endsWith("/ashwinder.png");
   for(int j=0;j<v.length;j+=8){
    int tile=ash?(int)(v[j+3]*4)+4*(int)(v[j+4]*4):0;
    int glow=ash&&(tile==5||tile==7||tile==8||tile==9)?0xf000f0:lum;
    vc.vertex(m,v[j],v[j+1],v[j+2]).color(255,255,255,spirit?178:255)
    .texture(v[j+3],v[j+4]).overlay(overlay).light(glow).normal(normal,v[j+5],v[j+6],v[j+7]).next();
   }
  }
  if(entity!=null&&RecoverGear.npc(entity.key())){
   for(int i=0;i<n;i++)if(roles[i]==1||roles[i]==3){
    var stack=roles[i]==1?entity.getMainHandStack():entity.getOffHandStack();
    if(stack.isEmpty())continue;
    matrices.push();
    matrices.peek().getPositionMatrix().set(bones[i]);
    matrices.peek().getNormalMatrix().set(normals[i]);
    Client.equipment(entity,stack,matrices,buffers,light,seconds);
    matrices.pop();
   }
  }
  if(spirit){
   var shine=buffers.m_6299_(RenderLayer.getEyes(Magic.id("textures/model/astral_stag_emissive.png")));
   for(int i=0;i<n;i++){
    var v=vertices[i];var normal=normals[i];
    for(int j=0;j<v.length;j+=8)shine.vertex(bones[i],v[j],v[j+1],v[j+2]).color(52,73,88,255)
     .texture(v[j+3],v[j+4]).overlay(OverlayTexture.DEFAULT_UV).light(0xf000f0).normal(normal,v[j+5],v[j+6],v[j+7]).next();
   }
  }
 }
}