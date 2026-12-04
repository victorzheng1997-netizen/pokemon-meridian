"""Batch-render Meridian map PNGs for the player's guide using scripts/qa/render-maps.py."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import shutil
import sys

from PIL import Image


ROOT = Path(__file__).resolve().parents[2]


def _load_renderer():
    spec = importlib.util.spec_from_file_location("meridian_render_maps", ROOT / "scripts/qa/render-maps.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["meridian_render_maps"] = mod
    spec.loader.exec_module(mod)
    return mod


def render_guide_maps(engine: Path, map_ids: list[str], out_maps_dir: Path, assets_dir: Path,
                      max_dim: int = 960) -> int:
    engine = engine.resolve()
    out_maps_dir.mkdir(parents=True, exist_ok=True)
    assets_dir.mkdir(parents=True, exist_ok=True)

    # Copy the regional peninsula map SVG if present
    svg_src = ROOT / "docs/maps/meridian-region-plan.svg"
    if svg_src.exists():
        shutil.copy2(svg_src, assets_dir / "meridian-region-plan.svg")
    # The in-game Town Map (scripts/townmap.py preview, 240x160 at 3x) backs the clickable region map.
    town_map = ROOT / "docs/maps/meridian-town-map.png"
    if town_map.exists():
        shutil.copy2(town_map, assets_dir / "meridian-town-map.png")

    renderer = _load_renderer()
    registry = json.loads((engine / "data/layouts/layouts.json").read_text())
    layouts = {layout["id"]: layout for layout in registry["layouts"]}
    source = ROOT / "game"

    rendered = 0
    for mname in map_ids:
        mp = source / "data/maps" / mname / "map.json"
        if not mp.exists():
            continue
        area = json.loads(mp.read_text())
        lid = area.get("layout")
        if lid not in layouts:
            continue
        layout = layouts[lid]
        # Fall back to engine if blockdata_filepath doesn't live in game/
        src_root = source if (source / layout["blockdata_filepath"]).exists() else engine
        im = renderer.render(engine, src_root, layout)
        w, h = im.size
        if max(w, h) > max_dim:
            scale = max_dim / max(w, h)
            im = im.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.Resampling.LANCZOS)
        im.save(out_maps_dir / f"{mname}.png", optimize=True)
        rendered += 1
    return rendered
