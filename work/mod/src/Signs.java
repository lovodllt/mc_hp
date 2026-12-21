package hp;
import net.minecraft.block.*;
import net.minecraft.block.entity.*;
import net.minecraft.item.*;
import net.minecraft.registry.*;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.World;
import java.util.*;

class Signs {
 static final List<WoodType> types=new ArrayList<>();
 static BlockEntityType<SignBlockEntity> normal;
 static BlockEntityType<HangingSignBlockEntity> hanging;
 static final Set<Block> signs=new HashSet<>(),pendants=new HashSet<>();
 static void blocks(){
  for(String wood:Woods.species){
   var type=WoodType.register(new WoodType("mc_hp:"+wood,BlockSetType.OAK));types.add(type);
   var sign=new SignBlock(Woods.copy(Blocks.OAK_SIGN),type){
    public BlockEntity createBlockEntity(BlockPos pos,BlockState state){return new SignBlockEntity(Signs.normal,pos,state);}
    public <T extends BlockEntity> BlockEntityTicker<T> getTicker(World w,BlockState state,BlockEntityType<T> t){
     return checkType(t,Signs.normal,SignBlockEntity::tick);
    }
   };
   Magic.block(wood+"_sign",sign);signs.add(sign);
   var wall_sign=new WallSignBlock(Woods.copy(Blocks.OAK_WALL_SIGN),type){
    public BlockEntity createBlockEntity(BlockPos pos,BlockState state){return new SignBlockEntity(Signs.normal,pos,state);}
    public <T extends BlockEntity> BlockEntityTicker<T> getTicker(World w,BlockState state,BlockEntityType<T> t){
     return checkType(t,Signs.normal,SignBlockEntity::tick);
    }
   };
   Magic.block(wood+"_wall_sign",wall_sign);signs.add(wall_sign);
   var hanging_sign=new HangingSignBlock(Woods.copy(Blocks.OAK_HANGING_SIGN),type){
    public BlockEntity createBlockEntity(BlockPos pos,BlockState state){return new HangingSignBlockEntity(Signs.hanging,pos,state);}
    public <T extends BlockEntity> BlockEntityTicker<T> getTicker(World w,BlockState state,BlockEntityType<T> t){
     return checkType(t,Signs.hanging,SignBlockEntity::tick);
    }
   };
   Magic.block(wood+"_hanging_sign",hanging_sign);pendants.add(hanging_sign);
   var wall_hanging_sign=new WallHangingSignBlock(Woods.copy(Blocks.OAK_WALL_HANGING_SIGN),type){
    public BlockEntity createBlockEntity(BlockPos pos,BlockState state){return new HangingSignBlockEntity(Signs.hanging,pos,state);}
    public <T extends BlockEntity> BlockEntityTicker<T> getTicker(World w,BlockState state,BlockEntityType<T> t){
     return checkType(t,Signs.hanging,SignBlockEntity::tick);
    }
   };
   Magic.block(wood+"_wall_hanging_sign",wall_hanging_sign);pendants.add(wall_hanging_sign);
  }
 }
 static void entities(){
  normal=Registry.register(Registries.BLOCK_ENTITY_TYPE,Magic.id("sign"),new BlockEntityType<SignBlockEntity>((p,s)->new SignBlockEntity(normal,p,s),signs,null));
  hanging=Registry.register(Registries.BLOCK_ENTITY_TYPE,Magic.id("hanging_sign"),new BlockEntityType<HangingSignBlockEntity>((p,s)->new HangingSignBlockEntity(hanging,p,s),pendants,null));
 }
 static void items(){
  for(String s:Woods.species){
   var b=Magic.blocks;
   Magic.add(s+"_sign",new SignItem(new Item.Settings().maxCount(16),b.get(s+"_sign"),b.get(s+"_wall_sign")));
   Magic.add(s+"_hanging_sign",new HangingSignItem(b.get(s+"_hanging_sign"),b.get(s+"_wall_hanging_sign"),new Item.Settings().maxCount(16)));
  }
 }
}