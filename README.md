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

Contributors: 1240033600 赵士锦, 1240016737 刘语萱.

### Week 2 – SCTBench Reproduction

- I reproduced the 36 SCTBench programs in Table 2. The programs belong to seven groups: CS (18), CB (3), Chess (4), Inspect (2), Misc (1), Splash2 (3), and RADBench (5). I aimed for three repetitions per program.
- I used the official image `wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc`, which provides Ubuntu 18.04.5, GCC 7.5.0, Clang/LLVM 10.0.0, Python 3.6.9, and PERIOD commit `b6f72a7`. I set bug depth 3 and a schedule budget of 10,000, or 100,000 for `CS.twostage_100_bad`. My host was an Intel Core i7-13650HX under WSL2.
- I submitted 105 valid repetitions. `CS.account_bad`, `CS.queue_bad`, `Splash2.barnes`, `Splash2.fft`, and `RADBench.bug3` now have three valid repetitions. I recovered the repetitions that were missing from my first submission from the local experiment tree, together with their scheduler logs. `RADBench.bug4` still has no valid run in my submission. Its three attempts stop during PERIOD's 5-second dry run, before any schedule is explored, so I do not record them as a failure to find a bug.
- In the CS group I ran 18 programs from `evaluation/CS`, with 2 to 100 threads. Table 2 labels most of them AF and two of them DL, at published depths of 1 or 2. My runs of `CS.reorder_3_bad`, `CS.reorder_4_bad`, and `CS.reorder_5_bad` match Table 2. My run of `CS.deadlock01_bad` matches the published total of 14 schedules and records 6 timeouts with 0 errors.
- In the CB group I ran aget, stringbuffer, and pbzip2 from `evaluation/CB`. Table 2 labels aget and stringbuffer AF, and lists BOF, NPD, and UAF rows for pbzip2. My run of `CB.stringbuffer` matches the published total of 163 schedules. My run of `CB.pbzip2` recorded 104 ± 8.9 error interleavings.
- In the Chess group I ran four 3-thread work-stealing queues from `evaluation/Chess`. Table 2 labels WSQ and IWSQ AF at depth 3, and lists both BOF and AF for SWSQ and IWSQWS, whose schedule column is marked L. My run of `Chess.WSQ` matches the published count of 15 error interleavings. My runs of `Chess.SWSQ` and `Chess.IWSQWS` recorded 10,001 schedules.
- In the Inspect group I ran `qsort_mt` (3 threads) and `boundedBuffer` (4 threads) from `evaluation/Inspect_benchmarks`. Table 2 labels both AF at depth 2. My run of `Inspect.qsort_mt` found the first bug at schedule 27, matching Table 2. Both of my runs recorded 10,001 schedules.
- In the Misc group I ran SafeStack, a 3-thread program from `evaluation/SafeStack`. Table 2 labels it AF, marks the bug depth as not applicable, and reports no bug across 6,519 schedules. My run recorded 0 errors in 135 schedules.
- In the Splash2 group I ran barnes, fft, and lu from `evaluation/Splash2`. Each program has 2 threads and is labeled AF at depth 1. Table 2 marks the schedule column L for barnes and fft, and lists 6,129 schedules for lu. In my runs the first bug occurred at schedule 2 for all three programs, and I recorded 10,001 schedules.
- In the RADBench group I ran five 2-thread programs from `evaluation/RADBench`. Table 2 labels bug2 through bug4 AF and bug5 and bug6 DL. It marks the schedule column L for bug2 through bug5, and lists 2,950 schedules for bug6. My run of `RADBench.bug5` recorded 0 errors. My run of `RADBench.bug6` recorded 330 ± 11.5 timeouts, compared with 340 buggy schedules in Table 2.

Contributor: 1240019547 邱洋.

- [CS](SCTBench%20reproduction/CS/README.md)
- [CB](SCTBench%20reproduction/CB/README.md)
- [Chess](SCTBench%20reproduction/Chess/README.md)
- [Inspect](SCTBench%20reproduction/Inspect/README.md)
- [Misc](SCTBench%20reproduction/Misc/README.md)
- [Splash2](SCTBench%20reproduction/Splash2/README.md)
- [RADBench](SCTBench%20reproduction/RADBench/README.md)

### Week 3 – RQ3 Runtime Overhead Comparison

