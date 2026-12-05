# Five-configuration comparison

| Program | Native (s) | PERIOD (x) | IPB (x) | IDB (x) | PCT (x) |
|---|---:|---:|---:|---:|---:|
| CS.reorder_10_bad | 0.017956 ± 0.002743 | 4.33 ± 2.01 | 306.87 ± 47.43 | 305.92 ± 39.61 | 307.20 ± 42.30 |
| CS.reorder_3_bad | 0.016541 ± 0.003297 | 3.81 ± 0.85 | 333.01 ± 58.92 | 327.85 ± 54.53 | 316.17 ± 48.37 |
| CS.reorder_4_bad | 0.019163 ± 0.003136 | 3.16 ± 1.59 | 280.14 ± 48.06 | 289.10 ± 44.98 | 278.77 ± 46.97 |
| CS.reorder_5_bad | 0.015215 ± 0.000423 | 5.32 ± 2.69 | 357.55 ± 14.83 | 356.83 ± 3.36 | 359.48 ± 8.69 |
| Chess.IWSQ | 0.021805 ± 0.006202 | 2.03 ± 0.93 | 421.97 ± 105.16 | 416.98 ± 137.63 | 419.23 ± 137.22 |
| Chess.IWSQWS | 0.018917 ± 0.001877 | 8.35 ± 1.21 | 623.94 ± 60.56 | 615.44 ± 66.29 | 591.84 ± 77.58 |
| Chess.SWSQ | 0.019747 ± 0.003859 | 7.57 ± 1.67 | 625.16 ± 106.13 | 629.91 ± 118.62 | 628.09 ± 112.44 |
| Chess.WSQ | 0.020630 ± 0.004281 | 2.67 ± 0.96 | 438.15 ± 84.25 | 420.50 ± 104.28 | 425.94 ± 89.32 |
| Inspect.qsort_mt | 0.017981 ± 0.002120 | 6.27 ± 0.86 | 394.17 ± 53.02 | 370.10 ± 44.00 | 377.59 ± 27.58 |
| Misc.safestack | 0.019747 ± 0.004307 | 2.42 ± 1.34 | 307.21 ± 56.17 | 314.62 ± 46.32 | 297.66 ± 61.28 |

Mean ± sample SD across three paired sessions. Native uses seconds; the other columns use slowdown relative to the matching Native session. The table is recalculated from the adopted records; no new measurements were run.
