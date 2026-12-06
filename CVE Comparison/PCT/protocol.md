# PCT protocol

Ten campaigns were executed for each program. A campaign is one search of 10,000 schedules.

- The depth parameter is `pct_d=5`.
- The campaign seeds are `202611231` through `202611240`, one seed per campaign, with `start_index=0`.
- `pct_n` is the number of `HandleThreadStart` lines in the race profile. For CVE-2009-3547 that number is 3.
- `pct_k` is 64 for CVE-2009-3547.
- One race-profiling execution precedes the search and is excluded from the schedule count.
- A line containing `signal 11` is counted as a buggy schedule. The search continues until 10,000 schedules.

The invocation and the guest are specified in [REPRODUCE.md](../REPRODUCE.md).
