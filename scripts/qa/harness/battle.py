"""The fair-player target battle policy, driven through the native single-battle UI."""
from itertools import permutations
import re
from struct import iter_unpack, pack, unpack, unpack_from

from common import require
from forecast import Forecast, post_hit
from guide.rom import load_charmap, parse_dwarf_layouts
from native import KEYS, NativeGame

# Pinned Meridian APCS layout. Pokemon and the species/move tables are also
# checked against the build's headers and symbols.
BATTLE_MON_SIZE = 140
HEAL_ITEMS = ((32, 999), (31, 999), (30, 120), (29, 60), (28, 20))
ITEM_NAMES = {
    1: "Poke Ball", 2: "Great Ball", 3: "Ultra Ball", 7: "Net Ball",
    28: "Potion", 29: "Super Potion", 30: "Hyper Potion", 31: "Max Potion",
    32: "Full Restore", 33: "Revive", 43: "Antidote", 44: "Paralyze Heal",
    45: "Burn Heal", 46: "Ice Heal", 47: "Awakening", 48: "Full Heal",
}
SOUND_MOVES = {
    45, 47, 48, 103, 173, 195, 253, 304, 319, 320, 336,
    405, 448, 496, 497, 555, 574, 586,
}
SUBSTRUCT_ORDERS = tuple(permutations(range(4)))

DESIRABLE_MOVES = {
    352: 85,  # Water Pulse (Froakie Lv14!)
    594: 82,  # Water Shuriken
    400: 85,  # Night Slash
    453: 75,  # Aqua Jet
    710: 95,  # Liquidation
    57:  95,  # Surf
    58:  95,  # Ice Beam
    75:  70,  # Razor Leaf
    44:  70,  # Bite
    242: 88,  # Crunch
    202: 82,  # Giga Drain
    452: 95,  # Wood Hammer
    89:  98,  # Earthquake
    402: 85,  # Seed Bomb
    488: 72,  # Flame Charge
    60:  75,  # Psybeam
    473: 88,  # Psyshock
    53:  95,  # Flamethrower
    595: 88,  # Mystical Fire
    94:  95,  # Psychic
    292: 76,  # Arm Thrust
    395: 78,  # Force Palm
    282: 80,  # Knock Off
    280: 85,  # Brick Break
    370: 96,  # Close Combat
    183: 74,  # Mach Punch
    523: 75,  # Bulldoze
    667: 95,  # High Horsepower
    484: 90,  # Heavy Slam
    317: 72,  # Rock Tomb
    157: 88,  # Rock Slide
    408: 88,  # Power Gem
    209: 75,  # Spark
    435: 90,  # Discharge
    85:  95,  # Thunderbolt
    521: 80,  # Volt Switch
    17:  72,  # Wing Attack
    332: 75,  # Aerial Ace
    403: 85,  # Air Slash
    413: 94,  # Brave Bird
    34:  85,  # Body Slam
    664: 80,  # Sparkling Aria / high base
    362: 76,  # Brine
    420: 72,  # Ice Shard
    333: 82,  # Icicle Spear
    556: 88,  # Icicle Crash
    442: 88,  # Iron Head
    247: 86,  # Shadow Ball
    399: 86,  # Dark Pulse
}

GOOD_MOVES = dict(DESIRABLE_MOVES)
GOOD_MOVES.pop(710, None)
GOOD_MOVES.pop(667, None)
GOOD_MOVES.update({
    664: 95,  # Liquidation
    630: 95,  # High Horsepower
    766: 98,  # Headlong Rush
    351: 78,  # Shock Wave
    422: 80,  # Thunder Fang
    424: 78,  # Fire Fang
    423: 78,  # Ice Fang
    246: 74,  # Ancient Power
    330: 88,  # Muddy Water
    414: 95,  # Earth Power
    36:  76,  # Take Down
    23:  72,  # Stomp
    70:  76,  # Strength
    523: 78,  # Bulldoze
    280: 86,  # Brick Break
    315: 90,  # Overheat
    53:  95,  # Flamethrower
    58:  96,  # Ice Beam
    57:  96,  # Surf
    352: 86,  # Water Pulse
    332: 76,  # Aerial Ace
    17:  74,  # Wing Attack
    341: 74,  # Mud Shot
    292: 78,  # Arm Thrust
    395: 78,  # Force Palm
    282: 82,  # Knock Off
    44:  72,  # Bite
    242: 84,  # Crunch
    75:  74,  # Razor Leaf
    453: 74,  # Aqua Jet
    60:  76,  # Psybeam
    473: 88,  # Psyshock
    94:  95,  # Psychic
})

