# 龙联 Switch 23.6.0 整合包

2026-12-14 构建，面向初代 Switch 系列。使用与本仓库 5a18bc2f0 同提交的 Atmosphère 1.12.3 官方修正版二进制，含配套 fusee。Hekate 6.5.6 和 emummc.kipm 来自 CTCaer，Nyx 1.9.5 简体中文来自 easyworld，英文备份为 bootloader/sys/nyx.bin.en。采用标准内存版。未包含系统固件、个人密钥或虚拟系统分区。

## 换包

1. 关机，先完整备份 SD 卡。若使用分区式虚拟系统，普通文件复制不包含隐藏分区，另行备份该分区。保留原卡的 emuMMC、Nintendo、JKSV、switch/Checkpoint/saves、个人配置与存档。不要格式化或重建分区。
2. 将旧 atmosphere、bootloader 和 config/ultrahand、switch/.overlays 先移到电脑备份。保存旧根目录引导文件、switch/DBI 和同名配置。这样能避免旧的 patches.ini、IPS、主题和开机插件继续加载。自定义启动项、模组和金手指待启动成功后逐项恢复。
3. 将 ZIP 内容直接解压至卡根，确认能看到 payload.bin、bootloader/hekate_ipl.ini 和 atmosphere/package3。使用外部注入器时同步更新所用 payload.bin。压缩包不会创建 emuMMC 或升级系统固件。
4. 在 Hekate 确认 emuMMC 已启用且指向原虚拟系统，再从启动菜单选 **CFW-EMUNAND**。首测建议离线。系统设置版本末尾应为 AMS 1.12.3 和 E。若显示 S，先退出核对启动项。原包的 hosts 和 exosphere 配置已保留，无法保证联网不受限制。
5. 进入相册确认 sphaira 中文显示，按 L 加方向键下打开 Ultrahand。逐项测试 EdiZon、系统模块管理、sys-clk、性能监控和龙联系统工具。打开 DBI 检查中文界面与 USB 连接，最后验证休眠、唤醒及重启。不要用刷写、降级或修改频率来测试菜单是否正常。

## 回退

回退时移开新包文件，再恢复换包前备份。旧包只适用于其支持的系统版本，恢复文件不会降级系统。

## 迁移范围

- Full 保留旧包全部 NRO 和 OVL 路径，包括龙联自定义菜单及辅助程序、NTP 校时、存档工具、商店和播放器。保留原有悬浮菜单按键、排序、主题设置和音效。第三方服务、硬件工具、旧版辅助程序及休眠尚待实机验证。
- 更新 Ultrahand 2.6.5 及配套加载器、语言与更新资源。保留汉化分支的四个插件及简繁语言文件，已逐字节比对。相册默认 sphaira 1.1.3，原版 hbmenu 3.6.1 存放在 switch/hbmenu.nro。
- DBI 921 取自 DBIPatcher v0.0.123，简体中文表已直接启用。新发布的中文表与基线文件哈希一致，主程序有变化。
- Full 用 sys-patch 1.6.3.0 替代旧静态补丁，随 CFW 启动，真实系统 CFW 也会加载。未验证旧补丁所有功能等效。已移除旧启动项中的 kip1patch 参数。不要混用旧补丁。未修改原始整合包。

## Tesla 中文修复

Ultrahand 2.6.5 从 switch/.overlays/lang/zh-cn.json 读取列表名称。构建时按插件内置名称检查五个条目。EdiZon 内部独立读取主机语言，中文包将其 en.json 也设为简体中文，繁体语言文件保持原样。新版 Full 已包含这些文件。

## 相册兼容性修复

构建时按 sphaira 1.1.3 的 MOD0 检查规则验证全部 NRO 的 ABI 版本至少为 1。这项检查不能代替实机运行。

- 旧 0reboot_to_payload 1.2 换成龙联“关机与重启”，源码在 power.c。L 选择关机，R 选择重启，松开后 A 确认，B 退出。程序内提示为英文。使用系统电源服务，重启目标取决于硬件和 Atmosphère 配置，续航版、Lite 和 OLED 按硬件启动链重启。
- Tencent switcher GUI 使用 gzk47 重编译的 0.1.2。按原作者建议，按住 R 启动游戏进入完整应用模式，避免相册小程序模式。检查界面时直接退出，无需更改主机区域。

## 复现

在仓库根目录使用 Python 3.11 以上和 curl.exe 运行以下命令。电源工具需要 Windows devkitPro、devkitA64、libnx 和 Switch 工具，默认路径为 C:/devkitPro，本次使用 libnx 4.12.0。

```powershell
python -X utf8 ryulink/build.py "$HOME\Desktop\龙联大气层整合包\Atmosphere\23.5.0\AMS1.12.2-Stable-v261112"
```

baseline.json 固定旧包文件清单，assets.json 固定下载链接和 SHA-256。输出在 build/ryu236，仅生成完整版 ZIP、SHA256SUMS.txt 和 Full 对照表 migration.csv。构建会检查旧包、下载文件、主要版本、压缩包路径及内容。实际运行兼容性需要在目标机器上确认。
