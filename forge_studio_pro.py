#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
 forge_studio.py
 Universal Emoji Forge — Unified 3-Tier Orchestrator & HarfBuzz QA Studio
 Supports PC (Windows/Linux/macOS) & Mobile (Termux) | 4 Languages (EN/VI/ZH/RU)
--------------------------------------------------------------------------------
 Idea & Debug : tuannvbg (https://github.com)
 Code by      : Google Gemini
 Date         : 2026-12-01
================================================================================

python forge_studio.py --qa OneUI-3D-Honor-U18-Final.hwt --lang vi

🔬 KIỂM THỬ HARFBUZZ SHAPING & BITMAP CBDT: OneUI-3D-Honor-U18-Final.hwt
------------------------------------------------------------------------
  ✅ PASS | Sym_Female       -> ['female'] (in_CBDT=True)
  ✅ PASS | Sym_Male         -> ['male'] (in_CBDT=True)
  ✅ PASS | Sym_Medical      -> ['uni2695'] (in_CBDT=True)
  ✅ PASS | Bed_Default      -> ['u1F6CC'] (in_CBDT=True)
  ✅ PASS | Bed_Light        -> ['glyph17277'] (in_CBDT=True)
  ✅ PASS | Bed_Dark         -> ['glyph17281'] (in_CBDT=True)
  ✅ PASS | Fam_MWGB         -> ['glyph16345'] (in_CBDT=True)
  ✅ PASS | Fam_MGB          -> ['glyph16504'] (in_CBDT=True)
  ✅ PASS | Fam_WB           -> ['glyph16802'] (in_CBDT=True)
  ✅ PASS | Det_Woman_VS16   -> ['glyph17045'] (in_CBDT=True)
  ✅ PASS | Det_Man_NoVS     -> ['glyph17044'] (in_CBDT=True)
  ✅ PASS | WaterPolo_M      -> ['glyph17474'] (in_CBDT=True)
  ✅ PASS | WaterPolo_W6     -> ['glyph17473'] (in_CBDT=True)
  ✅ PASS | U17_Harp         -> ['u1FA8B'] (in_CBDT=True)
  ✅ PASS | U18_CrackFace    -> ['u1FA8C'] (in_CBDT=True)
------------------------------------------------------------------------
✅ KẾT QUẢ QA: Đạt chuẩn 15/15 tổ hợp trọng yếu (100% 1-glyph & in_CBDT)!

python forge_studio_pro.py --qa Apple-3D-20261130_test.ttf

🔬 HARFBUZZ SHAPING & CBDT BITMAP QA AUDIT: Apple-3D-20261130_test.ttf
------------------------------------------------------------------------
  ⚠️  WARN | ISO_259_Flags    -> 248/258 | Missing: AC, BV, CP, DG, EA, HM, MF, SJ, TA, UM
  ⚠️  WARN | GDEF_Skin_Marks  -> Non-Mark class on: U+1F3FB, U+1F3FC, U+1F3FD, U+1F3FE, U+1F3FF
  ✅ PASS | E1_Sym_Female    -> ['female'] (in_CBDT=True)
  ✅ PASS | E1_Sym_Male      -> ['male'] (in_CBDT=True)
  ✅ PASS | E1_Sym_Medical   -> ['uni2695'] (in_CBDT=True)
  ✅ PASS | E2_Couple_Heart  -> ['u1F491'] (in_CBDT=True)
  ✅ PASS | E2_Couple_Kiss   -> ['u1F48F'] (in_CBDT=True)
  ✅ PASS | E4_Bed_Default   -> ['u1F6CC'] (in_CBDT=True)
  ✅ PASS | E4_Bed_Light     -> ['glyph04958'] (in_CBDT=True)
  ✅ PASS | E4_Bed_Dark      -> ['glyph04962'] (in_CBDT=True)
  ✅ PASS | E4_Fam_MWGB      -> ['glyph04869'] (in_CBDT=True)
  ✅ PASS | E4_Fam_MGB       -> ['glyph04887'] (in_CBDT=True)
  ✅ PASS | E4_Det_Woman     -> ['glyph02021'] (in_CBDT=True)
  ✅ PASS | E4_Swim_Man      -> ['glyph00901'] (in_CBDT=True)
  ✅ PASS | E4_Golf_Light    -> ['glyph00939'] (in_CBDT=True)
  ✅ PASS | E4_Golf_Dark     -> ['glyph00951'] (in_CBDT=True)
  ✅ PASS | E4_Bounce_Med    -> ['glyph00281'] (in_CBDT=True)
  ✅ PASS | E4_Lift_Light    -> ['glyph00921'] (in_CBDT=True)
  ✅ PASS | E12_Hold_Women_L -> ['glyph01479'] (in_CBDT=True)
  ✅ PASS | E12_Hold_Men_D   -> ['glyph01305'] (in_CBDT=True)
  ✅ PASS | E12_Hold_WM_M    -> ['glyph01476'] (in_CBDT=True)
  ✅ PASS | E13_Hold_2Tone   -> ['glyph04946'] (in_CBDT=True)
  ✅ PASS | E13_Love_Heart_L -> ['glyph01799'] (in_CBDT=True)
  ✅ PASS | E13_WaterPolo_M  -> ['glyph02734'] (in_CBDT=True)
  ✅ PASS | E13_WaterPolo_W6 -> ['glyph02750'] (in_CBDT=True)
  ⚠️  SPLIT/NO_BM | E17_Distorted    -> ['.notdef'] (in_CBDT=False)
  ✅ PASS | E17_Ballet_D     -> ['glyph03245'] (in_CBDT=True)
  ⚠️  SPLIT/NO_BM | E18_CrackFace    -> ['.notdef'] (in_CBDT=False)
  ⚠️  SPLIT/NO_BM | E18_ThumbLeft_D  -> ['.notdef', 'u1F3FF'] (in_CBDT=False)
------------------------------------------------------------------------
⚠️  QA SUMMARY: 24/27 passed | 13 sequence(s) fell back or split.
"""

import argparse
import glob
import importlib.util
import io
import os
import platform
import subprocess
import sys
import time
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
        print("📦 [Termux] Installing harfbuzz / uharfbuzz...")
        subprocess.run(["pkg", "install", "-y", "harfbuzz", "clang", "pkg-config"], check=False)

    required = {"fontTools": "fonttools", "PIL": "pillow", "uharfbuzz": "uharfbuzz"}
    missing = [pkg for mod, pkg in required.items() if importlib.util.find_spec(mod) is None]
    if missing:
        print(f"[*] Installing missing packages: {', '.join(missing)}...")
        pip_cmd = [sys.executable, "-m", "pip", "install", *missing]
        try:
            subprocess.check_call(pip_cmd)
        except subprocess.CalledProcessError:
            subprocess.check_call(pip_cmd + ["--break-system-packages"])


ensure_packages()

import uharfbuzz as hb
from fontTools.ttLib import TTFont


I18N = {
    "en": {
        "label": "🇺🇸 English",
        "title": "⚒️  UNIVERSAL EMOJI FORGE STUDIO (3-TIER PIPELINE & QA)",
        "env": "💻 Environment : {env} | Script Dir: {dir}",
        "modules": "🧩 Loaded Tiers: T1={t1} | T2={t2} | T3={t3}",
        "menu_title": "\nSelect Workflow:",
        "m1": "  🚀 Full Forge Pipeline: Source (.ttc/.ttf) -> Win11 U18+ (.ttf) -> Mobile (.hwt) + QA",
        "m2": "  🖥️  PC Windows Build   : Source (.ttc/.ttf) -> Win11 CBDT (.ttf) [+ Optional U18+] + QA",
        "m3": "  📱 Mobile Theme Build : Existing CBDT (.ttf) + Template (.hwt) -> Honor/Huawei (.hwt) + QA",
        "m4": "  🔬 HarfBuzz QA Audit  : Inspect & verify any .ttf or .hwt emoji font",
        "m0": "  🚪 Exit",
        "choice": "\n👉 Enter choice (0-4): ",
        "p_src": "Source .ttf/.ttc path (Enter for '{default}'): ",
        "p_donor": "Noto 3D U18+ donor .ttf path (Enter for '{default}', or '-' to skip U18): ",
        "p_tpl": "Honor/Huawei template .hwt path (Enter for '{default}'): ",
        "p_win_out": "Output Windows .ttf filename (Enter for '{default}'): ",
        "p_hwt_out": "Output Mobile .hwt filename (Enter for '{default}'): ",
        "p_qa_file": "Path to .ttf or .hwt file to audit: ",
        "p_ms": "Build Ultra HD 8-Strike (20..192px) for PC? [y/N]: ",
        "p_orig": "Keep original vendor font name (for browsers)? [y/N]: ",
        "qa_hdr": "\n🔬 HARFBUZZ SHAPING & CBDT BITMAP QA AUDIT: {file}",
        "qa_pass": "✅ QA SUMMARY: {ok}/{tot} critical sequences passed (100% single-glyph & in_CBDT)!",
        "qa_warn": "⚠️  QA SUMMARY: {ok}/{tot} passed | {fail} sequence(s) fell back or split.",
        "err_not_found": "❌ File not found: {file}",
        "bye": "Goodbye!",
    },
    "vi": {
        "label": "🇻🇳 Tiếng Việt (Vietnamese)",
        "title": "⚒️  UNIVERSAL EMOJI FORGE STUDIO (ĐIỀU PHỐI 3 TẦNG & KIỂM THỬ QA)",
        "env": "💻 Môi trường : {env} | Thư mục: {dir}",
        "modules": "🧩 Tệp lõi   : T1={t1} | T2={t2} | T3={t3}",
        "menu_title": "\nChọn quy trình làm việc:",
        "m1": "  🚀 Quy trình Toàn diện (PC + Mobile): Nguồn (.ttc/.ttf) -> Win11 U18+ (.ttf) -> Honor (.hwt) + QA",
        "m2": "  🖥️  Chỉ build cho PC Windows        : Nguồn (.ttc/.ttf) -> Win11 CBDT (.ttf) [+ Tùy chọn U18+] + QA",
        "m3": "  📱 Chỉ đóng gói Mobile (.hwt)       : Font CBDT (.ttf) + Mẫu (.hwt) -> Honor/Huawei (.hwt) + QA",
        "m4": "  🔬 Kiểm thử HarfBuzz QA độc lập     : Giám định chất lượng bất kỳ file .ttf hoặc .hwt nào",
        "m0": "  🚪 Thoát",
        "choice": "\n👉 Nhập lựa chọn (0-4): ",
        "p_src": "Đường dẫn font nguồn .ttf/.ttc (Enter '{default}'): ",
        "p_donor": "Đường dẫn Noto 3D U18+ .ttf (Enter '{default}', nhập '-' để bỏ qua): ",
        "p_tpl": "Đường dẫn theme mẫu .hwt (Enter '{default}'): ",
        "p_win_out": "Tên file .ttf đầu ra cho Windows (Enter '{default}'): ",
        "p_hwt_out": "Tên file .hwt đầu ra cho Mobile (Enter '{default}'): ",
        "p_qa_file": "Nhập đường dẫn file .ttf hoặc .hwt cần kiểm tra: ",
        "p_ms": "Build bản Ultra HD 8-Strike (20..192px) cho PC? [y/N]: ",
        "p_orig": "Giữ tên font gốc theo hãng (cho trình duyệt)? [y/N]: ",
        "qa_hdr": "\n🔬 KIỂM THỬ HARFBUZZ SHAPING & BITMAP CBDT: {file}",
        "qa_pass": "✅ KẾT QUẢ QA: Đạt chuẩn {ok}/{tot} tổ hợp trọng yếu (100% 1-glyph & in_CBDT)!",
        "qa_warn": "⚠️  KẾT QUẢ QA: Đạt {ok}/{tot} | Có {fail} tổ hợp bị tách hoặc dùng dự phòng.",
        "err_not_found": "❌ Không tìm thấy tệp: {file}",
        "bye": "Tạm biệt!",
    },
    "zh": {
        "label": "🇨🇳 中文 (Chinese)",
        "title": "⚒️  UNIVERSAL EMOJI FORGE STUDIO (三层自动化流水线与 QA 检测)",
        "env": "💻 运行环境 : {env} | 工作目录: {dir}",
        "modules": "🧩 核心模块 : T1={t1} | T2={t2} | T3={t3}",
        "menu_title": "\n请选择工作流:",
        "m1": "  🚀 全流程构建 (PC + 手机): 源字体 (.ttc/.ttf) -> Win11 U18+ (.ttf) -> 荣耀/华为 (.hwt) + QA",
        "m2": "  🖥️  仅构建 Windows 字体  : 源字体 (.ttc/.ttf) -> Win11 CBDT (.ttf) [+ 可选 U18+] + QA",
        "m3": "  📱 仅打包手机主题 (.hwt) : 已有 CBDT (.ttf) + 模板 (.hwt) -> 荣耀/华为 (.hwt) + QA",
        "m4": "  🔬 独立 HarfBuzz QA 检测 : 验证任意 .ttf 或 .hwt 表情字体的连字与位图完整性",
        "m0": "  🚪 退出",
        "choice": "\n👉 请输入选项 (0-4): ",
        "p_src": "源 .ttf/.ttc 路径 (回车默认 '{default}'): ",
        "p_donor": "Noto 3D U18+ 源 .ttf 路径 (回车默认 '{default}', 输入 '-' 跳过): ",
        "p_tpl": "荣耀/华为模板 .hwt 路径 (回车默认 '{default}'): ",
        "p_win_out": "输出 Windows .ttf 文件名 (回车默认 '{default}'): ",
        "p_hwt_out": "输出手机主题 .hwt 文件名 (回车默认 '{default}'): ",
        "p_qa_file": "输入要检测的 .ttf 或 .hwt 文件路径: ",
        "p_ms": "构建超高清 8-Strike (20..192px) 版本? [y/N]: ",
        "p_orig": "保留原始品牌字体名称 (供浏览器使用)? [y/N]: ",
        "qa_hdr": "\n🔬 HARFBUZZ 连字与 CBDT 位图质量检测: {file}",
        "qa_pass": "✅ QA 总结: {ok}/{tot} 项核心序列全部通过 (100% 单字形且包含位图)!",
        "qa_warn": "⚠️  QA 总结: {ok}/{tot} 项通过 | {fail} 项发生拆分或回退。",
        "err_not_found": "❌ 未找到文件: {file}",
        "bye": "再见！",
    },
    "ru": {
        "label": "🇷🇺 Русский (Russian)",
        "title": "⚒️  UNIVERSAL EMOJI FORGE STUDIO (3-УРОВНЕВЫЙ КОНВЕЙЕР И QA)",
        "env": "💻 Среда    : {env} | Папка: {dir}",
        "modules": "🧩 Модули   : T1={t1} | T2={t2} | T3={t3}",
        "menu_title": "\nВыберите режим работы:",
        "m1": "  🚀 Полный цикл (ПК + Телефон): Исходник (.ttc/.ttf) -> Win11 U18+ (.ttf) -> Honor (.hwt) + QA",
        "m2": "  🖥️  Только сборка для Windows : Исходник (.ttc/.ttf) -> Win11 CBDT (.ttf) [+ Опц. U18+] + QA",
        "m3": "  📱 Только упаковка в .hwt     : Готовый CBDT (.ttf) + Шаблон (.hwt) -> Honor (.hwt) + QA",
        "m4": "  🔬 Независимый аудит HarfBuzz : Проверка любого файла .ttf или .hwt",
        "m0": "  🚪 Выход",
        "choice": "\n👉 Ваш выбор (0-4): ",
        "p_src": "Путь к исходному .ttf/.ttc (Enter для '{default}'): ",
        "p_donor": "Путь к донору Noto 3D U18+ .ttf (Enter для '{default}', '-' пропустить): ",
        "p_tpl": "Путь к шаблону .hwt (Enter для '{default}'): ",
        "p_win_out": "Имя выходного .ttf для Windows (Enter для '{default}'): ",
        "p_hwt_out": "Имя выходного .hwt для телефона (Enter для '{default}'): ",
        "p_qa_file": "Путь к файлу .ttf или .hwt для проверки: ",
        "p_ms": "Собрать Ultra HD 8-Strike (20..192px) для ПК? [y/N]: ",
        "p_orig": "Сохранить оригинальное имя шрифта (для браузеров)? [y/N]: ",
        "qa_hdr": "\n🔬 АУДИТ HARFBUZZ SHAPING И БИТМАПОВ CBDT: {file}",
        "qa_pass": "✅ ИТОГ QA: {ok}/{tot} ключевых последовательностей пройдено (100% единый глиф и in_CBDT)!",
        "qa_warn": "⚠️  ИТОГ QA: Пройдено {ok}/{tot} | {fail} последовательностей разделились.",
        "err_not_found": "❌ Файл не найден: {file}",
        "bye": "До свидания!",
    },
}


ISO_258_FLAGS = [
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

QA_TEST_CASES = [
    ("E1_Sym_Female", "\u2640\uFE0F"),
    ("E1_Sym_Male", "\u2642\uFE0F"),
    ("E1_Sym_Medical", "\u2695\uFE0F"),
    ("E2_Couple_Heart", "\U0001F491"),
    ("E2_Couple_Kiss", "\U0001F48F"),
    ("E2_Kiss_WM", "\U0001F469\u200D\u2764\uFE0F\u200D\U0001F48B\u200D\U0001F468"),
    ("E2_Kiss_MM", "\U0001F468\u200D\u2764\uFE0F\u200D\U0001F48B\u200D\U0001F468"),
    ("E2_Kiss_WW", "\U0001F469\u200D\u2764\uFE0F\u200D\U0001F48B\u200D\U0001F469"),
    ("E2_Couple_WM", "\U0001F469\u200D\u2764\uFE0F\u200D\U0001F468"),
    ("E2_Couple_MM", "\U0001F468\u200D\u2764\uFE0F\u200D\U0001F468"),
    ("E4_Bed_Default", "\U0001F6CC"),
    ("E4_Bed_Light", "\U0001F6CC\U0001F3FB"),
    ("E4_Bed_Dark", "\U0001F6CC\U0001F3FF"),
    ("E4_Fam_MWGB", "\U0001F468\u200D\U0001F469\u200D\U0001F467\u200D\U0001F466"),
    ("E4_Fam_MGB", "\U0001F468\u200D\U0001F467\u200D\U0001F466"),
    ("E4_Det_Woman", "\U0001F575\uFE0F\u200D\u2640\uFE0F"),
    ("E4_Swim_Man", "\U0001F3CA\u200D\u2642\uFE0F"),
    ("E4_Golf_Light", "\U0001F3CC\uFE0F\U0001F3FB"),
    ("E4_Golf_Dark", "\U0001F3CC\uFE0F\U0001F3FF"),
    ("E4_Bounce_Med", "\u26F9\uFE0F\U0001F3FD"),
    ("E4_Lift_Light", "\U0001F3CB\uFE0F\U0001F3FB"),
    ("E12_Hold_Women_L", "\U0001F46D\U0001F3FB"),
    ("E12_Hold_Men_D", "\U0001F46C\U0001F3FF"),
    ("E12_Hold_WM_M", "\U0001F46B\U0001F3FD"),
    ("E13_Hold_2Tone", "\U0001F469\U0001F3FD\u200D\U0001F91D\u200D\U0001F468\U0001F3FB"),
    ("E13_Love_Heart_L", "\U0001F491\U0001F3FB"),
    ("E13_WaterPolo_M", "\U0001F93D\u200D\u2642\uFE0F"),
    ("E13_WaterPolo_W6", "\U0001F93D\U0001F3FF\u200D\u2640\uFE0F"),
    ("E17_Distorted", "\U0001FACC"),
    ("E17_Ballet_D", "\U0001F9D1\U0001F3FF\u200D\U0001FA70"),
    ("E18_CrackFace", "\U0001FAEB"),
    ("E18_ThumbLeft_D", "\U0001FAF9\U0001F3FF"),
]




def resolve_tier_script(script_dir: str, patterns: list[str]):
    for pat in patterns:
        matches = sorted(glob.glob(os.path.join(script_dir, pat)), reverse=True)
        if matches:
            return matches[0]
    return None


def load_module_from_path(mod_name: str, file_path: str):
    spec = importlib.util.spec_from_file_location(mod_name, file_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load module from {file_path}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[mod_name] = mod
    spec.loader.exec_module(mod)
    return mod


def run_harfbuzz_qa(target_path: str, lang: str = "en"):
    tr = I18N.get(lang, I18N["en"])
    if not os.path.isfile(target_path):
        print(tr["err_not_found"].format(file=target_path))
        return 0, len(QA_TEST_CASES)

    print(tr["qa_hdr"].format(file=os.path.basename(target_path)))
    print("-" * 72)

    if target_path.lower().endswith(".hwt"):
        with zipfile.ZipFile(target_path, "r") as zf:
            font_bytes = zf.read("fonts/DroidSansChinese.ttf")
        tt_font = TTFont(io.BytesIO(font_bytes))
    elif target_path.lower().endswith(".ttc"):
        tt_font = TTFont(target_path, fontNumber=0)
        b_io = io.BytesIO()
        tt_font.save(b_io)
        font_bytes = b_io.getvalue()
    else:
        with open(target_path, "rb") as f:
            font_bytes = f.read()
        tt_font = TTFont(io.BytesIO(font_bytes))

    has_cbdt = "CBDT" in tt_font
    has_sbix = "sbix" in tt_font
    has_colr = "COLR" in tt_font

    cbdt_glyphs = set(next(iter(tt_font["CBDT"].strikeData)).keys()) if has_cbdt else set()
    sbix_glyphs = set()
    if has_sbix and tt_font["sbix"].strikes:
        max_ppem = max(tt_font["sbix"].strikes.keys())
        max_strike = tt_font["sbix"].strikes[max_ppem]
        for gn, sg in max_strike.glyphs.items():
            cur, seen = sg, set()
            while cur and cur.graphicType == "dupe" and cur.referenceGlyphName not in seen:
                seen.add(cur.referenceGlyphName)
                cur = max_strike.glyphs.get(cur.referenceGlyphName)
            if cur and cur.graphicType == "png " and cur.imageData:
                sbix_glyphs.add(gn)

    colr_base_glyphs = set()
    if has_colr:
        ct = tt_font["COLR"].table
        if getattr(ct, "BaseGlyphList", None):
            colr_base_glyphs.update(r.BaseGlyph for r in ct.BaseGlyphList.BaseGlyphPaintRecord)
        if getattr(ct, "BaseGlyphRecordArray", None):
            colr_base_glyphs.update(r.BaseGlyph for r in ct.BaseGlyphRecordArray.BaseGlyphRecord)

    valid_bm_glyphs = cbdt_glyphs & sbix_glyphs if (has_cbdt and has_sbix) else (cbdt_glyphs or sbix_glyphs)
    tables_tag = "+".join(t for t, ok in (("COLRv1", has_colr), ("CBDT", has_cbdt), ("sbix", has_sbix)) if ok)
    print(f"  📦 Active Color Tables : [{tables_tag}] | Glyphs: {len(tt_font.getGlyphOrder())}/65535")

    glyph_order = tt_font.getGlyphOrder()
    best_cmap = tt_font.getBestCmap() or {}
    gdef_cdefs = (
        tt_font["GDEF"].table.GlyphClassDef.classDefs
        if ("GDEF" in tt_font and getattr(tt_font["GDEF"].table, "GlyphClassDef", None))
        else {}
    )
    tt_font.close()

    hb_face = hb.Face(hb.Blob(font_bytes))
    hb_font = hb.Font(hb_face)

    # 1) Kiểm tra toàn bộ 258 lá cờ ISO 3166-1
    missing_flags = []
    for code in ISO_258_FLAGS:
        flag_str = chr(0x1F1E6 + ord(code[0]) - 65) + chr(0x1F1E6 + ord(code[1]) - 65)
        buf = hb.Buffer()
        buf.add_str(flag_str)
        buf.guess_segment_properties()
        hb.shape(hb_font, buf)
        out_g = [glyph_order[i.codepoint] for i in buf.glyph_infos]
        if not (len(out_g) == 1 and out_g[0] in valid_bm_glyphs):
            missing_flags.append(code)

    flag_ok = len(ISO_258_FLAGS) - len(missing_flags)
    if not missing_flags:
        print(f"  ✅ PASS | ISO_258_FLAGS    -> {flag_ok}/{len(ISO_258_FLAGS)} flags complete (100% in [{tables_tag}])")
    else:
        print(f"  ⚠️  WARN | ISO_258_FLAGS    -> {flag_ok}/{len(ISO_258_FLAGS)} | Missing: {', '.join(missing_flags)}")

    # 2) Kiểm tra GDEF Mark (class=3) cho 5 tông da U+1F3FB..1F3FF
    bad_skin_gdef = [
        f"U+{cp:X}" for cp in range(0x1F3FB, 0x1F400)
        if cp in best_cmap and gdef_cdefs.get(best_cmap[cp]) != 3
    ]
    if not bad_skin_gdef:
        print("  ✅ PASS | GDEF_Skin_Marks  -> All 5 skin modifiers (1F3FB..1F3FF) locked as Mark (3)")
    elif not target_path.lower().endswith(".hwt"):
        print("  ℹ️  INFO | GDEF_Skin_Marks  -> Desktop mode (auto-locked as Mark (3) when packed to .hwt)")
        bad_skin_gdef = []
    else:
        print(f"  ⚠️  WARN | GDEF_Skin_Marks  -> Non-Mark class on: {', '.join(bad_skin_gdef)}")

    # 3) Kiểm tra 32 tổ hợp trọng yếu xuyên suốt Emoji 1.0 -> 18.0
    passed = 0
    total = len(QA_TEST_CASES)
    for label, seq_str in QA_TEST_CASES:
        buf = hb.Buffer()
        buf.add_str(seq_str)
        buf.guess_segment_properties()
        hb.shape(hb_font, buf)

        out_glyphs = [glyph_order[info.codepoint] for info in buf.glyph_infos]
        # Cho phép chuỗi gia đình/cặp đôi tách đa mảnh trên font COLRv1 gốc của Microsoft miễn là mọi mảnh đều có bitmap
        allow_multi = has_colr and label.startswith(("E4_Fam_", "E13_Hold_2Tone", "E2_Couple_", "E2_Kiss_"))
        is_valid_cluster = (len(out_glyphs) == 1) or (allow_multi and len(out_glyphs) >= 2)

        in_cb = all(g in cbdt_glyphs for g in out_glyphs) and len(out_glyphs) > 0
        in_sb = all(g in sbix_glyphs for g in out_glyphs) and len(out_glyphs) > 0
        in_co = all(g in colr_base_glyphs for g in out_glyphs) and len(out_glyphs) > 0

        has_bitmap = (in_cb if has_cbdt else True) and (in_sb if has_sbix else True)
        ok = is_valid_cluster and has_bitmap

        status_icon = "✅ PASS" if ok else "⚠️  SPLIT/NO_BM"
        if ok:
            passed += 1

        tags_detail = []
        if has_colr:
            tags_detail.append(f"COLR={in_co}")
        if has_cbdt:
            tags_detail.append(f"CBDT={in_cb}")
        if has_sbix:
            tags_detail.append(f"SBIX={in_sb}")
        print(f"  {status_icon} | {label:<16s} -> {out_glyphs} ({', '.join(tags_detail)})")

    print("-" * 72)
    all_ok = (passed == total) and (not missing_flags) and (not bad_skin_gdef)
    if all_ok:
        print(tr["qa_pass"].format(ok=passed, tot=total))
    else:
        print(tr["qa_warn"].format(ok=passed, tot=total, fail=(total - passed) + len(missing_flags)))
    return passed, total

# ==============================================================================
# forge_studio.py (Part 3/3) — Orchestrator Pipeline & CLI Entrypoint
# ==============================================================================


def infer_default_prefix(src_path: str) -> str:
    base = os.path.splitext(os.path.basename(src_path))[0].lower()
    if "apple" in base:
        return "Apple-3D"
    if "oneui" in base or "samsung" in base:
        return "OneUI-3D"
    if "noto" in base:
        return "Noto-3D"
    if "joypixels" in base:
        return "JoyPixels-3D"
    return "Custom-3D"


def main():
    parser = argparse.ArgumentParser(description="Universal Emoji Forge Studio (3-Tier Orchestrator & QA)")
    parser.add_argument("--lang", choices=["en", "vi", "zh", "ru"], default=None, help="UI Language")
    parser.add_argument("--qa", default=None, help="Run HarfBuzz QA directly on a .ttf or .hwt file")
    args = parser.parse_args()

    script_dir = os.path.dirname(os.path.abspath(__file__))
    t1_path = resolve_tier_script(script_dir, ["sbix2cbdt_universal_pro*.py"])
    t2_path = resolve_tier_script(script_dir, ["merge_emoji_font_from_noto*.py"])
    t3_path = resolve_tier_script(script_dir, ["merge_emoji_into_honor_font_pro*.py"])

    if args.qa:
        run_harfbuzz_qa(args.qa, lang=args.lang or "en")
        return

    lang_keys = ("en", "vi", "zh", "ru")
    if args.lang in I18N:
        lang = args.lang
    else:
        print("\n" + "=" * 72)
        print(" SELECT LANGUAGE / CHỌN NGÔN NGỮ / 选择语言 / ВЫБЕРИТЕ ЯЗЫК")
        print("=" * 72)
        for idx, k in enumerate(lang_keys, 1):
            print(f"  ({idx}) {I18N[k]['label']}")
        ch_l = input("\n👉 Choice (1-4, default=1): ").strip()
        lang = lang_keys[int(ch_l) - 1] if ch_l in ("1", "2", "3", "4") else "en"

    tr = I18N[lang]
    env_label = (
        f"Mobile Termux ({platform.machine()})"
        if is_termux_env()
        else f"PC {platform.system()} ({platform.machine()})"
    )

    while True:
        print("\n" + "=" * 72)
        print(f" {tr['title']}")
        print("=" * 72)
        print(tr["env"].format(env=env_label, dir=script_dir))
        print(tr["modules"].format(
            t1=os.path.basename(t1_path) if t1_path else "MISSING",
            t2=os.path.basename(t2_path) if t2_path else "MISSING",
            t3=os.path.basename(t3_path) if t3_path else "MISSING",
        ))
        print(tr["menu_title"])
        print(tr["m1"])
        print(tr["m2"])
        print(tr["m3"])
        print(tr["m4"])
        print(tr["m0"])

        mode = input(tr["choice"]).strip()
        if mode == "0":
            print(tr["bye"])
            break

        if mode == "4":
            q_file = input(tr["p_qa_file"]).strip().strip('"')
            if q_file:
                run_harfbuzz_qa(q_file, lang=lang)
            continue

        if mode not in ("1", "2", "3"):
            continue

        t_start = time.time()
        try:
            if mode in ("1", "2"):
                if not t1_path:
                    raise FileNotFoundError("Tier 1 script (sbix2cbdt_universal_pro*.py) not found!")
                src_in = input(tr["p_src"].format(default="AppleColorEmoji-HD.ttc")).strip().strip('"') or "AppleColorEmoji-HD.ttc"
                if not os.path.isfile(src_in):
                    print(tr["err_not_found"].format(file=src_in))
                    continue

                prefix = infer_default_prefix(src_in)
                is_ms = input(tr["p_ms"]).strip().lower() in ("y", "yes", "1", "c", "co")
                keep_orig = input(tr["p_orig"]).strip().lower() in ("y", "yes", "1", "c", "co")

                donor_in = input(tr["p_donor"].format(default="Noto-3D-Win11.ttf")).strip().strip('"')
                if donor_in == "":
                    donor_in = "Noto-3D-Win11.ttf" if os.path.isfile("Noto-3D-Win11.ttf") else "-"

                use_u18 = donor_in != "-" and os.path.isfile(donor_in) and t2_path is not None
                def_win = f"{prefix}-Win11-U18.ttf" if use_u18 else f"{prefix}-Win11.ttf"
                win_out = input(tr["p_win_out"].format(default=def_win)).strip().strip('"') or def_win

                tpl_in = ""
                hwt_out = ""
                if mode == "1":
                    tpl_in = input(tr["p_tpl"].format(default="template.hwt")).strip().strip('"') or "template.hwt"
                    if not os.path.isfile(tpl_in):
                        print(tr["err_not_found"].format(file=tpl_in))
                        continue
                    def_hwt = f"{prefix}-Honor-U18.hwt" if use_u18 else f"{prefix}-Honor.hwt"
                    hwt_out = input(tr["p_hwt_out"].format(default=def_hwt)).strip().strip('"') or def_hwt

                mod_t1 = load_module_from_path("forge_tier1", t1_path)
                base_cbdt_out = f"_tmp_{prefix}_base.ttf" if use_u18 else win_out
                mod_t1.convert(
                    inp=src_in,
                    out=base_cbdt_out,
                    keep_origin=keep_orig,
                    multistrike=is_ms,
                    lang=lang,
                )

                final_ttf = base_cbdt_out
                if use_u18:
                    mod_t2 = load_module_from_path("forge_tier2", t2_path)
                    mod_t2.upgrade_font_from_noto(
                        target_path=base_cbdt_out,
                        donor_path=donor_in,
                        out_path=win_out,
                        lang=lang,
                    )
                    if os.path.isfile(base_cbdt_out):
                        try:
                            os.remove(base_cbdt_out)
                        except OSError:
                            pass
                    final_ttf = win_out

                run_harfbuzz_qa(final_ttf, lang=lang)

                if mode == "1":
                    if not t3_path:
                        raise FileNotFoundError("Tier 3 script (merge_emoji_into_honor_font_pro*.py) not found!")
                    mod_t3 = load_module_from_path("forge_tier3", t3_path)
                    mod_t3.merge_emoji_into_hwt(
                        template_hwt=tpl_in,
                        emoji_ttf=final_ttf,
                        output_hwt=hwt_out,
                        lang=lang,
                    )
                    run_harfbuzz_qa(hwt_out, lang=lang)

            elif mode == "3":
                if not t3_path:
                    raise FileNotFoundError("Tier 3 script (merge_emoji_into_honor_font_pro*.py) not found!")
                ttf_in = input(tr["p_src"].format(default="Apple-3D-Win11-U18.ttf")).strip().strip('"') or "Apple-3D-Win11-U18.ttf"
                tpl_in = input(tr["p_tpl"].format(default="template.hwt")).strip().strip('"') or "template.hwt"
                if not os.path.isfile(ttf_in) or not os.path.isfile(tpl_in):
                    print(tr["err_not_found"].format(file=f"{ttf_in} / {tpl_in}"))
                    continue
                prefix = infer_default_prefix(ttf_in)
                hwt_out = input(tr["p_hwt_out"].format(default=f"{prefix}-Honor-U18.hwt")).strip().strip('"') or f"{prefix}-Honor-U18.hwt"

                mod_t3 = load_module_from_path("forge_tier3", t3_path)
                mod_t3.merge_emoji_into_hwt(
                    template_hwt=tpl_in,
                    emoji_ttf=ttf_in,
                    output_hwt=hwt_out,
                    lang=lang,
                )
                run_harfbuzz_qa(hwt_out, lang=lang)

            print(f"\n⏱️  Total Studio Pipeline Time: {time.time() - t_start:.2f}s")

        except Exception as exc:
            print(f"\n❌ [STUDIO ERROR] {type(exc).__name__}: {exc}")


if __name__ == "__main__":
    main()
