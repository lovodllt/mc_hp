# 巫师陈设

按书房（study）、草药间（herbology）、休息室（lounge）分类。每个目录含一份可编辑的 Blockbench 模型、一份 Minecraft 方块模型和一张配套贴图。模型宽、高、深均控制在一格内。index.json 对应名称、安装面、亮度及构件数。

## 设计依据

- 《哈利·波特与魔法石》对角巷采购清单和[官方入学用品资料](https://www.harrypotter.com/features/ten-things-you-need-for-your-first-day-at-hogwarts)提供教科书、羽毛笔、墨水、望远镜、黄铜天平和药瓶的设定。
- 《哈利·波特与阿兹卡班》的占卜课和[官方占卜课介绍](https://www.harrypotter.com/features/deconstructing-divination-what-do-you-know-about-the-subject)提供茶叶占卜和水晶球的依据。
- 《哈利·波特与密室》的草药课和[官方温室介绍](https://www.harrypotter.com/fact-file/locations/the-greenhouses)为曼德拉草陶盆提供依据。晾架结构、草药组合和配色为本模组设计。
- 《哈利·波特与魔法石》的礼堂和活板门关卡对应[礼堂浮烛](https://www.harrypotter.com/fact-file/locations/the-great-hall)、[飞钥匙](https://www.harrypotter.com/features/the-importance-of-keys-in-the-wizarding-world)及[巫师棋](https://www.harrypotter.com/fact-file/objects/wizard-chess-set)。陈列用玻璃罩和棋盘残局为原创。

## 游戏适配

默认放在完整方块上。草药晾架贴墙，礼堂浮烛悬挂在方块下方。浮烛亮度 13，占卜水晶球亮度 6。模型、摆设组合、展示动作、亮度和配方都属于游戏改编。飞钥匙拍翅、浮烛起伏、水晶球内光移动只在本地网页预览中实现。陈设不触发采摘、传送、占卜、对局或药剂制作。

从项目根目录运行 `python -B work/decor/build.py` 可重新生成 12 件模型和本地离线图鉴。生成器使用手写的方块参数，手动修改导出的模型前应单独保存编辑版本。运行 `node work/decor/check.cjs` 检查图鉴并生成截图。图鉴与截图放在 outputs/collections/decor，仅在本地查看。Forge 资源读取逻辑在 work/mod/decor.py，方块逻辑在 work/mod/src/Decoration.java。
