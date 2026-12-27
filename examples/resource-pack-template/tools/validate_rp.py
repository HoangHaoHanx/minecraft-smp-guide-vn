#!/usr/bin/env python3
"""
Dual-Format Resource Pack Validator & Packager for ExampleSMP:
1. Generates placeholder 16x16 frost_blade.png and 128x32 sample_banner.png if absent.
2. Verifies all JSON/MCMETA files, model texture references, and Dialog UI font ascent <= 8 rule.
3. Packages a clean .zip in memory and prints the exact 40-char SHA-1 for ForcePack!
"""
import hashlib
import io
import json
import pathlib
import struct
import sys
import zipfile
import zlib

HERE = pathlib.Path(__file__).resolve().parent
PACK_DIR = HERE.parent / "pack"


def make_minimal_rgba_png(width: int, height: int, rgba: tuple[int, int, int, int]) -> bytes:
    """Create a valid minimal RGBA PNG using only Python stdlib (no Pillow required)."""
    r, g, b, a = rgba
    row = b"\x00" + bytes([r, g, b, a]) * width
    raw = row * height

    def chunk(tag: bytes, data: bytes) -> bytes:
        crc = zlib.crc32(tag + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    idat = zlib.compress(raw, 9)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b"")


def ensure_sample_pngs():
    blade_png = PACK_DIR / "assets/examplesmp/textures/item/frost_blade.png"
    banner_png = PACK_DIR / "assets/examplesmp/textures/font/ui/sample_banner.png"
    blade_png.parent.mkdir(parents=True, exist_ok=True)
    banner_png.parent.mkdir(parents=True, exist_ok=True)
    if not blade_png.is_file():
        blade_png.write_bytes(make_minimal_rgba_png(16, 16, (56, 189, 248, 255)))
    if not banner_png.is_file():
        banner_png.write_bytes(make_minimal_rgba_png(128, 32, (20, 24, 34, 255)))


def validate_pack():
    ensure_sample_pngs()
    mcmeta = json.loads((PACK_DIR / "pack.mcmeta").read_text(encoding="utf-8"))
    pack_obj = mcmeta.get("pack", {})
    assert pack_obj.get("max_format", 0) >= 64, "pack.mcmeta max_format should cover 1.21.4+ / 26.3"

    ui_font = json.loads((PACK_DIR / "assets/examplesmp/font/ui.json").read_text(encoding="utf-8"))
    for prov in ui_font.get("providers", []):
        if prov.get("type") == "bitmap":
            ascent = prov.get("ascent", 0)
            assert ascent <= 8, f"Dialog UI bitmap {prov.get('file')} has ascent={ascent} > 8 (will clip at y=33!)"
            ns, rel = prov["file"].split(":", 1)
            tex_path = PACK_DIR / "assets" / ns / "textures" / rel
            assert tex_path.is_file(), f"Missing font bitmap PNG: {tex_path}"

    for model_file in PACK_DIR.rglob("models/**/*.json"):
        mdata = json.loads(model_file.read_text(encoding="utf-8"))
        for _, tex_ref in mdata.get("textures", {}).items():
            if tex_ref.startswith("#"):
                continue
            ns, rel = tex_ref.split(":", 1) if ":" in tex_ref else ("minecraft", tex_ref)
            if ns != "minecraft":
                tex_path = PACK_DIR / "assets" / ns / "textures" / f"{rel}.png"
                assert tex_path.is_file(), f"Model {model_file} references missing texture {tex_path}"

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for fpath in sorted(PACK_DIR.rglob("*")):
            if fpath.is_file():
                zf.write(fpath, fpath.relative_to(PACK_DIR).as_posix())
    sha1 = hashlib.sha1(buf.getvalue()).hexdigest()
    print(f"[OK] Dual-format Resource Pack skeleton validated! Sample SHA-1 = {sha1}")


if __name__ == "__main__":
    try:
        validate_pack()
    except Exception as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        sys.exit(1)
