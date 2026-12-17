# 纯色瞄准

纯色瞄准是《坦克世界》准星模组，覆盖街机、狙击和火炮战略模式。当前版本 **V4.7.3(2.4.2.2)** 适配《坦克世界》**国服 2.4.2.2**。 [下载与发布说明](<https://github.com/itkzj/solid-color-reticle/releases/tag/V4.7.3(2.4.2.2)>)

## 功能

- **街机与狙击**显示装填倒计时、血量、弹药和瞄准点的等效装甲。穿透概率为客户端估算值，击穿提示随概率渐变，跳弹显示紫色。普通准星保留游戏内的标记样式设置。狙击倍率显示在顶部，射界标尺两侧箭头的间距随倍率变化。
- **火炮战略模式**显示距离、视野高度、炮弹飞行时间、散布点阵和溅射范围。弹道被障碍物截断时，飞行时间按客户端预测的碰撞点计算。关闭溅射范围后，仍显示炮弹飞行时间和视野高度。
- **ModMenu 设置**提供最小落弹环、穿深计算、发光大十字、射界标尺、火炮溅射范围和「使用游戏默认瞄准环」六个开关。前五项默认开启。开启原版瞄准环后，实时环和已启用的最小落弹环使用原版样式，火炮模式恢复原版散布点阵。关闭穿深计算后，发光大十字沿用游戏的穿透提示颜色。未安装 ModMenu 时使用默认配置。
- **发光大十字**的大小可调至 5%–200%，默认 100%。离中心距离可调至 0%–100%，默认 5%。0% 对应炮口准星中心，100% 对应画面短边的三分之一。调整大小时，光刃以内端为支点缩放。
- **装填提示**在中文客户端装填完成时显示 `Ready`。单发车显示一项装填时间，弹夹车同时显示整夹装填时间和发间装填时间。

## 在 Windows 上构建

准备 Python 3、国服 2.4.2.2 客户端和一个工具目录。按以下相对路径放置构建依赖。

```text
jre/jdk-21.0.13+9-jre/bin/java.exe   Java 21
flex/lib/compc.jar                   Apache Flex SDK 4.16.1
flex/lib/mxmlc.jar
flex/frameworks/
playerglobal32_0.swc                 Flash Player API 编译外部库
extlib/battleCrosshairsApp.swc        与客户端匹配的准星编译外部库
python27/python.exe                  Python 2.7，用于生成游戏加载的字节码
```

从目标客户端的 `res/packages/gui-part1.pkg` 提取 `gui/flash/battleCrosshairsApp.swf`，使用 FFDec 的 `-swf2swc <输出 SWC> <输入 SWF>` 命令生成编译外部库。构建器会核对库内准星主程序的字节码。库保存在其他目录时，可用 `--crosshair-library <路径>` 指定。

在仓库根目录运行下列命令，将前两个参数替换为游戏的 `res/packages` 目录和你的工具目录。请在仓库之外选择一个尚未存在的输出 ZIP 路径。

```powershell
python build_tools/build_local.py "D:/Games/World_of_Tanks_CN/res/packages" "D:/wot-build-tools" "../solid-color-reticle-V4.7.3(2.4.2.2).zip"
```

当前 V4.7.3(2.4.2.2) 安装包随带 Aslain ModMenu v2.1.22 和 OpenWG Gameface v1.2.2。每次构建都会从 GitHub 查询并下载 [Aslain ModMenu](https://github.com/Aslain/modmenu/releases/latest) 最新正式版，同时从 GitLab 下载已验证的 [OpenWG Gameface v1.2.2](https://gitlab.com/openwg/wot.gameface/-/releases/v1.2.2)。构建需要联网，下载或校验失败时会停止生成安装包。如果日后 ModMenu 提高 Gameface 的最低版本要求，需更新构建器固定的 Gameface 版本。

## 安装与卸载

### 安装方法

1. 退出游戏，从 [GitHub Releases](https://github.com/itkzj/solid-color-reticle/releases) 下载与当前游戏版本匹配的纯色瞄准安装 ZIP。从旧版本升级时，先从 `mods/2.4.2.1/` 移出旧的 `solid_color_reticle_*.wotmod`，再按下一步安装到 `mods/2.4.2.2/`。
2. 将 ZIP 解压到游戏根目录，保留压缩包里的 `mods` 目录结构。已有兼容的 Aslain ModMenu 和 OpenWG Gameface 时，可以只将 ZIP 里的 `solid_color_reticle_*.wotmod` 复制到 `mods/<当前游戏版本>/`。同一个依赖只保留一个版本。
3. 启动游戏，在车库打开 ModMenu，选择「纯色瞄准」。保存设置后，从下一场战斗生效。

### 卸载方法

退出游戏，从安装时使用的 `mods/<游戏版本>/` 目录移除 `solid_color_reticle_*.wotmod`。如果 Aslain ModMenu 或 OpenWG Gameface 是随本模组安装的，且没有其他模组使用，可一并移除相应的 `aslain.modmenu_*.wotmod` 或 `net.openwg.gameface_*.wotmod`。

## 许可

本仓库提供源码和本机构建脚本。构建时从玩家本机客户端读取原版 SWF，再加入项目编译的代码。项目源码采用 GPL-3.0-or-later，客户端资源的权利归各自权利人所有。[许可证正文](COPYING)

安装包原样附带 Aslain 发布的 ModMenu 和 OpenWG 发布的 Gameface。Gameface 的 MIT 许可证随 ZIP 一起提供。[Aslain 分发条款](https://github.com/Aslain/modmenu#license) · [OpenWG 许可证](https://gitlab.com/openwg/wot.gameface/-/blob/v1.2.2/LICENSE)
