# MC 魔法整合包

本仓库包含魔杖、嗅嗅、坩埚等 Blockbench 模型与阿瓦达索命的独立特效原型。目前尚未打包为 Minecraft 模组。

## 快速预览

下载仓库后，在浏览器打开 [V5 互动施法](outputs/spells/Avada_V.html)、[嗅嗅动画](outputs/Niffler.html) 或 [第一批模型](outputs/preview.html)。也可以直接播放 [V5 视频](outputs/spells/Avada_V.mp4)。

## 本地构建

仅查看预览无需安装依赖。开发环境为 Windows、Python 3.12、Node.js 和 Microsoft Edge。在仓库根目录执行以下命令。

```powershell
npm.cmd ci --prefix work
python -m pip install -r requirements.txt
python -m pip install --target work/v3/deps imageio-ffmpeg==0.8.2
New-Item -ItemType Directory -Force work/v3/frames,work/v4/frames,work/v5/frames | Out-Null
```

## 模型开发记录


嗅嗅 V1 参照用户提供的两张图制作，后续需改善躯干偏方、毛发层次不足、动作机械，突出圆软腹部、绒毛和机敏偷看的神态。检查爪子持链、重心和链条惯性。仅验证了网页预览，Blockbench 动画与游戏内效果待验证。

work 存放生成脚本、依赖与测试帧，outputs 存放模型和预览。所有脚本从项目根目录运行。
法术 01 阿瓦达索命：网页预览 outputs/spells/Avada.html，源码 work/avada.html。运行 node work/spell.cjs 构建并采样，python work/spell_gif.py 导出 GIF。尚未接入 MC。
阿瓦达 II：work/curse.js，依次运行 python work/assemble.py、node work/curse.cjs、python work/curse_gif.py。输出 outputs/spells/Avada_II.html 与 GIF。
## 阿瓦达索命 III · 蛇影

成品在 outputs/spells/Avada_III.html、Avada_III.mp4、Avada_III.gif。原速 4.8 秒。浏览器打开 HTML，点击施放键瞄准中央，直接点击画面可改变落点。慢放和时间轴预览静音。

源码在 work/v3。hall.js 绘制场景与地面光，rig.js 控制关节与魔杖，spirits.js 绘制蛇和骷髅，fx.js 编排时序，score.py 生成双声道音效。采用 Three.js 计算骨骼变换和 Canvas 绘制，沿用 work/curse.js 内的模型定义。当前为独立视觉原型。

从仓库根目录运行以下命令。
```powershell
python work/v3/score.py
python work/v3/build.py
node work/v3/render.cjs full
python work/v3/movie.py
```
## 阿瓦达索命 IV · 幽林

此版将 V3 的图形化蛇和骷髅改成烟雾残影，用暗林、石灯和雾光替换大厅。保留 V3 原有的动作骨架、交互与 4.8 秒音效。蛇形由曲线生成，头骨从三维隐式表面提取深度和光照。两者经多层流动噪声预渲染成序列帧，在网页实时叠加。这是视觉预览，尚未对接游戏渲染器。

主项目目录下依次运行以下命令。共用 v3 的基础模型、音效、渲染脚本与 ffmpeg 依赖。
```powershell
python work/v4/specter.py
python work/v4/build.py
node work/v4/render.cjs full
python work/v4/movie.py
```
成品位于 outputs/spells/Avada_IV.html、Avada_IV.mp4 和 Avada_IV.gif。
## 阿瓦达索命 V · 蛇形闪电

工作目录为 work/v5，保留旧版。独立效果原型。双手引导和大量绿光汇聚替换了 V4 的具象蛇头，蛇形由高速弯折的电弧表现。打中人形靶后产生爆闪，随后烟雾头骨从目标位置飞出。点空处仅有落点闪光。

motion.js 里 spellProfile(strength) 的归一化强度取 0 到 1。前摇秒数为 0.44 + 2.46 × 强度，挥杖幅度系数为 0.22 + 0.78 × 强度。阿瓦达用 1。音轨、时间轴和导出脚本按本次满强度固定，改配其他法术时需相应调整。弹道飞行时间独立为 8/60 秒。

主版本 Avada_V.mp4 为 1536 × 864、60 fps、5.8 秒。Avada_V_slow.mp4 是无声的四分之一速度局部回放。Avada_V.html 为内嵌音效的离线演示，点画面可以瞄准，施放按钮回到靶心，慢放和拖动时间轴时静音。

在项目根目录依次运行以下命令。复用 work/v3 的几何骨架、前端模板和 ffmpeg，沿用 work/v4 的林地和烟雾头骨序列。
```powershell
python work/v5/score.py
python work/v5/build.py
node work/v5/render.cjs full
python work/v5/movie.py
```

