#!/usr/bin/env python3
"""Regression fixtures for the directed escape check."""

from pathlib import Path
from runpy import run_path
import unittest


audit = run_path(str(Path(__file__).with_name("check-softlocks.py")))
EscapeGraph = audit["EscapeGraph"]
validator = audit["gates"].load_validator(audit["ROOT"] / ".local/engine")


class Corridor:
    id = name = "Fixture"
    width = 1
    data = {"coord_events": []}
    objects = connections = ()
    warp_tiles = {}

    def __init__(self, blocks, behaviors):
        self.height = len(blocks)
        self.blocks = blocks
        self.behaviors = behaviors

    def in_bounds(self, x, y):
        return x == 0 and 0 <= y < self.height

    def elevation(self, x, y):
        return self.blocks[y] >> 12

    def behavior(self, x, y):
        return self.behaviors[y]


class EscapeTests(unittest.TestCase):
    def run_graph(self, corridor, exits):
        graph = EscapeGraph(validator, {corridor.id: corridor}, set(), {}, ())
        return graph.escape({(corridor.id, 0, 0)}, {(corridor.id, 0, y) for y in exits})

    def test_south_ledge_has_no_north_return(self):
        corridor = Corridor((0x3000, 0x3C00, 0x3000), (0, 0x3B, 0))
        blocked = self.run_graph(corridor, (0,))
        self.assertEqual(blocked["suspect_cells"], {"Fixture": [(0, 2)]})
        self.assertEqual(blocked["reachable_nodes"], 2)
        safe = self.run_graph(corridor, (0, 2))
        self.assertEqual(safe["exit_reachable_nodes"], 2)
        self.assertFalse(safe["suspect_cells"])

    def test_elevation_zero_connects_bank_to_bridge(self):
        corridor = Corridor((0x3000, 0x0000, 0x4000, 0x0000, 0x3000), (0,) * 5)
        safe = self.run_graph(corridor, (0,))
        self.assertEqual(safe["reachable_nodes"], 5)
        self.assertEqual(safe["exit_reachable_nodes"], 5)


if __name__ == "__main__":
    unittest.main()
