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
   if(in.read()!=-1)throw new IOException(name);
  }catch(IOException e){throw new UncheckedIOException(e);}
 }
 void draw(MatrixStack matrices,VertexConsumerProvider buffers,int light,String action,float seconds,boolean hurt){
  draw(matrices,buffers,light,action,seconds,hurt,false);
 }
 void draw(MatrixStack matrices,VertexConsumerProvider buffers,int light,String action,float seconds,boolean hurt,boolean silver){
  Clip clip=clips.get(action);
  if(clip==null&&!clips.isEmpty())clip=clips.values().iterator().next();
  float t=clip==null?0:Math.max(0,seconds*24)%clip.n;int frame=(int)t;
  var vc=buffers.m_6299_(spirit||jelly?RenderLayer.getEntityTranslucent(texture):RenderLayer.getEntityCutoutNoCull(texture));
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
     int f=(frame*n+i)*9+j;
     pose[j]=clip.data[f]+(t-frame)*(clip.data[f+n*9]-clip.data[f]);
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
   for(int j=0;j<v.length;j+=8)vc.vertex(m,v[j],v[j+1],v[j+2]).color(255,255,255,spirit?188:255)
    .texture(v[j+3],v[j+4]).overlay(overlay).light(lum).normal(normal,v[j+5],v[j+6],v[j+7]).next();
  }
 }
}