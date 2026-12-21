package hp;
import java.util.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.render.*;
import net.minecraft.client.render.entity.*;
import net.minecraft.client.render.model.json.ModelTransformationMode;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.util.Identifier;
import net.minecraft.util.math.*;
@net.minecraftforge.fml.common.Mod.EventBusSubscriber(modid="mc_hp",value=net.minecraftforge.api.distmarker.Dist.CLIENT,bus=net.minecraftforge.fml.common.Mod.EventBusSubscriber.Bus.MOD)
public class Client {
 @net.minecraftforge.eventbus.api.SubscribeEvent
 public static void keys(net.minecraftforge.client.event.RegisterKeyMappingsEvent event){
  event.register(WandUI.wheel);event.register(WandUI.book);event.register(WandUI.descend);
  event.register(WandUI.previous);event.register(WandUI.next);event.register(WandUI.summon);
 }
 @net.minecraftforge.eventbus.api.SubscribeEvent
 public static void renderers(net.minecraftforge.client.event.EntityRenderersEvent.RegisterRenderers event){
  event.registerBlockEntityRenderer(Snare.type,ctx->new SnareRenderer());
  Magic.types.forEach((k,t)->event.registerEntityRenderer(t,BeastRenderer::new));WorkshopClient.boats(event);
  event.registerBlockEntityRenderer(Signs.normal,net.minecraft.client.render.block.entity.SignBlockEntityRenderer::new);
  event.registerBlockEntityRenderer(Signs.hanging,net.minecraft.client.render.block.entity.HangingSignBlockEntityRenderer::new);
 }
 @net.minecraftforge.eventbus.api.SubscribeEvent
 public static void setup(net.minecraftforge.fml.event.lifecycle.FMLClientSetupEvent event){
  event.enqueueWork(()->{
   Magic.blocks.forEach((k,b)->{if(k.endsWith("_fireplace")||k.endsWith("leaves")||k.endsWith("fronds")||k.endsWith("sapling")||k.endsWith("door")||k.equals("mandrake")||k.equals("dittany")||k.equals("snare_runner")||Herbs.plants.contains(k)||k.equals("cauldron"))RenderLayers.setRenderLayer(b,RenderLayer.getCutoutMipped());});
   Signs.types.forEach(TexturedRenderLayers::addWoodType);WorkshopClient.registerMenu();
  });
 }
 static void renderer(java.util.function.Consumer<net.minecraftforge.client.extensions.common.IClientItemExtensions> accept){
  accept.accept(new net.minecraftforge.client.extensions.common.IClientItemExtensions(){
   public boolean applyForgeHandTransform(MatrixStack m,net.minecraft.client.network.ClientPlayerEntity p,net.minecraft.util.Arm arm,ItemStack stack,float tick,float equip,float swing){
    if(!(stack.getItem() instanceof Wand))return false;
    CastingPose.hand(m,stack,arm==net.minecraft.util.Arm.RIGHT?1:-1,equip);return true;
   }
   public net.minecraft.client.render.item.BuiltinModelItemRenderer getCustomRenderer(){return Special.INSTANCE;}
  });
 }
 static class Special extends net.minecraft.client.render.item.BuiltinModelItemRenderer {
  static final Special INSTANCE=new Special();
  Special(){super(MinecraftClient.getInstance().getBlockEntityRenderDispatcher(),MinecraftClient.getInstance().getEntityModelLoader());}
  public void render(ItemStack stack,ModelTransformationMode mode,MatrixStack m,VertexConsumerProvider v,int light,int overlay){
    item(net.minecraft.registry.Registries.ITEM.getId(stack.getItem()).getPath(),stack,mode,m,v,light);
  }
 }
 static void item(String key,ItemStack stack,ModelTransformationMode mode,MatrixStack m,VertexConsumerProvider v,int light){
  PlayerEntity p=MinecraftClient.getInstance().player;
  float time=(System.currentTimeMillis()%30000)/1000f;
  boolean held=mode.isFirstPerson()||mode==ModelTransformationMode.THIRD_PERSON_LEFT_HAND||mode==ModelTransformationMode.THIRD_PERSON_RIGHT_HAND;
  m.push();m.translate(.5,.5,.5);
  if(key.startsWith("wand_")){
   if(held){
    boolean left=mode==ModelTransformationMode.FIRST_PERSON_LEFT_HAND||mode==ModelTransformationMode.THIRD_PERSON_LEFT_HAND;
    if(mode.isFirstPerson())CastingPose.aim(m,stack,left);else{
    m.multiply(RotationAxis.POSITIVE_Y.m_252977_(left?78:102));
    float angle=mode.isFirstPerson()?25:46;
    if(p!=null&&p.getActiveItem()==stack)angle+=22*Math.min(1,p.getItemUseTime()/(float)WandUI.duration(stack));
    m.multiply(RotationAxis.POSITIVE_Z.m_252977_(angle));m.scale(.83f,.83f,.83f);}
   }else{
    m.multiply(RotationAxis.POSITIVE_Z.m_252977_(38));m.scale(.82f,.82f,.82f);m.translate(-.43,0,0);
   }
  }else if(key.startsWith("broom_")){
   if(mode.isFirstPerson()&&p!=null&&p.getVehicle() instanceof Beast mount&&mount.broom()){m.pop();return;}
   if(!held){m.multiply(RotationAxis.POSITIVE_Z.m_252977_(34));m.multiply(RotationAxis.POSITIVE_Y.m_252977_(82));}
   float f=held?.46f:.305f;m.scale(f,f,f);m.translate(0,-.55,0);
  }else{
   m.multiply(RotationAxis.POSITIVE_X.m_252977_(16));m.multiply(RotationAxis.POSITIVE_Y.m_252977_(-29));
   float f=held?.68f:.88f;m.scale(f,f,f);m.translate(0,-.39,0);
  }
  Rig.get(key).draw(m,v,light,"idle",time,false,stack.hasNbt()&&stack.getNbt().getBoolean("MoonRing"));
  if(mode.isFirstPerson()&&stack.getItem() instanceof Wand)CastingPose.charge(m,stack,v);
  m.pop();
 }
 static void equipment(Beast npc,ItemStack stack,MatrixStack m,VertexConsumerProvider v,int light,float seconds){
  if(stack.getItem() instanceof Wand){
   if(npc.key().equals("watch"))m.multiply(RotationAxis.POSITIVE_Y.m_252977_(-29));
   m.multiply(RotationAxis.POSITIVE_X.m_252977_(npc.key().equals("dark_wizard")?66:-30));
   m.multiply(RotationAxis.POSITIVE_Y.m_252977_(-90));
   m.scale(.68f,.68f,.68f);m.translate(-.13,0,0);
   var id=net.minecraft.registry.Registries.ITEM.getId(stack.getItem()).getPath();
   Rig.get(id).draw(m,v,light,"idle",seconds,false,stack.hasNbt()&&stack.getNbt().getBoolean("MoonRing"));
   return;
  }
  boolean lamp=stack.isOf(Workshop.item("brass_lantern"));
  boolean book=stack.isOf(net.minecraft.item.Items.BOOK);
  m.translate(0,lamp?-.235:.012,lamp?.18:.145);
  if(lamp){
   m.multiply(RotationAxis.POSITIVE_Y.m_252977_(28));
   light=LightmapTextureManager.pack(14,LightmapTextureManager.getSkyLightCoordinates(light));
  }
  float size=lamp?.56f:book?.42f:.4f;
  m.scale(size,size,size);
  if(book)m.multiply(RotationAxis.POSITIVE_Z.m_252977_(-25));
  MinecraftClient.getInstance().getItemRenderer().renderItem(stack,ModelTransformationMode.NONE,light,
   OverlayTexture.DEFAULT_UV,m,v,npc.getWorld(),npc.getId());
 }
 static boolean riderView(Beast e,MinecraftClient mc){
  return e.mount()&&mc.getCameraEntity()!=null&&mc.getCameraEntity().getVehicle()==e&&mc.options.getPerspective().isFirstPerson();
 }
 static class BeastRenderer extends EntityRenderer<Beast>{
  BeastRenderer(EntityRendererFactory.Context ctx){super(ctx);shadowRadius=.42f;}
  public Identifier getTexture(Beast e){return Rig.get(e.key()).texture;}
  public void render(Beast e,float yaw,float delta,MatrixStack m,VertexConsumerProvider v,int light){
   var mc=MinecraftClient.getInstance();
   boolean rider=riderView(e,mc);
   super.render(e,yaw,delta,m,v,light);
   float ticks=e.age+delta,time=ticks/20f;
   boolean moving=e.getVelocity().horizontalLengthSquared()>.0003||Math.abs(e.getX()-e.prevX)+Math.abs(e.getZ()-e.prevZ)>.004;

   String k=e.key(),action=moving?"walk":"idle";
   m.push();float phase=(k.equals("yueyue")||k.equals("astral_stag"))?Footprint.draw(e,m,v,ticks,delta,k):-1;
   if(k.equals("astral_stag")&&phase>=0)action="bound";
   if(e.broom())action=moving?"sprint":"hover";

   switch(k){
    case "ashwinder","horklump"->{
     if(e.reaction>0){
      action=k.equals("ashwinder")?"strike":"withdraw";
      time=(e.duration()-e.reaction+delta)/20f;
     }
    }
    case "werewolf"->action=e.handSwinging?"pounce":moving?"stalk":"idle";
    case "dark_wizard"->{if(e.handSwinging)action="cast";}
    case "wraith"->{
     if(e.victimId()!=0){action="drain";time=Math.min(3.49f,(e.drainAge+delta)/20);}
     else action=e.handSwinging||moving?"hunt":"drift";
    }
    case "mimic"->action=e.handSwinging?"bite":moving?"hop":"prowl";
    case "yueyue"->{if(phase>=0){action="wriggle";time=.25f+phase*20/24;}else action="idle";}
    case "puffskein","pygmy_puff_pink","pygmy_puff_purple"->action=moving?"leap":time%12<2?"hum":"idle";
    case "mooncalf"->{if(!moving&&e.getWorld().isNight()&&e.getWorld().getMoonPhase()==0)action="dance";}
   }
   m.translate(0,.015,0);
   m.multiply(RotationAxis.POSITIVE_Y.m_252977_(-MathHelper.lerpAngleDegrees(delta,e.prevBodyYaw,e.bodyYaw)));
   if(k.equals("yueyue")){if(phase>=0)m.multiply(RotationAxis.POSITIVE_Y.m_252977_(90));m.translate(.1875,0,0);}
   if(e.mount()){
    double seat=e.seat();
    m.translate(0,seat,0);
    float tilt=MathHelper.lerp(delta,e.prevTilt,e.tilt);
    float bank=MathHelper.lerp(delta,e.prevBank,e.bank);
    if(rider){bank*=.42f;tilt*=.36f;}
    m.multiply(RotationAxis.POSITIVE_Z.m_252977_(bank));
    m.multiply(RotationAxis.POSITIVE_X.m_252977_(tilt-(e.broom()?16:0)));
    m.translate(0,-seat,0);
   }
   Rig.get(k).draw(m,v,light,action,time,e.hurtTime>0,false,e,delta,rider);m.pop();
  }
 }
}
