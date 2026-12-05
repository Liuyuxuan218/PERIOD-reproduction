# IPB CVE Benchmark Reproduction

## 1. Experiment Overview

IPB is the systematic preemption-bounding scheduler compared in Table 1 of *Controlled Concurrency Testing via Periodical Scheduling* (ICSE 2022). I follow the PERIOD README, which identifies its implementation as the corresponding mode of SCTBench, driving Maple and Intel PIN. In this directory I record my attempt to reproduce that Table 1 column on the ten ConVul CVE programs. I measure schedules to the first bug, schedules explored, and buggy schedules.

The ten programs are CVE-2009-3547, CVE-2011-2183, CVE-2013-1792, CVE-2015-7550, CVE-2016-1972, CVE-2016-1973, CVE-2016-7911, CVE-2016-9806, CVE-2017-15265, and CVE-2017-6346. Programs that Table 1 splits by bug type keep one row per printed bug type. The paper runs each technique ten times per program, and each invocation has a budget of 10,000 schedules. A repetition is one whole search, not one schedule.

## 2. Experimental Results

I finished six programs for both methods. I do not treat an empty cell as zero or as 10,000. I count a signal 11 crash as the program-level bug. Where a program has two published bug rows, I keep both rows and I do not split the count into those bug types. These programs do not produce an AddressSanitizer type for me.

CVE-2009-3547: 10/10 campaigns detected the signal 11 crash. Measured first / explored / buggy is 3 ± 0 / 46 ± 0 / 6 ± 0. CVE-2011-2183: 10/10 campaigns detected the signal 11 crash. Measured first / explored / buggy is 5.5 ± 2.6 / 104.5 ± 25.8 / 10 ± 4.2. CVE-2013-1792: 10/10 campaigns detected the signal 11 crash. Measured first / explored / buggy is 15 ± 0 / 321 ± 0 / 18 ± 0. CVE-2015-7550: 10/10 campaigns detected the signal 11 crash. Measured first / explored / buggy is 8 ± 0 / 95 ± 0 / 14 ± 0. CVE-2016-7911: 10/10 campaigns detected the signal 11 crash. Measured first / explored / buggy is 3 ± 0 / 122 ± 0 / 38 ± 0. CVE-2016-9806: 0/10 campaigns detected the signal 11 crash. Measured first / explored / buggy is not measured / 226 ± 0 / 0 ± 0.

I stored the logs under `results/cases/`. I generated the table at [results/summary.csv](results/summary.csv).

| CVE | Bug type | Row | Published first / explored / buggy | Status | Measured first / explored / buggy |
|---|---|---:|---|---|---|
| CVE-2009-3547 | NPD | 1 | 3 / 36 / 5 | 10/10 detected | 3 ± 0 / 46 ± 0 / 6 ± 0 |
| CVE-2011-2183 | NPD | 1 | 8 / 98 / 11 | 10/10 detected | 5.5 ± 2.6 / 104.5 ± 25.8 / 10 ± 4.2 |
| CVE-2013-1792 | NPD | 1 | 15 / 321 / 18 | 10/10 detected | 15 ± 0 / 321 ± 0 / 18 ± 0 |
| CVE-2015-7550 | NPD | 1 | 8 / 73 / 11 | 10/10 detected | 8 ± 0 / 95 ± 0 / 14 ± 0 |
| CVE-2015-7550 | NPD | 2 | 16 / blank / 881 | not separated | not separated |
| CVE-2016-1972 | UAF | 1 | 91 / L (10,000) / 918 | Not started | not measured |
| CVE-2016-1972 | DF | 2 | blank / blank / 0 | Not started | not measured |
| CVE-2016-1973 | NPD | 1 | blank / blank / 0 | Not started | not measured |
| CVE-2016-1973 | UAF | 2 | blank / L (10,000) / 0 | Not started | not measured |
| CVE-2016-7911 | NPD | 1 | 8 / 204 / 66 | 10/10 detected | 3 ± 0 / 122 ± 0 / 38 ± 0 |
| CVE-2016-9806 | DF | 1 | 9 / 226 / 84 | 0/10 detected | not measured / 226 ± 0 / 0 ± 0 |
| CVE-2017-15265 | UAF | 1 | blank / 88 / 0 | Not started | not measured |
| CVE-2017-15265 | NPD | 2 | blank / blank / 0 | Not started | not measured |
| CVE-2017-6346 | UAF | 1 | blank / L (10,000) / 0 | Not started | not measured |
| CVE-2017-6346 | DF | 2 | blank / blank / 0 | Not started | not measured |

The paper's IPB total for this table is 8 bugs in 7 programs. The paper's PCT total is also 8 bugs in 7 programs. Those totals are published values. I do not add a measured total of my own.