Compared Native, PERIOD, IPB, IDB and PCT on ten SCTBench programs, using three sessions and ten adopted launches per configuration per session (**1,500 adopted timed launches**).

#### 1. Environment

VirtualBox VM with 2 vCPUs and 2 GB RAM; Linux 3.16.0-77-generic; Ubuntu 18.04.5 chroot userland; Clang 10; Maple/PIN 2.12; PERIOD commit `b6f72a7b06d01ffa7114b640312873ec2578a5ea`. Prepared the environment and checked dependencies, tool startup and preliminary execution before formal measurements.

#### 2. Method

Native is the reference; PERIOD uses periodical scheduling, while IPB, IDB and PCT use Maple. Measured child-process lifetime, including startup, with compilation and profiling/discovery excluded. Calculated slowdown against Native in the same session and reported mean ± sample standard deviation across three sessions. Audited actual launches and logs, including retests and the replacement of the interrupted IWSQWS third-session block. Launches within a session are not independent repetitions.

#### 3. Workload Coverage and Data Collection

| SCTBench family | Adopted programs | Coverage of the family |
|---|---|---:|
| CS | reorder_3_bad, reorder_4_bad, reorder_5_bad, reorder_10_bad | 4/18 |
| Inspect | qsort_mt | 1/2 |
| Chess | WSQ, IWSQ, IWSQWS, SWSQ | 4/4 |
| Misc | safestack | 1/1 |
| Splash2, CB, RADBench | Diagnostic checks only; no adopted formal timing data | 0/11 |
| **Total** | **Ten programs across four of seven families** | **10/36** |

The main dataset contains nine programs and 1,350 adopted launches. I subsequently measured SWSQ (`StateWorkStealQueue`, a Chess benchmark) as a separate 150-launch supplement. SWSQ is included in the ten-program table below; the preserved nine-program figures, workbook and report draft exclude it.

#### 4. Measured Runtime Comparison

Native is mean observed child-process lifetime in **seconds**; the other columns are slowdown factors (**x**) relative to Native within the same session. Values are **mean ± sample standard deviation across three sessions**.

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

- Across the selected programs, PERIOD's mean paired slowdown ranges from **2.03–8.35x**, compared with **278.77–629.91x** for the measured IPB/IDB/PCT configurations. PERIOD has lower measured slowdown than each of the three Maple baselines for every selected program in this dataset.
- This supports a limited qualitative conclusion about relative runtime cost in the measured environment. It does not establish exact numerical reproduction of Figure 7, statistical significance, equal schedule coverage, or superior bug-finding effectiveness.
- The metric includes process and tool startup, so these numbers are not steady-state application overhead. Differences from the paper require matched settings and evidence before assigning a specific cause.

#### 5. Additional Compatibility Checks and Failure Analysis

| Program / configuration | Recorded evidence | Interpretation and status |
|---|---|---|
| Splash2.LU / Native | `numFinished == P` assertion; exit `-6`, no timeout | Target assertion triggered after startup. Source inspection found an unprotected completion increment and a check after the worker returns; the observed trace does not establish early checking versus a lost update. |
| Splash2.LU / PCT | `std::out_of_range`, abnormal termination | A PCT/tool-path failure was observed. Its exact cause remains unresolved. Other LU configurations are assessed separately. |
| CB.stringbuffer / Native | LeakSanitizer: 72 bytes in two allocations | Detector-reported leakage, not evidence that Native cannot execute the benchmark. |
| CB.stringbuffer / Maple and PERIOD | Maple checks included timeouts and an abnormal race-analysis exit; PERIOD passed its preliminary check | Compatibility remains incomplete. A preliminary PERIOD pass is not a formal timing result or proof of all-method compatibility. |
| Inspect.boundedBuffer / PERIOD | One retest completed; two timed out during default-scheduling preanalysis | Intermittent stalls. Kernel observations included futex waits and `sched_yield`; a specific user-space deadlock cause was not established. |
| RADBench.bug2 / build preparation | Required JS 1.7.0 and NSPR 4.6.7 archives absent at the checked locations | Dependency preparation blocked; five-configuration execution was not validated. |

These diagnostic outcomes are preserved separately from the 1,500 adopted launches. An untested program is not classified as incompatible, and a target assertion is not automatically classified as a tool failure.

#### 6. Output Files

