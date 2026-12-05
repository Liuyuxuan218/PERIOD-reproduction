# PCT settings I ran

I ran ten campaigns for each finished program. One campaign is one full search of 10,000 schedules.

- `pct_d=5`.
- Seeds `202611231` through `202611240`, one seed per campaign, with `start_index=0`.
- `pct_n` is the number of `HandleThreadStart` lines in the race profile. For CVE-2009-3547 that number is 3.
- `pct_k` is 64 for CVE-2009-3547.
- One race-profiling execution comes first. I do not count it.
- I count a line that contains `signal 11` as a buggy schedule. The search continues until 10,000 schedules.

The command and the guest are in [REPRODUCE.md](../REPRODUCE.md).
