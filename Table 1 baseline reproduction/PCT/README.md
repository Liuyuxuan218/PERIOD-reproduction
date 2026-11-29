# PCT CVE Benchmark Reproduction

## 1. Experiment Overview

PCT is the non-systematic probabilistic scheduler compared in Table 1 of *Controlled Concurrency Testing via Periodical Scheduling* (ICSE 2022). The PERIOD README identifies its implementation as the corresponding mode of SCTBench, which drives Maple and Intel PIN. This directory records the attempt to reproduce that Table 1 column on the ten ConVul CVE programs. The measured quantities are schedules to the first bug and buggy schedules, with the execution count retained beside those published columns.

The ten programs are CVE-2009-3547, CVE-2011-2183, CVE-2013-1792, CVE-2015-7550, CVE-2016-1972, CVE-2016-1973, CVE-2016-7911, CVE-2016-9806, CVE-2017-15265, and CVE-2017-6346. Programs that Table 1 splits by bug type keep one row per printed bug type. The paper runs each technique ten times per program, and each invocation has a budget of 10,000 schedules. A repetition is one whole search, not one schedule.

## 2. Experimental Results

Six of the ten programs have finished both methods. CVE-2016-1972 and CVE-2016-1973 failed to compile, so they have no campaigns. CVE-2017-15265 and CVE-2017-6346 were not run. Their rows stay empty. An empty cell is not zero and it is not 10,000. A signal 11 crash is a program-level count. Programs with two published bug rows keep both rows, and the count is not split into those bug types. These programs do not produce an AddressSanitizer type.

CVE-2009-3547: 10/10 campaigns detected the signal 11 crash in 10,000 schedules. Measured first / buggy is 4 ± 2.7 / 3333.4 ± 48.5. CVE-2011-2183: 10/10 campaigns detected the signal 11 crash in 10,000 schedules. Measured first / buggy is 4 ± 2.7 / 3333.4 ± 48.5. CVE-2013-1792: 10/10 campaigns detected the signal 11 crash in 10,000 schedules. Measured first / buggy is 56.5 ± 26.1 / 190.3 ± 7.6. CVE-2015-7550: 10/10 campaigns detected the signal 11 crash in 10,000 schedules. Measured first / buggy is 12.3 ± 5.9 / 613.5 ± 25.5. CVE-2016-7911: 10/10 campaigns detected the signal 11 crash in 10,000 schedules. Measured first / buggy is 5.5 ± 3.5 / 2441.5 ± 1429.7. CVE-2016-9806: 0/10 campaigns detected the signal 11 crash in 10,000 schedules. Measured first / buggy is not measured / 0 ± 0.

The logs are under `results/cases/`. The generated table is [results/summary.csv](results/summary.csv).

| CVE | Bug type | Row | Published first / buggy | Status | Measured first / buggy |
|---|---|---:|---|---|---|
| CVE-2009-3547 | NPD | 1 | 5 / 3333 | 10/10 detected | 4 ± 2.7 / 3333.4 ± 48.5 |
| CVE-2011-2183 | NPD | 1 | 5 / 394 | 10/10 detected | 4 ± 2.7 / 3333.4 ± 48.5 |
| CVE-2013-1792 | NPD | 1 | 61 / 124 | 10/10 detected | 56.5 ± 26.1 / 190.3 ± 7.6 |
| CVE-2015-7550 | NPD | 1 | 3 / 394 | 10/10 detected | 12.3 ± 5.9 / 613.5 ± 25.5 |
| CVE-2015-7550 | NPD | 2 | 3 / 731 | not separated | not separated |
| CVE-2016-1972 | UAF | 1 | 134 / 15 | Not started | not measured |
| CVE-2016-1972 | DF | 2 | blank / 0 | Not started | not measured |
| CVE-2016-1973 | NPD | 1 | blank / 0 | Not started | not measured |
| CVE-2016-1973 | UAF | 2 | blank / 0 | Not started | not measured |
| CVE-2016-7911 | NPD | 1 | 5 / 511 | 10/10 detected | 5.5 ± 3.5 / 2441.5 ± 1429.7 |
| CVE-2016-9806 | DF | 1 | 3 / 1135 | 0/10 detected | not measured / 0 ± 0 |
| CVE-2017-15265 | UAF | 1 | blank / 0 | Not started | not measured |
| CVE-2017-15265 | NPD | 2 | blank / 0 | Not started | not measured |
| CVE-2017-6346 | UAF | 1 | blank / 0 | Not started | not measured |
| CVE-2017-6346 | DF | 2 | blank / 0 | Not started | not measured |

