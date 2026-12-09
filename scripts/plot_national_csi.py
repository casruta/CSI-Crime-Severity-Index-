"""Render the Canada CSI series from the retained 1998–2024 snapshot."""

import csv
from pathlib import Path

from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure

from check_csi_snapshot import verify_archived_charts


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "Analysis" / "plots" / "06_national_csi_series"
YEARS = range(1998, 2025)
SERIES = {
    "Crime severity index": ("v44312461", "Total", "#F8CB76", "-"),
    "Violent crime severity index": ("v44312463", "Violent", "#75DBD1", "--"),
    "Non-violent crime severity index": ("v44312465", "Non-violent", "#C2B3FF", "-."),
}
BACKGROUND = "#0D1117"
TEXT = "#E6EDF3"
SECONDARY_TEXT = "#ACB8C4"
GRID = "#30363D"


def export_plot_rows(path, values):
    with path.open("w", encoding="utf-8", newline="") as target:
        writer = csv.writer(target, lineterminator="\n")
        writer.writerow(["year", "geography", "metric", "unit", "vector", "value"])
        for year in YEARS:
            for metric, (vector, *_style) in SERIES.items():
                writer.writerow([year, "Canada", metric, "Index", vector,
                                 values["Canada", metric, year]])


def render_chart(path, values):
    figure = Figure(figsize=(7.2, 5.0), dpi=150, facecolor=BACKGROUND)
    FigureCanvasAgg(figure)
    axes = figure.add_axes((0.117, 0.239, 0.829, 0.548), facecolor=BACKGROUND)

    figure.text(0.062, 0.904, "Crime severity in Canada", color=TEXT,
                fontfamily="DejaVu Sans", fontsize=27, fontweight="bold")
    figure.text(0.062, 0.828, "Police-reported CSI, 1998–2024   ·   2006 = 100",
                color=SECONDARY_TEXT, fontfamily="DejaVu Sans", fontsize=16)
    figure.text(0.062, 0.053, "Source: Statistics Canada, July 22, 2025 release, Chart 1",
                color=SECONDARY_TEXT, fontfamily="DejaVu Sans", fontsize=13)

    for metric, (_vector, label, colour, style) in SERIES.items():
        axes.plot(YEARS, [values["Canada", metric, year] for year in YEARS], label=label,
                  color=colour, linestyle=style, linewidth=2.9)

    axes.set_xlim(1997.4, 2024.6)
    axes.set_ylim(58, 132)
    axes.set_xticks([1998, 2006, 2014, 2019, 2024])
    axes.set_yticks([60, 80, 100, 120])
    axes.tick_params(axis="both", colors=SECONDARY_TEXT, length=0, labelsize=16, pad=8)
    axes.spines[:].set_visible(False)
    axes.set_axisbelow(True)
    axes.grid(axis="y", color=GRID, linewidth=0.8)
    figure.legend(loc="center left", bbox_to_anchor=(0.062, 0.145), ncols=3,
                  frameon=False, labelcolor=TEXT, handlelength=2.3, borderaxespad=0,
                  columnspacing=1.42, prop={"family": "DejaVu Sans", "size": 16})
    figure.savefig(path)


def main():
    values = verify_archived_charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    export_plot_rows(OUTPUT.with_suffix(".csv"), values)
    render_chart(OUTPUT.with_suffix(".png"), values)


if __name__ == "__main__":
    main()
