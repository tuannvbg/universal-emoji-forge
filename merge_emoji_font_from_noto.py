#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
 merge_emoji_font_from_noto.py
 Universal Multi-Vendor Emoji Version Upgrader (U13.0 -> U18.0 / U19.0+)
--------------------------------------------------------------------------------
 Idea & Debug : tuannvbg (https://github.com)
 Code by      : Google Gemini
 Date         : 2026-11-30
--------------------------------------------------------------------------------
 🇺🇸 [EN] Auto-detects target font vendor (Apple, Samsung, JoyPixels, Twemoji,
          WhatsApp, Facebook, Blobmoji, Fluent 3D) & current Unicode version,
          dynamically profiles geometry metrics, and injects ONLY missing emojis
          & ZWJ sequences up to Unicode 18.0 / 19.0+ from Google Noto 3D.
 🇻🇳 [VI] Tự động nhận diện hãng font đích (Apple, Samsung, JoyPixels, Twemoji,
          WhatsApp, Facebook, Blobmoji, Fluent 3D) & phiên bản Unicode hiện tại,
          đo thước hình học động và chỉ cấy thêm các emoji + chuỗi ZWJ còn thiếu
          lên tới Unicode 18.0 / 19.0+ từ nguồn Google Noto 3D.
 🇨🇳 [ZH] 自动识别目标字体厂商（苹果、三星、JoyPixels、Twemoji、WhatsApp、Fluent 3D 等）
          与当前 Unicode 版本，动态测量几何尺寸并仅从 Noto 3D 注入缺失表情与 ZWJ。
 🇷🇺 [RU] Автоопределение бренда шрифта (Apple, Samsung, JoyPixels, Twemoji, Fluent 3D)
          и версии Unicode, замер метрик и перенос недостающих эмодзи и ZWJ из Noto 3D.
================================================================================

"""

import argparse
import importlib.util
import io
import os
import statistics
import subprocess
import sys
import time
import shutil
import sysconfig

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")


def is_termux_env() -> bool:
    prefix = os.environ.get("PREFIX", "")
    return "com.termux" in prefix or os.path.exists("/data/data/com.termux")


def ensure_packages():
    if is_termux_env() and importlib.util.find_spec("PIL") is None:
        print("📦 [Termux] Installing python-pillow...")
        subprocess.run(["pkg", "install", "-y", "python-pillow"], check=False)

    required = {"fontTools": "fonttools", "PIL": "pillow"}
    missing = [pkg for mod, pkg in required.items() if importlib.util.find_spec(mod) is None]
    if missing:
        print(f"[*] Installing missing packages: {', '.join(missing)}...")
        pip_cmd = [sys.executable, "-m", "pip", "install", "--upgrade", *missing]
        try:
            subprocess.check_call(pip_cmd)
        except subprocess.CalledProcessError:
            subprocess.check_call(pip_cmd + ["--break-system-packages"])


ensure_packages()

def find_pngquant_binary():
    sys_bin = shutil.which("pngquant")
    if sys_bin:
        return sys_bin
    for scheme in (None, f"{os.name}_user"):
        d = sysconfig.get_path("scripts", scheme) if scheme else sysconfig.get_path("scripts")
        if d and os.path.isdir(d):
            for fname in ("pngquant.exe", "pngquant"):
                cand = os.path.join(d, fname)
                if os.path.isfile(cand):
                    return cand
    return None


PNGQUANT_BIN = find_pngquant_binary()

from PIL import Image
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables import C_B_D_T_, E_B_D_T_, E_B_L_C_, otTables
from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
from fontTools.ttLib.tables._g_l_y_f import Glyph


# 🇺🇸 [EN] Extensible Unicode Emoji Version Layers (U13.0 -> U17.0 -> U18.0 + U19.0 Future Slot)
# 🇻🇳 [VI] Bảng phân tầng phiên bản Unicode Emoji tách bạch (U13.0 -> U17.0 -> U18.0 + khe cắm U19.0)
# 🇨🇳 [ZH] 可扩展 Unicode 表情版本分层表（U13.0 -> U17.0 -> U18.0 及 U19.0 预留接口）
# 🇷🇺 [RU] Расширяемая таблица версий Unicode Emoji (U13.0 -> U17.0 -> U18.0 + слот U19.0)
UNICODE_VERSION_LAYERS = [
    ("13.0", {0x1F972, 0x1F977, 0x1F90C, 0x1FAC0, 0x1FAC1, 0x1FAC2, 0x1FAD0, 0x1FAD6}),
    ("14.0", {0x1FAE0, 0x1FAE1, 0x1FAE2, 0x1FAE3, 0x1FAE4, 0x1FAE5, 0x1FAF0, 0x1FAF6, 0x1F6DD, 0x1FAAA, 0x1FAAC}),
    ("15.0", {0x1FAE8, 0x1FA75, 0x1FA76, 0x1FA77, 0x1FAF7, 0x1FAF8, 0x1FABC, 0x1FABD, 0x1FABF, 0x1F6DC}),
    ("15.1", {0x1F426, 0x1F34B, 0x1F344, 0x26D3}),  # ZWJ markers: Phoenix, Lime, Brown Mushroom, Broken Chain
    ("16.0", {0x1F6D8, 0x1FA89, 0x1FA8F, 0x1FABE, 0x1FAC6, 0x1FADF, 0x1FAE9, 0x1FADC}),
    ("17.0", {0x1F6D9, 0x1FA8B, 0x1FACC, 0x1FADD, 0x1FAEB, 0x1FAF9, 0x1FAFA}),
    ("18.0", {0x1FA8C, 0x1FA8D}),
    # ("19.0", { ... }),  # <-- Future Unicode 19.0 codepoints slot (2027)
]

EXCLUSIVE_BASE_LAYERS = {
    "13.0": {0x1F972, 0x1F977, 0x1F90C, 0x1FAC0, 0x1FAC1, 0x1FAC2, 0x1FAD0, 0x1FAD6},
    "14.0": {0x1FAE0, 0x1FAE1, 0x1FAE2, 0x1FAE3, 0x1FAE4, 0x1FAE5, 0x1FAF0, 0x1FAF6, 0x1F6DD, 0x1FAAA, 0x1FAAC},
    "15.0": {0x1FAE8, 0x1FA75, 0x1FA76, 0x1FA77, 0x1FAF7, 0x1FAF8, 0x1FABC, 0x1FABD, 0x1FABF, 0x1F6DC},
    "16.0": {0x1F6D8, 0x1FA89, 0x1FA8F, 0x1FABE, 0x1FAC6, 0x1FADF, 0x1FAE9, 0x1FADC},
    "17.0": {0x1F6D9, 0x1FA8B, 0x1FACC, 0x1FADD, 0x1FAEB, 0x1FAF9, 0x1FAFA},
    "18.0": {0x1FA8C, 0x1FA8D},
}



# Các chuỗi ZWJ đặc trưng của Emoji 15.1 (để nhận diện font ở mốc 15.1)
EMOJI_15_1_ZWJ_SEQS = {
    (0x1F642, 0x200D, 0x2194, 0xFE0F),
    (0x1F642, 0x200D, 0x2195, 0xFE0F),
    (0x1F426, 0x200D, 0x1F525),
    (0x1F34B, 0x200D, 0x1F7E9),
    (0x1F344, 0x200D, 0x1F7EB),
    (0x26D3, 0xFE0F, 0x200D, 0x1F4A5),
}
I18N = {
    "en": {
        "label": "🇺🇸 English",
        "banner": "🚀 UNIVERSAL MULTI-VENDOR EMOJI UPGRADER (U13.0 -> U18.0+)",
        "t_path": "📂 Target Font : {file}",
        "d_path": "📂 Noto Donor  : {file}",
        "vendor": "🏷️  Detected Vendor  : {v} (UPEM={upem})",
        "ver": "🔍 Current Version  : Emoji {ver}",
        "geom": "📐 Target Geometry  : VisualBox={vw}x{vh}px | BX={bx} | BY={by} | Adv={adv}",
        "up_to_date": "✅ Target font is already at latest Emoji {ver}! No patch needed.",
        "new_cps": "🎯 Missing Base Emojis : {n} ({list})",
        "new_seqs": "🔗 Missing ZWJ/GSUB    : {n} sequences",
        "budget": "🛡️  Glyph Budget     : {total}/65535 | Recycled COLR slots: {used} | Free for U19+: {free}",
        "injected": "✨ Injected Bitmaps    : +{n} (aligned to {v} metrics)",
        "save": "💾 Saving Upgraded Font: {file}",
        "done": "✅ DONE! {sec:.2f}s | {mb:.2f} MB",
        "p_target": "Target .ttf path (Enter for '{default}'): ",
        "p_donor": "Noto 3D U18+ .ttf path (Enter for '{default}'): ",
        "p_out": "Output .ttf path (Enter for '{default}'): ",
        "again": "\n(1) Upgrade another font  |  (0) Exit\nChoice (1/0): ",
        "bye": "Goodbye!",
    },
    "vi": {
        "label": "🇻🇳 Tiếng Việt (Vietnamese)",
        "banner": "🚀 BỘ NÂNG CẤP EMOJI ĐA HÃNG TỪ NOTO 3D (U13.0 -> U18.0+)",
        "t_path": "📂 Font cần nâng cấp : {file}",
        "d_path": "📂 Font nguồn Noto 3D: {file}",
        "vendor": "🏷️  Nhận diện hãng   : {v} (UPEM={upem})",
        "ver": "🔍 Phiên bản hiện tại: Emoji {ver}",
        "geom": "📐 Thước hình học    : Khung={vw}x{vh}px | BX={bx} | BY={by} | Adv={adv}",
        "up_to_date": "✅ Font đích đã đạt bản mới nhất (Emoji {ver})! Không cần vá thêm.",
        "new_cps": "🎯 Mã Emoji mới thiếu: {n} ({list})",
        "new_seqs": "🔗 Chuỗi ZWJ/GSUB mới: {n} quy tắc",
        "budget": "🛡️  Ngân sách Glyph  : {total}/65535 | Đã tái chế COLR: {used} | Dư cho U19+: {free}",
        "injected": "✨ Đã cấy thêm ảnh    : +{n} bitmap (khóa chuẩn thước {v})",
        "save": "💾 Đang lưu font mới : {file}",
        "done": "✅ HOÀN TẤT! {sec:.2f}s | {mb:.2f} MB",
        "p_target": "Nhập đường dẫn font đích .ttf (Enter '{default}'): ",
        "p_donor": "Nhập đường dẫn Noto 3D U18+ .ttf (Enter '{default}'): ",
        "p_out": "Nhập tên file .ttf đầu ra (Enter '{default}'): ",
        "again": "\n(1) Nâng cấp tiếp font khác  |  (0) Thoát\nChọn (1/0): ",
        "bye": "Tạm biệt!",
    },
    "zh": {
        "label": "🇨🇳 中文 (Chinese)",
        "banner": "🚀 全品牌表情字体智能升级器 (U13.0 -> U18.0+)",
        "t_path": "📂 目标字体 : {file}",
        "d_path": "📂 Noto 源  : {file}",
        "vendor": "🏷️  识别品牌 : {v} (UPEM={upem})",
        "ver": "🔍 当前版本 : Emoji {ver}",
        "geom": "📐 几何标准 : 视觉框={vw}x{vh}px | BX={bx} | BY={by} | Adv={adv}",
        "up_to_date": "✅ 目标字体已是最新 Emoji {ver} 版本，无需修补！",
        "new_cps": "🎯 缺失基础表情 : {n} ({list})",
        "new_seqs": "🔗 缺失 ZWJ/GSUB: {n} 条序列",
        "budget": "🛡️  字形预算审计     : {total}/65535 | 已回收 COLR 槽位: {used} | U19+ 剩余可用: {free}",
        "injected": "✨ 已注入位图   : +{n} (已对齐 {v} 几何参数)",
        "save": "💾 正在保存字体 : {file}",
        "done": "✅ 完成! {sec:.2f}s | {mb:.2f} MB",
        "p_target": "输入目标 .ttf 路径 (回车默认 '{default}'): ",
        "p_donor": "输入 Noto 3D U18+ .ttf 路径 (回车默认 '{default}'): ",
        "p_out": "输入输出 .ttf 文件名 (回车默认 '{default}'): ",
        "again": "\n(1) 继续升级其他字体  |  (0) 退出\n选择 (1/0): ",
        "bye": "再见！",
    },
    "ru": {
        "label": "🇷🇺 Русский (Russian)",
        "banner": "🚀 УНИВЕРСАЛЬНЫЙ АПГРЕЙДЕР ЭМОДЗИ ИЗ NOTO 3D (U13.0 -> U18.0+)",
        "t_path": "📂 Целевой шрифт : {file}",
        "d_path": "📂 Донор Noto 3D : {file}",
        "vendor": "🏷️  Бренд шрифта  : {v} (UPEM={upem})",
        "ver": "🔍 Текущая версия: Emoji {ver}",
        "geom": "📐 Геометрия     : Размер={vw}x{vh}px | BX={bx} | BY={by} | Adv={adv}",
        "up_to_date": "✅ Шрифт уже обновлен до Emoji {ver}! Патч не требуется.",
        "new_cps": "🎯 Новые эмодзи  : {n} ({list})",
        "new_seqs": "🔗 Новые ZWJ/GSUB: {n} правил",
        "budget": "🛡️  Бюджет глифов    : {total}/65535 | Переработано COLR: {used} | Свободно для U19+: {free}",
        "injected": "✨ Добавлено     : +{n} битмапов (метрики {v})",
        "save": "💾 Сохранение    : {file}",
        "done": "✅ ГОТОВО! {sec:.2f}с | {mb:.2f} МБ",
        "p_target": "Путь к целевому .ttf (Enter для '{default}'): ",
        "p_donor": "Путь к Noto 3D U18+ .ttf (Enter для '{default}'): ",
        "p_out": "Имя выходного .ttf (Enter для '{default}'): ",
        "again": "\n(1) Обновить другой шрифт  |  (0) Выход\nВыбор (1/0): ",
        "bye": "До свидания!",
    },
}


def detect_target_vendor(font, target_path=""):
    raw_names = os.path.basename(target_path).lower() + " "
    if "name" in font:
        for r in font["name"].names:
            try:
                raw_names += " " + r.toUnicode().lower()
            except Exception:
                pass
    gset = set(font.getGlyphOrder())

    if "samsung" in raw_names or "oneui" in raw_names or "one ui" in raw_names:
        return "Samsung One UI Emoji"
    if "joypixels" in raw_names or "emojione" in raw_names:
        return "JoyPixels"
    if "twemoji" in raw_names or "twitter" in raw_names:
        return "Twemoji"
    if "whatsapp" in raw_names:
        return "WhatsApp Emoji"
    if "facebook" in raw_names or "messenger" in raw_names:
        return "Facebook Emoji"
    if "blob" in raw_names:
        return "Blobmoji"
    if "apple" in raw_names or any(g.startswith(("synth.", "u1F468.0")) for g in gset):
        return "Apple Color Emoji"
    if "fluent" in raw_names or "segoeuiemoji-3d" in raw_names or len(gset) > 6500:
        return "Windows 11 Fluent 3D"
    return "Custom CBDT Emoji"



def measure_target_geometry(font):
    cmap = font.getBestCmap() or {}
    strike = next(iter(font["CBDT"].strikeData))
    bst = next(iter(font["CBLC"].strikes)).bitmapSizeTable
    ppem = bst.ppemX

    probes = [0x1F600, 0x1F602, 0x1F60D, 0x1F44D, 0x2764, 0x1F525, 0x1F389, 0x1F680]
    vis_ws, vis_hs, bxs, bys, advs = [], [], [], [], []
    for cp in probes:
        gn = cmap.get(cp)
        if gn and gn in strike:
            bm = strike[gn]
            m = bm.metrics
            with Image.open(io.BytesIO(bm.imageData)) as im:
                im = im.convert("RGBA")
                x0, y0, x1, y1 = im.getbbox() or (0, 0, im.width, im.height)
                vis_ws.append(x1 - x0)
                vis_hs.append(y1 - y0)
            bxs.append(m.BearingX)
            bys.append(m.BearingY)
            advs.append(m.Advance)

    if not vis_ws:
        return ppem, ppem, 0, ppem, ppem

    return (
        int(round(statistics.median(vis_ws))),
        int(round(statistics.median(vis_hs))),
        int(round(statistics.median(bxs))),
        int(round(statistics.median(bys))),
        int(round(statistics.median(advs))),
    )
def extract_gsub_sequences(font):
    if "GSUB" not in font or "cmap" not in font:
        return {}, {}

    best_cmap = font.getBestCmap() or {}
    g2cp = {}
    for cp, gn in sorted(best_cmap.items()):
        if gn not in g2cp:
            g2cp[gn] = cp

    lig_substs = []
    for lkp in font["GSUB"].table.LookupList.Lookup:
        for st in lkp.SubTable:
            real_st = st.ExtSubTable if getattr(st, "LookupType", 0) == 7 else st
            if hasattr(real_st, "ligatures"):
                lig_substs.append(real_st)

    seq_to_glyph = {}
    glyph_to_seqs = {}
    for ls in lig_substs:
        for fg, lig_list in ls.ligatures.items():
            c0 = g2cp.get(fg)
            if c0 is None:
                continue
            for lig in lig_list:
                cps = [c0]
                ok = True
                for comp_g in lig.Component:
                    c_next = g2cp.get(comp_g)
                    if c_next is None:
                        ok = False
                        break
                    cps.append(c_next)
                if ok:
                    seq_t = tuple(cps)
                    seq_to_glyph[seq_t] = lig.LigGlyph
                    glyph_to_seqs.setdefault(lig.LigGlyph, []).append(seq_t)

    return seq_to_glyph, glyph_to_seqs


def detect_unicode_version_and_targets(target_cmap, target_seqs, donor_cmap):
    """Tự xác định mốc Unicode hiện tại của font đích & gom mọi mã còn thiếu từ mốc đó lên 18.0+."""
    cmap_keys = set(target_cmap.keys())
    highest_ver = "12.1 (or older)"
    highest_idx = -1

    for idx, (ver_name, probe_cps) in enumerate(UNICODE_VERSION_LAYERS):
        if ver_name == "15.1":
            if len(EMOJI_15_1_ZWJ_SEQS & set(target_seqs.keys())) >= 2:
                highest_ver = ver_name
                highest_idx = idx
        else:
            if len(probe_cps & cmap_keys) >= max(2, len(probe_cps) // 2):
                highest_ver = ver_name
                highest_idx = idx

    # Gom toàn bộ mã đơn độc quyền từ các phiên bản cao hơn highest_idx
    needed_base_cps = set()
    for idx in range(highest_idx + 1, len(UNICODE_VERSION_LAYERS)):
        ver_name, _ = UNICODE_VERSION_LAYERS[idx]
        if ver_name in EXCLUSIVE_BASE_LAYERS:
            needed_base_cps |= (EXCLUSIVE_BASE_LAYERS[ver_name] & set(donor_cmap.keys()))

    # Bổ sung bất kỳ mã đơn chuẩn nào trong các tầng mà font đích chưa có
    all_known_base = set()
    for cps in EXCLUSIVE_BASE_LAYERS.values():
        all_known_base |= cps
    needed_base_cps |= ((all_known_base & set(donor_cmap.keys())) - cmap_keys)

    need_15_1_zwj = highest_idx < 3
    return highest_ver, sorted(needed_base_cps), need_15_1_zwj

ROUND_FACE_HAND_PREFIXES = (
    "noto_u1FAEB", "noto_u1FACC", "noto_u1FADD", "noto_u1FAF9", "noto_u1FAFA",
    "noto_seq_1FAEB_", "noto_seq_1FACC_", "noto_seq_1FADD_", "noto_seq_1FAF9_", "noto_seq_1FAFA_",
)

VENDOR_SCALE_PROFILES = {
    "Samsung One UI Emoji":   {"hero_fill": 0.99, "obj_fill": 0.94, "nudge": -3},
    "Windows 11 Fluent 3D":   {"hero_fill": 0.97, "obj_fill": 0.93, "nudge": -2},
    "Apple Color Emoji":      {"hero_fill": 0.95, "obj_fill": 0.91, "nudge": -2},
}

DEFAULT_SCALE_PROFILE = {"hero_fill": 0.93, "obj_fill": 0.90, "nudge": -1}



def normalize_noto_png_to_target(raw_png, target_ppem, target_vis_w, target_vis_h, is_round_hero=False, vendor_name=""):
    """Trim viền trống của ảnh Noto 3D, may đo tỷ lệ và độ cao theo từng hãng."""
    with Image.open(io.BytesIO(raw_png)) as im:
        im = im.convert("RGBA")
        bbox = im.getbbox()
        cropped = im.crop(bbox) if bbox else im

        profile = VENDOR_SCALE_PROFILES.get(vendor_name, DEFAULT_SCALE_PROFILE)
        fill_ratio = profile["hero_fill"] if is_round_hero else profile["obj_fill"]
        y_nudge = profile["nudge"] if is_round_hero else 0

        safe_w = target_vis_w * fill_ratio
        safe_h = target_vis_h * fill_ratio
        scale = min(
            safe_w / float(max(1, cropped.width)),
            safe_h / float(max(1, cropped.height)),
        )
        pad_min = 2 if (is_round_hero and fill_ratio >= 0.98) else (4 if is_round_hero else 6)
        nw = max(1, min(target_ppem - pad_min, int(round(cropped.width * scale))))
        nh = max(1, min(target_ppem - pad_min, int(round(cropped.height * scale))))
        resized = cropped.resize((nw, nh), Image.Resampling.LANCZOS)

        canvas = Image.new("RGBA", (target_ppem, target_ppem), (0, 0, 0, 0))
        ox = (target_ppem - nw) // 2
        top_guard = 0 if y_nudge < 0 else (2 if is_round_hero else 3)
        oy = max(top_guard, (target_ppem - nh) // 2 + y_nudge)
        canvas.alpha_composite(resized, (ox, oy))

        buf = io.BytesIO()
        canvas.save(buf, format="PNG", optimize=True)
        out_bytes = buf.getvalue()

    if PNGQUANT_BIN:
        try:
            p = subprocess.run(
                [PNGQUANT_BIN, "--quality=80-98", "--speed=3", "-"],
                input=out_bytes,
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
                check=True,
            )
            if p.stdout:
                out_bytes = p.stdout
        except Exception:
            pass

    return out_bytes, target_ppem, target_ppem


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
def upgrade_font_from_noto(target_path, donor_path, out_path, lang="en"):
    t0 = time.time()
    tr = I18N.get(lang, I18N["en"])

    print(f"\n{tr['banner']}")
    print(tr["t_path"].format(file=target_path))
    print(tr["d_path"].format(file=donor_path))

    target_font = TTFont(target_path)
    donor_font = TTFont(donor_path)

    if "CBDT" not in target_font or "CBLC" not in target_font:
        raise RuntimeError("Target font must be a normalized CBDT/CBLC .ttf!")
    if "CBDT" not in donor_font or "CBLC" not in donor_font:
        raise RuntimeError("Noto donor font must be a normalized CBDT/CBLC .ttf!")

    target_cmap = dict(target_font.getBestCmap() or {})
    donor_cmap = dict(donor_font.getBestCmap() or {})
    target_upem = target_font["head"].unitsPerEm
    hmtx = target_font["hmtx"].metrics

    vendor_name = detect_target_vendor(target_font, target_path)
    print(tr["vendor"].format(v=vendor_name, upem=target_upem))

    # Đảm bảo font đích luôn có đủ ký tự điều khiển ZWJ (0x200D) và VS16 (0xFE0F) trong cmap
    t_order = list(target_font.getGlyphOrder())
    t_glyf = target_font["glyf"] if "glyf" in target_font else None
    for ctrl_cp, ctrl_name in ((0x200D, "uni200D"), (0xFE0F, "uniFE0F")):
        if ctrl_cp not in target_cmap:
            if ctrl_name not in t_order:
                t_order.append(ctrl_name)
                target_font.setGlyphOrder(t_order)
            if t_glyf is not None and ctrl_name not in t_glyf.glyphs:
                eg = Glyph()
                eg.numberOfContours = 0
                eg.xMin = eg.yMin = eg.xMax = eg.yMax = 0
                t_glyf.glyphs[ctrl_name] = eg
            hmtx[ctrl_name] = (0, 0)
            target_cmap[ctrl_cp] = ctrl_name
            for sub in target_font["cmap"].tables:
                if sub.isUnicode() and sub.format in (4, 12):
                    sub.cmap[ctrl_cp] = ctrl_name

    target_seqs, _ = extract_gsub_sequences(target_font)
    donor_seqs, _ = extract_gsub_sequences(donor_font)

    cur_ver, missing_base_cps, need_15_1_zwj = detect_unicode_version_and_targets(
        target_cmap, target_seqs, donor_cmap
    )
    print(tr["ver"].format(ver=cur_ver))
    upgrading_vers = [
        v for v, _ in UNICODE_VERSION_LAYERS
        if v in EXCLUSIVE_BASE_LAYERS and (EXCLUSIVE_BASE_LAYERS[v] & set(missing_base_cps))
    ]
    if upgrading_vers:
        print(f"⬆️  Upgrading Layers : {' -> '.join(upgrading_vers)}")

    vis_w, vis_h, med_bx, med_by, med_adv = measure_target_geometry(target_font)
    print(tr["geom"].format(vw=vis_w, vh=vis_h, bx=med_bx, by=med_by, adv=med_adv))

    missing_set = set(missing_base_cps)
    selected_seqs = {}
    for seq_cps, donor_g in donor_seqs.items():
        if seq_cps in target_seqs:
            continue
        is_new_ver_seq = any(cp in missing_set for cp in seq_cps)
        is_15_1_seq = need_15_1_zwj and (
            seq_cps in EMOJI_15_1_ZWJ_SEQS
            or (0x200D in seq_cps and any(cp in (0x1F426, 0x1F34B, 0x1F344, 0x26D3, 0x1F642) for cp in seq_cps))
        )
        if is_new_ver_seq or is_15_1_seq:
            if all(cp in target_cmap or cp in missing_set or cp in (0x200D, 0xFE0F) for cp in seq_cps):
                selected_seqs[seq_cps] = donor_g

    if not missing_base_cps and not selected_seqs:
        print(tr["up_to_date"].format(ver=cur_ver))
        target_font.save(out_path)
        return

    hex_preview = ", ".join(f"U+{c:04X}" for c in missing_base_cps[:10])
    if len(missing_base_cps) > 10:
        hex_preview += f" ... (+{len(missing_base_cps) - 10})"
    print(tr["new_cps"].format(n=len(missing_base_cps), list=hex_preview or "None"))
    print(tr["new_seqs"].format(n=len(selected_seqs)))

    sample_adv_upem = target_upem
    for probe in (0x1F600, 0x1F602, 0x2764):
        gn = target_cmap.get(probe)
        if gn and gn in hmtx and hmtx[gn][0] > 0:
            sample_adv_upem = hmtx[gn][0]
            break

    glyph_order = list(target_font.getGlyphOrder())
    glyf_table = target_font["glyf"] if "glyf" in target_font else None

    protected = {".notdef", ".null", "nonmarkingreturn", "space"} | set(target_cmap.values()) | set(target_seqs.values())
    if "COLR" in target_font:
        ct = target_font["COLR"].table
        if getattr(ct, "BaseGlyphList", None):
            protected.update(r.BaseGlyph for r in ct.BaseGlyphList.BaseGlyphPaintRecord)
        if getattr(ct, "BaseGlyphRecordArray", None):
            protected.update(r.BaseGlyph for r in ct.BaseGlyphRecordArray.BaseGlyphRecord)
    for sd in target_font["CBDT"].strikeData:
        protected.update(sd.keys())

    recyclable_slots = [gn for gn in glyph_order if gn not in protected]
    recyclable_slots.reverse()
    recycled_used = 0

    def alloc_slot(preferred):
        nonlocal recycled_used
        if recyclable_slots:
            tg = recyclable_slots.pop()
            recycled_used += 1
        else:
            tg = preferred
            if tg not in glyph_order:
                glyph_order.append(tg)
        if glyf_table is not None and tg not in glyf_table.glyphs:
            eg = Glyph()
            eg.numberOfContours = 0
            eg.xMin = eg.yMin = eg.xMax = eg.yMax = 0
            glyf_table.glyphs[tg] = eg
        hmtx[tg] = (sample_adv_upem, 0)
        return tg

    donor_to_target_gname = {}
    for cp in missing_base_cps:
        dg = donor_cmap[cp]
        donor_to_target_gname[dg] = alloc_slot(f"noto_u{cp:X}")

    for seq_cps, dg in selected_seqs.items():
        if dg not in donor_to_target_gname:
            tag = "_".join(f"{c:X}" for c in seq_cps[:4])
            donor_to_target_gname[dg] = alloc_slot(f"noto_seq_{tag}_{len(donor_to_target_gname)}")

    target_font.setGlyphOrder(glyph_order)

    # Cập nhật cmap (Format 4 & 12) cho các mã emoji mới
    for cp in missing_base_cps:
        tg = donor_to_target_gname[donor_cmap[cp]]
        target_cmap[cp] = tg
        for sub in target_font["cmap"].tables:
            if sub.isUnicode() and sub.format in (4, 12):
                if sub.format == 4 and cp > 0xFFFF:
                    continue
                sub.cmap[cp] = tg
    # Đóng gói bitmap vào tất cả strike của font đích theo đúng thước hình học đã đo
    t_cblc = target_font["CBLC"]
    t_cbdt = target_font["CBDT"]
    d_cblc = donor_font["CBLC"]
    d_cbdt = donor_font["CBDT"]

    d_best_idx = max(
        range(len(d_cblc.strikes)),
        key=lambda i: d_cblc.strikes[i].bitmapSizeTable.ppemX,
    )
    d_src_data = d_cbdt.strikeData[d_best_idx]
    base_ppem = t_cblc.strikes[0].bitmapSizeTable.ppemX

    gid_map = {n: idx for idx, n in enumerate(target_font.getGlyphOrder())}
    injected_cnt = 0

    for s_idx, c_strike in enumerate(t_cblc.strikes):
        bst = c_strike.bitmapSizeTable
        s_ppem = bst.ppemX
        ratio = s_ppem / float(max(1, base_ppem))
        s_vis_w = max(1, int(round(vis_w * ratio)))
        s_vis_h = max(1, int(round(vis_h * ratio)))
        s_bx = max(-128, min(127, int(round(med_bx * ratio))))
        s_by = max(-128, min(127, int(round(med_by * ratio))))
        s_adv = max(1, min(255, int(round(med_adv * ratio))))

        s_data = t_cbdt.strikeData[s_idx]
        for dg, tg in donor_to_target_gname.items():
            if dg not in d_src_data:
                continue
            is_hero = tg.startswith(ROUND_FACE_HAND_PREFIXES) and (vis_h >= 104)
            norm_png, w, h_px = normalize_noto_png_to_target(
                d_src_data[dg].imageData,
                s_ppem,
                s_vis_w,
                s_vis_h,
                is_round_hero=is_hero,
                vendor_name=vendor_name,
            )
            bm = C_B_D_T_.cbdt_bitmap_format_17(b"", target_font)
            sm = E_B_D_T_.SmallGlyphMetrics()
            sm.height = min(255, h_px)
            sm.width = min(255, w)
            sm.BearingX = s_bx
            sm.BearingY = s_by
            sm.Advance = s_adv
            bm.metrics = sm
            bm.imageData = norm_png
            s_data[tg] = bm
            if s_idx == 0:
                injected_cnt += 1

        sorted_g = sorted(s_data.keys(), key=lambda x: gid_map[x])
        bst.startGlyphIndex = gid_map[sorted_g[0]]
        bst.endGlyphIndex = gid_map[sorted_g[-1]]
        groups = group_contiguous_gids(sorted_g, gid_map)

        new_subtables = []
        for grp in groups:
            sub = E_B_L_C_.eblc_index_sub_table_1(b"", target_font)
            sub.indexFormat = 1
            sub.imageFormat = 17
            sub.firstGlyphIndex = gid_map[grp[0]]
            sub.lastGlyphIndex = gid_map[grp[-1]]
            sub.names = grp
            new_subtables.append(sub)

        c_strike.indexSubTables = new_subtables
        bst.numberOfIndexSubTables = len(new_subtables)

    # Nối quy tắc GSUB mới vào bảng LigatureSubst của font đích
    if selected_seqs and "GSUB" in target_font:
        lig_subst = None
        for lkp in target_font["GSUB"].table.LookupList.Lookup:
            for st in lkp.SubTable:
                real_st = st.ExtSubTable if getattr(st, "LookupType", 0) == 7 else st
                if hasattr(real_st, "ligatures"):
                    lig_subst = real_st
                    break
            if lig_subst is not None:
                break

        if lig_subst is not None:
            ligs = lig_subst.ligatures
            for seq_cps, dg in selected_seqs.items():
                tg = donor_to_target_gname[dg]
                seq_g = [target_cmap[cp] for cp in seq_cps]
                fg = seq_g[0]
                lig = otTables.Ligature()
                lig.Component = list(seq_g[1:])
                lig.CompCount = len(seq_g)
                lig.LigGlyph = tg
                ligs.setdefault(fg, []).append(lig)

            for fg in ligs:
                ligs[fg].sort(key=lambda l: l.CompCount, reverse=True)

            if "GDEF" in target_font and getattr(target_font["GDEF"].table, "GlyphClassDef", None) is not None:
                cdefs = target_font["GDEF"].table.GlyphClassDef.classDefs
                for tg in donor_to_target_gname.values():
                    cdefs[tg] = 2

    print(tr["injected"].format(n=injected_cnt, v=vendor_name))
    print(tr["budget"].format(
        total=len(glyph_order),
        used=recycled_used,
        free=len(recyclable_slots) + (65535 - len(glyph_order)),
    ))
    print(tr["save"].format(file=out_path))
    target_font.save(out_path)
    target_font.close()
    donor_font.close()

    mb = os.path.getsize(out_path) / (1024 * 1024)
    print(tr["done"].format(sec=time.time() - t0, mb=mb))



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
        t_in = input(tr["p_target"].format(default="AppleEmoji_Win11_109.ttf")).strip().strip('"') or "AppleEmoji_Win11_109.ttf"
        d_in = input(tr["p_donor"].format(default="Noto-3D-Win11.ttf")).strip().strip('"') or "Noto-3D-Win11.ttf"
        o_in = input(tr["p_out"].format(default="Emoji_U18_Upgraded.ttf")).strip().strip('"') or "Emoji_U18_Upgraded.ttf"
        try:
            upgrade_font_from_noto(t_in, d_in, o_in, lang=lang)
        except Exception as exc:
            print(f"\n[FAILED] {type(exc).__name__}: {exc}")
        if input(tr["again"]).strip() == "0":
            print(tr["bye"])
            break


if __name__ == "__main__":
    if len(sys.argv) == 1:
        run_interactive_wizard()
    else:
        p = argparse.ArgumentParser(description="Universal Multi-Vendor Emoji Upgrader (U13.0 -> U18.0+)")
        p.add_argument("target_ttf", help="Target vendor CBDT .ttf font (Apple, Samsung, JoyPixels, Twemoji...)")
        p.add_argument("donor_ttf", help="Reference Google Noto 3D U18+ CBDT .ttf font")
        p.add_argument("output_ttf", help="Output upgraded .ttf font")
        p.add_argument("--lang", choices=["en", "vi", "zh", "ru"], default="en", help="UI language")
        args = p.parse_args()
        upgrade_font_from_noto(args.target_ttf, args.donor_ttf, args.output_ttf, lang=args.lang)

