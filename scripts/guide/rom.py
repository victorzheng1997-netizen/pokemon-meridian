"""Compiled ELF + ROM binary reader for the Pokémon Meridian Player's Guide.

Reads exact compiled game tables (`gMovesInfo`, `gSpeciesInfo`, `gItemsInfo`,
`gAbilitiesInfo`, `gTypeEffectivenessTable`, `gTrainers`, `gTrainerClasses`,
`gNaturesInfo`, `gFrontierBrainInfo`, `sFrontierBrainsMons`, compiled
learnsets, and compiled mart stock arrays) directly from `pokeemerald.gba`
using symbol addresses from `arm-none-eabi-nm` on `pokeemerald.elf` and
compiler-exact struct/bitfield layouts from DWARF info.
"""

from __future__ import annotations

from collections import defaultdict
from hashlib import sha256
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parents[2]
ROM_BASE = 0x08000000


def find_toolchain_bin(engine: Path) -> Path:
    toolchain = os.environ.get("TOOLCHAIN") or os.environ.get("DEVKITARM")
    if toolchain:
        p = Path(toolchain) / "bin"
        if (p / "arm-none-eabi-gcc").exists():
            return p
    local = sorted((ROOT / ".local/tools").glob("arm-gnu-toolchain-*/bin"))
    if local:
        return local[0]
    found = shutil.which("arm-none-eabi-gcc")
    if found:
        return Path(found).parent
    raise RuntimeError("ARM GCC toolchain not found; run scripts/setup-macos or set TOOLCHAIN")


def load_charmap(engine: Path) -> dict[int, str]:
    """Parse charmap.txt into a byte -> character map for decoding GBA strings."""
    cmap: dict[int, str] = {
        0x00: " ",
        0x39: " ",   # NBSP
        0x53: "Pk",  # PK glyph (53 54 = PkMn)
        0x54: "Mn",  # MN glyph
        0xFA: "\n",  # scroll / paragraph
        0xFB: "\n",  # paragraph
        0xFE: "\n",  # newline
    }
    path = engine / "charmap.txt"
    if not path.exists():
        return cmap
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = line.split("@", 1)[0].strip()
        if "=" not in line:
            continue
        lhs, rhs = line.split("=", 1)
        lhs, rhs = lhs.strip(), rhs.strip()
        # Only single-byte entries (two hex digits)
        if not re.fullmatch(r"[0-9A-Fa-f]{2}", rhs):
            continue
        byte_val = int(rhs, 16)
        if byte_val in (0xFE, 0xFA, 0xFB, 0xFC, 0xFD, 0xFF):
            continue
        if lhs.startswith("'") and lhs.endswith("'") and len(lhs) >= 3:
            ch = lhs[1:-1]
            if ch == "\\'":
                ch = "'"
            elif ch == "\\\\":
                ch = "\\"
            if byte_val not in cmap:
                cmap[byte_val] = ch
        elif lhs == "É":
            cmap[byte_val] = "É"
        elif lhs == "é":
            cmap[byte_val] = "é"
        elif lhs == "PKMN":
            cmap[byte_val] = "PKMN"
        elif lhs == "POKE":
            cmap[byte_val] = "Poké"
    # Common Gen 3 special glyphs if not mapped above
    cmap.setdefault(0x1B, "é")
    cmap.setdefault(0x06, "é")
    cmap.setdefault(0xAE, "-")
    cmap.setdefault(0xB4, "'")
    cmap.setdefault(0xB8, ",")
    cmap.setdefault(0xAD, ".")
    cmap.setdefault(0xB0, "...")
    cmap.setdefault(0xBA, "/")
    cmap.setdefault(0xB5, "♂")
    cmap.setdefault(0xB6, "♀")
    cmap.setdefault(0xB7, "₽")
    return cmap


