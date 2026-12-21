# MC 魔法整合包

[杖木说明](outputs/biomes/vegetation/trees/README.md) · [第二批资产说明](outputs/collections/folio/README.md)

仓库提供可编辑模型、贴图、动画数据、法术素材和构建源码。成品预览和压缩包只在本地生成，未随仓库分发。下文命令用于本地构建与测试。

先查原著，再查官方补充和授权衍生作品，两者都未覆盖的内容才自行设计。详见 AGENTS.md。当前为资产制作阶段，尚未接入 Minecraft。

| 目录 | 内容 |
| --- | --- |
| outputs/entities | creatures 生物、hostile 敌对生物、mounts 坐骑、npc 村民 |
| outputs/blocks | brewing 酿造、wood 木材 |
| outputs/biomes | vegetation/trees 下按树种和树形编号存放 |
| outputs/buildings | 建筑预留 |
| outputs/items | wands 魔杖、transport 扫帚、food 饮品、festive 烟花 |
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

## 魔杖和拾金松狸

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
