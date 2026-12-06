# PERIOD Reproduction

This repository records our weekly work on setting up, understanding, and reproducing PERIOD.

## Weekly Progress

### Week 1 – Environment Setup and CVE Reproduction

- Set up the PERIOD development environment and configured the required LLVM/Clang toolchain.
- Built and tested PERIOD's static analysis components.
- Ran initial tests on Double Free and other concurrency-related benchmarks.
- Set up a separate Docker environment using the official PERIOD image to ensure a consistent reproduction environment.
- Reproduced CVE-2016-7911 using PERIOD with a bug depth of 3.
- Identified 8 error interleavings among 19 tested interleavings.
- Replayed all 8 generated schedules and confirmed the SEGV errors using AddressSanitizer.
- Organized the benchmark source code, schedules, logs, and reproduction scripts.

Additionally, a separate reproduction attempt was conducted using WSL2 (preserved in the archive).

**Contributors: 1240033600 赵士锦, 1240016737 刘语萱.**

---

### Week 2 – SCTBench Reproduction

**Objective.** The PERIOD column of Table 2 was reproduced with three repetitions per program, bug depth 3, and `run_PDS.py`, in the image recorded in [environment/README.md](environment/README.md).

**Summary.** Each comparison cell is placed in one of three classes. A cell is matched when the measured mean equals the published value. Where Table 2 prints `L`, equality with the configured schedule budget is treated as a match. A cell is roughly matched when the absolute relative difference is at most 20%. A cell is distinct when the difference exceeds that margin.

**Organization.** [SCTBench reproduction](SCTBench%20reproduction/README.md) is the entry point and holds the classified tables. The programs are divided into seven group directories: CS, CB, Chess, Inspect, Misc, Splash2, and RADBench. Each group contains its own README, environment note, manifest, and `scripts/run_sctbench.py` with `scripts/analyze.py`. Completed repetitions are stored under `results/cases/<program>/repNN/`, and `results/evidence.md` links the scheduler log for each repetition.

**Contributor: 1240019547 邱洋.**

---

### Week 3 – RQ3 Runtime Overhead Comparison

Compared **Native, PERIOD, IPB, IDB and PCT** on **10 programs across 4/7 SCTBench families**. Three sessions with ten adopted launches per configuration produced **1,500 timed launches**. Prepared the legacy environment, audited logs and replacement runs, and generated tables, plots, an Excel workbook and a report draft.

#### Setup and Coverage

- **Environment:** VirtualBox, 2 vCPUs, 2 GB RAM, Linux 3.16.0-77-generic, Ubuntu 18.04.5 chroot, Clang 10 and Maple/PIN 2.12. PERIOD commit: `b6f72a7`.
- **Metric:** child-process lifetime including startup, excluding compilation and profiling. Slowdown uses Native from the same session. Statistics are mean ± sample SD across three sessions.

| SCTBench family | Adopted programs | Coverage of the family |
|---|---|---:|
| CS | reorder_3_bad, reorder_4_bad, reorder_5_bad, reorder_10_bad | 4/18 |
| Inspect | qsort_mt | 1/2 |
| Chess | WSQ, IWSQ, IWSQWS, SWSQ | 4/4 |
| Misc | safestack | 1/1 |
| Splash2, CB, RADBench | Diagnostic checks only; no adopted formal timing data | 0/11 |
| **Total** | **Ten programs across four of seven families** | **10/36** |

#### Results

Native is in **seconds**; the other columns show **slowdown factors (x)**.

