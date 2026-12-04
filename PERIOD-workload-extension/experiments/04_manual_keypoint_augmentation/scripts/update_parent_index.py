#!/usr/bin/env python3
"""Add experiment 04 to the existing PERIOD-reproduction README indexes.

Run after extracting the package into the PERIOD-reproduction repository root:
  python3 PERIOD-workload-extension/experiments/04_manual_keypoint_augmentation/scripts/update_parent_index.py --repo-root .
"""
import argparse
from pathlib import Path

WORKLOAD_INTRO_OLD = "The three studies cover complementary workload structures:"
WORKLOAD_INTRO_NEW = "The first three workload studies cover complementary workload structures; a separate manual Key Point augmentation study is also included:"
WORKLOAD_3 = "3. **Shared Read-only Memory-access Workload** — adds reads from a shared table initialized before worker creation; workers do not write to the table and no additional mutex is introduced. This study also uses a manually added scheduling point for the read site."
WORKLOAD_4 = "4. **Manual Key Point Augmentation** — adds one semantically selected source-level point to each of two CVE configurations and compares Baseline and Augmented runs under a fixed schedule budget. This is a separate instrumentation/configuration intervention, not an N-level workload sweep."
TREE_3 = "│   └── 03_shared_readonly_memory/"
TREE_4 = "│   ├── 03_shared_readonly_memory/\\n│   └── 04_manual_keypoint_augmentation/"
TABLE_3 = "| [Shared Read-only Memory](experiments/03_shared_readonly_memory/README.md) | Memory-access workload | Shared table is read-only in worker threads; one read site manually added to ConConfig | 175/180 |"
TABLE_4 = "| [Manual Key Point Augmentation](experiments/04_manual_keypoint_augmentation/README.md) | Static instrumentation / Key Point augmentation | One manually selected source location added to each of two CVE ConConfigs | 12/12 final run records complete* |"
RULE_7 = "7. The shared read-only study manually appends a read site to ConConfig. It is not evidence of automatic SVF discovery of additional static Key Points."
RULE_8 = "8. In the manual Key Point augmentation study, ConConfig entry count and runtime MaxKpNum are different metrics; adding one static entry does not guarantee one more dynamic Key Point. Error interleavings are not distinct bugs."
RULE_9 = "9. The manual augmentation study has a documented CVE-2017-15265 Rep 3 runner retry; see its README before interpreting the small-sample comparison."

SECTION = """## Additional Study: Manual Key Point Augmentation

| CVE | ConConfig entries (Baseline → Augmented) | Mean MaxKpNum | Mean error interleavings |
|---|---:|---:|---:|
| CVE-2013-1792 | 9 → 10 | 8 → 9 | 2.000 → 3.000 |
| CVE-2017-15265 | 16 → 17 | 11 → 11 | 1.333 → 1.667 |

The static configuration grew by one entry for each CVE, but the dynamic Key Point response differed and error-triggering interleavings did not decrease. CVE-2017-15265 Rep 3 was rerun after a Dry Run/calibration runner adjustment; the formal exploration retained `abort_on_error=1`. See the experiment README for the mixed initialization protocol and missing Rep 3 first-error index.

See [Manual Key Point Augmentation](experiments/04_manual_keypoint_augmentation/README.md), [run-level CSV](experiments/04_manual_keypoint_augmentation/results/runs.csv), and [summary CSV](experiments/04_manual_keypoint_augmentation/results/summary.csv).

*The 12/12 count refers to final run records; the initial-attempt audit CSV is retained separately.
"""

def replace_once(text, old, new, label):
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"Expected exactly one match for {label}; found {count}. No index files changed.")
    return text.replace(old, new, 1)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo-root", type=Path, default=Path("."))
    args = ap.parse_args()
    root = args.repo_root.resolve()
    ext = root / "PERIOD-workload-extension" / "README.md"
    main_readme = root / "README.md"
    if not ext.is_file() or not main_readme.is_file():
        raise SystemExit("Run this from the PERIOD-reproduction repository root.")

    e = ext.read_text(encoding="utf-8")
    if "04_manual_keypoint_augmentation" not in e:
        e = replace_once(e, WORKLOAD_INTRO_OLD, WORKLOAD_INTRO_NEW, "workload intro")
        e = replace_once(e, WORKLOAD_3, WORKLOAD_3 + "\n" + WORKLOAD_4, "workload list")
        e = replace_once(e, TREE_3, "│   ├── 03_shared_readonly_memory/\n│   └── 04_manual_keypoint_augmentation/", "repository tree")
        e = replace_once(e, TABLE_3, TABLE_3 + "\n" + TABLE_4, "overview table")
        e = replace_once(e, RULE_7, RULE_7 + "\n" + RULE_8 + "\n" + RULE_9, "interpretation rules")
        e = replace_once(e, "## Reproduction environment", SECTION + "\n\n## Reproduction environment", "additional study section")
        ext.write_text(e, encoding="utf-8")
        print("Updated PERIOD-workload-extension/README.md")
    else:
        print("Extension README already references experiment 04; skipping.")

    m = main_readme.read_text(encoding="utf-8")
    marker = "- Organized the experiment configurations, run-level CSVs, per-CVE summaries, figures, plotting/retry scripts, and methodology in [PERIOD-workload-extension](PERIOD-workload-extension/README.md)."
    bullet = marker + "\n- Added a separate manual Key Point augmentation study on CVE-2013-1792 and CVE-2017-15265: [Manual Key Point Augmentation](PERIOD-workload-extension/experiments/04_manual_keypoint_augmentation/README.md)."
    if "04_manual_keypoint_augmentation" not in m:
        m = replace_once(m, marker, bullet, "Week 4 summary")
        main_readme.write_text(m, encoding="utf-8")
        print("Updated root README.md")
    else:
        print("Root README already references experiment 04; skipping.")

if __name__ == "__main__":
    main()
