# 🛠️ 深度技术经验总结：Unicode 18.0+ 混合架构与跨平台表情字体工程

> 🌍 **语言：** [🇺🇸 English](ENGINEERING_NOTES.md) | [🇻🇳 Tiếng Việt](ENGINEERING_NOTES.vi.md) | [🇨🇳 中文](ENGINEERING_NOTES.zh.md) | [🇷🇺 Русский](ENGINEERING_NOTES.ru.md)

> **实战工程手册**：完整记录将 `sbix` 字体转换为 Windows `CBDT/CBLC`、精准外科手术式合并 **Apple Color Emoji / Samsung OneUI / Windows 11 Fluent 3D + Google Noto 3D（Unicode 18.0+）**、回收内部 `COLR` 字形槽位，以及解决 **Windows 11/10** 与 **荣耀 MagicOS / EMUI** 跨平台渲染差异的真实工程经验。

---

## 📌 目录
1. [将 Noto 3D 中的 Unicode 18.0 合并至品牌字体的“精准外科手术”原则](#1-将-noto-3d-中的-unicode-180-合并至品牌字体的精准外科手术原则)
2. [在 `sbix2cbdt` 核心层解锁文本默认表情（`VS16` `U+FE0F`）](#2-在-sbix2cbdt-核心层解锁文本默认表情vs16-ufe0f)
3. [核心渲染机制差异：Windows 11 (DirectWrite) vs. 荣耀 MagicOS (Minikin/Skia)](#3-核心渲染机制差异windows-11-directwrite-vs-荣耀-magicos-minikinskia)
4. [真机实测前的数学与二进制结构验证](#4-真机实测前的数学与二进制结构验证)
5. [面向高密度混合字体的零 GID 膨胀 `COLR` 槽位回收机制](#5-面向高密度混合字体的零-gid-膨胀-colr-槽位回收机制)
6. [防止顶部裁切（`BearingY` 上升部钳制）与多查找表 `GSUB` 合并](#6-防止顶部裁切bearingy-上升部钳制与多查找表-gsub-合并)

---

## 1. 将 Noto 3D 中的 Unicode 18.0 合并至品牌字体的“精准外科手术”原则

### ⚠️ 遇到的问题
* 若采用简单的序列比对扫描 **Noto Color Emoji 3D** 与 **Apple Color Emoji** 的全部 `GSUB` 规则（包括 `LookupType 4` 与 `Extension LookupType 7`），由于 `U+FE0F` 位置差异、`.L`/`.R` 半身情侣拼接命名规则或 `U+27A1` 方向后缀不同，算法会将 **1,800 多条旧版序列**误判为新增表情。
* **后果：** 超过 1,700 张 Noto 3D 位图覆盖了苹果原生美术资源，导致文件体积暴增 **+11.54 MB**。

### ✅ 解决方案（严格锁定 Unicode 分层与分厂商光学缩放）
* **第一步：** 自动识别目标品牌（`Apple Color Emoji`、`Samsung One UI Emoji`、`Windows 11 Fluent 3D`），仅提取高版本 Unicode 分层中缺失的独立码点（`new_18_cps`，例如 `U+1F6D9`、`U+1FA8B`、`U+1FA8C`、`U+1FA8D`、`U+1FACC`、`U+1FADD`、`U+1FAEB`、`U+1FAF9`、`U+1FAFA`）。
* **第二步：** **当且仅当** Noto 3D `GSUB` 中的肤色/ZWJ 序列包含至少一个来自 `new_18_cps` 的码点时才予以提取，随后应用 **分厂商光学缩放配置文件**，使新增表情与原生风格实现像素级融合：
  ```python
  if not any(cp in new_18_cps for cp in seq):
      continue
  ```
* **结果：** 仅精准注入 **+19 张目标位图**（`9` 个基础表情 + 涵盖 `29` 条 GSUB 规则的 `10` 个肤色/ZWJ 变体），体积增量不足 **+300 KB**，100% 保留原厂美术风格。

---

## 2. 在 `sbix2cbdt` 核心层解锁文本默认表情（`VS16` `U+FE0F`）

### ⚠️ 遇到的问题
* 诸如 ❤️ (`U+2764`)、🕵️ (`U+1F575`)、🏌️ (`U+1F3CC`)、🏋️ (`U+1F3CB`)、✈️ (`U+2708`)、🌫️ (`U+1F32B`)、⚖️ (`U+2696`) 和 🏳️ (`U+1F3F3`) 等 **文本默认表情（Text-Default Emojis）**，当应用发送**不带 `U+FE0F`** 的裸码点时会变成隐形空白或单色符号。
* **根本原因：** 在 `AppleColorEmoji-HD.ttc` 中，苹果将这些字符的默认彩色位图保存在 **`.0`** 或 **`.FE0F`** 后缀字形下（如 `u2764.0`、`u1F575.0`、`u2708.0`），而 `cmap` 中的裸 Unicode 码点却指向空白占位字形。

### ✅ 底层根治方案（`sbix2cbdt_universal_pro.py`）
* 在 `convert_morx_to_gsub()` 中同时识别 `mod in ("FE0F", "0")` 两种后缀：
  1. 在 `GSUB` 中注册 `Base + U+FE0F -> ColorGlyph` 规则。
  2. 直接将 `best_cmap[c0] = gname` 映射至彩色字形（同时为方向箭头和文本破折号保留系统字体回退）。
* **结果：** 同步 **1,877 条 `VS16 Format 14` 变体选择符映射**，即便应用省略 `U+FE0F` 也能稳定渲染完整 3D 彩色效果。

---

## 3. 核心渲染机制差异：Windows 11 (DirectWrite) vs. 荣耀 MagicOS (Minikin/Skia)

### 🔍 架构对比（99% 统一 — 1% 平台差异）
* **99% 统一：** `sbix -> CBDT 109ppem` + `morx -> GSUB` + `GDEF` 流水线在 PC 端与移动端完全一致。
* **1% 关键的 MagicOS 特性：**
  * 在 **Windows 11** 上，DirectWrite/HarfBuzz 会为 `cmap` 中映射的任何 `Text-Default` 码点直接渲染 `CBDT` 位图。
  * 在 **荣耀 MagicOS（Android Minikin/Skia）** 上，三个经典符号——**♀ (`U+2640`)**、**♂ (`U+2642`)** 和 **⚕ (`U+2695`)**——在独立出现且**不带 `U+FE0F`** 时会被强制走 `glyf` 矢量轮廓路径而非 `CBDT` 位图。若将其覆盖为空字形（`numberOfContours = 0`），屏幕上就会显示为**隐形空白**。

### ✅ 荣耀 MagicOS 修复方案（`merge_emoji_into_honor_font_pro.py`）
* 自动校验 `CBDT` 中的 `♀ (0x2640)`、`♂ (0x2642)` 和 `⚕ (0x2695)`：缩放并复制其原生 `glyf` 矢量轮廓（缺失时自动合成备用位图），确保单独调用文本样式时呈现清晰矢量线条，而搭配 `VS16`（`U+FE0F`）或性别 ZWJ 序列（`🕵️‍♂️`、`🏌️‍♀️`、`🏋️‍♂️`...）时触发完整 3D 彩色位图。

---

## 4. 真机实测前的数学与二进制结构验证

每次字体表修改在刷入或安装到设备前，均经过构建指标与 `uharfbuzz` QA 的严格数学验证：

| 构建版本 / 目标平台 | 位图数量 | GSUB 规则 | VS16 Format 14 | 总字形数 | 文件大小 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `Apple-3D-20261130-U18.ttf` (Windows 11 + U18) | 4,662 | 9,923 | — | 4,890 | 27.13 MB |
| `Apple-3D-Honor-U18-Final.hwt` (荣耀 MagicOS) | **4,400** | **9,923** | **1,877** | **18,150 / 65,535** | **28.68 MB** |
| `Fluent-3D-U18.ttf` (Win11 `COLR+CBDT` + U18) | **+19 (U18)** | **+29** | — | **65,180 / 65,535 (`+0`)** | **39.81 MB** |

---

## 5. 面向高密度混合字体的零 GID 膨胀 `COLR` 槽位回收机制

### ⚠️ 遇到的问题
* Windows 11 混合字体（`seguiemj_pc_3d.ttf`，同时包含 `COLR/CPAL` 矢量与 `CBDT/CBLC` 位图）由于内含数万个 `COLRv1` 内部子组件形状，其字形总数已逼近 OpenType 16 位上限（**`65,180 / 65,535`**）。若按常规方式在末尾追加新 `CBDT` 位图，将导致 `numGlyphs` 撞上 `65,535` 天花板，使未来 Unicode 19.0 / 20.0+ 升级面临溢出风险。

### ✅ 解决方案（`merge_emoji_font_from_noto.py`）
* 构建受保护字形集合 `protected`（涵盖 `cmap` 映射目标、`GSUB` 连字输入输出、`COLR` `BaseGlyph` 条目以及现有 `CBDT` 位图）。
* 回收所有未被直接引用的内部 `COLR` 子组件字形槽位至 `recyclable_slots`，并将这些 GID 复用于新注入的 `CBDT` 位图（`alloc_slot()`）。
* **结果：** 直接将 `seguiemj_pc_3d.ttf` 升级至 **Unicode 18.0+**（`+19` 位图、`+29` 条 GSUB 规则），实现 **净增 GID 为零（严格保持 `65,180 / 65,535` 不变）**，同时为未来数百年的 Unicode 标准保留 **`58,273` 个空闲 `CBDT` 槽位**。

---

## 6. 防止顶部裁切（`BearingY` 上升部钳制）与多查找表 `GSUB` 合并

### ⚠️ 遇到的问题
* **Windows 11 顶部裁切：** 原始 `sbix` 的垂直偏移量（`originOffsetY + height`）经常超过 `85% ppem` 的排版上升部基准（`109ppem` 下约为 `93px`），导致帽子、头发、对话框等较高表情的顶部在记事本和浏览器中被上一行文字裁切。
* **Google Noto 3D 的 `GSUB` 查找表分散：** Google Noto Color Emoji 将部分 ZWJ 连字拆分在次级查找表（如 `Lookup 3`）中，在排版引擎处理或序列中间/末尾附带 `VS16`（`U+FE0F`）时容易被跳过。

### ✅ 解决方案（`sbix2cbdt_universal_pro.py`）
* **上升部钳制：** 将 `SmallGlyphMetrics.BearingY` 钳制在 `min(oy + h_px, round(s_ppem * 0.85))` 以内，确保每个字形都完整落在 Windows 11 行高度量范围内，彻底杜绝顶部裁切。
* **查找表合并：** 将所有次级 `LigatureSubst` 查找表规则提升合并至主表 `Lookup 0` 顶部，并生成兼容 `VS16` 的变体规则——使直接从 `Noto-3D-192.ttf` 构建的字体即刻通过 **`32/32 HarfBuzz QA PASS`**。

---

*本实战工程手册将随着跨平台字体与表情技术的持续探索不断更新完善。*
