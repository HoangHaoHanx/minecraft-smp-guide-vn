<div align="center">

# 🧭 CẨM NANG & BỘ KHUNG CHUẨN MỞ SERVER MINECRAFT SMP TỪ A–Z (`1.21.6+` / `26.3`)

![PaperMC](https://img.shields.io/badge/Core-PaperMC_%7C_LeafMC_1.21.6%2B_%2F_26.3-22c55e?style=for-the-badge)
![Java](https://img.shields.io/badge/JDK-Java_21_%7C_GraalVM_25-3b82f6?style=for-the-badge)
![UI](https://img.shields.io/badge/Native_Dialog_API-Mobile_%26_Desktop_Ready-a855f7?style=for-the-badge)
![Crossplay](https://img.shields.io/badge/Crossplay-Java_%2B_Mobile_Launchers_%2B_Bedrock-f59e0b?style=for-the-badge)
![CI](https://github.com/HoangHaoHanx/minecraft-smp-guide-vn/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/License-MIT-0ea5e9?style=for-the-badge)

**Tài liệu hướng dẫn thực chiến & bộ khung khởi tạo sạch (Clean Boilerplate) giúp tự xây dựng một Server Minecraft SMP chuyên nghiệp, mượt trên cả Máy Tính lẫn Điện Thoại (Zalith / Horizon / Pojav / Bedrock):**  
Sảnh chờ cô lập sạch HUD • **Paper Native Dialog UI phân luồng Điện thoại / Máy tính** • Gói Resource Pack đa phiên bản (`items/*.json` + `models/item/*.json`) • Cấu hình **ForcePack chống chặn Cloudflare HTTP 429** • Kinh tế chống lạm phát & Tối ưu cứng **20.0 TPS**

</div>

---

## 📌 Mục Lục Nhanh

1. [🏗️ Kiến Trúc Luồng Vào Server SMP Chuẩn Hiện Đại](#️-1-kiến-trúc-luồng-vào-server-smp-chuẩn-hiện-đại)
2. [📦 Danh Sách Plugin Cốt Lõi Khuyên Dùng (Miễn Phí & Nhẹ)](#-2-danh-sách-plugin-cốt-lõi-khuyên-dùng-miễn-phí--nhẹ)
3. [📚 Bộ 4 Chương Hướng Dẫn Chuyên Sâu (`docs/`)](#-3-bộ-4-chương-hướng-dẫn-chuyên-sâu-docs)
4. [🗂️ Cấu Trúc Bộ Khung Mẫu Sạch (`examples/`)](#️-4-cấu-trúc-bộ-khung-mẫu-sạch-examples)
5. [🛠️ 5 Lỗi Kinh Điển Khi Mở Server SMP & Cách Xử Lý Triệt Để](#️-5-lỗi-kinh-điển-khi-mở-server-smp--cách-xử-lý-triệt-để)
6. [🚀 Lộ Trình Khởi Chạy Nhanh Trong 15 Phút](#-6-lộ-trình-khởi-chạy-nhanh-trong-15-phút)

---

## 🏗️ 1. Kiến Trúc Luồng Vào Server SMP Chuẩn Hiện Đại

Thay vì thả người chơi rơi thẳng vào thế giới Sinh Tồn khi chưa tải xong Resource Pack và chưa đăng nhập (dễ bị quái đánh, lộ tọa độ căn cứ, rối mắt bởi Chat/Scoreboard/BossBar), kiến trúc chuẩn tách riêng **Sảnh Chờ Cô Lập (`lobby`)** như sau:

```mermaid
flowchart TD
    A["Người chơi kết nối vào Server"] --> B["Lưu tọa độ Sinh Tồn cũ & Đưa vào Sảnh Chờ 'lobby'"]
    B --> C["Ẩn tạm Chat, Scoreboard (TAB) & BossBar ở Sảnh Chờ"]
    C --> D["ForcePack tải Resource Pack (Chống lỗi HTTP 429)"]
    D --> E{"Chọn Thiết Bị Chơi"}
    E -->|"Điện Thoại (Zalith / Horizon / Pojav)"| F["Khung Đăng Nhập Gọn Nhẹ (Không đè ảnh nền)"]
    E -->|"Máy Tính (Desktop)"| G["Khung Đăng Nhập Đồ Họa Custom Font UI"]
    F --> H["Menu Chế Độ Nút Bấm Chuẩn (Chống lỗi cảm ứng)"]
    G --> I["Khung Chọn Chế Độ Đồ Họa + Thẻ Chế Độ"]
    H --> J["Vào Sinh Tồn SMP / Đấu Trường PvP & Bật lại Chat + Scoreboard + BossBar"]
    I --> J
```

---

## 📦 2. Danh Sách Plugin Cốt Lõi Khuyên Dùng (Miễn Phí & Nhẹ)

| Nhóm Chức Năng | Plugin Khuyên Dùng | Ghi Chú Quan Trọng |
| :--- | :--- | :--- |
| **Nhân Server (Core)** | `PaperMC` hoặc `LeafMC` (`1.21.6+` / `26.3`) | Chạy trên **JDK 21** hoặc **GraalVM 25**, hỗ trợ đầy đủ Native Dialog API. |
| **Đa Thế Giới** | `Multiverse-Core` + `VoidGen` | Tạo thế giới `lobby` rỗng (0 tốn RAM chunk), `world` (Sinh tồn) và `arena` (PvP). |
| **Bảo Mật Tài Khoản** | `AuthMeReloaded` (Bản Paper Fork `6.0+`) | Đặt `SaveQuitLocation: false`, `hideChat: true`, tắt dialog tiếng Anh mặc định nếu dùng UI riêng. |
| **Gói Tài Nguyên** | `ForcePack` | Đặt `generate-hash: false` & `verify: false` kèm mã `SHA-1` tính sẵn để không bị Cloudflare chặn. |
| **Phân Quyền & Tiền Tệ** | `LuckPerms` + `Vault` + `EssentialsX` | Quản lý nhóm quyền (Rank), tiền tệ cơ bản và lệnh tiện ích. |
| **Giao Diện Bảng Điểm** | `TAB` + `PlaceholderAPI` | Tối đa 7–9 dòng gọn nhẹ cho màn hình điện thoại; dùng `display-condition: '%world%!=lobby'`. |
| **Đa Phiên Bản / Đa Nền Tảng** | `ViaVersion` + `ViaBackwards` (+ `Geyser` & `Floodgate`) | Cho phép nhiều phiên bản cùng tham gia; tự chuyển về hướng dẫn Chat cho máy `< 1.21.6` / Bedrock. |
| **Tạo Sẵn Bản Đồ & RTP** | `Chunky` + `BetterRTP` | Dùng `Chunky` pre-gen bán kính `5000` block trước giờ mở server để `/rtp` không gây tụt TPS. |

---

## 📚 3. Bộ 4 Chương Hướng Dẫn Chuyên Sâu (`docs/`)

Toàn bộ kiến thức thiết kế, công thức tính toán toạ độ UI và cấu hình thực tế được trình bày chi tiết từng bước tại thư mục `docs/`:

- 📖 **[Chương 1 — Kiến Trúc Đa Thế Giới & Sảnh Chờ Cô Lập](docs/01-kien-truc-da-the-gioi-sanh-cho.md)**: Cách tách `lobby` / `world` / `arena`, lưu-khôi phục tọa độ Sinh Tồn, tạo phòng tối cục bộ phía Client (`sendBlockChange`) và ẩn sạch Chat, Scoreboard, BossBar trước khi vào game.
- 📖 **[Chương 2 — Lập Trình Native Dialog UI Cho Cả Điện Thoại & Máy Tính](docs/02-native-dialog-ui-mobile-pc.md)**: Cách phân luồng Mobile vs PC, quy tắc `ascent <= 8` chống bị vùng cắt `ScrollableLayout (y = 33)` xén mất đỉnh ảnh, cách giữ nguyên phông chữ gói tài nguyên của máy người chơi (`font = null`, `bold = false`), và thuật toán mở lại bảng khi bấm nhầm nút `Back` trên Android mà không làm mất mật khẩu đang gõ.
- 📖 **[Chương 3 — Resource Pack Đa Phiên Bản & ForcePack Chống Lỗi 429](docs/03-resource-pack-va-forcepack.md)**: Khai báo song song `items/*.json` (`range_dispatch`) và `models/item/*.json` (`overrides`), công thức tính độ rộng `advance` của Bitmap Font và cách cấu hình `ForcePack` trên Shared Hosting.
- 📖 **[Chương 4 — Kinh Tế Chống Lạm Phát, Rank, PvP & Tối Ưu 20 TPS](docs/04-kinh-te-rank-pvp-va-toi-uu-tps.md)**: Thiết kế Scoreboard không đè nút cảm ứng, cơ chế thuế chống lạm phát, luật Combat-Tag 15 giây và tinh chỉnh `Paper` / `spigot.yml` / `Chunky`.

---

## 🗂️ 4. Cấu Trúc Bộ Khung Mẫu Sạch (`examples/`)

```text
minecraft-smp-guide-vn/
├── docs/                                      # 4 chương hướng dẫn chi tiết từ A-Z
├── examples/
│   ├── starter-dialog-plugin/                 # Plugin Maven mẫu (Java 21+, Paper Native Dialog API)
│   ├── resource-pack-template/                # Khung Resource Pack song song 1.20.x - 26.3 + trình kiểm tra SHA-1
│   └── server-configs/                        # Cấu hình mẫu sạch cho ForcePack, TAB, AuthMe & Skript PvP/Kinh tế
├── tools/
│   └── lint_configs.py                        # Công cụ tự động kiểm tra cú pháp JSON, YAML & Skript (4-space)
└── .github/workflows/ci.yml                   # GitHub Actions tự động kiểm định toàn bộ file mẫu
```

Bạn có thể chạy kiểm tra toàn bộ cấu hình và gói Resource Pack mẫu ngay trên máy (Linux / macOS / Windows / Termux):
```bash
python3 tools/lint_configs.py
python3 examples/resource-pack-template/tools/validate_rp.py
```

---

## 🛠️ 5. Lỗi Kinh Điển Khi Mở Server SMP & Cách Xử Lý Triệt Để

| Hiện Tượng Lỗi Thực Tế | Nguyên Nhân Gốc | Cách Khắc Phục Nhanh |
| :--- | :--- | :--- |
| **`ForcePack` báo lỗi `HTTP 429` không tải được RP** | IP chung của Hosting bị Cloudflare (`mc-packs.net`) giới hạn lượt tải từ phía Server. | Tính sẵn mã `SHA-1` trên máy cá nhân, điền vào `hashes`, đặt `generate-hash: false` và `verify: false`. |
| **Chữ tiếng Việt trên nút bấm bị nhòe hoặc sai phông chữ** | Plugin ép `.font("minecraft:default")` và bật `TextDecoration.BOLD = true` làm nhân đôi nét pixel. | Để `font` trống (`null`) và đặt `TextDecoration.BOLD = false` trên toàn bộ nhãn `ActionButton`. |
| **Ảnh nền Custom UI trong Dialog bị cắt mất phần đỉnh** | Giá trị `ascent` trong `font/ui.json` lớn hơn `8` nên vượt quá mép cắt trên `y = 33` của `ScrollableLayout`. | Luôn đặt `"ascent": 8` (hoặc `<= 8`) cho mọi sprite hiển thị trong `PlainMessageDialogBody`. |
| **Người chơi Điện thoại bấm thẻ ảnh không ăn hoặc kẹt khi bấm nút Back** | Vùng chạm `ClickEvent` trên ký tự ảnh khó bấm trên màn cảm ứng; phím Back đóng hộp thoại ở sảnh chờ. | Cho chọn **Điện thoại / Máy tính** ngay đầu tiên; bản Điện thoại dùng 100% `ActionButton` chuẩn + tự mở lại khi phát hiện xoay góc nhìn / chạm màn hình. |
| **Chat, Scoreboard và BossBar đè lên bảng Đăng nhập** | Các plugin `TAB`, `ClearLag`, `AuthMe` và BossBar chạy ngay cả khi người chơi đang đứng ở thế giới sảnh chờ. | Gắn `display-condition: '%world%!=lobby'` cho `TAB`, bật `hideChat: true` trong `AuthMe`, và tắt BossBar khi `%world% == lobby`. |

---

## 🚀 6. Lộ Trình Khởi Chạy Nhanh Trong 15 Phút

1. **Bước 1**: Chuẩn bị nhân **PaperMC / LeafMC** (`1.21.6+` hoặc `26.3`) trên **JDK 21 / GraalVM 25** *(nếu chưa có trình cài tự động, bạn có thể tham khảo bộ công cụ [Install_minecraft_server](https://github.com/HoangHaoHanx/Install_minecraft_server))*.
2. **Bước 2**: Cài cụm plugin nền tảng (`Multiverse-Core`, `VoidGen`, `AuthMe`, `ForcePack`, `LuckPerms`, `Vault`, `TAB`) và tạo thế giới sảnh chờ `/mv create lobby normal -g VoidGen`.
3. **Bước 3**: Tham khảo các tệp cấu hình sạch trong `examples/server-configs/` để thiết lập `TAB`, `AuthMe` và `ForcePack`.
4. **Bước 4**: Đóng gói Resource Pack từ khung `examples/resource-pack-template/`, lấy mã `SHA-1` bằng `validate_rp.py` và điền vào `ForcePack/config.yml`.
5. **Bước 5**: Biên dịch `examples/starter-dialog-plugin/` bằng `mvn package` (hoặc tùy biến theo nhu cầu riêng của server bạn), dùng `Chunky` tạo sẵn bán kính `5000` block cho thế giới Sinh Tồn rồi mở cổng đón người chơi!

---

## 📄 Giấy Phép (License)

Dự án được phát hành công khai theo giấy phép **[MIT License](LICENSE)** — bạn hoàn toàn tự do tham khảo, học tập, chỉnh sửa và sử dụng cho máy chủ Minecraft của mình. Nếu thấy hữu ích, đừng quên để lại một **⭐ Star** ủng hộ dự án!