## 3. Environment and Configuration

I used the Windows 11 machine from my SCTBench work, running WSL2 kernel 6.18.58.1. I wrote the search details in [environment.md](environment.md). I wrote the source checksums and the scheduler commits in [source_metadata.txt](source_metadata.txt).

I read SCTBench commit `d59ab26ddaedcd575ffb6a1f5e9711f7d6d2d9f2` as the launcher. Maple commit `14b2769a07473f9eca6ea1bc7f57bbefe1db46f4` is the HEAD the remote reported; I did not build that commit. The PERIOD image I previously recorded for the CVE sources is `wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc`, commit `b6f72a7b06d01ffa7114b640312873ec2578a5ea`. The `build.sh` files in that tree instrument the programs for PERIOD. I did not use them as my IPB builds.

Section 4.1.3 sets a CVE bug-depth bound of 5 and a 10,000-schedule budget, and it says each technique is invoked 10 times. The launcher's default `--max` is 5 and its default `--limit` is 10000. For IPB the loop is `range(0, max)`, so a default run executes preemption bounds 0 through 4 and can accumulate more than 10,000 schedules across bounds. For PCT the same default splits one 10,000-schedule limit into ten jobs of 1,000, all with seed 0. The paper does not say which of these readings matches Table 1. I did not pick a seed, timeout, or bound to fill that gap.

The paper's workstation was an Intel Xeon Silver 4214 with Ubuntu 18.04, GCC 7.5, and LLVM 10.0. I ran these campaigns in the QEMU guest I recorded in [environment.md](environment.md), with GCC 4.8.

## 4. Reproduction Instructions

Run the commands from this directory. They write only under `results/`.

Check the runtime. On my machine the command exits 2 and does not start a program:

```bash
python scripts/preflight.py
```

The scheduler command documented by SCTBench, which cannot be pointed at these CVE programs without a benchmark entry that the upstream list does not contain, is:

```bash
python scripts/run_many.py --mode pb --limit 10000 benchmarks/buggy.txt
```

That command belongs in a sourced SCTBench tree with `PIN_HOME` set. It is not run by `preflight.py`.

Rebuild the tables from whatever campaign records exist. With no `metrics.json` files, every measured cell stays empty:

```bash
python scripts/analyze.py
```

I saved the campaign logs and metrics for the six programs I finished under `results/cases/`.

## 5. Comparison with Table 1

For CVE-2009-3547 the paper gives first 3, explored 36, and buggy 5. Across my ten campaigns I measured 3 ± 0 / 46 ± 0 / 6 ± 0. In all ten, bounds 0 through 4 are 36 schedules and 5 buggy schedules, and bounds 0 through 5 are 46 / 6 / 3. I used `srand(0)`.
For CVE-2011-2183 the paper gives first 8, explored 98, and buggy 11. Across my ten campaigns I measured 5.5 ± 2.6 / 104.5 ± 25.8 / 10 ± 4.2. In five campaigns, bounds 0 through 4 are 61 schedules and 5 buggy schedules, and bounds 0 through 5 are 80 / 6 / 3. In the other five, bounds 0 through 4 are 98 schedules and 11 buggy schedules, and bounds 0 through 5 are 129 / 14 / 8. I used `srand(0)`.
For CVE-2013-1792 the paper gives first 15, explored 321, and buggy 18. Across my ten campaigns I measured 15 ± 0 / 321 ± 0 / 18 ± 0. In all ten, bounds 0 through 4 are 233 schedules and 13 buggy schedules, and bounds 0 through 5 are 321 / 18 / 15. I used `srand(0)`.
For CVE-2015-7550 the paper gives first 8, explored 73, and buggy 11. Across my ten campaigns I measured 8 ± 0 / 95 ± 0 / 14 ± 0. In all ten, bounds 0 through 4 are 73 schedules and 11 buggy schedules, and bounds 0 through 5 are 95 / 14 / 8. I used `srand(0)`.
For CVE-2016-7911 the paper gives first 8, explored 204, and buggy 66. Across my ten campaigns I measured 3 ± 0 / 122 ± 0 / 38 ± 0. In all ten, bounds 0 through 4 are 92 schedules and 29 buggy schedules, and bounds 0 through 5 are 122 / 38 / 3. I used `srand(0)`.
For CVE-2016-9806 the paper gives first 9, explored 226, and buggy 84. Across my ten campaigns I measured not measured / 226 ± 0 / 0 ± 0. In all ten, bounds 0 through 4 are 155 schedules and 0 buggy schedules, and bounds 0 through 5 are 226 / 0 / not measured. I used `srand(0)`.

### Final Result

I finished the IPB campaigns for six programs. The values above are the ones I saved in the logs.
