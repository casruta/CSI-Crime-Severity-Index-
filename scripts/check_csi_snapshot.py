"""Check the committed Canadian total CSI against a pinned StatCan release."""

import csv
import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parents[1] / "Clean Data" / "crime_severity_cleaned.csv"
YEARS = set(range(1998, 2025))
METRIC = "Crime severity index"
VECTOR = "v44312461"
# Table 1, July 22, 2025 release: national total CSI, 2014–2024, in order.
ARCHIVED_TOTALS = (
    "66.9", "70.4", "72.0", "73.6", "75.6", "79.7",
    "73.9", "74.9", "78.8", "81.2", "77.9",
)


def verify_snapshot(path=CSV_PATH):
    values = {}
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        required = {"year", "geography", "metric", "unit", "vector", "value"}
        if not required.issubset(reader.fieldnames or ()):
            raise ValueError("Missing required CSI columns")
        for row in reader:
            if (row["geography"], row["metric"]) != ("Canada", METRIC):
                continue
            year = int(row["year"])
            if year in values:
                raise ValueError(f"Duplicate Canadian total CSI for {year}")
            if (row["unit"], row["vector"]) != ("Index", VECTOR):
                raise ValueError(f"Unexpected unit or vector for {year}")
            value = Decimal(row["value"])
            if not value.is_finite() or value <= 0:
                raise ValueError(f"Invalid Canadian total CSI for {year}")
            values[year] = value

    if values.keys() != YEARS:
        raise ValueError(f"Snapshot coverage mismatch: missing {sorted(YEARS - values.keys())}, "
                         f"extra {sorted(values.keys() - YEARS)}")
    for year, expected in enumerate(ARCHIVED_TOTALS, start=2014):
        observed = values[year].quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
        if observed != Decimal(expected):
            raise ValueError(f"{year} archived total CSI mismatch: expected {expected}, got {observed}")
    change = 100 * (values[2024] / values[2023] - 1)
    if change.quantize(Decimal("1"), rounding=ROUND_HALF_UP) != Decimal("-4"):
        raise ValueError(f"2024 year-over-year change does not match the release: {change:.2f}%")
    return values, change


def main():
    try:
        values, change = verify_snapshot()
    except (OSError, TypeError, ValueError, InvalidOperation) as exc:
        print(f"CSI snapshot check failed: {exc}", file=sys.stderr)
        return 1
    print(f"Canada total CSI: {len(values)} retained years; "
          f"{len(ARCHIVED_TOTALS)} match the archived release.")
    print(f"2023: {values[2023]:.2f}; 2024: {values[2024]:.2f}; change: {change:+.2f}%.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
