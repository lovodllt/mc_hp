# 杖材树木

原著决定树种。柳木见《哈利·波特与阿兹卡班》第四章罗恩的新魔杖，冬青木见《哈利·波特与魔法石》第五章，山楂木见《哈利·波特与死亡圣器》第二十四章奥利凡德辨认魔杖的段落。可对照[柳木官方条目](https://www.harrypotter.com/fact-file/objects/willow-wand-wood)、[冬青木官方条目](https://www.harrypotter.com/fact-file/objects/holly-wand-wood)与[罗琳《Wand Woods》](https://www.harrypotter.com/writing-by-jk-rowling/wand-woods)。

| 树种 | 模型 | 方块化表现 |
| --- | --- | --- |
| 柳树 | willow | 弯曲分叉、浅绿垂枝和浅金色木板。采用垂柳树形，普通柳树与打人柳分开处理。 |
| 冬青 | holly | 窄树冠、深绿叶、少量红果与象牙色木板。 |
| 山楂树 | hawthorn | 低分叉、开展树冠、乳白花簇和红褐色木板。 |

树形、树高、木板色调和花果密度是视觉设计。植物细节参考 Woodland Trust 的[冬青](https://www.woodlandtrust.org.uk/trees-woods-and-wildlife/british-trees/a-z-of-british-trees/holly)和[山楂](https://www.woodlandtrust.org.uk/trees-woods-and-wildlife/british-trees/a-z-of-british-trees/hawthorn)。没有新增魔法能力、掉落或生成规则。

每种树有三套独立结构。JSON 为项目内部格式，每行 blocks 保存 [x,y,z,paletteIndex]，原点为树干地面格，Y 轴向上，允许负坐标。palette 使用暂定的 mc_hp 命名空间。树形按整格拼合。fronds 使用镂空纹理，后续需要单独处理悬挂规则。模型的地台仅在图鉴出现。

Blockbench 自由模型按 **1 模型单位代表 1 格** 便于查看整树。每格使用 16×16 贴图，导入世界结构时读取 JSON 坐标。强调整树与物品模型的比例区别。原木和六面树皮共用树皮贴图，枝根外露处使用六面树皮。各树种的独立贴图和材质表放在 blocks/wood 下的同名目录。

预览支持拖动、滚轮缩放、自动旋转、显示枝干与切换树形。三个视图共用相机角度和比例。本批还没有接入游戏。