# SCTBench Reproduction

This directory reports a reproduction of the PERIOD column of Table 2. Each program was executed for three repetitions with `run_PDS.py` at bug depth 3, using the image documented in [environment/README.md](../environment/README.md). A cell is the mean of those three repetitions. Where a standard deviation is shown, it is the sample standard deviation.

A comparison concerns three quantities: schedules explored, error interleavings, and the schedule of the first bug.

A cell is **matched** when the measured mean equals the published value. Where Table 2 prints `L`, equality with the configured schedule budget is treated as a match. A cell is **roughly matched** when the mean is not equal to the published value and the absolute relative difference does not exceed 20%. Every cell in those two classes is listed below.

## Matched results

| Program | Cell | Published | Measured |
|---|---|---:|---:|
| CS.reorder_3_bad | schedules, errors, first bug | 27 / 6 / 6 | 27 / 6 / 6 |
| CS.reorder_4_bad | schedules, errors, first bug | 100 / 12 / 9 | 100 / 12 / 9 |
| CS.reorder_5_bad | schedules, errors, first bug | 225 / 20 / 12 | 225 / 20 / 12 |
| CS.account_bad | schedules | 65 | 65 |
| CS.bluetooth_driver_bad | schedules | 205 | 205 |
| CS.bluetooth_driver_bad | first bug | 9 | 9 |
| CS.carter01_bad | schedules | 42 | 42 |
| CS.deadlock01_bad | schedules | 14 | 14 |
| CS.lazy01_bad | schedules | 39 | 39 |
| CS.lazy01_bad | errors | 12 | 12 |
| CS.reorder_10_bad | schedules | 2350 | 2350 |
| CS.reorder_10_bad | first bug | 27 | 27 |
| CS.reorder_20_bad | schedules (`L`, budget 10,000) | 10000 | 10000 |
| CS.reorder_20_bad | first bug | 39 | 39 |
| CS.stack_bad | schedules | 918 | 918 |
| CS.token_ring_bad | schedules | 232 | 232 |
| CS.twostage_100_bad | schedules (`L`, budget 100,000) | 100000 | 100000 |
| CS.twostage_bad | schedules | 33 | 33 |
| CS.twostage_bad | first bug | 4 | 4 |
| CS.wronglock_3_bad | schedules | 172 | 172 |
| CS.wronglock_3_bad | first bug | 6 | 6 |
| CS.wronglock_bad | schedules | 1464 | 1464 |
| CS.wronglock_bad | first bug | 10 | 10 |
| CB.stringbuffer | schedules | 163 | 163 |
| CB.aget-bug | first bug | 9 | 9 |
| Chess.WSQ | errors | 15 | 15 |
| Inspect.qsort_mt | first bug | 27 | 27 |
| Splash2.barnes | first bug | 2 | 2 |
| Splash2.fft | first bug | 2 | 2 |
| Splash2.lu | first bug | 2 | 2 |
| Misc.safestack | errors | 0 | 0 |
| RADBench.bug5 | errors | 0 | 0 |

`CS.reorder_3_bad`, `CS.reorder_4_bad`, and `CS.reorder_5_bad` agree with Table 2 on all three quantities. For `Misc.safestack` and `RADBench.bug5`, the measured error count of 0 agrees with the published report of no bug.

## Roughly matched results

