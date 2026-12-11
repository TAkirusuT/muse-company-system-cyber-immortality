---
name: company-system
description: Use when the user wants many chats/topics organized like a company — a dispatch desk routing real work to department side chats, two-layer memory, receipt-style reporting. Standalone; no sync/migration setup required.
---

# Company System（公司制分工）

**One job: organize the work** — a dispatch desk routes real work to department chats; memory is filed the same way. (Why: repo README.)

## Roles in one breath

- **Boss** = user. Only money / privacy / irreversible reach the Boss.
- **Dispatch desk （指挥部）** = one casual chat; small things answered there, real work routed out, conclusions reported back there.
- **Departments** = side chats named 「职能-部门」, one per function; topic work always continues in its department chat.
- **Main chat (optional)** = only the most important things if used; if unused, conclusions stay at the desk.
- **Employees** = skills/scripts/cheap-model CLIs/subagents inside a department, invoked per task; no standing sub-teams.

## Every-task judgments （每次必用）

1. **Triage （分级派活）.** Answer at the desk when ALL hold: no department context needed, at most one quick check, answerable in ~2 minutes. Else route as a self-contained brief (goal, constraints, done = ?). Routing must never cost more than the task.
2. **No matching department? Create it first** (「职能-部门」 naming), then route. Don't ask the Boss.
3. **Escalation:** employee → department lead hands-on → Boss (money/privacy/irreversible only).
4. **Receipt reporting （回执制）.** Conclusion points (a few lines) + evidence path/link. Detail text XOR evidence file, never both; default = points + file path, detail only in the file (`~/workspace/departments/<dept>/`, English: tech/admin/ops/content/finance/command). Full detail in chat only when the user asks — then no file. Raw output/logs never enter or cross chats.
5. **Memory read rule.** Before department work: read core `~/MEMORY.md` + only the relevant section of your own department file (grep the heading). Never whole file, never other departments'. **Controlled exception:** the dispatch desk may attach a one-time read grant to a cross-department brief — named department file + named section heading(s), read-only, this task only, no re-granting, receipt carries conclusions not raw text. No grant in the brief = no cross-read, no exceptions inferred.
6. **Batch + reset + triggers.** Same-department small tasks go as one dispatch. Department state lives in files, not chat history. Event triggers (no timers): on every completion receipt that writes memory, run `scripts/inspect.py` — core >40 lines sink at that write, >45 sink immediately before other work; department chat ≥40 user turns or ≥120 tool calls → finish current task, then archive/reopen same name. Remind the user to rotate a long dispatch chat and pin the new one.
7. **Compress tool output** for high-redundancy commands (e.g. RTK prefix) + cap/grep-first/save-full-read-part. Floor: body text never compressed, key verification reads the original, insufficient output → re-run native.
8. **Token optimizations:** report to the user first, apply only after approval. **Do it right the first time** — one thorough pass beats repeated optimization passes.

## Must-read references （防跳过细节）

- **Setting up / renaming departments / writing the org chart / unsure which department owns a topic** → read `reference/routing.md` first.
- **Writing or trimming memory, core over ~40 lines, deciding where a fact belongs** → read `reference/memory.md` first.
- **Claiming the system saves tokens, or a week after adoption/changes** → read `reference/verify.md` and measure; never claim unmeasured percentages.
- Templates: `templates/org-chart.md` (org chart), `templates/department-file.md` (department file).
- **Deterministic checks:** `scripts/inspect.py` (core lines + archive triggers), `scripts/verify_stats.py` (before/after stats); usage in `scripts/README.md`. Run the script instead of eyeballing thresholds.

## Setup

Agree departments → create/rename chats → write org chart into rules/cheat sheet → split memory into two layers → tell the user: just talk to the dispatch desk.
