# IPB CVE Benchmark Reproduction

## 1. Experiment Overview

IPB is the systematic preemption-bounding scheduler in Table 1. I ran it with SCTBench's Maple and Pin, ten campaigns per program. Each campaign runs preemption bounds 0 through 5. A campaign is one whole search, not one schedule.

I finished CVE-2009-3547, CVE-2011-2183, CVE-2013-1792, CVE-2015-7550, CVE-2016-7911, and CVE-2016-9806. The cells that match the paper are in [results.md](../results.md).

## 2. Experimental Results

Three numbers mean first bug, schedules explored, and buggy schedules. I count a line that contains `ERROR: signal 11` as a buggy schedule.

| Program | Paper | What I saved |
|---|---|---|
| CVE-2009-3547 | 3 / 36 / 5 on bounds 0–4 | 3 / 36 / 5 on bounds 0–4, in all ten campaigns |
| CVE-2013-1792 | 15 / 321 / 18 | 15 / 321 / 18, in all ten campaigns |
| CVE-2015-7550 | 8 / 73 / 11 on bounds 0–4 | 8 / 73 / 11 on bounds 0–4, in all ten campaigns |
| CVE-2011-2183 | 8 / 98 / 11 | 8 / 98 / 11 on bounds 0–4, in campaigns 6 through 10 |

Open `results/cases/<CVE>/rep01/metrics.json` for the counts. The scheduler log for one bound is `bound-0.log.gz` through `bound-5.log.gz`.

## Environment

I ran the campaigns in the Ubuntu 14.04.6 guest recorded in [environment.md](environment.md), with Pin 2.12 from SCTBench commit `d59ab26ddaedcd575ffb6a1f5e9711f7d6d2d9f2` and GCC 4.8.4. The settings are in [protocol.md](protocol.md).

## How to rerun one campaign

I wrote the guest setup and the one-campaign commands in [REPRODUCE.md](../REPRODUCE.md). The finished logs are already under `results/cases/`.

## Comparison with Table 1

The matching cells are in [results.md](../results.md). For CVE-2009-3547, CVE-2013-1792, and CVE-2015-7550 the match holds in every campaign. For CVE-2011-2183 it holds in campaigns 6 through 10. I used `srand(0)`.
