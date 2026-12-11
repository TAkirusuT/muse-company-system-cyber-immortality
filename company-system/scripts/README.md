# company-system scripts（细节下沉，SKILL.md 只留指针）

纯 Python 标准库，无依赖。退出码：0 正常 / 1 警告 / 2 硬超限。

## inspect.py — 巡检 + 触发点

```bash
python3 scripts/inspect.py [--memory ~/MEMORY.md] [--turns N] [--tool-calls N]
```

- MEMORY.md：≤40 行 OK；41–45 警告（下次回执/写记忆时下沉）；>45 硬触发（当场先下沉再干别的）。40 是目标上限、45 是硬触发，不冲突。
- 归档触发：部门侧聊用户轮次 ≥40 或工具调用 ≥120 → 做完当前任务后归档、同名重开，并提示用户。计数由部门在回执时自报（无平台计数源时按可见轮次估，宁早勿晚）。
- 触发时机（事件驱动，不设定时任务）：完结回执写入记忆时顺手跑一次；部门聊天明显变长时带计数跑。

## verify_stats.py — 验证统计

```bash
python3 scripts/verify_stats.py --log tasks.csv --split-date YYYY-MM-DD
```

日志一行一任务（CSV 或 JSONL）：`date,bytes_read,routed`，routed=1 派部门 / 0 指挥部直答。输出 split 前 7 天 vs 后 7 天的任务数、读取字节、单任务均值、派活比例。无日志源时由部门回执顺手记一行，不另建系统。判定见 `../reference/verify.md`。