The paper's IPB total for this table is 8 bugs in 7 programs. The paper's PCT total is also 8 bugs in 7 programs. Those totals are published values. This directory does not add a measured total.

## 3. Environment and Configuration

The inspection host is the Windows 11 machine used for the SCTBench work, running WSL2 kernel 6.18.58.1. Details of the search are in [environment.md](environment.md). Source checksums and the scheduler commits are in [source_metadata.txt](source_metadata.txt).

SCTBench commit `d59ab26ddaedcd575ffb6a1f5e9711f7d6d2d9f2` is the launcher that was read. Maple commit `14b2769a07473f9eca6ea1bc7f57bbefe1db46f4` is the HEAD reported by the remote; it was not built. The PERIOD image previously recorded for the CVE sources is `wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc`, commit `b6f72a7b06d01ffa7114b640312873ec2578a5ea`. The `build.sh` files in that tree instrument the programs for PERIOD. They were not used as PCT builds.

Section 4.1.3 sets a CVE bug-depth bound of 5 and a 10,000-schedule budget, and it says each technique is invoked 10 times. The launcher's default `--max` is 5 and its default `--limit` is 10000. For IPB the loop is `range(0, max)`, so a default run executes preemption bounds 0 through 4 and can accumulate more than 10,000 schedules across bounds. For PCT the same default splits one 10,000-schedule limit into ten jobs of 1,000, all with seed 0. The paper does not say which of these readings matches Table 1. No seed, timeout, or bound was selected to fill that gap.

The paper's workstation was an Intel Xeon Silver 4214 with Ubuntu 18.04, GCC 7.5, and LLVM 10.0. These campaigns ran in the QEMU guest recorded in [environment.md](environment.md), with GCC 4.8.

## 4. Reproduction Instructions

Run the commands from this directory. They write only under `results/`.

Check the runtime. On this machine the command exits 2 and does not start a program:

```bash
python scripts/preflight.py
```

The scheduler command documented by SCTBench, which cannot be pointed at these CVE programs without a benchmark entry that the upstream list does not contain, is:

```bash
python scripts/run_many.py --mode pct --limit 10000 benchmarks/buggy.txt
```

That command belongs in a sourced SCTBench tree with `PIN_HOME` set. It is not run by `preflight.py`.

Rebuild the tables from whatever campaign records exist. With no `metrics.json` files, every measured cell stays empty:

```bash
python scripts/analyze.py
```

The six finished programs have their campaign logs and metrics under `results/cases/`.

## 5. Comparison with Table 1

CVE-2009-3547 publishes first 5 and buggy 3333. 10 finished campaigns measure first 4 ± 2.7 and buggy 3333.4 ± 48.5, over 10 detection observations.
CVE-2011-2183 publishes first 5 and buggy 394. 10 finished campaigns measure first 4 ± 2.7 and buggy 3333.4 ± 48.5, over 10 detection observations.
CVE-2013-1792 publishes first 61 and buggy 124. 10 finished campaigns measure first 56.5 ± 26.1 and buggy 190.3 ± 7.6, over 10 detection observations.
CVE-2015-7550 publishes first 3 and buggy 394. 10 finished campaigns measure first 12.3 ± 5.9 and buggy 613.5 ± 25.5, over 10 detection observations.
CVE-2016-7911 publishes first 5 and buggy 511. 10 finished campaigns measure first 5.5 ± 3.5 and buggy 2441.5 ± 1429.7, over 10 detection observations.
CVE-2016-9806 publishes first 3 and buggy 1135. 10 finished campaigns measure first not measured and buggy 0 ± 0, over 0 detection observations.

CVE-2016-1972 and CVE-2016-1973 have no measurement because they failed to compile. CVE-2017-15265 and CVE-2017-6346 were not run. They are not counted as missed bugs.

### Final Result

Six programs have finished PCT campaigns. The measured values above are the ones in the saved logs. CVE-2016-1972, CVE-2016-1973, CVE-2017-15265, and CVE-2017-6346 are not part of this submission.
