# Chương 4: Kinh Tế Chống Lạm Phát, Phân Quyền Rank, PvP & Tối Ưu 20 TPS

Một máy chủ SMP sống lâu bền phụ thuộc vào 3 yếu tố: **giao diện gọn mắt không che màn hình**, **nền kinh tế có đầu ra (Money Sink)** và **TPS luôn ổn định ở mức 20.0**.

---

## 1. Thiết Kế Scoreboard & Tablist Gọn Nhẹ Chuẩn Màn Hình Điện Thoại

Trên điện thoại, các nút điều khiển cảm ứng (D-pad, Nhảy, Đánh, Mở túi đồ) chiếm tới 35% diện tích hai bên màn hình. Nếu bảng Scoreboard quá dài hoặc dùng vạch kẻ `&m--------------------` kéo ngang, nó sẽ đè trực tiếp lên nút bấm của người chơi!

- **Giới hạn chiều cao**: Tối đa **7–9 dòng** thông tin quan trọng nhất (`Tên`, `Rank`, `Số dư`, `K/D`, `Ping`).
- **Không dùng ký tự Unicode lạ ngoài phạm vi font**: Chỉ dùng ký tự ASCII hoặc icon pixel tự vẽ trong `assets/minecraft/font/default.json` (vùng Private Use `\uE000..\uE1FF`) để mọi thiết bị đều hiển thị đồng nhất.

---

## 2. Cân Bằng Kinh Tế & Chống Lạm Phát (Economy Sink)

Nếu người chơi chỉ đào quặng/treo máy bán lấy tiền mà không có cơ chế thu hồi tiền khỏi lưu thông, giá trị đồng tiền sẽ mất giá chỉ sau 1–2 tuần.
- **Thuế giao dịch linh hoạt (5% – 10%)**: Áp dụng thuế nhỏ khi bán vật phẩm vào Shop hệ thống hoặc treo chợ đấu giá (`PlayerAuctions` / `QuickShop-Hikari`).
- **Chi phí nâng cấp & Sửa chữa**: Tạo các bậc nâng cấp kỹ năng, mở rộng rương/bảo hiểm vật phẩm hoặc rèn trang bị tiêu tốn tiền trong game.
- **Kiểm tra số âm & Tràn số (`NaN` / `Infinity`)**: Mọi lệnh chuyển tiền hoặc mua bán viết bằng Java/Skript luôn phải kiểm tra `amount > 0` và `balance >= cost` trước khi trừ tiền.

---

## 3. Luật Giao Tranh PvP Công Bằng (Combat-Tag 15 Giây)

Để ngăn người chơi sắp thua trong Đấu trường hoặc ngoài vùng hoang dã gõ `/spawn`, `/rtp`, `/home`, `/menu` để trốn chạy:
- Ghi nhận dấu thời gian `System.currentTimeMillis()` mỗi khi `EntityDamageByEntityEvent` xảy ra giữa 2 người chơi.
- Khóa mọi lệnh dịch chuyển trong vòng **15 giây** kể từ đòn đánh cuối cùng.
- Nếu người chơi cố tình ngắt kết nối (Combat Log) khi đang dính Combat-Tag, xử thua tại chỗ như bị hạ gục.

---

## 4. Danh Mục Tối Ưu Hóa `Paper` / `LeafMC` Giữ 20.0 TPS

Các thông số nên tinh chỉnh ngay khi mở Server SMP từ 15–60 người chơi:

1. **Pre-generate bản đồ trước giờ khai mở** bằng plugin `Chunky`:
   ```text
   /chunky world world
   /chunky radius 5000
   /chunky start
   ```
   *(Việc tạo sẵn chunk giúp giảm 70% tải CPU khi nhiều người chơi cùng dùng `/rtp` khám phá thế giới).*
2. **`server.properties`**:
   - `view-distance=7` (hoặc `8`)
   - `simulation-distance=5`
   - `network-compression-threshold=256`
3. **`spigot.yml`**:
   - Giảm `entity-activation-range` (`animals: 16`, `monsters: 24`, `misc: 8`) và bật `merge-radius` (`item: 3.5`, `exp: 4.0`) để gom vật phẩm rơi dưới đất mà không cần xóa vật phẩm đột ngột làm người chơi mất đồ quý.
4. **JVM Flags cho Java 21 / GraalVM 25**:
   - Đặt `-Xms` bằng `-Xmx` (ví dụ `-Xms6G -Xmx6G`) kèm bộ cờ **Aikar's Flags** (hoặc **MeowIce G1GC Flags** trên Java 21/25) và luôn chừa lại tối thiểu `1.5GB – 2GB` RAM trống cho hệ điều hành / container để tránh bị `OOM-Killer` tắt ngang server.
