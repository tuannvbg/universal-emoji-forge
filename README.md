<div align="center">

# 🎨 Universal Emoji Forge
### Cross-Vendor Emoji Restoration, Unicode 18.0+ Upgrader & Mobile Theme Packager
<p>
  <a href="https://github.com/tuannvbg/universal-emoji-forge/releases">
    <img src="https://img.shields.io/github/downloads/tuannvbg/universal-emoji-forge/total?label=Downloads&style=flat" alt="Downloads"/>
  </a>
  <a href="https://github.com/tuannvbg/universal-emoji-forge/stargazers">
    <img src="https://img.shields.io/github/stars/tuannvbg/universal-emoji-forge?color=green&label=Stars&style=flat" alt="Stars"/>
  </a>
  <a href="https://github.com/tuannvbg/universal-emoji-forge/subscription">
    <img src="https://img.shields.io/github/watchers/tuannvbg/universal-emoji-forge?color=green&label=Watchers&style=flat" alt="Watchers"/>
  </a>
  <a href="https://github.com/tuannvbg/universal-emoji-forge/forks">
    <img src="https://img.shields.io/github/forks/tuannvbg/universal-emoji-forge?label=Forks&style=flat-square" alt="Forks"/>
  </a>
</p>
<p>
  <a href="https://python.org"><img src="https://shields.io" alt="Python"/></a>
  <a href="https://microsoft.com"><img src="https://shields.io" alt="OpenType"/></a>
  <a href="https://unicode.org"><img src="https://shields.io" alt="Unicode"/></a>
  <a href="https://github.io"><img src="https://shields.io" alt="Website"/></a>
</p>

