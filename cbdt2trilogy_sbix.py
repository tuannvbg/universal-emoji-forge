#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
 cbdt2trilogy_sbix.py
 Universal Trilogy & TTC Packager: Hybrid (COLRv1+CBDT / CBDT) -> Trilogy / .ttc
 Supports PC (Windows/Linux/macOS) & Mobile (Termux) | 4 Languages (EN/VI/ZH/RU)
--------------------------------------------------------------------------------
 Idea & Debug : tuannvbg (https://github.com)
 Code by      : Google Gemini
 Date         : 2026-12-01
================================================================================
"""

import argparse
import glob
import hashlib
import importlib.util
import io
import locale
import os
import platform
import re
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")


# [EN] Detect Android Termux environment
# [VI] Phát hiện môi trường Android Termux
# [ZH] 检测 Android Termux 运行环境
# [RU] Определение среды Android Termux
def is_termux_env() -> bool:
    prefix = os.environ.get("PREFIX", "")
    return "com.termux" in prefix or os.path.exists("/data/data/com.termux")


def ensure_packages():
    required = {"fontTools": "fonttools", "PIL": "pillow"}
    missing = [pkg for mod, pkg in required.items() if importlib.util.find_spec(mod) is None]
    if not missing:
        return
    print(f"[*] Installing missing packages: {', '.join(missing)}...")
    pip_cmd = [sys.executable, "-m", "pip", "install", *missing]
    try:
        subprocess.check_call(pip_cmd)
    except subprocess.CalledProcessError:
        subprocess.check_call(pip_cmd + ["--break-system-packages"])


ensure_packages()

from PIL import Image
from fontTools.ttLib import TTCollection, TTFont, newTable
from fontTools.ttLib.tables import sbixGlyph, sbixStrike

DEFAULT_3_STRIKES = (40, 96, 160)

I18N = {
    "en": {
        "label": "🇺🇸 English",
        "banner": "🚀 UNIVERSAL TRILOGY & TTC PACKAGER (COLRv1 + CBDT + SBIX SHARED-GID)",
        "env": "💻 Env: {env} | CPU: {cores} cores ({w} workers) | pngquant: {pq}",
        "loading": "📂 Loading source font: {file}",
        "info": "🔍 Tables: [{tbl}] | Source CBDT: {ppem}px ({cnt} bitmaps) | Glyphs: {g}/65535",
        "no_cbdt": "❌ Error: Input font must contain CBDT & CBLC tables!",
        "prog": "⚙️  Packing sbix",
        "save": "💾 Saving file: {file}",
        "done": "✅ DONE in {sec:.2f}s! Glyphs: {g}/65535 (0 GID bloat) | 'dupe' saved: {dupe} | Size: {mb:.2f} MB",
        "qa_run": "🔬 Running automated HarfBuzz + Multi-Table QA via forge_studio_pro.py...",
        "on": "On",
        "off": "Off",
        "p_in": "Input Hybrid .ttf/.ttc path (Enter for '{default}'): ",
        "p_st": "Target sbix strikes (Enter for '40,96,160'): ",
        "p_ttc": "Pack output as Apple/Cross-Platform .ttc collection? [y/N]: ",
        "p_out": "Output .ttf/.ttc path (Enter for '{default}'): ",
        "again": "\n(1) Convert another font  |  (0) Exit\nChoice (1/0): ",
        "bye": "Goodbye!",
    },
    "vi": {
        "label": "🇻🇳 Tiếng Việt (Vietnamese)",
        "banner": "🚀 TRÌNH ĐÓNG GÓI TRILOGY & TTC ĐA NỀN TẢNG (COLRv1 + CBDT + SBIX)",
        "env": "💻 Môi trường: {env} | CPU: {cores} nhân ({w} luồng) | pngquant: {pq}",
        "loading": "📂 Đang mở font nguồn: {file}",
        "info": "🔍 Bảng màu: [{tbl}] | Nguồn CBDT: {ppem}px ({cnt} ảnh) | Tổng glyph: {g}/65535",
        "no_cbdt": "❌ Lỗi: Font đầu vào bắt buộc phải có sẵn bảng CBDT & CBLC!",
        "prog": "⚙️  Đóng gói sbix",
        "save": "💾 Đang lưu file: {file}",
        "done": "✅ HOÀN TẤT trong {sec:.2f}s! Glyph: {g}/65535 (0 GID thêm) | Tiết kiệm 'dupe': {dupe} | Dung lượng: {mb:.2f} MB",
        "qa_run": "🔬 Đang tự động kiểm chứng HarfBuzz + Đa bảng qua forge_studio_pro.py...",
        "on": "Bật",
        "off": "Tắt",
        "p_in": "Nhập đường dẫn font Hybrid .ttf/.ttc (Enter '{default}'): ",
        "p_st": "Các mức phân giải sbix (Enter để dùng '40,96,160'): ",
        "p_ttc": "Đóng gói đầu ra thành file .ttc hoàn chỉnh (chuẩn iOS/macOS)? [y/N]: ",
        "p_out": "Nhập tên file .ttf/.ttc đầu ra (Enter '{default}'): ",
        "again": "\n(1) Đóng gói tiếp file khác  |  (0) Thoát\nLựa chọn (1/0): ",
        "bye": "Tạm biệt!",
    },
    "zh": {
        "label": "🇨🇳 中文 (Chinese)",
        "banner": "🚀 通用三合一与 TTC 字体打包引擎 (COLRv1 + CBDT + SBIX 共享 GID)",
        "env": "💻 环境: {env} | CPU: {cores} 核 ({w} 线程) | pngquant: {pq}",
        "loading": "📂 正在加载源字体: {file}",
        "info": "🔍 颜色表: [{tbl}] | 源 CBDT: {ppem}px ({cnt} 位图) | 字形总数: {g}/65535",
        "no_cbdt": "❌ 错误: 输入字体必须包含 CBDT 和 CBLC 表!",
        "prog": "⚙️  打包 sbix",
        "save": "💾 正在保存文件: {file}",
        "done": "✅ 完成! 耗时 {sec:.2f}s | 字形: {g}/65535 (0 新增 GID) | 'dupe' 去重: {dupe} | 大小: {mb:.2f} MB",
        "qa_run": "🔬 正在通过 forge_studio_pro.py 运行自动化 HarfBuzz 多表质检...",
        "on": "开启",
        "off": "关闭",
        "p_in": "输入源 .ttf/.ttc 路径 (回车默认 '{default}'): ",
        "p_st": "目标 sbix 分辨率列表 (回车默认 '40,96,160'): ",
        "p_ttc": "打包输出为完整的 .ttc 字体集合? [y/N]: ",
        "p_out": "输入输出 .ttf/.ttc 文件名 (回车默认 '{default}'): ",
        "again": "\n(1) 继续转换其他字体  |  (0) 退出\n选择 (1/0): ",
        "bye": "再见！",
    },
    "ru": {
        "label": "🇷🇺 Русский (Russian)",
        "banner": "🚀 УНИВЕРСАЛЬНЫЙ СБОРЩИК TRILOGY И TTC (COLRv1 + CBDT + SBIX)",
        "env": "💻 Среда: {env} | CPU: {cores} ядер ({w} потоков) | pngquant: {pq}",
        "loading": "📂 Загрузка исходного шрифта: {file}",
        "info": "🔍 Таблицы: [{tbl}] | Исходный CBDT: {ppem}px ({cnt} битмапов) | Глифов: {g}/65535",
        "no_cbdt": "❌ Ошибка: Входной шрифт должен содержать таблицы CBDT и CBLC!",
        "prog": "⚙️  Сборка sbix",
        "save": "💾 Сохранение файла: {file}",
        "done": "✅ ГОТОВО за {sec:.2f}с! Глифов: {g}/65535 (0 новых GID) | Сжато 'dupe': {dupe} | Размер: {mb:.2f} МБ",
        "qa_run": "🔬 Запуск автоматического аудита HarfBuzz через forge_studio_pro.py...",
        "on": "Вкл",
        "off": "Выкл",
        "p_in": "Путь к исходному .ttf/.ttc (Enter для '{default}'): ",
        "p_st": "Страйки sbix (Enter для '40,96,160'): ",
        "p_ttc": "Упаковать результат в коллекцию .ttc (для iOS/macOS)? [y/N]: ",
        "p_out": "Имя выходного .ttf/.ttc (Enter для '{default}'): ",
        "again": "\n(1) Собрать другой шрифт  |  (0) Выход\nВыбор (1/0): ",
        "bye": "До свидания!",
    },
}
# [EN] Detect environment, vendor/version cache bucket & live save progress bar
# [VI] Nhận diện môi trường, phân vùng cache hãng/version & thanh % lưu file
# [ZH] 检测运行环境、品牌版本缓存目录及保存进度条
# [RU] Определение среды, папки кэша бренда/версии и прогресс-бара сохранения
def detect_environment():
    cores = os.cpu_count() or 2
    is_android = is_termux_env() or "android" in platform.platform().lower()
    if is_android:
        return f"Mobile Termux ({platform.machine()})", cores, max(1, min(2, cores // 2))
    return f"PC {platform.system()} ({platform.machine()})", cores, max(1, min(8, cores))


def detect_lang(user_lang):
    if user_lang in I18N:
        return user_lang
    loc_tuple = locale.getlocale()
    loc = (loc_tuple[0] or os.environ.get("LANG", "")).lower()
    for code in ("vi", "zh", "ru"):
        if loc.startswith(code):
            return code
    return "en"


def detect_font_cache_bucket(font, inp_path=""):
    raw_names = os.path.basename(inp_path).lower() + " "
    orig_version = ""
    if "name" in font:
        for r in font["name"].names:
            try:
                s_val = r.toUnicode()
                raw_names += " " + s_val.lower()
                if r.nameID == 5 and s_val.strip():
                    orig_version = s_val.strip()
            except Exception:
                pass

    if "samsung" in raw_names or "oneui" in raw_names or "one ui" in raw_names:
        vendor_slug = "samsung"
    elif "apple" in raw_names:
        vendor_slug = "apple"
    elif "joypixels" in raw_names:
        vendor_slug = "joypixels"
    elif "whatsapp" in raw_names:
        vendor_slug = "whatsapp"
    elif "segoe" in raw_names or "fluent" in raw_names or "COLR" in font:
        vendor_slug = "fluent3d"
    elif "noto" in raw_names or "google" in raw_names:
        vendor_slug = "noto3d"
    else:
        with open(inp_path, "rb") as f_h:
            sig = hashlib.sha256(f_h.read(512 * 1024)).hexdigest()[:8]
        vendor_slug = f"custom_{sig}"

    clean_ver = re.sub(r"(?i)^version\s*", "", orig_version).strip()
    ver_slug = re.sub(r"[^a-zA-Z0-9._-]+", "_", clean_ver).strip("_").lower()
    return f"{vendor_slug}_{ver_slug}" if ver_slug else vendor_slug


def get_default_cache_dir(bucket=""):
    base_dir = (
        os.path.expanduser("~/.cache/trilogy_sbix_cache")
        if is_termux_env()
        else ".trilogy_sbix_cache"
    )
    return os.path.join(base_dir, bucket) if bucket else base_dir


def show_bar(cur, tot, t0, label):
    pct = (cur / tot * 100) if tot else 100
    cols = shutil.get_terminal_size((80, 20)).columns
    bar_len = 10 if cols < 65 else 22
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


def save_font_with_progress(font_or_ttc, out_path, label_tpl):
    done_evt = threading.Event()
    err_holder = []

    def _writer():
        try:
            font_or_ttc.save(out_path)
        except Exception as exc:
            err_holder.append(exc)
        finally:
            done_evt.set()

    t0 = time.time()
    th = threading.Thread(target=_writer, daemon=True)
    th.start()

    spinners = ("⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏")
    idx = 0
    fname = os.path.basename(out_path)
    while not done_evt.wait(0.25):
        elapsed = time.time() - t0
        cur_mb = os.path.getsize(out_path) / (1024 * 1024) if os.path.exists(out_path) else 0.0
        if cur_mb > 0:
            pct = min(99.0, 75.0 + min(24.0, cur_mb / 4.0))
        else:
            pct = min(74.0, (1.0 - (1.0 / (1.0 + elapsed * 0.22))) * 75.0)
        sp = spinners[idx % len(spinners)]
        idx += 1
        sys.stdout.write(f"\r{sp} {label_tpl.format(file=fname)} [{pct:5.1f}% | {cur_mb:5.1f} MB | {elapsed:4.1f}s] ")
        sys.stdout.flush()

    th.join()
    if err_holder:
        raise err_holder[0]
    final_mb = os.path.getsize(out_path) / (1024 * 1024)
    sys.stdout.write(f"\r✔ {label_tpl.format(file=fname)} [100.0% | {final_mb:5.1f} MB | {time.time() - t0:4.1f}s]\n")
    sys.stdout.flush()


def compress_png_fast(raw_png, pq_bin):
    if pq_bin:
        try:
            p = subprocess.run(
                [pq_bin, "--quality=65-85", "--speed=2", "-"],
                input=raw_png,
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
                check=True,
            )
            if p.stdout:
                return p.stdout
        except Exception:
            pass
    try:
        im = Image.open(io.BytesIO(raw_png)).convert("RGBA")
        q = im.quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.FLOYDSTEINBERG)
        buf = io.BytesIO()
        q.save(buf, format="PNG", optimize=True)
        if len(buf.getvalue()) < len(raw_png):
            return buf.getvalue()
    except Exception:
        pass
    return raw_png


def _resize_worker(task):
    gname, raw_png, src_ppem, dst_ppem, bx, by, h_px, pq_bin, cdir = task
    scale = dst_ppem / float(src_ppem)
    ox = int(round(bx * scale))
    oy = int(round(by * scale)) - max(1, int(round(h_px * scale)))
    use_pq = bool(pq_bin)

    cpath = None
    if cdir:
        h = hashlib.sha256(raw_png).hexdigest()
        cpath = os.path.join(cdir, h[:2], f"{h}_{dst_ppem}_pq{int(use_pq)}.png")
        if os.path.isfile(cpath):
            with open(cpath, "rb") as f_in:
                return gname, f_in.read(), ox, oy, True

    if dst_ppem == src_ppem:
        out_png = raw_png
    else:
        with Image.open(io.BytesIO(raw_png)) as im:
            im = im.convert("RGBA")
            nw = max(1, int(round(im.width * scale)))
            nh = max(1, int(round(im.height * scale)))
            im = im.resize((nw, nh), Image.Resampling.LANCZOS)
            buf = io.BytesIO()
            im.save(buf, format="PNG", optimize=True)
            out_png = compress_png_fast(buf.getvalue(), pq_bin)

    if cpath:
        os.makedirs(os.path.dirname(cpath), exist_ok=True)
        tmp = f"{cpath}.{os.getpid()}.tmp"
        try:
            with open(tmp, "wb") as f_out:
                f_out.write(out_png)
            os.replace(tmp, cpath)
        except OSError:
            if os.path.exists(tmp):
                try:
                    os.remove(tmp)
                except OSError:
                    pass

    return gname, out_png, ox, oy, False
# [EN] Pack CBDT bitmaps into multi-strike 'sbix' (Shared-GID) & optional .ttc
# [VI] Đóng gói bitmap từ CBDT sang bảng 'sbix' (Shared-GID) & tùy chọn xuất .ttc
# [ZH] 使用共享 GID 将 CBDT 位图打包至 'sbix' 并支持导出 .ttc 集合
# [RU] Упаковка битмапов из CBDT в 'sbix' (Shared-GID) и опциональный вывод .ttc
def build_trilogy_font(inp_path, out_path, strikes=DEFAULT_3_STRIKES, cdir=None, no_cache=False, as_ttc=False, lang="en", run_qa=True):
    t0 = time.time()
    tr = I18N.get(lang, I18N["en"])
    env_name, cores, workers = detect_environment()
    pq_bin = shutil.which("pngquant")

    print(f"\n{tr['banner']}")
    print(tr["env"].format(env=env_name, cores=cores, w=workers, pq=tr["on"] if pq_bin else tr["off"]))
    print(tr["loading"].format(file=inp_path))

    is_in_ttc = inp_path.lower().endswith(".ttc")
    font = TTFont(inp_path, fontNumber=0, lazy=False) if is_in_ttc else TTFont(inp_path, lazy=False)
    if "CBDT" not in font or "CBLC" not in font:
        font.close()
        print(tr["no_cbdt"])
        sys.exit(1)

    cache_bucket = detect_font_cache_bucket(font, inp_path)
    if cdir is None:
        active_cache = None if no_cache else get_default_cache_dir(cache_bucket)
    else:
        active_cache = None if no_cache else os.path.join(cdir, cache_bucket)

    cblc_strikes = font["CBLC"].strikes
    best_idx = max(
        range(len(cblc_strikes)),
        key=lambda i: cblc_strikes[i].bitmapSizeTable.ppemY or cblc_strikes[i].bitmapSizeTable.ppemX,
    )
    src_ppem = cblc_strikes[best_idx].bitmapSizeTable.ppemY or 109
    src_data = font["CBDT"].strikeData[best_idx]

    source_items = []
    for gname, bm in src_data.items():
        raw_png = getattr(bm, "imageData", None)
        m = getattr(bm, "metrics", None)
        if raw_png and m:
            source_items.append((gname, raw_png, m.BearingX, m.BearingY, m.height))

    tbl_list = [t for t in ("COLRv1", "CBDT", "sbix") if (t == "COLRv1" and "COLR" in font) or t in font or t == "sbix"]
    total_glyphs = len(font.getGlyphOrder())
    print(tr["info"].format(tbl="+".join(tbl_list), ppem=src_ppem, cnt=len(source_items), g=total_glyphs))
    print(f"⚡ Disk Cache: {tr['on'] if active_cache else tr['off']} [{cache_bucket}]")

    sbix_tbl = newTable("sbix")
    sbix_tbl.version = 1
    sbix_tbl.flags = 1
    sbix_tbl.strikes = {}

    glyph_order = font.getGlyphOrder()
    sorted_strikes = sorted(strikes)
    tot_tasks = len(source_items) * len(sorted_strikes)
    done_cnt = 0
    cache_hits = 0
    dupe_saved = 0
    ts_bar = time.time()
    show_bar(0, tot_tasks, ts_bar, tr["prog"])

    with ThreadPoolExecutor(max_workers=workers) as ex:
        for dst_ppem in sorted_strikes:
            strike = sbixStrike.Strike()
            strike.ppem = dst_ppem
            strike.resolution = 72

            for gname in glyph_order:
                sg = sbixGlyph.Glyph()
                sg.glyphName = gname
                sg.graphicType = None
                sg.originOffsetX = 0
                sg.originOffsetY = 0
                sg.imageData = b""
                strike.glyphs[gname] = sg

            tasks = [
                (gname, raw_png, src_ppem, dst_ppem, bx, by, h_px, pq_bin, active_cache)
                for gname, raw_png, bx, by, h_px in source_items
            ]

            seen_hashes = {}
            for gname, out_png, ox, oy, is_hit in ex.map(_resize_worker, tasks):
                done_cnt += 1
                if is_hit:
                    cache_hits += 1
                if done_cnt % 100 == 0 or done_cnt == tot_tasks:
                    show_bar(done_cnt, tot_tasks, ts_bar, tr["prog"])

                if gname not in strike.glyphs:
                    continue
                sg = strike.glyphs[gname]
                sg.originOffsetX = ox
                sg.originOffsetY = oy

                h_digest = hashlib.sha256(out_png).digest()
                if h_digest in seen_hashes:
                    sg.graphicType = "dupe"
                    sg.referenceGlyphName = seen_hashes[h_digest]
                    sg.imageData = b""
                    dupe_saved += 1
                else:
                    sg.graphicType = "png "
                    sg.imageData = out_png
                    seen_hashes[h_digest] = gname

            sbix_tbl.strikes[dst_ppem] = strike

    font["sbix"] = sbix_tbl
    if "DSIG" in font:
        del font["DSIG"]

    pack_ttc = as_ttc or out_path.lower().endswith(".ttc")
    if pack_ttc:
        if not out_path.lower().endswith(".ttc"):
            out_path = os.path.splitext(out_path)[0] + ".ttc"
        ttc = TTCollection()
        ttc.fonts.append(font)
        save_font_with_progress(ttc, out_path, tr["save"])
    else:
        save_font_with_progress(font, out_path, tr["save"])

    font.close()

    mb = os.path.getsize(out_path) / (1024 * 1024)
    print(tr["done"].format(sec=time.time() - t0, g=total_glyphs, dupe=dupe_saved, mb=mb))
    print(f"⚡ Cache Hit: {cache_hits}/{tot_tasks} [{cache_bucket}]")

    if run_qa:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        qa_script = os.path.join(script_dir, "forge_studio_pro.py")
        if os.path.isfile(qa_script):
            print(tr["qa_run"])
            subprocess.run([sys.executable, qa_script, "--qa", out_path, "--lang", lang], check=False)



def run_interactive_wizard():
    lang_keys = ("en", "vi", "zh", "ru")
    while True:
        print("\n" + "=" * 72)
        print(" SELECT LANGUAGE / CHỌN NGÔN NGỮ / 选择语言 / ВЫБЕРИТЕ ЯЗЫК")
        print("=" * 72)
        for idx, k in enumerate(lang_keys, 1):
            print(f"  ({idx}) {I18N[k]['label']}")
        print("  (0) Exit / Thoát / 退出 / Выход")

        ch = input("\n👉 Choice (1-4, default=1): ").strip()
        if ch == "0":
            print(I18N["en"]["bye"])
            break

        lang = lang_keys[int(ch) - 1] if ch in ("1", "2", "3", "4") else "en"
        tr = I18N[lang]

        inp = input(tr["p_in"].format(default="seguiemj_3d_pro_final.ttf")).strip().strip('"') or "seguiemj_3d_pro_final.ttf"
        st_in = input(tr["p_st"]).strip()
        strikes = tuple(int(x.strip()) for x in st_in.split(",") if x.strip()) if st_in else DEFAULT_3_STRIKES

        ttc_ans = input(tr["p_ttc"]).strip().lower()
        want_ttc = ttc_ans in ("y", "yes", "1", "c", "co")

        stem, _ = os.path.splitext(inp)
        def_out = f"{stem}_Trilogy.ttc" if want_ttc else f"{stem}_Trilogy.ttf"
        out = input(tr["p_out"].format(default=def_out)).strip().strip('"') or def_out

        try:
            build_trilogy_font(inp, out, strikes=strikes, as_ttc=want_ttc, lang=lang, run_qa=True)
        except Exception as exc:
            print(f"\n[FAILED] {type(exc).__name__}: {exc}")

        if input(tr["again"]).strip() == "0":
            print(tr["bye"])
            break


if __name__ == "__main__":
    if len(sys.argv) == 1:
        run_interactive_wizard()
    else:
        p = argparse.ArgumentParser(description="Universal Trilogy & TTC Packager (COLRv1 + CBDT + sbix Shared-GID)")
        p.add_argument("input", help="Input Hybrid .ttf/.ttc font")
        p.add_argument("output", nargs="?", help="Output Trilogy .ttf or .ttc font")
        p.add_argument("--strikes", default="40,96,160", help="Comma-separated sbix PPEM strikes (default: 40,96,160)")
        p.add_argument("--ttc", action="store_true", help="Pack output into an Apple/Cross-Platform .ttc collection")
        p.add_argument("--cache-dir", default=None, help="Custom disk cache root directory")
        p.add_argument("--no-cache", action="store_true", help="Disable disk cache")
        p.add_argument("--lang", choices=["en", "vi", "zh", "ru"], default=None, help="UI Language")
        p.add_argument("--no-qa", action="store_true", help="Skip automatic forge_studio QA audit")
        args = p.parse_args()

        stem_b, _ = os.path.splitext(args.input)
        ext = ".ttc" if args.ttc else ".ttf"
        out_f = args.output or f"{stem_b}_Trilogy{ext}"
        st_tuple = tuple(int(x.strip()) for x in args.strikes.split(",") if x.strip())
        build_trilogy_font(
            inp_path=args.input,
            out_path=out_f,
            strikes=st_tuple,
            cdir=args.cache_dir,
            no_cache=args.no_cache,
            as_ttc=args.ttc,
            lang=detect_lang(args.lang),
            run_qa=not args.no_qa,
        )
