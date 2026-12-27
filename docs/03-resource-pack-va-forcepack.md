# Chương 3: Kiến Trúc Resource Pack Đa Phiên Bản & Cấu Hình ForcePack Chống Lỗi 429

Khi xây dựng vật phẩm tùy chỉnh (vũ khí, trang bị, biểu tượng Rank, giao diện UI) cho máy chủ hỗ trợ nhiều phiên bản Client (từ `1.20.x` đến `1.21.4+ / 26.3` qua `ViaVersion`), gói Resource Pack cần khai báo song song hai chuẩn định nghĩa vật phẩm.

---

## 1. Cấu Trúc Dual-Format (`items/*.json` + `models/item/*.json`)

Từ Minecraft `1.21.4+` trở lên (bao gồm `26.3`), Mojang thay thế cơ chế `overrides` cũ bằng thư mục `assets/minecraft/items/<ten_vat_pham>.json` dùng kiểu `minecraft:range_dispatch`. Để cả Client đời cũ lẫn đời mới đều nhìn thấy vật phẩm custom:

1. **Cho Client 1.21.4+ / 26.3** (`assets/minecraft/items/diamond_sword.json`):
   ```json
   {
     "model": {
       "type": "minecraft:range_dispatch",
       "property": "minecraft:custom_model_data",
       "fallback": {
         "type": "minecraft:model",
         "model": "minecraft:item/diamond_sword"
       },
       "entries": [
         {
           "threshold": 1001,
           "model": {
             "type": "minecraft:model",
             "model": "examplesmp:item/frost_blade"
           }
         }
       ]
     }
   }
   ```
2. **Cho Client 1.20.x – 1.21.3** (`assets/minecraft/models/item/diamond_sword.json`):
   ```json
   {
     "parent": "minecraft:item/handheld",
     "textures": {
       "layer0": "minecraft:item/diamond_sword"
     },
     "overrides": [
       {
         "predicate": { "custom_model_data": 1001 },
         "model": "examplesmp:item/frost_blade"
       }
     ]
   }
   ```
3. **Trong `pack.mcmeta`**: Khai báo cả `supported_formats` và `min_format` / `max_format` để không báo đỏ cảnh báo không tương thích trên bất kỳ bản Minecraft nào:
   ```json
   {
     "pack": {
       "pack_format": 64,
       "supported_formats": { "min_inclusive": 15, "max_inclusive": 200 },
       "min_format": 15,
       "max_format": 200,
       "description": "ExampleSMP Official Resource Pack"
     }
   }
   ```

---

## 2. Công Thức Tính Độ Rộng Cột Ảnh Bitmap Font Trong Minecraft

Minecraft không tự lấy chiều rộng gốc của ảnh PNG làm độ rộng ký tự (`advance`), mà quét từ cột phải sang trái tìm **cột điểm ảnh cuối cùng có độ trong suốt `alpha > 0`**:

$$\text{advance} = \lfloor 0.5 + \text{usedCols} \times \frac{\text{height}}{\text{imgHeight}} \rfloor + 1$$

Nếu mép phải của bức ảnh PNG trong suốt (`alpha = 0`), Minecraft sẽ tự thu hẹp ký tự khiến khung nền bị lệch tâm!
- **Mẹo cố định chiều rộng**: Đặt 1 điểm ảnh có `alpha = 3` hoặc `4` (`#0410141C` — mắt thường không nhìn thấy nhưng `alpha != 0`) tại góc trên cùng bên phải `(width - 1, 0)` của bức ảnh PNG.

---

## 3. Khắc Phục Lỗi Cloudflare HTTP 429 Khi Dùng ForcePack Trên Shared Hosting

Khi thuê Server Minecraft trên các dịch vụ Shared Hosting, hàng trăm server dùng chung một địa chỉ IPv4. Nếu bạn lưu trữ gói Resource Pack trên `mc-packs.net` (được bảo vệ bởi Cloudflare) và để mặc định `ForcePack`:
- Mỗi lần bật/reload server, bản thân máy chủ sẽ tự tải file `.zip` từ `mc-packs.net` về để tính mã băm SHA-1.
- Cloudflare chặn IP chung của nhà cung cấp Hosting với lỗi **`HTTP 429 Too Many Requests`**, khiến `ForcePack` không gửi được gói tài nguyên cho người chơi!

### Cấu hình `ForcePack/config.yml` chuẩn chống lỗi 429:
1. Tự tính sẵn mã `SHA-1` của file `.zip` trên máy cá nhân (`sha1sum pack.zip` hoặc dùng script `validate_rp.py` kèm trong repo này).
2. Điền thẳng mã `SHA-1` vào mục `hashes` và tắt `generate-hash` + `verify` phía Server (Client của người chơi ở IP nhà riêng vẫn tải trực tiếp và tự kiểm tra khớp `SHA-1` 100% an toàn):
```yaml
Server:
  packs:
    all:
      urls:
        - "https://download.mc-packs.net/pack/YOUR_40_CHAR_SHA1_HASH.zip"
      generate-hash: false
      hashes:
        - "YOUR_40_CHAR_SHA1_HASH"
  verify: false
  resend: true
```