**Read this in other languages:**  
🇺🇸 **English** | [🇻🇳 Tiếng Việt (Vietnam)](README.vi.md) | [🇨🇳 中文 (China)](README.zh.md) | [🇷🇺 Русский (Russia)](README.ru.md)  
🌐 **Interactive Website:** [tuannvbg.github.io/universal-emoji-forge](https://tuannvbg.github.io/universal-emoji-forg) | 📘 **Deep-Dive Engineering:** [🛠️ Engineering Notes](ENGINEERING_NOTES.md)

</div>

---

## 🌟 Overview

**Universal Emoji Forge** is more than a simple font converter—it is an end-to-end **Emoji Restoration & Generation Upgrade Studio**. It takes community-packaged `.ttc` / `.ttf` emoji ports from GitHub or the internet (such as **Google Noto 3D**, **Apple iOS**, **Samsung OneUI**, **JoyPixels**, **Twemoji**, or **WhatsApp**), repairs missing composite ligatures and flags, upgrades legacy and hybrid fonts up to **Unicode 17.0 & 18.0+** using **Google Noto 3D** with **zero GID bloat**, and packages ready-to-install fonts for **Windows 10/11** and **Honor / Huawei MagicOS (`.hwt`)**.

---

## 📸 Real-Device Showcase & Automated QA Proof

<div align="center">

### 🎨 Full 261 Flags & Unicode 1.0 – 18.0+ Visual Poster (`2382×1324 px`, `323/323 1-Glyph Bitmaps`)
![Universal Emoji Forge Poster](assets/noto3d_full_poster.png)

| 🖥️ Windows 11 Notepad (Emoji 1.0 – 18.0+) | 📱 Honor MagicOS Vikey Keyboard (`.hwt` Rootless) |
| :---: | :---: |
| ![Windows 11 Showcase](assets/win11_notepad_u18.png) | ![Mobile Vikey Showcase](assets/mobile_vikey_u18.png) |
| *Full-body Emoji 12.0 couples & optically tailored U17/U18 glyphs* | *Pixel-aligned Unicode 18.0 glyphs rendered on Vikey Keyboard* |

| 🔬 HarfBuzz QA: Windows 11 (`.ttf`) | 🔬 HarfBuzz QA: Honor MagicOS (`.hwt`) |
| :---: | :---: |
| ![QA Windows 11](assets/terminal_qa_win11.png) | ![QA Honor MagicOS](assets/terminal_qa_honor.png) |
| *258/258 ISO flags + GDEF Mark(3) + 32/32 PASS* | *258/258 ISO flags + GDEF Mark(3) + 32/32 PASS* |

| 🛡️ Zero-GID-Bloat Upgrade: Windows 11 Fluent 3D (`COLR + CBDT`) |
| :---: |
| ![Fluent 3D U18+ Slot Recycling Proof](assets/terminal_fluent_u18_proof.png) |
| *`ttx -l` & `Glyph Budget` audit: Upgrades `seguiemj_pc_3d.ttf` (`COLR+CBDT`) to U18.0+ by recycling `19` internal `COLR` slots (`65,180/65,535` unchanged, `58,273` free CBDT slots for U19.0+)* |

</div>

---

## ✨ Key Capabilities

1. **Multi-Vendor `sbix` ➔ `CBDT/CBLC` Restoration (`sbix2cbdt_universal_pro.py`):**
   * Translates Apple's proprietary `morx` (AAT) state machines into **7,300+ OpenType `GSUB` ligatures** and consolidates fragmented lookups into `Lookup 0`.
   * Dynamically synthesizes missing runtime composites: **34 ZWJ family portraits**, **full-body Emoji 12.0 & 13.1/14.0 holding-hands couples**, and **default yellow + skin-toned kiss/heart couples**.
   * Completes all **258 ISO 3166-1 flags** (fetching the 10 rare territory flags and text-presentation symbols `♀️`, `♂️`, `⚕️` with offline caching).
   * Clamps `BearingY` to the typographic ascender (`85% ppem`) to prevent top-edge clipping on Windows 11 and locks skin-tone modifiers (`U+1F3FB..U+1F3FF`) as `Mark (class = 3)` in `GDEF`.
2. **Cross-Vendor Unicode 18.0+ Upgrader (`merge_emoji_font_from_noto.py`):**
   * Auto-detects target font vendor (`Samsung OneUI`, `Apple Color Emoji`, `Windows 11 Fluent 3D`, etc.) and current Unicode Emoji layer (`13.0` ➔ `18.0+`).
   * Extracts only missing Unicode 17.0/18.0+ glyphs and ZWJ sequences from **Google Noto 3D** and applies **Per-Vendor Optical Scale Profiles** so upgraded glyphs match native artwork pixel-for-pixel.
   * **Zero-GID-Bloat `COLR` Slot Recycling:** When upgrading dense hybrid `COLR + CBDT` fonts (such as Windows 11 `seguiemj_pc_3d.ttf` at `65,180 / 65,535` glyphs), dynamically recycles unreferenced internal `COLR` sub-component slots—adding **zero** new GIDs while keeping **58,273 free `CBDT` slots** ready for **Unicode 19.0, 20.0+**.
3. **Honor / Huawei MagicOS `.hwt` Packager (`merge_emoji_into_honor_font_pro.py`):**
   * Embeds normalized `CBDT/CBLC` bitmaps, `GDEF` mark classes, and `cmap Format 14 (UVS)` directly into `DroidSansChinese.ttf` inside an `.hwt` theme package—ready to apply with **zero root required**.
4. **Automated HarfBuzz QA Auditor (`forge_studio_pro.py`):**
   * One-command studio orchestrator with a built-in `uharfbuzz` + `CBDT` binary auditor that validates **258 ISO flags**, **`GDEF` skin marks**, and **32 high-risk edge cases (Emoji 1.0 – 18.0)** in `< 0.5s`.
---

## 🏗️ 3-Tier Architecture

```text
┌─────────────────────────────────────────────────────────────────────────────┐
│                   forge_studio_pro.py (Orchestrator & QA)                   │
└──────┬───────────────────────────────┬───────────────────────────────┬──────┘
       │ Tier 1                        │ Tier 2                        │ Tier 3
       ▼                               ▼                               ▼
┌──────────────────────┐      ┌──────────────────────┐      ┌──────────────────────┐
│ sbix2cbdt_universal  │      │ merge_emoji_font_    │      │ merge_emoji_into_    │
│ _pro.py              │      │ from_noto.py         │      │ honor_font_pro.py    │
├──────────────────────┤      ├──────────────────────┤      ├──────────────────────┤
│ • Community .ttc/ttf │      │ • Auto Vendor & Ver  │      │ • Extracts Honor     │
│ • morx -> GSUB       │ ───► │ • U13.0 -> U18.0+    │ ───► │   DroidSansChinese   │
│ • 34 ZWJ Families    │      │ • Noto 3D Donor      │      │ • GDEF Mark(3) Lock  │
│ • Full-Body Couples  │      │ • Per-Vendor Optical │      │ • VS16 Format 14 UVS │
│ • 258 ISO Flags      │      │   + COLR Slot Reuse  │      │ • Rootless .hwt Pack │
└──────────────────────┘      └──────────────────────┘      └──────────────────────┘
           │                             │                             │
           ▼                             ▼                             ▼
  Base CBDT (109px)            Windows 10/11 U18+            Honor / Huawei .hwt
```

---

## 📁 Repository Structure

```text
universal-emoji-forge/
├── forge_studio_pro.py                  # Unified 3-Tier Studio Orchestrator & HarfBuzz QA Auditor
├── sbix2cbdt_universal_pro.py           # Tier 1: Multi-Vendor sbix -> 109px CBDT/CBLC & morx->GSUB Engine
├── merge_emoji_font_from_noto.py        # Tier 2: Cross-Vendor U17/U18+ Optical Upgrader & COLR Slot Recycler
├── merge_emoji_into_honor_font_pro.py   # Tier 3: Honor / Huawei MagicOS .hwt Theme Packager
├── forge_showcase_grid.py               # Automated 4K Visual Poster Generator (261 Flags + U1.0-U18.0+)
├── index.html                           # 4-Language Interactive GitHub Pages Showcase Website
├── assets/                              # Visual Showcase Posters, Device Proofs & HarfBuzz QA Logs
├── vendor_symbols/                      # Offline cache for vendor-specific symbols & 10 rare ISO flags
├── ENGINEERING_NOTES.md                 # Engineering Handbook — English
├── ENGINEERING_NOTES.vi.md              # Engineering Handbook — Vietnamese (Tiếng Việt)
├── ENGINEERING_NOTES.zh.md              # Engineering Handbook — Chinese (中文)
├── ENGINEERING_NOTES.ru.md              # Engineering Handbook — Russian (Русский)
├── README.md                            # Main Documentation — English
├── README.vi.md                         # Documentation — Vietnamese (Tiếng Việt)
├── README.zh.md                         # Documentation — Chinese (中文说明)
├── README.ru.md                         # Documentation — Russian (Русский)
├── LICENSE                              # MIT License
└── .gitignore
```

---

## ⚙️ Installation & Prerequisites

All scripts automatically detect your environment (**Windows/Linux PC** or **Android Termux**) and self-install required Python dependencies (`fonttools`, `pillow`, `uharfbuzz`) as well as `pngquant` on first run.

```bash
git clone https://github.com
cd universal-emoji-forge
```

### Input Files Needed (Available in [Releases](https://github.com/tuannvbg/universal-emoji-forge/releases/tag/v1.0.0-build-sources))
* **Source Vendor Font (`.ttc` / `.ttf`):** Community-packaged `sbix` emoji ports (e.g., `Noto-3D-192.ttf`, `AppleColorEmoji-HD.ttc`, `oneui.ttc`).
* **Unicode 18.0+ Donor Font (for Tier 2):** A `109px` `CBDT` build of Google Noto 3D (`Noto-3D-Win11-U18.ttf`).
* **Template `.hwt` Theme (for Tier 3):** Any valid Honor/Huawei `.hwt` font theme containing `fonts/DroidSansChinese.ttf` (`template.hwt`).

---

## 🚀 Quick Start

### 1. Interactive Studio Mode (Recommended)
Run the unified studio with zero arguments to launch the 4-language interactive wizard (`English`, `Tiếng Việt`, `中文`, `Русский`):

```bash
python forge_studio_pro.py
```

### 2. Command-Line Pipeline (3-Tier Execution)

```bash
# Step 1: Convert & restore community Apple/Samsung .ttc into standardized 109px CBDT
python sbix2cbdt_universal_pro.py AppleColorEmoji-HD.ttc Apple-3D-Base.ttf --lang en

# Step 2: Upgrade to Unicode 17.0 & 18.0+ with per-vendor optical tailoring & COLR slot recycling
python merge_emoji_font_from_noto.py Apple-3D-Base.ttf Noto-3D-Win11-U18.ttf Apple-3D-Win11-U18.ttf --lang en

# Step 3: Package into a rootless Honor / Huawei MagicOS .hwt theme
python merge_emoji_into_honor_font_pro.py template.hwt Apple-3D-Win11-U18.ttf Apple-3D-Honor-U18.hwt --lang en

# Step 4: Run automated HarfBuzz shaping & CBDT bitmap QA audit
python forge_studio_pro.py --qa Apple-3D-Honor-U18.hwt --lang en
```

---

## 🔬 Automated HarfBuzz QA Benchmark

Running `forge_studio_pro.py --qa <file.ttf|file.hwt>` verifies **100% binary & shaping integrity** in `< 0.5s`:
* **`ISO_258_FLAGS`:** Verifies all **258 ISO 3166-1 flags** (including `AC, BV, CP, DG, EA, HM, MF, SJ, TA, UM`) resolve to 1 bitmap glyph.
* **`GDEF_Skin_Marks`:** Verifies all 5 skin-tone modifiers (`U+1F3FB..U+1F3FF`) are locked as `Mark (3)` to prevent Android Minikin run-splitting.
* **32 Critical Edge Cases (`Emoji 1.0` ➔ `18.0`):** Validates `♀️♂️⚕️`, `💑`, `💏`, `👩‍❤️‍👨`, `🛌..🛌🏿`, ZWJ families (`👨‍👩‍👧‍👦`), `🕵️‍♀️`, `🏊‍♂️`, `🏌🏻..🏌🏿`, full-body holding-hands (`👭🏻`, `👬🏿`, `👩🏽‍🤝‍👨🏻`), `🤽🏿‍♀️`, `  `, `🧑‍🩰`, `  `, and `  🏿`.

---

## 💻 Installation Guide

* **Windows 11 / 10:**  
  Right-click your generated `.ttf` font (`Noto-3D-Win11-U18.ttf`, `Apple-3D-Win11-U18.ttf`, or `OneUI-3D-Win11-U18.ttf`) → select **Install for all users** (or point `"Segoe UI Emoji (TrueType)"` in `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts` to the new font filename), then restart your PC or browser.
* **Honor / Huawei (MagicOS / EMUI — Zero Root Required):**  
  Copy the generated `.hwt` theme file (`Noto-3D-Honor-U18.hwt`) to `Internal Storage/Honor/Themes/` (or `Huawei/Themes/`), open the system **Themes** app → **Me** → **Themes**, and tap **Apply**.

---

## 🙏 Acknowledgments & Supporting Tools

This project was made possible thanks to the following open-source libraries, development environments, input methods, and AI assistants:

### 1. Core Open-Source Libraries & Related Projects
* **[FontTools](https://github.com/FontTools)** — Created by **Just van Rossum** and maintained by **Behdad Esfahbod** & the **Google Fonts** team; powers low-level OpenType/TrueType binary table manipulation (`sbix`, `morx`, `CBDT`, `CBLC`, `GSUB`, `GDEF`, `cmap`).
* **[HarfBuzz](https://github.com/harfbuzz) & [uHarfBuzz](https://github.com/uHarfBuzz)** — Created by **Behdad Esfahbod**; OpenType text-shaping engine used for `morx` rule discovery, automated QA auditing, and preview rendering.
* **[Skia](https://skia.org) & [skia-python](https://github.com/skia-python)** — **Google's** open-source 2D graphics engine (Python bindings by **Kota Yamaguchi**); renders high-resolution PNG grids and showcase posters.
* **[pngquant](https://pngquant.org)** — Developed by **Kornel Lesiński (PorneL)**; lossy PNG compressor preserving full alpha transparency while drastically shrinking `CBDT` table size.
* **[Pillow (PIL Fork)](https://python-pillow.org)** — Maintained by **Jeffrey A. Clark (aclark4life)** & contributors; handles pixel-accurate bounding-box trimming (`getbbox`), `LANCZOS` resampling, and `FASTOCTREE` quantization.
* **[Google Noto Color Emoji](https://github.com/googlefonts/noto-emoji)** — Unicode 17.0 & 18.0+ open-source emoji artwork under Apache-2.0 / OFL licenses.
* **[tuannvbg/unicode-flags-for-windows](https://github.com/tuannvbg/unicode-flags-for-windows)** & **[tuannvbg/flag-emoji-for-windows-pro](https://github.com/tuannvbg/flag-emoji-for-windows-pro)** — The first two pioneering generations of the `tuannvbg` Open-Source Emoji Ecosystem Trilogy.

### 2. Development Environments & Input Methods (PC & Mobile)
* **Windows PC:** **Notepad++** (with the `MarkdownViewer++` plugin for rapid code and documentation editing) and **UniKey** (standard Vietnamese input method).
* **Android Mobile:** **Termux** and **Pydroid 3** (on-device terminal & native Python runtime environments), alongside **Vikey** and **Laban Key** (real-device Honor MagicOS typing and emoji keyboard testing).

### 3. AI Assistant Companions
* **Google Gemini**, **ByteDance Dola AI**, **Anthropic Claude AI**, **OpenAI ChatGPT**, **xAI Grok**, and **Microsoft Copilot** — Technical collaborators throughout OpenType binary inspection, multi-threaded pipeline optimization, architectural peer review (inspiring our Zero-GID-Bloat `COLR` slot-recycling breakthrough), and cross-platform Windows & Android device testing.

---

## 🙌 Credits
* **Concept, Architecture, Real-Device QA & Visual Calibration:** `tuannvbg`
* **Core Implementation:** Google Gemini

