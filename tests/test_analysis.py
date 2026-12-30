import csv
import tempfile
import unittest
from pathlib import Path

from abastorisk.analysis import _number, analyze


class AnalysisTests(unittest.TestCase):
    def test_decimal_comma_and_blank(self):
        self.assertAlmostEqual(_number("12,345"), 12.345)
        with self.assertRaises(ValueError):
            _number("")

    def test_missing_values_and_units_are_not_mixed(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "comex_importacion_2099.csv"
            fields = ["Anio", "Mes", "Codigo producto", "Producto", "Pais origen", "Unidad", "Volumen", "USD CIF"]
            rows = [
                ["2099", "1", "08044001", "Palta", "Perú", "Kilo neto", "100,0", "200,0"],
                ["2099", "1", "08044002", "Palta", "Chile", "Kilo neto", "50,0", "75,0"],
                ["2099", "1", "08044003", "Palta", "Brasil", "Unidad", "900,0", "500,0"],
                ["2099", "1", "08044004", "Palta", "Colombia", "Kilo neto", "", "100,0"],
                ["2099", "12", "08044005", "Palta", "Argentina", "Kilo neto", "400,0", "100,0"],
                ["2099", "2", "10010000", "Trigo", "Perú", "Kilo neto", "5000,0", "600,0"],
            ]
            with p.open("w", newline="", encoding="utf-8") as f:
                w = csv.writer(f); w.writerow(fields); w.writerows(rows)
            d = analyze(2099, "080440", 11, 10, Path(tmp))
        self.assertEqual(d["rows_used"], 2)
        self.assertEqual(d["units_seen"], ["Kilo neto", "Unidad"])
        self.assertAlmostEqual(d["volume_total_kg"], 150)
        self.assertAlmostEqual(sum(x["volume_kg"] for x in d["origins"]), 150)
        self.assertAlmostEqual(sum(x["cif_usd"] for x in d["origins"]), 275)
        self.assertAlmostEqual(d["volume_hhi"], (100 / 150) ** 2 * 10000 + (50 / 150) ** 2 * 10000)
        self.assertAlmostEqual(d["lost_volume_kg"], 10)
        self.assertAlmostEqual(d["remaining_volume_kg"] + d["lost_volume_kg"], d["volume_total_kg"])

    def test_pinned_snapshot_reconciles_shares(self):
        d = analyze(2026, "080440", 11, 10)
        self.assertEqual(d["leader"], "Perú")
        self.assertAlmostEqual(d["volume_total_kg"], 72181089.1215, delta=0.1)
        self.assertAlmostEqual(d["origins"][0]["volume_share"], 0.9886820843, places=8)
        self.assertAlmostEqual(d["origins"][0]["cif_share"], 0.9876496340, places=8)
        self.assertAlmostEqual(sum(x["volume_share"] for x in d["origins"]), 1.0)
        self.assertAlmostEqual(sum(x["cif_share"] for x in d["origins"]), 1.0)
        self.assertAlmostEqual(d["remaining_volume_kg"] + d["lost_volume_kg"], d["volume_total_kg"])


if __name__ == "__main__":
    unittest.main()
