# RyuLink Atmosphère · 龙联大气层

[简体中文](README.md) · **English** · [Download the full package](https://github.com/Yanemperor/Atmosphere-ryulink/releases/tag/ryulink-23.6.0-ams1.12.3)

RyuLink bundles Atmosphère, a Simplified Chinese boot menu, homebrew apps and in-game overlays for the original Nintendo Switch family. It keeps the shortcuts and menu order from the 23.5.0 package. The package defaults to Simplified Chinese.

| Target system | Custom firmware | Boot menu | Album | Overlay menu |
| --- | --- | --- | --- | --- |
| HOS 23.6.0 | Atmosphère 1.12.3 | Hekate 6.5.6 · Nyx 1.9.5 | sphaira 1.1.3 | Ultrahand 2.6.5 |

## Getting started

- **Boot emuMMC** — In Hekate, confirm that emuMMC is enabled and points to your existing setup. Choose `CFW-EMUNAND`. In System Settings, the version suffix `E` indicates emuMMC and `S` indicates sysMMC.
- **Open Album** — Album launches sphaira. For full application mode, hold **R** while starting a game until the menu opens. The original hbmenu 3.6.1 is available at `switch/hbmenu.nro`.
- **Open the Tesla overlay** — Press **L + D-pad Down** in a game. RyuLink system tools also provide NTP time sync, boot entry selection, restart and shutdown.

## In-game overlays

| Menu label | Plugin | What it does |
| --- | --- | --- |
| 金手指 | EdiZon | Shows the program ID, build ID and available cheats |
| 系统模块管理 | ovl-sysmodules | Lists and manages background modules |
| 超频管理 | sys-clk | Displays and configures CPU, GPU and memory clocks |
| 性能监控 | Status Monitor | Shows load, temperatures and clocks. Press both sticks to exit |
| 系统补丁 | sys-patch 1.6.3.0 | Shows patch status. The module starts with custom firmware |

## Homebrew apps

| Task | Included tools |
| --- | --- |
| Files and USB transfers | DBI 921 with Simplified Chinese localization, Haze, N-Xplorer, Goldleaf |
| Save backup and restore | JKSV, Checkpoint, DBI |
| System maintenance | Daybreak, DeepSea Toolbox, SwitchTime, Ultrahand Reload |
| Installation and packaging | Awoo Installer, TinWoo, hacBrewPackLZ |
| Games and media | EdiZon, sys-clk Manager, NX Activity Log, wiliwili |
| Region and account tools | Tencent Switcher GUI, Linkalho. Run Tencent Switcher in full application mode |
| Power controls | Open 关机与重启. Select shutdown with **L** or restart with **R**, release the button and press **A** to confirm. **B** exits |

## Installing or updating

1. Download **RyuLink-23.6.0-AMS1.12.3-Full.zip** from [Release assets](https://github.com/Yanemperor/Atmosphere-ryulink/releases/tag/ryulink-23.6.0-ams1.12.3). GitHub's Source code archives contain only the source tree.
2. Power off and back up the SD card. Keep Nintendo, emuMMC, saves and personal settings. Back up a partition-based emuMMC separately.
3. Move the old `atmosphere`, `bootloader`, `config/ultrahand` and `switch/.overlays` folders to your backup. Extract the ZIP directly to the SD root. Verify that `payload.bin`, `atmosphere` and `bootloader` are at the top level. Update any external injector with the included payload.
4. Start offline and confirm the system version and boot target before restoring personal mods and settings one at a time.

> The package excludes Nintendo system firmware, personal keys and emuMMC images. Installing it does not update the OS or create emuMMC. Keep legacy static patches out of this installation. All 25 NROs passed the sphaira ABI revision check. Hardware and configuration can still affect compatibility.

## Building and credits

Run `python -X utf8 ryulink/build.py "<path to AMS1.12.2-Stable-v261112>"` with Python 3.11+, curl.exe and Windows devkitPro with devkitA64, libnx and Switch tools. The build requires the original 23.5.0 package matching [baseline.json](ryulink/baseline.json). Output goes to `build/ryu236`.

[Asset sources and SHA-256 hashes](ryulink/assets.json) · [Power utility source](ryulink/power.c)

Thanks to [Atmosphère](https://github.com/Atmosphere-NX/Atmosphere), [Hekate](https://github.com/CTCaer/hekate), [Chinese Nyx](https://github.com/easyworld/hekate), [Ultrahand](https://github.com/ppkantorski/Ultrahand-Overlay), [sphaira](https://github.com/NaGaa95/sphaira), [DBIPatcher](https://github.com/rashevskyv/DBIPatcher) and the plugin authors. See the [upstream README](README.upstream.md) and [LICENSE](LICENSE) for Atmosphère credits, terms and exceptions. Third-party components retain their respective licenses.
