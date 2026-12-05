# PCT CVE Benchmark Reproduction

## 1. Experiment Overview

PCT is the non-systematic probabilistic scheduler in Table 1. I ran it with SCTBench's Maple and Pin, ten campaigns per program. Each campaign explores 10,000 schedules with `pct_d=5` and its own seed.

I finished CVE-2009-3547, CVE-2011-2183, CVE-2013-1792, CVE-2015-7550, CVE-2016-7911, and CVE-2016-9806. The cell that matches the paper is in [results.md](../results.md).

## 2. Experimental Results

Two numbers mean schedules until the first bug, then buggy schedules. I count a line that contains `ERROR: signal 11` as a buggy schedule.

| Program | Paper buggy schedules | My ten campaigns |
|---|---|---|
| CVE-2009-3547 | 3333 | 3333.4 ± 48.5 |

Open `results/cases/CVE-2009-3547/rep01/metrics.json` for one campaign. The scheduler log is `pct.log.gz`. The ten seeds are `202611231` through `202611240`.

## Environment

I ran the campaigns in the Ubuntu 14.04.6 guest recorded in [environment.md](environment.md), with Pin 2.12 from SCTBench commit `d59ab26ddaedcd575ffb6a1f5e9711f7d6d2d9f2` and GCC 4.8.4. The settings are in [protocol.md](protocol.md).

## How to rerun one campaign

I wrote the guest setup and the one-campaign commands in [REPRODUCE.md](../REPRODUCE.md). The finished logs are already under `results/cases/`.

## Comparison with Table 1

On CVE-2009-3547, the paper prints 3333 buggy schedules. My ten campaigns average 3333.4 ± 48.5. The per-campaign counts are in [results.md](../results.md).
