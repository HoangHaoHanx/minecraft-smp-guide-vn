# Chapter 3: Dual-Format Resource Packs (`1.20.x` – `26.3`) & Anti-429 ForcePack Delivery

When serving custom weapons, cosmetics, rank badges, and UI sprites to multi-version clients (via `ViaVersion`), your Resource Pack should include both modern and legacy item model definitions side by side.

---

## 1. Dual-Format Item Definitions (`items/*.json` + `models/item/*.json`)

Minecraft `1.21.4+` and `26.3` replaced legacy `overrides` with `assets/minecraft/items/<item>.json` (`minecraft:range_dispatch`). Supporting both pipelines simultaneously requires two small JSON files per base item:

1. **Modern Clients (`1.21.4+` / `26.3`)** — `assets/minecraft/items/diamond_sword.json`:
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
2. **Legacy Clients (`1.20.x` – `1.21.3`)** — `assets/minecraft/models/item/diamond_sword.json`:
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
3. **Universal `pack.mcmeta`**: Declare both `supported_formats` and `min_format` / `max_format` so neither `1.20.x` nor `26.3` displays an incompatible-pack warning:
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

## 2. Minecraft's Exact Bitmap-Font Advance Width Formula

Minecraft's `BitmapProvider` does **not** use the raw PNG width directly; it scans from right to left to find the **rightmost pixel column containing `alpha > 0`**:

$$\text{advance} = \lfloor 0.5 + \text{usedCols} \times \frac{\text{height}}{\text{imgHeight}} \rfloor + 1$$

If your UI frame PNG has transparent padding on its right edge, Minecraft collapses the glyph width and shifts your centered layout!
- **Width-Pinning Tip**: Set a single nearly-invisible pixel with `alpha = 4` (`0x0410141C`) at `(width - 1, 0)` in your PNG to lock its exact advance width.

---

## 3. Preventing Cloudflare `HTTP 429` Errors with ForcePack on Shared Hosting

Shared Minecraft hosting providers route dozens of servers through the same outbound IPv4 address. If you host your Resource Pack on `mc-packs.net` (behind Cloudflare) and leave `ForcePack` at its defaults:
- On every startup/reload, the **server itself** tries to download the `.zip` from `mc-packs.net` to compute its SHA-1 hash.
- Cloudflare rate-limits the shared hosting IP with **`HTTP 429 Too Many Requests`**, breaking Resource Pack delivery!

### Production-Safe `ForcePack/config.yml`:
1. Compute the 40-character `SHA-1` hash locally (`sha1sum pack.zip` or `python3 examples/resource-pack-template/tools/validate_rp.py`).
2. Hardcode `hashes` and disable server-side `generate-hash` & `verify` (each player's Minecraft client downloads from their own residential IP and still verifies the SHA-1 hash locally!):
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
