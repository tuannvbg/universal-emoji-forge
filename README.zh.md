<div align="center">

# 🎨 Universal Emoji Forge
### 全品牌表情字体修复、Unicode 18.0+ 升级与移动端主题打包引擎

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

**阅读其他语言版本：**  
[🇺🇸 English](README.md) | [🇻🇳 Tiếng Việt](README.vi.md) | 🇨🇳 **中文** | [🇷🇺 Русский](README.ru.md)  
🌐 **在线演示网站：** [tuannvbg.github.io/universal-emoji-forge](https://tuannvbg.github.io/universal-emoji-forge) | 📘 **深度技术手册：** [🛠️ 深度技术经验总结](ENGINEERING_NOTES.zh.md)

</div>

---

## 🌟 项目简介

**Universal Emoji Forge** 不仅仅是一个简单的字体转换器——它是一套端到端的 **表情字体修复与跨代升级工作台**。它能够读取社区打包的 `.ttc` / `.ttf` 表情字体（如 **Google Noto 3D**、**Apple iOS**、**Samsung OneUI**、**JoyPixels**、**Twemoji** 或 **WhatsApp**），修复缺失的复合连字与旗帜，利用 **Google Noto 3D** 以 **零 GID 膨胀** 的方式将旧版及高密度混合字体升级至 **Unicode 17.0 与 18.0+**，并打包生成适用于 **Windows 10/11** 与 **荣耀 / 华为 MagicOS (`.hwt`)** 的即装即用主题字体。

---

## 📸 真机实测展示与 HarfBuzz QA 自动化审计证明

<div align="center">

### 🎨 完整 261 面旗帜与 Unicode 1.0 – 18.0+ 总览海报 (`2382×1324 px`, `323/323 单字形位图`)
![Universal Emoji Forge Poster](assets/noto3d_full_poster.png)

| 🖥️ Windows 11 记事本 (Emoji 1.0 – 18.0+) | 📱 荣耀 MagicOS Vikey 输入法 (`.hwt` 免 Root) |
| :---: | :---: |
| ![Windows 11 Showcase](assets/win11_notepad_u18.png) | ![Mobile Vikey Showcase](assets/mobile_vikey_u18.png) |
| *Emoji 12.0 全身牵手情侣与光学定制比例的 U17/U18 表情* | *Vikey 输入法实测渲染，像素级对齐的 Unicode 18.0 表情* |

| 🔬 HarfBuzz QA 审计：Windows 11 (`.ttf`) | 🔬 HarfBuzz QA 审计：荣耀 MagicOS (`.hwt`) |
| :---: | :---: |
| ![QA Windows 11](assets/terminal_qa_win11.png) | ![QA Honor MagicOS](assets/terminal_qa_honor.png) |
| *全部 258 面 ISO 旗帜 + GDEF Mark(3) + 32/32 PASS* | *全部 258 面 ISO 旗帜 + GDEF Mark(3) + 32/32 PASS* |

| 🛡️ 零 GID 膨胀升级：Windows 11 Fluent 3D (`COLR + CBDT`) |
| :---: |
| ![Fluent 3D U18+ Slot Recycling Proof](assets/terminal_fluent_u18_proof.png) |
| *`ttx -l` 与 `Glyph Budget` 审计：通过回收 `19` 个内部 `COLR` 槽位将 `seguiemj_pc_3d.ttf` (`COLR+CBDT`) 升级至 U18.0+（`65,180/65,535` 保持不变，预留 `58,273` 个空闲 CBDT 槽位供 U19.0+ 使用）* |

</div>

---

## ✨ 核心功能亮点

1. **全品牌 `sbix` ➔ `CBDT/CBLC` 修复引擎 (`sbix2cbdt_universal_pro.py`)：**
   * 将苹果专有的 `morx` (AAT) 状态机转译为 **7,300+ 条 OpenType `GSUB` 连字规则**，并将分散的查找表合并至 `Lookup 0` 顶部。
   * 动态合成缺失的运行时复合表情：**34 个 ZWJ 家庭合影**、**Emoji 12.0 与 13.1/14.0 全身牵手情侣**，以及 **默认黄色 + 多肤色亲吻/爱心情侣**。
   * 补齐全部 **258 面 ISO 3166-1 旗帜**（自动获取 10 面冷门地区旗帜与文本默认符号 `♀️`、`♂️`、`⚕️` 并支持离线缓存）。
   * 将 `BearingY` 钳制在排版上升部（`85% ppem`）内以彻底杜绝 Windows 11 顶部裁切，并在 `GDEF` 中锁定肤色修饰符（`U+1F3FB..U+1F3FF`）为 `Mark (class = 3)`。
2. **跨品牌 Unicode 18.0+ 光学升级器 (`merge_emoji_font_from_noto.py`)：**
   * 自动识别目标字体品牌（`Samsung OneUI`、`Apple Color Emoji`、`Windows 11 Fluent 3D` 等）与当前 Unicode 表情版本分层（`13.0` ➔ `18.0+`）。
   * 仅从 **Google Noto 3D** 提取缺失的 Unicode 17.0/18.0+ 字形与 ZWJ 序列，应用 **分厂商光学缩放配置文件** 实现像素级风格融合。
   * **零 GID 膨胀 `COLR` 槽位回收：** 在升级高密度混合 `COLR + CBDT` 字体（如 `65,180 / 65,535` 字形的 Windows 11 `seguiemj_pc_3d.ttf`）时，动态回收未被引用的内部 `COLR` 子组件槽位——**新增 0 个 GID**，同时为 **Unicode 19.0、20.0+** 保留 **58,273 个空闲 `CBDT` 槽位**。
3. **荣耀 / 华为 MagicOS `.hwt` 主题打包器 (`merge_emoji_into_honor_font_pro.py`)：**
   * 将标准化的 `CBDT/CBLC` 位图、`GDEF` 标记类与 `cmap Format 14 (UVS)` 直接嵌入 `.hwt` 主题包的 `DroidSansChinese.ttf` 中，**无需 Root** 即可一键应用。
4. **HarfBuzz 自动化 QA 审计器 (`forge_studio_pro.py`)：**
   * 单命令三层工作台调度器，内置 `uharfbuzz` + `CBDT` 二进制审计器，可在 `< 0.5 秒` 内验证 **258 面 ISO 旗帜**、**`GDEF` 肤色标记**及 **32 个高难度边界用例（Emoji 1.0 – 18.0）**。

---

## 🏗️ 三层系统架构

```text
┌─────────────────────────────────────────────────────────────────────────────┐
│                   forge_studio_pro.py (总控调度与 QA 审计)                  │
└──────┬───────────────────────────────┬───────────────────────────────┬──────┘
       │ 第一层                        │ 第二层                        │ 第三层
       ▼                               ▼                               ▼
┌──────────────────────┐      ┌──────────────────────┐      ┌──────────────────────┐
│ sbix2cbdt_universal  │      │ merge_emoji_font_    │      │ merge_emoji_into_    │
│ _pro.py              │      │ from_noto.py         │      │ honor_font_pro.py    │
├──────────────────────┤      ├──────────────────────┤      ├──────────────────────┤
│ • 社区 .ttc/ttf 源文件│      │ • 自动识别厂商与版本  │      │ • 提取荣耀系统字体   │
│ • morx -> GSUB 转译  │ ───► │ • U13.0 -> U18.0+    │ ───► │   DroidSansChinese   │
│ • 34 个 ZWJ 家庭合成 │      │ • Noto 3D 升级源     │      │ • 锁定 GDEF Mark(3)  │
│ • 全身情侣组合合成   │      │ • 分厂商光学比例定制  │      │ • VS16 Format 14 UVS │
│ • 补齐 258 面 ISO 旗 │      │   + COLR 槽位回收    │      │ • 免 Root .hwt 打包  │
└──────────────────────┘      └──────────────────────┘      └──────────────────────┘
           │                             │                             │
           ▼                             ▼                             ▼
  标准 CBDT (109px)            Windows 10/11 U18+            荣耀 / 华为 .hwt
```
---

## 📁 仓库目录结构

```text
universal-emoji-forge/
├── forge_studio_pro.py                  # 统一三层工作台调度器与 HarfBuzz QA 审计器
├── sbix2cbdt_universal_pro.py           # 第一层：全品牌 sbix -> 109px CBDT/CBLC 与 morx->GSUB 引擎
├── merge_emoji_font_from_noto.py        # 第二层：跨品牌 U17/U18+ 光学升级器与 COLR 槽位回收器
├── merge_emoji_into_honor_font_pro.py   # 第三层：荣耀 / 华为 MagicOS 免 Root .hwt 主题打包器
├── forge_showcase_grid.py               # 自动化 4K 总览海报生成器 (261 面旗帜 + U1.0-U18.0+)
├── index.html                           # GitHub Pages 4 语言交互式演示网站
├── assets/                              # 4K 视觉海报、真机实拍截图与 HarfBuzz QA 审计日志
├── vendor_symbols/                      # 品牌专属符号与 10 面冷门 ISO 旗帜离线缓存库
├── ENGINEERING_NOTES.md                 # 深度技术工程手册 — 英文 (English)
├── ENGINEERING_NOTES.vi.md              # 深度技术工程手册 — 越南语 (Tiếng Việt)
├── ENGINEERING_NOTES.zh.md              # 深度技术工程手册 — 简体中文
├── ENGINEERING_NOTES.ru.md              # 深度技术工程手册 — 俄语 (Русский)
├── README.md                            # 主说明文档 — 英文 (English)
├── README.vi.md                         # 说明文档 — 越南语 (Tiếng Việt)
├── README.zh.md                         # 说明文档 — 简体中文
├── README.ru.md                         # 说明文档 — 俄语 (Русский)
├── LICENSE                              # MIT 开源许可证
└── .gitignore
```

---

## ⚙️ 安装与环境准备

所有脚本均会自动检测运行环境（**Windows/Linux 电脑** 或 **Android Termux**），并在首次运行时自动安装所需的 Python 依赖库（`fonttools`、`pillow`、`uharfbuzz`）以及 `pngquant`。

```bash
git clone https://github.com
cd universal-emoji-forge
```

### 所需输入文件（可在 [Releases](https://github.com/tuannvbg/universal-emoji-forge/releases/tag/v1.0.0-build-sources)) 页面直接下载）
* **源品牌字体 (`.ttc` / `.ttf`)：** 社区打包的 `sbix` 表情字体文件（例如：`Noto-3D-192.ttf`、`AppleColorEmoji-HD.ttc`、`oneui.ttc`）。
* **Unicode 18.0+ 升级源字体（用于第二层）：** Google Noto 3D 的 `109px` `CBDT` 版本（`Noto-3D-Win11-U18.ttf`）。
* **基础 `.hwt` 主题模板（用于第三层）：** 任意包含 `fonts/DroidSansChinese.ttf` 的有效荣耀/华为 `.hwt` 字体主题包（`template.hwt`）。

---

## 🚀 快速开始

### 1. 交互式工作台模式（推荐）
直接无参数运行主程序，即可启动支持 4 种语言（`English`、`Tiếng Việt`、`中文`、`Русский`）的交互式向导：

```bash
python forge_studio_pro.py
```

### 2. 命令行流水线（三层分步执行）

```bash
# 第一步：将社区版 Apple/Samsung .ttc 转换并修复为标准 109px CBDT 字体
python sbix2cbdt_universal_pro.py AppleColorEmoji-HD.ttc Apple-3D-Base.ttf --lang zh

# 第二步：通过分厂商光学比例定制与 COLR 槽位回收升级至 Unicode 17.0 与 18.0+
python merge_emoji_font_from_noto.py Apple-3D-Base.ttf Noto-3D-Win11-U18.ttf Apple-3D-Win11-U18.ttf --lang zh

# 第三步：打包生成免 Root 的荣耀 / 华为 MagicOS .hwt 主题包
python merge_emoji_into_honor_font_pro.py template.hwt Apple-3D-Win11-U18.ttf Apple-3D-Honor-U18.hwt --lang zh

# 第四步：运行自动化 HarfBuzz 排版引擎与 CBDT 位图完整性 QA 审计
python forge_studio_pro.py --qa Apple-3D-Honor-U18.hwt --lang zh
```

---

## 🔬 HarfBuzz 自动化 QA 基准测试

运行 `forge_studio_pro.py --qa <file.ttf|file.hwt>` 可在 `< 0.5 秒` 内验证 **100% 二进制与文本塑形完整性**：
* **`ISO_258_FLAGS`：** 验证全部 **258 面 ISO 3166-1 旗帜**（包括 `AC, BV, CP, DG, EA, HM, MF, SJ, TA, UM`）均解析为单个独立位图字形。
* **`GDEF_Skin_Marks`：** 验证全部 5 个肤色修饰符（`U+1F3FB..U+1F3FF`）均锁定为 `Mark (3)` 类，防止 Android Minikin 引擎拆分序列。
* **32 个高难度边界用例（`Emoji 1.0` ➔ `18.0`）：** 全面校验 `♀️♂️⚕️`、`💑`、`💏`、`👩‍❤️‍👨`、`🛌..🛌🏿`、ZWJ 家庭（`👨‍👩‍👧‍👦`）、`🕵️‍♀️`、`🏊‍♂️`、`🏌🏻..🏌🏿`、全身牵手情侣（`👭🏻`、`👬🏿`、`👩🏽‍🤝‍👨🏻`）、`🤽🏿‍♀️`、`  `、`🧑‍🩰`、`  ` 以及 `  🏿`。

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
* **[FontTools](https://github.com/FontTools)** — 由 **Just van Rossum** 创建，并由 **Behdad Esfahbod** 与 **Google Fonts** 团队维护；用于对 OpenType/TrueType 二进制表（`sbix`、`morx`、`CBDT`、`CBLC`、`GSUB`、`GDEF`、`cmap`）进行底层读写与修改。
* **[HarfBuzz](https://github.io) & [uHarfBuzz](https://github.com/uHarfBuzz)** — 由 **Behdad Esfahbod** 创建；OpenType 文本整形引擎，用于 `morx` 规则探测、自动化 QA 审计与预览渲染。
* **[Skia](https://skia.org) & [skia-python](https://github.com/skia-python)** — **Google** 开源 2D 图形引擎（Python 绑定由 **Kota Yamaguchi** 开发）；用于生成高分辨率 PNG 网格与全景展示海报。
* **[pngquant](https://pngquant.org)** — 由 **Kornel Lesiński (PorneL)** 开发；高保真 PNG 压缩工具，在保留完整 Alpha 透明通道的同时大幅减小 `CBDT` 表体积。
* **[Pillow (PIL Fork)](https://python-pillow.org)** — 由 **Jeffrey A. Clark (aclark4life)** 与社区维护；用于像素级边界裁剪（`getbbox`）、`LANCZOS` 高精度重采样及 `FASTOCTREE` 量化。
* **[Google Noto Color Emoji](https://github.com/googlefonts/noto-emoji)** — 遵循 Apache-2.0 / OFL 开源协议的 Unicode 17.0 & 18.0+ 表情美术资源。
* **[tuannvbg/unicode-flags-for-windows](https://github.com/tuannvbg/unicode-flags-for-windows)** 与 **[tuannvbg/flag-emoji-for-windows-pro](https://github.com/tuannvbg/flag-emoji-for-windows-pro)** — `tuannvbg` 开源表情生态系统三部曲的前两代先驱项目。

### 2. 开发环境与输入法（PC 与移动端）
* **Windows PC：** **Notepad++**（搭配 `MarkdownViewer++` 插件进行高速代码与文档编辑）与 **UniKey**（标准越南语输入法）。
* **Android 移动端：** **Termux** 与 **Pydroid 3**（手机端终端与原生 Python 运行环境），以及 **Vikey** 与 **Laban Key**（荣耀 MagicOS 真机输入与表情键盘实测支持）。

### 3. AI 助手伙伴
* **Google Gemini**、**ByteDance Dola AI**、**Anthropic Claude AI**、**OpenAI ChatGPT**、**xAI Grok** 与 **Microsoft Copilot** — 在分析 OpenType 二进制结构、优化多线程流水线算法、架构评审（启发了零 GID 膨胀 `COLR` 槽位回收核心突破）以及 Windows 与 Android 跨平台真机测试过程中的得力技术伙伴。

---

## 🙌 致谢
* **项目构想、系统架构、真机 QA 实测与视觉参数校准：** `tuannvbg`
* **核心代码实现：** Google Gemini
