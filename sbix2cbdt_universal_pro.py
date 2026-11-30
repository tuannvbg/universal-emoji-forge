#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
 sbix2cbdt_universal_pro.py
 Universal SBIX (Google Noto 3D, Apple, Samsung OneUI) -> Standardized CBDT Pro
 Supports PC & Mobile (Termux) | Version-Aware Cache & Vendor Symbols | GSUB
--------------------------------------------------------------------------------
 Idea & Debug : tuannvbg (https://github.com)
 Code by      : Google Gemini
 Date         : 2026-11-30
================================================================================
"""

import argparse
import gc
import hashlib
import importlib.util
import io
import locale
import math
import os
import platform
import re
import shutil
import ssl
import json
import subprocess
import sys
import sysconfig
import time
import urllib.request
import zipfile
from concurrent.futures import (
    ProcessPoolExecutor,
    ThreadPoolExecutor,
    as_completed,
)

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")


def is_termux_env():
    prefix = os.environ.get("PREFIX", "")
    return "com.termux" in prefix or os.path.exists("/data/data/com.termux")


def ensure_packages():
    if is_termux_env():
        if importlib.util.find_spec("PIL") is None:
            print("📦 [Termux] Installing python-pillow...")
            subprocess.run(["pkg", "install", "-y", "python-pillow"], check=False)
        if importlib.util.find_spec("uharfbuzz") is None:
            print("📦 [Termux] Installing harfbuzz / uharfbuzz...")
            subprocess.run(["pkg", "install", "-y", "harfbuzz", "clang", "pkg-config"], check=False)

    required = {
        "fontTools": "fonttools",
        "PIL": "pillow",
        "uharfbuzz": "uharfbuzz",
    }
    missing = [
        pkg
        for mod, pkg in required.items()
        if importlib.util.find_spec(mod) is None
    ]
    if missing:
        print(f"[*] Installing missing packages: {', '.join(missing)}...")
        pip_cmd = [sys.executable, "-m", "pip", "install", *missing]
        try:
            subprocess.check_call(pip_cmd)
        except subprocess.CalledProcessError:
            subprocess.check_call(pip_cmd + ["--break-system-packages"])


ensure_packages()

from PIL import Image
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables import C_B_D_T_, E_B_D_T_, E_B_L_C_, otTables
from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
from fontTools.ttLib.tables._g_l_y_f import Glyph
from urllib.parse import urlparse
import uharfbuzz as hb


PNGQUANT_WIN_URL = "https://pngquant.org"
NOTO_8_STRIKES = (20, 32, 40, 48, 64, 96, 160, 192)

I18N = {
    "en": {
        "label": "🇺🇸 English",
        "banner": "🚀 UNIVERSAL SBIX (NOTO 3D / APPLE / SAMSUNG) -> CBDT PRO",
        "env": "💻 Env: {env} | CPU: {cores} cores ({w} workers)",
        "loading": "📂 Loading source font: {file}",
        "vendor": "🔍 Detected: {v} | Strikes: {st}px",
        "morx": "🔄 AAT->OT: Converted {n} Apple 'morx' ligatures to 'GSUB'",
        "no_sbix": "❌ Error: Source font does not contain an 'sbix' table!",
        "strike": "🎯 Target: {src}px -> {dst}px ({cnt} bitmaps)",
        "cache": "⚡ Disk Cache: {st} [{bucket}] | pngquant: {pq}",
        "prog": "⚙️  Processing",
        "pack": "🔨 Injecting Latin outlines & packing CBDT/CBLC...",
        "save": "💾 Saving font: {file}",
        "done": "✅ DONE! {sec:.2f}s | {mb:.2f} MB | Cache Hit: {hit}/{tot}",
        "on": "On",
        "off": "Off",
        "p_in": "Input .ttf/.ttc path (Enter for '{default}'): ",
        "p_ms": "Build Ultra HD 8-Strike (20..192px)? [y/N]: ",
        "p_orig": "Keep original vendor font name for browsers? [y/N]: ",
        "p_out": "Output .ttf filename (Enter for '{default}'): ",
        "again": "\n(1) Convert another font  |  (0) Exit\nChoice (1/0): ",
        "bye": "Goodbye!",
    },
    "vi": {
        "label": "🇻🇳 Tiếng Việt (Vietnamese)",
        "banner": "🚀 BỘ CHUYỂN ĐỔI SBIX ĐA NĂNG (NOTO 3D / APPLE / SAMSUNG) -> PRO",
        "env": "💻 Môi trường: {env} | CPU: {cores} nhân ({w} luồng)",
        "loading": "📂 Đang mở font nguồn: {file}",
        "vendor": "🔍 Nhận diện: {v} | Strikes gốc: {st}px",
        "morx": "🔄 AAT->OT: Đã dịch {n} quy tắc 'morx' Apple sang 'GSUB'",
        "no_sbix": "❌ Lỗi: Font đầu vào không có bảng 'sbix'!",
        "strike": "🎯 Mục tiêu: {src}px -> {dst}px ({cnt} ảnh bitmap)",
        "cache": "⚡ Cache ổ đĩa: {st} [{bucket}] | pngquant: {pq}",
        "prog": "⚙️  Đang xử lý",
        "pack": "🔨 Đang nhúng nét chữ Latin & đóng gói CBDT/CBLC...",
        "save": "💾 Đang lưu font: {file}",
        "done": "✅ HOÀN TẤT! {sec:.2f}s | {mb:.2f} MB | Cache Hit: {hit}/{tot}",
        "on": "Bật",
        "off": "Tắt",
        "p_in": "Nhập đường dẫn file .ttf/.ttc gốc (Enter '{default}'): ",
        "p_ms": "Build bản Ultra HD 8-Strike (20..192px)? [y/N]: ",
        "p_orig": "Giữ tên font gốc theo hãng cho trình duyệt? [y/N]: ",
        "p_out": "Nhập tên file .ttf đầu ra (Enter '{default}'): ",
        "again": "\n(1) Chuyển đổi tiếp file khác  |  (0) Thoát\nChọn (1/0): ",
        "bye": "Tạm biệt!",
    },
    "zh": {
        "label": "🇨🇳 中文 (Chinese)",
        "banner": "🚀 通用 SBIX (NOTO 3D / 苹果 / 三星) -> CBDT/CBLC 专业引擎",
        "env": "💻 环境: {env} | CPU: {cores} 核 ({w} 线程)",
        "loading": "📂 正在加载源字体: {file}",
        "vendor": "🔍 识别品牌: {v} | 原始分辨率: {st}px",
        "morx": "🔄 AAT->OT: 已将 {n} 条苹果 'morx' 连字转换为 'GSUB'",
        "no_sbix": "❌ 错误: 源字体不包含 'sbix' 表!",
        "strike": "🎯 目标: {src}px -> {dst}px ({cnt} 位图)",
        "cache": "⚡ 磁盘缓存: {st} [{bucket}] | pngquant: {pq}",
        "prog": "⚙️  处理中",
        "pack": "🔨 正在嵌入拉丁轮廓并打包 CBDT/CBLC 表...",
        "save": "💾 正在保存: {file}",
        "done": "✅ 完成! {sec:.2f}s | {mb:.2f} MB | 缓存命中: {hit}/{tot}",
        "on": "开启",
        "off": "关闭",
        "p_in": "输入源 .ttf/.ttc 路径 (回车默认 '{default}'): ",
        "p_ms": "构建超高清 8-Strike (20..192px) 版本? [y/N]: ",
        "p_orig": "保留原始品牌字体名称供浏览器使用? [y/N]: ",
        "p_out": "输入输出 .ttf 文件名 (回车默认 '{default}'): ",
        "again": "\n(1) 继续转换其他字体  |  (0) 退出\n选择 (1/0): ",
        "bye": "再见！",
    },
    "ru": {
        "label": "🇷🇺 Русский (Russian)",
        "banner": "🚀 УНИВЕРСАЛЬНЫЙ КОНВЕРТЕР SBIX (NOTO 3D / APPLE / SAMSUNG)",
        "env": "💻 Среда: {env} | CPU: {cores} ядер ({w} потоков)",
        "loading": "📂 Загрузка шрифта: {file}",
        "vendor": "🔍 Шрифт: {v} | Исходные страйки: {st}px",
        "morx": "🔄 AAT->OT: Переведено {n} лигатур Apple 'morx' в 'GSUB'",
        "no_sbix": "❌ Ошибка: Таблица 'sbix' не найдена!",
        "strike": "🎯 Цель: {src}px -> {dst}px ({cnt} изображений)",
        "cache": "⚡ Дисковый кэш: {st} [{bucket}] | pngquant: {pq}",
        "prog": "⚙️  Обработка",
        "pack": "🔨 Встраивание контуров латиницы и сборка CBDT/CBLC...",
        "save": "💾 Сохранение: {file}",
        "done": "✅ ГОТОВО! {sec:.2f}с | {mb:.2f} МБ | Кэш: {hit}/{tot}",
        "on": "Вкл",
        "off": "Выкл",
        "p_in": "Путь к исходному .ttf/.ttc (Enter для '{default}'): ",
        "p_ms": "Собрать Ultra HD 8-Strike (20..192px)? [y/N]: ",
        "p_orig": "Сохранить оригинальное имя шрифта для браузеров? [y/N]: ",
        "p_out": "Имя выходного .ttf файла (Enter для '{default}'): ",
        "again": "\n(1) Конвертировать другой шрифт  |  (0) Выход\nВыбор (1/0): ",
        "bye": "До свидания!",
    },
}
def ensure_pngquant_binary():
    sys_bin = shutil.which("pngquant")
    if sys_bin:
        return sys_bin

    if is_termux_env():
        try:
            subprocess.run(["pkg", "install", "-y", "pngquant"], check=True)
            return shutil.which("pngquant")
        except Exception:
            pass

    scripts_dirs = []
    for scheme in (None, f"{os.name}_user"):
        d = (
            sysconfig.get_path("scripts", scheme)
            if scheme
            else sysconfig.get_path("scripts")
        )
        if d:
            scripts_dirs.append(d)

    for d in scripts_dirs:
        if os.path.isdir(d):
            for fname in ("pngquant.exe", "pngquant"):
                cand = os.path.join(d, fname)
                if os.path.isfile(cand):
                    return cand

    if os.name == "nt" and scripts_dirs:
        tdir = next(iter(scripts_dirs))
        os.makedirs(tdir, exist_ok=True)
        texe = os.path.join(tdir, "pngquant.exe")
        try:
            req = urllib.request.Request(
                PNGQUANT_WIN_URL, headers={"User-Agent": "Mozilla/5.0"}
            )
            with urllib.request.urlopen(req, timeout=20) as r:
                zdata = r.read()
            with zipfile.ZipFile(io.BytesIO(zdata), "r") as zf:
                for m in zf.namelist():
                    if m.lower().endswith("pngquant.exe"):
                        with open(texe, "wb") as f:
                            f.write(zf.read(m))
                        return texe
        except Exception:
            pass
    return None


PNGQUANT_BIN = ensure_pngquant_binary()


def get_default_cache_dir(bucket=""):
    base_dir = (
        os.path.expanduser("~/.cache/sbix2cbdt_cache")
        if is_termux_env()
        else ".sbix2cbdt_cache"
    )
    return os.path.join(base_dir, bucket) if bucket else base_dir


def detect_environment():
    cores = os.cpu_count() or 2
    is_android = is_termux_env() or "android" in platform.platform().lower()

    if is_android:
        env_name = f"Mobile Termux ({platform.machine()})"
        workers = max(1, min(4, cores // 2))
    else:
        env_name = f"PC {platform.system()} ({platform.machine()})"
        workers = max(1, cores)
    return env_name, cores, workers, is_android


def detect_lang(user_lang):
    if user_lang in I18N:
        return user_lang
    loc_tuple = locale.getlocale()
    loc = (loc_tuple[0] or os.environ.get("LANG", "")).lower()
    for code in ("vi", "zh", "ru"):
        if loc.startswith(code):
            return code
    return "en"


def show_bar(cur, tot, t0, label):
    pct = (cur / tot * 100) if tot else 100
    cols = shutil.get_terminal_size((80, 20)).columns
    bar_len = 10 if cols < 65 else 20
    filled = int(bar_len * cur // tot) if tot else bar_len
    bar = "█" * filled + "░" * (bar_len - filled)
    dt = max(time.time() - t0, 1e-5)
    spd = cur / dt
    eta = (tot - cur) / spd if spd > 0 else 0
    if cols < 65:
        msg = f"\r{label} [{bar}] {pct:5.1f}% ({cur}/{tot}) {eta:2.0f}s "
    else:
        msg = f"\r{label} [{bar}] {pct:5.1f}% ({cur}/{tot}) ETA:{eta:3.0f}s "
    sys.stdout.write(msg[: max(20, cols - 1)])
    sys.stdout.flush()
    if cur >= tot:
        sys.stdout.write("\n")


def detect_sbix_vendor(font, inp_path=""):
    raw_names = os.path.basename(inp_path).lower() + " "
    orig_version = "Version 2.00"
    if "name" in font:
        for r in font["name"].names:
            try:
                s_val = r.toUnicode()
                raw_names += " " + s_val.lower()
                if r.nameID == 5 and s_val.strip():
                    orig_version = s_val.strip()
            except Exception:
                pass

    sbix = font["sbix"]
    strikes_info = sorted(sbix.strikes.keys())

    if "samsung" in raw_names or "oneui" in raw_names or "one ui" in raw_names:
        vendor = "Samsung One UI Emoji (sbix)"
        orig_family = "Samsung One UI Emoji"
        orig_ps = "SamsungOneUIEmoji"
        copyright_str = "Copyright © Samsung Electronics Co., Ltd. All Rights Reserved."
    elif "joypixels" in raw_names or "emojione" in raw_names:
        vendor = "JoyPixels Emoji (sbix)"
        orig_family = "JoyPixels"
        orig_ps = "JoyPixels"
        copyright_str = "Copyright © JoyPixels Inc. All Rights Reserved."
    elif "whatsapp" in raw_names:
        vendor = "WhatsApp Emoji (sbix)"
        orig_family = "WhatsApp Emoji"
        orig_ps = "WhatsAppEmoji"
        copyright_str = "Copyright © WhatsApp LLC. All Rights Reserved."
    elif "apple" in raw_names or "morx" in font:
        vendor = "Apple Color Emoji (sbix)"
        orig_family = "Apple Color Emoji"
        orig_ps = "AppleColorEmoji"
        copyright_str = "Copyright © Apple Inc. All Rights Reserved."
    elif "noto" in raw_names or "google" in raw_names:
        vendor = "Google Noto Color Emoji 3D (sbix)"
        orig_family = "Noto Color Emoji 3D"
        orig_ps = "NotoColorEmoji3D"
        copyright_str = "Copyright © Google LLC. Licensed under Apache-2.0 / OFL."
    else:
        vendor = "Generic SBIX Color Emoji"
        orig_family = "Color Emoji 3D"
        orig_ps = "ColorEmoji3D"
        copyright_str = "Copyright © Universal Emoji Forge Contributors."

    return {
        "vendor": vendor,
        "orig_family": orig_family,
        "orig_ps": orig_ps,
        "copyright": copyright_str,
        "version": orig_version,
        "strikes": strikes_info,
        "has_gsub": "GSUB" in font,
        "has_morx": "morx" in font,
    }


def make_empty_glyph():
    g = Glyph()
    g.numberOfContours = 0
    g.xMin = g.yMin = g.xMax = g.yMax = 0
    return g


def make_notdef_glyph(upem):
    s = upem / 1000.0
    pen = TTGlyphPen(None)
    pen.moveTo((int(100 * s), 0))
    pen.lineTo((int(100 * s), int(750 * s)))
    pen.lineTo((int(650 * s), int(750 * s)))
    pen.lineTo((int(650 * s), 0))
    pen.closePath()
    pen.moveTo((int(180 * s), int(80 * s)))
    pen.lineTo((int(570 * s), int(80 * s)))
    pen.lineTo((int(570 * s), int(670 * s)))
    pen.lineTo((int(180 * s), int(670 * s)))
    pen.closePath()
    return pen.glyph()
def extract_latin_outlines(target_upm):
    sys_fonts = [
        r"C:\Windows\Fonts\seguiemj.ttf",
        r"C:\Windows\Fonts\seguisym.ttf",
        r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arial.ttf",
        "/system/fonts/NotoSansSymbols-Regular.ttf",
        "/system/fonts/NotoSansSymbols2-Regular.ttf",
        "/system/fonts/RobotoStatic-Regular.ttf",
        "/system/fonts/Roboto-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        os.path.join(
            os.environ.get("PREFIX", ""),
            "share/fonts/TTF/DejaVuSans.ttf",
        ),
    ]
    valid_donors = [p for p in sys_fonts if p and os.path.isfile(p)]
    if not valid_donors:
        return {}

    target_cps = list(range(0x0020, 0x007F)) + [0x2640, 0x2642, 0x2695]
    outlines = {}

    for donor_path in valid_donors:
        if len(outlines) == len(target_cps):
            break
        try:
            donor = TTFont(donor_path, lazy=False)
            donor_cmap = donor.getBestCmap() or {}
            glyph_set = donor.getGlyphSet()
            scale = target_upm / float(donor["head"].unitsPerEm)

            for cp in target_cps:
                if cp in outlines:
                    continue
                gname = donor_cmap.get(cp)
                if not gname or gname not in glyph_set:
                    continue
                src_glyph = glyph_set[gname]
                pen = TTGlyphPen(None)
                src_glyph.draw(TransformPen(pen, (scale, 0, 0, scale, 0, 0)))
                tt_g = pen.glyph()
                if getattr(tt_g, "numberOfContours", 0) > 0 or cp == 0x0020:
                    adv_w = int(round(src_glyph.width * scale))
                    outlines[cp] = (tt_g, adv_w)
            donor.close()
        except Exception:
            continue

    return outlines


def worker_glyph(task):
    gname, raw, src_p, dst_p, ox, oy, adv, upem, pq_bin, cdir = task
    scale = dst_p / float(src_p)
    s_ox = int(round(ox * scale))
    s_oy = int(round(oy * scale))
    s_adv = int(round((adv / float(upem)) * dst_p))
    use_pq = bool(pq_bin)

    cpath = None
    if cdir:
        h = hashlib.sha256(raw).hexdigest()
        cpath = os.path.join(cdir, h[:2], f"{h}_{dst_p}_pq{int(use_pq)}.png")
        if os.path.exists(cpath):
            with open(cpath, "rb") as f:
                data = f.read()
            with Image.open(io.BytesIO(data)) as im:
                w, h_px = im.size
            return gname, data, w, h_px, s_ox, s_oy, s_adv, True

    with Image.open(io.BytesIO(raw)) as img:
        img = img.convert("RGBA")
        if src_p != dst_p:
            nw = max(1, int(round(img.width * scale)))
            nh = max(1, int(round(img.height * scale)))
            img = img.resize((nw, nh), Image.Resampling.LANCZOS)
        w, h_px = img.size
        buf = io.BytesIO()
        img.save(buf, format="PNG", optimize=True)
        out = buf.getvalue()

    if pq_bin:
        try:
            p = subprocess.run(
                [pq_bin, "--quality=80-98", "--speed=3", "-"],
                input=out,
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
                check=True,
            )
            if p.stdout:
                out = p.stdout
        except Exception:
            pass
    else:
        try:
            im = Image.open(io.BytesIO(out)).convert("RGBA")
            q = im.quantize(
                colors=256,
                method=Image.Quantize.FASTOCTREE,
                dither=Image.Dither.FLOYDSTEINBERG,
            )
            q_buf = io.BytesIO()
            q.save(q_buf, format="PNG", optimize=True)
            if len(q_buf.getvalue()) < len(out):
                out = q_buf.getvalue()
        except Exception:
            pass

    if cpath:
        os.makedirs(os.path.dirname(cpath), exist_ok=True)
        tmp = f"{cpath}.{os.getpid()}.tmp"
        try:
            with open(tmp, "wb") as f:
                f.write(out)
            os.replace(tmp, cpath)
        except OSError:
            if os.path.exists(tmp):
                try:
                    os.remove(tmp)
                except OSError:
                    pass


    return gname, out, w, h_px, s_ox, s_oy, s_adv, False


def generate_all_apple_sequences(cmap):
    seqs = []
    zwj = 0x200D
    vs16 = 0xFE0F
    tones = [None, 0x1F3FB, 0x1F3FC, 0x1F3FD, 0x1F3FE, 0x1F3FF]
    skin_tones = [0x1F3FB, 0x1F3FC, 0x1F3FD, 0x1F3FE, 0x1F3FF]
    adults = [0x1F468, 0x1F469, 0x1F9D1]
    genders = ([0x2640, vs16], [0x2640], [0x2642, vs16], [0x2642])

    ris = [cp for cp in range(0x1F1E6, 0x1F200) if cp in cmap]
    for r1 in ris:
        for r2 in ris:
            seqs.append((r1, r2))

    for k in [0x0023, 0x002A] + list(range(0x0030, 0x003A)):
        if k in cmap:
            seqs.append((k, vs16, 0x20E3))
            seqs.append((k, 0x20E3))

    for cp in sorted(cmap.keys()):
        if cp < 0x2000:
            continue
        for t in skin_tones:
            seqs.append((cp, t))
            seqs.append((cp, vs16, t))
            for g in genders:
                seqs.append((cp, t, zwj, *g))
                seqs.append((cp, zwj, *g, t))
        for g in genders:
            seqs.append((cp, zwj, *g))
            seqs.append((cp, vs16, zwj, *g))

    objects_and_roles = [
        cp for cp in sorted(cmap.keys())
        if (0x1F300 <= cp <= 0x1FAFF or 0x2600 <= cp <= 0x27BF)
    ]
    for a in adults:
        for t in tones:
            base = [a, t] if t else [a]
            for obj in objects_and_roles:
                seqs.append(tuple(base + [zwj, obj]))
                seqs.append(tuple(base + [zwj, obj, vs16]))

    adult_pairs = [
        [0x1F468, 0x1F469], [0x1F468, 0x1F468], [0x1F469, 0x1F469], [0x1F9D1, 0x1F9D1],
        [0x1F468], [0x1F469], [0x1F9D1],
    ]
    child_groups = [
        [0x1F466], [0x1F467], [0x1F9D2],
        [0x1F466, 0x1F467], [0x1F467, 0x1F466],
        [0x1F466, 0x1F466], [0x1F467, 0x1F467], [0x1F9D2, 0x1F9D2],
    ]
    for ap in adult_pairs:
        for cg in child_groups:
            for t in tones:
                full = []
                for idx, cp in enumerate(ap + cg):
                    if idx > 0:
                        full.append(zwj)
                    full.append(cp)
                    if t is not None:
                        full.append(t)
                seqs.append(tuple(full))

    mid_connectors = [
        [zwj, 0x2764, vs16, zwj, 0x1F48B, zwj],
        [zwj, 0x2764, zwj, 0x1F48B, zwj],
        [zwj, 0x2764, vs16, zwj],
        [zwj, 0x2764, zwj],
        [zwj, 0x1FAEF, zwj],
        [zwj, 0x1F430, zwj],
        [zwj, 0x1F93C, zwj],
        [zwj, 0x1F91D, zwj],
        [zwj],
    ]
    for a1 in adults:
        for a2 in adults:
            for conn in mid_connectors:
                for t1 in tones:
                    for t2 in tones:
                        if (t1 is None) != (t2 is None):
                            continue
                        p1 = [a1, t1] if t1 else [a1]
                        p2 = [a2, t2] if t2 else [a2]
                        seqs.append(tuple(p1 + conn + p2))

    for t1 in tones:
        for t2 in tones:
            if t1 is None and t2 is None:
                continue
            h1 = [0x1FAF1, t1] if t1 else [0x1FAF1]
            h2 = [0x1FAF2, t2] if t2 else [0x1FAF2]
            seqs.append(tuple(h1 + [zwj] + h2))

    for tag_cps in (
        [0x1F3F4, 0xE0067, 0xE0062, 0xE0065, 0xE006E, 0xE0067, 0xE007F],
        [0x1F3F4, 0xE0067, 0xE0062, 0xE0073, 0xE0063, 0xE0074, 0xE007F],
        [0x1F3F4, 0xE0067, 0xE0062, 0xE0077, 0xE006C, 0xE0073, 0xE007F],
    ):
        seqs.append(tuple(tag_cps))

    return seqs
def convert_morx_to_gsub(font, src_path, lang="en"):
    if "morx" not in font or "GSUB" in font:
        return 0

    best_cmap = dict(font.getBestCmap() or {})
    glyph_order = list(font.getGlyphOrder())
    upem = font["head"].unitsPerEm

    for special_cp, special_name in ((0x200D, "uni200D"), (0xFE0F, "uniFE0F")):
        if special_cp not in best_cmap:
            g_use = special_name if special_name in glyph_order else None
            if not g_use:
                glyph_order.append(special_name)
                font.setGlyphOrder(glyph_order)
                font["hmtx"].metrics[special_name] = (0, 0)
                g_use = special_name
            best_cmap[special_cp] = g_use
            for sub in font["cmap"].tables:
                if sub.isUnicode() and sub.format in (4, 12):
                    sub.cmap[special_cp] = g_use

    zwj_g = best_cmap[0x200D]
    vs16_g = best_cmap[0xFE0F]
    skin_tones = {
        "0": None,
        "1": 0x1F3FB,
        "2": 0x1F3FC,
        "3": 0x1F3FD,
        "4": 0x1F3FE,
        "5": 0x1F3FF,
    }

    gender_map = {"M": 0x2642, "W": 0x2640}
    dedup_map = {}

    sbix_tbl = font["sbix"]
    max_s = sbix_tbl.strikes[max(sbix_tbl.strikes.keys())]
    valid_sbix_glyphs = set()
    for gn, gl in max_s.glyphs.items():
        cur, seen = gl, set()
        while cur and cur.graphicType == "dupe" and cur.referenceGlyphName not in seen:
            seen.add(cur.referenceGlyphName)
            cur = max_s.glyphs.get(cur.referenceGlyphName)
        if cur and cur.graphicType == "png " and cur.imageData:
            valid_sbix_glyphs.add(gn)

    def add_rule(seq_tuple, target_g):
        if len(seq_tuple) >= 2 and target_g in valid_sbix_glyphs and seq_tuple not in dedup_map:
            dedup_map[seq_tuple] = target_g

    sbix_backup = font.tables.pop("sbix", None)
    b_io = io.BytesIO()
    font.save(b_io)
    if sbix_backup is not None:
        font.tables["sbix"] = sbix_backup

    hb_face = hb.Face(hb.Blob(b_io.getvalue()))
    hb_font = hb.Font(hb_face)
    hb_font.scale = (upem, upem)

    cand_seqs = [
        s for s in generate_all_apple_sequences(best_cmap)
        if len(s) >= 2 and all(cp in best_cmap for cp in s)
    ]
    tot_cands = len(cand_seqs)
    ts_morx = time.time()
    bar_label = {"vi": "🔍 Vét cạn GSUB", "zh": "🔍 提取 GSUB", "ru": "🔍 Поиск GSUB"}.get(lang, "🔍 Scanning GSUB")
    show_bar(0, tot_cands, ts_morx, bar_label)

    for idx_s, seq_cps in enumerate(cand_seqs, 1):
        if idx_s % 1000 == 0 or idx_s == tot_cands:
            show_bar(idx_s, tot_cands, ts_morx, bar_label)
        seq_glyphs = tuple(best_cmap[cp] for cp in seq_cps)
        buf = hb.Buffer()
        buf.add_str("".join(chr(cp) for cp in seq_cps))
        buf.guess_segment_properties()
        hb.shape(hb_font, buf)
        infos = buf.glyph_infos
        if len(infos) == 1:
            t_gid = next(iter(infos)).codepoint
            if 0 < t_gid < len(glyph_order):
                add_rule(seq_glyphs, glyph_order[t_gid])

    for gname in glyph_order:
        if gname.startswith(("outline.", "silhouette.", ".")) or ("_" not in gname and "." not in gname):
            continue
        dot_parts = gname.split(".")
        base_str = next(iter(dot_parts))
        modifiers = dot_parts[1:]
        tone_cp1 = tone_cp2 = gender_cp = None
        has_vs16_mod = False
        for mod in modifiers:
            if mod in ("0", "FE0F"):
                has_vs16_mod = True
            elif mod in skin_tones:
                if tone_cp1 is None:
                    tone_cp1 = skin_tones[mod]
                else:
                    tone_cp2 = skin_tones[mod]
            elif len(mod) == 2 and mod[0] in skin_tones and mod[1] in skin_tones:
                tone_cp1, tone_cp2 = skin_tones[mod[0]], skin_tones[mod[1]]
            elif mod in gender_map:
                gender_cp = gender_map[mod]

        u_parts = base_str.split("_")
        cps, valid = [], True
        for p in u_parts:
            if p.startswith(("u", "U")) and len(p) >= 5:
                try:
                    cp = int(p[1:], 16)
                    if cp in best_cmap:
                        cps.append(cp)
                    else:
                        valid = False
                        break
                except ValueError:
                    valid = False
                    break
            else:
                valid = False
                break
        if not valid or not cps:
            continue

        is_flag = len(cps) == 2 and all(0x1F1E6 <= c <= 0x1F1FF for c in cps)
        is_keycap = 0x20E3 in cps
        if is_flag:
            add_rule((best_cmap[cps[0]], best_cmap[cps[1]]), gname)
        elif is_keycap:
            base_k = best_cmap[next(iter(cps))]
            add_rule((base_k, vs16_g, best_cmap[0x20E3]), gname)
            add_rule((base_k, best_cmap[0x20E3]), gname)
        else:
            c0 = next(iter(cps))
            seq = []
            for idx_c, cp in enumerate(cps):
                seq.append(best_cmap[cp])
                if idx_c == 0 and tone_cp1 and tone_cp1 in best_cmap:
                    seq.append(best_cmap[tone_cp1])
                elif idx_c == len(cps) - 1 and len(cps) >= 2 and tone_cp2 and tone_cp2 in best_cmap:
                    seq.append(best_cmap[tone_cp2])
                if idx_c < len(cps) - 1 and cp != 0x200D and cps[idx_c + 1] != 0x200D:
                    seq.append(zwj_g)
            if gender_cp and gender_cp in best_cmap:
                g_gen = best_cmap[gender_cp]
                add_rule(tuple(seq + [zwj_g, g_gen, vs16_g]), gname)
                add_rule(tuple(seq + [zwj_g, g_gen]), gname)
                if len(cps) == 1:
                    seq_with_vs = [best_cmap[c0], vs16_g] + seq[1:]
                    add_rule(tuple(seq_with_vs + [zwj_g, g_gen, vs16_g]), gname)
                    add_rule(tuple(seq_with_vs + [zwj_g, g_gen]), gname)
            else:
                if has_vs16_mod and len(seq) == 1:
                    add_rule((next(iter(seq)), vs16_g), gname)
                add_rule(tuple(seq), gname)
                if len(seq) >= 2:
                    if seq[-1] != vs16_g:
                        add_rule(tuple(list(seq) + [vs16_g]), gname)
                    add_rule(tuple([next(iter(seq)), vs16_g] + seq[1:]), gname)
                    if seq[-1] != vs16_g:
                        add_rule(tuple([next(iter(seq)), vs16_g] + seq[1:] + [vs16_g]), gname)


    if not dedup_map:
        return 0

    unique_pairs = sorted(dedup_map.items(), key=lambda x: len(next(iter(x))), reverse=True)
    gsub_table = otTables.GSUB()
    gsub_table.Version = 0x00010000
    gsub_table.ScriptList = otTables.ScriptList()
    script_recs = []
    for tag in ("DFLT", "latn"):
        sr = otTables.ScriptRecord()
        sr.ScriptTag = tag
        sr.Script = otTables.Script()
        sr.Script.DefaultLangSys = otTables.LangSys()
        sr.Script.DefaultLangSys.ReqFeatureIndex = 0xFFFF
        sr.Script.DefaultLangSys.FeatureIndex = list((0, 1))
        sr.Script.DefaultLangSys.FeatureCount = 2
        sr.Script.LangSysRecord = []
        sr.Script.LangSysCount = 0
        script_recs.append(sr)
    gsub_table.ScriptList.ScriptRecord = script_recs
    gsub_table.ScriptList.ScriptCount = len(script_recs)

    gsub_table.FeatureList = otTables.FeatureList()
    feat_recs = []
    for tag in ("ccmp", "liga"):
        fr = otTables.FeatureRecord()
        fr.FeatureTag = tag
        fr.Feature = otTables.Feature()
        fr.Feature.LookupListIndex = list((0,))
        fr.Feature.LookupCount = 1
        feat_recs.append(fr)
    gsub_table.FeatureList.FeatureRecord = feat_recs
    gsub_table.FeatureList.FeatureCount = 2

    lig_subst = otTables.LigatureSubst()
    lig_subst.ligatures = {}
    for seq, target_g in unique_pairs:
        first_g = next(iter(seq))
        lig = otTables.Ligature()
        lig.Component = list(seq[1:])
        lig.CompCount = len(seq)
        lig.LigGlyph = target_g
        lig_subst.ligatures.setdefault(first_g, []).append(lig)

    lookup = otTables.Lookup()
    lookup.LookupType = 4
    lookup.LookupFlag = 0
    lookup.SubTable = [lig_subst]
    lookup.SubTableCount = 1
    gsub_table.LookupList = otTables.LookupList()
    gsub_table.LookupList.Lookup = [lookup]
    gsub_table.LookupList.LookupCount = 1

    gsub = newTable("GSUB")
    gsub.table = gsub_table
    font["GSUB"] = gsub

    for apple_tag in ("morx", "bgcl", "feat", "meta", "trak"):
        if apple_tag in font:
            del font[apple_tag]

    extra_vs16_pairs = []
    for seq, target_g in unique_pairs:
        if zwj_g in seq and seq[-1] != vs16_g:
            seq_end_vs = tuple(list(seq) + [vs16_g])
            if seq_end_vs not in dedup_map:
                dedup_map[seq_end_vs] = target_g
                extra_vs16_pairs.append((seq_end_vs, target_g))

    if extra_vs16_pairs:
        for seq, target_g in extra_vs16_pairs:
            first_g = next(iter(seq))
            lig = otTables.Ligature()
            lig.Component = list(seq[1:])
            lig.CompCount = len(seq)
            lig.LigGlyph = target_g
            lig_subst.ligatures.setdefault(first_g, []).append(lig)
        for fg in lig_subst.ligatures:
            lig_subst.ligatures[fg].sort(key=lambda l: l.CompCount, reverse=True)

    gdef_table = otTables.GDEF()
    gdef_table.Version = 0x00010000
    gdef_table.GlyphClassDef = otTables.GlyphClassDef()
    class_defs = {g: 1 for g in font.getGlyphOrder()}
    for _, target_g in dedup_map.items():
        class_defs[target_g] = 2
    for cp_mark in ({0x200D, 0xFE0F, 0x20E3} | set(range(0x1F3FB, 0x1F400))):
        if cp_mark in best_cmap:
            class_defs[best_cmap[cp_mark]] = 3
    gdef_table.GlyphClassDef.classDefs = class_defs
    gdef = newTable("GDEF")
    gdef.table = gdef_table
    font["GDEF"] = gdef

    return len(dedup_map)

def make_fallback_symbol_glyph(cp, upem):
    pen = TTGlyphPen(None)
    s = upem / 1000.0
    cx, cy = 500 * s, 520 * s
    sw = 34 * s

    def add_rect(x1, y1, x2, y2):
        pen.moveTo((int(round(x1)), int(round(y1))))
        pen.lineTo((int(round(x1)), int(round(y2))))
        pen.lineTo((int(round(x2)), int(round(y2))))
        pen.lineTo((int(round(x2)), int(round(y1))))
        pen.closePath()

    def add_ring(x, y, r_out, r_in, steps=24):
        for i in range(steps):
            ang = -2 * math.pi * i / steps
            pt = (int(round(x + r_out * math.cos(ang))), int(round(y + r_out * math.sin(ang))))
            if i == 0:
                pen.moveTo(pt)
            else:
                pen.lineTo(pt)
        pen.closePath()
        for i in range(steps):
            ang = 2 * math.pi * i / steps
            pt = (int(round(x + r_in * math.cos(ang))), int(round(y + r_in * math.sin(ang))))
            if i == 0:
                pen.moveTo(pt)
            else:
                pen.lineTo(pt)
        pen.closePath()

    if cp == 0x2640:
        add_ring(cx, cy + 80 * s, 210 * s, 145 * s)
        add_rect(cx - sw, 80 * s, cx + sw, cy - 110 * s)
        add_rect(cx - 140 * s, 190 * s, cx + 140 * s, 190 * s + 2 * sw)
    elif cp == 0x2642:
        add_ring(cx - 50 * s, cy - 50 * s, 210 * s, 145 * s)
        add_rect(cx + 110 * s, cy + 80 * s, cx + 110 * s + 2 * sw, 820 * s)
        add_rect(cx - 40 * s, 820 * s - 2 * sw, cx + 110 * s + 2 * sw, 820 * s)
    else:
        add_rect(cx - sw, 70 * s, cx + sw, 820 * s)
        add_rect(cx - 230 * s, 680 * s, cx + 230 * s, 680 * s + 2 * sw)
        add_rect(cx - 180 * s, 600 * s, cx + 180 * s, 600 * s + 1.6 * sw)
        add_rect(cx - 140 * s, 450 * s, cx + 140 * s, 450 * s + 1.8 * sw)
        add_rect(cx - 110 * s, 290 * s, cx + 110 * s, 290 * s + 1.8 * sw)
        add_rect(cx - 55 * s, 790 * s, cx + 55 * s, 870 * s)

    return pen.glyph(), int(upem)
def inject_latin_and_configure_meta(font, keep_original_name=False, orig_family="Noto Color Emoji 3D", orig_ps="NotoColorEmoji3D", orig_copyright="Copyright © Universal Emoji Forge Contributors.", orig_version="Version 2.00"):
    upem = font["head"].unitsPerEm
    glyph_order = list(font.getGlyphOrder())
    best_cmap = dict(font.getBestCmap() or {})
    hmtx = font["hmtx"].metrics

    glyf = newTable("glyf")
    glyf.glyphs = {g: make_empty_glyph() for g in glyph_order}
    if ".notdef" in glyf.glyphs:
        glyf.glyphs[".notdef"] = make_notdef_glyph(upem)
        hmtx[".notdef"] = (
            int(round(upem * 0.75)),
            int(round(upem * 0.1)),
        )

    latin_outlines = extract_latin_outlines(upem)
    if 0x0020 in latin_outlines:
        _, space_adv = latin_outlines[0x0020]
    else:
        space_adv = int(round(upem * 0.3))

    if "space" not in glyph_order:
        glyph_order.append("space")
        glyf.glyphs["space"] = make_empty_glyph()
    hmtx["space"] = (space_adv, 0)
    best_cmap[0x0020] = "space"
    best_cmap[0x00A0] = "space"

    vector_cps = list(range(0x0021, 0x007F)) + [0x2640, 0x2642, 0x2695]
    for cp in vector_cps:
        aname = best_cmap.get(cp) or f"uni{cp:04X}"
        if cp in (0x2640, 0x2642, 0x2695) and hmtx.get(aname, (0, 0))[0] >= upem:
            continue
        if aname not in glyph_order:
            glyph_order.append(aname)
        best_cmap[cp] = aname
        if cp in latin_outlines:
            tt_g, adv_w = latin_outlines[cp]
            glyf.glyphs[aname] = tt_g
            hmtx[aname] = (adv_w, 0)
        elif cp in (0x2640, 0x2642, 0x2695):
            tt_g, adv_w = make_fallback_symbol_glyph(cp, upem)
            glyf.glyphs[aname] = tt_g
            hmtx[aname] = (adv_w, 0)
        elif aname not in glyf.glyphs:
            glyf.glyphs[aname] = make_empty_glyph()
            hmtx[aname] = (int(round(upem * 0.5)), 0)

    font.setGlyphOrder(glyph_order)
    font["glyf"] = glyf
    font["loca"] = newTable("loca")

    if "cmap" in font:
        bmp_map = {cp: g for cp, g in best_cmap.items() if cp <= 0xFFFF}
        full_map = dict(best_cmap)

        sub4 = CmapSubtable.newSubtable(4)
        sub4.platformID = 3
        sub4.platEncID = 1
        sub4.language = 0
        sub4.cmap = bmp_map

        sub12 = CmapSubtable.newSubtable(12)
        sub12.platformID = 3
        sub12.platEncID = 10
        sub12.language = 0
        sub12.cmap = full_map

        font["cmap"].tables = [sub4, sub12]

    if "head" in font and not keep_original_name:
        font["head"].fontRevision = 2.0
    if "post" in font:
        font["post"].formatType = 3.0

    if "OS/2" in font:
        os2 = font["OS/2"]
        os2.version = max(os2.version, 4)
        os2.fsType = 0
        os2.fsSelection |= 1 << 6
        os2.sTypoAscender = int(round(upem * 0.85))
        os2.sTypoDescender = -int(round(upem * 0.20))
        os2.sTypoLineGap = 0
        os2.usWinAscent = int(round(upem * 0.96))
        os2.usWinDescent = int(round(upem * 0.22))
        os2.achVendID = "GOOG" if keep_original_name else "MSFT"

    if "name" in font:
        name_table = font["name"]
        if keep_original_name:
            mapping = {
                0: orig_copyright,
                1: orig_family,
                2: "Regular",
                3: f"{orig_version};FORGE;{orig_ps}-CBDT",
                4: orig_family,
                5: orig_version,
                6: orig_ps,
                10: f"{orig_family} (CBDT/CBLC Universal Forge) - Standardized 109px",
                16: orig_family,
                17: "Regular",
            }
        else:
            mapping = {
                0: "© 2026 Microsoft Corporation. All Rights Reserved.",
                1: "Segoe UI Emoji",
                2: "Regular",
                3: f"1.70;MSFT;SegoeUIEmoji-{orig_ps}-Forge",
                4: "Segoe UI Emoji",
                5: "Version 1.70",
                6: "SegoeUIEmoji",
                10: f"Segoe UI Emoji ({orig_family} Edition) - Universal Emoji Forge",
                16: "Segoe UI Emoji",
                17: "Regular",
            }

        name_table.names = [
            r for r in name_table.names if r.nameID not in mapping
        ]
        for nid, text in mapping.items():
            name_table.setName(text, nid, 3, 1, 0x409)
            name_table.setName(text, nid, 1, 0, 0)


def group_contiguous_gids(sorted_gnames, gid_map):
    groups = []
    cur_grp = []
    prev_gid = None
    for g in sorted_gnames:
        gid = gid_map[g]
        if prev_gid is None or gid == prev_gid + 1:
            cur_grp.append(g)
        else:
            groups.append(cur_grp)
            cur_grp = [g]
        prev_gid = gid
    if cur_grp:
        groups.append(cur_grp)
    return groups

def synthesize_apple_composite_glyphs(font, raw_map, upem):
    if "GSUB" not in font:
        return 0

    best_cmap = font.getBestCmap() or {}
    if 0x200D not in best_cmap or 0xFE0F not in best_cmap:
        return 0

    zwj_g = best_cmap[0x200D]
    vs16_g = best_cmap[0xFE0F]
    glyph_order = list(font.getGlyphOrder())
    hmtx = font["hmtx"].metrics

    skin_tones = {
        "0": None,
        "1": 0x1F3FB,
        "2": 0x1F3FC,
        "3": 0x1F3FD,
        "4": 0x1F3FE,
        "5": 0x1F3FF,
    }
    action_connectors = {
        "u1F91D": ([zwj_g, best_cmap[0x1F91D], zwj_g],) if 0x1F91D in best_cmap else (),
        "u1F430": ([zwj_g, best_cmap[0x1F430], zwj_g],) if 0x1F430 in best_cmap else (),
        "u1F93C": ([zwj_g, best_cmap[0x1F93C], zwj_g],) if 0x1F93C in best_cmap else (),
        "u1FAEF": ([zwj_g, best_cmap[0x1FAEF], zwj_g],) if 0x1FAEF in best_cmap else (),
        "u2764": (
            ([zwj_g, best_cmap[0x2764], vs16_g, zwj_g], [zwj_g, best_cmap[0x2764], zwj_g])
            if 0x2764 in best_cmap
            else ()
        ),
        "u1F48B": (
            (
                [zwj_g, best_cmap[0x2764], vs16_g, zwj_g, best_cmap[0x1F48B], zwj_g],
                [zwj_g, best_cmap[0x2764], zwj_g, best_cmap[0x1F48B], zwj_g],
            )
            if (0x2764 in best_cmap and 0x1F48B in best_cmap)
            else ()
        ),
    }

    first_lookup = next(iter(font["GSUB"].table.LookupList.Lookup))
    lig_subst = next(iter(first_lookup.SubTable))
    ligs = lig_subst.ligatures

    existing_seqs = set()
    for fg, lst in ligs.items():
        for l in lst:
            existing_seqs.add((fg,) + tuple(l.Component))

    added_rules = 0

    def register_lig(seq_tuple, target_g, force=False):
        nonlocal added_rules
        if len(seq_tuple) >= 2 and (force or seq_tuple not in existing_seqs):
            existing_seqs.add(seq_tuple)
            fg = next(iter(seq_tuple))
            lig = otTables.Ligature()
            lig.Component = list(seq_tuple[1:])
            lig.CompCount = len(seq_tuple)
            lig.LigGlyph = target_g
            ligs[fg] = [l for l in ligs.get(fg, []) if tuple(l.Component) != seq_tuple[1:]]
            ligs[fg].append(lig)
            added_rules += 1

    right_g = best_cmap.get(0x27A1)
    if right_g:
        for gname in list(raw_map.keys()):
            if not gname.endswith(".u27A1"):
                continue
            core = gname[:-6]
            dot_parts = core.split(".")
            base_str = next(iter(dot_parts))
            tone_code = next((p for p in dot_parts[1:] if p in skin_tones), None)
            tone_cp = skin_tones.get(tone_code)

            u_parts = base_str.split("_")
            cps = []
            ok = True
            for p in u_parts:
                if p.startswith(("u", "U")) and len(p) >= 5:
                    try:
                        cp = int(p[1:], 16)
                        if cp in best_cmap:
                            cps.append(cp)
                        else:
                            ok = False
                            break
                    except ValueError:
                        ok = False
                        break
                else:
                    ok = False
                    break

            if ok and cps:
                seq = []
                for idx_c, cp in enumerate(cps):
                    seq.append(best_cmap[cp])
                    if idx_c == 0 and tone_cp and tone_cp in best_cmap:
                        seq.append(best_cmap[tone_cp])
                    if idx_c < len(cps) - 1 and cp != 0x200D:
                        seq.append(zwj_g)
                register_lig(tuple(seq + [zwj_g, right_g, vs16_g]), gname)
                register_lig(tuple(seq + [zwj_g, right_g]), gname)

    left_halves = {}
    right_halves = {}

    for gname in raw_map:
        if gname.startswith(("outline.", "silhouette.", ".")):
            continue
        parts = gname.split(".")
        if len(parts) < 3:
            continue
        side = parts[-1]
        if side not in ("L", "R"):
            continue

        person_u = next(iter(parts))
        if not person_u.startswith("u"):
            continue
        try:
            person_cp = int(person_u[1:], 16)
        except ValueError:
            continue
        if person_cp not in best_cmap:
            continue

        act_u = None
        tone_id = None
        for p in parts[1:-1]:
            if p in action_connectors:
                act_u = p
            elif p in skin_tones:
                tone_id = p

        if act_u and tone_id:
            key = (act_u, person_cp, tone_id)
            if side == "L":
                left_halves[key] = gname
            else:
                right_halves[key] = gname

    for (act_u, p1_cp, t1), g_left in left_halves.items():
        for (act_u2, p2_cp, t2), g_right in right_halves.items():
            if act_u != act_u2:
                continue
            if (t1 == "0") != (t2 == "0"):
                continue
            if p1_cp != p2_cp and {p1_cp, p2_cp} != {0x1F468, 0x1F469}:
                continue

            p1_g = best_cmap[p1_cp]
            p2_g = best_cmap[p2_cp]
            t1_part = [best_cmap[skin_tones[t1]]] if skin_tones[t1] else []
            t2_part = [best_cmap[skin_tones[t2]]] if skin_tones[t2] else []

            connectors = action_connectors.get(act_u, ())
            if not connectors:
                continue

            first_conn = next(iter(connectors))
            test_seq = tuple([p1_g] + t1_part + first_conn + [p2_g] + t2_part)
            if test_seq in existing_seqs and t1 != "0":
                continue

            _, raw_l, ox_l, oy_l, adv_l = raw_map[g_left]
            _, raw_r, ox_r, oy_r, adv_r = raw_map[g_right]
            try:
                with Image.open(io.BytesIO(raw_l)) as im_l, Image.open(
                    io.BytesIO(raw_r)
                ) as im_r:
                    im_l = im_l.convert("RGBA")
                    im_r = im_r.convert("RGBA")
                    w = max(im_l.width, im_r.width)
                    h = max(im_l.height, im_r.height)
                    canvas = Image.new("RGBA", (w, h), (0, 0, 0, 0))
                    canvas.alpha_composite(im_l, (0, 0))
                    canvas.alpha_composite(im_r, (0, 0))
                    buf = io.BytesIO()
                    canvas.save(buf, format="PNG", optimize=True)
                    merged_png = buf.getvalue()
            except Exception:
                continue

            comp_name = f"synth.{act_u}.u{p1_cp:X}.{t1}.{p2_cp:X}.{t2}"
            if comp_name not in raw_map:
                raw_map[comp_name] = (
                    comp_name,
                    merged_png,
                    min(ox_l, ox_r),
                    min(oy_l, oy_r),
                    max(adv_l, adv_r),
                )
                if comp_name not in glyph_order:
                    glyph_order.append(comp_name)
                    hmtx[comp_name] = (max(adv_l, adv_r), min(ox_l, ox_r))

            for conn in connectors:
                seq_full = tuple([p1_g] + t1_part + conn + [p2_g] + t2_part)
                register_lig(seq_full, comp_name, force=(t1 == "0"))


            if act_u in ("u2764", "u1F48B") and t1 == t2:
                love_cp = 0x1F491 if act_u == "u2764" else 0x1F48F
                if love_cp in best_cmap:
                    if t1_part:
                        register_lig((best_cmap[love_cp], t1_part[0]), comp_name)
                        register_lig((best_cmap[love_cp], vs16_g, t1_part[0]), comp_name)
                    else:
                        # Ghi đè trực tiếp cmap của 💑 (0x1F491) / 💏 (0x1F48F) nếu chưa có ảnh đơn trong raw_map
                        if best_cmap[love_cp] not in raw_map:
                            for sub in font["cmap"].tables:
                                if sub.isUnicode() and sub.format in (4, 12):
                                    sub.cmap[love_cp] = comp_name
                        register_lig((best_cmap[love_cp], vs16_g), comp_name)

    # Tự động tổng hợp 34 tổ hợp gia đình ZWJ (MWGB, MGB, WGB, MG, MB, WG, WB...) từ đầu người gốc
    family_combos = [
        [0x1F468, 0x1F469, 0x1F466],
        [0x1F468, 0x1F469, 0x1F467],
        [0x1F468, 0x1F469, 0x1F467, 0x1F466],
        [0x1F468, 0x1F469, 0x1F466, 0x1F467],
        [0x1F468, 0x1F469, 0x1F466, 0x1F466],
        [0x1F468, 0x1F469, 0x1F467, 0x1F467],
        [0x1F468, 0x1F468, 0x1F466],
        [0x1F468, 0x1F468, 0x1F467],
        [0x1F468, 0x1F468, 0x1F467, 0x1F466],
        [0x1F468, 0x1F468, 0x1F466, 0x1F467],
        [0x1F468, 0x1F468, 0x1F466, 0x1F466],
        [0x1F468, 0x1F468, 0x1F467, 0x1F467],
        [0x1F469, 0x1F469, 0x1F466],
        [0x1F469, 0x1F469, 0x1F467],
        [0x1F469, 0x1F469, 0x1F467, 0x1F466],
        [0x1F469, 0x1F469, 0x1F466, 0x1F467],
        [0x1F469, 0x1F469, 0x1F466, 0x1F466],
        [0x1F469, 0x1F469, 0x1F467, 0x1F467],
        [0x1F468, 0x1F466],
        [0x1F468, 0x1F467],
        [0x1F468, 0x1F467, 0x1F466],
        [0x1F468, 0x1F466, 0x1F467],
        [0x1F468, 0x1F466, 0x1F466],
        [0x1F468, 0x1F467, 0x1F467],
        [0x1F469, 0x1F466],
        [0x1F469, 0x1F467],
        [0x1F469, 0x1F467, 0x1F466],
        [0x1F469, 0x1F466, 0x1F467],
        [0x1F469, 0x1F466, 0x1F466],
        [0x1F469, 0x1F467, 0x1F467],
        [0x1F9D1, 0x1F9D1, 0x1F9D2],
        [0x1F9D1, 0x1F9D1, 0x1F9D2, 0x1F9D2],
        [0x1F9D1, 0x1F9D2],
        [0x1F9D1, 0x1F9D2, 0x1F9D2],
    ]

    for fam_cps in family_combos:
        if not all(c in best_cmap for c in fam_cps):
            continue
        seq_list = []
        for idx_f, c in enumerate(fam_cps):
            if idx_f > 0:
                seq_list.append(zwj_g)
            seq_list.append(best_cmap[c])
        seq_tup = tuple(seq_list)
        if seq_tup in existing_seqs:
            continue

        member_imgs = []
        base_ox, base_oy, base_adv = 0, 0, upem
        for c in fam_cps:
            mg = best_cmap[c]
            if mg in raw_map:
                _, m_raw, m_ox, m_oy, m_adv = raw_map[mg]
                with Image.open(io.BytesIO(m_raw)) as im_m:
                    member_imgs.append(im_m.convert("RGBA"))
                base_ox, base_oy, base_adv = m_ox, m_oy, m_adv
        if len(member_imgs) != len(fam_cps):
            continue

        W, H = next(iter(member_imgs)).size
        canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        adults_im = [im for c, im in zip(fam_cps, member_imgs) if c in (0x1F468, 0x1F469, 0x1F9D1)]
        kids_im = [im for c, im in zip(fam_cps, member_imgs) if c in (0x1F466, 0x1F467, 0x1F9D2)]

        a_sz = int(round(W * 0.64))
        k_sz = int(round(W * 0.54))
        if len(adults_im) == 1:
            im_a = next(iter(adults_im)).resize((a_sz, a_sz), Image.Resampling.LANCZOS)
            canvas.alpha_composite(im_a, ((W - a_sz) // 2, int(H * 0.04)))
        else:
            for idx_a, im_a0 in enumerate(adults_im[:2]):
                im_a = im_a0.resize((a_sz, a_sz), Image.Resampling.LANCZOS)
                ax = int(W * 0.03) if idx_a == 0 else (W - a_sz - int(W * 0.03))
                canvas.alpha_composite(im_a, (ax, int(H * 0.04)))

        if len(kids_im) == 1:
            im_k = next(iter(kids_im)).resize((k_sz, k_sz), Image.Resampling.LANCZOS)
            canvas.alpha_composite(im_k, ((W - k_sz) // 2, H - k_sz - int(H * 0.02)))

        else:
            for idx_k, im_k0 in enumerate(kids_im[:2]):
                im_k = im_k0.resize((k_sz, k_sz), Image.Resampling.LANCZOS)
                kx = int(W * 0.07) if idx_k == 0 else (W - k_sz - int(W * 0.07))
                canvas.alpha_composite(im_k, (kx, H - k_sz - int(H * 0.02)))

        buf = io.BytesIO()
        canvas.save(buf, format="PNG", optimize=True)
        fam_gname = "synth.fam." + "_".join(f"{c:X}" for c in fam_cps)
        if fam_gname not in raw_map:
            raw_map[fam_gname] = (fam_gname, buf.getvalue(), base_ox, base_oy, base_adv)
            if fam_gname not in glyph_order:
                glyph_order.append(fam_gname)
                hmtx[fam_gname] = (base_adv, base_ox)
        register_lig(seq_tup, fam_gname)

    # 1) Ánh xạ trực tiếp Emoji 12.0 (👭🏻..👭🏿, 👬🏻..👬🏿, 👫🏻..👫🏿) vào ảnh toàn thân chính chủ của hãng
    tone_pairs_12 = {0x1F3FB: "11", 0x1F3FC: "22", 0x1F3FD: "33", 0x1F3FE: "44", 0x1F3FF: "55"}
    direct_hold_12 = [
        (0x1F46D, "u1F469_u1F91D_u1F469"),  # Women Holding Hands
        (0x1F46C, "u1F468_u1F91D_u1F468"),  # Men Holding Hands
        (0x1F46B, "u1F469_u1F91D_u1F468"),  # Woman and Man Holding Hands
    ]
    for single_cp, prefix_g in direct_hold_12:
        if single_cp not in best_cmap:
            continue
        base_g = best_cmap[single_cp]
        for t_cp, suffix_tt in tone_pairs_12.items():
            full_g = f"{prefix_g}.{suffix_tt}"
            if t_cp in best_cmap and full_g in raw_map:
                t_g = best_cmap[t_cp]
                register_lig((base_g, t_g), full_g)
                register_lig((base_g, vs16_g, t_g), full_g)
                register_lig((base_g, zwj_g, t_g), full_g)

    # 2) Ghép nửa trái + nửa phải từ chính 2 ảnh toàn thân gốc cho các cặp khác tông da (t1 != t2)
    hand_g = best_cmap.get(0x1F91D)
    two_tone_holds = [
        (0x1F469, 0x1F469, "u1F469_u1F91D_u1F469"),
        (0x1F468, 0x1F468, "u1F468_u1F91D_u1F468"),
        (0x1F469, 0x1F468, "u1F469_u1F91D_u1F468"),
    ]
    for p1_cp, p2_cp, prefix_g in two_tone_holds:
        if p1_cp not in best_cmap or p2_cp not in best_cmap or not hand_g:
            continue
        for t1_cp, d1 in ((0x1F3FB, "1"), (0x1F3FC, "2"), (0x1F3FD, "3"), (0x1F3FE, "4"), (0x1F3FF, "5")):
            for t2_cp, d2 in ((0x1F3FB, "1"), (0x1F3FC, "2"), (0x1F3FD, "3"), (0x1F3FE, "4"), (0x1F3FF, "5")):
                if d1 == d2:
                    continue
                g_left_body = f"{prefix_g}.{d1}{d1}"
                g_right_body = f"{prefix_g}.{d2}{d2}"
                if g_left_body not in raw_map or g_right_body not in raw_map:
                    continue
                _, raw1, ox1, oy1, adv1 = raw_map[g_left_body]
                _, raw2, ox2, oy2, adv2 = raw_map[g_right_body]
                with Image.open(io.BytesIO(raw1)) as im1, Image.open(io.BytesIO(raw2)) as im2:
                    im1 = im1.convert("RGBA")
                    im2 = im2.convert("RGBA")
                    W, H = im1.size
                    mid = W // 2
                    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                    canvas.alpha_composite(im1.crop((0, 0, mid, H)), (0, 0))
                    canvas.alpha_composite(im2.crop((mid, 0, W, H)), (mid, 0))
                    buf = io.BytesIO()
                    canvas.save(buf, format="PNG", optimize=True)

                hold_gname = f"synth.holdbody.{p1_cp:X}_{d1}.{p2_cp:X}_{d2}"
                if hold_gname not in raw_map:
                    raw_map[hold_gname] = (hold_gname, buf.getvalue(), ox1, oy1, adv1)
                    if hold_gname not in glyph_order:
                        glyph_order.append(hold_gname)
                        hmtx[hold_gname] = (adv1, ox1)

                p1_g, p2_g = best_cmap[p1_cp], best_cmap[p2_cp]
                t1_g, t2_g = best_cmap[t1_cp], best_cmap[t2_cp]
                register_lig((p1_g, t1_g, zwj_g, hand_g, zwj_g, p2_g, t2_g), hold_gname)
                register_lig((p1_g, t1_g, zwj_g, hand_g, vs16_g, zwj_g, p2_g, t2_g), hold_gname)

    for fg in ligs:
        ligs[fg].sort(key=lambda l: l.CompCount, reverse=True)
        
    for b_cp in (0x1F3CC, 0x26F9, 0x1F3CB, 0x1F575):
        if b_cp not in best_cmap:
            continue
        b_g = best_cmap[b_cp]
        for t_id, t_cp in (("1", 0x1F3FB), ("2", 0x1F3FC), ("3", 0x1F3FD), ("4", 0x1F3FE), ("5", 0x1F3FF)):
            target_g = f"u{b_cp:X}.{t_id}"
            if t_cp in best_cmap and target_g in raw_map:
                t_g = best_cmap[t_cp]
                register_lig((b_g, t_g), target_g)
                register_lig((b_g, vs16_g, t_g), target_g)

    font.setGlyphOrder(glyph_order)
    return added_rules

    
def promote_empty_text_default_emojis(font, bitmap_set):
    if "GSUB" not in font or "cmap" not in font:
        return 0
    best_cmap = font.getBestCmap() or {}
    vs16_g = best_cmap.get(0xFE0F)
    if not vs16_g:
        return 0

    keep_fallback = {
        0x203C, 0x2049, 0x2122, 0x2139, 0x2194, 0x2195, 0x2196, 0x2197,
        0x2198, 0x2199, 0x21A9, 0x21AA, 0x231A, 0x231B, 0x2328, 0x23CF,
        0x23E9, 0x23EA, 0x23EB, 0x23EC, 0x23ED, 0x23EE, 0x23EF, 0x23F0,
        0x23F1, 0x23F2, 0x23F3, 0x23F8, 0x23F9, 0x23FA, 0x24C2, 0x25AA,
        0x25AB, 0x25B6, 0x25C0, 0x25FB, 0x25FC, 0x25FD, 0x25FE, 0x2934,
        0x2935, 0x2B05, 0x2B06, 0x2B07, 0x2B1B, 0x2B1C, 0x2B50, 0x2B55,
        0x3030, 0x303D, 0x3297, 0x3299,
    }

    first_lookup = next(iter(font["GSUB"].table.LookupList.Lookup))
    ligs_dict = next(iter(first_lookup.SubTable)).ligatures

    empty_to_color = {}
    for fg, ligs in ligs_dict.items():
        if fg in bitmap_set:
            continue
        for lig in ligs:
            if lig.Component == [vs16_g] and lig.LigGlyph in bitmap_set:
                empty_to_color[fg] = lig.LigGlyph

    promoted = 0
    for sub in font["cmap"].tables:
        if not (sub.isUnicode() and sub.format in (4, 12)):
            continue
        for cp, gname in list(sub.cmap.items()):
            if cp not in keep_fallback and gname in empty_to_color:
                sub.cmap[cp] = empty_to_color[gname]
                if sub.format == 12:
                    promoted += 1

    for old_g, new_g in empty_to_color.items():
        if old_g in ligs_dict:
            bucket = ligs_dict.setdefault(new_g, [])
            existing_comps = {tuple(x.Component) for x in bucket}
            for lig in ligs_dict[old_g]:
                new_comp = [empty_to_color.get(c, c) for c in lig.Component]
                # Đăng ký đồng thời cả biến thể giữ VS16 ở giữa lẫn biến thể đã bị UVS nuốt mất VS16
                variants = [new_comp]
                if new_comp and new_comp[0] == vs16_g and len(new_comp) >= 2:
                    variants.append(new_comp[1:])
                for v_comp in variants:
                    if tuple(v_comp) not in existing_comps:
                        nl = otTables.Ligature()
                        nl.Component = list(v_comp)
                        nl.CompCount = len(v_comp) + 1
                        nl.LigGlyph = lig.LigGlyph
                        bucket.append(nl)
                        existing_comps.add(tuple(v_comp))
            bucket.sort(key=lambda l: l.CompCount, reverse=True)


    return promoted


def inject_vs16_fallback_rules(font, valid_bitmap_names):
    if "GSUB" not in font:
        return 0

    best_cmap = font.getBestCmap() or {}
    vs16_g = best_cmap.get(0xFE0F)
    if not vs16_g:
        return 0

    all_lig_substs = []
    for lkp in font["GSUB"].table.LookupList.Lookup:
        for st in lkp.SubTable:
            real_st = st.ExtSubTable if getattr(st, "LookupType", 0) == 7 else st
            if hasattr(real_st, "ligatures"):
                all_lig_substs.append(real_st)

    if not all_lig_substs:
        return 0

    lig_subst = next(iter(all_lig_substs))
    ligs = lig_subst.ligatures

    existing = set()
    for st in all_lig_substs:
        for fg, lst in st.ligatures.items():
            for l in lst:
                existing.add((fg,) + tuple(l.Component))

    extra_cps = {0x2640, 0x2642, 0x2695}
    added = 0
    for cp, gname in best_cmap.items():
        if (cp >= 0x2000 and gname in valid_bitmap_names) or (cp in extra_cps):
            seq = (gname, vs16_g)
            if seq not in existing:
                existing.add(seq)
                lig = otTables.Ligature()
                lig.Component = [vs16_g]
                lig.CompCount = 2
                lig.LigGlyph = gname
                ligs.setdefault(gname, []).append(lig)
                added += 1

    # Đưa các quy tắc ZWJ từ các subtable/lookup phụ (như Lkp 3 của Noto 3D) lên đầu Lkp 0 kèm biến thể VS16
    if len(all_lig_substs) > 1:
        for extra_st in all_lig_substs[1:]:
            for fg, lst in extra_st.ligatures.items():
                for l in lst:
                    seq_base = [fg] + list(l.Component)
                    variants = [seq_base]
                    if len(seq_base) >= 3 and seq_base[1] != vs16_g:
                        variants.append([seq_base[0], vs16_g] + seq_base[1:])
                    for v in list(variants):
                        if v[-1] != vs16_g:
                            variants.append(v + [vs16_g])
                    for v in variants:
                        t_v = tuple(v)
                        if t_v not in existing:
                            existing.add(t_v)
                            nl = otTables.Ligature()
                            nl.Component = list(t_v[1:])
                            nl.CompCount = len(t_v)
                            nl.LigGlyph = l.LigGlyph
                            ligs.setdefault(t_v[0], []).append(nl)
                            added += 1

    # Nhân bản các quy tắc GSUB có chứa tim/người thể thao/giới tính để nuốt trọn VS16 ở giữa & cuối
    vs16_mid_glyphs = {
        best_cmap[c]
        for c in (0x2764, 0x1F3CC, 0x26F9, 0x1F3CB, 0x1F575, 0x2640, 0x2642, 0x2695)
        if c in best_cmap
    }
    if vs16_mid_glyphs:
        for fg, lst in list(ligs.items()):
            for l in list(lst):
                full_seq = [fg] + list(l.Component)
                new_seq = []
                changed = False
                for idx_x, g_item in enumerate(full_seq):
                    new_seq.append(g_item)
                    if g_item in vs16_mid_glyphs and (idx_x + 1 >= len(full_seq) or full_seq[idx_x + 1] != vs16_g):
                        new_seq.append(vs16_g)
                        changed = True
                if changed:
                    t_seq = tuple(new_seq)
                    if t_seq not in existing:
                        existing.add(t_seq)
                        nl = otTables.Ligature()
                        nl.Component = list(t_seq[1:])
                        nl.CompCount = len(t_seq)
                        nl.LigGlyph = l.LigGlyph
                        lst.append(nl)
                        added += 1

    for fg in ligs:
        ligs[fg].sort(key=lambda l: l.CompCount, reverse=True)

    # Khóa GDEF Mark (3) cho ZWJ, VS16, Keycap & 5 tông da trên MỌI hãng (kể cả Noto 3D)
    if "GDEF" not in font:
        gdef_table = otTables.GDEF()
        gdef_table.Version = 0x00010000
        gdef_table.GlyphClassDef = otTables.GlyphClassDef()
        gdef_table.GlyphClassDef.classDefs = {g: 1 for g in font.getGlyphOrder()}
        gdef = newTable("GDEF")
        gdef.table = gdef_table
        font["GDEF"] = gdef
    if getattr(font["GDEF"].table, "GlyphClassDef", None) is None:
        font["GDEF"].table.GlyphClassDef = otTables.GlyphClassDef()
        font["GDEF"].table.GlyphClassDef.classDefs = {}
    cdefs = font["GDEF"].table.GlyphClassDef.classDefs
    for cp_mark in ({0x200D, 0xFE0F, 0x20E3} | set(range(0x1F3FB, 0x1F400))):
        if cp_mark in best_cmap:
            cdefs[best_cmap[cp_mark]] = 3

    return added

DOH_ENDPOINT = "https://dns.google" + "/dns-query"
CDN_BASE = "https://em-content.zobj.net" + "/source"

SKIN_CPS = (0x1F3FB, 0x1F3FC, 0x1F3FD, 0x1F3FE, 0x1F3FF)
SKIN_NAMES = {
    0x1F3FB: "light-skin-tone",
    0x1F3FC: "medium-light-skin-tone",
    0x1F3FD: "medium-skin-tone",
    0x1F3FE: "medium-dark-skin-tone",
    0x1F3FF: "dark-skin-tone",
}
SAMSUNG_BED_SLUGS = {
    None: "person-in-bed_1f6cc.png",
    0x1F3FB: "person-in-bed_light-skin-tone_1f6cc-1f3fb_1f3fb.png",
    0x1F3FC: "person-in-bed_medium-light-skin-tone_1f6cc-1f3fc_1f3fc.png",
    0x1F3FD: "person-in-bed_medium-skin-tone_1f6cc-1f3fd_1f3fd.png",
    0x1F3FE: "person-in-bed_medium-dark-skin-tone_1f6cc-1f3fe_1f3fe.png",
    0x1F3FF: "person-in-bed_dark-skin-tone_1f6cc-1f3ff_1f3ff.png",
}

MISSING_10_FLAGS = {
    (0x1F1E6, 0x1F1E8): "flag-ascension-island_1f1e6-1f1e8.png",
    (0x1F1E7, 0x1F1FB): "flag-bouvet-island_1f1e7-1f1fb.png",
    (0x1F1E8, 0x1F1F5): "flag-clipperton-island_1f1e8-1f1f5.png",
    (0x1F1E9, 0x1F1EC): "flag-diego-garcia_1f1e9-1f1ec.png",
    (0x1F1EA, 0x1F1E6): "flag-ceuta-melilla_1f1ea-1f1e6.png",
    (0x1F1ED, 0x1F1F2): "flag-heard-mcdonald-islands_1f1ed-1f1f2.png",
    (0x1F1F2, 0x1F1EB): "flag-st-martin_1f1f2-1f1eb.png",
    (0x1F1F8, 0x1F1EF): "flag-svalbard-jan-mayen_1f1f8-1f1ef.png",
    (0x1F1F9, 0x1F1E6): "flag-tristan-da-cunha_1f1f9-1f1e6.png",
    (0x1F1FA, 0x1F1F2): "flag-us-outlying-islands_1f1fa-1f1f2.png",
}

def _build_vendor_map(vendor_name, ver_ids, include_samsung_extras=False, include_flags=False):
    m = {
        0x2640: [f"{CDN_BASE}/{vendor_name}/{vid}/female-sign_2640-fe0f.png" for vid in ver_ids],
        0x2642: [f"{CDN_BASE}/{vendor_name}/{vid}/male-sign_2642-fe0f.png" for vid in ver_ids],
        0x2695: [f"{CDN_BASE}/{vendor_name}/{vid}/medical-symbol_2695-fe0f.png" for vid in ver_ids],
    }
    if include_flags:
        for flag_pair, slug_fn in MISSING_10_FLAGS.items():
            m[flag_pair] = [f"{CDN_BASE}/{vendor_name}/{vid}/{slug_fn}" for vid in ver_ids]
    if include_samsung_extras:
        for sk, fn in SAMSUNG_BED_SLUGS.items():
            key = 0x1F6CC if sk is None else (0x1F6CC, sk)
            m[key] = [f"{CDN_BASE}/{vendor_name}/{vid}/{fn}" for vid in ver_ids]
        for gen_cp, gen_word in ((0x2642, "man"), (0x2640, "woman")):
            m[(0x1F93D, None, gen_cp)] = [
                f"{CDN_BASE}/{vendor_name}/{vid}/{gen_word}-playing-water-polo_1f93d-200d-{gen_cp:04x}-fe0f.png"
                for vid in ver_ids
            ]
            for sk, sk_slug in SKIN_NAMES.items():
                m[(0x1F93D, sk, gen_cp)] = [
                    f"{CDN_BASE}/{vendor_name}/{vid}/{gen_word}-playing-water-polo-{sk_slug}_1f93d-{sk:04x}-200d-{gen_cp:04x}-fe0f.png"
                    for vid in ver_ids
                ]
    return m

VENDOR_CDN_URLS = {
    "apple": {
        flag_pair: [f"{CDN_BASE}/apple/453/{slug_fn}"]
        for flag_pair, slug_fn in MISSING_10_FLAGS.items()
    },
    "samsung_21.4d3e1": _build_vendor_map("samsung", ("456",), include_samsung_extras=True, include_flags=True),
    "samsung": _build_vendor_map("samsung", ("456",), include_samsung_extras=True, include_flags=True),
    "joypixels_11.0": _build_vendor_map("joypixels", ("466",), include_flags=True),
    "joypixels": _build_vendor_map("joypixels", ("466",), include_flags=True),
    "whatsapp": _build_vendor_map("whatsapp", ("401",), include_flags=True),
}

def get_vendor_identifiers(v_info, inp_path):
    ps_lower = v_info["orig_ps"].lower()
    if "samsung" in ps_lower:
        vendor_slug = "samsung"
    elif "apple" in ps_lower:
        vendor_slug = "apple"
    elif "noto" in ps_lower:
        vendor_slug = "noto3d"
    elif "joypixels" in ps_lower:
        vendor_slug = "joypixels"
    elif "whatsapp" in ps_lower:
        vendor_slug = "whatsapp"
    else:
        with open(inp_path, "rb") as f_hash:
            file_sig = hashlib.sha256(f_hash.read(1024 * 1024)).hexdigest()[:8]
        vendor_slug = f"custom_{file_sig}"

    raw_ver = v_info.get("version", "")
    clean_ver = re.sub(r"(?i)^version\s*", "", raw_ver).strip()
    ver_slug = re.sub(r"[^a-zA-Z0-9._-]+", "_", clean_ver).strip("_").lower()

    cache_bucket = f"{vendor_slug}_{ver_slug}" if ver_slug else vendor_slug
    return vendor_slug, cache_bucket

def fetch_url_bytes_resilient(url, timeout=5):
    """Tải dữ liệu từ URL bằng urllib, tự động dự phòng qua curl + Google DoH nếu ISP chặn DNS."""
    ctx = ssl._create_unverified_context()
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Referer": "https://emojipedia.org",
    }
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            return resp.read()
    except Exception:
        curl_bin = shutil.which("curl")
        if not curl_bin:
            raise
        cmd = [
            curl_bin, "-sSL", "-k",
            "--doh-url", DOH_ENDPOINT,
            "-A", headers["User-Agent"],
            "-e", headers["Referer"],
            "--max-time", str(timeout),
            url,
        ]
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
        if not res.stdout or not res.stdout.startswith(b"\x89PNG"):
            raise RuntimeError("Invalid PNG response from curl DoH")
        return res.stdout



def load_local_vendor_symbols(vendor_slug, cache_bucket, target_ppems):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    ver_dir = os.path.join(script_dir, "vendor_symbols", cache_bucket)
    base_dir = os.path.join(script_dir, "vendor_symbols", vendor_slug)

    has_ver_cdn = cache_bucket in VENDOR_CDN_URLS
    cdn_map = VENDOR_CDN_URLS.get(cache_bucket) or VENDOR_CDN_URLS.get(vendor_slug, {})
    save_dir = ver_dir if has_ver_cdn else base_dir
    used_folder = cache_bucket if has_ver_cdn else vendor_slug

    water_polo_items = [
        (0x1F93D, sk, gen_cp)
        for gen_cp in (0x2642, 0x2640)
        for sk in (None, *SKIN_CPS)
    ]
    target_items = [0x2640, 0x2642, 0x2695, 0x1F6CC] + [(0x1F6CC, sk) for sk in SKIN_CPS] + water_polo_items + list(MISSING_10_FLAGS.keys())
    extracted = {}
    fetched_online = False

    for item in target_items:
        if isinstance(item, tuple) and len(item) == 3:
            c0, sk, gen = item
            sk_part = f"{sk:04X}_" if sk else ""
            fname = f"{c0:04X}_{sk_part}{gen:04X}.png"
            label = f"U+{c0:04X}+{sk_part}U+{gen:04X}"
        elif isinstance(item, tuple):
            c0, c1 = item
            fname = f"{c0:04X}_{c1:04X}.png"
            label = f"U+{c0:04X}+U+{c1:04X}"
        else:
            fname = f"{item:04X}.png"
            label = f"U+{item:04X}"

        ver_png = os.path.join(ver_dir, fname)
        base_png = os.path.join(base_dir, fname)
        raw_png = None

        if os.path.isfile(ver_png):
            with open(ver_png, "rb") as f:
                raw_png = f.read()
            used_folder = cache_bucket
        elif os.path.isfile(base_png):
            with open(base_png, "rb") as f:
                raw_png = f.read()
            used_folder = vendor_slug
        elif item in cdn_map:
            entry = cdn_map[item]
            urls = entry if isinstance(entry, (list, tuple)) else [entry]
            sys.stdout.write(f"\r⬇️  Fetching missing vendor asset {label}...          ")
            sys.stdout.flush()
            last_exc = None
            for u in urls:
                try:
                    raw_png = fetch_url_bytes_resilient(u, timeout=5)
                    if raw_png:
                        os.makedirs(save_dir, exist_ok=True)
                        with open(os.path.join(save_dir, fname), "wb") as f_out:
                            f_out.write(raw_png)
                        fetched_online = True
                        break
                except Exception as exc:
                    last_exc = exc
                    raw_png = None
            sys.stdout.write("\r" + " " * 55 + "\r")
            sys.stdout.flush()
            if not raw_png and last_exc:
                print(f"⚠️  CDN fetch skipped for {label}: {last_exc}")
        if not raw_png:
            continue

        per_strike = {}
        for p in target_ppems:
            with Image.open(io.BytesIO(raw_png)) as im:
                im = im.convert("RGBA")
                inner = max(1, int(round(p * 0.90)))
                im_resized = im.resize((inner, inner), Image.Resampling.LANCZOS)
                canvas = Image.new("RGBA", (p, p), (0, 0, 0, 0))
                pad = (p - inner) // 2
                canvas.alpha_composite(im_resized, (pad, pad))

                buf = io.BytesIO()
                canvas.save(buf, format="PNG", optimize=True)
                std_adv = min(255, max(p, int(round(p * 1.25))))
                per_strike[p] = (buf.getvalue(), p, p, 0, int(round(p * 0.85)), std_adv)
        extracted[item] = per_strike

    return extracted, used_folder, fetched_online





def convert(inp, out, ppem=109, cdir=None, no_cache=False, user_workers=None, keep_origin=False, multistrike=False, lang="en"):
    t0 = time.time()
    tr = I18N.get(lang, I18N["en"])
    env_name, cores, auto_w, is_mobile = detect_environment()
    workers = user_workers if user_workers else auto_w

    target_strikes = list(NOTO_8_STRIKES) if multistrike else [ppem]
    max_target = max(target_strikes)

    print(f"\n{tr['banner']}")
    print(tr["env"].format(env=env_name, cores=cores, w=workers))
    print(tr["loading"].format(file=inp))

    is_ttc = inp.lower().endswith(".ttc")
    font = TTFont(inp, fontNumber=0) if is_ttc else TTFont(inp)
    if "sbix" not in font:
        print(tr["no_sbix"])
        sys.exit(1)

    v_info = detect_sbix_vendor(font, inp)
    st_str = ",".join(map(str, v_info["strikes"]))
    print(tr["vendor"].format(v=v_info["vendor"], st=st_str))

    vendor_slug, cache_bucket = get_vendor_identifiers(v_info, inp)
    if cdir is None:
        cdir = get_default_cache_dir(cache_bucket)
    else:
        cdir = os.path.join(cdir, cache_bucket)

    if v_info["has_morx"] and not v_info["has_gsub"]:
        n_ligs = convert_morx_to_gsub(font, inp, lang=lang)
        print(tr["morx"].format(n=n_ligs))

    sbix = font["sbix"]
    ppems = sorted(sbix.strikes.keys())
    src_p = next((p for p in ppems if p >= max_target), ppems[-1])
    strike = sbix.strikes[src_p]

    hmtx = font["hmtx"].metrics
    upem = font["head"].unitsPerEm
    active_cache = None if no_cache else cdir

    raw_glyphs = []
    for gname, g in strike.glyphs.items():
        cur = g
        seen = set()
        while cur and cur.graphicType == "dupe":
            ref = cur.referenceGlyphName
            if ref in seen:
                break
            seen.add(ref)
            cur = strike.glyphs.get(ref)

        if cur and cur.graphicType == "png " and cur.imageData:
            adv, _ = hmtx.get(gname, (upem, 0))
            raw_glyphs.append((
                gname,
                cur.imageData,
                cur.originOffsetX,
                cur.originOffsetY,
                adv,
            ))
    raw_map = {next(iter(item)): item for item in raw_glyphs}
    if v_info["has_morx"]:
        n_prom = promote_empty_text_default_emojis(font, set(raw_map.keys()))
        if n_prom > 0:
            print(f"🎨 Promoted +{n_prom} Text-Default Emojis to full color!")

        n_synth = synthesize_apple_composite_glyphs(font, raw_map, upem)
        if n_synth > 0:
            raw_glyphs = list(raw_map.values())
            print(
                f"✨ Synthesized +{n_synth} Apple composite ZWJ rules (2-tone & right-facing)!"
            )

    del strike, sbix, font["sbix"]
    gc.collect()

    dst_label = (
        f"8-Strike ({','.join(map(str, target_strikes))})"
        if multistrike
        else str(ppem)
    )
    tot_all = len(raw_glyphs) * len(target_strikes)
    print(tr["strike"].format(src=src_p, dst=dst_label, cnt=tot_all))
    print(tr["cache"].format(
        st=tr["on"] if active_cache else tr["off"],
        bucket=cache_bucket,
        pq=tr["on"] if PNGQUANT_BIN else tr["off"],
    ))

    strike_results = {s: {} for s in target_strikes}
    hits = 0
    done_cnt = 0
    ts = time.time()
    show_bar(0, tot_all, ts, tr["prog"])

    PoolClass = ThreadPoolExecutor if is_mobile else ProcessPoolExecutor
    with PoolClass(max_workers=workers) as ex:
        for s_ppem in target_strikes:
            tasks = [
                (
                    gname,
                    raw_img,
                    src_p,
                    s_ppem,
                    ox,
                    oy,
                    adv,
                    upem,
                    PNGQUANT_BIN,
                    active_cache,
                )
                for gname, raw_img, ox, oy, adv in raw_glyphs
            ]
            futs = [ex.submit(worker_glyph, t) for t in tasks]
            for fut in as_completed(futs):
                gname, data, w, h_px, ox, oy, adv, is_hit = fut.result()
                strike_results[s_ppem][gname] = (data, w, h_px, ox, oy, adv)
                if is_hit:
                    hits += 1
                done_cnt += 1
                if done_cnt % 50 == 0 or done_cnt == tot_all:
                    show_bar(done_cnt, tot_all, ts, tr["prog"])

    local_syms, used_sym_dir, is_online = load_local_vendor_symbols(
        vendor_slug, cache_bucket, target_strikes
    )
    if local_syms:
        cur_cmap = font.getBestCmap() or {}
        lig_subst = None
        if "GSUB" in font:
            for lkp in font["GSUB"].table.LookupList.Lookup:
                for st in lkp.SubTable:
                    real_st = st.ExtSubTable if getattr(st, "LookupType", 0) == 7 else st
                    if hasattr(real_st, "ligatures"):
                        lig_subst = real_st
                        break
                if lig_subst is not None:
                    break

        for item, per_strike in local_syms.items():
            if isinstance(item, tuple) and len(item) == 3:
                base_cp, skin_cp, gen_cp = item
                zwj_g = cur_cmap.get(0x200D)
                vs_g = cur_cmap.get(0xFE0F)
                if base_cp not in cur_cmap or gen_cp not in cur_cmap or not zwj_g:
                    continue
                if skin_cp and skin_cp not in cur_cmap:
                    continue
                sk_tag = f"_u{skin_cp:04X}" if skin_cp else ""
                sym_gname = f"vendor_u{base_cp:04X}{sk_tag}_u{gen_cp:04X}"
                if sym_gname not in font.getGlyphOrder():
                    font.setGlyphOrder(list(font.getGlyphOrder()) + [sym_gname])
                    font["hmtx"].metrics[sym_gname] = (upem, 0)
                for s_ppem, bm_tuple in per_strike.items():
                    strike_results[s_ppem][sym_gname] = bm_tuple
                if lig_subst is not None:
                    fg = cur_cmap[base_cp]
                    gg = cur_cmap[gen_cp]
                    sk_part = [cur_cmap[skin_cp]] if skin_cp else []
                    vs_mids = [[]] + ([[vs_g]] if vs_g else [])
                    vs_ends = [[]] + ([[vs_g]] if vs_g else [])
                    for vm in vs_mids:
                        for ve in vs_ends:
                            comp = vm + sk_part + [zwj_g, gg] + ve
                            lig = otTables.Ligature()
                            lig.Component = comp
                            lig.CompCount = len(comp) + 1
                            lig.LigGlyph = sym_gname
                            lig_subst.ligatures.setdefault(fg, []).append(lig)
                    lig_subst.ligatures[fg].sort(key=lambda l: l.CompCount, reverse=True)
            elif isinstance(item, tuple):
                base_cp, skin_cp = item
                if base_cp not in cur_cmap or skin_cp not in cur_cmap:
                    continue
                sym_gname = f"vendor_u{base_cp:04X}_u{skin_cp:04X}"
                if sym_gname not in font.getGlyphOrder():
                    font.setGlyphOrder(list(font.getGlyphOrder()) + [sym_gname])
                    font["hmtx"].metrics[sym_gname] = (upem, 0)
                for s_ppem, bm_tuple in per_strike.items():
                    strike_results[s_ppem][sym_gname] = bm_tuple
                if lig_subst is not None:
                    fg = cur_cmap[base_cp]
                    sk_g = cur_cmap[skin_cp]
                    vs_g = cur_cmap.get(0xFE0F)
                    seqs_to_add = [[sk_g]] + ([[vs_g, sk_g]] if vs_g else [])
                    for comp in seqs_to_add:
                        lig = otTables.Ligature()
                        lig.Component = comp
                        lig.CompCount = len(comp) + 1
                        lig.LigGlyph = sym_gname
                        lig_subst.ligatures.setdefault(fg, []).append(lig)
                    lig_subst.ligatures[fg].sort(key=lambda l: l.CompCount, reverse=True)
            else:
                sym_gname = cur_cmap.get(item) or f"uni{item:04X}"
                if sym_gname not in font.getGlyphOrder():
                    font.setGlyphOrder(list(font.getGlyphOrder()) + [sym_gname])
                    font["hmtx"].metrics[sym_gname] = (upem, 0)
                for s_ppem, bm_tuple in per_strike.items():
                    strike_results[s_ppem][sym_gname] = bm_tuple
                for sub in font["cmap"].tables:
                    if sub.isUnicode() and sub.format in (4, 12):
                        sub.cmap[item] = sym_gname

        if is_online:
            print(f"🌐 Downloaded & cached {len(local_syms)} vendor assets -> vendor_symbols/{used_sym_dir}/")
        else:
            print(f"🎁 Loaded {len(local_syms)} offline vendor assets from vendor_symbols/{used_sym_dir}/")






    valid_bm_names = set(next(iter(strike_results.values())).keys())
    keep_control_cps = (
        {0x0020, 0x00A0, 0x200D, 0xFE0E, 0xFE0F, 0x20E3, 0x2640, 0x2642, 0x2695}
        | set(range(0x0021, 0x007F))
        | set(range(0x1F1E6, 0x1F200))
        | set(range(0x1F3FB, 0x1F400))
        | set(range(0xE0020, 0xE0080))
    )

    cleaned_empty = 0
    for sub in font["cmap"].tables:
        if sub.isUnicode() and sub.format in (4, 12):
            for cp in list(sub.cmap.keys()):
                if cp not in keep_control_cps and sub.cmap[cp] not in valid_bm_names:
                    del sub.cmap[cp]
                    if sub.format == 12:
                        cleaned_empty += 1
    if cleaned_empty > 0:
        print(f"🧹 Cleaned {cleaned_empty} empty glyph mappings (system fallback enabled)!")

    raw_glyphs.clear()
    gc.collect()

    print(tr["pack"])
    inject_latin_and_configure_meta(
        font,
        keep_original_name=keep_origin,
        orig_family=v_info["orig_family"],
        orig_ps=v_info["orig_ps"],
        orig_copyright=v_info.get(
            "copyright", "Copyright © Universal Emoji Forge Contributors."
        ),
        orig_version=v_info.get("version", "Version 2.00"),
    )

    first_strike_names = set(strike_results[next(iter(target_strikes))].keys())
    n_vs16 = inject_vs16_fallback_rules(font, first_strike_names)
    if n_vs16 > 0:
        print(f"🔗 Added +{n_vs16} VS16 variant rules (bitmap + vector glyf)!")

    gid_map = {n: idx for idx, n in enumerate(font.getGlyphOrder())}
    cblc = newTable("CBLC")
    cblc.version = 3.0
    cblc.strikes = []

    cbdt = newTable("CBDT")
    cbdt.version = 3.0
    cbdt.strikeData = []

    for s_ppem in target_strikes:
        res_map = strike_results[s_ppem]
        sorted_g = sorted(res_map.keys(), key=lambda x: gid_map[x])
        groups = group_contiguous_gids(sorted_g, gid_map)

        c_strike = E_B_L_C_.Strike()
        c_strike.bitmapSizeTable = E_B_L_C_.BitmapSizeTable()
        bst = c_strike.bitmapSizeTable
        bst.ppemX = s_ppem
        bst.ppemY = s_ppem
        bst.bitDepth = 32
        bst.flags = 1
        bst.colorRef = 0
        bst.startGlyphIndex = gid_map[next(iter(sorted_g))]
        bst.endGlyphIndex = gid_map[sorted_g[-1]]

        for axis in ("hori", "vert"):
            m = E_B_L_C_.SbitLineMetrics()
            m.ascender = min(127, int(round(s_ppem * 0.85)))
            m.descender = max(-128, -int(round(s_ppem * 0.20)))
            m.widthMax = min(255, s_ppem)
            m.caretSlopeNumerator = 0
            m.caretSlopeDenominator = 1
            m.caretOffset = 0
            m.minOriginSB = 0
            m.minAdvanceSB = 0
            m.maxBeforeBL = m.ascender
            m.minAfterBL = m.descender
            m.pad1 = 0
            m.pad2 = 0
            setattr(bst, axis, m)

        s_data = {}
        subtables = []
        for grp in groups:
            sub = E_B_L_C_.eblc_index_sub_table_1(b"", font)
            sub.indexFormat = 1
            sub.imageFormat = 17
            sub.firstGlyphIndex = gid_map[next(iter(grp))]
            sub.lastGlyphIndex = gid_map[grp[-1]]
            sub.names = grp
            subtables.append(sub)
#Cách khắc phục triệt để 100% (Chống cụt đỉnh đầu trên mọi ứng dụng Windows 11!) 2026-11-30 15h40
            for gname in grp:
                data, w, h_px, ox, oy, adv = res_map.pop(gname)
                bm = C_B_D_T_.cbdt_bitmap_format_17(b"", font)
                sm = E_B_D_T_.SmallGlyphMetrics()
                sm.height = min(255, h_px)
                sm.width = min(255, w)
                sm.BearingX = max(-128, min(127, ox))
                # Khóa BearingY không vượt quá ascender (85% ppem) để đỉnh đầu không bị dòng trên cắt xén!
                max_asc = int(round(s_ppem * 0.85))
                if (oy + h_px) > max_asc:
                    raw_by = max_asc
                else:
                    raw_by = oy + h_px
                sm.BearingY = max(-128, min(127, raw_by))
                sm.Advance = min(255, max(adv, w))
                bm.metrics = sm
                bm.imageData = data
                s_data[gname] = bm

        c_strike.indexSubTables = subtables
        bst.numberOfIndexSubTables = len(subtables)
        cblc.strikes.append(c_strike)
        cbdt.strikeData.append(s_data)

    font["CBLC"] = cblc
    font["CBDT"] = cbdt

    print(tr["save"].format(file=out))
    font.save(out)
    font.close()

    mb = os.path.getsize(out) / (1024 * 1024)
    print(tr["done"].format(sec=time.time() - t0, mb=mb, hit=hits, tot=tot_all))


def run_interactive_wizard():
    lang_keys = ("en", "vi", "zh", "ru")
    while True:
        print("\n" + "=" * 68)
        print(" SELECT LANGUAGE / CHỌN NGÔN NGỮ / 选择语言 / ВЫБЕРИТЕ ЯЗЫК")
        print("=" * 68)
        for idx, k in enumerate(lang_keys, 1):
            print(f"  ({idx}) {I18N[k]['label']}")
        print("  (0) Exit / Thoát / 退出 / Выход")

        choice = input("\n👉 Choice (1-4, default=1): ").strip()
        if choice == "0":
            print(I18N["en"]["bye"])
            break

        lang = lang_keys[int(choice) - 1] if choice in ("1", "2", "3", "4") else "en"
        tr = I18N[lang]

        p_in = tr["p_in"].format(default="Noto-3D-192.ttf")
        inp = input(p_in).strip().strip('"') or "Noto-3D-192.ttf"

        ms_ans = input(tr["p_ms"]).strip().lower()
        is_ms = ms_ans in ("y", "yes", "1", "c", "co")

        orig_ans = input(tr["p_orig"]).strip().lower()
        keep_orig = orig_ans in ("y", "yes", "1", "c", "co")

        def_out = (
            ("Emoji3D_8Strikes_Origin.ttf" if is_ms else "Emoji3D_109_Origin.ttf")
            if keep_orig
            else ("Emoji3D_Win11_8Strikes.ttf" if is_ms else "Emoji3D_Win11_109.ttf")
        )
        p_out = tr["p_out"].format(default=def_out)
        out = input(p_out).strip().strip('"') or def_out

        try:
            convert(inp=inp, out=out, keep_origin=keep_orig, multistrike=is_ms, lang=lang)
        except Exception as exc:
            print(f"\n[FAILED] {type(exc).__name__}: {exc}")

        if input(tr["again"]).strip() == "0":
            print(tr["bye"])
            break


if __name__ == "__main__":
    if len(sys.argv) == 1:
        run_interactive_wizard()
    else:
        p = argparse.ArgumentParser(description="Universal SBIX (Noto 3D, Apple, Samsung) -> CBDT Pro")
        p.add_argument("input", help="Input .ttf or .ttc source font")
        p.add_argument("output", help="Output Windows CBDT .ttf")
        p.add_argument("--ppem", type=int, default=109, help="Target PPEM")
        p.add_argument("--lang", choices=["vi", "en", "zh", "ru"], default=None)
        p.add_argument("--cache-dir", default=None)
        p.add_argument("--no-cache", action="store_true")
        p.add_argument("--noto3d-font-orgin", "--keep-origin", dest="keep_origin", action="store_true", help="Keep original vendor font name")
        p.add_argument("--multistrike", action="store_true", help="Build Ultra HD 8-strike font (20..192 px)")
        p.add_argument("--workers", type=int, default=None)

        args = p.parse_args()
        convert(
            inp=args.input,
            out=args.output,
            ppem=args.ppem,
            cdir=args.cache_dir,
            no_cache=args.no_cache,
            user_workers=args.workers,
            keep_origin=args.keep_origin,
            multistrike=args.multistrike,
            lang=detect_lang(args.lang),
        )