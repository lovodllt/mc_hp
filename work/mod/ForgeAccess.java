import java.nio.file.*;
import java.util.zip.*;
import org.objectweb.asm.*;
// Mirror two of Forge's own META-INF/accesstransformer.cfg entries for javac only.
class ForgeAccess {
 public static void main(String[] args)throws Exception{
  try(var z=new ZipFile("forge.jar")){
   String factory="net/minecraft/block/entity/BlockEntityType$BlockEntityFactory";
   for(String key:new String[]{"net/minecraft/block/WoodType","net/minecraft/block/entity/BlockEntityType",factory}){
    var reader=new ClassReader(z.getInputStream(z.getEntry(key+".class")));
    var writer=new ClassWriter(0);
    reader.accept(new ClassVisitor(Opcodes.ASM9,writer){
     int expose(int flags){return (flags&~7)|Opcodes.ACC_PUBLIC;}
     public void visit(int v,int a,String name,String sig,String parent,String[] interfaces){
      super.visit(v,factory.equals(name)?expose(a):a,name,sig,parent,interfaces);
     }
     public void visitInnerClass(String name,String owner,String simple,int a){
      super.visitInnerClass(name,owner,simple,factory.equals(name)?expose(a):a);
     }
     public MethodVisitor visitMethod(int a,String name,String desc,String sig,String[] ex){
      return super.visitMethod(name.equals("register")?expose(a):a,name,desc,sig,ex);
     }
    },0);
    Path file=Path.of("forge-access",key+".class");
    Files.createDirectories(file.getParent());Files.write(file,writer.toByteArray());
   }
  }
 }
}