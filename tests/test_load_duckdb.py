import csv
import unittest
from pathlib import Path

from src.load_duckdb import province_from_area


ROOT = Path(__file__).resolve().parents[1]


class ProvinceMappingTests(unittest.TestCase):
    def test_bangkok_network_uses_province_not_area_text(self):
        self.assertEqual(
            province_from_area("สวนจตุจักร เขตจตุจักร", "BKK"),
            "กรุงเทพฯ",
        )

    def test_province_prefixes_and_observed_spelling_variants_are_normalized(self):
        self.assertEqual(province_from_area("อำเภอเมือง, จ.เชียงใหม่", "GROUND"), "เชียงใหม่")
        self.assertEqual(province_from_area("อำเภอเมือง, จังหวัดชุมพร", "GROUND"), "ชุมพร")
        self.assertEqual(
            province_from_area("อำเภอเมือง, \u0e01\u0e32\u0e2c\u0e2a\u0e34\u0e19\u0e18\u0e4c\u0e38", "GROUND"),
            "กาฬสินธุ์",
        )
        self.assertEqual(
            province_from_area("อำเภอหัวหิน, ประจวบคิรีขันธ์", "GROUND"),
            "ประจวบคีรีขันธ์",
        )

    def test_empty_area_returns_no_province(self):
        self.assertIsNone(province_from_area(None, "GROUND"))
        self.assertIsNone(province_from_area("  ", "GROUND"))

    def test_region_mapping_covers_77_unique_provinces_and_six_regions(self):
        with (ROOT / "src" / "province_region.csv").open(
            encoding="utf-8", newline=""
        ) as mapping_file:
            rows = list(csv.DictReader(mapping_file))

        provinces = [row["province"] for row in rows]
        regions = {row["region"] for row in rows}

        self.assertEqual(len(provinces), 77)
        self.assertEqual(len(set(provinces)), 77)
        self.assertEqual(
            regions,
            {"เหนือ", "ตะวันออกเฉียงเหนือ", "กลาง", "ตะวันออก", "ตะวันตก", "ใต้"},
        )


if __name__ == "__main__":
    unittest.main()
