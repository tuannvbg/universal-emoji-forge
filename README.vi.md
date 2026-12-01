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
### Nâng cấp Emoji hỗ trợ nhiều hãng như Apple/Google/Samsung/Joypixels Công cụ nâng cấp emoji đến Unicode 18.0+ & Tiện ích tạo chủ đề cho Điện thoại 🚀🔥

**🌐 Language / Ngôn ngữ / 语言 / Язык:**  
[🇺🇸 English](README.md) | 🇻🇳 **Tiếng Việt** | [🇨🇳 中文 (Chinese)](README.zh.md) | [🇷🇺 Русский (Russian)](README.ru.md)

[![Python](https://shields.io)](https://python.org)
[![OpenType](https://shields.io)](https://microsoft.com)
[![Unicode](https://shields.io)](https://unicode.org)
[![HarfBuzz QA](https://shields.io)](#)
[![Platform](https://shields.io)](#)

**Studio Phục Chế & Nâng Cấp Thế Hệ Emoji Đa Hãng Toàn Diện Cho Windows 10/11 & Android / Honor MagicOS.**  
Chuyển đổi các gói font emoji `sbix` `.ttc`/`.ttf` phổ biến do cộng đồng đóng gói (**Google Noto 3D**, **Apple iOS**, **Samsung OneUI**, **JoyPixels**, **WhatsApp**) sang chuẩn `109px` `CBDT/CBLC`, phục hồi các tổ hợp ghép ZWJ bị thiếu cùng trọn bộ **261 lá cờ**, nâng cấp quang học các bộ font cũ lên **Unicode 17.0 & 18.0+**, và đóng gói theme `.hwt` không cần root.

📘 **Nhật ký kỹ thuật chuyên sâu:** [🛠️ Engineering Notes: Thách Thức & Giải Pháp](ENGINEERING_NOTES.vi.md)

</div>

---

## 📸 Hình Ảnh Thực Tế & Kiểm Chứng HarfBuzz QA

<div align="center">

### 🎨 Poster Tổng Phổ 261 Cờ Quốc Gia & Unicode 1.0 – 18.0+ (`2382×1324 px`, `323/323 1-Glyph Bitmaps`)
![Universal Emoji Forge Poster](assets/noto3d_full_poster.png)

</div>

| 🖥️ Notepad Windows 11 (Emoji 1.0 – 18.0+) | 📱 Bàn Phím Vikey Honor MagicOS (`.hwt` Không Root) |
| :---: | :---: |
| ![Windows 11 Showcase](assets/win11_notepad_u18.png) | ![Mobile Vikey Showcase](assets/mobile_vikey_u18.png) |
| *Cặp đôi nắm tay toàn thân Emoji 12.0 & bộ U17/U18 may đo quang học* | *Emoji Unicode 18.0 căn chỉnh chuẩn từng pixel trên bàn phím Vikey* |

| 🔬 Kiểm Định QA: Bản Windows 11 (`.ttf`) | 🔬 Kiểm Định QA: Bản Honor MagicOS (`.hwt`) |
| :---: | :---: |
| ![QA Windows 11](assets/terminal_qa_win11.png) | ![QA Honor MagicOS](assets/terminal_qa_honor.png) |
| *Đủ 258/258 cờ ISO + GDEF Mark(3) + 32/32 PASS* | *Đủ 258/258 cờ ISO + GDEF Mark(3) + 32/32 PASS* |

---

## 🌐 Hệ Sinh Thái Bộ Ba Dự Án Emoji Của `tuannvbg`

**Universal Emoji Forge** là thế hệ thứ 3 hoàn thiện nhất trong chuỗi dự án mã nguồn mở xử lý emoji đa nền tảng:

| Thế hệ | Kho lưu trữ (Repository) | Trọng tâm & Kiến trúc cốt lõi |
| :---: | :--- | :--- |
| **Thế hệ 1** | **[`tuannvbg/unicode-flags-for-windows`](https://github.com)** | Mở khóa hiển thị cờ quốc gia đầy màu sắc trên Windows 10/11 & **Noto Color Emoji 18.0 (Bản 2D)** (`70+ ★`). |
| **Thế hệ 2** | **[`tuannvbg/flag-emoji-for-windows-pro`](https://github.com)** | Động cơ lai **Windows 11 Fluent 3D `COLRv1` + `CBDT`** (`13.59 MB`), 3.136 chuỗi ZWJ đa tông da & 262 cờ. |
| **Thế hệ 3** | **`tuannvbg/universal-emoji-forge`** *(Repo này)* | Phục chế đa hãng `sbix` (**Noto 3D, Apple, Samsung OneUI**), **nâng cấp quang học Unicode 18.0+**, đóng gói `.hwt` & kiểm thử HarfBuzz QA. |

> **🔗 Liên Thông Quy Trình Giữa Các Repo:** Do font vector `COLRv1` (Windows 11 Fluent 3D) cần Skia trên PC để dựng hình, bạn có thể xuất bản `CBDT` từ **[`flag-emoji-for-windows-pro`](https://github.com)** rồi đưa trực tiếp vào **Universal Emoji Forge** (chạy ngay trên điện thoại Android Termux mà không cần Skia!) để nâng cấp phiên bản hoặc đóng gói theme `.hwt`.

---

## ✨ Đột Phá Kiến Trúc Cốt Lõi

1. **Lõi Phục Chế `sbix` ➔ `109px CBDT/CBLC` Đa Hãng (`sbix2cbdt_universal_pro.py`):**
   * Dịch bảng máy trạng thái độc quyền `morx` (AAT) của Apple sang **hơn 7.300 quy tắc ghép `GSUB` chuẩn OpenType** và hợp nhất các subtable `GSUB` của Google Noto để chuỗi `VS16` không bao giờ dư khoảng trắng.
   * Tự động tổng hợp các tổ hợp động bị thiếu ảnh tĩnh: **34 tổ hợp gia đình ZWJ**, **cặp đôi nắm tay toàn thân Emoji 12.0 & 13.1/14.0** (cùng tông da và 2 tông da), và **cặp đôi hôn / trái tim** (đủ cả 5 tông da lẫn màu vàng mặc định).
   * Hoàn thiện trọn bộ **258 lá cờ ISO 3166-1 + 3 cờ tiểu vùng** (`tổng 261 cờ`), tự động tải 10 lá cờ vùng lãnh thổ hiếm (`AC, BV, CP, DG, EA, HM, MF, SJ, TA, UM`) và các biểu tượng văn bản (`♀️`, `♂️`, `⚕️`) với cơ chế vượt chặn DoH và bộ nhớ đệm đĩa phân tách theo hãng/phiên bản.
2. **Bộ Nâng Cấp Quang Học Unicode 18.0+ (`merge_emoji_font_from_noto.py`):**
   * Tự động nhận diện hãng font đích (`Samsung OneUI`, `Apple Color Emoji`, `JoyPixels`...) và mốc phiên bản Unicode Emoji hiện tại (`13.0` ➔ `18.0+`).
   * Áp dụng **Hồ sơ Tỷ lệ Quang học theo từng hãng (`VENDOR_SCALE_PROFILES`)** (`Samsung OneUI: 99% hero / nâng -3px` so với `Apple Color Emoji: 95% hero / nâng -2px`) kết hợp khóa trần `BearingY` (`max_asc = 85% ppem`) giúp emoji U17/U18 mới hòa quyện khít từng pixel với nét vẽ gốc mà không bị cắt đỉnh đầu.
3. **Trình Đóng Gói Theme `.hwt` Cho Honor / Huawei MagicOS (`merge_emoji_into_honor_font_pro.py`):**
   * Nhúng ảnh bitmap `109px` `CBDT/CBLC`, đồng bộ `VS16` vào **`cmap` Format 14 (UVS)**, gỡ bỏ các mũi tên và dấu gạch ngang (`FALLBACK_CHARS`) để giữ nguyên nét chữ hệ thống sắc nét, đồng thời khóa chặt 5 mã tông da (`U+1F3FB..U+1F3FF`) ở lớp **`Mark (class = 3)`** trong `GDEF` nhằm chống lỗi ngắt chuỗi của Android Minikin.
4. **Bộ Giám Định HarfBuzz QA & Xuất Poster 4K (`forge_studio_pro.py` & `forge_showcase_grid.py`):**
   * Tích hợp sẵn trình kiểm định nhị phân `uharfbuzz` + `CBDT` xác minh **258/258 cờ ISO**, **lớp `GDEF` tông da** và **32 tổ hợp trọng yếu dễ lỗi (Emoji 1.0 – 18.0+)** chỉ trong `< 0,5 giây`, đi kèm công cụ xuất ảnh lưới poster 4K bằng `HarfBuzz + Skia`.
---

## 🏗️ Kiến Trúc Studio 3 Tầng

```text
┌─────────────────────────────────────────────────────────────────────────────┐
│                   forge_studio_pro.py (Điều Phối & Kiểm Thử QA)             │
└──────┬───────────────────────────────┬───────────────────────────────┬──────┘
       │ Tầng 1                        │ Tầng 2                        │ Tầng 3
       ▼                               ▼                               ▼
┌──────────────────────┐      ┌──────────────────────┐      ┌──────────────────────┐
│ sbix2cbdt_universal  │      │ merge_emoji_font_    │      │ merge_emoji_into_    │
│ _pro.py              │      │ from_noto.py         │      │ honor_font_pro.py    │
├──────────────────────┤      ├──────────────────────┤      ├──────────────────────┤
│ • Font .ttc/.ttf gốc │      │ • Nhận diện hãng/ver │      │ • Trích xuất font    │
│ • Dịch morx -> GSUB  │ ───► │ • Nâng cấp U13->U18+ │ ───► │   DroidSansChinese   │
│ • 34 Gia đình ZWJ    │      │ • Nguồn Noto 3D      │      │ • Khóa GDEF Mark(3)  │
│ • Cặp đôi toàn thân  │      │ • May đo quang học   │      │ • VS16 Format 14 UVS │
│ • Đủ 261 lá cờ       │      │   từng hãng (109px)  │      │ • Đóng gói .hwt      │
└──────────────────────┘      └──────────────────────┘      └──────────────────────┘
           │                             │                             │
           ▼                             ▼                             ▼
  CBDT Chuẩn (109px)           Windows 10/11 U18+            Honor / Huawei .hwt
```

---

## 📁 Cấu Trúc Thư Mục

```text
universal-emoji-forge/
├── forge_studio_pro.py                  # Trình điều phối 3 tầng & Bộ giám định HarfBuzz QA
├── sbix2cbdt_universal_pro.py           # Tầng 1: Chuyển đổi đa hãng sbix -> 109px CBDT & morx->GSUB
├── merge_emoji_font_from_noto.py        # Tầng 2: Nâng cấp chéo Unicode 17.0 & 18.0+ may đo từng hãng
├── merge_emoji_into_honor_font_pro.py   # Tầng 3: Đóng gói theme .hwt cho Honor / Huawei MagicOS
├── forge_showcase_grid.py               # Trình xuất ảnh lưới & poster 4K bằng HarfBuzz + Skia
├── vendor_symbols/apple/                # Tài nguyên ngoại tuyến biểu tượng iOS gốc (2640, 2642, 2695)
├── assets/                              # Ảnh chụp thiết bị thực tế, bằng chứng QA & Poster 4K
├── ENGINEERING_NOTES.md                 # Nhật ký kỹ thuật chuyên sâu 4 ngôn ngữ (EN/VI/ZH/RU)
├── README.md                            # Tài liệu Tiếng Anh (English)
├── README.vi.md                         # Tài liệu Tiếng Việt
├── README.zh.md                         # Tài liệu Tiếng Trung (中文说明)
├── README.ru.md                         # Tài liệu Tiếng Nga (Русский)
├── LICENSE                              # Giấy phép MIT + Ghi chú bản quyền font bên thứ ba
└── .gitignore
```

---

## 🚀 Hướng Dẫn Sử Dụng Nhanh & CLI

Tất cả các kịch bản đều tự động nhận diện nền tảng (**PC Windows/Linux** hoặc **Android Termux**) và tự động cài đặt các thư viện Python cần thiết (`fonttools`, `pillow`, `uharfbuzz`, `skia-python`) cùng công cụ nén ảnh `pngquant` ngay trong lần chạy đầu tiên.

### 1. Chế Độ Studio Tương Tác (Khuyên Dùng — Hỗ Trợ 4 Ngôn Ngữ)
```bash
python forge_studio_pro.py
```

### 2. Dây Chuyền Dòng Lệnh 3 Tầng & Kiểm Định QA
```bash
# Bước 1: Chuyển đổi & phục chế font nguồn (.ttc / .ttf) sang chuẩn 109px CBDT
python sbix2cbdt_universal_pro.py Noto-3D-192.ttf Noto-3D-Win11-U18.ttf --lang vi

# Bước 2: Nâng cấp font Apple / Samsung cũ lên Unicode 17.0 & 18.0+
python merge_emoji_font_from_noto.py Apple-3D-Base.ttf Noto-3D-Win11-U18.ttf Apple-3D-Win11-U18.ttf --lang vi

# Bước 3: Đóng gói thành theme .hwt không cần root cho Honor / Huawei MagicOS
python merge_emoji_into_honor_font_pro.py template.hwt Noto-3D-Win11-U18.ttf Noto-3D-Honor-U18.hwt --lang vi

# Bước 4: Chạy kiểm định tự động HarfBuzz shaping & bitmap CBDT (cả bản Windows .ttf lẫn .hwt)
python forge_studio_pro.py --qa Noto-3D-Win11-U18.ttf --lang vi
python forge_studio_pro.py --qa Noto-3D-Honor-U18.hwt --lang vi

# Bước 5: Xuất ảnh Poster 4K PNG (261 Cờ + Tổ hợp ZWJ khó + U17/U18+)
python forge_showcase_grid.py Noto-3D-Win11-U18.ttf assets/noto3d_full_poster.png --tier poster --lang vi
```

---

## 💻 Hướng Dẫn Cài Đặt

* **Windows 11 / 10:**  
  Nhấp chuột phải vào tệp `.ttf` thành phẩm (`Noto-3D-Win11-U18.ttf`, `Apple-3D-Win11-U18.ttf`, hoặc `OneUI-3D-Win11-U18.ttf`) → chọn **Install for all users** (hoặc trỏ khóa `"Segoe UI Emoji (TrueType)"` trong Registry `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts` tới tên tệp font mới) rồi khởi động lại máy hoặc trình duyệt.
* **Honor / Huawei (MagicOS / EMUI — Không Cần Root):**  
  Chép tệp `.hwt` thành phẩm (`Noto-3D-Honor-U18.hwt`) vào thư mục `Bộ nhớ trong/Honor/Themes/` (hoặc `Huawei/Themes/`), mở ứng dụng **Chủ đề (Themes)** → **Của tôi (Me)** → **Chủ đề (Themes)** và nhấn **Áp dụng (Apply)**.

---

## 🙏 Ghi Nhận & Công Cụ Hỗ Trợ

Dự án này được hoàn thiện nhờ sự đóng góp to lớn của các thư viện mã nguồn mở, môi trường phát triển, bộ gõ và các trợ lý AI dưới đây:

### 1. Thư Viện Lõi & Dự Án Mã Nguồn Mở
* **[FontTools](https://github.com)** — Sáng lập bởi **Just van Rossum** và duy trì bởi **Behdad Esfahbod** cùng đội ngũ **Google Fonts**; dùng để thao tác nhị phân các bảng OpenType/TrueType (`sbix`, `morx`, `CBDT`, `CBLC`, `GSUB`, `GDEF`, `cmap`).
* **[HarfBuzz](https://github.io) & [uHarfBuzz](https://github.com)** — Sáng lập bởi **Behdad Esfahbod**; bộ dựng chữ OpenType dùng để dò quy tắc `morx`, kiểm định QA tự động và xuất ảnh lưới showcase.
* **[Skia](https://skia.org) & [skia-python](https://github.com)** — Bộ đồ họa 2D của **Google** (bản Python bởi **Kota Yamaguchi**); dùng để kết xuất ảnh lưới và poster PNG độ phân giải cao.
* **[pngquant](https://pngquant.org)** — Sáng lập bởi **Kornel Lesiński (PorneL)**; trình nén PNG giúp giảm mạnh dung lượng bảng `CBDT` mà vẫn giữ độ trong suốt alpha sắc nét.
* **[Pillow (PIL Fork)](https://python-pillow.org)** — Duy trì bởi **Jeffrey A. Clark (aclark4life)** & cộng đồng; dùng để cắt viền chính xác từng pixel (`getbbox`), co giãn `LANCZOS` và nén màu `FASTOCTREE`.
* **[Google Noto Color Emoji](https://github.com)** — Bộ tài nguyên đồ họa Unicode 17.0 & 18.0+ mã nguồn mở theo giấy phép Apache-2.0 / OFL.
* **[tuannvbg/unicode-flags-for-windows](https://github.com)** & **[tuannvbg/flag-emoji-for-windows-pro](https://github.com)** — Các dự án tiền nhiệm trong hệ sinh thái bộ ba xử lý emoji của `tuannvbg`.

### 2. Môi Trường Phát Triển & Bộ Gõ (PC & Di Động)
* **Windows PC:** **Notepad++** (cùng plugin `MarkdownViewer++` & soạn thảo mã tốc độ cao) và **UniKey** (bộ gõ tiếng Việt tiêu chuẩn).
* **Android Di Động:** **Termux** & **Pydroid 3** (terminal và môi trường chạy Python trực tiếp trên điện thoại), cùng **Vikey** & **Laban Key** (hỗ trợ nhập liệu và kiểm thử bàn phím emoji trên Honor MagicOS).

### 3. Các Trợ Lý AI
* **Google Gemini**, **xAI Grok**, **OpenAI ChatGPT**, **ByteDance Dola AI** và **Microsoft Copilot** — những người bạn đồng hành đắc lực trong việc phân tích cấu trúc nhị phân OpenType, tối ưu thuật toán đa luồng và kiểm thử chéo thực tế trên Windows và Android.
