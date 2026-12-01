# 🛠️ Bài Học Kỹ Thuật Chuyên Sâu: Kiến Trúc Lai Unicode 18.0+ & Xử Lý Emoji Đa Nền Tảng

> 🌍 **Ngôn ngữ:** [🇺🇸 English](ENGINEERING_NOTES.md) | [🇻🇳 Tiếng Việt](ENGINEERING_NOTES.vi.md) | [🇨🇳 中文](ENGINEERING_NOTES.zh.md) | [🇷🇺 Русский](ENGINEERING_NOTES.ru.md)

> **Sổ Tay Kỹ Thuật Thực Chiến** ghi lại toàn bộ phát hiện thực tế từ quá trình chuyển đổi font `sbix` sang chuẩn Windows `CBDT/CBLC`, phẫu thuật ghép nối **Apple Color Emoji / Samsung OneUI / Windows 11 Fluent 3D + Google Noto 3D (Unicode 18.0+)**, tái chế slot glyph `COLR` nội bộ và giải quyết triệt để các khác biệt hiển thị giữa **Windows 11/10** và **Honor MagicOS / EMUI**.

---

## 📌 Mục Lục
1. [Kỷ Luật "Phẫu Thuật Chính Xác" Khi Ghép Unicode 18.0 Từ Noto 3D Vào Font Hãng](#1-kỷ-luật-phẫu-thuật-chính-xác-khi-ghép-unicode-180-từ-noto-3d-vào-font-hãng)
2. [Mở Khóa Các Emoji Mặc Định Dạng Chữ (`VS16` `U+FE0F`) Ngay Tại Lõi `sbix2cbdt`](#2-mở-khóa-các-emoji-mặc-định-dạng-chữ-vs16-ufe0f-ngay-tại-lõi-sbix2cbdt)
3. [Khác Biệt Cốt Lõi Về Kết Xuất: Windows 11 (DirectWrite) vs. Honor MagicOS (Minikin/Skia)](#3-khác-biệt-cốt-lõi-về-kết-xuất-windows-11-directwrite-vs-honor-magicos-minikinskia)
4. [Kiểm Chứng Toán Học & Cấu Trúc Trước Khi Thử Nghiệm Trên Thiết Bị](#4-kiểm-chứng-toán-học--cấu-trúc-trước-khi-thử-nghiệm-trên-thiết-bị)
5. [Tái Chế Slot `COLR` Không Tăng GID Cho Các Font Lai Dày Đặc](#5-tái-chế-slot-colr-không-tăng-gid-cho-các-font-lai-dày-đặc)

---

## 1. Kỷ Luật "Phẫu Thuật Chính Xác" Khi Ghép Unicode 18.0 Từ Noto 3D Vào Font Hãng

### ⚠️ Vấn Đề
* Nếu quét toàn bộ quy tắc `GSUB` (bao gồm cả `LookupType 4` và `Extension LookupType 7`) từ **Noto Color Emoji 3D** đối chiếu với **Apple Color Emoji** bằng cách so khớp chuỗi thông thường, thuật toán sẽ nhận diện nhầm **hơn 1.800 chuỗi cũ** (do khác biệt về vị trí `U+FE0F`, quy ước ghép đôi nửa người `.L`/`.R` hoặc hậu tố mũi tên `U+27A1`) thành emoji mới.
* **Hậu quả:** Hơn 1.700 ảnh bitmap của Noto 3D ghi đè lên đồ họa gốc của Apple, làm dung lượng tệp phình thêm **+11,54 MB**.

### ✅ Giải Pháp (Khóa Chặt Tầng Unicode & May Đo Tỷ Lệ Quang Học)
* **Bước 1:** Tự động nhận diện hãng font đích (`Apple Color Emoji`, `Samsung One UI Emoji`, `Windows 11 Fluent 3D`) và chỉ trích xuất các mã đơn còn thiếu từ các tầng Unicode cao hơn (`new_18_cps`, ví dụ: `U+1F6D9`, `U+1FA8B`, `U+1FA8C`, `U+1FA8D`, `U+1FACC`, `U+1FADD`, `U+1FAEB`, `U+1FAF9`, `U+1FAFA`).
* **Bước 2:** Chỉ trích xuất các chuỗi tông da / ZWJ từ `GSUB` của Noto 3D **khi và chỉ khi** chuỗi đó chứa ít nhất một mã thuộc `new_18_cps`, sau đó áp dụng **Hồ Sơ Tỷ Lệ Quang Học Theo Từng Hãng** để emoji mới hòa quyện khít từng pixel với đồ họa nguyên bản:
  ```python
  if not any(cp in new_18_cps for cp in seq):
      continue
  ```
* **Kết quả:** Chỉ cấy đúng **+19 ảnh bitmap mục tiêu** (`9` mã đơn + `10` biến thể tông da/ZWJ qua `29` quy tắc GSUB), chỉ tăng chưa tới **+300 KB** mà vẫn bảo toàn 100% đồ họa gốc của hãng.

---

## 2. Mở Khóa Các Emoji Mặc Định Dạng Chữ (`VS16` `U+FE0F`) Ngay Tại Lõi `sbix2cbdt`

### ⚠️ Vấn Đề
* Các **Emoji mặc định dạng chữ (Text-Default Emojis)** như ❤️ (`U+2764`), 🕵️ (`U+1F575`), 🏌️ (`U+1F3CC`), 🏋️ (`U+1F3CB`), ✈️ (`U+2708`), 🌫️ (`U+1F32B`), ⚖️ (`U+2696`) và 🏳️ (`U+1F3F3`) bị tàng hình hoặc biến thành đen trắng khi ứng dụng gửi mã trần **không kèm `U+FE0F`**.
* **Nguyên nhân gốc rễ:** Trong `AppleColorEmoji-HD.ttc`, Apple lưu ảnh bitmap màu mặc định của các ký tự này dưới hậu tố **`.0`** hoặc **`.FE0F`** (ví dụ `u2764.0`, `u1F575.0`, `u2708.0`), trong khi mã Unicode trần ở `cmap` lại trỏ tới một glyph rỗng.

### ✅ Cách Sửa Tận Gốc (`sbix2cbdt_universal_pro.py`)
* Bên trong `convert_morx_to_gsub()`, nhận diện đồng thời cả hai hậu tố `mod in ("FE0F", "0")`:
  1. Đăng ký quy tắc `Base + U+FE0F -> ColorGlyph` vào bảng `GSUB`.
  2. Ánh xạ trực tiếp `best_cmap[c0] = gname` sang glyph màu (đồng thời giữ nguyên cơ chế fallback về font hệ thống cho các mũi tên chỉ hướng và nét gạch văn bản).
* **Kết quả:** Đồng bộ **1.877 mục `VS16 Format 14`**, đảm bảo hiển thị màu 3D đầy đủ ngay cả khi ứng dụng lược bỏ `U+FE0F`.

---

## 3. Khác Biệt Cốt Lõi Về Kết Xuất: Windows 11 (DirectWrite) vs. Honor MagicOS (Minikin/Skia)

### 🔍 Phân Tích Kiến Trúc (99% Thống Nhất — 1% Đặc Thù Nền Tảng)
* **99% Thống Nhất:** Dây chuyền `sbix -> CBDT 109ppem` + `morx -> GSUB` + `GDEF` hoạt động đồng nhất trên cả PC lẫn Di động.
* **1% Khác Biệt Sống Còn Trên MagicOS:**
  * Trên **Windows 11**, DirectWrite/HarfBuzz hiển thị ảnh bitmap `CBDT` cho mọi mã `Text-Default` được ánh xạ trong `cmap`.
  * Trên **Honor MagicOS (Android Minikin/Skia)**, ba ký tự biểu tượng kinh điển — **♀ (`U+2640`)**, **♂ (`U+2642`)** và **⚕ (`U+2695`)** — khi đứng độc lập **không kèm `U+FE0F`**, sẽ bị ép đi qua đường dẫn vẽ vector `glyf` thay vì bitmap `CBDT`. Nếu ghi đè bằng glyph rỗng (`numberOfContours = 0`) sẽ tạo ra **khoảng trắng tàng hình**.

### ✅ Cách Xử Lý Trên Honor MagicOS (`merge_emoji_into_honor_font_pro.py`)
* Tự động kiểm tra `♀ (0x2640)`, `♂ (0x2642)` và `⚕ (0x2695)` trong `CBDT`: thu phóng và sao chép đường nét vector `glyf` gốc (đồng thời tổng hợp bitmap dự phòng nếu thiếu) để khi gọi dạng văn bản trần sẽ hiện nét vector sắc sảo, còn khi kèm `VS16` (`U+FE0F`) hoặc nằm trong chuỗi ZWJ giới tính (`🕵️‍♂️`, `🏌️‍♀️`, `🏋️‍♂️`...) sẽ bung trọn bộ ảnh màu 3D.

---

## 4. Kiểm Chứng Toán Học & Cấu Trúc Trước Khi Thử Nghiệm Trên Thiết Bị

Mọi chỉnh sửa bảng font đều được kiểm chứng chính xác bằng thông số xây dựng và kiểm định `uharfbuzz` QA trước khi cài đặt lên thiết bị:

| Bản Dựng / Nền Tảng | Số Bitmap | Quy Tắc GSUB | VS16 Format 14 | Tổng Số Glyph | Dung Lượng |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `Apple-3D-20261130-U18.ttf` (Windows 11 + U18) | 4.662 | 9.923 | — | 4.890 | 27,13 MB |
| `Apple-3D-Honor-U18-Final.hwt` (Honor MagicOS) | **4.400** | **9.923** | **1.877** | **18.150 / 65.535** | **28,68 MB** |
| `Fluent-3D-U18.ttf` (Win11 `COLR+CBDT` + U18) | **+19 (U18)** | **+29** | — | **65.180 / 65.535 (`+0`)** | **39,81 MB** |

---

## 5. Tái Chế Slot `COLR` Không Tăng GID Cho Các Font Lai Dày Đặc

### ⚠️ Vấn Đề
* Các gói font lai trên Windows 11 (`seguiemj_pc_3d.ttf`, chứa đồng thời vector `COLR/CPAL` và bitmap `CBDT/CBLC`) vốn đã nằm sát ngưỡng trần 16-bit của OpenType (**`65.180 / 65.535`** glyph) do chứa hàng chục nghìn mảnh ghép vector `COLRv1` nội bộ. Nếu chèn nối đuôi các bitmap `CBDT` mới theo cách thông thường sẽ đẩy `numGlyphs` chạm trần `65.535`, gây nguy cơ tràn giới hạn khi nâng cấp lên Unicode 19.0 / 20.0+.

### ✅ Giải Pháp (`merge_emoji_font_from_noto.py`)
* Xây dựng tập hợp glyph được bảo vệ `protected` (bao gồm các mục tiêu trong `cmap`, đầu vào/ra của `GSUB`, các mục `BaseGlyph` của `COLR` và toàn bộ bitmap `CBDT` hiện có).
* Thu hồi toàn bộ tên glyph mảnh ghép vector `COLR` nội bộ không được tham chiếu trực tiếp vào danh sách `recyclable_slots` và tái sử dụng chính các GID này cho các ảnh bitmap `CBDT` mới cấy thêm (`alloc_slot()`).
* **Kết quả:** Nâng cấp trực tiếp `seguiemj_pc_3d.ttf` lên **Unicode 18.0+** (`+19` bitmap, `+29` quy tắc GSUB) với **0 GID tăng thêm (`65.180 / 65.535` giữ nguyên)**, đồng thời bảo toàn **`58.273` slot `CBDT` trống** cho hàng trăm năm cập nhật Unicode tương lai.

---
## 6. Chống Cụt Đỉnh Đầu (`BearingY` Ascender Clamping) & Hợp Nhất Đa Bảng `GSUB`

### ⚠️ Vấn Đề
* **Cụt đỉnh đầu trên Windows 11:** Độ lệch dọc `originOffsetY + height` thô từ `sbix` thường vượt quá ngưỡng đường trần `ascender` (`85% ppem` ≈ `93px` ở cỡ `109ppem`), khiến các emoji cao (mũ, tóc, bong bóng thoại) bị dòng văn bản phía trên cắt xén trong Notepad và trình duyệt.
* **Phân mảnh bảng `GSUB` trong Google Noto 3D:** Google Noto Color Emoji chia các chuỗi ZWJ sang các bảng tra cứu phụ (`Lookup 3`), dễ bị bỏ sót hoặc thiếu biến thể `VS16` (`U+FE0F`) ở giữa/cuối chuỗi.

### ✅ Giải Pháp (`sbix2cbdt_universal_pro.py`)
* **Khóa trần `BearingY`:** Giới hạn `SmallGlyphMetrics.BearingY` ở mức `min(oy + h_px, round(s_ppem * 0.85))` để mọi emoji nằm gọn gàng trong khung dòng Windows 11, tuyệt đối không bị cụt đỉnh đầu.
* **Hợp nhất `Lookup`:** Đưa toàn bộ quy tắc từ các bảng `LigatureSubst` phụ lên đầu `Lookup 0` và nhân bản biến thể chịu lỗi `VS16` — giúp bản build từ `Noto-3D-192.ttf` đạt trọn vẹn **`32/32 HarfBuzz QA PASS`**.
---
*Sổ tay kỹ thuật sống này sẽ tiếp tục được mở rộng khi các phát hiện mới về font chữ và emoji đa nền tảng được ghi nhận.*
