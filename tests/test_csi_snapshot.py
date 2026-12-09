import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

from scripts.check_csi_snapshot import CSV_PATH, verify_archived_charts, verify_snapshot


class SnapshotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.csv = CSV_PATH.read_text(encoding="utf-8-sig")
        cls.latest = cls.observation("2024,Canada,Crime severity index,")
        cls.violent = cls.observation("1998,Canada,Violent crime severity index,")
        cls.alberta = cls.observation("2024,Alberta,Crime severity index,")

    @classmethod
    def observation(cls, prefix):
        return next(line for line in cls.csv.splitlines(keepends=True) if line.startswith(prefix))

    def check_modified(self, original, replacement, message, checker=verify_snapshot):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "snapshot.csv"
            path.write_text(self.csv.replace(original, replacement, 1), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, message):
                checker(path)

    def test_committed_snapshot(self):
        values, change = verify_snapshot()
        self.assertEqual(len(values), 27)
        self.assertEqual(change.quantize(Decimal("0.01")), Decimal("-4.08"))

    def test_committed_snapshot_matches_archived_charts(self):
        values = verify_archived_charts()
        national = [key for key in values if key[0] == "Canada"]
        self.assertEqual(len(national), 81)
        self.assertEqual(len(values) - len(national), 78)

    def test_rejects_newer_2024_value(self):
        self.check_modified(
            self.latest, self.latest.replace("77.89", "78.8"), "2024 archived total CSI mismatch"
        )

    def test_rejects_missing_year(self):
        self.check_modified(self.latest, "", "coverage mismatch")

    def test_rejects_duplicate_year(self):
        self.check_modified(self.latest, self.latest * 2, "Duplicate")

    def test_rejects_wrong_vector(self):
        self.check_modified(
            self.latest, self.latest.replace("v44312461", "v0"), "Unexpected unit or vector"
        )

    def test_rejects_missing_violent_observation_from_1998(self):
        self.check_modified(self.violent, "", "coverage mismatch", verify_archived_charts)

    def test_rejects_wrong_unit_in_provincial_series(self):
        self.check_modified(
            self.alberta,
            self.alberta.replace(",Index,", ",Percent,"),
            "Unexpected unit or vector.*Alberta",
            verify_archived_charts,
        )

    def test_rejects_provincial_value_from_a_different_snapshot(self):
        parts = self.alberta.split(",")
        parts[5] = str(Decimal(parts[5]) + 1)
        self.check_modified(
            self.alberta, ",".join(parts), "2024 archived Alberta .* mismatch", verify_archived_charts
        )
