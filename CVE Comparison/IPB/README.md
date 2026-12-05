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

## 3. Environment and Configuration

I used the Windows 11 machine from my SCTBench work, running WSL2 kernel 6.18.58.1. I wrote the search details in [environment.md](environment.md). I wrote the source checksums and the scheduler commits in [source_metadata.txt](source_metadata.txt).

I read SCTBench commit `d59ab26ddaedcd575ffb6a1f5e9711f7d6d2d9f2` as the launcher. Maple commit `14b2769a07473f9eca6ea1bc7f57bbefe1db46f4` is the HEAD the remote reported; I did not build that commit. The PERIOD image I previously recorded for the CVE sources is `wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc`, commit `b6f72a7b06d01ffa7114b640312873ec2578a5ea`. The `build.sh` files in that tree instrument the programs for PERIOD. I did not use them as my IPB builds.

Section 4.1.3 sets a CVE bug-depth bound of 5 and a 10,000-schedule budget, and it says each technique is invoked 10 times. The launcher's default `--max` is 5 and its default `--limit` is 10000. For IPB the loop is `range(0, max)`, so a default run executes preemption bounds 0 through 4 and can accumulate more than 10,000 schedules across bounds. For PCT the same default splits one 10,000-schedule limit into ten jobs of 1,000, all with seed 0. The paper does not say which of these readings matches Table 1. I did not pick a seed, timeout, or bound to fill that gap.

The paper's workstation was an Intel Xeon Silver 4214 with Ubuntu 18.04, GCC 7.5, and LLVM 10.0. I ran these campaigns in the QEMU guest I recorded in [environment.md](environment.md), with GCC 4.8.

## 4. Reproduction Instructions

I wrote the guest setup and the one-campaign commands in [REPRODUCE.md](../REPRODUCE.md). The finished logs are already under `results/cases/`.

## 5. Comparison with Table 1

The matching cells are in [results.md](../results.md). For CVE-2009-3547, CVE-2013-1792, and CVE-2015-7550 the match holds in every campaign. For CVE-2011-2183 it holds in campaigns 6 through 10. I used `srand(0)`.