def parse_dwarf_layouts(engine: Path, bin_dir: Path) -> tuple[dict[str, dict], dict[str, dict[int, str]], dict[str, dict[str, int]]]:
    """Compile a tiny header-only probe with the Makefile's exact APCS-GNU ABI flags
    and extract compiler-exact struct sizes, member byte/bit offsets, and enum maps."""
    gcc = str(bin_dir / "arm-none-eabi-gcc")
    readelf = str(bin_dir / "arm-none-eabi-readelf")

    probe_src = """
#include "global.h"
#include "pokemon.h"
#include "battle.h"
#include "item.h"
#include "data.h"
#include "wild_encounter.h"
#include "battle_main.h"
#include "frontier_util.h"
#include "constants/battle_move_effects.h"
#include "constants/items.h"
#include "constants/moves.h"
#include "constants/species.h"
#include "constants/abilities.h"
#include "constants/opponents.h"
#include "constants/trainers.h"
#include "constants/difficulty.h"

struct FrontierBrainMonProbe {
    u16 species;
    u16 heldItem;
    u8 fixedIV;
    u8 nature;
    u8 evs[NUM_STATS];
    u16 moves[MAX_MON_MOVES];
};

struct MoveInfo *_p_move;
struct SpeciesInfo *_p_species;
struct ItemInfo *_p_item;
struct AbilityInfo *_p_ability;
struct NatureInfo *_p_nature;
struct Trainer *_p_trainer;
struct TrainerMon *_p_tmon;
struct LevelUpMove *_p_lum;
struct Evolution *_p_evo;
struct WildPokemonHeader *_p_wh;
struct WildPokemonInfo *_p_wi;
struct WildPokemon *_p_wp;
struct TrainerClass *_p_tc;
struct FrontierBrain *_p_fb;
struct FrontierBrainMonProbe *_p_fbm;
enum Type _e_type;
enum DamageCategory _e_cat;
enum Move _e_move;
enum Item _e_item;
enum Ability _e_ability;
enum Species _e_species;
enum GrowthRate _e_growth;
enum EggGroup _e_egg;
enum BattleMoveEffects _e_effect;
enum Pocket _e_pocket;
enum TrainerBattleType _e_tbt;
enum DifficultyLevel _e_diff;
"""

    wanted_structs = {
        "MoveInfo", "SpeciesInfo", "ItemInfo", "AbilityInfo", "NatureInfo",
        "Trainer", "TrainerMon", "LevelUpMove", "Evolution",
        "WildPokemonHeader", "WildPokemonInfo", "WildPokemon",
        "TrainerClass", "FrontierBrain", "FrontierBrainMonProbe",
    }
    wanted_enums = {
        "Type", "DamageCategory", "Move", "Item", "Ability", "Species",
        "GrowthRate", "EggGroup", "BattleMoveEffects", "Pocket", "TrainerBattleType",
        "DifficultyLevel", "TrainerPicID",
    }

    with tempfile.NamedTemporaryFile(suffix=".o", delete=False) as tf:
        obj_path = tf.name
    try:
        res = subprocess.run(
            [gcc, "-g", "-c", "-DMODERN=1", "-DTESTING=0", "-DEMERALD",
             "-mthumb", "-mthumb-interwork", "-mabi=apcs-gnu", "-mtune=arm7tdmi", "-march=armv4t", "-std=gnu17",
             "-iquote", str(engine / "include"), "-iquote", str(engine / "src"),
             "-x", "c", "-", "-o", obj_path],
            input=probe_src, text=True, capture_output=True,
        )
        if res.returncode != 0:
            raise RuntimeError(f"DWARF layout probe failed:\n{res.stderr[:1200]}")
        dump = subprocess.run(
            [readelf, "--debug-dump=info", obj_path],
            text=True, capture_output=True, check=True,
        ).stdout
    finally:
        if os.path.exists(obj_path):
            os.unlink(obj_path)

    # Parse all DIE nodes
    parts = re.split(r"(?m)^ <(\d+)><([0-9a-f]+)>: Abbrev Number: \d+ \((DW_TAG_\w+)\)", dump)
    nodes = []
    type_by_addr: dict[str, tuple[str, dict]] = {}
    for i in range(1, len(parts), 4):
        depth, addr, tag, body = int(parts[i]), parts[i + 1], parts[i + 2], parts[i + 3]
        attrs = {}
        for m in re.finditer(r"^\s+<[0-9a-f]+>\s+(DW_AT_\w+)\s*:\s*(.+)$", body, re.M):
            attrs[m.group(1)] = m.group(2).strip()
        nodes.append((depth, addr, tag, attrs))
        type_by_addr[addr] = (tag, attrs)

    def clean_name(v: str | None) -> str:
        if not v:
            return ""
        return v.rsplit(":", 1)[-1].strip() if "):" in v else v.strip()

    def resolve_type_info(ref: str) -> tuple[int, bool, int | None]:
        """Return (byte_size, is_signed, array_elem_size_or_None)."""
        seen = set()
        cur = ref.strip("<>").removeprefix("0x")
        while cur and cur not in seen and cur in type_by_addr:
            seen.add(cur)
            tag, a = type_by_addr[cur]
            if tag == "DW_TAG_pointer_type":
                return (4, False, None)
            if tag == "DW_TAG_base_type":
                sz = int(a.get("DW_AT_byte_size", "4"))
                enc = a.get("DW_AT_encoding", "")
                signed = "signed" in enc and "unsigned" not in enc
                return (sz, signed, None)
            if tag == "DW_TAG_enumeration_type":
                sz = int(a.get("DW_AT_byte_size", "4"))
                return (sz, False, None)
            if tag == "DW_TAG_array_type":
                et = a.get("DW_AT_type", "")
                esz, esigned, _ = resolve_type_info(et)
                return (esz, esigned, esz)
            if tag == "DW_TAG_structure_type" and "DW_AT_byte_size" in a:
                return (int(a["DW_AT_byte_size"]), False, None)
            nxt = a.get("DW_AT_type", "")
            cur = nxt.strip("<>").removeprefix("0x") if nxt else ""
        return (4, False, None)

    structs: dict[str, dict] = {}
    enums: dict[str, dict[int, str]] = {}
    enum_values: dict[str, dict[str, int]] = {}

    i = 0
    while i < len(nodes):
        depth, addr, tag, attrs = nodes[i]
        if tag == "DW_TAG_structure_type" and "DW_AT_byte_size" in attrs:
            sname = clean_name(attrs.get("DW_AT_name"))
            if sname in wanted_structs:
                sz = int(attrs["DW_AT_byte_size"])
                fields = {}
                j = i + 1
                while j < len(nodes) and nodes[j][0] > depth:
                    fd, _, ftag, fattrs = nodes[j]
                    if fd == depth + 1 and ftag == "DW_TAG_member":
                        fname = clean_name(fattrs.get("DW_AT_name"))
                        if fname:
                            loc = fattrs.get("DW_AT_data_member_location")
                            bloc = fattrs.get("DW_AT_data_bit_offset")
                            bsz = fattrs.get("DW_AT_bit_size")
                            tsz, signed, elem_sz = resolve_type_info(fattrs.get("DW_AT_type", ""))
                            fields[fname] = {
                                "byte_off": int(loc) if loc and loc.isdigit() else None,
                                "bit_off": int(bloc) if bloc and bloc.isdigit() else None,
                                "bit_size": int(bsz) if bsz and bsz.isdigit() else None,
                                "byte_size": tsz,
                                "signed": signed,
                                "elem_size": elem_sz,
                            }
                    j += 1
                structs[sname] = {"size": sz, "fields": fields}
        elif tag == "DW_TAG_enumeration_type":
            ename = clean_name(attrs.get("DW_AT_name"))
            if ename in wanted_enums:
                em: dict[int, str] = {}
                ev: dict[str, int] = {}
                j = i + 1
                while j < len(nodes) and nodes[j][0] > depth:
                    fd, _, ftag, fattrs = nodes[j]
                    if fd == depth + 1 and ftag == "DW_TAG_enumerator":
                        k = clean_name(fattrs.get("DW_AT_name"))
                        v = fattrs.get("DW_AT_const_value", "")
                        if k and re.fullmatch(r"-?\d+", v):
                            iv = int(v)
                            if iv not in em:
                                em[iv] = k
                            elif ename == "Item" and re.fullmatch(r"ITEM_(?:TM|HM)\d+", em[iv]) and k.startswith(("ITEM_TM_", "ITEM_HM_")):
                                em[iv] = k
                            ev[k] = iv
                    j += 1
                if em:
                    enums[ename] = em
                    enum_values[ename] = ev
        i += 1

    return structs, enums, enum_values


