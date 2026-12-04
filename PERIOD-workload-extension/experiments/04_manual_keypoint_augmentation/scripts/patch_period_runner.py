#!/usr/bin/env python3
"""Patch PERIOD run_PDS.py for a Dry Run/calibration retry.

ASan is NOT disabled. Dry Run and default calibration use abort_on_error=0;
formal schedule exploration keeps abort_on_error=1.

Usage:
  python3 patch_period_runner.py /path/to/PERIOD/tool/DBDS/run_PDS.py --check
  python3 patch_period_runner.py /path/to/PERIOD/tool/DBDS/run_PDS.py
"""
import argparse
from pathlib import Path


def patch_runner(path: Path, check_only: bool = False) -> None:
    original = path.read_text(encoding="utf-8")
    lines = original.splitlines()

    dry_indices = [
        i for i, line in enumerate(lines)
        if line.lstrip().startswith("DryRun_Command")
        and "abort_on_error=1" in line
    ]
    already_dry = [
        i for i, line in enumerate(lines)
        if line.lstrip().startswith("DryRun_Command")
        and "abort_on_error=0" in line
    ]

    if len(dry_indices) == 1:
        lines[dry_indices[0]] = lines[dry_indices[0]].replace(
            "abort_on_error=1", "abort_on_error=0", 1
        )
    elif len(dry_indices) != 0 or len(already_dry) != 1:
        raise SystemExit("Cannot uniquely identify DryRun_Command; no change made.")

    pre_indices = [
        i for i, line in enumerate(lines)
        if "PRE_DBDS_Command = copy.deepcopy(DBDS_Command)" in line
    ]
    if len(pre_indices) != 1:
        raise SystemExit("Cannot uniquely identify PRE_DBDS_Command; no change made.")

    patch = (
        'PRE_DBDS_Command[3] = '
        'PRE_DBDS_Command[3].replace("abort_on_error=1", "abort_on_error=0")'
    )
    if patch not in lines:
        insert_at = None
        for j in range(pre_indices[0] + 1, min(pre_indices[0] + 8, len(lines))):
            if "PRE_DBDS_Command[4]" in lines[j]:
                insert_at = j + 1
                break
        if insert_at is None:
            raise SystemExit("Cannot locate PRE_DBDS_Command[4]; no change made.")
        lines.insert(insert_at, patch)

    updated = "\n".join(lines) + "\n"
    formal = "DBDS_Command = ['sudo','Dry_Run=0','DBDS_Run=1', 'ASAN_OPTIONS=abort_on_error=1:detect_leaks=0'"
    if formal not in updated:
        raise SystemExit("Formal exploration must retain abort_on_error=1; no change made.")

    if check_only:
        print("Patch check passed: Dry Run=0, calibration=0, formal exploration=1.")
        return

    backup = path.with_suffix(path.suffix + ".pre-kp-augmentation.bak")
    if not backup.exists():
        backup.write_text(original, encoding="utf-8")
    path.write_text(updated, encoding="utf-8")
    print(f"Patched {path}")
    print(f"Backup saved to {backup}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runner", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not args.runner.is_file():
        raise SystemExit(f"Runner not found: {args.runner}")
    patch_runner(args.runner, args.check)
