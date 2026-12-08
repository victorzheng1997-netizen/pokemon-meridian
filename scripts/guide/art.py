"""Trainer pictures and item icons for the player's guide.

Both come straight from the engine's own graphics tables, so the guide shows the same art as the game:
  trainer pictures: src/data/graphics/trainers.h (TRAINER_PIC_* -> front pic PNG + palette)
  item icons:       src/data/items.h (.iconPic/.iconPalette) + src/data/graphics/items.h (PNG/.pal paths)
"""
from __future__ import annotations

import re
from pathlib import Path

from PIL import Image

_GFX = re.compile(r"const u(?:32|16) (\w+)\[\]\s*=\s*INC(?:GFX|BIN)_U(?:32|16)\(\"([^\"]+)\"")


def _gfx_paths(engine: Path, rel: str) -> dict[str, str]:
    p = engine / rel
    return {m.group(1): m.group(2) for m in _GFX.finditer(p.read_text())} if p.exists() else {}


def _read_pal(path: Path) -> list[int] | None:
    if path.suffix == ".pal" and path.exists():
        rgb = []
        for line in path.read_text().splitlines()[3:]:
            parts = line.split()
            if len(parts) == 3:
                rgb.extend(int(x) for x in parts)
        return rgb or None
    return None


def _export(src: Path, pal: Path | None, dest: Path, crop_square: bool = False) -> bool:
    """Indexed PNG (+ optional JASC palette) to a transparent RGBA PNG; colour index 0 is the background."""
    if not src.exists():
        return False
    with Image.open(src) as im:
        if crop_square and im.size[1] > im.size[0]:
            im = im.crop((0, 0, im.size[0], im.size[0]))
        if im.mode == "P":
            rgb = _read_pal(pal) if pal else None
            if rgb:
                im.putpalette(rgb + [0] * (768 - len(rgb)))
            idx = list(im.getdata())
            rgba = list(im.convert("RGBA").getdata())
            out = Image.new("RGBA", im.size)
            out.putdata([(r, g, b, 0) if i == 0 else (r, g, b, 255) for i, (r, g, b, _a) in zip(idx, rgba)])
        else:
            out = im.convert("RGBA")
            bg = out.getpixel((0, 0))
            out.putdata([(r, g, b, 0) if (r, g, b) == bg[:3] else (r, g, b, a) for (r, g, b, a) in out.getdata()])
    dest.parent.mkdir(parents=True, exist_ok=True)
    out.save(dest, optimize=True)
    return True


def trainer_pic_files(engine: Path) -> dict[str, tuple[str, str]]:
    """TRAINER_PIC_* -> (front pic path, palette path), relative to the engine."""
    gfx = _gfx_paths(engine, "src/data/graphics/trainers.h")
    txt = (engine / "src/data/graphics/trainers.h").read_text()
    out = {}
    for m in re.finditer(r"\[(TRAINER_PIC_\w+)\]\s*=\s*\{[^}]*?TRAINER_FRONT_PIC\(\s*(\w+)\s*,\s*(\w+)", txt, re.S):
        pic, pal = gfx.get(m.group(2)), gfx.get(m.group(3))
        if pic:
            out[m.group(1)] = (re.sub(r"\.4bpp.*$", ".png", pic), re.sub(r"\.gbapal$", "", pal or ""))
    return out


def export_trainer_pics(engine: Path, pic_consts: set[str], out_dir: Path) -> dict[str, str]:
    """Export the trainer pictures in use. Returns TRAINER_PIC_* -> guide URL."""
    files = trainer_pic_files(engine)
    urls = {}
    for const in sorted(pic_consts):
        if const not in files:
            continue
        pic, pal = files[const]
        slug = const.removeprefix("TRAINER_PIC_").lower()
        pal_path = engine / pal if pal.endswith(".pal") else None
        if _export(engine / pic, pal_path, out_dir / f"{slug}.png"):
            urls[const] = f"assets/trainers/{slug}.png"
    return urls


def export_item_icons(engine: Path, item_consts: dict[str, str], out_dir: Path) -> dict[str, str]:
    """item_consts: ITEM_* -> display name. Returns display name -> guide URL for every icon found."""
    gfx = _gfx_paths(engine, "src/data/graphics/items.h")
    txt = (engine / "src/data/items.h").read_text()
    blocks = {m.group(1): m.group(2) for m in re.finditer(r"\[(ITEM_\w+)\]\s*=\s*\{(.*?)\n    \},", txt, re.S)}
    urls = {}
    for const, name in item_consts.items():
        b = blocks.get(const)
        if not b or not name:
            continue
        pic = re.search(r"\.iconPic\s*=\s*(\w+)", b)
        pal = re.search(r"\.iconPalette\s*=\s*(\w+)", b)
        if not pic or pic.group(1) not in gfx:
            continue
        pic_path = re.sub(r"\.4bpp.*$", ".png", gfx[pic.group(1)])
        pal_path = re.sub(r"\.gbapal$", ".pal", gfx.get(pal.group(1), "")) if pal else ""
        slug = const.removeprefix("ITEM_").lower()
        if _export(engine / pic_path, engine / pal_path if pal_path else None, out_dir / f"{slug}.png"):
            urls[name] = f"assets/items/{slug}.png"
    return urls


def export_tm_icons(engine: Path, out_dir: Path) -> dict[str, str]:
    """TM discs take their colour from the move's type at run time: one disc per type. Returns Type -> URL."""
    urls = {}
    for pal in sorted((engine / "graphics/items/icon_palettes").glob("*_tm_hm.pal")):
        typ = pal.name.removesuffix("_tm_hm.pal")
        if _export(engine / "graphics/items/icons/tm.png", pal, out_dir / f"tm_{typ}.png"):
            urls[typ.capitalize()] = f"assets/items/tm_{typ}.png"
    return urls
