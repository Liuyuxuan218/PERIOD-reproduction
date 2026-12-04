#!/usr/bin/env python3
"""Regenerate summary.csv and SVG figures from results/runs.csv."""
import csv
import math
from pathlib import Path
from statistics import mean, stdev

HERE = Path(__file__).resolve().parents[1]
RESULTS = HERE / "results"
FIGURES = HERE / "figures"
RUNS = RESULTS / "runs.csv"
SUMMARY = RESULTS / "summary.csv"
METRICS = ("MaxKpNum", "first_error_test", "error_interleavings",
           "timeouts", "wall_seconds", "Runtime_raw")


def number(value):
    if value is None or value.strip() == "":
        return None
    try:
        x = float(value)
        return x if math.isfinite(x) else None
    except ValueError:
        return None


def read_rows():
    with RUNS.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def make_summary(rows):
    out = []
    for cve in ("2013-1792", "2017-15265"):
        for condition in ("baseline", "augmented"):
            group = [r for r in rows if r["CVE"] == cve and r["group"] == condition]
            first = group[0]
            item = {
                "CVE": "CVE-" + cve,
                "condition": condition,
                "ConConfig_entries": first[
                    "baseline_static_KP" if condition == "baseline"
                    else "augmented_static_KP"
                ],
            }
            for metric in METRICS:
                vals = [number(r.get(metric, "")) for r in group]
                vals = [x for x in vals if x is not None]
                item[metric + "_mean"] = round(mean(vals), 4) if vals else ""
                item[metric + "_sd"] = round(stdev(vals), 4) if len(vals) > 1 else ""
                item[metric + "_n"] = len(vals)
            out.append(item)
    return out


def write_summary(rows):
    with SUMMARY.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def svg(path, title, ylabel, groups, ymax, note=""):
    W, H, L, R, T, B = 960, 470, 90, 35, 80, 105
    PW, PH = W-L-R, H-T-B
    colors = {"baseline": "#65758b", "augmented": "#2674a6"}
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        '<rect width="100%" height="100%" fill="white"/>',
        f'<text x="{W/2}" y="35" text-anchor="middle" font-size="22" font-family="Arial" font-weight="bold">{title}</text>',
        f'<text x="25" y="{T+PH/2}" transform="rotate(-90 25 {T+PH/2})" text-anchor="middle" font-size="14" font-family="Arial">{ylabel}</text>',
    ]
    for i in range(5):
        value = ymax*i/4
        y = T+PH-PH*i/4
        parts += [
            f'<line x1="{L}" y1="{y}" x2="{L+PW}" y2="{y}" stroke="#d9dee5"/>',
            f'<text x="{L-12}" y="{y+5}" text-anchor="end" font-size="12" font-family="Arial">{value:g}</text>',
        ]
    slot = PW/len(groups)
    bw = min(72, slot*.25)
    for i, g in enumerate(groups):
        center = L+slot*(i+.5)
        for j, key in enumerate(("baseline", "augmented")):
            value = g.get(key)
            if value is None:
                continue
            x = center + (-bw-5 if j == 0 else 5)
            bh = PH*value/ymax
            y = T+PH-bh
            parts += [
                f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" fill="{colors[key]}"/>',
                f'<text x="{x+bw/2}" y="{max(T+14,y-8)}" text-anchor="middle" font-size="13" font-family="Arial">{value:.2f}</text>',
            ]
        parts.append(f'<text x="{center}" y="{T+PH+28}" text-anchor="middle" font-size="13" font-family="Arial">{g["label"]}</text>')
        if g.get("annotation"):
            parts.append(f'<text x="{center}" y="{T+PH+48}" text-anchor="middle" font-size="11" fill="#555" font-family="Arial">{g["annotation"]}</text>')
    ly = H-27
    parts += [
        f'<rect x="{W/2-115}" y="{ly-13}" width="16" height="12" fill="{colors["baseline"]}"/>',
        f'<text x="{W/2-92}" y="{ly-3}" font-size="13" font-family="Arial">Baseline</text>',
        f'<rect x="{W/2+5}" y="{ly-13}" width="16" height="12" fill="{colors["augmented"]}"/>',
        f'<text x="{W/2+28}" y="{ly-3}" font-size="13" font-family="Arial">Augmented</text>',
    ]
    if note:
        parts.append(f'<text x="{W/2}" y="{H-52}" text-anchor="middle" font-size="11" fill="#555" font-family="Arial">{note}</text>')
    parts.append("</svg>")
    path.write_text("\n".join(parts), encoding="utf-8")


def main():
    FIGURES.mkdir(parents=True, exist_ok=True)
    rows = read_rows()
    summary = make_summary(rows)
    write_summary(summary)
    lookup = {(r["CVE"], r["condition"]): r for r in summary}

    def v(cve, cond, metric):
        x = lookup[(cve, cond)][metric + "_mean"]
        return float(x) if x != "" else None

    svg(FIGURES/"01_keypoints.svg", "Static ConConfig Entries vs Dynamic MaxKpNum",
        "Count", [
            {"label":"2013 static","baseline":9,"augmented":10},
            {"label":"2013 dynamic","baseline":8,"augmented":9},
            {"label":"2017 static","baseline":16,"augmented":17},
            {"label":"2017 dynamic","baseline":11,"augmented":11},
        ], 18, "ConConfig entries and runtime MaxKpNum are distinct measures.")

    svg(FIGURES/"02_error_interleavings.svg", "Mean Error-triggering Interleavings",
        "Mean count", [
            {"label":"CVE-2013","baseline":v("CVE-2013-1792","baseline","error_interleavings"),
             "augmented":v("CVE-2013-1792","augmented","error_interleavings")},
            {"label":"CVE-2017","baseline":v("CVE-2017-15265","baseline","error_interleavings"),
             "augmented":v("CVE-2017-15265","augmented","error_interleavings")},
        ], 3.5, "Error-triggering schedules are not distinct bugs.")

    svg(FIGURES/"03_wall_time.svg", "Mean Wall-clock Runtime", "Seconds", [
        {"label":"CVE-2013","baseline":v("CVE-2013-1792","baseline","wall_seconds"),
         "augmented":v("CVE-2013-1792","augmented","wall_seconds")},
        {"label":"CVE-2017","baseline":v("CVE-2017-15265","baseline","wall_seconds"),
         "augmented":v("CVE-2017-15265","augmented","wall_seconds")},
    ], 3.2, "Three repetitions per condition; descriptive comparison only.")

    svg(FIGURES/"04_first_error_test.svg", "Mean First-error Test Index", "Test index", [
        {"label":"CVE-2013","baseline":v("CVE-2013-1792","baseline","first_error_test"),
         "augmented":v("CVE-2013-1792","augmented","first_error_test"),"annotation":"n=3 each"},
        {"label":"CVE-2017","baseline":v("CVE-2017-15265","baseline","first_error_test"),
         "augmented":v("CVE-2017-15265","augmented","first_error_test"),"annotation":"n=2 each; rep3 missing"},
    ], 12, "Lower test index means an earlier observed first error.")

    print(f"Processed {len(rows)} run records.")
    print(f"Summary: {SUMMARY}")
    print(f"Figures: {FIGURES}")


if __name__ == "__main__":
    main()