class CompiledROM:
    """Read compiled tables directly from pokeemerald.gba using pokeemerald.elf symbols."""

    def __init__(self, engine: Path, rom_path: Path, elf_path: Path):
        self.engine = engine.resolve()
        self.rom_path = rom_path.resolve()
        self.elf_path = elf_path.resolve()
        self.rom = self.rom_path.read_bytes()
        self.rom_sha256 = sha256(self.rom).hexdigest()
        self.elf_sha256 = sha256(self.elf_path.read_bytes()).hexdigest()

        self.bin_dir = find_toolchain_bin(self.engine)
        self.charmap = load_charmap(self.engine)
        self.structs, self.enums, self.enum_values = parse_dwarf_layouts(self.engine, self.bin_dir)
        self.symbols = self._load_symbols()

    def _load_symbols(self) -> dict[str, tuple[int, int]]:
        nm = str(self.bin_dir / "arm-none-eabi-nm")
        res = subprocess.run([nm, "-S", str(self.elf_path)], text=True, capture_output=True, check=True)
        syms: dict[str, tuple[int, int]] = {}
        lto_candidates: dict[str, set[tuple[int, int]]] = defaultdict(set)
        for line in res.stdout.splitlines():
            parts = line.split()
            if len(parts) == 4:
                addr, size, _, name = parts
                val = (int(addr, 16), int(size, 16))
                syms[name] = val
            elif len(parts) == 3:
                addr, _, name = parts
                val = (int(addr, 16), 0)
                if name not in syms:
                    syms[name] = val
            else:
                continue
            m_lto = re.fullmatch(r"(.+)\.lto_priv\.\d+", name)
            if m_lto:
                lto_candidates[m_lto.group(1)].add(syms[name])
        # Release builds with LTO emit static tables under `name.lto_priv.N`.
        for base_name, vals in lto_candidates.items():
            if base_name not in syms and len(vals) == 1:
                syms[base_name] = next(iter(vals))
        return syms

    def sym_off(self, name: str) -> tuple[int, int]:
        if name not in self.symbols:
            raise KeyError(f"Symbol {name} not found in {self.elf_path}")
        addr, size = self.symbols[name]
        if addr < ROM_BASE:
            raise ValueError(f"Symbol {name} at 0x{addr:08x} is not in ROM")
        return addr - ROM_BASE, size

    def read_field(self, sname: str, base_off: int, fname: str) -> int:
        f = self.structs[sname]["fields"][fname]
        if f["bit_off"] is not None:
            bo = f["bit_off"]
            bs = f["bit_size"]
            byte_start = base_off + (bo // 8)
            bit_shift = bo % 8
            nbytes = (bit_shift + bs + 7) // 8
            raw = int.from_bytes(self.rom[byte_start : byte_start + nbytes], "little")
            val = (raw >> bit_shift) & ((1 << bs) - 1)
            if f["signed"] and (val & (1 << (bs - 1))):
                val -= (1 << bs)
            return val
        off = base_off + f["byte_off"]
        sz = f["byte_size"]
        return int.from_bytes(self.rom[off : off + sz], "little", signed=f["signed"])

    def read_array_field(self, sname: str, base_off: int, fname: str, count: int) -> list[int]:
        f = self.structs[sname]["fields"][fname]
        off = base_off + f["byte_off"]
        esz = f["elem_size"] or f["byte_size"]
        return [
            int.from_bytes(self.rom[off + i * esz : off + (i + 1) * esz], "little", signed=f["signed"])
            for i in range(count)
        ]

    def decode_gba_string(self, off: int, max_len: int = 512) -> str:
        if off < 0 or off >= len(self.rom):
            return ""
        out = []
        i = off
        end = min(len(self.rom), off + max_len)
        while i < end:
            b = self.rom[i]
            i += 1
            if b == 0xFF:
                break
            if b == 0xFC:
                # Control code: skip command + parameters
                if i < end:
                    cmd = self.rom[i]
                    i += 1
                    skip = {1: 1, 2: 1, 3: 1, 4: 3, 6: 1, 8: 1, 0x0C: 1, 0x0D: 1, 0x10: 2, 0x13: 1, 0x14: 1}.get(cmd, 0)
                    i += skip
                continue
            if b == 0xFD:
                # Placeholder token
                if i < end:
                    tok = self.rom[i]
                    i += 1
                    out.append({1: "Player", 6: "Rival"}.get(tok, ""))
                continue
            out.append(self.charmap.get(b, ""))
        raw = "".join(out)
        # Rejoin hyphenated words wrapped across GBA line breaks (e.g. "snow-and-\nwind" -> "snow-and-wind")
        # while preserving intentional suspended hyphens followed by spaces (e.g. "Water- and Bug-type").
        raw = re.sub(r"(?<=\w)-\n+(?=\w)", "-", raw)
        return re.sub(r"\s+", " ", raw).strip()

    def read_str_ptr(self, sname: str, base_off: int, fname: str) -> str:
        ptr = self.read_field(sname, base_off, fname)
        if ptr < ROM_BASE or ptr >= ROM_BASE + len(self.rom):
            return ""
        return self.decode_gba_string(ptr - ROM_BASE)

    def read_inline_str(self, sname: str, base_off: int, fname: str, max_len: int = 32) -> str:
        f = self.structs[sname]["fields"][fname]
        return self.decode_gba_string(base_off + f["byte_off"], max_len=max_len)

    def read_str_field(self, sname: str, base_off: int, fname: str, max_len: int = 64) -> str:
        """Read a string field whether it is a `const u8 *` pointer or an inline `u8[]`."""
        f = self.structs[sname]["fields"][fname]
        if f["elem_size"] is None:
            return self.read_str_ptr(sname, base_off, fname)
        return self.read_inline_str(sname, base_off, fname, max_len=max_len)

    def load_trainer_id_map(self) -> dict[str, int]:
        """Resolve all `#define TRAINER_* <int>` constants via the C preprocessor."""
        gcc = str(self.bin_dir / "arm-none-eabi-gcc")
        res = subprocess.run(
            [gcc, "-E", "-dM", "-DMODERN=1", "-DTESTING=0", "-DEMERALD",
             "-iquote", str(self.engine / "include"), "-x", "c", "-"],
            input='#include "constants/opponents.h"\n',
            text=True, capture_output=True, check=True,
        )
        raw_defs: dict[str, str] = {}
        for line in res.stdout.splitlines():
            m = re.match(r"^#define\s+(TRAINER_\w+)\s+(.+)$", line)
            if m:
                raw_defs[m.group(1)] = m.group(2).strip()
        resolved: dict[str, int] = {}
        for name, expr in raw_defs.items():
            if re.fullmatch(r"\d+|0x[0-9a-fA-F]+", expr):
                resolved[name] = int(expr, 0)
        # Second pass for simple alias/sum expressions
        for _ in range(3):
            for name, expr in raw_defs.items():
                if name in resolved:
                    continue
                sub = re.sub(r"\b(TRAINER_\w+)\b", lambda m: str(resolved[m.group(1)]) if m.group(1) in resolved else m.group(0), expr)
                if re.fullmatch(r"[\d\s+\-()xXa-fA-F]+", sub):
                    try:
                        resolved[name] = int(eval(sub, {"__builtins__": {}}, {}))
                    except Exception:
                        pass
        return resolved

    def read_natures(self) -> dict[int, str]:
        off, size = self.sym_off("gNaturesInfo")
        ssz = self.structs["NatureInfo"]["size"]
        assert size % ssz == 0, (size, ssz)
        res = {}
        for idx in range(size // ssz):
            base = off + idx * ssz
            res[idx] = self.read_str_field("NatureInfo", base, "name")
        return res

    # -----------------------------------------------------------------------
    # Compiled table readers
    # -----------------------------------------------------------------------

    def read_type_chart(self) -> dict[int, dict[int, float]]:
        off, size = self.sym_off("gTypeEffectivenessTable")
        # 21x21 table of uq4_12_t (u16 or u32)
        n = 21
        elem_sz = size // (n * n)
        assert elem_sz in (2, 4) and elem_sz * n * n == size, (size, elem_sz)
        fmt = "<H" if elem_sz == 2 else "<I"
        chart = {}
        for atk in range(n):
            row = {}
            for df in range(n):
                val = struct.unpack_from(fmt, self.rom, off + (atk * n + df) * elem_sz)[0]
                row[df] = round(val / 4096.0, 2)
            chart[atk] = row
        return chart

    def read_abilities(self) -> dict[int, dict]:
        off, size = self.sym_off("gAbilitiesInfo")
        ssz = self.structs["AbilityInfo"]["size"]
        assert size % ssz == 0, (size, ssz)
        count = size // ssz
        enum_names = self.enums.get("Ability", {})
        res = {}
        for idx in range(1, count):
            base = off + idx * ssz
            cname = enum_names.get(idx, f"ABILITY_{idx}")
            name = self.read_inline_str("AbilityInfo", base, "name", max_len=20)
            desc = self.read_str_ptr("AbilityInfo", base, "description")
            res[idx] = {"id": cname, "index": idx, "name": name, "description": desc}
        return res

    def read_moves(self) -> dict[int, dict]:
        off, size = self.sym_off("gMovesInfo")
        ssz = self.structs["MoveInfo"]["size"]
        assert size % ssz == 0, (size, ssz)
        count = size // ssz
        move_enum = self.enums.get("Move", {})
        type_enum = self.enums.get("Type", {})
        cat_enum = self.enums.get("DamageCategory", {})
        eff_enum = self.enums.get("BattleMoveEffects", {})
        cat_labels = {
            "DAMAGE_CATEGORY_PHYSICAL": "Physical",
            "DAMAGE_CATEGORY_SPECIAL": "Special",
            "DAMAGE_CATEGORY_STATUS": "Status",
        }
        res = {}
        for idx in range(1, count):
            base = off + idx * ssz
            cname = move_enum.get(idx, f"MOVE_{idx}")
            t_id = self.read_field("MoveInfo", base, "type")
            c_id = self.read_field("MoveInfo", base, "category")
            e_id = self.read_field("MoveInfo", base, "effect")
            res[idx] = {
                "index": idx,
                "id": cname,
                "name": self.read_str_ptr("MoveInfo", base, "name"),
                "description": self.read_str_ptr("MoveInfo", base, "description"),
                "type_const": type_enum.get(t_id, f"TYPE_{t_id}"),
                "category": cat_labels.get(cat_enum.get(c_id, ""), "Status"),
                "effect": eff_enum.get(e_id, f"EFFECT_{e_id}"),
                "power": self.read_field("MoveInfo", base, "power"),
                "accuracy": self.read_field("MoveInfo", base, "accuracy"),
                "pp": self.read_field("MoveInfo", base, "pp"),
                "priority": self.read_field("MoveInfo", base, "priority"),
            }
        return res

    def read_items(self) -> dict[int, dict]:
        off, size = self.sym_off("gItemsInfo")
        ssz = self.structs["ItemInfo"]["size"]
        assert size % ssz == 0, (size, ssz)
        count = size // ssz
        item_enum = self.enums.get("Item", {})
        pocket_enum = self.enums.get("Pocket", {})
        res = {}
        for idx in range(1, count):
            base = off + idx * ssz
            cname = item_enum.get(idx, f"ITEM_{idx}")
            p_id = self.read_field("ItemInfo", base, "pocket")
            res[idx] = {
                "index": idx,
                "id": cname,
                "name": self.read_str_field("ItemInfo", base, "name", max_len=24),
                "price": self.read_field("ItemInfo", base, "price"),
                "pocket": pocket_enum.get(p_id, f"POCKET_{p_id}"),
                "description": self.read_str_field("ItemInfo", base, "description"),
                "secondary_id": self.read_field("ItemInfo", base, "secondaryId"),
            }
        return res

    def read_species_entry(self, sp_id: int) -> dict:
        off, size = self.sym_off("gSpeciesInfo")
        ssz = self.structs["SpeciesInfo"]["size"]
        assert size % ssz == 0, (size, ssz)
        base = off + sp_id * ssz
        type_enum = self.enums.get("Type", {})
        types = [type_enum.get(t, f"TYPE_{t}") for t in self.read_array_field("SpeciesInfo", base, "types", 2)]
        abilities = self.read_array_field("SpeciesInfo", base, "abilities", 3)
        egg_groups = self.read_array_field("SpeciesInfo", base, "eggGroups", 2)

        # Compiled level-up learnset from ROM pointer
        lu_ptr = self.read_field("SpeciesInfo", base, "levelUpLearnset")
        lu_moves = []
        if ROM_BASE <= lu_ptr < ROM_BASE + len(self.rom):
            l_off = lu_ptr - ROM_BASE
            lsz = self.structs["LevelUpMove"]["size"]
            for k in range(256):
                mv = self.read_field("LevelUpMove", l_off + k * lsz, "move")
                lv = self.read_field("LevelUpMove", l_off + k * lsz, "level")
                if mv == 0xFFFF or (mv == 0 and lv == 0):
                    break
                lu_moves.append((lv, mv))

        # Compiled teachable learnset (u16[] terminated by 0xFFFF / MOVE_UNAVAILABLE)
        tl_ptr = self.read_field("SpeciesInfo", base, "teachableLearnset")
        tl_moves = []
        if ROM_BASE <= tl_ptr < ROM_BASE + len(self.rom):
            t_off = tl_ptr - ROM_BASE
            for k in range(512):
                mv = struct.unpack_from("<H", self.rom, t_off + k * 2)[0]
                if mv == 0xFFFF or mv == 0:
                    break
                tl_moves.append(mv)

        return {
            "species_id": sp_id,
            "name": self.read_inline_str("SpeciesInfo", base, "speciesName", max_len=20),
            "category": self.read_inline_str("SpeciesInfo", base, "categoryName", max_len=24),
            "description": self.read_str_ptr("SpeciesInfo", base, "description"),
            "stats": {
                "hp": self.read_field("SpeciesInfo", base, "baseHP"),
                "atk": self.read_field("SpeciesInfo", base, "baseAttack"),
                "def": self.read_field("SpeciesInfo", base, "baseDefense"),
                "spa": self.read_field("SpeciesInfo", base, "baseSpAttack"),
                "spd": self.read_field("SpeciesInfo", base, "baseSpDefense"),
                "spe": self.read_field("SpeciesInfo", base, "baseSpeed"),
            },
            "types": types,
            "abilities": abilities,
            "catch_rate": self.read_field("SpeciesInfo", base, "catchRate"),
            "item_common_id": self.read_field("SpeciesInfo", base, "itemCommon"),
            "item_rare_id": self.read_field("SpeciesInfo", base, "itemRare"),
            "exp_yield": self.read_field("SpeciesInfo", base, "expYield"),
            "growth_rate_id": self.read_field("SpeciesInfo", base, "growthRate"),
            "egg_group_ids": egg_groups,
            "level_up": lu_moves,
            "teachable": tl_moves,
        }

    def read_mart(self, sym_name: str) -> list[int]:
        off, size = self.sym_off(sym_name)
        items = []
        max_n = (size // 2) if size > 0 else 64
        for i in range(max_n):
            v = struct.unpack_from("<H", self.rom, off + i * 2)[0]
            if v == 0:
                break
            items.append(v)
        return items

    def read_trainer_classes(self) -> dict[int, dict]:
        sym = "gTrainerClasses" if "gTrainerClasses" in self.symbols else "gTrainerClassesInfo"
        if sym not in self.symbols:
            return {}
        off, size = self.sym_off(sym)
        ssz = self.structs["TrainerClass"]["size"]
        assert size % ssz == 0, (size, ssz)
        res = {}
        for idx in range(size // ssz):
            base = off + idx * ssz
            res[idx] = {
                "name": self.read_str_field("TrainerClass", base, "name", max_len=16),
                "money": self.read_field("TrainerClass", base, "money"),
            }
        return res

    def read_trainer(self, tid_num: int, difficulty: str = "DIFFICULTY_NORMAL") -> dict | None:
        off, size = self.sym_off("gTrainers")
        ssz = self.structs["Trainer"]["size"]
        diff_enum = self.enums.get("DifficultyLevel", {})
        diff_by_name = {v: k for k, v in diff_enum.items()}
        diff_count = diff_by_name.get("DIFFICULTY_COUNT", 3)
        diff_idx = diff_by_name.get(difficulty, 1)
        total_slots = size // ssz
        per_diff = total_slots // diff_count if diff_count > 0 and total_slots % diff_count == 0 else total_slots
        if tid_num < 0 or tid_num >= per_diff:
            return None
        base = off + (diff_idx * per_diff + tid_num) * ssz
        psize = self.read_field("Trainer", base, "partySize")
        pptr = self.read_field("Trainer", base, "party")
        tclass = self.read_field("Trainer", base, "trainerClass")
        pic_id = self.read_field("Trainer", base, "trainerPic")
        btype = self.read_field("Trainer", base, "battleType")
        is_double = (btype == 1)  # TRAINER_BATTLE_TYPE_DOUBLES
        items = [x for x in self.read_array_field("Trainer", base, "items", 4) if x != 0]
        ai_flags = self.read_field("Trainer", base, "aiFlags")
        tname = self.read_str_field("Trainer", base, "trainerName", max_len=16)

        party = []
        if psize > 0 and ROM_BASE <= pptr < ROM_BASE + len(self.rom):
            poff = pptr - ROM_BASE
            msz = self.structs["TrainerMon"]["size"]
            for i in range(psize):
                mb = poff + i * msz
                mvs = [x for x in self.read_array_field("TrainerMon", mb, "moves", 4) if x != 0]
                ev_ptr = self.read_field("TrainerMon", mb, "ev")
                evs = None
                if ROM_BASE <= ev_ptr < ROM_BASE + len(self.rom):
                    eo = ev_ptr - ROM_BASE
                    evs = list(self.rom[eo : eo + 6])
                raw_iv = self.read_field("TrainerMon", mb, "iv")
                # TRAINER_PARTY_IVS(hp, atk, def, speed, spatk, spdef)
                iv_tuple = (
                    (raw_iv >> 0) & 31,
                    (raw_iv >> 5) & 31,
                    (raw_iv >> 10) & 31,
                    (raw_iv >> 20) & 31,
                    (raw_iv >> 25) & 31,
                    (raw_iv >> 15) & 31,
                )
                party.append({
                    "species_id": self.read_field("TrainerMon", mb, "species"),
                    "level": self.read_field("TrainerMon", mb, "lvl"),
                    "held_item_id": self.read_field("TrainerMon", mb, "heldItem"),
                    "ability_id": self.read_field("TrainerMon", mb, "ability"),
                    "nature_id": self.read_field("TrainerMon", mb, "nature"),
                    "iv_raw": raw_iv,
                    "ivs": iv_tuple,
                    "evs": evs,
                    "move_ids": mvs,
                })
        return {
            "trainer_id_num": tid_num,
            "name": tname,
            "class_id": tclass,
            "pic_id": pic_id,
            "is_double": is_double,
            "item_ids": items,
            "ai_flags": ai_flags,
            "party": party,
        }

    def read_frontier_brain_info(self) -> list[int]:
        """Return the 7 compiled Frontier Brain trainerIds from gFrontierBrainInfo[]."""
        off, size = self.sym_off("gFrontierBrainInfo")
        ssz = self.structs["FrontierBrain"]["size"]
        assert size == 7 * ssz, (size, ssz)
        return [self.read_field("FrontierBrain", off + i * ssz, "trainerId") for i in range(7)]

    def read_frontier_brains_mons(self) -> list[tuple[list[dict], list[dict]]]:
        """Read compiled sFrontierBrainsMons[7][2][3] directly from ROM."""
        off, size = self.sym_off("sFrontierBrainsMons")
        msz = self.structs["FrontierBrainMonProbe"]["size"]
        assert size == 7 * 2 * 3 * msz, (size, msz)
        out = []
        for fac in range(7):
            tiers = []
            for tier in range(2):
                mons = []
                for slot in range(3):
                    base = off + ((fac * 2 + tier) * 3 + slot) * msz
                    mons.append({
                        "species_id": self.read_field("FrontierBrainMonProbe", base, "species"),
                        "held_item_id": self.read_field("FrontierBrainMonProbe", base, "heldItem"),
                        "fixed_iv": self.read_field("FrontierBrainMonProbe", base, "fixedIV"),
                        "nature_id": self.read_field("FrontierBrainMonProbe", base, "nature"),
                        "evs": self.read_array_field("FrontierBrainMonProbe", base, "evs", 6),
                        "move_ids": [m for m in self.read_array_field("FrontierBrainMonProbe", base, "moves", 4) if m != 0],
                    })
                tiers.append(mons)
            out.append((tiers[0], tiers[1]))
        return out
