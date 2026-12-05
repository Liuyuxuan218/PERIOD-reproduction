# Chess.WSQ

状态：已有采用的正式计时数据。三轮，每配置每轮十次；本程序共 150 次。

| Method | Mean time (s) ± SD | Slowdown (x) ± SD | Target assertions |
|---|---:|---:|---:|
| Native | 0.020630 ± 0.004281 | 1.00 ± 0.00 | 0 |
| PERIOD | 0.057482 ± 0.028265 | 2.67 ± 0.96 | 0 |
| IPB | 8.798576 ± 0.341557 | 438.15 ± 84.25 | 12 |
| IDB | 8.377861 ± 0.251419 | 420.50 ± 104.28 | 12 |
| PCT | 8.535958 ± 0.355813 | 425.94 ± 89.32 | 0 |

- [summary.csv](summary.csv)：本程序五配置统计。
- [records.json](records.json)：三轮采用记录（保留原始虚拟机路径作为出处）。
- `logs/`：每方法三轮的原始计时日志，文件名前缀为本组实际启动序号。
- `results/`：从汇总文件筛出的程序数据表。
- `scripts/`：源码副本（若取得）与共用脚本说明。
- [environment.md](environment.md)：输入、线程和 PCT 参数。
- [manifest.json](manifest.json)：状态与采用数量。
- [source_metadata.json](source_metadata.json)：原始构建信息。

Mean ± sample SD across three sessions; slowdowns are paired with Native within each session. 计时包含启动开销；目标断言与工具故障不同。保留断言计时遵循原审核规则，不表示正常完成。原九程序图表不含 SWSQ。
