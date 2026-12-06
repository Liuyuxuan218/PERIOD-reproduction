# IPB protocol

Ten campaigns were executed for each program. A campaign is one complete search.

- The preemption bounds are 0, 1, 2, 3, 4, and 5, in that order.
- Each bound begins from a new `search.db` and stops at 10,000 target executions, or earlier when the search is exhausted.
- One race-profiling execution precedes the search and is excluded from the schedule count.
- A line containing `signal 11` is counted as a buggy schedule.
- The chess scheduler uses `srand(0)`, so a repeated campaign on the same binary follows the same search.

The invocation and the guest are specified in [REPRODUCE.md](../REPRODUCE.md).
