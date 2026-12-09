#!/usr/bin/env python3
"""Regression checks for append-only save identifiers and Gym walkability."""

from copy import deepcopy
import unittest

from save_lock import STORY_BANK_CONSTANTS, changes, with_length_bank, with_relay_storage


class LengthBankTest(unittest.TestCase):
    def setUp(self):
        self.frozen = {
            "schema": 2,
            "maps": {},
            "map_groups": {},
            "constants": {
                "TRAINERS_COUNT_EMERALD": 1073,
                "FLAGS_COUNT": 2400,
                "DAILY_FLAGS_START": 2336,
                "DAILY_FLAGS_END": 2399,
                "TRAINER_FLAGS_START": 1280,
            },
            "structures": {"SaveBlock3": {"size": 368, "fields": {"dexNavChain": [0, 1]}}},
            "flash": {"budgets": {"SaveBlock3": [368, 1624, 1256]}, "chunks": [[0, 100]]},
            "flags": {"FLAG_EXISTING": 0x288},
            "trainers": {"TRAINER_EXISTING": 1072},
        }
        self.candidate = deepcopy(with_length_bank(self.frozen))
        self.candidate["trainers"].update({f"TRAINER_NEW_{i}": 1073 + i for i in range(35)})
        self.candidate["flags"]["FLAG_MERIDIAN_LENGTH_MAST_DONE"] = 0x983

    def test_accepts_frozen_and_appended_bank(self):
        self.assertEqual(changes(self.frozen, self.frozen), [])
        self.assertEqual(changes(self.frozen, self.candidate), [])
        later = deepcopy(self.candidate)
        later["flags"]["FLAG_LENGTH_NEXT_REWARD"] = 0x984
        self.assertEqual(changes(self.candidate, later), [])

    def test_rejects_moved_existing_flag(self):
        self.candidate["flags"]["FLAG_EXISTING"] += 1
        self.assertTrue(any(error.startswith("flags.FLAG_EXISTING:")
                            for error in changes(self.frozen, self.candidate)))

    def test_rejects_unreserved_trainer_or_overlapping_flag(self):
        del self.candidate["trainers"]["TRAINER_NEW_0"]
        self.candidate["trainers"]["TRAINER_OUTSIDE"] = 1108
        self.candidate["flags"]["FLAG_COLLIDES_WITH_DEFEAT"] = 0x960
        errors = changes(self.frozen, self.candidate)
        for prefix in ("trainers:", "trainers.TRAINER_OUTSIDE:", "flags.FLAG_COLLIDES_WITH_DEFEAT:"):
            self.assertTrue(any(error.startswith(prefix) for error in errors), errors)

    def test_first_trainer_defeat_bit_is_permanent(self):
        constants = self.candidate["constants"]
        self.assertTrue(constants["DAILY_FLAGS_START"] <= 1280 + 1073 <= constants["DAILY_FLAGS_END"])
        self.assertEqual(constants["MERIDIAN_LENGTH_FLAGS_START"], 0x960)
        self.assertEqual(constants["MERIDIAN_LENGTH_TRAINER_FIRST"], self.candidate["trainers"]["TRAINER_NEW_0"])
        self.assertGreater(constants["MERIDIAN_LENGTH_FLAGS_START"], constants["DAILY_FLAGS_END"])
        self.candidate["constants"]["MERIDIAN_LENGTH_FLAGS_START"] = constants["DAILY_FLAGS_START"]
        self.assertTrue(any(error.startswith("constants.MERIDIAN_LENGTH_FLAGS_START:")
                            for error in changes(self.frozen, self.candidate)))

    def test_rejects_shifted_fields_and_flash_geometry(self):
        self.candidate["structures"]["SaveBlock3"]["fields"]["dexNavChain"] = [8, 1]
        self.candidate["flash"]["chunks"][0][1] += 4
        errors = changes(self.frozen, self.candidate)
        self.assertTrue(any(error.startswith("structures.SaveBlock3.fields.dexNavChain:") for error in errors))
        self.assertTrue(any(error.startswith("flash:") for error in errors))

    def test_pins_new_contract_after_freeze(self):
        later = deepcopy(self.candidate)
        later["constants"]["TRAINERS_COUNT_EMERALD"] += 1
        self.assertTrue(any(error.startswith("constants.TRAINERS_COUNT_EMERALD:")
                            for error in changes(self.candidate, later)))

    def test_appended_trainer_needs_a_fresh_permanent_defeat_bit(self):
        base = self.candidate | {"trainer_flag_overrides": {}}
        updated = deepcopy(base)
        updated["trainers"]["TRAINER_JUNIOR"] = 1108
        updated["constants"]["TRAINERS_COUNT_EMERALD"] = 1109
        updated["flags"]["FLAG_JUNIOR_DEFEATED"] = 0x984
        updated["trainer_flag_overrides"]["TRAINER_JUNIOR"] = 0x984
        self.assertEqual(changes(base, updated), [])
        updated["trainer_flag_overrides"]["TRAINER_JUNIOR"] = 0x983
        self.assertTrue(any(error.startswith("trainers.TRAINER_JUNIOR:")
                            for error in changes(base, updated)))

    def test_gym_exception_only_allows_walkability_changes(self):
        gym = "MeridianWrackfordGym"
        route = "MeridianFoghornWalk"
        town_warp = [0, 0, 0, 1, 9, 75]
        base = self.candidate | {
            "map_groups": {"meridian": 75},
            "gym_walkability_exceptions": [gym],
            "maps": {
                gym: {"id": [75, 1], "layout": 1, "walkability": ["33"],
                      "objects": [], "warps": [town_warp]},
                route: {"id": [75, 2], "layout": 2, "walkability": ["33"],
                        "objects": [], "warps": []},
            },
        }
        updated = deepcopy(base)
        updated["maps"][gym]["walkability"] = ["#3"]
        self.assertEqual(changes(base, updated), [])
        updated["maps"][gym]["warps"][0][3] = 2
        updated["maps"][route]["walkability"] = ["#3"]
        errors = changes(base, updated)
        for prefix in (f"maps.{gym}.warps[0]:", f"maps.{route}.walkability:"):
            self.assertTrue(any(error.startswith(prefix) for error in errors), errors)

    def test_relay_storage_extends_only_the_saveblock3_tail(self):
        original = self.candidate | {"vars": {"VAR_EXISTING": 0x40FF}}
        updated = deepcopy(with_relay_storage(original))
        self.assertEqual(changes(original, updated), [])
        self.assertEqual(updated["structures"]["SaveBlock3"]["fields"]["meridianLengthFlags"], [368, 16])
        self.assertEqual(updated["structures"]["SaveBlock3"]["fields"]["copperholdLastSwitch"], [384, 2])
        updated["structures"]["SaveBlock3"]["fields"]["copperholdLastSwitch"] = [382, 2]
        updated["vars"]["VAR_EXISTING"] = 0x4100
        errors = changes(original, updated)
        for prefix in ("structures.SaveBlock3.fields.copperholdLastSwitch:", "vars.VAR_EXISTING:"):
            self.assertTrue(any(error.startswith(prefix) for error in errors), errors)


    def test_story_flags_use_saveblock3_padding(self):
        base = deepcopy(with_relay_storage(self.candidate | {"vars": {}}))
        block = base["structures"]["SaveBlock3"]
        block["fields"]["dexNavSearchLevelsExtra"] = [386, 16]
        block["size"] = 404
        base["flash"]["budgets"]["SaveBlock3"] = [404, 1624, 1220]

        updated = deepcopy(base)
        updated["constants"].update(STORY_BANK_CONSTANTS)
        updated["structures"]["SaveBlock3"]["fields"]["meridianStoryFlags"] = [402, 2]
        updated["flags"]["FLAG_MERIDIAN_MASTER_BALL_RECEIVED"] = 0x9E0
        self.assertEqual(changes(base, updated), [])

        updated["structures"]["SaveBlock3"]["size"] = 408
        updated["structures"]["SaveBlock3"]["fields"]["meridianStoryFlags"] = [404, 2]
        updated["structures"]["SaveBlock3"]["fields"]["copperholdLastSwitch"] = [382, 2]
        updated["constants"]["MERIDIAN_STORY_FLAGS_END"] = 0x9FF
        updated["flags"]["FLAG_MERIDIAN_MASTER_BALL_RECEIVED"] = 0x9F0
        errors = changes(base, updated)
        for prefix in ("structures.SaveBlock3.size:", "structures.SaveBlock3.fields.meridianStoryFlags:",
                       "structures.SaveBlock3.fields.copperholdLastSwitch:", "constants.MERIDIAN_STORY_FLAGS_END:",
                       "flags.FLAG_MERIDIAN_MASTER_BALL_RECEIVED:"):
            self.assertTrue(any(error.startswith(prefix) for error in errors), errors)


if __name__ == "__main__":
    unittest.main()
