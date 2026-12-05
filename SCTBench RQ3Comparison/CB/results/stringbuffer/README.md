# CB.stringbuffer

状态：诊断记录，未纳入正式开销结果。

Native 的 LeakSanitizer 报 72 bytes / 2 allocations；IPB/IDB/PCT 出现超时；race 异常退出 139，摘录包含 sanitizer 栈；PERIOD 初步检查通过。未进入正式计时。

`results/` 保存已读取的日志摘录或诊断证据；不是正式五方法数据。`scripts/source/`（若存在）为静态审查副本。
