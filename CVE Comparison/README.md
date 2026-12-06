# CVE Comparison

This directory compares the IPB and PCT columns of Table 1 on six ConVul programs. Each program was executed for ten IPB campaigns and ten PCT campaigns. IPB is the systematic preemption-bounding scheduler, and PCT is the probabilistic scheduler, both taken from SCTBench rather than from PERIOD instrumentation.

The comparison is separated into matched cells, roughly matched cells, and distinct results in [results.md](results.md). A matched cell equals the published value. A roughly matched cell differs by at most 20% in relative terms.

| Purpose | Location |
|---|---|
| Comparison with Table 1 | [results.md](results.md) |
| Construction of the guest and execution of one campaign | [REPRODUCE.md](REPRODUCE.md) |
| IPB protocol and records | [IPB/README.md](IPB/README.md) |
| PCT protocol and records | [PCT/README.md](PCT/README.md) |

A campaign is one search. A line containing `signal 11` is counted as a buggy schedule. For IPB, the three reported quantities are the schedule of the first bug, the number of schedules explored, and the number of buggy schedules. For PCT, the reported quantities are the schedule of the first bug and the number of buggy schedules in a budget of 10,000. The corresponding logs are `bound-0.log.gz` through `bound-5.log.gz` for IPB and `pct.log.gz` for PCT.