GOOD_MOVES.update({
    85: 98,   # Thunderbolt
    435: 94,  # Discharge
    58: 98,   # Ice Beam
    573: 94,  # Freeze-Dry
    202: 92,  # Giga Drain
    412: 96,  # Energy Ball
    438: 98,  # Power Whip
    452: 96,  # Wood Hammer
    89: 99,   # Earthquake
    57: 96,   # Surf
    127: 92,  # Waterfall
    503: 94,  # Scald
    399: 92,  # Dark Pulse
    247: 92,  # Shadow Ball
    370: 98,  # Close Combat
    413: 98,  # Brave Bird
    406: 94,  # Dragon Pulse
    218: 88,  # Return
    332: 80,  # Aerial Ace
    351: 82,  # Shock Wave
    280: 88,  # Brick Break
})


class BattleGame(NativeGame):
    def run(self, frames, key=0):
        self.emu.command(f"run {key:x} {frames}")

    def press(self, key, count, pause):
        self.emu.command(f"press {KEYS[key]:x} {count} {pause}")

    def tap(self, key, delay=28):
        self.press(key, 1, delay)

    def read(self, address, width):
        return self.emu.read(self.addr(address) if isinstance(address, str) else address, width)

    def u(self, address, width=1):
        return int.from_bytes(self.read(address, width), "little")

    def game(self):
        return self.u(self.addr("gMain") + self.fmt.field("Main", "callback2")[0], 4) & ~1

    def battle(self):
        return bool(self.u(self.addr("gMain") + 0x439) & 2)

    def state(self):
        return self.where(), hex(self.game()), self.battle()

    def controller(self):
        return self.u("gBattlerControllerFuncs", 4) & ~1

    def party_pointer(self, own):
        return self.u("gPlayerPartyPtr" if own else "gEnemyPartyPtr", 4)

    def party_stats(self, own=True):
        start = self.party_pointer(own)
        return [unpack("<BxHH", self.emu.read(start + i * 100 + 84, 6)) for i in range(6)]

    def nickname(self, charmap, own, slot):
        name = self.emu.read(self.party_pointer(own) + slot * 100 + 8, 10).split(b"\xff")[0]
        return "".join(charmap.get(byte, "?") for byte in name)

    def pocket(self, slot):
        address = self.addr("gBagPockets") + 8 * slot
        pointer, size = self.u(address, 4), self.u(address + 4, 2) & 1023
        key = self.u(self.u("gSaveBlock2Ptr", 4) + self.fmt.field("SaveBlock2", "encryptionKey")[0], 2)
        return [(item, count ^ key) for item, count in iter_unpack("<HH", self.emu.read(pointer, size * 4)) if item]

    def bag(self):
        key = self.u(self.u("gSaveBlock2Ptr", 4) + self.fmt.field("SaveBlock2", "encryptionKey")[0], 4)
        money = self.u(self.u("gSaveBlock1Ptr", 4) + self.fmt.field("SaveBlock1", "money")[0], 4)
        return {
            "items": {ITEM_NAMES.get(item, str(item)): count for item, count in self.pocket(0)},
            "balls": {ITEM_NAMES.get(item, str(item)): count for item, count in self.pocket(1)},
            "funds": money ^ key,
        }

    def choose_party_slot(self, target):
        for _ in range(12):
            cursor = self.u(self.addr("gPartyMenu") + 9)
            if cursor == target:
                return
            if cursor == 0:
                key = "right"
            elif target == 0:
                key = "left"
            else:
                key = "down" if cursor < target else "up"
            self.tap(key, delay=30)
        raise ValueError(f"Cannot select party slot {target}: {self.state()}")


