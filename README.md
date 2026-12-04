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

- This experiment reproduces the 36 SCTBench programs in Table 2. The programs belong to seven groups: CS (18), CB (3), Chess (4), Inspect (2), Misc (1), Splash2 (3), and RADBench (5). The target was three repetitions per program.
- The runs used the official image `wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc`, which provides Ubuntu 18.04.5, GCC 7.5.0, Clang/LLVM 10.0.0, Python 3.6.9, and PERIOD commit `b6f72a7`. The search used bug depth 3 and a schedule budget of 10,000, or 100,000 for `CS.twostage_100_bad`. The host was an Intel Core i7-13650HX under WSL2.
- The submitted measurements contain 105 valid repetitions. `CS.account_bad`, `CS.queue_bad`, `Splash2.barnes`, `Splash2.fft`, and `RADBench.bug3` now have three valid repetitions; the repetitions that were missing from the first submission were recovered from the local experiment tree with their scheduler logs. `RADBench.bug4` still has no valid run. Its three attempts stop during PERIOD's 5-second dry run, before any schedule is explored, so they are not recorded as a failure to find a bug.
- The CS group contains 18 programs from `evaluation/CS`, with 2 to 100 threads. Table 2 labels most of them AF and two of them DL, at published depths of 1 or 2. `CS.reorder_3_bad`, `CS.reorder_4_bad`, and `CS.reorder_5_bad` match Table 2. `CS.deadlock01_bad` matches the published total of 14 schedules and records 6 timeouts with 0 errors.
- The CB group contains aget, stringbuffer, and pbzip2 from `evaluation/CB`. Table 2 labels aget and stringbuffer AF, and lists BOF, NPD, and UAF rows for pbzip2. `CB.stringbuffer` matches the published total of 163 schedules. `CB.pbzip2` recorded 104 ± 8.9 error interleavings.
- The Chess group contains four 3-thread work-stealing queues from `evaluation/Chess`. Table 2 labels WSQ and IWSQ AF at depth 3, and lists both BOF and AF for SWSQ and IWSQWS, whose schedule column is marked L. `Chess.WSQ` matches the published count of 15 error interleavings. `Chess.SWSQ` and `Chess.IWSQWS` recorded 10,001 schedules.
- The Inspect group contains `qsort_mt` (3 threads) and `boundedBuffer` (4 threads) from `evaluation/Inspect_benchmarks`. Table 2 labels both AF at depth 2. `Inspect.qsort_mt` found the first bug at schedule 27, matching Table 2. Both programs recorded 10,001 schedules.
- The Misc group contains SafeStack, a 3-thread program from `evaluation/SafeStack`. Table 2 labels it AF, marks the bug depth as not applicable, and reports no bug across 6,519 schedules. These runs recorded 0 errors in 135 schedules.
- The Splash2 group contains barnes, fft, and lu from `evaluation/Splash2`. Each program has 2 threads and is labeled AF at depth 1. Table 2 marks the schedule column L for barnes and fft, and lists 6,129 schedules for lu. The first bug occurred at schedule 2 for all three programs. The runs recorded 10,001 schedules.
- The RADBench group contains five 2-thread programs from `evaluation/RADBench`. Table 2 labels bug2 through bug4 AF and bug5 and bug6 DL. It marks the schedule column L for bug2 through bug5, and lists 2,950 schedules for bug6. `RADBench.bug5` recorded 0 errors. `RADBench.bug6` recorded 330 ± 11.5 timeouts, compared with 340 buggy schedules in Table 2.

Contributor: 1240019547 邱洋.

- [CS](SCTBench%20reproduction/CS/README.md)
- [CB](SCTBench%20reproduction/CB/README.md)
- [Chess](SCTBench%20reproduction/Chess/README.md)
- [Inspect](SCTBench%20reproduction/Inspect/README.md)
- [Misc](SCTBench%20reproduction/Misc/README.md)
- [Splash2](SCTBench%20reproduction/Splash2/README.md)
- [RADBench](SCTBench%20reproduction/RADBench/README.md)

### week3 - RQ3 runtime overhead reproduction and baseline comparison

- Prepared an isolated legacy environment for the five-configuration comparison: Native, PERIOD, IPB, IDB and PCT. The environment used a VirtualBox VM with 2 vCPUs and 2 GB RAM, Linux 3.16.0-77-generic, an Ubuntu 18.04.5 chroot userland, Clang 10, and Maple with PIN 2.12. Recorded the environment and tool versions.

- Completed reduced-scale timing measurements for ten SCTBench programs across four families: four CS reorder programs, Inspect.qsort_mt, four Chess programs, and Misc.safestack. Each program was measured using five configurations, three sessions and ten adopted launches per configuration per session, producing 1,500 adopted timed launches.

- Organized the nine-program dataset, including measurement tables, environment records, evidence archives, an Excel workbook, runtime-overhead plots and an English report draft. Added SWSQ as a separate 150-launch supplement with its own evidence and audit records. The existing nine-program plots do not include SWSQ.

- Calculated session-level mean runtimes and slowdowns relative to the matching Native session, and summarized the three paired slowdown ratios using their mean and sample standard deviation. Documented that the metric includes process startup and does not represent steady-state execution overhead.

