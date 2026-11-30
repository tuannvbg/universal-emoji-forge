#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
 forge_showcase_grid.py (Part 1/4)
 Universal Emoji Forge — HarfBuzz + Skia Visual Grid & Poster Renderer
 Supports .ttf & .hwt | 261 Flags + Critical ZWJ + Full Unicode 17.0 & 18.0+
--------------------------------------------------------------------------------
 Idea & Debug : tuannvbg (https://github.com)
 Code by      : Google Gemini
 Date         : 2026-11-30
================================================================================
"""

import argparse
import importlib.util
import io
import os
import subprocess
import sys
import tempfile
import zipfile

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")


def is_termux_env() -> bool:
    prefix = os.environ.get("PREFIX", "")
    return "com.termux" in prefix or os.path.exists("/data/data/com.termux")


def ensure_packages():
    if is_termux_env() and importlib.util.find_spec("uharfbuzz") is None:
        subprocess.run(["pkg", "install", "-y", "harfbuzz", "clang", "pkg-config"], check=False)

    required = {
        "fontTools": "fonttools",
        "skia": "skia-python",
        "uharfbuzz": "uharfbuzz",
    }
    missing = [pkg for mod, pkg in required.items() if importlib.util.find_spec(mod) is None]
    if missing:
        print(f"[*] Installing missing packages: {', '.join(missing)}...")
        pip_cmd = [sys.executable, "-m", "pip", "install", "--upgrade", *missing]
        try:
            subprocess.check_call(pip_cmd)
        except subprocess.CalledProcessError:
            subprocess.check_call(pip_cmd + ["--break-system-packages"])


ensure_packages()

import skia
import uharfbuzz as hb
from fontTools.ttLib import TTFont


I18N = {
    "en": {
        "label": "🇺🇸 English",
        "banner": "🖼️  UNIVERSAL EMOJI FORGE — SHOWCASE GRID & POSTER RENDERER",
        "help_title": "CAPABILITIES & USAGE:",
        "help_lines": [
            "1. Uses HarfBuzz + Skia to render crisp PNG grids from any .ttf or .hwt font.",
            "2. Supports 3 modes: 'poster' (261 Flags + Critical ZWJ + U17/U18+), 'u18', and 'flags'.",
            "3. CLI: python forge_showcase_grid.py <font.ttf|theme.hwt> [out.png] [--tier poster] [--bg white]",
        ],
        "p_font": "Enter .ttf or .hwt path to render (Enter for '{default}'): ",
        "p_tier": "Select mode [1 = Full Poster (Default), 2 = Flags + U18, 3 = Flags Only]: ",
        "p_bg": "Select background [1 = White (Default), 2 = Dark, 3 = Transparent]: ",
        "p_out": "Enter output PNG filename (Enter for '{default}'): ",
        "err_missing": "❌ Font/Theme file not found: {path}",
        "info_font": "📂 Source Font : {path}",
        "info_size": "📐 Canvas Size : {w}x{h} px ({rows} rows x {cols} cols)",
        "info_match": "✅ Rendered    : {matched}/{total} emojis shaped into 1-glyph bitmaps",
        "done_msg": "🎉 Showcase saved: {out} ({kb:.1f} KB)",
        "again": "\n(1) Render another showcase  |  (0) Exit\nChoice (1/0): ",
        "bye": "Goodbye!",
    },
    "vi": {
        "label": "🇻🇳 Tiếng Việt (Vietnamese)",
        "banner": "🖼️  UNIVERSAL EMOJI FORGE — TRÌNH XUẤT ẢNH LƯỚI & POSTER KIỂM THỬ",
        "help_title": "TÍNH NĂNG & CÁCH DÙNG:",
        "help_lines": [
            "1. Dùng lõi HarfBuzz + Skia xuất ảnh lưới PNG sắc nét từ mọi file .ttf hoặc .hwt.",
            "2. Hỗ trợ 3 chế độ: 'poster' (261 Cờ + Tổ hợp ZWJ khó + U17/U18+), 'u18' và 'flags'.",
            "3. CLI: python forge_showcase_grid.py <font.ttf|theme.hwt> [ảnh.png] [--tier poster] [--bg white]",
        ],
        "p_font": "Nhập đường dẫn .ttf hoặc .hwt (Enter '{default}'): ",
        "p_tier": "Chọn chế độ [1 = Poster Đầy đủ (Mặc định), 2 = Cờ + U18, 3 = Chỉ 261 Cờ]: ",
        "p_bg": "Chọn màu nền [1 = Trắng (Mặc định), 2 = Tối (Dark), 3 = Trong suốt]: ",
        "p_out": "Nhập tên file PNG đầu ra (Enter '{default}'): ",
        "err_missing": "❌ Không tìm thấy tệp: {path}",
        "info_font": "📂 Font nguồn  : {path}",
        "info_size": "📐 Kích thước  : {w}x{h} px ({rows} hàng x {cols} cột)",
        "info_match": "✅ Hiển thị    : {matched}/{total} biểu tượng khớp chuẩn 1-glyph bitmap",
        "done_msg": "🎉 Đã xuất ảnh showcase: {out} ({kb:.1f} KB)",
        "again": "\n(1) Xuất tiếp ảnh khác  |  (0) Thoát\nChọn (1/0): ",
        "bye": "Tạm biệt!",
    },
    "zh": {
        "label": "🇨🇳 中文 (Chinese)",
        "banner": "🖼️  UNIVERSAL EMOJI FORGE — 表情网格与海报渲染器",
        "help_title": "功能与用法说明：",
        "help_lines": [
            "1. 基于 HarfBuzz + Skia 引擎，支持直接渲染任意 .ttf 或 .hwt 文件的高清网格图。",
            "2. 支持三种模式：'poster'（261 旗帜 + 高难 ZWJ + U17/U18+）、'u18' 与 'flags'。",
            "3. CLI: python forge_showcase_grid.py <字体.ttf|主题.hwt> [输出.png] [--tier poster]",
        ],
        "p_font": "输入 .ttf 或 .hwt 路径 (回车默认 '{default}'): ",
        "p_tier": "选择模式 [1 = 完整海报 (默认), 2 = 旗帜 + U18, 3 = 仅 261 旗帜]: ",
        "p_bg": "选择背景 [1 = 白色 (默认), 2 = 深色, 3 = 透明]: ",
        "p_out": "输入输出 PNG 文件名 (回车默认 '{default}'): ",
        "err_missing": "❌ 未找到文件: {path}",
        "info_font": "📂 源字体      : {path}",
        "info_size": "📐 画布尺寸    : {w}x{h} px ({rows} 行 x {cols} 列)",
        "info_match": "✅ 成功渲染    : {matched}/{total} 个表情合成为单字形位图",
        "done_msg": "🎉 预览海报已保存: {out} ({kb:.1f} KB)",
        "again": "\n(1) 继续渲染其他预览图  |  (0) 退出\n选择 (1/0): ",
        "bye": "再见！",
    },
    "ru": {
        "label": "🇷🇺 Русский (Russian)",
        "banner": "🖼️  UNIVERSAL EMOJI FORGE — ГЕНЕРАТОР СЕТКИ И ПОСТЕРА ПРЕВЬЮ",
        "help_title": "ВОЗМОЖНОСТИ И ЗАПУСК:",
        "help_lines": [
            "1. Использует HarfBuzz + Skia для рендеринга чётких PNG-сеток из любых .ttf и .hwt.",
            "2. Три режима: 'poster' (261 флаг + сложные ZWJ + U17/U18+), 'u18' и 'flags'.",
            "3. CLI: python forge_showcase_grid.py <шрифт.ttf|тема.hwt> [выход.png] [--tier poster]",
        ],
        "p_font": "Путь к .ttf или .hwt (Enter для '{default}'): ",
        "p_tier": "Выберите режим [1 = Полный постер (По умолчанию), 2 = Флаги + U18, 3 = Только флаги]: ",
        "p_bg": "Выберите фон [1 = Белый (По умолчанию), 2 = Тёмный, 3 = Прозрачный]: ",
        "p_out": "Имя выходного PNG-файла (Enter для '{default}'): ",
        "err_missing": "❌ Файл не найден: {path}",
        "info_font": "📂 Исходник    : {path}",
        "info_size": "📐 Размер      : {w}x{h} px ({rows} строк x {cols} столбцов)",
        "info_match": "✅ Отображено  : {matched}/{total} эмодзи собраны в единый глиф",
        "done_msg": "🎉 Постер сохранён: {out} ({kb:.1f} КБ)",
        "again": "\n(1) Создать ещё одно превью  |  (0) Выход\nВыбор (1/0): ",
        "bye": "До свидания!",
    },
}
# ==============================================================================
# forge_showcase_grid.py (Part 2/4) — Flag & Unicode 1.0..18.0+ Datasets
# ==============================================================================

ISO_258_REGIONS = [
    "AC", "AD", "AE", "AF", "AG", "AI", "AL", "AM", "AO", "AQ", "AR", "AS", "AT", "AU", "AW", "AX", "AZ",
    "BA", "BB", "BD", "BE", "BF", "BG", "BH", "BI", "BJ", "BL", "BM", "BN", "BO", "BQ", "BR", "BS", "BT", "BV", "BW", "BY", "BZ",
    "CA", "CC", "CD", "CF", "CG", "CH", "CI", "CK", "CL", "CM", "CN", "CO", "CP", "CR", "CU", "CV", "CW", "CX", "CY", "CZ",
    "DE", "DG", "DJ", "DK", "DM", "DO", "DZ",
    "EA", "EC", "EE", "EG", "EH", "ER", "ES", "ET", "EU",
    "FI", "FJ", "FK", "FM", "FO", "FR",
    "GA", "GB", "GD", "GE", "GF", "GG", "GH", "GI", "GL", "GM", "GN", "GP", "GQ", "GR", "GS", "GT", "GU", "GW", "GY",
    "HK", "HM", "HN", "HR", "HT", "HU",
    "IC", "ID", "IE", "IL", "IM", "IN", "IO", "IQ", "IR", "IS", "IT",
    "JE", "JM", "JO", "JP",
    "KE", "KG", "KH", "KI", "KM", "KN", "KP", "KR", "KW", "KY", "KZ",
    "LA", "LB", "LC", "LI", "LK", "LR", "LS", "LT", "LU", "LV", "LY",
    "MA", "MC", "MD", "ME", "MF", "MG", "MH", "MK", "ML", "MM", "MN", "MO", "MP", "MQ", "MR", "MS", "MT", "MU", "MV", "MW", "MX", "MY", "MZ",
    "NA", "NC", "NE", "NF", "NG", "NI", "NL", "NO", "NP", "NR", "NU", "NZ",
    "OM",
    "PA", "PE", "PF", "PG", "PH", "PK", "PL", "PM", "PN", "PR", "PS", "PT", "PW", "PY",
    "QA",
    "RE", "RO", "RS", "RU", "RW",
    "SA", "SB", "SC", "SD", "SE", "SG", "SH", "SI", "SJ", "SK", "SL", "SM", "SN", "SO", "SR", "SS", "ST", "SV", "SX", "SY", "SZ",
    "TA", "TC", "TD", "TF", "TG", "TH", "TJ", "TK", "TL", "TM", "TN", "TO", "TR", "TT", "TV", "TW", "TZ",
    "UA", "UG", "UM", "UN", "US", "UY", "UZ",
    "VA", "VC", "VE", "VG", "VI", "VN", "VU",
    "WF", "WS",
    "XK",
    "YE", "YT",
    "ZA", "ZM", "ZW",
]

SUBDIVISION_FLAGS = [
    "\U0001F3F4\U000E0067\U000E0062\U000E0065\U000E006E\U000E0067\U000E007F",  # England
    "\U0001F3F4\U000E0067\U000E0062\U000E0073\U000E0063\U000E0074\U000E007F",  # Scotland
    "\U0001F3F4\U000E0067\U000E0062\U000E0077\U000E006C\U000E0073\U000E007F",  # Wales
]

CRITICAL_ZWJ_SHOWCASE = [
    "\u2640\uFE0F", "\u2642\uFE0F", "\u2695\uFE0F",
    "\U0001F491", "\U0001F48F",
    "\U0001F469\U0001F3FB\u200D\u2764\uFE0F\u200D\U0001F48B\u200D\U0001F468\U0001F3FF",
    "\U0001F468\U0001F3FD\u200D\u2764\uFE0F\u200D\U0001F468\U0001F3FB",
    "\U0001F6CC", "\U0001F6CC\U0001F3FB", "\U0001F6CC\U0001F3FC", "\U0001F6CC\U0001F3FD", "\U0001F6CC\U0001F3FE", "\U0001F6CC\U0001F3FF",
    "\U0001F468\u200D\U0001F469\u200D\U0001F467\u200D\U0001F466",
    "\U0001F468\u200D\U0001F467\u200D\U0001F466",
    "\U0001F575\uFE0F\u200D\u2640\uFE0F", "\U0001F3CA\u200D\u2642\uFE0F",
    "\U0001F3CC\uFE0F\U0001F3FB", "\U0001F3CC\uFE0F\U0001F3FF",
    "\u26F9\uFE0F\U0001F3FD", "\U0001F3CB\uFE0F\U0001F3FB",
    "\U0001F46D\U0001F3FB", "\U0001F46C\U0001F3FF", "\U0001F46B\U0001F3FD",
    "\U0001F469\U0001F3FD\u200D\U0001F91D\u200D\U0001F468\U0001F3FB",
    "\U0001F491\U0001F3FB",
    "\U0001F93D\u200D\u2642\uFE0F", "\U0001F93D\U0001F3FF\u200D\u2640\uFE0F",
    "\u26F7", "\U0001F3C2\U0001F3FD",
]

U17_SHOWCASE = [
    "\U0001FACC", "\U0001FADD", "\U0001F6D9", "\U0001FA8B",
    "\U0001FAEA", "\U0001FAEF", "\U0001FAC8", "\U0001FACD", "\U0001F6D8", "\U0001FA8A", "\U0001FA8E",
    "\U0001F9D1\u200D\U0001FA70",
    "\U0001F9D1\U0001F3FB\u200D\U0001FA70",
    "\U0001F9D1\U0001F3FC\u200D\U0001FA70",
    "\U0001F9D1\U0001F3FD\u200D\U0001FA70",
    "\U0001F9D1\U0001F3FE\u200D\U0001FA70",
    "\U0001F9D1\U0001F3FF\u200D\U0001FA70",
]

U18_SHOWCASE = [
    "\U0001FAEB",
    "\U0001FAF9", "\U0001FAF9\U0001F3FB", "\U0001FAF9\U0001F3FC", "\U0001FAF9\U0001F3FD", "\U0001FAF9\U0001F3FE", "\U0001FAF9\U0001F3FF",
    "\U0001FAFA", "\U0001FAFA\U0001F3FB", "\U0001FAFA\U0001F3FC", "\U0001FAFA\U0001F3FD", "\U0001FAFA\U0001F3FE", "\U0001FAFA\U0001F3FF",
    "\U0001FA8C", "\U0001FA8D",
]


def code_to_flag(code: str) -> str:
    return "".join(chr(0x1F1E6 + ord(ch) - ord("A")) for ch in code)
# ==============================================================================
# forge_showcase_grid.py (Part 3/4) — HarfBuzz + Skia Grid Renderer
# ==============================================================================


def render_grid(
    input_path: str,
    output_png: str,
    cols: int = 24,
    icon_size: int = 72,
    gap_x: int = 26,
    gap_y: int = 20,
    padding: int = 28,
    bg_mode: str = "white",
    tier: str = "poster",
    lang: str = "en",
):
    txt = I18N.get(lang, I18N["en"])
    if not os.path.isfile(input_path):
        raise FileNotFoundError(txt["err_missing"].format(path=input_path))

    tmp_ttf = None
    if input_path.lower().endswith(".hwt"):
        with zipfile.ZipFile(input_path, "r") as zf:
            font_bytes = zf.read("fonts/DroidSansChinese.ttf")
        fd, tmp_ttf = tempfile.mkstemp(suffix=".ttf")
        os.close(fd)
        with open(tmp_ttf, "wb") as f_out:
            f_out.write(font_bytes)
        active_font_path = tmp_ttf
    else:
        with open(input_path, "rb") as f_in:
            font_bytes = f_in.read()
        active_font_path = input_path

    try:
        tt = TTFont(io.BytesIO(font_bytes))
        cbdt_glyphs = set(next(iter(tt["CBDT"].strikeData)).keys()) if "CBDT" in tt else set()
        glyph_order = tt.getGlyphOrder()
        tt.close()

        hb_face = hb.Face(hb.Blob(font_bytes))
        hb_font = hb.Font(hb_face)

        items = [code_to_flag(c) for c in ISO_258_REGIONS] + SUBDIVISION_FLAGS
        if tier == "poster":
            items.extend(CRITICAL_ZWJ_SHOWCASE)
            items.extend(U17_SHOWCASE)
            items.extend(U18_SHOWCASE)
        elif tier == "u18":
            items.extend(U17_SHOWCASE)
            items.extend(U18_SHOWCASE)

        resolved_gids = []
        matched_count = 0

        for seq_str in items:
            buf = hb.Buffer()
            buf.add_str(seq_str)
            buf.guess_segment_properties()
            hb.shape(hb_font, buf)

            infos = buf.glyph_infos
            if len(infos) == 1:
                gid = next(iter(infos)).codepoint
                gname = glyph_order[gid] if 0 <= gid < len(glyph_order) else ""
                if not cbdt_glyphs or gname in cbdt_glyphs:
                    resolved_gids.append(gid)
                    matched_count += 1
                else:
                    resolved_gids.append(None)
            elif len(infos) > 1:
                resolved_gids.append(next(iter(infos)).codepoint)
            else:
                resolved_gids.append(None)

        typeface = skia.Typeface.MakeFromFile(active_font_path)
        if typeface is None:
            raise RuntimeError(f"Skia cannot open font: {input_path}")

        sk_font = skia.Font(typeface, float(icon_size))
        sk_font.setEdging(skia.Font.Edging.kAntiAlias)

        total = len(resolved_gids)
        rows = (total + cols - 1) // cols

        cell_w = icon_size + gap_x
        cell_h = icon_size + gap_y
        canvas_w = padding * 2 + cols * cell_w - gap_x
        canvas_h = padding * 2 + rows * cell_h - gap_y

        info = skia.ImageInfo.Make(
            canvas_w,
            canvas_h,
            skia.ColorType.kRGBA_8888_ColorType,
            skia.AlphaType.kPremul_AlphaType,
        )
        surface = skia.Surface.MakeRaster(info)
        canvas = surface.getCanvas()

        if bg_mode == "transparent":
            canvas.clear(skia.ColorTRANSPARENT)
        elif bg_mode == "dark":
            canvas.clear(skia.ColorSetRGB(22, 24, 29))
        else:
            canvas.clear(skia.ColorWHITE)

        paint = skia.Paint(AntiAlias=True)
        metrics = sk_font.getMetrics()
        baseline_offset = -metrics.fAscent * 0.90

        print("=" * 72)
        print(txt["info_font"].format(path=input_path))
        print(txt["info_size"].format(w=canvas_w, h=canvas_h, rows=rows, cols=cols))
        print(txt["info_match"].format(matched=matched_count, total=total))
        print("=" * 72)

        for idx, gid in enumerate(resolved_gids):
            if gid is None:
                continue
            r = idx // cols
            c = idx % cols

            x = float(padding + c * cell_w)
            y = float(padding + r * cell_h + baseline_offset)

            blob = skia.TextBlob.MakeFromText(
                bytes([gid & 0xFF, (gid >> 8) & 0xFF]),
                sk_font,
                skia.TextEncoding.kGlyphID,
            )
            if blob is not None:
                canvas.drawTextBlob(blob, x, y, paint)

        out_dir = os.path.dirname(os.path.abspath(output_png))
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)

        img = surface.makeImageSnapshot()
        img.save(output_png, skia.kPNG)
        print(txt["done_msg"].format(out=output_png, kb=os.path.getsize(output_png) / 1024))
    finally:
        if tmp_ttf and os.path.isfile(tmp_ttf):
            try:
                os.remove(tmp_ttf)
            except OSError:
                pass
# ==============================================================================
# forge_showcase_grid.py (Part 4/4) — Interactive Wizard & CLI Entrypoint
# ==============================================================================


def run_interactive_wizard():
    lang_keys = ("en", "vi", "zh", "ru")
    while True:
        print("\n" + "=" * 72)
        print(" SELECT LANGUAGE / CHỌN NGÔN NGỮ / 选择语言 / ВЫБЕРИТЕ ЯЗЫК")
        print("=" * 72)
        for idx, k in enumerate(lang_keys, 1):
            print(f"  ({idx}) {I18N[k]['label']}")
        print("  (0) Exit / Thoát / 退出 / Выход")

        choice = input("\n👉 Choice (1-4, default=1): ").strip()
        if choice == "0":
            print(I18N["en"]["bye"])
            break

        lang = lang_keys[int(choice) - 1] if choice in ("1", "2", "3", "4") else "en"
        txt = I18N[lang]

        print("\n" + "=" * 72)
        print(f" {txt['banner']}")
        print("=" * 72)
        print(f"💡 {txt['help_title']}")
        for line in txt["help_lines"]:
            print(f"   {line}")
        print("-" * 72)

        def_font = "Noto-3D-Win11-U18.ttf" if os.path.isfile("Noto-3D-Win11-U18.ttf") else "Apple-3D-Win11-U18.ttf"
        font_in = input(txt["p_font"].format(default=def_font)).strip().strip('"') or def_font

        t_in = input(txt["p_tier"]).strip()
        tier = "u18" if t_in == "2" else ("flags" if t_in == "3" else "poster")

        bg_in = input(txt["p_bg"]).strip()
        bg_mode = "dark" if bg_in == "2" else ("transparent" if bg_in == "3" else "white")

        def_out = f"assets/showcase_{tier}.png"
        out_in = input(txt["p_out"].format(default=def_out)).strip().strip('"') or def_out

        print("-" * 72)
        try:
            render_grid(font_in, out_in, bg_mode=bg_mode, tier=tier, lang=lang)
        except Exception as exc:
            print(f"\n[FAILED] {type(exc).__name__}: {exc}")

        if input(txt["again"]).strip() == "0":
            print(txt["bye"])
            break


if __name__ == "__main__":
    if len(sys.argv) == 1:
        run_interactive_wizard()
    else:
        parser = argparse.ArgumentParser(description="Universal Emoji Forge — Showcase Grid & Poster Renderer")
        parser.add_argument("font", help="Input .ttf or .hwt emoji font file")
        parser.add_argument("output", nargs="?", default="assets/showcase_poster.png", help="Output PNG path")
        parser.add_argument("--cols", type=int, default=24, help="Columns per row (Default: 24)")
        parser.add_argument("--size", type=int, default=72, help="Icon size in px (Default: 72)")
        parser.add_argument("--bg", choices=["white", "dark", "transparent"], default="white", help="Background color")
        parser.add_argument("--tier", choices=["flags", "u18", "poster"], default="poster", help="Showcase tier")
        parser.add_argument("--lang", choices=["en", "vi", "zh", "ru"], default="en", help="UI language")
        args = parser.parse_args()

        try:
            render_grid(args.font, args.output, args.cols, args.size, bg_mode=args.bg, tier=args.tier, lang=args.lang)
        except Exception as exc:
            print(f"\n[FAILED] {type(exc).__name__}: {exc}")
            sys.exit(1)