class BattleDriver:
    def __init__(self, build, fmt, ace, answer_types):
        self.build = build
        self.addr = build.address
        self.charmap = load_charmap(build.engine)
        self.exp_share_flag = next(flag for flag, names in fmt.flag_names.items()
                                   if "FLAG_MERIDIAN_EXP_SHARE" in names)
        self.ace = ace
        self.answer_types = set(answer_types)
        self.weather = 0
        self.opponent_has_reserve = False
        self.setup_moves = set()
        self.move_names = {int(value): name for name, value in re.findall(
            r"\bMOVE_(\w+)\s*=\s*(\d+)\b", (build.engine / "include/constants/moves.h").read_text()
        )}
        structures, _, _ = parse_dwarf_layouts(build.engine, build.tools)
        self.species = structures["SpeciesInfo"]
        require(structures["MoveInfo"]["size"] == 64 and fmt.layout["Pokemon"]["size"] == 100
                and build.symbol("gBattleMons")[1] == 4 * BATTLE_MON_SIZE,
                "The battle ABI changed. Check the driver and forecast offsets before running trials.")
        self.action_addresses = {address for address, _, _ in build.matching_symbols("HandleInputChooseAction")}
        require(self.action_addresses, "The ELF has no action-selection callback")
        self.evolution = {self.addr(name) for name in (
            "CB2_BeginEvolutionScene", "CB2_EvolutionSceneLoadGraphics", "CB2_EvolutionSceneUpdate"
        )}

    def rom(self, addr, size):
        offset = addr - 0x08000000
        require(0 <= offset <= len(self.build.image) - size, f"ROM read out of range: {addr:#x}")
        return self.build.image[offset:offset + size]

    def party(self, g):
        return [(g.nickname(self.charmap, True, i), lv, hp, max_hp)
                for i, (lv, hp, max_hp) in enumerate(g.party_stats()) if lv]

    def reserve(self, g, slot):
        record = g.emu.read(g.party_pointer(True) + 100 * slot, 100)
        personality, owner = unpack_from("<II", record)
        chunks = b"".join(pack("<I", word ^ personality ^ owner)
                          for word, in iter_unpack("<I", record[32:80]))
        order = SUBSTRUCT_ORDERS[personality % 24]
        species = unpack_from("<H", chunks, 12 * order.index(0))[0] & 0x7ff
        types_address = (self.addr("gSpeciesInfo") + species * self.species["size"]
                         + self.species["fields"]["types"]["byte_off"])
        move_offset = 12 * order.index(1)
        moves = tuple(word & 0x7ff for word in unpack_from("<4H", chunks, move_offset))
        level, hp, maximum, attack, defense, speed, sp_attack, sp_defense = unpack_from("<Bx7H", record, 84)
        return dict(hp=hp, maximum=maximum, level=level, moves=moves, pp=chunks[move_offset+8:move_offset+12],
                    types=self.rom(types_address, 2), ability=0, status=unpack_from("<I", record, 80)[0],
                    attack=(attack, sp_attack), defense=(defense, sp_defense), speed=speed)

    def read_active(self, g, side):
        raw = g.emu.read(self.addr("gBattleMons") + BATTLE_MON_SIZE * side, BATTLE_MON_SIZE)
        a, d, spe, sa, sd = unpack_from("<5H", raw, 2)
        stages = [(2 + max(0, stat - 6)) / (2 + max(0, 6 - stat)) for stat in raw[24:30]]
        hp, level, _, maximum = unpack_from("<HBBH", raw, 42)
        state = dict(hp=hp, level=level, maximum=maximum, accuracy=raw[30]-6, evasion=raw[31]-6,
                     attack_stage=raw[25]-6, defense_stage=raw[26]-6, speed=spe * stages[3],
                     attack=(a * stages[1], sa * stages[4]), defense=(d * stages[2], sd * stages[5]),
                     status=unpack_from("<I", raw, 80)[0], ability=unpack_from("<H", raw, 32)[0],
                     types=raw[34:37], moves=unpack_from("<4H", raw, 12), pp=raw[37:41])
        state["speed"] = self.effective_speed(state, g.u("gBattleWeather", 2))
        return state

    def reserve_state(self, g, slot):
        member = self.reserve(g, slot)
        member.update(accuracy=0, evasion=0, speed=self.effective_speed(member, self.weather))
        return member

    def efficacy(self, element, target_types):
        chart = self.addr("gTypeEffectivenessTable")
        factor = 1.0
        for kind in set(target_types):
            if 0 <= kind < 21:
                factor *= unpack("<I", self.rom(chart + 4 * (21 * element + kind), 4))[0] / 4096
        return factor

    def move_record(self, move):
        return self.rom(self.addr("gMovesInfo") + 64 * move + 8, 32)

    def flinch_chance(self, record):
        count = record[13] >> 5
        ptr = unpack_from("<I", record, 28)[0]
        for i in range(count):
            effect = self.rom(ptr + 12 * i, 12)
            if effect[0] == 9:
                return (effect[5] or 100) / 100
        return 0.0

    @staticmethod
    def effective_speed(mon, weather):
        speed = mon["speed"] * (0.5 if mon["status"] & 0x40 else 1)
        if (weather & 0xE and mon["ability"] == 33) or (weather & 0x30 and mon["ability"] == 34):
            speed *= 2
        return int(speed)

    def move_accuracy(self, move, user, target, aux):
        accuracy = aux & 127
        if not accuracy or user["ability"] == 99 or target["ability"] == 99:
            return 1.0
        flags = unpack_from("<I", self.move_record(move), 16)[0]
        evasion = 0 if flags & 2 or user["ability"] == 51 else target.get("evasion", 0)
        stage = max(-6, min(6, user.get("accuracy", 0) - evasion))
        return min(1.0, accuracy / 100 * (3 + max(0, stage)) / (3 + max(0, -stage)))

    def move_damage(self, move, user, target):
        if not move:
            return (0, 0, 0.0)
        details, aux = unpack("<II", self.rom(self.addr("gMovesInfo") + 64 * move + 8, 8))
        kind, category, power = (details >> 16) & 31, (details >> 21) & 3, details >> 23
        if not power or category not in (1, 2):
            return (0, 0, 0.0)
        if target.get("ability", 0) == 43 and move in SOUND_MOVES:
            return (0, 0, 0.0)
        rate = self.efficacy(kind, target["types"])
        if not rate:
            return (0, 0, 0.0)
        if (kind, target.get("ability", 0)) in {
            (14, 10), (14, 31), (14, 78), (11, 18), (12, 11), (12, 114), (5, 26), (13, 157)
        }:
            return (0, 0, 0.0)
        if target.get("ability", 0) == 47 and kind in (11, 16):
            power = max(1, power // 2)
        if move == 484:
            power = 100
        if move == 362 and target["hp"] <= target["maximum"] // 2:
            power *= 2
        idx = category - 1
        atk = user["attack"][idx]
        if category == 1 and (user["status"] & 16):
            atk *= 0.5
        dfn = max(1, target["defense"][idx])
        base = (((user["level"] * 2 // 5 + 2) * power * atk / dfn) // 50) + 2
        stab = 1.5 if kind in user["types"] else 1.0
        scale = 1.0
        if user.get("ability", 0) == 199 and kind == 12:
            scale *= 2.0
        if target.get("ability", 0) == 199 and kind == 11:
            scale *= 0.5
        mn_1 = int((base * 85 // 100) * stab * rate * scale)
        mx_1 = int(base * stab * rate * scale)
        acc = (aux & 127 or 100) / 100.0
        multi = False
        if move in (24, 41, 155, 458, 530):
            mn, mx = mn_1 * 2, mx_1 * 2
            mean = (mn_1 + mx_1) * acc
            multi = True
        elif move in (42, 131, 140, 154, 198, 292, 331, 333, 350, 541, 594):
            # Gen 5-9 multi-hit distribution: 35%x2, 35%x3, 15%x4, 15%x5 => 3.10 expected hits
            mn, mx = mn_1 * 2, mx_1 * 5
            mean = ((mn_1 + mx_1) / 2.0) * 3.10 * acc
            multi = True
        else:
            mn, mx = mn_1, mx_1
            mean = ((mn + mx) / 2.0) * acc
        if target.get("ability", 0) == 5 and not multi and target["hp"] == target["maximum"] and target["hp"] > 1:
            mn = min(mn, target["hp"] - 1)
            mx = min(mx, target["hp"] - 1)
            mean = min(mean, float(target["hp"] - 1))
        return self.weather_damage((mn, mx, mean), kind)

    def weather_damage(self, damage, element):
        lo, hi, expected = damage
        weather = self.weather
        multiplier = 1
        if weather & 0xE:
            multiplier = 1.5 if element == 12 else 0.5 if element == 11 else 1
        elif weather & 0x30:
            multiplier = 1.5 if element == 11 else 0.5 if element == 12 else 1
        lo, hi = int(lo * multiplier), int(hi * multiplier)
        return lo, hi, expected * multiplier

    def align_cursor(self, g, symbol, wanted):
        for _ in range(10):
            actual = g.u(symbol)
            if actual == wanted:
                return
            if actual == 2 and wanted == 1:
                key = "up"
            elif actual == 1 and wanted == 2:
                key = "left"
            elif (actual ^ wanted) & 1:
                key = "right" if wanted & 1 else "left"
            else:
                key = "down" if wanted & 2 else "up"
            g.tap(key, delay=12)
        raise AssertionError((symbol, g.u(symbol), wanted, g.state()))

    def turn_move(self, g, slot):
        self.align_cursor(g, "gActionSelectionCursor", 0)
        g.tap("a", delay=15)
        for _ in range(16):
            if g.controller() == self.addr("HandleInputChooseMove"):
                break
            g.run(4)
        else:
            raise AssertionError(("move menu", g.state()))
        self.align_cursor(g, "gMoveSelectionCursor", slot)
        g.tap("a", delay=16)

    def _move_score(self, mv: int) -> int:
        if mv == 0:
            return -1
        details, _ = unpack("<II", self.rom(self.addr("gMovesInfo") + 64 * mv + 8, 8))
        cat, pwr = (details >> 21) & 3, details >> 23
        return GOOD_MOVES.get(mv, pwr if cat in (1, 2) else 10)

    def pick_move_replace_slot(self, g, new_move):
        score_new = GOOD_MOVES.get(new_move)
        if score_new is None:
            return None
        try:
            own_slot = g.u("gBattlerPartyIndexes", 2)
            moves = self.reserve(g, own_slot)["moves"]
        except Exception:
            moves = (0, 0, 0, 0)
        if new_move in moves:
            return None
        if new_move == 352:  # Water Pulse replaces Water Gun / Lick
            if 55 in moves:
                return moves.index(55)
            if 122 in moves:
                return moves.index(122)
        for idx, mv in enumerate(moves):
            if mv == 0:
                return idx
        existing = [(self._move_score(mv), idx) for idx, mv in enumerate(moves)]
        worst_sc, worst_idx = min(existing)
        return worst_idx if score_new > worst_sc else None

    def learn_move(self, g):
        move = g.u("gMoveToLearn", 2)
        replacement = self.pick_move_replace_slot(g, move)
        if replacement is None:
            g.tap("b", delay=100)
        else:
            g.run(32)
            g.press("down", replacement, 28)
            g.tap("a", delay=100)

    def wants_move(self, g):
        instruction = g.u("gBattlescriptCurrInstr", 4)
        return (self.addr("BattleScript_AskToLearnMove") <= instruction
                < self.addr("BattleScript_ForgotAndLearnedNewMove")
                and self.pick_move_replace_slot(g, g.u("gMoveToLearn", 2)) is not None)

    def wait_action(self, g):
        for _ in range(280):
            if not g.battle():
                return False
            callback = g.game()
            if callback == self.addr("BattleMainCB2") and g.controller() in self.action_addresses:
                return True
            if callback == self.addr("CB2_UpdatePartyMenu"):
                alive = [i for i, (lv, hp, _) in enumerate(g.party_stats()) if lv and hp]
                if g.task("Task_HandleChooseMonInput"):
                    if alive:
                        slot, reason = self.forced_reserve(g, alive)
                        self.replacements.append({"slot": slot, "reason": reason})
                        g.choose_party_slot(slot)
                    g.tap("a", delay=70)
                elif g.task("Task_HandleSelectionMenuInput"):
                    g.tap("a", delay=120)
                else:
                    g.tap("b", delay=75)
            elif g.task("Task_HandleReplaceMoveInput"):
                self.learn_move(g)
            else:
                g.tap("a" if callback in self.evolution or self.wants_move(g) else "b", delay=54)
        raise ValueError(f"Battle input stalled: {g.state()}")

    def wait_party_menu(self, g):
        for _ in range(35):
            if g.game() == self.addr("CB2_UpdatePartyMenu") and g.task("Task_HandleChooseMonInput"):
                g.run(24)
                return
            g.run(12)
        raise ValueError(f"Party menu unavailable: {g.state()}")

    def menu_slot(self, g, name, fallback):
        # The party menu may reorder the live party when it opens.
        return next((i for i, (label, _, hp, _) in enumerate(self.party(g)) if label == name and hp),
                    fallback)

    def switch(self, g, name, slot):
        self.align_cursor(g, "gActionSelectionCursor", 2)
        g.tap("a", delay=110)
        self.wait_party_menu(g)
        g.choose_party_slot(self.menu_slot(g, name, slot))
        g.tap("a", delay=70)
        g.tap("a", delay=130)

    def use_medicine(self, g, item, name, slot):
        before = dict(g.pocket(0))[item]
        cursor = g.u("gActionSelectionCursor")
        if cursor & 2:
            g.tap("up", delay=9)
        if not cursor & 1:
            g.tap("right", delay=9)
        require(g.u("gActionSelectionCursor") == 1, "Cannot select the Bag")
        g.tap("a", delay=130)
        bag_position = self.addr("gBagPosition")
        for _ in range(6):
            if g.u(bag_position + 5) == 0:
                break
            g.tap("right", delay=55)
        require(g.u(bag_position + 5) == 0, "Cannot open the Items pocket")
        target = next(i for i, (key, _) in enumerate(g.pocket(0)) if key == item)
        for _ in range(30):
            current = g.u(bag_position + 8, 2) + g.u(bag_position + 18, 2)
            if current == target:
                break
            g.tap("down" if current < target else "up", delay=24)
        require(current == target, f"Cannot select item {item}")
        g.tap("a", delay=70)
        g.tap("a", delay=140)
        self.wait_party_menu(g)
        slot = self.menu_slot(g, name, slot)
        g.choose_party_slot(slot)
        g.tap("a", delay=80)
        for attempt in range(28):
            after = dict(g.pocket(0)).get(item, 0)
            if g.game() != self.addr("CB2_UpdatePartyMenu"):
                break
            if g.task("Task_HandleChooseMonInput") and attempt == 3:
                g.choose_party_slot(slot)
                g.tap("a", delay=80)
            elif g.task("Task_HandleChooseMonInput") and attempt == 7:
                g.press("b", 4, 55)
            else:
                g.tap("a" if after < before else "b", delay=55)
        for _ in range(12):
            if g.game() == self.addr("BattleMainCB2") or not g.battle():
                break
            g.tap("b", delay=55)
        after = dict(g.pocket(0)).get(item, 0)
        require(after == before - 1, f"Medicine {item} did not consume one charge: {before} -> {after}")
        return before, after

    def damaging_types(self, mon):
        for move, pp in zip(mon["moves"], mon["pp"]):
            if move and pp:
                effect = unpack_from("<I", self.move_record(move))[0]
                if (effect >> 21) & 3:
                    yield (effect >> 16) & 31

    def has_answer(self, member):
        return bool(self.answer_types.intersection(self.damaging_types(member)))

    def foe_is_ace(self, name):
        return bool(self.ace) and (name.casefold() == self.ace.casefold() or not self.opponent_has_reserve)

    def ace_alive(self, g):
        for slot, (level, hp, _) in enumerate(g.party_stats(False)):
            if level and g.nickname(self.charmap, False, slot).casefold() == self.ace.casefold():
                return hp > 0
        return self.opponent_has_reserve

    def foe_hits_super_effectively(self, member, target):
        return any(self.efficacy(kind, member["types"]) > 1 for kind in self.damaging_types(target))

    def should_preserve(self, g, member, target, foe):
        if not self.ace or self.foe_is_ace(foe) or not self.ace_alive(g) or not self.has_answer(member):
            return False
        return self.foe_hits_super_effectively(member, target) or not any(
            self.move_damage(move, member, target)[1] > 0
            for move, pp in zip(member["moves"], member["pp"]) if move and pp
        )

    def forced_reserve(self, g, alive):
        self.weather = g.u("gBattleWeather", 2)
        target = self.read_active(g, 1)
        foe_slot = g.u(self.addr("gBattlerPartyIndexes") + 2, 2)
        foe = g.nickname(self.charmap, False, foe_slot)
        party = {slot: self.reserve_state(g, slot) for slot in alive}
        pool = alive
        reason = "highest projected damage before fainting"
        if self.ace:
            answers = [slot for slot in alive if self.has_answer(party[slot])]
            others = [slot for slot in alive if slot not in answers]
            if self.foe_is_ace(foe) and answers:
                pool = answers
                reason = f"bring the type answer in against {foe}"
            elif answers and others and self.ace_alive(g):
                immune = any(self.efficacy(kind, target["types"]) == 0 for kind in self.answer_types)
                if immune or any(self.foe_hits_super_effectively(party[slot], target) for slot in answers):
                    pool = others
                    reason = f"preserve the type answer against {foe}"

        def expected(user, opponent):
            return max((self.move_damage(move, user, opponent)[2]
                        for move, pp in zip(user["moves"], user["pp"]) if move and pp), default=0.0)

        def matchup(slot):
            member = party[slot]
            incoming = expected(target, member)
            return expected(member, target) * (member["hp"] / incoming if incoming else target["hp"])

        return max(pool, key=matchup), reason

    def select_turn(self, g, own_slot, own, foe, user, target):
        self.weather = g.u("gBattleWeather", 2)
        self.setup_moves = {
            move for move, stage in ((104, target["evasion"]), (336, target["attack_stage"]),
                                    (106, target["defense_stage"])) if stage < 6
        }
        forecast = Forecast(self, g, user, target, trainer=True)
        party = self.party(g)
        reserves = [(slot, self.reserve_state(g, slot)) for slot, (_, _, hp, _) in enumerate(party)
                    if hp and slot != own_slot]
        pool = [(slot, member) for slot, member in reserves if not self.should_preserve(g, member, target, foe)]
        switch, switch_options = forecast.switch(pool)
        without, healing, heal = forecast.healing(dict(g.pocket(0)), HEAL_ITEMS)
        attack = forecast.attack
        row = {
            "own": [own, user["level"], user["hp"], user["maximum"], forecast.speed],
            "foe": [foe, target["level"], target["hp"], target["maximum"], forecast.foe_speed],
            "weather": self.weather,
            "foe_last_move": self.move_names.get(forecast.last_move, forecast.last_move),
            "foe_forecast": [
                {"action": self.move_names.get(move.id, move.id) if move else "switch",
                 "probability": chance, "damage": [move.low, move.high] if move else [0, 0]}
                for move, chance in forecast.opponent
            ],
            "attack_candidates": [
                {"move": self.move_names.get(move.id, move.id), "expected_damage": move.expected,
                 "accuracy": move.accuracy, "priority": move.priority,
                 "expected_damage_after_order": forecast.attack_key(move)[0]}
                for move in forecast.own_moves
            ],
            "switch_candidates": switch_options,
            "expected_hp_without_heal": without,
            "eligible_heals": [{"item": ITEM_NAMES[item], "expected_hp": restored, "trade": trade}
                               for trade, restored, _, item, _ in healing],
        }
        if pool and self.should_preserve(g, user, target, foe):
            def entry_score(entry):
                _, member = entry
                after = post_hit(member["hp"], forecast.incoming_to(member))
                return (after > 0, *forecast.trade(member, after), after)

            slot, _ = max(pool, key=entry_score)
            name = party[slot][0]
            self.switch(g, name, slot)
            row.update(action=f"switch->{name}", switch_slot=slot, reason="preserve the ace type answer")
        elif switch and (not heal or switch[0] >= heal[0]):
            _, slot, after, _ = switch
            name = party[slot][0]
            self.switch(g, name, slot)
            row.update(action=f"switch->{name}", switch_slot=slot, projected_hp=after,
                       reason="better projected exchange after the hit on entry")
        elif heal:
            _, with_heal, amount, item, capped = heal
            before, after = self.use_medicine(g, item, own, own_slot)
            name = own
            row.update(action=f"heal({ITEM_NAMES[item]})", reason="improved post-hit HP and projected exchange",
                       heal_check={"item": ITEM_NAMES[item], "hp_before": user["hp"], "hp_max": user["maximum"],
                                   "heal_amount": amount, "capped_hp": capped, "est_post_with": with_heal,
                                   "est_post_without": without, "bag_before": before, "bag_after": after,
                                   "consumed": True})
        else:
            name = own
            self.turn_move(g, attack.slot if attack else 0)
            move = self.move_names.get(attack.id, attack.id) if attack else "Struggle"
            row.update(action=f"move({move})", reason="highest expected damage accounting for hit and move order",
                       projected_max_damage=attack.high if attack else 0)
        return row, name

    def trial(self, g, *, trainer_id, starter_slot, allow_below_parity):
        flags = g.u("gBattleTypeFlags", 4)
        require(flags & 8 and not flags & 1, "This driver requires a single trainer battle")
        trainer = g.u(self.addr("gTrainerBattleParameter") + 2, 2)
        require(trainer == trainer_id, f"Expected trainer {trainer_id}, started {trainer}")
        self.replacements = []
        require(self.wait_action(g), "Battle ended before the first turn")
        party = self.party(g)
        require(0 <= starter_slot < len(party), "Starter slot is outside the current party")
        starter_level = party[starter_slot][1]
        maximum = max(member[1] for member in party)
        record = dict(tid=trainer, party=party, starter_level=starter_level, party_max=maximum,
                      starter_slot=starter_slot + 1, at_parity=starter_level == maximum,
                      exp_share=g.flag(self.exp_share_flag), bag_before=g.bag())
        require(record["at_parity"] or allow_below_parity,
                f"Turn-one starter parity failed: {starter_level}/{maximum}, party {party}")

        self.opponent_has_reserve = False
        exchanges, foes = [], []
        previous = (None, None)
        pending = None
        for turn in range(1, 201):
            if turn > 1 and not self.wait_action(g):
                break
            slots = unpack("<HH", g.read("gBattlerPartyIndexes", 4))
            own = g.nickname(self.charmap, True, slots[0])
            foe = g.nickname(self.charmap, False, slots[1])
            user, target = self.read_active(g, 0), self.read_active(g, 1)
            user["first_turn"], target["first_turn"] = (slots[i] != previous[i] for i in range(2))
            previous = slots
            if pending:
                exchanges[-1]["actual_hp_after"] = (user["hp"] if pending == own else
                    next((hp for name, _, hp, _ in self.party(g) if name == pending), 0))
            foe_entry = (foe, target["level"])
            if not foes or foes[-1] != foe_entry:
                foes.append(foe_entry)
            self.opponent_has_reserve = g.u(g.u("gEnemyPartyCountPtr", 4)) > len(foes)
            row, pending = self.select_turn(g, slots[0], own, foe, user, target)
            exchanges.append({"turn": turn, **row})
        else:
            raise ValueError("Battle exceeded 200 action selections")

        outcome = g.u("gBattleOutcome") & 127
        if pending:
            exchanges[-1]["actual_hp_after"] = next((hp for name, _, hp, _ in self.party(g) if name == pending), 0)
        for _ in range(95):
            if g.idle() and not g.battle():
                break
            if g.task("Task_HandleReplaceMoveInput"):
                self.learn_move(g)
            else:
                accept = g.game() in self.evolution or (g.battle() and self.wants_move(g))
                g.tap("a" if accept else "b", delay=80)
        require(not g.battle(), f"Battle did not end: {g.state()}")
        return dict(record, outcome=outcome, won=outcome == 1, whiteout=outcome in (2, 3),
                    turns=len(exchanges), exchanges=exchanges, replacements=self.replacements, foes_seen=foes,
                    bag_after=g.bag(), post_party=self.party(g))
