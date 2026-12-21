# Minecraft Java 1.20.1 · Forge 47.4.20

从项目根目录构建，产物在 outputs/mods/1.20.1。项目读取 E 盘 PCL 的 .minecraft、Java 17 和已安装的相同游戏版本、Forge 运行库。可用环境变量 MC_HOME 指向 .minecraft，MC_FORGE_TEMPLATE 指向 versions 下已安装的同版 Forge 实例名。模板只提供版本描述、依赖清单和校验过的原版客户端。另需 javac、Python、Pillow、NumPy、Edge、Puppeteer 和 work/v3/deps 下的 FFmpeg。

```powershell
python -B work/mod/prepare.py
node work/mod/export.cjs
python -B work/mod/assets.py
python -B work/mod/models.py
python -B work/mod/build.py jar
python -B work/mod/verify_herbology.py
python -B work/mod/test.py --only fire
python -B work/mod/release.py --verify
```

prepare.py 把本机已有 Forge 客户端、SRG 和 MCP 映射转为源码用的 Yarn 命名，ForgeAccess.java 仅向编译器反映 Forge 已提供的两项访问权限。build.py 编译 Java 17 字节码，用 Tiny Remapper 转回 SRG。映射、编译辅助类、启动器和游戏本体均不随模组分发。运行时只需 Forge。

pixel_art.py 以原生像素生成七枚 32×32 法术图标和界面纹理。assets.py 直接打包 outputs 内的原稿，额外把 v4/fog 的 50 帧烟雾制成发光图集。soundbank.py 生成音效并切分 v5/curse.wav。局部测试固定使用 cache/play 下的 Forge 试玩窗口。Python 端通过 psutil 检查本机已启动的 Minecraft 客户端。不要同时使用另一个测试目录或并行执行启动命令。

export.cjs 从本地魔杖工坊生成 135 套组合。assets.py 转换 Blockbench 贴图、骨骼、动画和树形。content.py 负责本批工具、木材、装饰和药草的像素纹理、方块几何、标签、掉落与合成。制杖 UI 由 src/WorkshopClient.java 绘制，服务端 Bench.java 验证并扣料。

## 草药与生物模型

assets.py 调用 fauna.py 和 herbology.py 生成生物、植物与状态图标。models.py 将游戏骨骼导出为带动画的 GLB，按资产分类导出方块状态、物品和方块 JSON，同时把魔鬼网静止姿态转为可编辑的 Blockbench 模型。魔鬼网在游戏中由 SnareRenderer 根据 paths.json、踩入位置与亮度驱动，静态模型只用于编辑。verify_herbology.py 对照正式 JAR 检查模型、贴图、动作、生成配置与配方。此项离线检查不会启动游戏。

本地运行 python -B work/mod/fieldguide.py 生成独立图鉴。仓库只保存生成器及模板，模板中的数据和依赖由打包步骤填入。

## 按改动选择测试

默认只跑改动物品和直接相关的交互。test.py 要求指定范围，省略范围时输出用法，不启动游戏。加 --plan 可在命令行查看本次检查项。多个相关场景可共用一个临时客户端，例如修改击退后执行 python -B work/mod/test.py --only impact。只改物品贴图时可用 --only item:brass_lantern 做持物显示检查。只有显式指定 --full 才会启动全量测试。

| --only 参数 | 范围 |
| --- | --- |
| herbs | 野外植株、毒触手、魔鬼网、月圆采收、采汁、火灰蛇、炉架和新魔药 |
| brewing | 铁坩埚、热源、药材交易、白鲜采收、配方和饮用 |
| drain | 摄魂怪普攻、吸取前摇、扣血扣蓝、禁疗和自然恢复 |
| bolt | 左键飞弹、挖掘保护、飞行时间和碰撞、攻速、认主 |
| combo | 滚轮、快速选咒、冷却表、缴械接飞来咒 |
| effects | 七种法术起手和施放画面、光源、召唤、火焰、索命 |
| accio | 实物起飞、途中截取、墙体阻挡、按体型牵引和认主魔杖 |
| ranges | 射程内外、遮挡、自身照明、召唤距离和火球消散 |
| creative | 零魔力连续施法、冷却豁免和切回生存 |
| loadout | 单杖槽位、服务端校验、旧杖迁移、法术书换装和蓝白随行光 |
| creatures | 无 AI 干预的自然游荡、受控寻路和生存玩家仇恨 |
| fire | 火焰熊熊直击伤害与点燃 |
| impact | 昏昏倒地撞墙、撞人、擦身未命中 |
| recovery | 追捡缓冲、绕墙、原手装备 |
| gear | 友好 NPC 装备、随机双手缴械与认主 |
| wizard | 黑巫师魔杖、准星、缴械和追捡 |
| lantern | 巡夜巫师的立体提灯 |
| item:物品ID | 仅检查指定模组物品的持物和显示，行为另写对应测试 |

