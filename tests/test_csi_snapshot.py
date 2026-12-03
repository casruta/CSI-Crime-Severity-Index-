import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

from scripts.check_csi_snapshot import CSV_PATH, verify_snapshot


class SnapshotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.csv = CSV_PATH.read_text(encoding="utf-8")
        cls.latest = next(line for line in cls.csv.splitlines()
                          if line.startswith("2024,Canada,Crime severity index,")) + "\n"

    def check_modified(self, csv_text, message):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "snapshot.csv"
            path.write_text(csv_text, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, message):
                verify_snapshot(path)

    def test_committed_snapshot(self):
        values, change = verify_snapshot()
        self.assertEqual(len(values), 27)
        self.assertEqual(change.quantize(Decimal("0.01")), Decimal("-4.08"))

    def test_rejects_newer_2024_value(self):
        self.check_modified(self.csv.replace(self.latest, self.latest.replace("77.89", "78.8")),
                            "2024 archived total CSI mismatch")

    def test_rejects_missing_year(self):
        self.check_modified(self.csv.replace(self.latest, ""), "coverage mismatch")

    def test_rejects_duplicate_year(self):
        self.check_modified(self.csv.replace(self.latest, self.latest * 2), "Duplicate")

    def test_rejects_wrong_vector(self):
        self.check_modified(self.csv.replace(self.latest, self.latest.replace("v44312461", "v0")),
                            "Unexpected unit or vector")
