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
### 全品牌表情字体修复、Unicode 18.0+ 光学定制升级与移动端主题打包引擎

**🌐 Language / Ngôn ngữ / 语言 / Язык:**  
[🇺🇸 English](README.md) | [🇻🇳 Tiếng Việt](README.vi.md) | 🇨🇳 **中文 (Chinese)** | [🇷🇺 Русский (Russian)](README.ru.md)

[![Python](https://shields.io)](https://python.org)
[![OpenType](https://shields.io)](https://microsoft.com)
[![Unicode](https://shields.io)](https://unicode.org)
[![HarfBuzz QA](https://shields.io)](#)
[![Platform](https://shields.io)](#)

**适用于 Windows 10/11 与 Android / 荣耀 MagicOS 的全品牌表情字体修复与跨代升级工作台。**  
支持将社区在 GitHub 或互联网上打包分享的 `.ttc`/`.ttf` 专有 `sbix` 表情字体（**Google Noto 3D**、**Apple iOS**、**Samsung OneUI**、**JoyPixels**、**WhatsApp**）转换为标准 `109px` `CBDT/CBLC` 字体，自动修复缺失的动态 ZWJ 组合与全部 **261 面旗帜**，将旧版品牌字体光学定制升级至 **Unicode 17.0 & 18.0+**，并打包生成免 Root `.hwt` 主题。

📘 **深度技术手记：** [🛠️ Engineering Notes：核心技术难点与解决方案](ENGINEERING_NOTES.md)

</div>

---

## 📸 真机实测展示与 HarfBuzz QA 审计证明

<div align="center">

### 🎨 完整 261 面旗帜与 Unicode 1.0 – 18.0+ 全景海报 (`2382×1324 px`, `323/323 单字形位图`)
![Universal Emoji Forge Poster](assets/noto3d_full_poster.png)

</div>

| 🖥️ Windows 11 记事本 (Emoji 1.0 – 18.0+) | 📱 荣耀 MagicOS Vikey 输入法 (免 Root `.hwt`) |
| :---: | :---: |
| ![Windows 11 Showcase](assets/win11_notepad_u18.png) | ![Mobile Vikey Showcase](assets/mobile_vikey_u18.png) |
| *Emoji 12.0 全身牵手情侣与光学定制比例的 U17/U18 表情* | *Vikey 输入法实测渲染，像素级对齐的 Unicode 18.0 表情* |

| 🔬 HarfBuzz QA 审计：Windows 11 (`.ttf`) | 🔬 HarfBuzz QA 审计：荣耀 MagicOS (`.hwt`) |
| :---: | :---: |
| ![QA Windows 11](assets/terminal_qa_win11.png) | ![QA Honor MagicOS](assets/terminal_qa_honor.png) |
| *全部 258 面 ISO 旗帜 + GDEF Mark(3) + 32/32 PASS* | *全部 258 面 ISO 旗帜 + GDEF Mark(3) + 32/32 PASS* |

---

## 🌐 `tuannvbg` 开源表情生态系统三部曲

**Universal Emoji Forge** 是跨平台开源表情字体工具系列中的第三代旗舰之作：

| 代际 | 开源仓库 (Repository) | 核心定位与技术架构 |
| :---: | :--- | :--- |
| **第一代** | **[`tuannvbg/unicode-flags-for-windows`](https://github.com)** | 解决 Windows 10/11 国旗彩色显示难题，提供 **Noto Color Emoji 18.0 (2D 版)** (`70+ ★`)。 |
| **第二代** | **[`tuannvbg/flag-emoji-for-windows-pro`](https://github.com)** | Windows 11 **Fluent 3D `COLRv1` + `CBDT` 纯净混合引擎** (`13.59 MB`)，支持 3,136 个多肤色 ZWJ 序列与 262 面旗帜。 |
| **第三代** | **`tuannvbg/universal-emoji-forge`** *(本仓库)* | 全品牌 `sbix` 修复（**Noto 3D、苹果、三星 OneUI**）、**Unicode 18.0+ 光学定制升级**、移动端 `.hwt` 打包与 HarfBuzz QA 审计。 |

> **🔗 跨仓库联动工作流：** 由于矢量 `COLRv1` 字体（Windows 11 Fluent 3D）需要在 PC 端通过 Skia 光栅化，您可以先通过 **[`flag-emoji-for-windows-pro`](https://github.com)** 导出标准 `CBDT` 字体，再直接导入 **Universal Emoji Forge**（甚至可在手机 Termux 无需 Skia 环境下运行）进行跨代升级或打包免 Root `.hwt` 主题。

---

## ✨ 核心架构突破

1. **全品牌 `sbix` ➔ `109px CBDT/CBLC` 修复引擎（`sbix2cbdt_universal_pro.py`）：**
   * 将苹果专有的 `morx`（AAT）状态机表转译为 **7,300+ 条标准 OpenType `GSUB` 连字规则**，并统一整合 Google Noto 多子表 `GSUB` 查询，彻底消除 `VS16` 序列后的多余空格。
   * 动态合成静态 `sbix` 位图中缺失的组合表情：**34 种 ZWJ 家庭合照**、**Emoji 12.0 及 13.1/14.0 全身牵手情侣**（同肤色与双肤色），以及 **默认黄色与全肤色亲吻/爱心情侣**。
   * 补齐全部 **258 面 ISO 3166-1 旗帜 + 3 面子区域旗帜**（共 **261 面**），自动拉取 10 面稀有地区旗帜（`AC, BV, CP, DG, EA, HM, MF, SJ, TA, UM`）与文本符号（`♀️`、`♂️`、`⚕️`），内置 DoH 抗干扰回退与按品牌/版本隔离的磁盘缓存。
2. **跨品牌 Unicode 18.0+ 光学定制升级器（`merge_emoji_font_from_noto.py`）：**
   * 自动识别目标字体品牌（`Samsung OneUI`、`Apple Color Emoji`、`JoyPixels` 等）与当前 Unicode 表情版本层（`13.0` ➔ `18.0+`）。
   * 应用 **分厂商光学缩放配置（`VENDOR_SCALE_PROFILES`）**（`Samsung OneUI: 99% 主体缩放 / 上移 -3px` vs `Apple Color Emoji: 95% 主体缩放 / 上移 -2px`），配合 `BearingY` 顶部保护（`max_asc = 85% ppem`），确保新增 U17/U18 表情与原厂风格像素级融合且绝不削顶。
3. **荣耀 / 华为 MagicOS `.hwt` 主题打包器（`merge_emoji_into_honor_font_pro.py`）：**
   * 嵌入 `109px` `CBDT/CBLC` 位图，将 `VS16` 同步至 **`cmap` Format 14 (UVS)**，移除方向箭头与破折号（`FALLBACK_CHARS`）以保留清晰的原生系统文本回退，并在 `GDEF` 中将 5 种肤色修饰符（`U+1F3FB..U+1F3FF`）锁定为 **`Mark (class = 3)`**，防止 Android Minikin 分段截断。
4. **自动化 HarfBuzz QA 与 4K 海报渲染器（`forge_studio_pro.py` & `forge_showcase_grid.py`）：**
   * 内置 `uharfbuzz` + `CBDT` 二进制审计引擎，在 `< 0.5 秒` 内完成 **258/258 面 ISO 旗帜**、**`GDEF` 肤色标记类**与 **32 项高危边界用例（Emoji 1.0 – 18.0+）** 验证，并配备 `HarfBuzz + Skia` 4K 网格海报生成器。
---

## 🏗️ 三层系统架构

```text
┌─────────────────────────────────────────────────────────────────────────────┐
│                   forge_studio_pro.py (三层调度与 QA 审计台)                 │
└──────┬───────────────────────────────┬───────────────────────────────┬──────┘
       │ 第一层 (Tier 1)               │ 第二层 (Tier 2)               │ 第三层 (Tier 3)
       ▼                               ▼                               ▼
┌──────────────────────┐      ┌──────────────────────┐      ┌──────────────────────┐
│ sbix2cbdt_universal  │      │ merge_emoji_font_    │      │ merge_emoji_into_    │
│ _pro.py              │      │ from_noto.py         │      │ honor_font_pro.py    │
├──────────────────────┤      ├──────────────────────┤      ├──────────────────────┤
│ • 社区 .ttc/.ttf 源  │      │ • 自动识别品牌/版本  │      │ • 提取荣耀/华为      │
│ • morx -> GSUB 转译  │ ───► │ • U13.0 -> U18.0+    │ ───► │   DroidSansChinese   │
│ • 34 种 ZWJ 家庭     │      │ • Noto 3D 升级源     │      │ • 锁定 GDEF Mark(3)  │
│ • 全身牵手/亲吻情侣  │      │ • 分厂商光学尺寸定制 │      │ • VS16 Format 14 UVS │
│ • 补齐 261 面旗帜    │      │   统一 109px 标准    │      │ • 封装免 Root .hwt   │
└──────────────────────┘      └──────────────────────┘      └──────────────────────┘
           │                             │                             │
           ▼                             ▼                             ▼
  标准 CBDT (109px)            Windows 10/11 U18+            荣耀 / 华为 .hwt
```

---

## 📁 目录结构

```text
universal-emoji-forge/
├── forge_studio_pro.py                  # 三层流水线总控与 HarfBuzz QA 审计台
├── sbix2cbdt_universal_pro.py           # 第一层：全品牌 sbix -> 109px CBDT/CBLC & morx->GSUB 引擎
├── merge_emoji_font_from_noto.py        # 第二层：跨品牌 Unicode 17.0 & 18.0+ 光学定制升级器
├── merge_emoji_into_honor_font_pro.py   # 第三层：荣耀 / 华为 MagicOS .hwt 主题打包器
├── forge_showcase_grid.py               # HarfBuzz + Skia 4K 网格与海报渲染器 (.ttf & .hwt)
├── vendor_symbols/apple/                # 核心离线 iOS 文本符号资源 (2640, 2642, 2695)
├── assets/                              # 真机实测截图、QA 审计证明与 4K 全景海报
├── ENGINEERING_NOTES.md                 # 四语深度工程手记 (EN/VI/ZH/RU)
├── README.md                            # 英文说明文档 (English)
├── README.vi.md                         # 越南语说明文档 (Tiếng Việt)
├── README.zh.md                         # 简体中文说明文档
├── README.ru.md                         # 俄语说明文档 (Русский)
├── LICENSE                              # MIT 开源许可证 + 第三方字体版权声明
└── .gitignore
```

---

## 🚀 快速开始与命令行用法

所有脚本均会自动检测运行环境（**Windows / Linux 电脑** 或 **Android Termux**），并在首次运行时自动安装所需的 Python 依赖库（`fonttools`、`pillow`、`uharfbuzz`、`skia-python`）以及图像无损压缩工具 `pngquant`。

### 1. 交互式向导模式（推荐 — 支持四种语言）
```bash
python forge_studio_pro.py
```

### 2. 完整三层命令行流水线与 QA 质量审计
```bash
# 第一步：将源字体 (.ttc / .ttf) 转换并修复为标准 109px CBDT 字体
python sbix2cbdt_universal_pro.py Noto-3D-192.ttf Noto-3D-Win11-U18.ttf --lang zh

# 第二步：将旧版 Apple / Samsung 字体光学升级至 Unicode 17.0 & 18.0+
python merge_emoji_font_from_noto.py Apple-3D-Base.ttf Noto-3D-Win11-U18.ttf Apple-3D-Win11-U18.ttf --lang zh

# 第三步：打包为荣耀 / 华为 MagicOS 免 Root .hwt 主题包
python merge_emoji_into_honor_font_pro.py template.hwt Noto-3D-Win11-U18.ttf Noto-3D-Honor-U18.hwt --lang zh

# 第四步：运行自动化 HarfBuzz 连字与 CBDT 位图 QA 审计（同时检验 Windows .ttf 与 .hwt）
python forge_studio_pro.py --qa Noto-3D-Win11-U18.ttf --lang zh
python forge_studio_pro.py --qa Noto-3D-Honor-U18.hwt --lang zh

# 第五步：生成 4K PNG 全景展示海报（261 面旗帜 + 高危 ZWJ + U17/U18+）
python forge_showcase_grid.py Noto-3D-Win11-U18.ttf assets/noto3d_full_poster.png --tier poster --lang zh
```

---

## 💻 安装指南

* **Windows 11 / 10：**  
  右键点击生成的 `.ttf` 字体文件（`Noto-3D-Win11-U18.ttf`、`Apple-3D-Win11-U18.ttf` 或 `OneUI-3D-Win11-U18.ttf`）→ 选择 **为所有用户安装 (Install for all users)**（或在注册表 `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts` 中将 `"Segoe UI Emoji (TrueType)"` 指向新字体文件名），然后重启电脑或浏览器即可生效。
* **荣耀 / 华为（MagicOS / EMUI — 无需 Root）：**  
  将生成的 `.hwt` 主题文件（`Noto-3D-Honor-U18.hwt`）复制到手机的 `内部存储/Honor/Themes/`（或 `Huawei/Themes/`）目录，打开系统 **主题** 应用 → **我的** → **主题**，点击 **应用** 即可。

---

## 🙏 致谢与支持工具

本项目的顺利诞生离不开以下优秀的开源库、开发环境、输入法与 AI 助手的支持：

### 1. 核心开源库与相关项目
* **[FontTools](https://github.com)** — 由 **Just van Rossum** 创建，并由 **Behdad Esfahbod** 与 **Google Fonts** 团队维护；用于对 OpenType/TrueType 二进制表（`sbix`、`morx`、`CBDT`、`CBLC`、`GSUB`、`GDEF`、`cmap`）进行底层读写与修改。
* **[HarfBuzz](https://github.io) & [uHarfBuzz](https://github.com)** — 由 **Behdad Esfahbod** 创建；OpenType 文本整形引擎，用于 `morx` 规则探测、自动化 QA 审计与预览渲染。
* **[Skia](https://skia.org) & [skia-python](https://github.com)** — **Google** 开源 2D 图形引擎（Python 绑定由 **Kota Yamaguchi** 开发）；用于生成高分辨率 PNG 网格与全景展示海报。
* **[pngquant](https://pngquant.org)** — 由 **Kornel Lesiński (PorneL)** 开发；高保真 PNG 压缩工具，在保留完整 Alpha 透明通道的同时大幅减小 `CBDT` 表体积。
* **[Pillow (PIL Fork)](https://python-pillow.org)** — 由 **Jeffrey A. Clark (aclark4life)** 与社区维护；用于像素级边界裁剪（`getbbox`）、`LANCZOS` 高精度重采样及 `FASTOCTREE` 量化。
* **[Google Noto Color Emoji](https://github.com)** — 遵循 Apache-2.0 / OFL 开源协议的 Unicode 17.0 & 18.0+ 表情美术资源。
* **[tuannvbg/unicode-flags-for-windows](https://github.com)** 与 **[tuannvbg/flag-emoji-for-windows-pro](https://github.com)** — `tuannvbg` 开源表情生态系统三部曲的前两代先驱项目。

### 2. 开发环境与输入法（PC 与移动端）
* **Windows PC：** **Notepad++**（搭配 `MarkdownViewer++` 插件进行高速代码与文档编辑）与 **UniKey**（标准越南语输入法）。
* **Android 移动端：** **Termux** 与 **Pydroid 3**（手机端终端与原生 Python 运行环境），以及 **Vikey** 与 **Laban Key**（荣耀 MagicOS 真机输入与表情键盘实测支持）。

### 3. AI 助手伙伴
* **Google Gemini**、**xAI Grok**、**OpenAI ChatGPT**、**ByteDance Dola AI** 与 **Microsoft Copilot** — 在分析 OpenType 二进制结构、优化多线程流水线算法以及 Windows 与 Android 跨平台真机测试过程中的得力技术伙伴。
