import csv
from decimal import Decimal
import re
import unittest
from pathlib import Path

from scripts.build_csi_profiles import change, index_value, signed_percent

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"


class ReadmeReportTests(unittest.TestCase):
    def test_readme_embeds_every_published_chart_with_alt_text(self):
        charts = {path.relative_to(ROOT).as_posix() for path in (ROOT / "Analysis/plots").glob("*.png")}
        embedded = re.findall(
            r"!\[([^\]\n]+)\]\((Analysis/plots/[^)\n]+\.png)\)",
            README.read_text(encoding="utf-8"),
        )
        self.assertTrue(charts, "Expected published charts")
        self.assertEqual({path for _, path in embedded}, charts)
        self.assertTrue(all(alt.strip() for alt, _ in embedded))

    def test_covid_comparison_table_rounds_the_exact_observations(self):
        with (ROOT / "Analysis/data/csi-2019-2025-comparison.csv").open(encoding="utf-8", newline="") as source:
            data = {(row["geography"], row["measure"]): row for row in csv.DictReader(source)}
        readme = README.read_text(encoding="utf-8")
        rows = re.findall(
            r"^\| ([A-Za-z ]+) \| (\d+\.\d) \| (\d+\.\d) \| ([+−]\d+\.\d%)"
            r" \| ([+−]\d+\.\d%) \| ([+−]\d+\.\d%) \|$",
            readme,
            re.MULTILINE,
        )
        self.assertEqual({row[0] for row in rows}, {geo for geo, _ in data})
        self.assertEqual(len(rows), len(data) // 3)
        for geo, start, end, *percentages in rows:
            total = data[geo, "Total"]
            self.assertEqual(start, index_value(Decimal(total["baseline_csi"])))
            self.assertEqual(end, index_value(Decimal(total["comparison_csi"])))
            for displayed, measure in zip(percentages, ("Total", "Violent", "Non-violent"), strict=True):
                row = data[geo, measure]
                _, computed = change(Decimal(row["baseline_csi"]), Decimal(row["comparison_csi"]))
                with self.subTest(geography=geo, measure=measure):
                    self.assertEqual(displayed.replace("−", "-"), signed_percent(computed))
