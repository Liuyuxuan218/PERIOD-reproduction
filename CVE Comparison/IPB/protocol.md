# IPB settings I ran

I ran ten campaigns for each finished program. One campaign is one full search.

- Preemption bounds 0, 1, 2, 3, 4, and 5, in that order.
- Each bound starts from a new `search.db` and stops at 10,000 target executions, or earlier when the search is exhausted.
- One race-profiling execution comes first. I do not count it.
- I count a line that contains `signal 11` as a buggy schedule.
- The chess scheduler uses `srand(0)`, so a campaign with the same binary repeats the same search.

The command and the guest are in [REPRODUCE.md](../REPRODUCE.md).
