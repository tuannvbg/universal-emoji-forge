#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
 merge_emoji_into_honor_font_pro.py
 Smart Vendor-Aware Honor / Huawei .HWT Emoji Packager (PC & Termux Optimized)
--------------------------------------------------------------------------------
 Idea & Debug : tuannvbg (https://github.com)
 Code by      : Google Gemini
 Date         : 2026-11-30
--------------------------------------------------------------------------------
 🇺🇸 [EN] Auto-detects Apple / Samsung OneUI / Noto 3D / Win11 Fluent fonts,
          verifies missing CBDT symbol bitmaps (♀, ♂, ⚕) & syncs GDEF + VS16.
 🇻🇳 [VI] Tự động nhận diện nguồn Apple / Samsung OneUI / Noto 3D / Win11 Fluent,
          kiểm chứng bitmap (♀, ♂, ⚕) & đồng bộ GDEF + VS16 Format 14 cho MagicOS.
 🇨🇳 [ZH] 自动识别苹果 / 三星 OneUI / Noto 3D / Win11 字体，验证缺失位图并同步 GDEF。
 🇷🇺 [RU] Автоопределение Apple / Samsung OneUI / Noto 3D / Win11 и синхронизация GDEF.
================================================================================

"""

import argparse
import copy
import importlib.util
import io
import os
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile

if sys.platform == "win32":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")


def is_termux() -> bool:
    return (
        "com.termux" in (sys.executable or "")
        or "TERMUX_VERSION" in os.environ
        or os.path.exists("/data/data/com.termux")
    )


def ensure_packages():
    if is_termux() and importlib.util.find_spec("PIL") is None:
        print("📦 [Termux] Installing python-pillow...")
        subprocess.run(["pkg", "install", "-y", "python-pillow"], check=False)

    required = {"fontTools": "fonttools", "PIL": "pillow"}
    missing = [pkg for mod, pkg in required.items() if importlib.util.find_spec(mod) is None]
    if not missing:
        return

    print(f"\n[*] Installing missing packages: {', '.join(missing)}...")
    pip_cmd = [sys.executable, "-m", "pip", "install", *missing]
    try:
        subprocess.check_call(pip_cmd)
    except subprocess.CalledProcessError:
        subprocess.check_call(pip_cmd + ["--break-system-packages"])
    importlib.invalidate_caches()


ensure_packages()

from PIL import Image, ImageDraw, ImageFont
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables import C_B_D_T_, otTables
from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
from fontTools.ttLib.tables._g_l_y_f import Glyph
from fontTools.ttLib.tables.E_B_L_C_ import eblc_index_sub_table_1


LANG_PACK = {
    "en": {
        "label": "🇺🇸 English",
        "banner": "HONOR / HUAWEI .HWT THEME PACKAGER (Vendor-Aware Pro)",
        "prompt_tpl": "Enter template .hwt path (Enter for '{default}'): ",
        "prompt_emj": "Enter patched emoji .ttf path (Enter for '{default}'): ",
        "prompt_out": "Enter output .hwt theme name (Enter for '{default}'): ",
        "err_missing": "[ERROR] File not found: {path}",
        "err_limit": "[ERROR] Exceeded 65,535 glyph limit ({count})!",
        "err_space": "[ERROR] Not enough free disk space (need ~80 MB)!",
        "step_extract": "[*] Extracting base system font from {tpl}...",
        "step_merge": "[*] Merging emojis, 262 flags, GDEF & VS16 (Format 14) into Honor font...",
        "info_stats": "[*] Integrated {bmp} bitmaps ({vs16} VS16 Format 14 synced) & {gsub} GSUB rules.",
        "info_glyphs": "[*] Total Honor font glyphs: {count} / 65535",
        "fallback_rm": "[*] Stripped {n} arrow/punctuation mappings from cmap (system fallback preserved)",
        "step_pack": "[*] Packaging {out} (Theme Title: {title})...",
        "done_msg": "[SUCCESS] Done in {sec:.2f}s! Theme ready: {out} ({mb:.2f} MB)",
        "next_action": "\nNext step:\n  (1) Return to main menu\n  (0) Exit program\nYour choice (1/0): ",
        "bye": "Goodbye! Copy the .hwt file to Honor/Themes and apply in Themes app!",
    },
    "vi": {
        "label": "🇻🇳 Tiếng Việt",
        "banner": "CÔNG CỤ ĐÓNG GÓI THEME .HWT HONOR / HUAWEI (Nhận Diện Đa Nguồn Pro)",
        "prompt_tpl": "Nhập đường dẫn file .hwt mẫu (Enter để dùng '{default}'): ",
        "prompt_emj": "Nhập đường dẫn file font emoji đã vá (Enter để dùng '{default}'): ",
        "prompt_out": "Nhập tên file .hwt đầu ra (Enter để dùng '{default}'): ",
        "err_missing": "[LỖI] Không tìm thấy file: {path}",
        "err_limit": "[LỖI] Vượt quá giới hạn 65.535 glyph ({count})!",
        "err_space": "[LỖI] Không đủ dung lượng trống (cần khoảng 80 MB)!",
        "step_extract": "[*] Đang trích xuất font hệ thống gốc từ {tpl}...",
        "step_merge": "[*] Đang nhúng emoji, 262 cờ, GDEF & VS16 (Format 14) vào font Honor...",
        "info_stats": "[*] Đã tích hợp {bmp} ảnh bitmap (đồng bộ {vs16} VS16 Format 14) & {gsub} quy tắc GSUB.",
        "info_glyphs": "[*] Tổng số glyph trong font Honor: {count} / 65535",
        "fallback_rm": "[*] Đã gỡ {n} mapping mũi tên/gạch khỏi cmap (để hệ thống fallback)",
        "step_pack": "[*] Đang đóng gói thành {out} (Tên chủ đề: {title})...",
        "done_msg": "[THÀNH CÔNG] Xong trong {sec:.2f} giây! File theme mới: {out} ({mb:.2f} MB)",
        "next_action": "\nBạn muốn làm gì tiếp theo?\n  (1) Quay lại menu chính\n  (0) Thoát chương trình\nLựa chọn của bạn (1/0): ",
        "bye": "Tạm biệt! Hãy chép file .hwt vào thư mục Honor/Themes và áp dụng nhé!",
    },
    "zh": {
        "label": "🇨🇳 中文",
        "banner": "荣耀 / 华为 .HWT 表情主题打包工具 (智能多源识别版)",
        "prompt_tpl": "请输入模板 .hwt 文件路径 (回车使用 '{default}'): ",
        "prompt_emj": "请输入已修补的表情 .ttf 路径 (回车使用 '{default}'): ",
        "prompt_out": "请输入输出 .hwt 主题文件名 (回车使用 '{default}'): ",
        "err_missing": "[错误] 找不到文件: {path}",
        "err_limit": "[错误] 超出系统 65,535 字形上限 ({count})！",
        "err_space": "[错误] 磁盘空间不足 (需要约 80 MB)！",
        "step_extract": "[*] 正在从 {tpl} 提取原始系统字体...",
        "step_merge": "[*] 正在将表情、262 国旗、GDEF 及 VS16 (Format 14) 嵌入荣耀字体...",
        "info_stats": "[*] 已集成 {bmp} 张位图 (同步 {vs16} 个 VS16 Format 14) 及 {gsub} 条 GSUB 规则。",
        "info_glyphs": "[*] 荣耀字体总字形数: {count} / 65535",
        "fallback_rm": "[*] 已从 cmap 中移除 {n} 个箭头/标点映射（保留系统默认回退）",
        "step_pack": "[*] 正在打包生成 {out} (主题名称: {title})...",
        "done_msg": "[成功] 耗时 {sec:.2f} 秒完成！新主题文件: {out} ({mb:.2f} MB)",
        "next_action": "\n接下来您想做什么？\n  (1) 返回主菜单\n  (0) 退出程序\n请输入选项 (1/0): ",
        "bye": "再见！请将 .hwt 文件复制到 Honor/Themes 目录并在主题应用中启用！",
    },
    "ru": {
        "label": "🇷🇺 Русский",
        "banner": "СБОРЩИК ТЕМ .HWT ДЛЯ HONOR / HUAWEI (Умное автоопределение)",
        "prompt_tpl": "Введите путь к шаблону .hwt (Enter для '{default}'): ",
        "prompt_emj": "Введите путь к шрифту эмодзи .ttf (Enter для '{default}'): ",
        "prompt_out": "Введите имя выходной темы .hwt (Enter для '{default}'): ",
        "err_missing": "[ОШИБКА] Файл не найден: {path}",
        "err_limit": "[ОШИБКА] Превышен лимит в 65 535 глифов ({count})!",
        "err_space": "[ОШИБКА] Недостаточно места на диске (нужно ~80 МБ)!",
        "step_extract": "[*] Извлечение системного шрифта из {tpl}...",
        "step_merge": "[*] Внедрение эмодзи, 262 флагов, GDEF и VS16 (Format 14) в шрифт Honor...",
        "info_stats": "[*] Интегрировано {bmp} битмапов (синхр. {vs16} VS16 Format 14) и {gsub} правил GSUB.",
        "info_glyphs": "[*] Всего глифов в шрифте Honor: {count} / 65535",
        "fallback_rm": "[*] Удалено {n} маппингов стрелок/пунктуации из cmap (системный фолбэк сохранён)",
        "step_pack": "[*] Упаковка {out} (Название темы: {title})...",
        "done_msg": "[ГОТОВО] Завершено за {sec:.2f} сек! Тема готова: {out} ({mb:.2f} МБ)",
        "next_action": "\nЧто вы хотите сделать дальше?\n  (1) Вернуться в главное меню\n  (0) Выйти из программы\nВаш выбор (1/0): ",
        "bye": "До свидания! Скопируйте файл .hwt в папку Honor/Themes и примените его!",
    },
}
def group_consecutive(items):
    if not items:
        return []
    groups, it = [], iter(items)
    curr = list((next(it),))
    for item in it:
        gid, _ = item
        prev_gid, _ = curr[-1]
        if gid == prev_gid + 1:
            curr.append(item)
        else:
            groups.append(curr)
            curr = list((item,))
    groups.append(curr)
    return groups


def extract_ligatures(font):
    rules = []
    if "GSUB" not in font or not font["GSUB"].table.LookupList:
        return rules
    for lookup in font["GSUB"].table.LookupList.Lookup:
        subs = [getattr(s, "ExtSubTable", s) for s in lookup.SubTable] if lookup.LookupType == 7 else lookup.SubTable
        for st in subs:
            for first, records in (getattr(st, "ligatures", None) or {}).items():
                for rec in records:
                    rules.append((first, list(rec.Component), rec.LigGlyph))
    return rules


def detect_emoji_source_vendor(emoji_font, emoji_path=""):
    raw_names = os.path.basename(emoji_path).lower() + " "
    if "name" in emoji_font:
        for r in emoji_font["name"].names:
            try:
                raw_names += " " + r.toUnicode().lower()
            except Exception:
                pass
    gset = set(emoji_font.getGlyphOrder())
    is_apple_arch = any(g.startswith(("synth.", "u1F468.0", "u1F469.0")) for g in gset)

    if "samsung" in raw_names or "oneui" in raw_names or "one ui" in raw_names:
        return "SAMSUNG_ONEUI"
    if "joypixels" in raw_names or "emojione" in raw_names:
        return "JOYPIXELS"
    if "apple" in raw_names or is_apple_arch:
        return "APPLE"
    if "noto" in raw_names or "google" in raw_names:
        return "NOTO"
    return "FLUENT"


def copy_vector_glyph_scaled(src_font, src_gname, dst_glyf, dst_gname, scale_factor):
    if "glyf" not in src_font or src_gname not in src_font["glyf"].glyphs:
        return False
    src_g = src_font["glyf"].glyphs[src_gname]
    if getattr(src_g, "numberOfContours", 0) <= 0:
        return False
    try:
        gset = src_font.getGlyphSet()
        pen = TTGlyphPen(None)
        gset[src_gname].draw(TransformPen(pen, (scale_factor, 0, 0, scale_factor, 0, 0)))
        dst_glyf[dst_gname] = pen.glyph()
        return True
    except Exception:
        return False


def extract_system_emoji_png(cp, ppem):
    sys_emoji_paths = [
        "Noto-3D-Win11.ttf",
        "Noto3D_109.ttf",
        r"C:\Windows\Fonts\seguiemj.ttf",
        "/system/fonts/NotoColorEmoji.ttf",
        "/product/fonts/NotoColorEmoji.ttf",
    ]
    for fpath in sys_emoji_paths:
        if not os.path.isfile(fpath):
            continue
        try:
            sfont = TTFont(fpath, lazy=True)
            scmap = sfont.getBestCmap() or {}
            gname = scmap.get(cp)
            vs16_g = scmap.get(0xFE0F)

            for t in sfont["cmap"].tables:
                if t.format == 14 and hasattr(t, "uvsDict"):
                    for u_cp, var_g in t.uvsDict.get(0xFE0F, []):
                        if u_cp == cp and var_g:
                            gname = var_g
                            break

            if gname and vs16_g and "GSUB" in sfont:
                for lkp in sfont["GSUB"].table.LookupList.Lookup:
                    for st in lkp.SubTable:
                        real_st = st.ExtSubTable if getattr(st, "LookupType", 0) == 7 else st
                        for lig in (getattr(real_st, "ligatures", None) or {}).get(gname, []):
                            if lig.Component == [vs16_g]:
                                gname = lig.LigGlyph
                                break

            if gname and "CBDT" in sfont:
                best_idx = max(
                    range(len(sfont["CBLC"].strikes)),
                    key=lambda i: sfont["CBLC"].strikes[i].bitmapSizeTable.ppemX,
                )
                sdata = sfont["CBDT"].strikeData[best_idx]
                if gname in sdata and sdata[gname].imageData:
                    with Image.open(io.BytesIO(sdata[gname].imageData)) as im:
                        im = im.convert("RGBA")
                        if im.width != ppem or im.height != ppem:
                            im = im.resize((ppem, ppem), Image.Resampling.LANCZOS)
                        buf = io.BytesIO()
                        im.save(buf, format="PNG", optimize=True)
                        sfont.close()
                        return buf.getvalue()
            sfont.close()
        except Exception:
            continue
    return None


def render_apple_vector_to_png(cp, ppem):
    sys_png = extract_system_emoji_png(cp, ppem)
    if sys_png:
        return sys_png

    specs = {
        0x2640: ("\u2640", (175, 82, 222)),
        0x2642: ("\u2642", (0, 122, 255)),
        0x2695: ("\u2695", (255, 59, 48)),
    }
    ch, bg_rgb = specs.get(cp, ("\u2640", (142, 142, 147)))
    pad = max(2, int(ppem * 0.06))
    radius = int(ppem * 0.22)
    img = Image.new("RGBA", (ppem, ppem), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle(
        [pad, pad, ppem - pad - 1, ppem - pad - 1],
        radius=radius,
        fill=(*bg_rgb, 255),
    )

    sym_fonts = [
        r"C:\Windows\Fonts\seguisym.ttf",
        r"C:\Windows\Fonts\segoeui.ttf",
        "/system/fonts/NotoSansSymbols-Regular.ttf",
        "/system/fonts/DejaVuSans.ttf",
    ]
    fpath = next((p for p in sym_fonts if os.path.isfile(p)), None)
    if fpath:
        try:
            fnt = ImageFont.truetype(fpath, int(ppem * 0.64))
            x0, y0, x1, y1 = draw.textbbox((0, 0), ch, font=fnt)
            draw.text(((ppem - (x1 - x0)) / 2 - x0, (ppem - (y1 - y0)) / 2 - y0), ch, font=fnt, fill=(255, 255, 255, 255))
        except Exception:
            pass

    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    return buf.getvalue()
def sync_gdef_for_honor(base_font, name_map, zw_dest_names, lig_dest_names):
    if "GDEF" not in base_font:
        gdef_table = otTables.GDEF()
        gdef_table.Version = 0x00010000
        gdef_table.GlyphClassDef = otTables.GlyphClassDef()
        gdef_table.GlyphClassDef.classDefs = {}
        gdef = newTable("GDEF")
        gdef.table = gdef_table
        base_font["GDEF"] = gdef

    gdef_tbl = base_font["GDEF"].table
    if not hasattr(gdef_tbl, "GlyphClassDef") or gdef_tbl.GlyphClassDef is None:
        gdef_tbl.GlyphClassDef = otTables.GlyphClassDef()
        gdef_tbl.GlyphClassDef.classDefs = {}

    cdefs = gdef_tbl.GlyphClassDef.classDefs
    for dgname in name_map.values():
        if dgname in zw_dest_names:
            cdefs[dgname] = 3
        elif dgname in lig_dest_names:
            cdefs[dgname] = 2
        else:
            cdefs[dgname] = 1


def extract_vs16_color_map(emoji_font, emoji_cmap, lig_rules):
    if "CBDT" not in emoji_font:
        return {}
    cbdt_keys = set(next(iter(emoji_font["CBDT"].strikeData)).keys())
    rev_cmap = {v: k for k, v in emoji_cmap.items()}
    direct_map = {}

    for table in emoji_font["cmap"].tables:
        if table.format == 14 and hasattr(table, "uvsDict"):
            for cp, var_gname in table.uvsDict.get(0xFE0F, []):
                actual_gname = var_gname or emoji_cmap.get(cp)
                if actual_gname and actual_gname in cbdt_keys:
                    direct_map[cp] = actual_gname

    vs16_name = emoji_cmap.get(0xFE0F)
    if vs16_name:
        for first, comps, lig_glyph in lig_rules:
            if comps == list((vs16_name,)) and lig_glyph in cbdt_keys and first in rev_cmap:
                direct_map[rev_cmap[first]] = lig_glyph

    return direct_map


def check_disk_space(min_mb=80):
    try:
        return shutil.disk_usage(".").free >= min_mb * 1024 * 1024
    except Exception:
        return True


def merge_emoji_into_hwt(template_hwt, emoji_ttf, out_hwt="Win11_3D_Honor.hwt", lang="en"):
    t0 = time.time()
    txt = LANG_PACK.get(lang, LANG_PACK["en"])

    if not os.path.isfile(template_hwt):
        raise FileNotFoundError(txt["err_missing"].format(path=template_hwt))
    if not os.path.isfile(emoji_ttf):
        raise FileNotFoundError(txt["err_missing"].format(path=emoji_ttf))
    if not check_disk_space(80):
        raise RuntimeError(txt["err_space"])

    tmp_dir = tempfile.mkdtemp(prefix="honor_emoji_")
    temp_base = os.path.join(tmp_dir, "_temp_base_honor.ttf")
    temp_merged = os.path.join(tmp_dir, "_temp_merged_honor.ttf")

    try:
        print(txt["step_extract"].format(tpl=template_hwt))
        with zipfile.ZipFile(template_hwt, "r") as zin:
            with open(temp_base, "wb") as f:
                f.write(zin.read("fonts/DroidSansChinese.ttf"))

        base_font = TTFont(temp_base, lazy=False)
        emoji_font = TTFont(emoji_ttf, lazy=False)

        vendor = detect_emoji_source_vendor(emoji_font, emoji_ttf)
        print(f"[*] Detected Source Vendor: {vendor}")
        print(txt["step_merge"])

        base_order = list(base_font.getGlyphOrder())
        base_set = set(base_order)
        base_cmap = base_font.getBestCmap() or {}
        emoji_cmap = emoji_font.getBestCmap() or {}
        lig_rules = extract_ligatures(emoji_font)
        vs16_direct = extract_vs16_color_map(emoji_font, emoji_cmap, lig_rules)

        emoji_strike = next(iter(emoji_font["CBLC"].strikes))
        emoji_cbdt = next(iter(emoji_font["CBDT"].strikeData))
        ppem = emoji_strike.bitmapSizeTable.ppemY

        symbol_cps = {0x2640, 0x2642, 0x2695}
        missing_symbol_cps = {
            cp for cp in symbol_cps
            if emoji_cmap.get(cp) not in emoji_cbdt
        }
        if missing_symbol_cps:
            print(f"[*] Verified {len(missing_symbol_cps)} text-style symbols missing bitmap in CBDT -> syncing fallback...")

        glyf = base_font["glyf"]
        hmtx = base_font["hmtx"].metrics
        upm = base_font["head"].unitsPerEm
        emoji_upem = emoji_font["head"].unitsPerEm
        vec_scale = upm / float(emoji_upem)
        px_adv = max(1, min(255, round(upm * ppem / upm)))

        target_adv = upm
        for probe in (0x1F600, 0x1F602, 0x2764):
            gname = base_cmap.get(probe)
            if gname and gname in hmtx:
                adv_w, _ = hmtx[gname]
                if adv_w > 0:
                    target_adv = int(adv_w)
                    px_adv = max(1, min(255, round(target_adv * ppem / upm)))
                    break

        for tag in ("CBDT", "CBLC", "COLR", "CPAL", "sbix", "SVG "):
            if tag in base_font:
                del base_font[tag]
        name_map = {}

        def get_or_add_glyph(egname, zero_width=False):
            if egname in name_map:
                return name_map[egname]
            cand = "w11_" + egname
            idx = 1
            while cand in base_set:
                cand = f"w11_{egname}_{idx}"
                idx += 1
            base_set.add(cand)
            base_order.append(cand)
            name_map[egname] = cand
            g = Glyph()
            g.numberOfContours = 0
            g.xMin = g.yMin = g.xMax = g.yMax = 0
            glyf[cand] = g
            hmtx[cand] = (0 if zero_width else target_adv, 0)
            return cand

        zw_names = {emoji_cmap[c] for c in (0x200D, 0xFE0F, 0x20E3) if c in emoji_cmap}
        mark_cps = (
            {0x200D, 0xFE0F, 0x20E3}
            | set(range(0x1F3FB, 0x1F400))
            | set(range(0xE0020, 0xE0080))
        )
        mark_egnames = {emoji_cmap[c] for c in mark_cps if c in emoji_cmap}

        effective_cmap = dict(emoji_cmap)
        effective_cmap.update(vs16_direct)

        FALLBACK_CHARS = {
            0x2190, 0x2191, 0x2192, 0x2193, 0x2194, 0x2195,
            0x2196, 0x2197, 0x2198, 0x2199, 0x21D0, 0x21D1,
            0x21D2, 0x21D3, 0x21E6, 0x21E7, 0x21E8, 0x21E9,
            0x2794, 0x2799, 0x279A, 0x2798, 0x27A4, 0x279F,
            0x27A0, 0x2012, 0x2013, 0x2014, 0x2015, 0x2026,
            0x2500, 0x2501, 0x2504, 0x2505, 0x2508, 0x2509,
            0x2039, 0x203A, 0x00AB, 0x00BB, 0x2018, 0x2019,
            0x201C, 0x201D,
        }

        for force_cp in (0x2696, 0x2708, 0x2764, 0x1F3F3):
            if force_cp in effective_cmap:
                vs16_direct[force_cp] = effective_cmap[force_cp]

        for cp, egname in effective_cmap.items():
            if cp in FALLBACK_CHARS:
                continue
            if cp < 0x2000 and cp not in (0x00A9, 0x00AE):
                continue
            is_zw = (cp in (0x200D, 0xFE0F) or (0xE0020 <= cp <= 0xE007F))
            dest_gname = get_or_add_glyph(egname, zero_width=is_zw)
            if cp in missing_symbol_cps:
                copy_vector_glyph_scaled(emoji_font, egname, glyf, dest_gname, vec_scale)
            for table in base_font["cmap"].tables:
                if table.isUnicode() and table.format in (4, 12):
                    if table.format == 4 and cp > 0xFFFF:
                        continue
                    table.cmap[cp] = dest_gname

        base_font["cmap"].tables = [
            t for t in base_font["cmap"].tables
            if t.platformID == 3 and t.format in (4, 12)
        ]

        if vs16_direct:
            base_font["cmap"].tables = [t for t in base_font["cmap"].tables if t.format != 14]
            sub14 = CmapSubtable.newSubtable(14)
            sub14.platformID = 0
            sub14.platEncID = 5
            sub14.language = 0
            sub14.cmap = {}
            sub14.uvsDict = {0xFE0F: [(cp, None) for cp in sorted(vs16_direct.keys())]}
            base_font["cmap"].tables.append(sub14)
        mapped_rules, seen_rules, lig_dest_names = [], set(), set()
        for first, comps, lig_glyph in lig_rules:
            if lig_glyph not in emoji_cbdt:
                continue
            d_first = get_or_add_glyph(first, zero_width=(first in zw_names))
            d_comps = [get_or_add_glyph(c, zero_width=(c in zw_names)) for c in comps]
            d_lig = get_or_add_glyph(lig_glyph)
            lig_dest_names.add(d_lig)
            key = (d_first, tuple(d_comps))
            if key not in seen_rules:
                seen_rules.add(key)
                mapped_rules.append((d_first, d_comps, d_lig))
        if 0xFE0F in emoji_cmap:
            d_vs16 = get_or_add_glyph(emoji_cmap[0xFE0F], zero_width=True)
            for color_egname in set(vs16_direct.values()):
                d_color = get_or_add_glyph(color_egname)
                lig_dest_names.add(d_color)
                key = (d_color, (d_vs16,))
                if key not in seen_rules:
                    seen_rules.add(key)
                    mapped_rules.append((d_color, [d_vs16], d_color))

        if len(base_order) > 65535:
            raise RuntimeError(txt["err_limit"].format(count=len(base_order)))

        new_cbdt_data, valid_bitmap_names = {}, []
        for egname, dgname in name_map.items():
            if egname in emoji_cbdt:
                src_bmp = emoji_cbdt[egname]
                new_bmp = C_B_D_T_.cbdt_bitmap_format_17(data=b"", ttFont=base_font)
                new_bmp.metrics = C_B_D_T_.SmallGlyphMetrics()
                new_bmp.metrics.height = src_bmp.metrics.height
                new_bmp.metrics.width = src_bmp.metrics.width
                new_bmp.metrics.BearingX = src_bmp.metrics.BearingX
                new_bmp.metrics.BearingY = src_bmp.metrics.BearingY
                new_bmp.metrics.Advance = px_adv
                new_bmp.imageData = src_bmp.imageData
                new_cbdt_data[dgname] = new_bmp
                valid_bitmap_names.append(dgname)

        for cp in missing_symbol_cps:
            egname = emoji_cmap.get(cp)
            dgname = name_map.get(egname)
            if dgname and dgname not in new_cbdt_data:
                png_bytes = render_apple_vector_to_png(cp, ppem)
                if png_bytes:
                    new_bmp = C_B_D_T_.cbdt_bitmap_format_17(data=b"", ttFont=base_font)
                    new_bmp.metrics = C_B_D_T_.SmallGlyphMetrics()
                    new_bmp.metrics.height = ppem
                    new_bmp.metrics.width = ppem
                    new_bmp.metrics.BearingX = 0
                    new_bmp.metrics.BearingY = min(127, ppem)
                    new_bmp.metrics.Advance = px_adv
                    new_bmp.imageData = png_bytes
                    new_cbdt_data[dgname] = new_bmp
                    valid_bitmap_names.append(dgname)

        base_font.setGlyphOrder(base_order)
        base_font["maxp"].numGlyphs = len(base_order)
        if "hhea" in base_font:
            base_font["hhea"].numberOfHMetrics = len(base_order)

        mark_dest_names = {name_map[z] for z in mark_egnames if z in name_map}
        sync_gdef_for_honor(base_font, name_map, mark_dest_names, lig_dest_names)

        reverse = base_font.getReverseGlyphMap(rebuild=True)
        valid_pairs = sorted([(reverse[n], n) for n in valid_bitmap_names])
        first_gid, _ = next(iter(valid_pairs))
        last_gid, _ = valid_pairs[-1]

        cbdt = newTable("CBDT")
        cbdt.version = 3.0
        cbdt.strikeData = list((new_cbdt_data,))
        cblc = newTable("CBLC")
        cblc.version = 3.0
        strike = copy.deepcopy(emoji_strike)
        strike.bitmapSizeTable.startGlyphIndex = first_gid
        strike.bitmapSizeTable.endGlyphIndex = last_gid

        subtables = []
        for grp in group_consecutive(valid_pairs):
            gf, _ = next(iter(grp))
            gl, _ = grp[-1]
            sub = eblc_index_sub_table_1(None, base_font)
            sub.indexFormat = 1
            sub.imageFormat = 17
            sub.imageDataOffset = 0
            sub.names = [n for _, n in grp]
            sub.firstGlyphIndex = gf
            sub.lastGlyphIndex = gl
            sub.locations = []
            subtables.append(sub)

        strike.indexSubTables = subtables
        strike.bitmapSizeTable.numberOfIndexSubTables = len(subtables)
        cblc.strikes = list((strike,))
        base_font["CBDT"], base_font["CBLC"] = cbdt, cblc

        if mapped_rules and "GSUB" in base_font:
            gsub = base_font["GSUB"].table
            lig_sub = otTables.LigatureSubst()
            lig_sub.ligatures = {}
            mapped_rules.sort(key=lambda r: len(r[1]), reverse=True)
            for d_first, d_comps, d_lig in mapped_rules:
                rec = otTables.Ligature()
                rec.Component = d_comps
                rec.CompCount = len(d_comps) + 1
                rec.LigGlyph = d_lig
                lig_sub.ligatures.setdefault(d_first, []).append(rec)

            lookup = otTables.Lookup()
            lookup.LookupType = 4
            lookup.LookupFlag = 0
            lookup.SubTable = list((lig_sub,))
            lookup.SubTableCount = 1
            gsub.LookupList.Lookup.append(lookup)
            gsub.LookupList.LookupCount = len(gsub.LookupList.Lookup)
            new_idx = len(gsub.LookupList.Lookup) - 1
            for fr in gsub.FeatureList.FeatureRecord:
                if fr.FeatureTag in ("ccmp", "liga", "rlig"):
                    fr.Feature.LookupListIndex.insert(0, new_idx)
                    fr.Feature.LookupCount = len(fr.Feature.LookupListIndex)

        print(txt["info_stats"].format(bmp=len(valid_pairs), vs16=len(vs16_direct), gsub=len(mapped_rules)))
        print(txt["info_glyphs"].format(count=len(base_order)))

        removed = 0
        for table in base_font["cmap"].tables:
            if not (table.isUnicode() and table.format in (4, 12)):
                continue
            for cp in list(FALLBACK_CHARS):
                if cp in table.cmap:
                    del table.cmap[cp]
                    removed += 1
        if removed:
            print(txt["fallback_rm"].format(n=removed))
           
        base_font.save(temp_merged)
        base_font.close()
        emoji_font.close()

        theme_title, _ = os.path.splitext(os.path.basename(out_hwt))
        print(txt["step_pack"].format(out=out_hwt, title=theme_title))
        with zipfile.ZipFile(template_hwt, "r") as zin, zipfile.ZipFile(out_hwt, "w", compression=zipfile.ZIP_STORED) as zout:
            for item in zin.infolist():
                if item.filename == "fonts/DroidSansChinese.ttf":
                    zout.write(temp_merged, "fonts/DroidSansChinese.ttf")
                elif item.filename == "description.xml":
                    xml = zin.read(item.filename).decode("utf-8", errors="ignore")
                    if "<title>" in xml and "</title>" in xml:
                        s, e = xml.index("<title>") + 7, xml.index("</title>")
                        xml = xml[:s] + theme_title + xml[e:]
                    zout.writestr(item, xml.encode("utf-8"))
                else:
                    zout.writestr(item, zin.read(item.filename))

        size_mb = os.path.getsize(out_hwt) / (1024 * 1024)
        print("=" * 72)
        print(txt["done_msg"].format(sec=time.time() - t0, out=out_hwt, mb=size_mb))
        print("=" * 72)
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)

def run_interactive_wizard():
    lang_keys = ("en", "vi", "zh", "ru")
    while True:
        print("\n" + "=" * 72)
        print(" SELECT LANGUAGE / CHỌN NGÔN NGỮ / 选择语言 / ВЫБЕРИТЕ ЯЗЫК")
        print("=" * 72)
        for idx, k in enumerate(lang_keys, 1):
            print(f"  ({idx}) {LANG_PACK[k]['label']}")
        print("  (0) Exit / Thoát / 退出 / Выход")

        choice = input("\n👉 Choice (1-4, default=1): ").strip()
        if choice == "0":
            print(LANG_PACK["en"]["bye"])
            break

        lang = lang_keys[int(choice) - 1] if choice in ("1", "2", "3", "4") else "en"
        txt = LANG_PACK[lang]
        tpl_in = input(txt["prompt_tpl"].format(default="template.hwt")).strip().strip('"') or "template.hwt"
        emj_in = input(txt["prompt_emj"].format(default="AppleEmoji_U18_Hybrid.ttf")).strip().strip('"') or "AppleEmoji_U18_Hybrid.ttf"
        out_in = input(txt["prompt_out"].format(default="AppleEmoji_U18_Honor.hwt")).strip().strip('"') or "AppleEmoji_U18_Honor.hwt"
        try:
            merge_emoji_into_hwt(tpl_in, emj_in, out_in, lang=lang)
        except Exception as exc:
            print(f"\n[FAILED] {type(exc).__name__}: {exc}")
        if input(txt["next_action"]).strip() == "0":
            print(txt["bye"])
            break


if __name__ == "__main__":
    if len(sys.argv) == 1:
        run_interactive_wizard()
    else:
        parser = argparse.ArgumentParser(description="Honor/Huawei .hwt Emoji Theme Packager (Vendor-Aware Pro)")
        parser.add_argument("template", help="Template .hwt file")
        parser.add_argument("emoji", help="Patched emoji TTF")
        parser.add_argument("output", nargs="?", default="AppleEmoji_U18_Honor.hwt", help="Output .hwt path")
        parser.add_argument("--lang", choices=["en", "vi", "zh", "ru"], default="en", help="UI language")
        args = parser.parse_args()
        try:
            merge_emoji_into_hwt(args.template, args.emoji, args.output, lang=args.lang)
        except Exception as exc:
            print(f"\n[FAILED] {type(exc).__name__}: {exc}")
            sys.exit(1)

                                