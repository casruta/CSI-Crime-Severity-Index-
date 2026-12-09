"""Compare Canada and jurisdictional CSI in 2019 and 2025 using one release."""

import argparse
import csv
from decimal import Decimal
from hashlib import sha256
from io import StringIO, TextIOWrapper
from pathlib import Path
from zipfile import ZipFile

from build_csi_profiles import GEOGRAPHIES, MEASURES, change, precision

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "Analysis" / "data"
SOURCE = DATA / "statcan-csi-2019-2025.csv"
RESULTS = DATA / "csi-2019-2025-comparison.csv"
FIGURE = ROOT / "Analysis" / "plots" / "07_change_2019_2025.png"
YEARS = ("2019", "2025")
ARCHIVE_SHA256 = "f156f446e793ddafdaa0982c0f005d027d79355956bb92631b3dfee00f33020d"
SOURCE_FIELDS = ("year", "geography", "dguid", "measure", "vector", "unit", "value", "status")
RESULT_FIELDS = (
    "geography", "measure", "vector", "baseline_year", "comparison_year", "baseline_csi",
    "comparison_csi", "change_points", "change_percent",
)


def csv_text(fields, rows):
    output = StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()


def extract_source(archive):
    if sha256(archive.read_bytes()).hexdigest() != ARCHIVE_SHA256:
        raise ValueError("The ZIP differs from the pinned July 2026 Statistics Canada download")
    rows = []
    with ZipFile(archive) as download, download.open("35100026.csv") as data:
        for row in csv.DictReader(TextIOWrapper(data, encoding="utf-8-sig", newline="")):
            geography = row["GEO"].split(" [", 1)[0]
            if geography in GEOGRAPHIES and row["REF_DATE"] in YEARS and row["Statistics"] in MEASURES:
                rows.append(dict(
                    year=row["REF_DATE"], geography=geography, dguid=row["DGUID"],
                    measure=MEASURES[row["Statistics"]], vector=row["VECTOR"], unit=row["UOM"],
                    value=row["VALUE"], status=row["STATUS"],
                ))
    rows.sort(key=lambda row: (row["geography"], row["measure"], row["year"]))
    return csv_text(SOURCE_FIELDS, rows)


def comparisons(source):
    expected = {(geo, measure, year) for geo in GEOGRAPHIES for measure in MEASURES.values() for year in YEARS}
    observations = {}
    for row in csv.DictReader(StringIO(source)):
        key = (row["geography"], row["measure"], row["year"])
        if key in observations or key not in expected or row["unit"] != "Index":
            raise ValueError(f"Unexpected CSI observation for {key}")
        value = Decimal(row["value"])
        if not value.is_finite() or value <= 0:
            raise ValueError(f"Invalid CSI value for {key}")
        observations[key] = row
    if observations.keys() != expected:
        raise ValueError(f"Missing CSI observations: {sorted(expected - observations.keys())}")

    rows = []
    for geo in GEOGRAPHIES:
        for measure in MEASURES.values():
            start, end = (observations[geo, measure, year] for year in YEARS)
            if not start["vector"] or start["vector"] != end["vector"] or start["dguid"] != end["dguid"]:
                raise ValueError(f"Series identifier changed for {geo}, {measure}")
            points, percent = change(Decimal(start["value"]), Decimal(end["value"]))
            rows.append(dict(
                geography=geo, measure=measure, vector=start["vector"], baseline_year=YEARS[0],
                comparison_year=YEARS[1], baseline_csi=start["value"], comparison_csi=end["value"],
                change_points=precision(points, 2), change_percent=precision(percent, 2),
            ))
    return rows


def render_figure(rows):
    from matplotlib.backends.backend_agg import FigureCanvasAgg
    from matplotlib.figure import Figure
    from plot_national_csi import BACKGROUND, GRID, SECONDARY_TEXT, TEXT

    totals = sorted(
        (row for row in rows if row["measure"] == "Total"),
        key=lambda row: row["change_percent"],
    )
    labels = [row["geography"].replace("Newfoundland and Labrador", "Newfoundland & Labrador") for row in totals]
    values = [row["change_percent"] for row in totals]
    colours = ["#FFD181" if value > 0 else "#82CFEF" for value in values]

    figure = Figure(figsize=(9, 7.7), dpi=150, facecolor=BACKGROUND)
    FigureCanvasAgg(figure)
    axes = figure.add_axes((0.31, 0.137, 0.655, 0.705), facecolor=BACKGROUND)
    figure.text(0.045, 0.934, "Total crime severity, 2019–2025", color=TEXT, fontsize=24, weight="bold")
    figure.text(0.045, 0.886, "2019 pre-COVID baseline", color=SECONDARY_TEXT, fontsize=15)
    figure.text(0.045, 0.025, "Source: Statistics Canada, table 35-10-0026-01, July 2026 release",
                color=SECONDARY_TEXT, fontsize=11)

    bars = axes.barh(labels, values, color=colours, height=0.64)
    for bar, row, value in zip(bars, totals, values):
        if row["geography"] == "Canada":
            bar.set_hatch("//")
            bar.set_edgecolor(BACKGROUND)
        offset = 5 if value >= 0 else -5
        axes.annotate(f"{value:+.1f}%", (value, bar.get_y() + bar.get_height() / 2),
                      xytext=(offset, 0), textcoords="offset points", color=TEXT, va="center",
                      ha="left" if value >= 0 else "right", fontsize=11)
    axes.set_xlim(-36, 36)
    axes.set_xticks([-30, -20, -10, 0, 10, 20, 30])
    axes.set_xlabel("Change in total Crime Severity Index (%)", color=TEXT, fontsize=13, labelpad=8)
    axes.tick_params(colors=TEXT, labelsize=11, length=0, pad=6)
    axes.spines[:].set_visible(False)
    axes.axvline(0, color=SECONDARY_TEXT, linewidth=1)
    axes.set_axisbelow(True)
    axes.grid(axis="x", color=GRID, linewidth=0.8)
    figure.savefig(FIGURE)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="verify and extract the pinned Statistics Canada ZIP")
    parser.add_argument("--check", action="store_true", help="check the committed comparison CSV")
    args = parser.parse_args()
    source = extract_source(args.archive) if args.archive else SOURCE.read_text(encoding="utf-8")
    rows = comparisons(source)
    result = csv_text(RESULT_FIELDS, rows)
    if args.check:
        if source != SOURCE.read_text(encoding="utf-8") or result != RESULTS.read_text(encoding="utf-8"):
            parser.exit(1, "The committed comparison data must be rebuilt.\n")
        print(f"Verified {len(rows)} CSI comparisons from the July 2026 release.")
        return
    if args.archive:
        SOURCE.write_bytes(source.encode("utf-8"))
    RESULTS.write_bytes(result.encode("utf-8"))
    render_figure(rows)


if __name__ == "__main__":
    main()
