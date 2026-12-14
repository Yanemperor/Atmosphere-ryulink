# 龙联大气层 · RyuLink Atmosphère

**简体中文** · [English](README.en.md) · [下载完整版](https://github.com/Yanemperor/Atmosphere-ryulink/releases/tag/ryulink-23.6.0-ams1.12.3) · [安装与回退](ryulink/README.md)

龙联大气层是面向初代 Nintendo Switch 系列的中文整合包。它将 Atmosphère、中文引导菜单、相册工具和游戏内悬浮菜单放在同一个 SD 卡目录中。已有 23.5.0 龙联整合包的用户可以沿用原来的快捷键和菜单顺序。

| 系统目标 | 大气层 | 启动与图形菜单 | 相册 | 悬浮菜单 |
| --- | --- | --- | --- | --- |
| HOS 23.6.0 | Atmosphère 1.12.3 | Hekate 6.5.6 · Nyx 1.9.5 简体中文 | sphaira 1.1.3 | Ultrahand 2.6.5 |

## 从哪里开始

- **启动虚拟系统**　进入 Hekate，确认 emuMMC 已启用并指向原有虚拟系统，选择 `CFW-EMUNAND`。进入系统设置后，版本末尾的 `E` 表示虚拟系统，`S` 表示真实系统。
- **打开相册**　默认进入 sphaira。需要完整应用模式时，按住 **R** 启动游戏，直到菜单出现。原版 hbmenu 3.6.1 保留在 `switch/hbmenu.nro`。
- **游戏内打开 Tesla 菜单**　同时按 **L + 方向键下**。龙联系统工具还提供 NTP 校时、启动项选择、重启和关机。

## 悬浮插件

| 中文菜单 | 插件 | 功能 |
| --- | --- | --- |
| 金手指 | EdiZon | 查看当前游戏的程序 ID、版本标识和可用金手指 |
| 系统模块管理 | ovl-sysmodules | 查看和管理后台模块 |
| 超频管理 | sys-clk | 查看和配置 CPU、GPU 与内存频率 |
| 性能监控 | Status Monitor | 查看负载、温度和频率，同时按下左右摇杆退出 |
| 系统补丁 | sys-patch 1.6.3.0 | 查看补丁状态，模块随自定义系统启动 |

## 相册应用

| 用途 | 工具 |
| --- | --- |
| 文件管理与 USB 传输 | DBI 921 简体中文、Haze、N-Xplorer、Goldleaf |
| 存档备份与恢复 | JKSV、Checkpoint、DBI |
| 系统维护 | Daybreak、DeepSea Toolbox、SwitchTime、Ultrahand Reload |
| 安装与打包 | Awoo Installer、TinWoo、hacBrewPackLZ |
| 游戏与媒体 | EdiZon、sys-clk Manager、NX Activity Log、wiliwili |
| 区域与账号 | Tencent Switcher GUI、Linkalho。国行切换工具请用完整应用模式打开 |
| 关机与重启 | 龙联电源工具。按 **L** 选择关机或 **R** 选择重启，松开后按 **A** 确认，**B** 退出 |

## 安装或升级

1. 从 [Release 附件](https://github.com/Yanemperor/Atmosphere-ryulink/releases/tag/ryulink-23.6.0-ams1.12.3) 下载 **RyuLink-23.6.0-AMS1.12.3-Full.zip**。GitHub 自动生成的 Source code 只包含源码。
2. 关机并备份 SD 卡。保留 Nintendo、emuMMC、存档和个人配置。分区式虚拟系统需要单独备份隐藏分区。
3. 按[换包说明](ryulink/README.md)移出旧启动文件、插件和补丁，再把 ZIP 内容解压到 SD 卡根目录。确认根目录下直接可见 `payload.bin`、`atmosphere` 和 `bootloader`。外部注入器也需更新 payload。
4. 首次启动建议离线。确认系统版本和启动目标后，再逐项恢复自己的模组和配置。

> 包内不含任天堂系统固件、个人密钥或虚拟系统镜像。换包不会升级系统或创建 emuMMC。请勿混用旧版静态补丁。全部 25 个 NRO 已通过 sphaira 的 ABI 版本检查，实际表现仍取决于机型和配置。

## 构建与致谢

[构建说明](ryulink/README.md#复现) · [下载来源与 SHA-256](ryulink/assets.json) · [龙联电源工具源码](ryulink/power.c)

构建需要原 23.5.0 整合包作为本地输入。感谢 [Atmosphère](https://github.com/Atmosphere-NX/Atmosphere)、[Hekate](https://github.com/CTCaer/hekate)、[Nyx 汉化](https://github.com/easyworld/hekate)、[Ultrahand](https://github.com/ppkantorski/Ultrahand-Overlay)、[sphaira](https://github.com/NaGaa95/sphaira)、[DBIPatcher](https://github.com/rashevskyv/DBIPatcher) 和各插件作者。Atmosphère 的许可、例外条款与完整署名见[上游说明](README.upstream.md)和 [LICENSE](LICENSE)。第三方组件遵循各自的许可。
