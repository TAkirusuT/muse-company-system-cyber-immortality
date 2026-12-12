---
name: token-saver
description: Cut agent token spend: audit resident context, tier tasks, cap memory bytes, compress tool output. Use when tokens/cost/context bloat is the topic.
---

# Token Saver

Measure first, then cut the biggest resident cost. Details: `reference/methods.md`.

## Audit (always first)
Run `python3 scripts/audit.py [paths...]` — reports bytes/lines of always-loaded
files, longest lines, and skill-description totals. Rank cuts by bytes saved
per turn, not by file count.

## Rules
1. **Resident budget**: everything injected every turn (system/memory/rules/
   skill list) gets a byte cap, not just a line cap. Long lines defeat line
   caps. Sink detail to on-demand files; keep an index line.
2. **Tier the work**: trivial questions answered inline; only real work gets
   subagents/departments/files. Delegation overhead can exceed the saving.
3. **Receipts, not transcripts**: workers return conclusion + evidence path.
   Raw logs/full text live in files, never pasted into chat or relayed twice.
4. **Compress tool output**: filter shell output (e.g. RTK-style), head/tail
   logs, grep before reading, extract pages to markdown instead of raw HTML.
5. **Thresholds in scripts, not eyeballs**: byte/line/turn limits checked by a
   script with warn/hard levels; merge evidence files monthly.
6. **Verify**: re-run audit after changes; grep key facts still reachable;
   report before/after bytes. Back up before deleting anything.
