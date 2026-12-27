# Chương 1: Kiến Trúc Đa Thế Giới & Sảnh Chờ Cô Lập (Waiting Lobby)

Trong một máy chủ SMP hiện đại, việc để người chơi xuất hiện trực tiếp giữa thế giới Sinh Tồn (`world`) khi chưa nạp xong Resource Pack hoặc chưa xác thực mật khẩu sẽ gây ra hàng loạt lỗi trải nghiệm:
- Bị quái vật hoặc người chơi khác tấn công trong lúc đang tải gói tài nguyên.
- Lộ tọa độ căn cứ của người chơi nếu người khác đăng nhập thử bằng tên tài khoản đó (Offline-mode / Cracked-friendly SMP).
- Các thông báo Chat tự động, bảng Scoreboard và thanh BossBar đè chồng lên giao diện Đăng nhập.

---

## 1. Mô Hình Tách Thế Giới Với Multiverse-Core

Cấu trúc chuẩn cho một máy chủ SMP gọn nhẹ gồm 3 nhóm thế giới độc lập:

| Thế Giới | Loại Generator | Mục Đích Sử Dụng | Quy Tắc Bảo Vệ |
| :--- | :--- | :--- | :--- |
| `lobby` | Void (Khoảng không nhẹ) | Sảnh chờ tải Resource Pack, Đăng nhập & Chọn chế độ | Tắt PvP, tắt quái, khóa di chuyển, ẩn người chơi khác |
| `world` / `world_nether` / `world_the_end` | Vanilla / Terralith | Cụm thế giới Sinh Tồn SMP chính | Lưu lại tọa độ cũ trước khi đưa ra `lobby` |
| `arena` | Flat / Custom Schematic | Đấu trường PvP tự do hoặc khu sự kiện | Bật Combat-Tag 15s chống thoát giao tranh |

### Lệnh khởi tạo sảnh chờ siêu nhẹ (0 tốn RAM chunk):
```text
/mv create lobby normal -g VoidGen
/mv modify set monsters false lobby
/mv modify set animals false lobby
/mv modify set pvp false lobby
/mv modify set weather false lobby
```

---

## 2. Lưu & Khôi Phục Tọa Độ Sinh Tồn Chính Xác

Khi người chơi thoát game ở thế giới `world` tại tọa độ `(x, y, z)` rồi đăng nhập lại:
1. Ngay tại `PlayerJoinEvent`, kiểm tra nếu thế giới hiện tại của họ thuộc cụm Sinh Tồn (`world`, `world_nether`, `world_the_end`) thì **lưu tọa độ đó vào file dữ liệu riêng** trước khi dịch chuyển họ về `lobby`.
2. Trong `AuthMe/config.yml`, đặt **`SaveQuitLocation: false`** để AuthMe không tự ý kéo người chơi về thế giới Sinh Tồn ngay khoảnh khắc vừa nhập đúng mật khẩu — giữ họ đứng yên ở `lobby` cho đến khi họ bấm chọn chế độ muốn vào.
3. Khi người chơi bấm chọn **Sinh Tồn SMP**, đọc lại tọa độ đã lưu và dịch chuyển họ về đúng chỗ cũ; nếu là người chơi mới tinh thì đưa về `world.getSpawnLocation()` hoặc kích hoạt `/rtp`.

---

## 3. Cô Lập Hoàn Toàn HUD Ở Sảnh Chờ (Chat, Scoreboard, BossBar)

Để giao diện Đăng nhập & Chọn chế độ sạch sẽ như một màn hình Menu chính (Title Screen):

1. **Tạo buồng tối cục bộ phía Client (Client-side Blackout Capsule)**:
   - Dùng `player.sendBlockChange(loc, Material.BLACK_CONCRETE.createBlockData())` vẽ một khung rỗng `3x4x3` quanh tọa độ đứng ở `lobby`. Không sửa block thật của bản đồ nên hàng trăm người cùng đứng một chỗ vẫn không va chạm và không tốn tài nguyên server.
   - Dùng `player.hidePlayer(plugin, other)` để ẩn toàn bộ người chơi khác trong lúc chờ ở `lobby`, sau đó gọi `showPlayer` khi rời sảnh.
2. **Ẩn bảng Scoreboard (`TAB`) ở sảnh chờ**:
   - Trong `plugins/TAB/config.yml`, gắn điều kiện hiển thị cho bảng điểm:
     ```yaml
     scoreboard:
       enabled: true
       scoreboards:
         main:
           display-condition: '%world%!=lobby'
     ```
3. **Ẩn thanh BossBar ở sảnh chờ**:
   - Nếu dùng Skript hoặc plugin tạo BossBar định kỳ, luôn kiểm tra điều kiện thế giới đầu hàm (`if "%world of {_p}%" is "lobby": stop`) và tạm gỡ người chơi khỏi `Bukkit.getBossBars()` cho tới khi họ vào chế độ chơi thật.
4. **Ẩn tin nhắn rác trên khung Chat khi chưa vào game**:
   - Bật `hideChat: true` trong `AuthMe/config.yml` và loại người chơi đang ở sảnh chờ khỏi tập `event.viewers()` của `AsyncChatEvent` trên Paper API.
