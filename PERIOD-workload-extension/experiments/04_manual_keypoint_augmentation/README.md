# Manual Key Point Augmentation on Two CVE Benchmarks

## 1. Motivation and research question

The PERIOD paper highlights the importance of Key Points in guiding schedule exploration. This study asks whether adding one semantically meaningful source-level scheduling point can expand the dynamic Key Point structure and improve bug-discovery effectiveness under a fixed exploration budget.

For each benchmark, one memory-access location absent from the original SVF-generated `ConConfig` was manually added to an augmented configuration. The original CVE source and bug-triggering logic were not modified.

The experiment does not assume that more Key Points must improve bug detection. It measures static configuration entries, runtime `MaxKpNum`, error-triggering interleavings, first-error test index, and wall-clock runtime.

## 2. Benchmarks and interventions

| Benchmark | Concurrency structure | Added source location | Meaning |
|---|---|---|---|
| CVE-2013-1792 | Shared keyring pointer / reference-count operations | `2013-1792.cpp:174` — `atomic_inc(&key->usage);` | Instrumentation point around a shared key reference-count update |
| CVE-2017-15265 | ALSA sequencer port linked-list manipulation and object lifetime | `2017-15265.cpp:168` — `next->prev = prev;` | Instrumentation point at a linked-list pointer update during deletion |

For each CVE:
- **Baseline:** original SVF-generated `ConConfig`.
- **Augmented:** same configuration plus exactly one manually selected source location.
- Original benchmark source code is unchanged.
- The added location was checked to be absent from the baseline configuration.

## 3. Fixed configuration

| Parameter | Setting |
|---|---:|
| Benchmarks | 2 CVEs |
| Conditions | Baseline and Augmented |
| Repetitions | 3 per condition |
| PERIOD depth bound | 4 |
| Schedule budget | 60 |
| Per-execution timeout | 5 seconds |
| Planned / final run records | 12 / 12 |
| Docker image | `wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc` |

A budget of 60 is finite and does not imply exhaustive schedule exploration.

## 4. Results

### 4.1 Static configuration entries and dynamic Key Points

| CVE | Condition | ConConfig entries | Mean MaxKpNum |
|---|---|---:|---:|
| CVE-2013-1792 | Baseline | 9 | 8 |
| CVE-2013-1792 | Augmented | 10 | 9 |
| CVE-2017-15265 | Baseline | 16 | 11 |
| CVE-2017-15265 | Augmented | 17 | 11 |

Both augmented configurations contain one additional static entry. The dynamic response differs: CVE-2013-1792 increases from 8 to 9, while CVE-2017-15265 remains at 11. Therefore, adding a static configuration entry does not guarantee an increase in runtime-observed Key Points.

![Static and dynamic Key Points](figures/01_keypoints.svg)

### 4.2 Error-triggering interleavings

| CVE | Baseline mean | Augmented mean |
|---|---:|---:|
| CVE-2013-1792 | 2.0000 | 3.0000 |
| CVE-2017-15265 | 1.3333 | 1.6667 |

Neither benchmark shows a reduction in error-triggering interleavings after augmentation. These values count error-triggering schedules/interleavings, not distinct bugs or vulnerabilities.

![Error-triggering interleavings](figures/02_error_interleavings.svg)

### 4.3 First-error test index

| CVE | Baseline mean | Augmented mean | Available observations |
|---|---:|---:|---|
| CVE-2013-1792 | 9.0 | 10.0 | 3 per condition |
| CVE-2017-15265 | 11.0 | 9.5 | 2 per condition |

CVE-2017-15265 Rep 3 completed and recorded error interleavings, but its first-error test index was not present in the supplied CSV. The missing value is not imputed.

![First-error test index](figures/04_first_error_test.svg)

### 4.4 Wall-clock runtime

| CVE | Baseline mean | Augmented mean |
|---|---:|---:|
| CVE-2013-1792 | 2.5960 s | 2.4051 s |
| CVE-2017-15265 | 2.4625 s | 2.3104 s |

The augmented runs have slightly lower observed mean wall-clock times in these small samples. With three repetitions per condition, this is descriptive only and is not evidence of a reliable efficiency improvement.

![Wall-clock runtime](figures/03_wall_time.svg)

## 5. Findings

1. **Static-to-dynamic gap:** one ConConfig entry was added for each CVE, but only CVE-2013-1792 showed an increase in mean dynamic `MaxKpNum`.
2. **No reduction in error schedules:** mean error-triggering interleavings increased from 2 to 3 for CVE-2013-1792 and from 1.3333 to 1.6667 for CVE-2017-15265.
3. **First-error behavior is not uniform:** CVE-2013-1792 moved from test index 9 to 10; the available CVE-2017-15265 observations moved from 11 to 9.5, with Rep 3 unavailable for this metric.
4. **Runtime differences are inconclusive:** the wall-clock means were slightly lower for Augmented, but the sample is too small to claim an efficiency improvement.

The cautious conclusion is that **manually adding a semantically relevant static Key Point does not necessarily increase the dynamic Key Points observed by PERIOD or improve bug-discovery effectiveness**. The response depends on the benchmark and selected source location.

## 6. Runner adjustment and audit trail

The first CVE-2017-15265 Rep 3 attempt stopped during Dry Run after AddressSanitizer reported a heap-use-after-free and aborted before schedule exploration. Baseline and Augmented Rep 3 were rerun.

For the retry:
- Dry Run uses `ASAN_OPTIONS=abort_on_error=0`.
- Default-schedule calibration uses `ASAN_OPTIONS=abort_on_error=0`.
- Formal schedule exploration retains `ASAN_OPTIONS=abort_on_error=1`.

ASan was not disabled. The final run-level CSV records all 12 runs as complete; the original initial-attempt CSV is retained for audit.

**Protocol caveat:** CVE-2017-15265 Rep 1 and Rep 2 completed before the runner adjustment; Rep 3 was completed after it. Formal exploration retained the same abort-on-error setting, but Dry Run/calibration behavior differed. For strict repeatability, all six CVE-2017-15265 runs should be repeated with one identical runner version.

## 7. Limitations

- Only two CVE benchmarks and one added point per benchmark were evaluated.
- Each condition has three repetitions and a fixed schedule budget of 60.
- The finite budget does not provide exhaustive schedule coverage.
- CVE-2017-15265 Rep 3 first-error test index is missing from the supplied CSV, although the run completed and its error-interleaving count was recorded.
- CVE-2017-15265 Rep 3 used the patched Dry Run/calibration behavior.
- ConConfig entry count and runtime `MaxKpNum` are reported, but DKPS cardinality/coverage was not directly measured. No measured DKPS-expansion claim is made.
- Raw per-run PERIOD logs and compiled binaries were not included in the uploaded materials. The run-level CSVs preserve the supplied measurements and initial-attempt audit trail.

## 8. Files

```text
04_manual_keypoint_augmentation/
├── README.md
├── manifest.json
├── results/
│   ├── runs.csv
│   ├── runs_initial_attempt.csv
│   └── summary.csv
├── figures/
│   ├── 01_keypoints.svg
│   ├── 02_error_interleavings.svg
│   ├── 03_wall_time.svg
│   └── 04_first_error_test.svg
└── scripts/
    ├── analyze_results.py
    ├── patch_period_runner.py
    └── update_parent_index.py
```

## 9. Analysis and runner helper

Regenerate summary statistics and figures from `results/runs.csv`:

```bash
python3 scripts/analyze_results.py
```

Inspect the runner patch helper:

```bash
python3 scripts/patch_period_runner.py --help
```

**Contributor: 1240016737 刘语萱.**
