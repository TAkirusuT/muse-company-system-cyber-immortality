# Memory reference — two-layer memory in full

Read this when: writing or trimming memory, the core layer is over ~40 lines, or deciding where a fact belongs.

File memory the way the work is filed, so each chat only pays tokens for its own domain.

## Definitions （统一定义）

- **`~/MEMORY.md` = the core index layer** (~40-line cap): current-state index lines plus pointers, nothing more.
- **Long-term memory = core index + department files + daily logs together.** No single file is "the memory".
- If memory ever travels as a pack: the pack syncs the core index as `MEMORY.md`, and department files travel too — under their own `memory/departments/` paths in the pack manifest, not merged into `MEMORY.md`. Separate path ≠ left out.

## The two layers

- **Core layer — `~/MEMORY.md`**: current-state index lines plus pointers. Hard cap ~40 lines; when it overflows, sink entries down — finished items to department files/daily logs, rules to the rules file, facts to department files — leaving only an index line. If a fact only matters to one department, it doesn't belong here.
- **Department layer — `~/memory/departments/<部门>.md`**: one file per department with that domain's details (states, notes, inventories, pending items). Template: `../templates/department-file.md`.

## Rules

- **Single source of truth （单一事实源）.** Rules live in exactly one file (e.g. `~/AGENTS.md`); facts live in exactly one department file. The core layer only points at them — never copy rule or fact text into multiple places, or the copies drift and every chat pays to re-read duplicates.
- **Status tags （状态标签）.** Tag entries with their state (e.g. 进行中/等待/已完结 + date); finished entries are demotion candidates for the next core-layer trim.
- **Read by section （按需读段）.** Before working, a department reads the core layer + only the relevant section of its own file (grep for the heading first) — never the whole file, never other departments' files. This is the one canonical statement of the read rule; other files point here instead of restating it.
- **Classification principle:** ask "which department would need this to do its job?" — that file gets the detail; the core keeps at most a one-line summary + pointer. When a fact changes, update the department file, and update the core only if the one-line summary changed too.
- **Sink triggers （下沉触发， event-driven, no timers).** 40 lines = target cap; 45 = hard trigger. Every completion receipt that writes memory runs `../scripts/inspect.py` first: 41–45 lines → sink finished/rule/fact entries during that same write; >45 → sink immediately, before any other work, back to ≤40. Never wait for a scheduled cleanup to fix an over-cap core.
- **Controlled cross-department read （受控只读授权）.** Default ban stands. The dispatch desk — only the desk — may attach a grant to a cross-department brief in this exact shape: `授权只读：<department file> §<section heading>` (one grant per section). Boundaries: read-only, that section only (grep the heading, stop at the next heading), this task only (expires with the receipt), no re-granting or forwarding, receipt reports conclusions only — no raw text copied across. A brief without the grant line authorizes nothing; a department that needs more asks the desk for a new grant instead of reading wider. Grants never cover secret values (existence/where only, as always).