首次局部测试使用专用的 Focus 平坦存档，结束后游戏保持开启。后续请求复用当前测试窗口，直接执行选中的场景并重新读取测试目录配置。保持 Focus 世界处于游戏中，菜单或暂停时测试可能等待。这个存档只用于调试，每次测试会重置测试角色物品栏、位置和场景用的方块，不在个人存档内运行。

如果代码或打包内容变化，需要退出当前测试客户端后再用相同的 --only 入口加载新包。若发现其他游戏窗口、未完成的测试或版本不一致，脚本停止且不会再启动客户端。正式 PCL 实例不包含测试入口。只调整纯美术时尽量先看局部预览，避免无意义启动。

release.py --verify 自动读取本次范围，只核对选中项目、异常、正式包与测试包共用文件的一致性。去掉 --verify 才安装正式包。局部结果不会创建或更新演示存档。

test.py --full 在 work/mod/cache/play 创建独立测试世界，再复制一份测试玩法。重复完整测试前先把所选的临时测试目录移到回收站。测试专用 jar 含 probe 目录的自动操作代码，只用于这个临时目录。release.py 验证日志、资源、正式 jar 和测试包共有文件一致性，然后复制正式包到新 Forge 实例的 mods，并且只在缺少 Workshop 时安装演示存档。已有存档保持原样。截图只保留在本地。

## 0.6.0 骑乘和战斗

《哈利·波特与密室》第十一章的决斗俱乐部展示了解除武装。[官方百科](https://www.harrypotter.com/fact-file/spells/the-disarming-charm)说明该咒可让对手失去魔杖。黑巫师的杖作为主手装备存在，首次配发状态随实体保存。默认对持杖黑巫师成功命中即缴杖，普通武器保留概率。掉落冲量、概率和停用远程攻击均是模组规则。

飞行参考[Dragons of Berk 的操作说明](https://www.curseforge.com/minecraft/mc-mods/dragons-of-berk-train-and-ride)中的视线引导、俯冲和疾跑加速，以及[Book of Dragons 骑乘指南](https://www.minecraft-guides.com/mod/book-of-dragons/wiki/flying-riding-controls/)中的双击前进巡航和后退键减速。转弯惯性、视线死区和松手滑行按本模组的尺寸与速度调整。空格上升，X 下降，潜行下坐骑。转弯只让坐骑倾斜，保持镜头水平。

VisualTest 在单人 Forge 测试副本里检查骑乘状态、地面行走、起飞、转向俯冲、巡航、制动和触地。截图用于复核鞍座、第一人称视野和缴杖效果。AIM 测试检查准星偏离、方块遮挡和直接命中。DEPOSIT 测试在超平坦世界检查坑中心、基岩、陨石岩和星尘矿。

## 0.7.0 NPC 装备

构建时保留 hold_r 和 hold_l 的动画与握持位置，剔除旧的手持物几何体。渲染时读取主副手实际物品，魔杖使用对应的独立骨骼模型，其他装备走物品渲染器。原始 Blockbench 文件保留打样的道具供对照。

除你武器和昏昏倒地的微量伤害、认主后禁止玩家施法、拾取等待时间均为本模组玩法。NPC 的魔杖用原主 UUID 绑定。首次配发状态和掉落物 UUID 随 NPC 保存。找回目标只从同一世界的掉落物中选择，玩家持有期间不会从物品栏抽走。非武器仅识别原始掉落实体，进背包再抛出后视为普通物品。

VisualTest 验证黑巫师追捡的魔杖保留原物品数据。GearTest 验证三名友好 NPC 的槽位、默认缴械范围、实际物品拾取、禁止使用、装备存档与重新掉落找回。

## 0.8.0 双手缴械与击退

双手随机、生活物品掉落、击退碰撞与数值是本模组的玩法规则。巡夜巫师副手使用可独立掉落的黄铜提灯方块物品。0.7 旧存档中仍持有原版提灯的巡夜巫师会换装，空手的保持空手。

RecoverGear 在物品离手时分别记录该手的掉落实体和追捡开始时间。寻路选择附近可站立且与掉落物间没有阻挡的位置，卡住后更换接近点。其他使用原版目标选择器的生物被缴械时才挂载找回行为。玩家移动始终由玩家控制。

Knockback 按被击退者的实际移动检测首次接触，先用方块碰撞形状裁剪移动，沿移动段检查生物碰撞箱。碰撞追加伤害可在初击的受伤冷却期间生效。ImpactTest 覆盖墙体、正面撞击、侧方未命中、绕墙找药水、书本回收、原版生物与整叠物品。GearTest 验证双手选择与玩家抢捡。
