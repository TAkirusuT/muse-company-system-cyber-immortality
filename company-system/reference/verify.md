# Verify reference — does it actually save tokens?

Read this when: claiming the system saves tokens, or a week after adoption / after changing these rules.

Measure, don't claim percentages without data. Before adopting (or before/after any change to these rules), record three numbers; re-measure after a week of real use:

1. **Core layer size** — `wc -l ~/MEMORY.md` (target: under the ~40-line cap).
2. **Actual read volume per department task** — lines/bytes of memory files actually read (core + the one section), vs. whole-file reads before.
3. **Dispatch count** — how many tasks were routed vs. answered at the desk under the triage rule; routing everything (including trivia) means triage isn't working.

If the numbers didn't move, the structure isn't paying for itself — say so and adjust.

**Tooling:** keep a one-line-per-task log (`date,bytes_read,routed`; routed=1 dispatched, 0 answered at desk — departments append it in their receipt bookkeeping, no separate system) and run `../scripts/verify_stats.py --log <log> --split-date <change date>` for the before/after 7-day comparison (tasks, bytes read, avg bytes/task, dispatch ratio). No log = no claim; start logging and measure a week later.
