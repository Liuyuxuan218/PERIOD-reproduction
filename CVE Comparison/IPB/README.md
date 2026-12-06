# IPB

IPB denotes the systematic preemption-bounding scheduler in Table 1. Each campaign executes preemption bounds 0 through 5. A campaign is one search. A line containing `signal 11` is counted as a buggy schedule. The chess scheduler is seeded with `srand(0)`.

The programs for which ten campaigns were completed are CVE-2009-3547, CVE-2011-2183, CVE-2013-1792, CVE-2015-7550, CVE-2016-7911, and CVE-2016-9806. The full classification against Table 1 is given in [results.md](../results.md).

## Matched results

| Program | Published | Measured |
|---|---|---|
| CVE-2009-3547, bounds 0–4 | 3 / 36 / 5 | 3 / 36 / 5, in all ten campaigns |
| CVE-2013-1792, bounds 0–5 | 15 / 321 / 18 | 15 / 321 / 18, in all ten campaigns |
| CVE-2015-7550, first published row, bounds 0–4 | 8 / 73 / 11 | 8 / 73 / 11, in all ten campaigns |
| CVE-2011-2183, bounds 0–4, campaigns 6–10 | 8 / 98 / 11 | 8 / 98 / 11 |

The three quantities are the schedule of the first bug, the number of schedules explored, and the number of buggy schedules. One campaign is recorded at `results/cases/<CVE>/rep01/metrics.json`. The log of each bound is `bound-0.log.gz` through `bound-5.log.gz`.

## Roughly matched results

No IPB cell differs from its published value by a relative margin of 20% or less without being equal to that value. The PCT cells in that class are reported in [results.md](../results.md).

## Distinct results

For CVE-2016-7911, the measured cell is 3 / 122 / 38, against the published cell 8 / 204 / 66. For CVE-2016-9806, the schedule total of 226 agrees with Table 1, and none of the ten campaigns records `signal 11`, against the published count of 84 buggy schedules.

## Environment

The campaigns were executed in the Ubuntu 14.04.6 guest recorded in [environment.md](environment.md), using Pin 2.12 from SCTBench commit `d59ab26ddaedcd575ffb6a1f5e9711f7d6d2d9f2` and GCC 4.8.4. The scheduler settings are stated in [protocol.md](protocol.md).

## Reproduction

The guest construction and the command for one campaign are given in [REPRODUCE.md](../REPRODUCE.md). Completed logs are retained under `results/cases/`.