| Program | Cell | Published | Measured |
|---|---|---:|---:|
| CS.account_bad | errors | 26 | 26.3 ± 0.6 |
| CS.reorder_10_bad | errors | 89 | 90 ± 2 |
| CS.reorder_20_bad | errors | 2870 | 2848.7 ± 30.9 |
| CS.token_ring_bad | errors | 58 | 53.3 ± 1.5 |
| CS.token_ring_bad | first bug | 2 | 2.3 ± 0.6 |
| CS.wronglock_3_bad | errors | 42 | 42.3 ± 0.6 |
| CS.wronglock_bad | errors | 210 | 217.7 ± 2.1 |
| CS.queue_bad | schedules | 998 | 975 ± 123 |
| CS.queue_bad | errors | 119 | 137.3 ± 61.4 |
| CS.stack_bad | errors | 144 | 117.7 ± 32.3 |
| CS.circular_buffer_bad | first bug | 17 | 16.7 ± 0.6 |
| CB.aget-bug | errors | 679 | 702.7 ± 11.6 |
| CB.pbzip2 | schedules | 1626 | 1609.3 ± 200.4 |
| Chess.WSQ | first bug | 105 | 95.3 ± 5.8 |
| Chess.IWSQ | schedules | 711 | 684 ± 25.2 |
| Chess.IWSQ | errors | 17 | 16.3 ± 0.6 |
| Chess.IWSQ | first bug | 108 | 120.7 ± 3.1 |
| Chess.SWSQ | schedules (`L`) | 10000 | 10001 ± 0 |
| Chess.IWSQWS | schedules (`L`) | 10000 | 10001 ± 0 |
| Inspect.qsort_mt | schedules | 8643 | 10001 ± 0 |
| Inspect.qsort_mt | errors | 135 | 138.7 ± 2.3 |
| Inspect.boundedbuffer | schedules (`L`) | 10000 | 10001 ± 0 |
| Splash2.barnes | schedules (`L`) | 10000 | 10001 ± 0 |
| Splash2.barnes | errors | 1186 | 1357.3 ± 106.8 |
| Splash2.fft | schedules (`L`) | 10000 | 10001 ± 0 |
| Splash2.fft | errors | 3963 | 3911 ± 105.4 |
| RADBench.bug2 | schedules (`L`) | 10000 | 8476.7 ± 141.4 |
| RADBench.bug2 | errors | 9 | 8.7 ± 0.6 |
| RADBench.bug3 | schedules (`L`) | 10000 | 10001.3 ± 0.6 |
| RADBench.bug3 | errors | 3478 | 3803.3 ± 13.3 |
| RADBench.bug5 | schedules (`L`) | 10000 | 10001.3 ± 0.6 |
| RADBench.bug6 | schedules | 2950 | 3131.7 ± 12.4 |

## Distinct results

`CS.deadlock01_bad` explores 14 schedules, in agreement with Table 2, and records 0 error interleavings together with 6 timeout interleavings. Table 2 reports 6 buggy schedules and a first bug at schedule 3. `CS.carter01_bad` likewise agrees on the schedule total, 42, and records 0 error interleavings, against a published count of 11 buggy schedules and a first bug at schedule 5.

`Chess.WSQ` reproduces the published error count of 15. Its schedule total is 320.3 ± 23.1, against the published total of 434.

`Inspect.boundedbuffer` reaches the schedule budget denoted by `L`. Its error count is 714.3 ± 28.4, against the published count of 1514.

`Misc.safestack` records 0 error interleavings, in agreement with the published absence of a bug. Its schedule total is 135, against the published total of 6519.

`Splash2.lu` finds the first bug at schedule 2, in agreement with Table 2. The schedule total is 10001, against 6129, and the error count is 4740.3 ± 384.7, against 2848.

`RADBench.bug6` explores 3131.7 ± 12.4 schedules, near the published total of 2950, and records 0 error interleavings, against the published count of 340.

Per-repetition logs are linked from each group's `results/evidence.md`. One repetition is stored at `results/cases/<program>/rep01/metrics.json`.

## Reproduction

The image is `wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc` (Ubuntu 18.04.5, GCC 7.5.0, Clang/LLVM 10.0.0, Python 3.6.9, PERIOD commit `b6f72a7`). Preparation of that image is given in [environment/README.md](../environment/README.md). Each group README then gives the commands that execute only that group.

| Group | Record |
|---|---|
| CS | [CS/README.md](CS/README.md) |
| CB | [CB/README.md](CB/README.md) |
| Chess | [Chess/README.md](Chess/README.md) |
| Inspect | [Inspect/README.md](Inspect/README.md) |
| Misc | [Misc/README.md](Misc/README.md) |
| Splash2 | [Splash2/README.md](Splash2/README.md) |
| RADBench | [RADBench/README.md](RADBench/README.md) |