- Investigated additional benchmarks and recorded unresolved outcomes. LU Native triggered the target completion-count assertion; boundedBuffer showed intermittent PERIOD preanalysis timeouts; stringbuffer passed the preliminary PERIOD check but required further review for other configurations; RADBench.bug2 was blocked by missing dependency source archives at the checked locations.

- Documented the reproduction scope and limitations. The measurements cover 10 of 36 SCTBench programs and four of seven families. Exact numerical agreement with the paper's Figure 7, a unified ten-program presentation, clean-machine reproduction, and a separate one-factor extension remain to be completed or validated.

**Results and evidence:** [RQ3 experiment materials](experiments/rq3-submission-20261122/)

**AI assistance:** Used AI assistance for experiment scripting, troubleshooting, data organization and documentation drafting. Conclusions remain limited by the available execution logs and audit evidence.

Contributor: 1240024116 梁羽帆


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

This section supplements the previous weekly progress records and summarizes the IPB and PCT columns of Table 1 completed and documented by **1240019547 邱洋** (GitHub: [Aeyoung0701](https://github.com/Aeyoung0701)).

The measurements use SCTBench's Maple and Pin schedulers on the official ConVul CVE sources. They are not PERIOD instrumentation runs. Each method directory contains its protocol, environment record, campaign logs, and summary tables.

### 1. Completed Programs

| Program | IPB result | PCT result |
|---|---|---|
| [CVE-2009-3547](Table%201%20baseline%20reproduction/IPB/README.md) | 10/10 detected; first 3, explored 46, buggy 6 | 10/10 detected; first 4 ± 2.7, buggy 3333.4 ± 48.5 |
| [CVE-2011-2183](Table%201%20baseline%20reproduction/IPB/README.md) | 10/10 detected; two groups of five campaigns | 10/10 detected; first 4 ± 2.7, buggy 3333.4 ± 48.5 |
| [CVE-2013-1792](Table%201%20baseline%20reproduction/IPB/README.md) | 10/10 detected; first 15, explored 321, buggy 18 | 10/10 detected; first 56.5 ± 26.1, buggy 190.3 ± 7.6 |
| [CVE-2015-7550](Table%201%20baseline%20reproduction/IPB/README.md) | 10/10 detected; first 8, explored 95, buggy 14 | 10/10 detected; first 12.3 ± 5.9, buggy 613.5 ± 25.5 |
| [CVE-2016-7911](Table%201%20baseline%20reproduction/IPB/README.md) | 10/10 detected; first 3, explored 122, buggy 38 | 10/10 detected; first 5.5 ± 3.5, buggy 2441.5 ± 1429.7 |
| [CVE-2016-9806](Table%201%20baseline%20reproduction/IPB/README.md) | 0/10 signal 11; explored 226, buggy 0 | 0/10 signal 11; buggy 0 |

Each program has ten IPB campaigns and ten PCT campaigns. A signal 11 crash is a program-level count. Where Table 1 prints two bug rows, both rows are kept and the count is not split between them.

### 2. Ten-campaign Experimental Results

IPB values are schedules to the first bug, schedules explored, and buggy schedules. PCT values are schedules to the first bug and buggy schedules over 10,000 schedules. Entries are the mean ± sample standard deviation of the ten campaigns.

| Program | IPB first / explored / buggy | PCT first / buggy |
|---|---|---|
| CVE-2009-3547 | 3 ± 0 / 46 ± 0 / 6 ± 0 | 4 ± 2.7 / 3333.4 ± 48.5 |
| CVE-2011-2183 | 5.5 ± 2.6 / 104.5 ± 25.8 / 10 ± 4.2 | 4 ± 2.7 / 3333.4 ± 48.5 |
| CVE-2013-1792 | 15 ± 0 / 321 ± 0 / 18 ± 0 | 56.5 ± 26.1 / 190.3 ± 7.6 |
| CVE-2015-7550 | 8 ± 0 / 95 ± 0 / 14 ± 0 | 12.3 ± 5.9 / 613.5 ± 25.5 |
| CVE-2016-7911 | 3 ± 0 / 122 ± 0 / 38 ± 0 | 5.5 ± 3.5 / 2441.5 ± 1429.7 |
| CVE-2016-9806 | no signal 11 / 226 ± 0 / 0 ± 0 | no signal 11 / 0 ± 0 |

`CVE-2011-2183` IPB campaigns form two groups of five. Five campaigns have bounds 0 through 4 equal to 61 schedules and 5 buggy schedules. The other five have bounds 0 through 4 equal to 98 schedules and 11 buggy schedules, with the first bug at schedule 8.

The PCT logs for `CVE-2009-3547` and `CVE-2011-2183` name different source files. Their signal 11 counts are the same in every repetition.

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

The other measured cells differ from the printed Table 1 cells. The campaign logs and per-bound counts are in the method READMEs.

### 4. Reproduction Artifacts and Documentation

The method directories preserve the materials needed to inspect the campaigns:

- Environment record, source checksums, and the scheduler protocol.
- Ten IPB campaign logs and ten PCT campaign logs for each finished program.
- Per-campaign metrics and the generated summary tables.

The campaigns ran in an Ubuntu 14.04.6 guest, kernel 3.13.0-170-generic, under QEMU with WHPX, using Pin 2.12 from SCTBench commit `d59ab26ddaedcd575ffb6a1f5e9711f7d6d2d9f2` and GCC 4.8.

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
