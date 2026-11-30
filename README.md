<div align="center">

# 🎨 Universal Emoji Forge
<div align="center">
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
</div>
### Cross-Vendor Emoji Restoration, Unicode 18.0+ Optical Upgrader & Mobile Theme Packager

**🌐 Language / Ngôn ngữ / 语言 / Язык:**  
🇺🇸 **English** | 🇻🇳 [Tiếng Việt](README.vi.md) | 🇨🇳 [中文 (Chinese)](README.zh.md) | 🇷🇺 [Русский (Russian)](README.ru.md)

[![Python](https://shields.io)](https://python.org)
[![OpenType](https://shields.io)](https://microsoft.com)
[![Unicode](https://shields.io)](https://unicode.org)
[![HarfBuzz QA](https://shields.io)](#)
[![Platform](https://shields.io)](#)

**The Ultimate Cross-Vendor Emoji Restoration & Generation Upgrade Studio for Windows 10/11 & Android / Honor MagicOS.**  
Converts community-packaged `.ttc`/`.ttf` `sbix` emoji ports (**Google Noto 3D**, **Apple iOS**, **Samsung OneUI**, **JoyPixels**, **WhatsApp**) into standardized `109px` `CBDT/CBLC` fonts, repairs missing composite ZWJ sequences and all **261 flags**, optically upgrades legacy vendor fonts up to **Unicode 17.0 & 18.0+**, and packages rootless `.hwt` themes.

📘 **Deep-Dive Engineering:** [🛠️ Engineering Notes: Technical Challenges & Solutions](ENGINEERING_NOTES.md)

</div>

---

## 📸 Real-Device Showcase & Automated QA Proof

<div align="center">

### 🎨 Full 261 Flags & Unicode 1.0 – 18.0+ Visual Poster (`2382×1324 px`, `323/323 1-Glyph Bitmaps`)
![Universal Emoji Forge Poster](assets/noto3d_full_poster.png)

</div>

| 🖥️ Windows 11 Notepad (Emoji 1.0 – 18.0+) | 📱 Honor MagicOS Vikey Keyboard (`.hwt` Rootless) |
| :---: | :---: |
| ![Windows 11 Showcase](assets/win11_notepad_u18.png) | ![Mobile Vikey Showcase](assets/mobile_vikey_u18.png) |
| *Full-body Emoji 12.0 couples & optically tailored U17/U18 glyphs* | *Pixel-aligned Unicode 18.0 glyphs rendered on Vikey Keyboard* |

| 🔬 HarfBuzz QA: Windows 11 (`.ttf`) | 🔬 HarfBuzz QA: Honor MagicOS (`.hwt`) |
| :---: | :---: |
| ![QA Windows 11](assets/terminal_qa_win11.png) | ![QA Honor MagicOS](assets/terminal_qa_honor.png) |
| *258/258 ISO flags + GDEF Mark(3) + 32/32 PASS* | *258/258 ISO flags + GDEF Mark(3) + 32/32 PASS* |

---

## 🌐 The `tuannvbg` Emoji Ecosystem Trilogy

**Universal Emoji Forge** is the third-generation flagship in an interconnected suite of open-source emoji projects:

| Generation | Repository | Core Focus & Architecture |
| :---: | :--- | :--- |
| **Gen 1** | **[`tuannvbg/unicode-flags-for-windows`](https://github.com)** | Foundational Windows 10/11 flag emoji enabler & **Noto Color Emoji 18.0 (2D Edition)** (`70+ ★`). |
| **Gen 2** | **[`tuannvbg/flag-emoji-for-windows-pro`](https://github.com)** | Windows 11 **Fluent 3D `COLRv1` + `CBDT` Hybrid Engine** (`13.59 MB`), 3,136 multi-skin ZWJ sequences & 262 flags. |
| **Gen 3** | **`tuannvbg/universal-emoji-forge`** *(This Repo)* | Cross-vendor `sbix` restoration (**Noto 3D, Apple, Samsung OneUI**), **Unicode 18.0+ optical upgrader**, mobile `.hwt` packager & HarfBuzz QA. |

> **🔗 Cross-Repo Workflow:** Because vector `COLRv1` fonts (Windows 11 Fluent 3D) require Skia rasterization on PC, you can build a `CBDT` font using **[`flag-emoji-for-windows-pro`](https://github.com)** and feed it directly into **Universal Emoji Forge** (even on Android Termux without Skia!) to upgrade Unicode layers or package rootless `.hwt` themes.

---

## ✨ Core Architectural Breakthroughs

1. **Multi-Vendor `sbix` ➔ `109px CBDT/CBLC` Restoration (`sbix2cbdt_universal_pro.py`):**
   * Translates Apple's proprietary `morx` (AAT) state machines into **7,300+ OpenType `GSUB` ligatures** and unifies multi-subtable Google Noto `GSUB` lookups so `VS16` sequences never leave trailing spaces.
   * Dynamically synthesizes missing runtime composites: **34 ZWJ family portraits**, **full-body Emoji 12.0 & 13.1/14.0 holding-hands couples** (same-tone & 2-tone), and **default yellow + skin-toned kiss/heart couples**.
   * Completes all **258 ISO 3166-1 flags + 3 subdivision flags** (`261 total`), auto-fetching the 10 rare territory flags (`AC, BV, CP, DG, EA, HM, MF, SJ, TA, UM`) and text-presentation symbols (`♀️`, `♂️`, `⚕️`) with resilient DoH fallback and version-scoped disk caching.
2. **Cross-Vendor Unicode 18.0+ Optical Upgrader (`merge_emoji_font_from_noto.py`):**
   * Auto-detects target vendor (`Samsung OneUI`, `Apple Color Emoji`, `JoyPixels`, etc.) and current Unicode Emoji layer (`13.0` ➔ `18.0+`).
   * Applies **Per-Vendor Optical Scale Profiles (`VENDOR_SCALE_PROFILES`)** (`Samsung OneUI: 99% hero / -3px nudge` vs. `Apple Color Emoji: 95% hero / -2px nudge`) with `BearingY` ascender clamping (`max_asc = 85% ppem`) so upgraded U17/U18 glyphs match native vendor artwork pixel-for-pixel without clipping.
3. **Honor / Huawei MagicOS `.hwt` Packager (`merge_emoji_into_honor_font_pro.py`):**
   * Embeds `109px` `CBDT/CBLC` bitmaps, syncs `VS16` into **`cmap` Format 14 (UVS)**, strips directional arrows/dashes (`FALLBACK_CHARS`) to preserve crisp system text fallback, and locks all 5 skin-tone modifiers (`U+1F3FB..U+1F3FF`) as **`Mark (class = 3)`** in `GDEF` to prevent Android Minikin run-splitting.
4. **Automated HarfBuzz QA & 4K Showcase Renderer (`forge_studio_pro.py` & `forge_showcase_grid.py`):**
   * Built-in `uharfbuzz` + `CBDT` binary auditor validates **258/258 ISO flags**, **`GDEF` skin marks**, and **32 high-risk edge cases (Emoji 1.0 – 18.0+)** in `< 0.5s`, paired with a `HarfBuzz + Skia` 4K grid poster generator.
---

## 🏗️ 3-Tier Studio Architecture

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
│ • 261 Total Flags    │      │   Tailoring (109px)  │      │ • Rootless .hwt Pack │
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
├── merge_emoji_font_from_noto.py        # Tier 2: Cross-Vendor Unicode 17.0 & 18.0+ Optical Upgrader
├── merge_emoji_into_honor_font_pro.py   # Tier 3: Honor / Huawei MagicOS .hwt Theme Packager
├── forge_showcase_grid.py               # HarfBuzz + Skia 4K Grid & Poster Renderer (.ttf & .hwt)
├── vendor_symbols/apple/                # Core offline iOS text symbols (2640, 2642, 2695)
├── assets/                              # Real-device screenshots, QA proofs & 4K showcase poster
├── ENGINEERING_NOTES.md                 # Deep-dive technical challenges & solutions (EN/VI/ZH/RU)
├── README.md                            # English Documentation
├── README.vi.md                         # Vietnamese Documentation (Tiếng Việt)
├── README.zh.md                         # Chinese Documentation (中文说明)
├── README.ru.md                         # Russian Documentation (Русский)
├── LICENSE                              # MIT License + Third-Party Font Disclaimer
└── .gitignore
```

---

## 🚀 Quick Start & CLI Usage

All scripts automatically detect your platform (**Windows/Linux PC** or **Android Termux**) and self-install required Python packages (`fonttools`, `pillow`, `uharfbuzz`, `skia-python`) plus `pngquant` on first run.

### 1. Interactive Studio Wizard (Recommended — 4 Languages)
```bash
python forge_studio_pro.py
```

### 2. Full 3-Tier CLI Pipeline & QA Audit
```bash
# Step 1: Convert & restore source font (.ttc / .ttf) into standardized 109px CBDT
python sbix2cbdt_universal_pro.py Noto-3D-192.ttf Noto-3D-Win11-U18.ttf --lang en

# Step 2: Upgrade legacy Apple / Samsung font to Unicode 17.0 & 18.0+
python merge_emoji_font_from_noto.py Apple-3D-Base.ttf Noto-3D-Win11-U18.ttf Apple-3D-Win11-U18.ttf --lang en

# Step 3: Package into a rootless Honor / Huawei MagicOS .hwt theme
python merge_emoji_into_honor_font_pro.py template.hwt Noto-3D-Win11-U18.ttf Noto-3D-Honor-U18.hwt --lang en

# Step 4: Run automated HarfBuzz shaping & CBDT bitmap QA audit (Windows .ttf & Mobile .hwt)
python forge_studio_pro.py --qa Noto-3D-Win11-U18.ttf --lang en
python forge_studio_pro.py --qa Noto-3D-Honor-U18.hwt --lang en


# Step 5: Render a 4K PNG showcase poster (261 Flags + Critical ZWJ + U17/U18+)
python forge_showcase_grid.py Noto-3D-Win11-U18.ttf assets/noto3d_full_poster.png --tier poster --lang en
```

---

## 💻 How to Install

* **Windows 11 / 10:**  
  Right-click your generated `.ttf` (`Noto-3D-Win11-U18.ttf`, `Apple-3D-Win11-U18.ttf`, or `OneUI-3D-Win11-U18.ttf`) → **Install for all users** (or point `"Segoe UI Emoji (TrueType)"` in Registry `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts` to your font filename) and restart your PC or browser.
* **Honor / Huawei (MagicOS / EMUI — Zero Root Required):**  
  Copy the generated `.hwt` file (`Noto-3D-Honor-U18.hwt`) into `Internal Storage/Honor/Themes/` (or `Huawei/Themes/`), open the **Themes** app → **Me** → **Themes**, and tap **Apply**.

---

## 🙏 Acknowledgments & Supporting Tools

This project was made possible thanks to the open-source libraries, development environments, input methods, and AI assistants below:

### 1. Core Libraries & Open-Source Projects
* **[FontTools](https://github.com)** — Created by **Just van Rossum** and maintained by **Behdad Esfahbod** & the **Google Fonts** team; used for binary manipulation of OpenType/TrueType tables (`sbix`, `morx`, `CBDT`, `CBLC`, `GSUB`, `GDEF`, `cmap`).
* **[HarfBuzz](https://github.io) & [uHarfBuzz](https://github.com)** — Created by **Behdad Esfahbod**; OpenType text shaping engine used for `morx` probing, automated QA auditing, and showcase rendering.
* **[Skia](https://skia.org) & [skia-python](https://github.com)** — 2D graphics engine by **Google** (Python bindings by **Kota Yamaguchi**); used to render high-resolution PNG showcase grids and posters.
* **[pngquant](https://pngquant.org)** — Created by **Kornel Lesiński (PorneL)**; PNG compressor reducing `CBDT` table sizes while preserving crisp alpha transparency.
* **[Pillow (PIL Fork)](https://python-pillow.org)** — Maintained by **Jeffrey A. Clark (aclark4life)** & contributors; used for pixel-accurate bounding-box cropping (`getbbox`), `LANCZOS` resampling, and `FASTOCTREE` quantization.
* **[Google Noto Color Emoji](https://github.com)** — Open-source Unicode 17.0 & 18.0+ artwork licensed under Apache-2.0 / OFL.
* **[tuannvbg/unicode-flags-for-windows](https://github.com)** & **[tuannvbg/flag-emoji-for-windows-pro](https://github.com)** — Predecessor repositories in the `tuannvbg` Emoji Ecosystem Trilogy.

### 2. Development Environments & Input Methods (PC & Mobile)
* **Windows PC:** **Notepad++** (with `MarkdownViewer++` & high-speed code editing) & **UniKey** (standard Vietnamese input method).
* **Android Mobile:** **Termux** & **Pydroid 3** (terminal and on-device Python runtime), alongside **Vikey** & **Laban Key** (text input and emoji keyboard testing on Honor MagicOS).

### 3. AI Assistants
* **Google Gemini**, **xAI Grok**, **OpenAI ChatGPT**, **ByteDance Dola AI**, and **Microsoft Copilot** — invaluable companions for analyzing OpenType binary structures, optimizing multi-threaded pipelines, and real-world cross-platform QA across Windows and Android.