The experiment produced the following files. The ten-program table includes SWSQ; the existing figure, Excel workbook and report draft cover the original nine programs.

| Output | What it shows | File |
|---|---|---|
| Comparison table | All ten programs and five configurations, with mean and standard deviation | [summary.md](SCTBench%20RQ3Comparison/results/summary.md) / [summary.csv](SCTBench%20RQ3Comparison/results/summary.csv) |
| Runtime figure | Visual comparison of the original nine programs | [nine.png](SCTBench%20RQ3Comparison/results/figures/nine.png) |
| Excel workbook | Nine-program measurements and statistical summaries | [Excel file](SCTBench%20RQ3Comparison/results/nine-programs/rq3-results-9-programs.xlsx) |
| Report draft | Nine-program experiment setup, results and analysis | [PDF](SCTBench%20RQ3Comparison/results/nine-programs/RQ3-report-draft.pdf) |
| Program records and code | Data and logs grouped by family and program; available source copies and common experiment scripts | [Program folders](SCTBench%20RQ3Comparison/README.md) / [Scripts](SCTBench%20RQ3Comparison/scripts/README.md) |

#### 7. Interpretation, Discrepancies and Limitations

PERIOD has lower measured slowdown than IPB, IDB and PCT for every selected program. This supports the qualitative direction of the paper's runtime-cost comparison on this subset; exact per-program numerical agreement with Figure 7 has not been established.

| Factor | Evidence in our experiment | Implication for comparison with the paper |
|---|---|---|
| Benchmark coverage | Ten of 36 programs, covering four of seven families; all Chess and Misc programs are included | Results describe the selected subset, not the complete collection. |
| Timing boundary | Child lifetime includes process/tool startup; Native means are approximately 0.015–0.022 seconds | Startup contributes to the reported ratio and may be substantial for short programs. Its individual contribution has not been isolated by a controlled test. |
| Environment and configuration | Recorded VM/chroot environment, legacy tools and reduced launch budget | These settings must be matched against the paper before attributing numerical differences to a specific cause. No controlled comparison isolates the effect of the VM or kernel. |
| Search budget | Ten adopted launches per session; profiling excluded; actual retests counted | Equal launch counts do not guarantee equal schedule coverage, exhaustive search or equal bug-finding probability. |
| Target outcomes | Documented target assertions are retained under the adoption rules; tool failures and timeouts are treated separately | Runtime results should be interpreted together with exit classifications rather than assuming every adopted launch completes normally. |

These are documented limits on comparability, not proven causes for every discrepancy. A unified ten-program figure and report, exact paper-value comparison and clean-machine validation of the historical scripts remain incomplete. Workload-extension studies belong to the separate Week 4 contributions.

**Contributor: 1240024116 梁羽帆.**

### Week 4 – PERIOD Workload Extension and Robustness Evaluation

- Investigated the robustness of PERIOD under different workload structures. The goal was to understand how controlled workload perturbations affect Key Points and DKPS-related schedule exploration, bug-discovery behavior, and exploration cost, including first-error discovery round, failing schedules, and runtime.
- Designed and evaluated three complementary workload extensions on 10 official CVE concurrency benchmarks:
  - **Shared Mutex + Counter Workload:** added a process-wide mutex protecting a shared counter, introducing shared writes and synchronization contention.
  - **Thread-local Mutex Workload:** added mutex creation and lock/unlock operations local to each worker, without sharing the added mutex across threads.
  - **Shared Read-only Memory-access Workload:** initialized a shared table before worker creation and added worker-side read-only accesses, without worker-side writes or an additional mutex. The read source site was manually added to ConConfig as a scheduling point.