| Program | Native (s) | PERIOD (x) | IPB (x) | IDB (x) | PCT (x) |
|---|---:|---:|---:|---:|---:|
| CS.reorder_10_bad | 0.017956 ± 0.002743 | 4.33 ± 2.01 | 306.87 ± 47.43 | 305.92 ± 39.61 | 307.20 ± 42.30 |
| CS.reorder_3_bad | 0.016541 ± 0.003297 | 3.81 ± 0.85 | 333.01 ± 58.92 | 327.85 ± 54.53 | 316.17 ± 48.37 |
| CS.reorder_4_bad | 0.019163 ± 0.003136 | 3.16 ± 1.59 | 280.14 ± 48.06 | 289.10 ± 44.98 | 278.77 ± 46.97 |
| CS.reorder_5_bad | 0.015215 ± 0.000423 | 5.32 ± 2.69 | 357.55 ± 14.83 | 356.83 ± 3.36 | 359.48 ± 8.69 |
| Chess.IWSQ | 0.021805 ± 0.006202 | 2.03 ± 0.93 | 421.97 ± 105.16 | 416.98 ± 137.63 | 419.23 ± 137.22 |
| Chess.IWSQWS | 0.018917 ± 0.001877 | 8.35 ± 1.21 | 623.94 ± 60.56 | 615.44 ± 66.29 | 591.84 ± 77.58 |
| Chess.SWSQ | 0.019747 ± 0.003859 | 7.57 ± 1.67 | 625.16 ± 106.13 | 629.91 ± 118.62 | 628.09 ± 112.44 |
| Chess.WSQ | 0.020630 ± 0.004281 | 2.67 ± 0.96 | 438.15 ± 84.25 | 420.50 ± 104.28 | 425.94 ± 89.32 |
| Inspect.qsort_mt | 0.017981 ± 0.002120 | 6.27 ± 0.86 | 394.17 ± 53.02 | 370.10 ± 44.00 | 377.59 ± 27.58 |
| Misc.safestack | 0.019747 ± 0.004307 | 2.42 ± 1.34 | 307.21 ± 56.17 | 314.62 ± 46.32 | 297.66 ± 61.28 |

PERIOD's measured slowdown is **2.03–8.35x**, versus **278.77–629.91x** for IPB/IDB/PCT. PERIOD is lower for every selected program. The existing plots, workbook and report cover nine programs; SWSQ adds 150 launches and is included in this table.

#### Additional Checks

| Program / configuration | Finding | Status |
|---|---|---|
| LU / Native | `numFinished == P` assertion, exit `-6` | Target failure; early checking versus a lost update remains unresolved |
| LU / PCT | `std::out_of_range` | Tool-path failure; cause unresolved |
| stringbuffer / Native | LeakSanitizer: 72 bytes in two allocations | Leak report |
| stringbuffer / Maple, PERIOD | Maple timeouts/abnormal race-analysis exit; PERIOD smoke check passed | Not included in formal timing |
| boundedBuffer / PERIOD | One retest completed; two preanalysis timeouts | Intermittent stall; no confirmed deadlock cause |
| RADBench.bug2 | Missing JS 1.7.0 and NSPR 4.6.7 source archives at checked paths | Build preparation blocked |

#### Artifacts and Limitations

- [Program records and code](SCTBench%20RQ3Comparison/README.md), [comparison table](SCTBench%20RQ3Comparison/results/summary.md) and [scripts](SCTBench%20RQ3Comparison/scripts/README.md).
- Nine-program [figure](SCTBench%20RQ3Comparison/results/figures/nine.png), [Excel workbook](SCTBench%20RQ3Comparison/results/nine-programs/rq3-results-9-programs.xlsx) and [report draft](SCTBench%20RQ3Comparison/results/nine-programs/RQ3-report-draft.pdf).

The results support the qualitative direction of Figure 7 on this subset. Exact paper values have not been reproduced. Startup cost, the VM/toolchain and reduced launch budget limit comparability; their separate effects have not been isolated. Equal launch counts do not imply equal schedule coverage. Retained target assertions are classified separately from tool failures. Clean-machine reproduction and a unified ten-program figure/report remain unvalidated or incomplete.

**Contributor: 1240024116 梁羽帆.**

### Week 4 – PERIOD Workload Extension and Robustness Evaluation

**Goal and motivation.** I evaluated how different workload structures affect PERIOD's Key Points (KPs), first-error discovery, failing schedules, and search cost. A further experiment was motivated by **Limitation 2 of the paper: potentially insufficient coverage of meaningful Key Points**. I asked whether manually adding a semantically meaningful scheduling point could improve bug discovery—or simply add exploration overhead.

**Experiments and file guide**

