# 🛠️ Technical Lessons Learned: Hybrid Unicode 18.0 & Cross-Platform Emoji Engineering

> 🌍 **Language:** [🇺🇸 English](ENGINEERING_NOTES.md) | [🇻🇳 Tiếng Việt](ENGINEERING_NOTES.vi.md) | [🇨🇳 中文](ENGINEERING_NOTES.zh.md) | [🇷🇺 Русский](ENGINEERING_NOTES.ru.md)

> **Practical Engineering Handbook** documenting real-world discoveries from converting `sbix` fonts to Windows `CBDT/CBLC`, surgically merging **Apple Color Emoji / Samsung OneUI / Windows 11 Fluent 3D + Google Noto 3D (Unicode 18.0+)**, recycling internal `COLR` glyph slots, and solving cross-platform rendering quirks across **Windows 11/10** and **Honor MagicOS / EMUI**.

---

## 📌 Table of Contents
1. [The "Surgical Patch" Discipline for Merging Unicode 18.0 from Noto 3D into Vendor Fonts](#1-the-surgical-patch-discipline-for-merging-unicode-180-from-noto-3d-into-vendor-fonts)
2. [Unlocking Text-Default Emojis (`VS16` `U+FE0F`) at the `sbix2cbdt` Core](#2-unlocking-text-default-emojis-vs16-ufe0f-at-the-sbix2cbdt-core)
3. [Core Rendering Differences: Windows 11 (DirectWrite) vs. Honor MagicOS (Minikin/Skia)](#3-core-rendering-differences-windows-11-directwrite-vs-honor-magicos-minikinskia)
4. [Arithmetic & Structural Verification Before Device Testing](#4-arithmetic--structural-verification-before-device-testing)
5. [Zero-GID-Bloat `COLR` Slot Recycling for Dense Hybrid Fonts](#5-zero-gid-bloat-colr-slot-recycling-for-dense-hybrid-fonts)

---

## 1. The "Surgical Patch" Discipline for Merging Unicode 18.0 from Noto 3D into Vendor Fonts

### ⚠️ The Problem
* Scanning all `GSUB` rules (including `LookupType 4` and `Extension LookupType 7`) from **Noto Color Emoji 3D** against **Apple Color Emoji** using naive sequence matching misidentifies **1,800+ legacy sequences** (due to differences in `U+FE0F` placement, `.L`/`.R` split-half couple conventions, or `U+27A1` directional suffixes) as new emojis.
* **Consequence:** Over 1,700 Noto 3D bitmaps overwrite Apple's native artwork, inflating the file size by **+11.54 MB**.

### ✅ The Solution (Strict Unicode Layer Locking & Optical Scaling)
* **Step 1:** Auto-detect target vendor (`Apple Color Emoji`, `Samsung One UI Emoji`, `Windows 11 Fluent 3D`) and extract only missing standalone codepoints from higher Unicode layers (`new_18_cps`, e.g., `U+1F6D9`, `U+1FA8B`, `U+1FA8C`, `U+1FA8D`, `U+1FACC`, `U+1FADD`, `U+1FAEB`, `U+1FAF9`, `U+1FAFA`).
* **Step 2:** Extract Skin Tone / ZWJ sequences from Noto 3D `GSUB` **if and only if** the sequence contains at least one codepoint from `new_18_cps`, then apply **Per-Vendor Optical Scale Profiles** so new glyphs match native proportions pixel-for-pixel:
  ```python
  if not any(cp in new_18_cps for cp in seq):
      continue
  ```
* **Result:** Injects only **+19 targeted bitmaps** (`9` standalone + `10` skin-tone/ZWJ variants across `29` GSUB rules), adding less than **+300 KB** while preserving 100% of original vendor artwork.

---

## 2. Unlocking Text-Default Emojis (`VS16` `U+FE0F`) at the `sbix2cbdt` Core

### ⚠️ The Problem
* **Text-Default Emojis** such as ❤️ (`U+2764`), 🕵️ (`U+1F575`), 🏌️ (`U+1F3CC`), 🏋️ (`U+1F3CB`), ✈️ (`U+2708`), 🌫️ (`U+1F32B`), ⚖️ (`U+2696`), and 🏳️ (`U+1F3F3`) turn invisible or monochrome when apps send bare codepoints **without `U+FE0F`**.
* **Root Cause:** In `AppleColorEmoji-HD.ttc`, Apple stores default color bitmaps for these characters under **`.0`** or **`.FE0F`** glyph suffixes (e.g., `u2764.0`, `u1F575.0`, `u2708.0`), while the bare Unicode codepoint in `cmap` points to an empty placeholder glyph.

### ✅ The Root-Level Fix (`sbix2cbdt_universal_pro.py`)
* Inside `convert_morx_to_gsub()`, recognize both `mod in ("FE0F", "0")` suffixes:
  1. Register `Base + U+FE0F -> ColorGlyph` rules in `GSUB`.
  2. Directly map `best_cmap[c0] = gname` to the color glyph (while preserving system UI fallback for directional arrows and line-drawing dashes).
* **Result:** Syncs **1,877 `VS16 Format 14` entries**, ensuring full 3D color rendering even when apps omit `U+FE0F`.
---

## 3. Core Rendering Differences: Windows 11 (DirectWrite) vs. Honor MagicOS (Minikin/Skia)

### 🔍 Architectural Breakdown (99% Unified — 1% Platform-Specific)
* **99% Unified:** The `sbix -> CBDT 109ppem` + `morx -> GSUB` + `GDEF` pipeline works identically across both PC and Mobile.
* **1% Crucial MagicOS Nuance:**
  * On **Windows 11**, DirectWrite/HarfBuzz renders `CBDT` bitmaps for any `Text-Default` codepoint mapped in `cmap`.
  * On **Honor MagicOS (Android Minikin/Skia)**, three classic symbols — **♀ (`U+2640`)**, **♂ (`U+2642`)**, and **⚕ (`U+2695`)** — when sent standalone **without `U+FE0F`**, are forced through the vector `glyf` outline path instead of `CBDT` bitmaps. Overriding them with empty glyphs (`numberOfContours = 0`) produces **invisible blank spaces**.

### ✅ Honor MagicOS Fix (`merge_emoji_into_honor_font_pro.py`)
* Automatically verifies `♀ (0x2640)`, `♂ (0x2642)`, and `⚕ (0x2695)` in `CBDT`: scales and copies their native `glyf` vector outlines (and synthesizes fallback bitmaps when absent) so bare text-presentation calls render crisp outlines while `VS16` (`U+FE0F`) and gendered ZWJ sequences (`🕵️‍♂️`, `🏌️‍♀️`, `🏋️‍♂️`...) trigger full 3D color bitmaps.

---

## 4. Arithmetic & Structural Verification Before Device Testing

Every font table modification is mathematically verified via build metrics and `uharfbuzz` QA before flashing or installing on devices:

| Build / Platform | Bitmaps | GSUB Rules | VS16 Format 14 | Total Glyphs | File Size |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `Apple-3D-20261130-U18.ttf` (Windows 11 + U18) | 4,662 | 9,923 | — | 4,890 | 27.13 MB |
| `Apple-3D-Honor-U18-Final.hwt` (Honor MagicOS) | **4,400** | **9,923** | **1,877** | **18,150 / 65,535** | **28.68 MB** |
| `Fluent-3D-U18.ttf` (Win11 `COLR+CBDT` + U18) | **+19 (U18)** | **+29** | — | **65,180 / 65,535 (`+0`)** | **39.81 MB** |

---

## 5. Zero-GID-Bloat `COLR` Slot Recycling for Dense Hybrid Fonts

### ⚠️ The Problem
* Hybrid Windows 11 fonts (`seguiemj_pc_3d.ttf`, containing both `COLR/CPAL` vectors and `CBDT/CBLC` bitmaps) already sit near the 16-bit OpenType glyph ceiling (**`65,180 / 65,535`** glyphs) due to tens of thousands of internal `COLRv1` sub-component shapes. Naively appending new `CBDT` bitmaps pushes `numGlyphs` toward `65,535`, risking overflow on future Unicode 19.0 / 20.0+ updates.

### ✅ The Solution (`merge_emoji_font_from_noto.py`)
* Build a `protected` glyph set (`cmap` targets, `GSUB` ligature inputs/outputs, `COLR` `BaseGlyph` entries, and existing `CBDT` bitmaps).
* Harvest all unreferenced internal `COLR` sub-component glyph names into `recyclable_slots` and reuse those GIDs for newly injected `CBDT` bitmaps (`alloc_slot()`).
* **Result:** Upgrades `seguiemj_pc_3d.ttf` to **Unicode 18.0+** (`+19` bitmaps, `+29` GSUB rules) with **zero net GID increase (`65,180 / 65,535` unchanged)** while preserving **`58,273` free `CBDT` slots** for centuries of future Unicode standards.

---
## 6. Preventing Top-Edge Clipping (`BearingY` Ascender Clamping) & Multi-Lookup `GSUB` Consolidation

### ⚠️ The Problem
* **Top-Edge Clipping on Windows 11:** Raw `sbix` vertical offsets (`originOffsetY + height`) frequently exceed the `85% ppem` typographic ascender (`~93px` at `109ppem`), causing tall emojis (hats, hair, speech bubbles) to get sliced off by the line above in Notepad and browsers.
* **Fragmented `GSUB` Lookups in Google Noto 3D:** Google Noto Color Emoji splits ZWJ ligatures across secondary lookups (`Lookup 3`), which can be bypassed or miss mid-sequence `VS16` (`U+FE0F`) variants during shaping.

### ✅ The Solution (`sbix2cbdt_universal_pro.py`)
* **Ascender Clamping:** Clamp `SmallGlyphMetrics.BearingY` to `min(oy + h_px, round(s_ppem * 0.85))` so every glyph sits cleanly inside Windows 11 line metrics with zero top-edge clipping.
* **Lookup Consolidation:** Hoist all secondary `LigatureSubst` lookups into the primary `Lookup 0` and generate `VS16`-tolerant variants—achieving **`32/32 HarfBuzz QA PASS`** directly from `Noto-3D-192.ttf`.
---
*This living handbook will continue to expand as new cross-platform font & emoji discoveries are documented.*
