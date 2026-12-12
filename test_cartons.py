import json
from pathlib import Path
import subprocess
import sys
import unittest

from cartons import Estimate, estimate


class TestCartons(unittest.TestCase):
    def test_boundary(self):
        exact = estimate(1400, 140, "mm")
        self.assertEqual(exact, Estimate(196000, 196000, 5, 1, 0))
        self.assertEqual(estimate(140, 14, "cm"), exact)
        self.assertEqual(estimate(1401, 140, "mm"), Estimate(196140, 196140, 6, 2, 4))

    def test_subtract_before_rounding(self):
        sizes = [(90, 210), (100, 80)]
        actual = estimate(320, 260, "cm", openings=sizes)
        self.assertEqual(actual, Estimate(8320000, 5630000, 144, 29, 1))
        self.assertEqual(estimate(3200, 2600, "mm",
                                  openings=[(900, 2100), (1000, 800)]), actual)

    def test_pack_and_face_overrides(self):
        self.assertEqual(estimate(36, 36, "cm", face_mm=(120, 120), pack=4),
                         Estimate(129600, 129600, 9, 3, 3))

    def test_invalid_inputs(self):
        for args in [(0, 2, "cm"), (-1, 2, "cm"), (1.5, 3, "cm"),
                     (True, 3, "mm"), (1, "2", "mm"), (1, 1, "m")]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                estimate(*args)
        for options in [dict(pack=False), dict(face_mm=(0, 10)), dict(openings=[(11, 1)]),
                        dict(openings=[(5, 10), (5, 10)]), dict(openings=[(1, -1)])]:
            with self.subTest(options=options), self.assertRaises(ValueError):
                estimate(10, 10, "cm", **options)

    def test_minimal_whole_cartons(self):
        for width in range(1, 4001, 7):
            result = estimate(width, 140, "mm")
            self.assertLess((result.cartons - 1) * 196000, result.net_mm2)
            self.assertLessEqual(result.net_mm2, result.cartons * 196000)
            self.assertIn(result.extra_pieces, range(5))

    def test_cli(self):
        command = [sys.executable, str(Path(__file__).with_name("cartons.py")),
                   "320", "260", "--unit", "cm"]
        proc = subprocess.run(command + ["--opening", "90", "210", "--opening", "100", "80"],
                              capture_output=True, check=True)
        self.assertEqual(json.loads(proc.stdout)["net_mm2"], 5630000)
        bad = subprocess.run(command + ["--pack", "0"], capture_output=True)
        self.assertEqual(bad.returncode, 2)
        self.assertFalse(bad.stdout)
