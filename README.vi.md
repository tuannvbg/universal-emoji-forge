<div align="center">

# 🎨 Universal Emoji Forge
### Studio Phục Chế Emoji Đa Hãng, Nâng Cấp Unicode 18.0+ & Đóng Gói Theme Di Động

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

**Đọc tài liệu bằng ngôn ngữ khác:**  
[🇺🇸 English](README.md) | 🇻🇳 **Tiếng Việt** | [🇨🇳 中文 (China)](README.zh.md) | [🇷🇺 Русский (Russia)](README.ru.md)  
🌐 **Trang chủ:** [tuannvbg.github.io/universal-emoji-forge](https://tuannvbg.github.io/universal-emoji-forg) | 📘 **Sổ Tay Kỹ Thuật:** [🛠️ Bài Học Kỹ Thuật Chuyên Sâu](ENGINEERING_NOTES.vi.md)

</div>

---

## 🌟 Tổng Quan

**Universal Emoji Forge** không chỉ là một công cụ chuyển đổi định dạng font thông thường — đây là **Studio Phục Chế & Nâng Cấp Thế Hệ Emoji Toàn Diện**. Công cụ tiếp nhận các gói font `.ttc` / `.ttf` do cộng đồng chia sẻ (như **Google Noto 3D**, **Apple iOS**, **Samsung OneUI**, **JoyPixels**, **Twemoji** hoặc **WhatsApp**), khôi phục các tổ hợp ghép và quốc kỳ còn thiếu, nâng cấp các bản cũ lẫn font lai lên chuẩn **Unicode 17.0 & 18.0+** từ **Google Noto 3D** mà **không làm tăng GID**, đồng thời đóng gói hoàn chỉnh cho **Windows 10/11** và **Honor / Huawei MagicOS (`.hwt`)**.

---

## 📸 Hình Ảnh Thực Tế & Kiểm Chứng Tự Động HarfBuzz QA

<div align="center">

### 🎨 Poster Tổng Phổ 261 Lá Cờ & Unicode 1.0 – 18.0+ (`2382×1324 px`, `323/323 1-Glyph Bitmaps`)
![Universal Emoji Forge Poster](assets/noto3d_full_poster.png)

| 🖥️ Notepad Windows 11 (Emoji 1.0 – 18.0+) | 📱 Bàn Phím Vikey Honor MagicOS (`.hwt` Không Root) |
| :---: | :---: |
| ![Windows 11 Showcase](assets/win11_notepad_u18.png) | ![Mobile Vikey Showcase](assets/mobile_vikey_u18.png) |
| *Cặp đôi nắm tay toàn thân Emoji 12.0 & bộ U17/U18 may đo quang học* | *Emoji Unicode 18.0 căn chỉnh chuẩn từng pixel trên bàn phím Vikey* |

| 🔬 Kiểm Định QA: Windows 11 (`.ttf`) | 🔬 Kiểm Định QA: Honor MagicOS (`.hwt`) |
| :---: | :---: |
| ![QA Windows 11](assets/terminal_qa_win11.png) | ![QA Honor MagicOS](assets/terminal_qa_honor.png) |
| *Đủ 258/258 cờ ISO + GDEF Mark(3) + 32/32 PASS* | *Đủ 258/258 cờ ISO + GDEF Mark(3) + 32/32 PASS* |

| 🛡️ Nâng Cấp Không Tăng GID: Windows 11 Fluent 3D (`COLR + CBDT`) |
| :---: |
| ![Fluent 3D U18+ Slot Recycling Proof](assets/terminal_fluent_u18_proof.png) |
| *Kiểm định `ttx -l` & `Glyph Budget`: Nâng cấp `seguiemj_pc_3d.ttf` (`COLR+CBDT`) lên U18.0+ bằng cách tái chế `19` slot `COLR` nội bộ (`65.180/65.535` giữ nguyên, dư `58.273` slot CBDT cho U19.0+)* |

</div>

---

## ✨ Tính Năng Nổi Bật

1. **Động Cơ Phục Chế Đa Hãng `sbix` ➔ `CBDT/CBLC` (`sbix2cbdt_universal_pro.py`):**
   * Dịch máy trạng thái độc quyền `morx` (AAT) của Apple sang **hơn 7.300 quy tắc OpenType `GSUB`** và hợp nhất các bảng phụ về đầu `Lookup 0`.
   * Tự động tổng hợp các tổ hợp động còn thiếu: **34 chân dung gia đình ZWJ**, **cặp đôi nắm tay toàn thân Emoji 12.0 & 13.1/14.0**, và **cặp đôi hôn/trái tim màu vàng mặc định + đa tông da**.
   * Hoàn thiện đủ **258 quốc kỳ ISO 3166-1** (tự động tải 10 cờ vùng lãnh thổ hiếm và 3 ký tự dạng văn bản `♀️`, `♂️`, `⚕️` kèm bộ nhớ đệm ngoại tuyến).
   * Khóa trần `BearingY` theo đường `ascender` (`85% ppem`) chống cụt đỉnh đầu trên Windows 11 và khóa 5 tông da (`U+1F3FB..U+1F3FF`) ở lớp `Mark (class = 3)` trong `GDEF`.
2. **Trình Nâng Cấp Quang Học Đa Hãng Unicode 18.0+ (`merge_emoji_font_from_noto.py`):**
   * Tự nhận diện hãng font đích (`Samsung OneUI`, `Apple Color Emoji`, `Windows 11 Fluent 3D`...) và tầng phiên bản Unicode hiện tại (`13.0` ➔ `18.0+`).
   * Chỉ trích xuất các emoji và chuỗi ZWJ còn thiếu của Unicode 17.0/18.0+ từ **Google Noto 3D**, áp dụng **Hồ Sơ Tỷ Lệ Quang Học Theo Từng Hãng** để hòa quyện khít từng pixel với đồ họa nguyên bản.
   * **Tái Chế Slot `COLR` Không Tăng GID:** Khi nâng cấp các gói font lai dày đặc `COLR + CBDT` (như Windows 11 `seguiemj_pc_3d.ttf` ở mức `65.180 / 65.535` glyph), công cụ tự động tái sử dụng các mảnh ghép `COLR` nội bộ không tham chiếu — **thêm 0 GID mới** và giữ trống tới **58.273 slot `CBDT`** cho **Unicode 19.0, 20.0+**.
3. **Trình Đóng Gói Theme `.hwt` Cho Honor / Huawei MagicOS (`merge_emoji_into_honor_font_pro.py`):**
   * Nhúng trực tiếp ảnh bitmap `CBDT/CBLC`, lớp `GDEF` và bảng `cmap Format 14 (UVS)` vào `DroidSansChinese.ttf` bên trong gói theme `.hwt` — cài đặt ngay lập tức **không cần root**.
4. **Bộ Giám Định Tự Động HarfBuzz QA (`forge_studio_pro.py`):**
   * Trình điều phối 3 tầng tích hợp bộ kiểm thử nhị phân `uharfbuzz` + `CBDT`, rà soát toàn bộ **258 cờ ISO**, **lớp dấu `GDEF`** và **32 tổ hợp khó nhất (Emoji 1.0 – 18.0)** chỉ trong `< 0,5 giây`.

---

## 🏗️ Kiến Trúc Hệ Thống 3 Tầng

```text
┌─────────────────────────────────────────────────────────────────────────────┐
│                   forge_studio_pro.py (Điều Phối & QA)                      │
└──────┬───────────────────────────────┬───────────────────────────────┬──────┘
       │ Tầng 1                        │ Tầng 2                        │ Tầng 3
       ▼                               ▼                               ▼
┌──────────────────────┐      ┌──────────────────────┐      ┌──────────────────────┐
│ sbix2cbdt_universal  │      │ merge_emoji_font_    │      │ merge_emoji_into_    │
│ _pro.py              │      │ from_noto.py         │      │ honor_font_pro.py    │
├──────────────────────┤      ├──────────────────────┤      ├──────────────────────┤
│ • Font .ttc/ttf gốc  │      │ • Tự nhận diện hãng  │      │ • Trích xuất font    │
│ • Dịch morx -> GSUB  │ ───► │ • U13.0 -> U18.0+    │ ───► │   DroidSansChinese   │
│ • 34 gia đình ZWJ    │      │ • Nguồn Noto 3D      │      │ • Khóa GDEF Mark(3)  │
│ • Cặp đôi toàn thân  │      │ • May đo quang học   │      │ • VS16 Format 14 UVS │
│ • Đủ 258 lá cờ ISO   │      │   + Tái chế slot COLR│      │ • Đóng gói .hwt      │
└──────────────────────┘      └──────────────────────┘      └──────────────────────┘
           │                             │                             │
           ▼                             ▼                             ▼
  CBDT Chuẩn (109px)           Windows 10/11 U18+            Honor / Huawei .hwt
```

---

## 📁 Cấu Trúc Kho Lưu Trữ

```text
universal-emoji-forge/
├── forge_studio_pro.py                  # Trình điều phối 3 tầng & Giám định viên HarfBuzz QA
├── sbix2cbdt_universal_pro.py           # Tầng 1: Bộ chuyển đổi sbix -> 109px CBDT/CBLC & morx->GSUB
├── merge_emoji_font_from_noto.py        # Tầng 2: Nâng cấp quang học U17/U18+ & Tái chế slot COLR
├── merge_emoji_into_honor_font_pro.py   # Tầng 3: Đóng gói theme .hwt không cần root cho Honor / Huawei
├── forge_showcase_grid.py               # Trình xuất Poster 4K tổng phổ 261 cờ + U1.0-U18.0+
├── index.html                           # Trang web trình diễn tương tác 4 ngôn ngữ (GitHub Pages)
├── assets/                              # Poster 4K, ảnh chụp thiết bị thực & kết quả HarfBuzz QA
├── vendor_symbols/                      # Kho lưu trữ ngoại tuyến biểu tượng hãng & 10 cờ ISO hiếm
├── ENGINEERING_NOTES.md                 # Sổ tay kỹ thuật chuyên sâu — Tiếng Anh
├── ENGINEERING_NOTES.vi.md              # Sổ tay kỹ thuật chuyên sâu — Tiếng Việt
├── ENGINEERING_NOTES.zh.md              # Sổ tay kỹ thuật chuyên sâu — Tiếng Trung (中文)
├── ENGINEERING_NOTES.ru.md              # Sổ tay kỹ thuật chuyên sâu — Tiếng Nga (Русский)
├── README.md                            # Tài liệu chính — Tiếng Anh
├── README.vi.md                         # Tài liệu — Tiếng Việt
├── README.zh.md                         # Tài liệu — Tiếng Trung (中文说明)
├── README.ru.md                         # Tài liệu — Tiếng Nga (Русский)
├── LICENSE                              # Giấy phép mã nguồn mở MIT
└── .gitignore
```

---

## ⚙️ Cài Đặt & Chuẩn Bị Tệp Nguồn

Tất cả các tập lệnh đều tự động nhận diện môi trường (**PC Windows/Linux** hoặc **Android Termux**) và tự cài đặt các thư viện cần thiết (`fonttools`, `pillow`, `uharfbuzz`) cùng `pngquant` ngay lần chạy đầu tiên.

```bash
git clone https://github.com
cd universal-emoji-forge
```

### Các Tệp Đầu Vào Cần Thiết (Tải sẵn tại mục [Releases](https://github.com/tuannvbg/universal-emoji-forge/releases/tag/v1.0.0-build-sources))
* **Font gốc của hãng (`.ttc` / `.ttf`):** Các gói font emoji `sbix` do cộng đồng đóng gói (ví dụ: `Noto-3D-192.ttf`, `AppleColorEmoji-HD.ttc`, `oneui.ttc`).
* **Font nguồn Unicode 18.0+ (cho Tầng 2):** Bản `CBDT` cỡ `109px` của Google Noto 3D (`Noto-3D-Win11-U18.ttf`).
* **Theme mẫu `.hwt` (cho Tầng 3):** Bất kỳ gói theme font `.hwt` hợp lệ nào của Honor/Huawei có chứa `fonts/DroidSansChinese.ttf` (`template.hwt`).

---

## 🚀 Hướng Dẫn Sử Dụng Nhanh

### 1. Chế Độ Studio Tương Tác (Khuyên Dùng)
Chạy lệnh không tham số để mở trình hướng dẫn tương tác 4 ngôn ngữ (`English`, `Tiếng Việt`, `中文`, `Русский`):

```bash
python forge_studio_pro.py
```

### 2. Chạy Dây Chuyền Dòng Lệnh (CLI 3 Tầng)

```bash
# Bước 1: Chuyển đổi & phục chế gói .ttc của Apple/Samsung sang chuẩn 109px CBDT
python sbix2cbdt_universal_pro.py AppleColorEmoji-HD.ttc Apple-3D-Base.ttf --lang vi

# Bước 2: Nâng cấp lên Unicode 17.0 & 18.0+ với may đo quang học & tái chế slot COLR
python merge_emoji_font_from_noto.py Apple-3D-Base.ttf Noto-3D-Win11-U18.ttf Apple-3D-Win11-U18.ttf --lang vi

# Bước 3: Đóng gói thành theme .hwt không cần root cho Honor / Huawei MagicOS
python merge_emoji_into_honor_font_pro.py template.hwt Apple-3D-Win11-U18.ttf Apple-3D-Honor-U18.hwt --lang vi

# Bước 4: Chạy kiểm định tự động HarfBuzz shaping & bitmap CBDT
python forge_studio_pro.py --qa Apple-3D-Honor-U18.hwt --lang vi
```

---

## 🔬 Tiêu Chuẩn Kiểm Định Tự Động HarfBuzz QA

Lệnh `forge_studio_pro.py --qa <file.ttf|file.hwt>` kiểm chứng **100% tính toàn vẹn nhị phân và định hình chữ** trong `< 0,5 giây`:
* **`ISO_258_FLAGS`:** Xác nhận toàn bộ **258 quốc kỳ ISO 3166-1** (bao gồm `AC, BV, CP, DG, EA, HM, MF, SJ, TA, UM`) hiển thị đúng 1 ảnh bitmap duy nhất.
* **`GDEF_Skin_Marks`:** Xác nhận cả 5 tông da (`U+1F3FB..U+1F3FF`) được khóa ở lớp `Mark (3)` để ngăn lỗi tách cụm ký tự trên Android Minikin.
* **32 Tổ Hợp Khó Nhất (`Emoji 1.0` ➔ `18.0`):** Kiểm tra `♀️♂️⚕️`, `💑`, `💏`, `👩‍❤️‍👨`, `🛌..🛌🏿`, gia đình ZWJ (`👨‍👩‍👧‍👦`), `🕵️‍♀️`, `🏊‍♂️`, `🏌🏻..🏌🏿`, cặp đôi nắm tay toàn thân (`👭🏻`, `👬🏿`, `👩🏽‍🤝‍👨🏻`), `🤽🏿‍♀️`, `  `, `🧑‍🩰`, `  `, và `  🏿`.

---

## 💻 Hướng Dẫn Cài Đặt

* **Windows 11 / 10:**  
  Nhấp chuột phải vào tệp font `.ttf` đã tạo (`Noto-3D-Win11-U18.ttf`, `Apple-3D-Win11-U18.ttf`, hoặc `OneUI-3D-Win11-U18.ttf`) → chọn **Install for all users** (hoặc trỏ khóa `"Segoe UI Emoji (TrueType)"` trong `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts` sang tên tệp font mới), sau đó khởi động lại máy tính hoặc trình duyệt.
* **Honor / Huawei (MagicOS / EMUI — Không Cần Root):**  
  Chép tệp giao diện `.hwt` đã tạo (`Noto-3D-Honor-U18.hwt`) vào thư mục `Bộ nhớ trong/Honor/Themes/` (hoặc `Huawei/Themes/`), mở ứng dụng **Chủ đề (Themes)** mặc định → **Tôi (Me)** → **Chủ đề (Themes)** và nhấn **Áp dụng (Apply)**.

---

## 🙏 Ghi Công & Các Công Cụ Hỗ Trợ

Dự án này được hoàn thiện nhờ sự hỗ trợ của các thư viện mã nguồn mở, môi trường phát triển, bộ gõ và các trợ lý AI sau đây:

### 1. Các Thư Viện Mã Nguồn Mở Lõi & Dự Án Liên Quan
* **[FontTools](https://github.com/FontTools)** — Sáng lập bởi **Just van Rossum** và duy trì bởi **Behdad Esfahbod** cùng đội ngũ **Google Fonts**; đảm nhiệm việc đọc ghi và chỉnh sửa cấp thấp các bảng nhị phân OpenType/TrueType (`sbix`, `morx`, `CBDT`, `CBLC`, `GSUB`, `GDEF`, `cmap`).
* **[HarfBuzz](https://github.com/harfbuzz) & [uHarfBuzz](https://github.com/harfbuzz/uharfbuzz)** — Sáng lập bởi **Behdad Esfahbod**; bộ máy định hình văn bản OpenType phục vụ việc dò tìm quy tắc `morx`, kiểm định QA tự động và kết xuất xem trước.
* **[Skia](https://skia.org) & [skia-python](https://github.com/skia-python)** — Thư viện đồ họa 2D mã nguồn mở của **Google** (bản gắn kết Python bởi **Kota Yamaguchi**); dùng để kết xuất lưới PNG độ phân giải cao và poster tổng phổ 4K.
* **[pngquant](https://pngquant.org)** — Phát triển bởi **Kornel Lesiński (PorneL)**; công cụ nén PNG giữ trọn vẹn kênh trong suốt Alpha đồng thời thu gọn đáng kể dung lượng bảng `CBDT`.
* **[Pillow (PIL Fork)](https://python-pillow.org)** — Duy trì bởi **Jeffrey A. Clark (aclark4life)** và cộng đồng; xử lý cắt viền chuẩn từng pixel (`getbbox`), lấy mẫu lại độ nét cao `LANCZOS` và lượng tử hóa màu `FASTOCTREE`.
* **[Google Noto Color Emoji](https://github.com/googlefonts/noto-emoji)** — Kho tài nguyên đồ họa emoji mã nguồn mở chuẩn Unicode 17.0 & 18.0+ theo giấy phép Apache-2.0 / OFL.
* **[tuannvbg/unicode-flags-for-windows](https://github.com)** & **[tuannvbg/flag-emoji-for-windows-pro](https://github.com/tuannvbg/flag-emoji-for-windows-pro)** — Hai thế hệ tiên phong đầu tiên trong Bộ Ba Hệ Sinh Thái Emoji Mã Nguồn Mở của `tuannvbg`.

### 2. Môi Trường Phát Triển & Bộ Gõ (PC & Di Động)
* **Windows PC:** **Notepad++** (kết hợp plugin `MarkdownViewer++` để biên tập mã nguồn và tài liệu tốc độ cao) cùng **UniKey** (bộ gõ tiếng Việt tiêu chuẩn).
* **Android Di Động:** **Termux** và **Pydroid 3** (môi trường dòng lệnh và trình chạy Python gốc ngay trên điện thoại), cùng **Vikey** và **Laban Key** (hỗ trợ gõ phím và kiểm thử thực tế bàn phím emoji trên Honor MagicOS).

### 3. Các Trợ Lý AI Đồng Hành
* **Google Gemini**, **ByteDance Dola AI**, **Anthropic Claude AI**, **OpenAI ChatGPT**, **xAI Grok** và **Microsoft Copilot** — Những người bạn đồng hành kỹ thuật đắc lực trong suốt quá trình phân tích cấu trúc nhị phân OpenType, tối ưu hóa dây chuyền xử lý đa luồng, phản biện kiến trúc (khơi nguồn cho đột phá tái chế slot `COLR` không tăng GID) và kiểm thử thực tế đa nền tảng Windows & Android.

---

## 🙌 Tác Giả
* **Ý tưởng, Kiến trúc, Kiểm thử thực tế & Cân chỉnh hình ảnh:** `tuannvbg`
* **Phát triển mã nguồn lõi:** Google Gemini


