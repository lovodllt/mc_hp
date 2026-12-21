# Minecraft Java 1.20.1 · Forge 47.4.20

从项目根目录构建，产物在 outputs/mods/1.20.1。项目读取 E 盘 PCL 的 .minecraft、Java 17 和已安装的相同游戏版本、Forge 运行库。可用环境变量 MC_HOME 指向 .minecraft，MC_FORGE_TEMPLATE 指向 versions 下已安装的同版 Forge 实例名。模板只提供版本描述、依赖清单和校验过的原版客户端。另需 javac、Python、Pillow、NumPy、Edge、Puppeteer 和 work/v3/deps 下的 FFmpeg。

```powershell
python -B work/mod/prepare.py
node work/mod/export.cjs
python -B work/mod/assets.py
python -B work/mod/build.py jar
python -B work/mod/test.py
python -B work/mod/release.py
```

prepare.py 把本机已有 Forge 客户端、SRG 和 MCP 映射转为源码用的 Yarn 命名，ForgeAccess.java 仅向编译器反映 Forge 已提供的两项访问权限。build.py 编译 Java 17 字节码，用 Tiny Remapper 转回 SRG。映射、编译辅助类、启动器和游戏本体均不随模组分发。运行时只需 Forge。

export.cjs 从本地魔杖工坊生成 135 套组合。assets.py 转换 Blockbench 贴图、骨骼、动画和树形。content.py 负责本批工具、木材、装饰和药草的像素纹理、方块几何、标签、掉落与合成。制杖 UI 由 src/WorkshopClient.java 绘制，服务端 Bench.java 验证并扣料。

test.py 在 work/mod/cache/play 创建独立测试世界，再复制一份测试玩法。重复完整测试前先把上次的临时 play 目录移到回收站。测试专用 jar 含 probe 目录的自动操作代码，只用于这个临时目录。release.py 验证日志、资源、正式 jar 和测试包共有文件一致性，然后复制正式包到新 Forge 实例的 mods，并且只在缺少 Workshop 时安装演示存档。已有存档保持原样。截图只保留在本地。
