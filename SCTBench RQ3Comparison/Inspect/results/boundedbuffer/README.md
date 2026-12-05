# Inspect.boundedbuffer

状态：诊断记录，未纳入正式开销结果。

PERIOD 三次复测一次完成，两次在默认调度预分析阶段超过 60 秒；观察到 futex 等待和 sched_yield。具体用户态根因尚未确定。

`results/` 保存已读取的日志摘录或诊断证据；不是正式五方法数据。`scripts/source/`（若存在）为静态审查副本。
