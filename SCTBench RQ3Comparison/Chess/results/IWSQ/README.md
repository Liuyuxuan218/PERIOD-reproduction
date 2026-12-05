# Chess.IWSQ

状态：已有采用的正式计时数据。三轮，每配置每轮十次；本程序共 150 次。

| Method | Mean time (s) ± SD | Slowdown (x) ± SD | Target assertions |
|---|---:|---:|---:|
| Native | 0.021805 ± 0.006202 | 1.00 ± 0.00 | 0 |
| PERIOD | 0.044731 ± 0.026615 | 2.03 ± 0.93 | 0 |
| IPB | 8.767098 ± 0.674736 | 421.97 ± 105.16 | 12 |
| IDB | 8.528772 ± 0.272203 | 416.98 ± 137.63 | 12 |
| PCT | 8.574319 ± 0.121433 | 419.23 ± 137.22 | 1 |

- [summary.csv](summary.csv)：本程序五配置统计。
- [records.json](records.json)：三轮采用记录（保留原始虚拟机路径作为出处）。
- `logs/`：每方法三轮的原始计时日志，文件名前缀为本组实际启动序号。
- `results/`：从汇总文件筛出的程序数据表。
- `scripts/`：源码副本（若取得）与共用脚本说明。
- [environment.md](environment.md)：输入、线程和 PCT 参数。
- [manifest.json](manifest.json)：状态与采用数量。
- [source_metadata.json](source_metadata.json)：原始构建信息。

Mean ± sample SD across three sessions; slowdowns are paired with Native within each session. 计时包含启动开销；目标断言与工具故障不同。保留断言计时遵循原审核规则，不表示正常完成。原九程序图表不含 SWSQ。
