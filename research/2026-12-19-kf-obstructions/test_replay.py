"""Small regression tests, including altered copies of accepted evidence."""
import unittest
from fractions import Fraction as Q
from unittest.mock import patch

import endpoint
import geometry
import local
import pressure
import transfer
import verify


class ReplayTests(unittest.TestCase):
    def test_thickness(self):
        self.assertEqual(geometry.thickness(False)["bound"], ["5/8", "1/16"])
        self.assertEqual(geometry.thickness(True)["bound"], ["9/5", "-1/5"])

    def test_wrong_gap_label(self):
        cert = verify.load("endpoint.json")
        labels = cert["gap"]["descendant_separation"]
        labels[0] = "right" if labels[0] == "left" else "left"
        with self.assertRaises(AssertionError):
            endpoint.replay(cert)

    def test_pressure_forgery(self):
        for field in ("factor", "power", "sum"):
            cert = verify.load("returns222.json")
            row = cert["menus"][0]
            if field == "factor":
                row["decompositions"][0]["code_factors"] = []
            elif field == "power":
                row["pressure_terms"][0]["lipschitz_to_s_upper"] = "1/1000000"
            else:
                row["pressure_upper_exact"] = "1/2"
            with self.subTest(field=field), self.assertRaises(AssertionError):
                pressure.check(cert)

    def test_overlap_both_ways(self):
        for a, b in (((0, 1), (2, 3)), ((2, 3), (0, 1))):
            self.assertFalse(local.interval_intersects(a, b))
        self.assertTrue(local.interval_intersects((1, 2), (2, 3)))
        self.assertEqual(len(verify.local_covers()), 2)
        self.assertEqual(len(verify.rejected_menus()), 2)

    def test_omitted_child(self):
        cert = verify.load("full_T_local_11_12_L5.json")
        cert["chain"].pop()
        with patch.object(local.json, "loads", return_value=cert), self.assertRaises(ValueError):
            local.verify(verify.CERT / "full_T_local_11_12_L5.json")

    def test_covered_point_is_not_a_gap(self):
        with self.assertRaises(AssertionError):
            geometry.exclude((), (), 1, Q(4, 5), Q(4, 5))

    def test_transfer_uses_actual_bans(self):
        self.assertEqual(len(transfer.synchronize()), 74)
        bad = set(transfer.edges.BANS)
        bad.pop()
        bad.add("222")
        with patch.object(transfer.edges, "BANS", bad), self.assertRaises(AssertionError):
            transfer.synchronize()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    unittest.main()
