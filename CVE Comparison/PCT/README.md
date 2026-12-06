# PCT

PCT denotes the probabilistic scheduler in Table 1. Each campaign explores 10,000 schedules at `pct_d=5`, with one seed per campaign. The seeds are `202611231` through `202611240`. A line containing `signal 11` is counted as a buggy schedule.

The programs for which ten campaigns were completed are CVE-2009-3547, CVE-2011-2183, CVE-2013-1792, CVE-2015-7550, CVE-2016-7911, and CVE-2016-9806. The full classification against Table 1 is given in [results.md](../results.md).

## Matched results

The PCT measurements agree with Table 1 in the roughly matched class below. Exact equality with a published PCT cell does not occur.

## Roughly matched results

| Program | Cell | Published | Measured |
|---|---|---:|---:|
| CVE-2009-3547 | first bug | 5 | 4 ± 2.7 |
| CVE-2009-3547 | buggy schedules | 3333 | 3333.4 ± 48.5 |
| CVE-2011-2183 | first bug | 5 | 4 ± 2.7 |
| CVE-2013-1792 | first bug | 61 | 56.5 ± 26.1 |
| CVE-2016-7911 | first bug | 5 | 5.5 ± 3.5 |

One campaign is recorded at `results/cases/<CVE>/rep01/metrics.json`. The scheduler log is `pct.log.gz`.

## Distinct results

For CVE-2011-2183, the buggy-schedule count is 3333.4 ± 48.5, against the published count of 394. For CVE-2016-9806, none of the ten campaigns records `signal 11`, against the published count of 1135 buggy schedules.

## Environment

The campaigns were executed in the Ubuntu 14.04.6 guest recorded in [environment.md](environment.md), using Pin 2.12 from SCTBench commit `d59ab26ddaedcd575ffb6a1f5e9711f7d6d2d9f2` and GCC 4.8.4. The scheduler settings are stated in [protocol.md](protocol.md).

## Reproduction

The guest construction and the command for one campaign are given in [REPRODUCE.md](../REPRODUCE.md). Completed logs are retained under `results/cases/`.