| Study | What I did | Detailed README |
|---|---|---|
| **1. Shared Mutex + Counter** | Added a shared mutex-protected counter to 10 CVE benchmarks; varied workload level `N = 0, 1, 2, 3, 4, 8`. 178/180 runs completed. | [Open experiment README](PERIOD-workload-extension/experiments/01_shared_mutex_counter/README.md) |
| **2. Thread-local Mutex** | Added a separate local mutex lifecycle to each worker, without sharing the added mutex across threads. 166/180 runs completed. | [Open experiment README](PERIOD-workload-extension/experiments/02_thread_local_mutex/README.md) |
| **3. Shared Read-only Memory** | Added worker-side reads from a shared table initialized before thread creation; the read site was manually added to `ConConfig`. 175/180 runs completed. | [Open experiment README](PERIOD-workload-extension/experiments/03_shared_readonly_memory/README.md) |
| **4. Manual Key Point Augmentation** | Added one manually selected source-level point to each of two CVEs, then compared Baseline and Augmented configurations (three repetitions per condition). | [Open experiment README](PERIOD-workload-extension/experiments/04_manual_keypoint_augmentation/README.md) |

**Main findings.** In the three workload studies, increasing `N` increased the recorded KP count, but did not increase failing schedules; search time generally rose, while first-error discovery did not consistently improve. In the manual augmentation study, each CVE gained one static `ConConfig` entry, but the dynamic `MaxKpNum` increased for only one benchmark, and error-triggering interleavings did not decrease.

**Takeaway.** **More Key Points do not automatically mean more bugs found.** KPs guide schedule exploration, but their value depends on whether they participate in feasible, bug-relevant interleavings. KP counts should therefore be considered together with bug-triggering schedules, first-error discovery, and exploration cost.

**How to review the work.** Start with the [Workload Extension overview README](PERIOD-workload-extension/README.md) for the shared motivation, configurations, and cross-experiment comparison. Then open each experiment README above for its design, results, figures, CSV data, scripts, and reproduction notes. The manual-augmentation README also documents its runner adjustment and limitations.

**Contributor: 1240016737 刘语萱**

---

#### CVE Benchmark Reproduction – 赵士锦 (1240033600)

Reproduced six CVE concurrency benchmarks using the official PERIOD environment.

- **Manual Reproduction:**
  - [CVE-2009-3547](CVE%20reproduction/CVE-2009-3547/README.md): Manually performed compilation, instrumentation, PERIOD scheduling exploration, and error replay by following the benchmark reproduction instructions.

- **Script-based Reproduction:**
  - [CVE-2013-1792](CVE%20reproduction/CVE-2013-1792/README.md)
  - [CVE-2015-7550](CVE%20reproduction/CVE-2015-7550/README.md)
  - [CVE-2016-1972](CVE%20reproduction/CVE-2016-1972/README.md)
  - [CVE-2016-9806](CVE%20reproduction/CVE-2016-9806/README.md)
  - [CVE-2017-15265](CVE%20reproduction/CVE-2017-15265/README.md)

  Each benchmark provides four scripts: `config.sh`, `run_experiment.sh`, `check_results.py`, and `replay_errors.sh`.

Detailed reproduction procedures, experimental logs, result summaries, and AddressSanitizer replay records are preserved in the corresponding benchmark directories.

**Contributor: 1240033600 赵士锦.**

---

### IPB and PCT Comparison

**Objective.** The IPB and PCT columns of Table 1 were measured on six ConVul CVE programs, with ten campaigns of each scheduler. Both schedulers are the Maple and Pin implementations in SCTBench. These campaigns use an Ubuntu 14.04 guest. Pin 2.12 does not run in the PERIOD container used for the Table 2 measurements.

**Summary.** The same three classes are used. A cell is matched when the measured value equals the published value, roughly matched when the absolute relative difference is at most 20%, and distinct when the difference exceeds that margin. For IPB, the three quantities are the first-bug schedule, the number of schedules explored, and the number of buggy schedules. For PCT, the quantities are the first-bug schedule and the number of buggy schedules.

**Organization.** [CVE Comparison](CVE%20Comparison/README.md) is the entry point. [results.md](CVE%20Comparison/results.md) holds the classified tables. [REPRODUCE.md](CVE%20Comparison/REPRODUCE.md) gives the guest construction and the command for one campaign. The directories `IPB/` and `PCT/` each contain a protocol, an environment note, and the campaign records under `results/cases/<CVE>/repNN/`.

**Contributor: 1240019547 邱洋.**

---