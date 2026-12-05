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

## 3. Environment and Configuration

I used the Windows 11 machine from my SCTBench work, running WSL2 kernel 6.18.58.1. I wrote the search details in [environment.md](environment.md). I wrote the source checksums and the scheduler commits in [source_metadata.txt](source_metadata.txt).

I read SCTBench commit `d59ab26ddaedcd575ffb6a1f5e9711f7d6d2d9f2` as the launcher. Maple commit `14b2769a07473f9eca6ea1bc7f57bbefe1db46f4` is the HEAD the remote reported; I did not build that commit. The PERIOD image I previously recorded for the CVE sources is `wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc`, commit `b6f72a7b06d01ffa7114b640312873ec2578a5ea`. The `build.sh` files in that tree instrument the programs for PERIOD. I did not use them as my PCT builds.

Section 4.1.3 sets a CVE bug-depth bound of 5 and a 10,000-schedule budget, and it says each technique is invoked 10 times. The launcher's default `--max` is 5 and its default `--limit` is 10000. For IPB the loop is `range(0, max)`, so a default run executes preemption bounds 0 through 4 and can accumulate more than 10,000 schedules across bounds. For PCT the same default splits one 10,000-schedule limit into ten jobs of 1,000, all with seed 0. The paper does not say which of these readings matches Table 1. I did not pick a seed, timeout, or bound to fill that gap.

The paper's workstation was an Intel Xeon Silver 4214 with Ubuntu 18.04, GCC 7.5, and LLVM 10.0. I ran these campaigns in the QEMU guest I recorded in [environment.md](environment.md), with GCC 4.8.

## 4. Reproduction Instructions

I wrote the guest setup and the one-campaign commands in [REPRODUCE.md](../REPRODUCE.md). The finished logs are already under `results/cases/`.

## 5. Comparison with Table 1

On CVE-2009-3547, the paper prints 3333 buggy schedules. My ten campaigns average 3333.4 ± 48.5. The per-campaign counts are in [results.md](../results.md).