- Used the same experiment matrix for each workload: workload levels `N = {0, 1, 2, 3, 4, 8}`, three repetitions per CVE and level (180 planned runs per workload), PERIOD depth bound 4, schedule budget 60, and a 5-second per-execution timeout. Runs used the pinned official image `wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc`.
- Collected and analyzed initial Key Point counts, first-error discovery rounds, failing schedules, search runtime, and run-completion status. The archived datasets contain 178/180 valid runs for Shared Mutex + Counter, 166/180 for Thread-local Mutex, and 175/180 for Shared Read-only Memory.
- Compared workload levels using benchmark-balanced summaries and matched N=0 versus N=8 runs. Across the three studies, the recorded Key Point count increased from N=0 to N=8, while the mean number of failing schedules did not increase. Search runtime also increased:

  | Workload | Key Points (N=0 → N=8) | First-error round* (N=0 → N=8) | Failing schedules (N=0 → N=8) | Runtime (N=0 → N=8) |
  |---|---:|---:|---:|---:|
  | Shared Mutex + Counter | 11.60 → 27.60 | 5.40 → 11.59 | 7.87 → 6.13 | 2.48s → 2.90s |
  | Thread-local Mutex | 11.60 → 21.60 | 5.37 → 9.56 | 7.87 → 6.60 | 2.51s → 3.18s |
  | Shared Read-only Memory | 13.60 → 19.60 | 9.70 → 9.80 | 8.10 → 7.40 | 3.02s → 4.06s |

  *First-error means include only benchmark groups with an observed first error; denominators can differ across workload levels. Failing schedules count error-triggering schedules/interleavings, not distinct bugs. Incomplete runs are retained and are not treated as zero.
- The results suggest that increasing workload or the recorded Key Point structure does not automatically improve bug-discovery effectiveness. The observed effects vary by benchmark and workload type, and greater workload can increase search cost without increasing the number of failing schedules. The shared read-only experiment is specifically a memory-access workload with a manually added scheduling point; it should not be interpreted as automatic SVF discovery of additional static Key Points.
- Organized the experiment configurations, run-level CSVs, per-CVE summaries, figures, plotting/retry scripts, and methodology in [PERIOD-workload-extension](PERIOD-workload-extension/README.md).

#### Additional Experiment – Manual Augmentation of Meaningful Key Points

**Motivation: Limitation 2 – Potentially Insufficient Coverage of Meaningful Key Points.**

Our analysis of the paper's second limitation raised a specific question: if static analysis does not identify some semantically meaningful scheduling points, could PERIOD miss useful opportunities to explore bug-triggering thread interleavings? Key Points guide where PERIOD can control and observe concurrent execution, and they contribute to the dynamic Key Point Slices (DKPSs) used during schedule exploration. Therefore, adding a meaningful Key Point may expose additional scheduling opportunities and could, in principle, help reveal existing concurrency bugs.

However, **the number of Key Points is not the same as the number of bugs**. A newly added point only helps when it participates in a feasible, bug-relevant interleaving. Its effect also depends on thread dependencies, execution reachability, and the finite schedule budget. More points may enlarge the candidate schedule space and increase exploration cost without improving bug discovery. Our hypothesis was therefore that manually adding a meaningful point might improve the exploration structure and bug-discovery effectiveness, but this needed to be tested rather than assumed.

- **Experimental design:** Selected one source-level memory-access point absent from the original SVF-generated `ConConfig` for each of two CVEs (CVE-2013-1792 and CVE-2017-15265). Compared the original configuration (**Baseline**) with a configuration containing exactly one additional manually selected point (**Augmented**). The original CVE source code and bug-triggering logic were unchanged. Each condition used three repetitions, PERIOD depth bound 4, and a schedule budget of 60 (12 final run records in total).
- **Results:**

  | CVE | Static ConConfig entries (Baseline → Augmented) | Dynamic MaxKpNum | Mean error-triggering interleavings |
  |---|---:|---:|---:|
  | CVE-2013-1792 | 9 → 10 | 8 → 9 | 2.00 → 3.00 |
  | CVE-2017-15265 | 16 → 17 | 11 → 11 | 1.33 → 1.67 |

  For CVE-2013-1792, the added static entry was also reflected in the dynamic `MaxKpNum`; for CVE-2017-15265, the dynamic value did not change. The mean error-triggering interleavings did not decrease in either benchmark. These are counts of error-triggering schedules/interleavings, **not counts of distinct bugs or vulnerabilities**. The observed wall-clock means were slightly lower in the Augmented runs, but three repetitions are insufficient to establish a reliable efficiency improvement. For CVE-2017-15265, the Rep 3 first-error index was unavailable, so its first-error comparison uses only two observations per condition.
