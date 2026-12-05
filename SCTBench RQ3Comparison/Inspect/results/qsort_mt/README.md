# Inspect.qsort_mt

状态：已有采用的正式计时数据。三轮，每配置每轮十次；本程序共 150 次。

| Method | Mean time (s) ± SD | Slowdown (x) ± SD | Target assertions |
|---|---:|---:|---:|
| Native | 0.017981 ± 0.002120 | 1.00 ± 0.00 | 0 |
| PERIOD | 0.113996 ± 0.029587 | 6.27 ± 0.86 | 0 |
| IPB | 7.013215 ± 0.235091 | 394.17 ± 53.02 | 0 |
| IDB | 6.592474 ± 0.071943 | 370.10 ± 44.00 | 0 |
| PCT | 6.751229 ± 0.306109 | 377.59 ± 27.58 | 0 |

- [summary.csv](summary.csv)：本程序五配置统计。
- [records.json](records.json)：三轮采用记录（保留原始虚拟机路径作为出处）。
- `logs/`：每方法三轮的原始计时日志，文件名前缀为本组实际启动序号。
- `results/`：从汇总文件筛出的程序数据表。
- `scripts/`：源码副本（若取得）与共用脚本说明。
- [environment.md](environment.md)：输入、线程和 PCT 参数。
- [manifest.json](manifest.json)：状态与采用数量。
- [source_metadata.json](source_metadata.json)：原始构建信息。

Mean ± sample SD across three sessions; slowdowns are paired with Native within each session. 计时包含启动开销；目标断言与工具故障不同。保留断言计时遵循原审核规则，不表示正常完成。原九程序图表不含 SWSQ。
