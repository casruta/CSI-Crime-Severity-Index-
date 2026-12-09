import csv
import unittest
from decimal import Decimal
from pathlib import Path

from scripts.build_csi_profiles import (
    CHANGES,
    END_YEAR,
    GEOGRAPHIES,
    MEASURES,
    SNAPSHOT,
    START_YEARS,
    change,
    precision,
    read_snapshot,
    render_outputs,
)

INDICATORS = Path(__file__).with_name("fixtures") / "csi-profile-indicators-2024.csv"


class CSIProfileTests(unittest.TestCase):
    def test_2024_indicators_match_archived_release(self):
        observations, _ = read_snapshot(SNAPSHOT)
        expected = {(geography, measure) for geography in GEOGRAPHIES for measure in MEASURES.values()}
        with INDICATORS.open(encoding="utf-8", newline="") as source:
            for row in csv.DictReader(source):
                key = (row["geography"], row["measure"])
                expected.remove(key)
                with self.subTest(geography=key[0], measure=key[1]):
                    start = observations[(*key, 2023)]
                    end = observations[(*key, END_YEAR)]
                    _, percent = change(start, end)
                    self.assertEqual(precision(end, 1), Decimal(row["csi_2024"]))
                    self.assertEqual(precision(percent, 1), Decimal(row["change_percent_2023_to_2024"]))
        self.assertFalse(expected, f"Missing archived indicators for {expected}")

    def test_common_comparison_years_and_territorial_start(self):
        with CHANGES.open(encoding="utf-8", newline="") as source:
            rows = list(csv.DictReader(source))
        expected = {
            (geography, measure, str(year), str(END_YEAR))
            for geography in GEOGRAPHIES
            for measure in MEASURES.values()
            for year in START_YEARS
        }
        for row in rows:
            expected.remove((row["geography"], row["measure"], row["baseline_year"], row["end_year"]))
        self.assertFalse(expected, f"Missing comparisons for {expected}")
        start_values = {
            row["geography"]: row["baseline_csi"]
            for row in rows
            if row["measure"] == "Total" and row["baseline_year"] == "2000"
        }
        self.assertEqual(start_values["Northwest Territories"], "251.87")
        self.assertEqual(start_values["Nunavut"], "250.29")

    def test_committed_outputs_are_current(self):
        for path, content in render_outputs().items():
            with self.subTest(path=path):
                self.assertEqual(path.read_bytes(), content.encode("utf-8"))
