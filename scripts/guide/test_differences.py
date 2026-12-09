#!/usr/bin/env python3
"""Tests for the New in Meridian card parser."""

from pathlib import Path
from runpy import run_path
import unittest


parse_cards = run_path(str(Path(__file__).with_name("differences.py")))["parse_cards"]


class ParseCards(unittest.TestCase):
    def test_card_with_art_and_details(self):
        blocks = parse_cards(
            "- **Exp. Share:** On for the whole party. <!-- art: item exp_share; glance -->\n"
            "  - Balanced around it.\n"
            "  - Toggle in OPTION.")
        self.assertEqual(blocks, [{
            "kind": "card", "title": "Exp. Share", "line": "On for the whole party.",
            "art": {"kind": "item", "name": "exp_share"}, "glance": True,
            "details": ["Balanced around it.", "Toggle in OPTION."],
        }])

    def test_card_without_art(self):
        (card,) = parse_cards("- **Rival:** Rowan or Marin.")
        self.assertIsNone(card["art"])
        self.assertFalse(card["glance"])
        self.assertEqual(card["details"], [])
        self.assertEqual(card["line"], "Rowan or Marin.")

    def test_art_tag_stripped(self):
        blocks = parse_cards(
            "- **A:** b. <!-- art: mon eevee -->\n  - c. <!-- note -->\n- **D:** e.")
        for block in blocks:
            for value in block.values():
                for text in value if isinstance(value, list) else [value]:
                    self.assertNotIn("<!--", str(text))

    def test_lead_and_subheading_kept(self):
        blocks = parse_cards("Intro text.\n**Exceptions:**\n- **A:** b.")
        self.assertEqual([b["kind"] for b in blocks], ["lead", "sub", "card"])
        self.assertEqual(blocks[0]["text"], "Intro text.")
        self.assertEqual(blocks[1]["text"], "Exceptions")

    def test_unknown_art_kind_raises(self):
        with self.assertRaises(ValueError):
            parse_cards("- **A:** b. <!-- art: song x -->")


if __name__ == "__main__":
    unittest.main()
