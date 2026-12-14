"""Assemble the full SD-root ZIP from the audited Longlian 23.5.0 tree."""
import os
import csv
import hashlib
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

here = Path(__file__).resolve().parent
out = here.parent / 'build/ryu236'
cache = out / 'assets'
cache.mkdir(parents=True, exist_ok=True)
old = Path(sys.argv[1]).resolve()
lock = json.loads((here/'assets.json').read_bytes())


def check(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


for name, (url, digest) in lock.items():
    f = cache/name
    if not f.exists():
        subprocess.run(['curl.exe', '-fsSL', '--retry', '3', url, '-o', str(f)], check=True)
    check(sha(f.read_bytes()) == digest, name)


def files(name):
    check(name in lock, name)
    with ZipFile(cache/name) as z:
        return {key: z.read(key) for key in z.namelist() if not key.endswith('/')}


def nacp(data):
    check(data[16:20] == b'NRO0', 'NRO header')
    a = int.from_bytes(data[24:28], 'little')
    check(data[a:a+4] == b'ASET', 'ASET header')
    return a + int.from_bytes(data[a+24:a+32], 'little')


def version(data):
    v = nacp(data) + 0x3060
    return data[v:v+16].split(b'\0')[0].decode()


base = {p.relative_to(old).as_posix(): p.read_bytes() for p in old.rglob('*') if p.is_file()}
inventory = {k: sha(v) for k, v in sorted(base.items())}
check(inventory == json.loads((here/'baseline.json').read_bytes()), '23.5.0 文件与基线不一致')
ams = files(next(k for k in lock if k.startswith('atmosphere-')))
hek = files('hekate_ctcaer_6.5.6_Nyx_1.9.5.zip')
payload = hek.pop('hekate_ctcaer_6.5.6.bin')
check(payload == hek['bootloader/update.bin'] == (cache/'hekate_ctcaer_6.5.6.bin').read_bytes(), 'Hekate')
nyx = 'bootloader/sys/nyx.bin'
cn = files('hekate_ctcaer_6.5.6_Nyx_1.9.5_sc.zip')
check(cn[nyx] == base[nyx], 'Nyx CN')
ipl = 'bootloader/hekate_ipl.ini'
sd = {k: v for k, v in base.items() if not k.startswith(('atmosphere/kip_patches/', 'atmosphere/exefs_patches/', 'bootloader/sys/'))
      and k != 'bootloader/patches.ini'}
sd.update(ams)
sd.update(hek)
sd[nyx+'.en'] = hek[nyx]
sd[nyx] = cn[nyx]
sd['payload.bin'] = sd['atmosphere/reboot_payload.bin'] = payload
sd['bootloader/payloads/fusee.bin'] = (cache/'fusee.bin').read_bytes()
sd[ipl] = b''.join(line for line in sd[ipl].splitlines(True) if not line.startswith(b'kip1patch='))


def build_power():
    dkp = Path(os.environ.get('DEVKITPRO', 'C:/devkitPro'))
    work = out/'power'
    work.mkdir(exist_ok=True)
    env = dict(os.environ, DEVKITPRO=dkp.as_posix())
    def run(tool, *args):
        subprocess.run([str(dkp/tool), *args], cwd=work, env=env, check=True)
    (work/'power.c').write_bytes((here/'power.c').read_bytes())
    run('devkitA64/bin/aarch64-none-elf-gcc.exe', '-O2', '-Wall', '-Werror',
        '-march=armv8-a+crc+crypto', '-mtp=soft', '-fPIE', '-D__SWITCH__',
        '-I'+str(dkp/'libnx/include'), '-L'+str(dkp/'libnx/lib'),
        '-specs='+str(dkp/'libnx/switch.specs'), 'power.c', '-lnx', '-o', 'power.elf')
    run('tools/bin/nacptool.exe', '--create', 'Power', 'RyuLink', '1.0.0', 'power.nacp')
    # Windows nacptool uses the local code page. NACP requires UTF-8.
    meta = bytearray((work/'power.nacp').read_bytes())
    title = '关机与重启'.encode().ljust(512, b'\0')
    author = 'RyuLink  |  L 关机  R 重启  A 确认'.encode().ljust(256, b'\0')
    meta[:0x3000] = (title + author) * 16
    (work/'power.nacp').write_bytes(meta)
    run('tools/bin/elf2nro.exe', 'power.elf', 'power.nro', '--nacp=power.nacp',
        '--icon='+str(here.parent/'troposphere/reboot_to_payload/reboot_to_payload.jpg'))
    return (work/'power.nro').read_bytes()


sd['switch/reboot_to_payload.nro'] = build_power()
sd['switch/tencent-switcher-gui.nro'] = (cache/'tencent-switcher-gui.nro').read_bytes()
sd['switch/hbmenu.nro'] = ams['hbmenu.nro']
sd['hbmenu.nro'] = sd['switch/sphaira/sphaira.nro'] = files('sphaira.zip')['switch/sphaira/sphaira.nro']
sd['switch/DBI/DBI.nro'] = (cache/'DBI.nro').read_bytes()
sd['switch/DBI/translation.bin'] = sd['switch/DBI/translation.bin.cn'] = (cache/'translation_zhcn.bin').read_bytes()
for k, v in files('sdout.zip').items():
    if not k.startswith(('atmosphere/exefs_patches/', 'config/ultrahand/sounds/')):
        sd[k] = v
sd.update(files('sys-patch-v1.6.3.0.zip'))
# Ultrahand 2.6.5 looks up NACP titles in .overlays/lang/<code>.json.
lang = 'switch/.overlays/lang/'
names = {
    'EdiZon': '金手指',
    'ovl-sysmodules': '系统模块管理',
    'sys-clk': '超频管理',
    'StatusMonitor': '性能监控',
    'sys-patch': '系统补丁',
}
titles = set()
for path, data in sd.items():
    if path.startswith('switch/.overlays/') and path.endswith('.ovl') and not path.endswith('/ovlmenu.ovl'):
        pos = nacp(data)
        titles.add(data[pos:pos+512].split(b'\0')[0].decode())
check(titles == names.keys(), f'Unmatched overlay names: {titles ^ names.keys()}')
sd[lang+'zh-cn.json'] = (json.dumps(names, ensure_ascii=False, indent=4)+'\n').encode()
# EdiZon reads the console language independently of Ultrahand.
sd[lang+'EdiZon/en.json'] = sd[lang+'EdiZon/zh-Hans.json']
for archive in ['sys-clk.zip', 'StatusMonitor.zip', 'EdiZon.zip', 'ovl-sysmodules.zip']:
    for k, v in files(archive).items():
        if k.endswith(('.ovl', '.nro', 'exefs.nsp', 'zh-Hans.json', 'zh-Hant.json')):
            target = 'switch/sys-clk-manager.nro' if k == 'switch/sys-clk/sys-clk.nro' else k
            check(sd[target] == v, target)
for key, expected in [('hbmenu.nro','1.1.3'), ('switch/DBI/DBI.nro','921'),
                      ('switch/.overlays/ovlmenu.ovl','2.6.5'), ('switch/hbmenu.nro','3.6.1')]:
    check(version(sd[key]) == expected, key)
check(b'key_combo=L+DDOWN' in sd['config/ultrahand/config.ini'] and
      b'default_lang=zh-cn' in sd['config/ultrahand/config.ini'], 'Ultrahand config')
check(all(k in sd for k in base if k.endswith(('.nro','.ovl','.bin','.json'))), 'Missing legacy file')
for k in sd:
    if k.endswith('.json'):
        json.loads(sd[k])


def pack(data):
    dest = out / 'RyuLink-23.6.0-AMS1.12.3-Full.zip'
    check(len(set(k.lower() for k in data)) == len(data), 'FAT path collision')
    check(b'emummcforce=1' in data[ipl] and b'kip1patch=' not in data[ipl], ipl)
    for line in data[ipl].decode().splitlines():
        if line.startswith(('pkg3=', 'icon=', 'logopath=')):
            check(line.split('=',1)[1] in data, line)
    with ZipFile(dest.with_suffix('.part'), 'w') as z:
        for k, v in sorted(data.items()):
            check('..' not in PurePosixPath(k).parts and not k.startswith('/') and ':' not in k and '\\' not in k, k)
            z.writestr(ZipInfo(k, (2026,12,14,0,0,0)), v, ZIP_DEFLATED, compresslevel=4)
    with ZipFile(dest.with_suffix('.part')) as z:
        check(set(z.namelist()) == data.keys(), 'ZIP entries')
        for k in data:
            check(z.read(k) == data[k], k)
    dest.with_suffix('.part').replace(dest)
    digest = sha(dest.read_bytes())
    print(dest.name, len(data), digest)
    return digest + '  ' + dest.name + '\n'


with (out/'migration.csv').open('w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f)
    w.writerow(['SD 路径','处理','23.5.0 版本','23.6.0 版本','23.6.0 SHA-256'])
    for k in sorted(base.keys() | sd.keys()):
        action = '新增' if k not in base else '移除' if k not in sd else '保留' if base[k] == sd[k] else '更新'
        versions = [version(d[k]) if k.endswith(('.nro','.ovl')) and k in d else '' for d in (base,sd)]
        w.writerow([k, action, *versions, sha(sd[k]) if k in sd else ''])


def abi_revision(data):
    # Match sphaira 1.1.3 parse_mod0, including the extension count limit.
    mod = int.from_bytes(data[4:8], 'little')
    end = int.from_bytes(data[24:28], 'little')
    if data[mod:mod+4] == b'MOD0':
        for i in range(8):
            pos = mod + 28 + i*12
            if pos+12 > end or data[pos:pos+3] != b'LNY':
                break
            if data[pos:pos+4] == b'LNY2':
                return int.from_bytes(data[pos+4:pos+8], 'little')
    return 0


for path, data in sd.items():
    if path.endswith('.nro'):
        check(abi_revision(data) >= 1, 'Old libnx ABI: '+path)
(out/'SHA256SUMS.txt').write_text(pack(sd), encoding='ascii')
