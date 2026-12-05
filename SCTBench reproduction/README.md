# SCTBench reproduction

I reproduced the PERIOD column of Table 2. Each finished program has three repetitions. I used `run_PDS.py` at bug depth 3, in the pinned image from [environment/README.md](../environment/README.md).

A result has three numbers, in this order: **schedules explored**, **error interleavings**, and **the schedule of the first bug**.

## Cells that match Table 2

| Program | What matches | Paper | My result | Where |
|---|---|---|---|---|
| CS.reorder_3_bad | all three numbers | 27 / 6 / 6 | 27 / 6 / 6 | [CS](CS/README.md) |
| CS.reorder_4_bad | all three numbers | 100 / 12 / 9 | 100 / 12 / 9 | [CS](CS/README.md) |
| CS.reorder_5_bad | all three numbers | 225 / 20 / 12 | 225 / 20 / 12 | [CS](CS/README.md) |
| CS.deadlock01_bad | schedules explored | 14 | 14 | [CS](CS/README.md) |
| CS.account_bad | schedules explored | 65 | 65 | [CS](CS/README.md) |
| CS.bluetooth_driver_bad | schedules, first bug | 205, first bug 9 | 205, first bug 9 | [CS](CS/README.md) |
| CS.lazy01_bad | schedules, errors | 39 / 12 | 39 / 12 | [CS](CS/README.md) |
| CS.reorder_10_bad | schedules, first bug | 2350, first bug 27 | 2350, first bug 27 | [CS](CS/README.md) |
| CS.reorder_20_bad | first bug | 39 | 39 | [CS](CS/README.md) |
| CS.stack_bad | schedules explored | 918 | 918 | [CS](CS/README.md) |
| CS.token_ring_bad | schedules explored | 232 | 232 | [CS](CS/README.md) |
| CS.twostage_bad | schedules, first bug | 33, first bug 4 | 33, first bug 4 | [CS](CS/README.md) |
| CS.wronglock_3_bad | schedules, first bug | 172, first bug 6 | 172, first bug 6 | [CS](CS/README.md) |
| CS.wronglock_bad | schedules, first bug | 1464, first bug 10 | 1464, first bug 10 | [CS](CS/README.md) |
| CB.stringbuffer | schedules explored | 163 | 163 | [CB](CB/README.md) |
| CB.aget-bug | first bug | 9 | 9 | [CB](CB/README.md) |
| Chess.WSQ | error interleavings | 15 | 15 | [Chess](Chess/README.md) |
| Inspect.qsort_mt | first bug | 27 | 27 | [Inspect](Inspect/README.md) |
| Splash2.barnes | first bug | 2 | 2 | [Splash2](Splash2/README.md) |
| Splash2.fft | first bug | 2 | 2 | [Splash2](Splash2/README.md) |
| Splash2.lu | first bug | 2 | 2 | [Splash2](Splash2/README.md) |
| Misc.safestack | no bug found | 0 | 0 errors | [Misc](Misc/README.md) |
| RADBench.bug5 | no bug found | 0 | 0 errors | [RADBench](RADBench/README.md) |

`CS.reorder_3_bad`, `CS.reorder_4_bad`, and `CS.reorder_5_bad` match Table 2 on every published number. Open a program under `results/cases/<program>/rep01/metrics.json` to see one repetition.

## How to rerun a group

1. Follow [environment/README.md](../environment/README.md) and pull `wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc`.
2. Open the group README and run section 4. Each group runs only its own manifest.
3. Read the finished logs under that group's `results/cases/`. [results/evidence.md](CS/results/evidence.md) in each group links the scheduler log for every repetition.

The image is Ubuntu 18.04.5 with GCC 7.5.0, Clang/LLVM 10.0.0, Python 3.6.9, and PERIOD commit `b6f72a7`.
