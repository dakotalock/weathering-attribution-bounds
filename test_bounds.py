import itertools
import tempfile
import unittest
from pathlib import Path

from bounds import Margins, partial_bounds, stratified, write_results


class TestBounds(unittest.TestCase):
    def test_exhaustive_integer_tables(self):
        tables = {}
        for x, y, z, w in itertools.product(range(10), repeat=4):
            total = x+y+z+w
            if total <= 9:
                tables.setdefault((total, x+y, x+z), []).append(x)
        for key, xs in tables.items():
            m = Margins(*key)
            self.assertEqual(m.bounds(), (min(xs), max(xs)))
            for x in range(min(xs), max(xs) + 1):
                row0, row1 = m.witness(x)
                self.assertEqual(sum(row0), m.silicate)
                self.assertEqual(row0[0]+row1[0], m.carbonate_route)
                self.assertEqual(sum(row0)+sum(row1), m.total)

    def test_stratification_and_subdivision_needed(self):
        aligned = (Margins(100, 90, 85), Margins(100, 10, 15))
        opposed = (Margins(100, 90, 15), Margins(100, 10, 85))
        self.assertEqual(Margins(200, 100, 100).bounds(), (0, 100))
        self.assertEqual(stratified(aligned), (75, 95))
        self.assertEqual(stratified(opposed), (5, 25))

    def test_margin_uncertainty(self):
        self.assertEqual(partial_bounds(100, (85, 95), (80, 90)), (65, 90))
        self.assertEqual(partial_bounds(100, (70, 80), (20, 30)), (0, 30))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            Margins(4, 5, 3)
        with self.assertRaises(ValueError):
            Margins(4, 2, 3).witness(0)

    def test_regenerated_csv_exact(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "check.csv"
            write_results(p)
            self.assertEqual(p.read_bytes(), Path(__file__).with_name("examples.csv").read_bytes())


if __name__ == "__main__":
    unittest.main()
