# Chương 2: Lập Trình Native Dialog UI (Paper 1.21.6+ / 26.3) Cho Cả Điện Thoại & Máy Tính

Từ phiên bản **Minecraft Java 1.21.6+ đến 26.3**, PaperMC cung cấp bộ API chính thức `io.papermc.paper.dialog.Dialog` cho phép hiển thị hộp thoại nhập liệu (`TextDialogInput`), nút bấm (`ActionButton`) và văn bản đồ họa (`PlainMessageDialogBody`) trực tiếp từ Server mà không cần Mod phía Client.

Tuy nhiên, người chơi tại Việt Nam sử dụng song song cả **Máy tính (PC)** lẫn **Điện thoại chạy Java Launcher (Zalith, Horizon, Pojav, FoldCraft)**. Nếu thiết kế một giao diện duy nhất ép chung cho cả hai, máy điện thoại rất dễ gặp lỗi lệch khung hoặc không bấm được thẻ ảnh.

---

## 1. Chiến Lược Phân Luồng Thiết Bị Trước Khi Đăng Nhập

Ngay sau khi gói tài nguyên tải xong (`PlayerResourcePackStatusEvent.Status.SUCCESSFULLY_LOADED`), hãy mở một hộp thoại **Chọn Thiết Bị** bằng nút bấm gốc (`DialogType.multiAction`) trước cả bước Đăng nhập:

- **Luồng Điện Thoại (Mobile-First)**:
  - **Không chèn hình nền bitmap lớn** vào phần `body` của khung Đăng nhập / Đăng ký để tránh bị tràn khung khi bàn phím ảo Android bật lên chiếm nửa màn hình.
  - Menu Chọn Chế Độ dùng 100% `ActionButton` gốc của Minecraft (chạm 1 lần nhận ngay trên màn hình cảm ứng, không bao giờ lệch vùng bấm).
- **Luồng Máy Tính (Desktop Custom UI)**:
  - Có thể hiển thị khung đồ họa Custom Font Bitmap trong `PlainMessageDialogBody` kết hợp thẻ chế độ chơi và hiệu ứng rê chuột (`HoverEvent`).
  - Luôn đặt kèm **1 nút bấm thật (`ActionButton`) ở dưới cùng** để chuyển ngược về giao diện Điện thoại phòng trường hợp người chơi cảm ứng bấm nhầm.

---

## 2. Ba Quy Tắc Sống Còn Chống Cắt Khung & Chống Lỗi Phông Chữ

### Quy tắc 1: `ascent <= 8` cho mọi ảnh Bitmap trong Dialog
Trong `DialogScreen` của Minecraft 1.21.6+ / 26.3, phần nội dung nằm bên trong `ScrollableLayout` có vùng cắt OpenGL (`glScissor`) bắt đầu ngay tại đỉnh dòng chữ đầu tiên (`y = 33` GUI px dưới thanh tiêu đề).
- Dòng chữ chuẩn của Minecraft có baseline nằm cách đỉnh `8` GUI px.
- Nếu khai báo `"ascent": 40` trong `font/ui.json`, phần ảnh vượt quá `8px` phía trên baseline sẽ bị **cắt mất hoàn toàn**!
- **Giải pháp**: Luôn đặt `"ascent": 8` (hoặc `<= 8`) cho mọi sprite UI trong Dialog để toàn bộ chiều cao ảnh (`height`) vẽ từ đỉnh dòng 1 trở xuống dưới.

### Quy tắc 2: Không ép `.font("minecraft:default")` và không bật `bold` trên Nút Bấm
Rất nhiều người chơi cài gói Resource Pack phông chữ tiếng Việt dạng Pixel riêng trên máy.
- Nếu Server ép `.font(Key.key("minecraft:default"))` và bật `TextDecoration.BOLD` trên nhãn `ActionButton`, chữ tiếng Việt có dấu (`Đ, Ă, Ê, Ổ, Ư...`) sẽ bị nhân đôi cột điểm ảnh làm nhòe nét hoặc mất hiệu lực của gói font phía Client.
- **Giải pháp**: Chỉ gắn `.font(customUiFontKey)` riêng cho thành phần chứa ký tự sprite (`\uE200...`), còn toàn bộ chữ và nút bấm để **`font = null`** (không gọi `.font(...)`) và **`TextDecoration.BOLD = false`**.

### Quy tắc 3: Chống kẹt khi người chơi Điện thoại bấm phím Back vật lý
Trên Android Launcher, thao tác vuốt cạnh màn hình hoặc bấm phím `Back` đôi khi đóng hộp thoại dù Server đã đặt `canCloseWithEscape(false)`, khiến người chơi đứng kẹt trong sảnh chờ.
- **Tuyệt đối KHÔNG** dùng vòng lặp mở lại hộp thoại mỗi 1–2 giây một cách mù quáng, vì làm vậy sẽ xóa sạch mật khẩu người chơi đang gõ dở!
- **Giải pháp chuẩn**: Chỉ gọi mở lại hộp thoại khi nhận được sự kiện chỉ có thể phát sinh lúc **không có màn hình GUI nào đang mở** (`PlayerAnimationEvent` khi chạm màn hình vung tay, `PlayerInteractEvent`, hoặc góc nhìn `yaw`/`pitch` trong `PlayerMoveEvent` xoay quá `3.5°`) kèm thời gian chờ chống lặp `1.5 giây`.