- **Interpretation:** The experiment does not support a simple “more Key Points means more bugs found” relationship. Adding a static point does not guarantee an increase in runtime-observed Key Points, and a higher Key Point count alone does not establish better bug-discovery effectiveness. The broader three-workload study also showed that Key Points increased from N=0 to N=8 while mean failing schedules decreased. Together, these results suggest that the *semantic relevance and participation of a Key Point in feasible bug-triggering interleavings* matter more than the raw count alone.
- **Takeaway:** Key Points are important guidance for schedule exploration, but they are an exploration signal—not a direct measure of bug count or detection quality. PERIOD should be evaluated using Key Point structure together with bug-triggering schedules, first-error discovery, and exploration cost.

Detailed configuration, run-level data, summary tables, figures, retry notes, and analysis scripts are available in [Manual Key Point Augmentation](PERIOD-workload-extension/experiments/04_manual_keypoint_augmentation/README.md).

Contributor: 1240016737 刘语萱.

## IPB and PCT Contributions – 邱洋 (1240019547)

I add this section to the weekly progress records. I measured the IPB and PCT columns of Table 1 (GitHub: [Aeyoung0701](https://github.com/Aeyoung0701)).

I used SCTBench's Maple and Pin schedulers on the official ConVul CVE sources. I did not use PERIOD instrumentation. I put the protocol, environment record, campaign logs, and summary tables in each method directory.

### 1. Completed Programs

| Program | IPB result | PCT result |
|---|---|---|
| [CVE-2009-3547](Table%201%20baseline%20reproduction/IPB/README.md) | 10/10 detected; first 3, explored 46, buggy 6 | 10/10 detected; first 4 ± 2.7, buggy 3333.4 ± 48.5 |
| [CVE-2011-2183](Table%201%20baseline%20reproduction/IPB/README.md) | 10/10 detected; two groups of five campaigns | 10/10 detected; first 4 ± 2.7, buggy 3333.4 ± 48.5 |
| [CVE-2013-1792](Table%201%20baseline%20reproduction/IPB/README.md) | 10/10 detected; first 15, explored 321, buggy 18 | 10/10 detected; first 56.5 ± 26.1, buggy 190.3 ± 7.6 |
| [CVE-2015-7550](Table%201%20baseline%20reproduction/IPB/README.md) | 10/10 detected; first 8, explored 95, buggy 14 | 10/10 detected; first 12.3 ± 5.9, buggy 613.5 ± 25.5 |
| [CVE-2016-7911](Table%201%20baseline%20reproduction/IPB/README.md) | 10/10 detected; first 3, explored 122, buggy 38 | 10/10 detected; first 5.5 ± 3.5, buggy 2441.5 ± 1429.7 |
| [CVE-2016-9806](Table%201%20baseline%20reproduction/IPB/README.md) | 0/10 signal 11; explored 226, buggy 0 | 0/10 signal 11; buggy 0 |

I ran ten IPB campaigns and ten PCT campaigns for each program. I count a signal 11 crash as the program-level bug. Where Table 1 prints two bug rows, I keep both rows and I do not split the count between them.

### 2. Ten-campaign Experimental Results

For IPB I report schedules to the first bug, schedules explored, and buggy schedules. For PCT I report schedules to the first bug and buggy schedules over 10,000 schedules. Each entry is the mean ± sample standard deviation of my ten campaigns.

| Program | IPB first / explored / buggy | PCT first / buggy |
|---|---|---|
| CVE-2009-3547 | 3 ± 0 / 46 ± 0 / 6 ± 0 | 4 ± 2.7 / 3333.4 ± 48.5 |
| CVE-2011-2183 | 5.5 ± 2.6 / 104.5 ± 25.8 / 10 ± 4.2 | 4 ± 2.7 / 3333.4 ± 48.5 |
| CVE-2013-1792 | 15 ± 0 / 321 ± 0 / 18 ± 0 | 56.5 ± 26.1 / 190.3 ± 7.6 |
| CVE-2015-7550 | 8 ± 0 / 95 ± 0 / 14 ± 0 | 12.3 ± 5.9 / 613.5 ± 25.5 |
| CVE-2016-7911 | 3 ± 0 / 122 ± 0 / 38 ± 0 | 5.5 ± 3.5 / 2441.5 ± 1429.7 |
| CVE-2016-9806 | no signal 11 / 226 ± 0 / 0 ± 0 | no signal 11 / 0 ± 0 |

My `CVE-2011-2183` IPB campaigns form two groups of five. In five campaigns, bounds 0 through 4 explore 61 schedules and 5 buggy schedules. In the other five, bounds 0 through 4 explore 98 schedules and 11 buggy schedules, and the first bug is at schedule 8.

The PCT logs I saved for `CVE-2009-3547` and `CVE-2011-2183` name different source files. The signal 11 counts are the same in every repetition.

### 3. Comparison with Published Table 1

| Program | Column | Published | Measured | Relation |
|---|---|---|---|---|
| CVE-2009-3547 | IPB, bounds 0–4 | 3 / 36 / 5 | 3 / 36 / 5 | Match |
| CVE-2009-3547 | IPB, bounds 0–5 | — | 3 / 46 / 6 | Bound 5 is included in the executed protocol |
| CVE-2009-3547 | PCT buggy | 3333 | 3333.4 ± 48.5 | Beside the published count |
| CVE-2011-2183 | IPB, one group of five, bounds 0–4 | 8 / 98 / 11 | 8 / 98 / 11 | Match for that group |
| CVE-2013-1792 | IPB, bounds 0–5 | 15 / 321 / 18 | 15 / 321 / 18 | Match |
| CVE-2015-7550 | IPB, bounds 0–4 | 8 / 73 / 11 | 8 / 73 / 11 | Match for the first published row |
| CVE-2015-7550 | IPB, bounds 0–5 | — | 8 / 95 / 14 | Bound 5 is included in the executed protocol |
| CVE-2016-9806 | IPB explored | 226 | 226 | Match on the schedule count; buggy schedules are 0 |

My other measured cells differ from the printed Table 1 cells. I put the campaign logs and per-bound counts in the method READMEs.

### 4. Reproduction Artifacts and Documentation

I kept the materials needed to inspect the campaigns:

- My environment record, source checksums, and the scheduler protocol.
- Ten IPB campaign logs and ten PCT campaign logs for each program I finished.
- My per-campaign metrics and the summary tables I generated.

I ran the campaigns in an Ubuntu 14.04.6 guest, kernel 3.13.0-170-generic, under QEMU with WHPX, using Pin 2.12 from SCTBench commit `d59ab26ddaedcd575ffb6a1f5e9711f7d6d2d9f2` and GCC 4.8.

- [IPB](Table%201%20baseline%20reproduction/IPB/README.md)
- [PCT](Table%201%20baseline%20reproduction/PCT/README.md)

**Contributor: 1240019547 邱洋 (GitHub: [Aeyoung0701](https://github.com/Aeyoung0701)).**

---

## CVE Reproduction Contributions – 赵士锦 (1240033600)

This section supplements the previous weekly progress records and summarizes five CVE benchmark reproductions completed and documented by **1240033600 赵士锦** (GitHub: [livfoor](https://github.com/livfoor)).

The reproductions use the official PERIOD repository and preserve the original benchmark source files. Each benchmark directory contains its own reproduction guide, configuration, scripts, experiment logs, statistical summaries, and replay evidence.

### 1. Completed CVE Benchmarks

| Benchmark | Bug Type | Experiment Depth | Main Reproduction Result |
|---|---|---:|---|
| [CVE-2013-1792](CVE%20reproduction/CVE-2013-1792/README.md) | SEGV | 5 | 6 error interleavings in each run; first bug at schedule 13 |
| [CVE-2015-7550](CVE%20reproduction/CVE-2015-7550/README.md) | NPD (ASAN SEGV) | 5 | 6 error interleavings in each run; first bug at schedule 3 |
| [CVE-2016-1972](CVE%20reproduction/CVE-2016-1972/README.md) | SEGV, UAF, Double-free | 5 | 28 error interleavings per run, including all three observed error categories |
| [CVE-2016-9806](CVE%20reproduction/CVE-2016-9806/README.md) | Double-free | 3 | 4 buggy schedules in each run; first bug at schedule 6 |
| [CVE-2017-15265](CVE%20reproduction/CVE-2017-15265/README.md) | UAF | 5 | 1 UAF interleaving in each run; first bug at schedule 11 |

### 2. Three-run Experimental Results

The following table summarizes the recorded results of the three independent experiments for each benchmark.

| Benchmark | First Bug Schedule (Runs 1/2/3) | Total Schedules (Runs 1/2/3) | Error Interleavings per Run | Timeouts per Run |
|---|---:|---:|---:|---:|
| CVE-2013-1792 | 13 / 13 / 13 | 179 / 179 / 179 | 6 / 6 / 6 | Not reported in summary |
| CVE-2015-7550 | 3 / 3 / 3 | 14 / 14 / 14 | 6 / 6 / 6 | 0 / 0 / 0 |
| CVE-2016-1972 | 3 / 3 / 3 | 354 / 346 / 346 | 28 / 28 / 28 | 0 / 0 / 0 |
| CVE-2016-9806 | 6 / 6 / 6 | 42 / 42 / 42 | 4 / 4 / 4 | 0 / 0 / 0 |
| CVE-2017-15265 | 11 / 11 / 11 | 96 / 96 / 96 | 1 / 1 / 1 | 0 / 0 / 0 |

For CVE-2016-1972, each run discovered:

| Error Category | Count per Run |
|---|---:|
| SEGV | 16 |
| Heap-use-after-free | 11 |
| Double-free | 1 |
| **Total** | **28** |

The mean number of explored schedules for CVE-2016-1972 was 348.67, with a sample standard deviation of 4.62.

These error interleavings are schedule-level observations and should not be interpreted as counts of distinct vulnerabilities.

### 3. Runtime Statistics

Runtime statistics below are reported in seconds. They use the three-run mean and sample standard deviation from the corresponding archived aggregate CSV files.

| Benchmark | Mean Runtime (s) | Sample Standard Deviation (s) |
|---|---:|---:|
| CVE-2013-1792 | 2.72996 | 0.22067 |
| CVE-2015-7550 | 0.56808 | 0.17164 |
| CVE-2016-9806 | 0.99112 | 0.66954 |
| CVE-2017-15265 | 1.93387 | 1.35446 |

CVE-2016-1972 is excluded from this normalized runtime table because its archived run logs contain raw timing values without a sufficiently established unit for conversion. The original timing records are preserved in its reproduction logs.

### 4. AddressSanitizer Replay Validation

Representative or complete replay executions were performed according to each benchmark's reproduction procedure.

| Benchmark | Replay Executions | Successful Reproductions | Validated Error Type |
|---|---:|---:|---|
| CVE-2013-1792 | 18 | 18 | SEGV |
| CVE-2015-7550 | 18 | 18 | NPD |
| CVE-2016-1972 | 3 | 3 | SEGV, UAF, Double-free |
| CVE-2016-9806 | 3 | 3 | Double-free |
| CVE-2017-15265 | 3 | 3 | UAF |
| **Total** | **45** | **45** | |

For CVE-2016-1972, one representative error schedule was replayed for each of the three observed error categories. The three replay executions validate those categories; they do not represent all 84 discovered error records.

### 5. Comparison with Published PERIOD Results

Two reproductions have explicit three-metric comparisons against the published PERIOD results in their archived analysis.

| Benchmark | Metric | Paper | Observed | Match |
|---|---|---:|---:|---|
| CVE-2016-9806 | First Bug Schedule | 6 | 6 | YES |
| CVE-2016-9806 | Total Schedules | 42 | 42 | YES |
| CVE-2016-9806 | Buggy Schedules | 4 | 4 | YES |
| CVE-2017-15265 | First Bug Schedule | 11 | 11 | YES |
| CVE-2017-15265 | Total Schedules | 96 | 96 | YES |
| CVE-2017-15265 | Buggy Schedules | 1 | 1 | YES |

For CVE-2016-1972, the paper reports 573 total schedules, whereas our three runs explored 354, 346, and 346 schedules (mean 348.67). Therefore, the total-schedule count does not exactly match the paper. The observed UAF count of 11 and double-free count of 1 match the corresponding reported counts. No exact paper-match claim is made for the other benchmarks in this section without a corresponding archived comparison.

### 6. Reproduction Artifacts and Documentation

The five benchmark directories preserve the materials needed to inspect and repeat the experiments:

- Original benchmark source files and source metadata.
- Configuration and experiment scripts.
- Build logs and complete independent run logs.
- Per-run error-triggering interleaving records where archived.
- Per-run summaries and aggregate statistical CSV files.
- Representative or complete AddressSanitizer replay logs and replay summaries.
- Benchmark-specific reproduction instructions and conclusions.

For detailed commands, environment requirements, file structures, and individual experimental results, refer to the corresponding benchmark README files linked above.

**Contributor: 1240033600 赵士锦 (GitHub: [livfoor](https://github.com/livfoor)).**
