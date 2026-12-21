# MC 魔法整合包

[杖木说明](outputs/biomes/vegetation/trees/README.md) · [第二批资产说明](outputs/collections/folio/README.md)

仓库提供可编辑模型、贴图、动画数据、法术素材和构建源码。成品预览和压缩包只在本地生成，未随仓库分发。下文命令用于本地构建与测试。

先查原著，再查官方补充和授权衍生作品，两者都未覆盖的内容才自行设计。详见 AGENTS.md。现有资产已接入 Minecraft Java 1.20.1 Forge 试玩版。

| 目录 | 内容 |
| --- | --- |
| outputs/entities | creatures 生物、hostile 敌对生物、mounts 坐骑、npc 村民 |
| outputs/blocks | brewing 酿造、herbology 草药、wood 木材、decor 装饰 |
| outputs/biomes | vegetation/trees 下按树种和树形编号存放 |
| outputs/buildings | 建筑预留 |
| outputs/items | wands 魔杖、transport 扫帚、food 饮品、festive 烟花、ingredients 药材、potions 药剂 |
| outputs/spells | combat 战斗法术、patronus 守护神 |
| outputs/collections | 资产清单和说明，本地生成的预览与打包文件不纳入 Git |

当前版本为阿瓦达 V、星鹿 V3、夜骐 V2 和深铁圆腹坩埚。第二批映射位于 work/folio/paths.json，models.json 的模型路径相对于 outputs 或解压后的 folio。如有完整本地预览，可运行 python -B work/catalog.py 更新中文目录并校验压缩包。

## 本地构建

开发环境为 Windows、Python 3.12、Node.js 和 Microsoft Edge。在仓库根目录执行以下命令。

```powershell
npm.cmd ci --prefix work
python -m pip install -r requirements.txt
python -m pip install --target work/v3/deps imageio-ffmpeg==0.8.2
New-Item -ItemType Directory -Force work/v5/frames | Out-Null
```

## 模型开发记录


嗅嗅 V1 参照用户提供的两张图制作，后续需改善躯干偏方、毛发层次不足、动作机械，突出圆软腹部、绒毛和机敏偷看的神态。检查爪子持链、重心和链条惯性。仅验证了网页预览，Blockbench 动画与游戏内效果待验证。

work 存放生成脚本、依赖与测试帧，outputs 存放资产和本地生成的预览。所有脚本从项目根目录运行。

## 杖木

```powershell
python -B work/trees/build.py
node work/trees/test.cjs
python -B work/trees/release.py
```

## 基础魔杖

```powershell
python -B work/build.py
node work/test.cjs
```

## 阿瓦达索命

work/v3、work/v4 保存现版和其他法术依赖的骨架、音频工具、森林和烟雾素材。请保留。强度参数位于 work/v5/motion.js。

```powershell
python work/v5/score.py
python work/v5/build.py
node work/v5/render.cjs full
python work/v5/movie.py
```

## 守护神

```powershell
python work/astral_stag_v3/build.py
python work/astral_stag_v3/verify.py
python work/astral_stag_v3/check_stride.py
node work/astral_stag_v3/render.cjs full
python work/astral_stag_v3/finish.py
```

## 夜骐

```powershell
python work/thestral_v2/build.py
python work/thestral_v2/verify.py
node work/thestral_v2/render.cjs
node work/thestral_v2/render.cjs full
python work/thestral_v2/finish.py
python -B work/share_html/pack.py
```

## 魔法图鉴

```powershell
New-Item -ItemType Directory -Path work/folio/frames -Force | Out-Null
python -B work/folio/build.py
python -B work/folio/pack.py
python -B work/folio/duel.py
python -B work/folio/verify.py
node work/folio/test.cjs
node work/folio/test.cjs disarm stun
node work/folio/movie.cjs
python -B work/folio/movie.py
node work/folio/showcase.cjs
python -B work/folio/showcase.py
python -B work/folio/release.py
node work/folio/offline.cjs
```

## 原创生物 yueyue怪

[模型与动画说明](outputs/entities/creatures/yueyue/README.md)。该生物按用户草图和体形修正制作。脚本从项目根目录运行，复用 work/thestral_v2 的节点和动画导出代码。

```powershell
python -B work/yueyue/build.py
python -B work/yueyue/verify.py
python -B work/yueyue/pack.py
node work/yueyue/test.cjs movie
python -B work/yueyue/release.py
```

## 月夜 · 四种实体

[月痴兽](outputs/entities/creatures/mooncalf/README.md)、[蒲绒绒](outputs/entities/creatures/puffskein/README.md)、[狼人](outputs/entities/hostile/werewolf/README.md)和[黑巫师](outputs/entities/hostile/dark_wizard/README.md)各自包含四段动画。每种实体分别存放模型、贴图、动画和设定出处。GLB 默认收起长舌和施法闪光，Blockbench 的编辑视图保留展开部件，播放待机即可查看收起状态。

从仓库根目录运行以下命令。复用 work/folio、work/thestral_v2 的导出组件，离线预览和视频另需本机 Three.js、Puppeteer、Edge 和 FFmpeg。四格视频为便于比较，统一将代表动作放映为 4 秒。原始时长见各模型的 asset.json。

```powershell
python -B work/moonlit/build.py
python -B work/moonlit/pack.py
node work/moonlit/test.cjs movie
python -B work/moonlit/release.py
python -B work/catalog.py
```


## 侏儒蒲

[粉色](outputs/entities/creatures/pygmy_puff/pink/README.md)和[紫色](outputs/entities/creatures/pygmy_puff/purple/README.md)使用独立贴图和骨骼动画。对比预览同时读取普通蒲绒绒的 GLB，使用同一台相机显示三只生物。以下命令在普通蒲绒绒完成构建后运行。

```powershell
python -B work/moonlit/build.py pygmy_puff_pink pygmy_puff_purple
python -B work/moonlit/pygmy_pack.py
node work/moonlit/pygmy_test.cjs
python -B work/moonlit/pygmy_pack.py release
python -B work/catalog.py
```


## 魔杖工坊

[部件与接入说明](outputs/items/wands/modular/README.md)。工坊复用基础杖木参数和三套新增木板的颜色。以下命令生成本地离线工坊，遍历检查所有组合，保存三套示例并重新载入检查贴图与骨骼动画。网页、截图、压缩包只用于本地预览。

```powershell
python -B work/wands/build.py
node work/wands/test.cjs
node work/wands/verify.cjs
python -B work/wands/build.py release
python -B work/catalog.py
```

## Minecraft Java 1.20.1 · Forge 模组 0.12.0 试玩版

新增火灰蛇、霍克拉普、流液草、两耳草、毒触手与魔鬼网。生物目录提供可编辑的 Blockbench 模型和带动画的 GLB。魔鬼网的分支模型与动作路径见 [devils_snare](outputs/blocks/herbology/devils_snare)。JAR 与离线预览仅在本地生成。

[游戏内操作](outputs/mods/1.20.1/使用说明.md) · [Forge 构建和测试](work/mod/README.md)
