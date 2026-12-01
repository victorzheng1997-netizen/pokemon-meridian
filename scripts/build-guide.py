#!/usr/bin/env python3
"""Generate the offline Bulbapedia-style Pokémon Meridian Player's Guide.

Reads all species, base stats, abilities, evolutions, learnsets, type chart,
encounters, trainers, Frontier Brains, shops, items, TMs, gifts, trades, daily
events, and map layouts directly from the repo and pinned engine checkout
(strictly read-only; no ROM build required).
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from guide.extract import extract_all
from guide.maps import render_guide_maps
from guide.site import write_site


def verify_integrity(data: dict, out_dir: Path, *, check_maps: bool, check_sprites: bool) -> list[str]:
    errors = []
    reg_count = data["meta"]["regional_dex_count"]
    if reg_count != 181:
        errors.append(f"Expected 181 regional Pokédex entries, got {reg_count}")
    if len(data["bosses"]["gyms"]) != 8:
        errors.append(f"Expected 8 Gym Leaders, got {len(data['bosses']['gyms'])}")
    if len(data["bosses"]["league"]) != 5:
        errors.append(f"Expected 5 League seats, got {len(data['bosses']['league'])}")
    if len(data["bosses"]["brains"]) != 7:
        errors.append(f"Expected 7 Frontier Brains, got {len(data['bosses']['brains'])}")

    species_keys = {s["key"] for s in data["species"]}
    loc_ids = {l["id"] for l in data["locations"]}

    for s in data["species"]:
        if s["bst"] <= 0:
            errors.append(f"Species {s['key']} has zero BST")
        if check_sprites and (not s["sprite"] or not (out_dir / s["sprite"]).exists()):
            errors.append(f"Missing sprite for {s['key']}: {s['sprite']}")
        for loc in s["locations"]:
            if loc["map"] not in loc_ids:
                errors.append(f"Species {s['key']} links to unknown location {loc['map']}")

    if check_maps:
        for loc in data["locations"]:
            if not (out_dir / loc["map_image"]).exists():
                errors.append(f"Missing rendered map PNG for {loc['id']}")

    # Spot-check Gen 9 type chart invariants
    tc = data["type_chart"]["matrix"]
    if tc["Normal"]["Ghost"] != 0.0 or tc["Fairy"]["Dragon"] != 2.0 or tc["Steel"]["Fairy"] != 2.0:
        errors.append("Type chart failed Gen 9 sanity invariants")

    # Ensure every TM move has non-empty name
    for tm in data["tms"]:
        if not tm["move_name"]:
            errors.append(f"TM {tm['item']} missing move name")

    # Ensure every shop item has a name
    for sh in data["shops"]:
        if not sh["stock"]:
            errors.append(f"Shop {sh['name']} has empty stock")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / ".local/guide",
                        help="Output directory for the generated static site (default: .local/guide)")
    parser.add_argument("--engine", type=Path, default=ROOT / ".local/engine",
                        help="Path to prepared pokeemerald-expansion checkout (read-only)")
    parser.add_argument("--skip-maps", action="store_true", help="Skip rendering map PNGs")
    parser.add_argument("--skip-sprites", action="store_true", help="Skip exporting Pokémon sprite PNGs")
    args = parser.parse_args()

    out_dir = args.out.resolve()
    engine = args.engine.resolve()
    sprites_dir = None if args.skip_sprites else out_dir / "assets/sprites"

    print(f"Extracting game data from {engine} ...")
    data = extract_all(engine, sprites_dir)

    rendered_maps = 0
    if not args.skip_maps:
        print(f"Rendering {len(data['locations'])} Meridian maps ...")
        rendered_maps = render_guide_maps(
            engine,
            [l["id"] for l in data["locations"]],
            out_dir / "assets/maps",
            out_dir / "assets",
        )

    print(f"Writing offline static site to {out_dir} ...")
    write_site(data, out_dir)

    errors = verify_integrity(data, out_dir, check_maps=not args.skip_maps, check_sprites=not args.skip_sprites)
    if errors:
        print("INTEGRITY CHECK FAILED:", file=sys.stderr)
        for e in errors[:20]:
            print("  -", e, file=sys.stderr)
        return 1

    m = data["meta"]
    print(
        f"PASS: Built Meridian Player's Guide at {out_dir}/index.html\n"
        f"  Regional Pokédex: {m['regional_dex_count']} (+{len(data['species']) - m['regional_dex_count']} forms)\n"
        f"  Locations:        {m['guide_locations']} ({rendered_maps} rendered PNGs)\n"
        f"  Trainers:         {m['total_trainers']} (8 Gyms, 5 League, {len(data['bosses']['rematches'])} Rematch Hall, 7 Brains)\n"
        f"  Shops / TMs:      {m['total_shops']} marts, {m['total_tms']} TMs/HMs, {len(data['trades'])} trades, {m['total_hidden_items']} hidden items"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
