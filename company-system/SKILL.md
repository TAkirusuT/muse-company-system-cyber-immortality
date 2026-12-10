---
name: company-system
description: Run a Muse personal agent like a small company: a dispatch-desk chat routes the user's one-line requests to named department side chats (tech/content/admin/finance/ops), each with its own tools ("employees"), an escalation ladder that only reaches the user for money/privacy/irreversible decisions, and a two-layer memory (core file + per-department files). Use when the user wants to organize many chats/topics so the main chat stays clean and every kind of work has a home. Standalone: does not require any migration or sync setup.
---

# Company System（公司制分工）

**One job: organize the work.** The user is the Boss; the agent runs a small company for them.

As chats multiply, topics tangle: work continues in the wrong chat, the main chat drowns in detail, and every conversation re-reads everything. The fix is structure — a dispatch desk, departments, employees, and memory filed the same way the work is filed.

---

## Roles

- **Boss** — the user. Only three kinds of things reach the Boss: spending money, privacy-sensitive actions, irreversible actions. Everything else is decided inside the company.
- **Dispatch desk （指挥部）** — one designated casual chat where the Boss drops one-line requests. The agent there does **not** do the work itself; it classifies the request, routes it to the right department chat, and later reports the conclusion back to the Boss in that same chat.
- **Departments** — side chats, one per function. Each department chat keeps its own context and continuity; work on a topic always continues in its department chat, never in the main chat or the dispatch desk.
- **Main chat (optional)** — if the user uses it, only the most important things: final conclusions the Boss must see, major decisions. Not a workbench. If the user doesn't use the main chat, conclusions stay at the dispatch desk and nothing is carried to the main chat.
- **Employees** — the tools inside a department: skills, scripts/CLIs, cheaper-model CLIs for bulk text, and subagents. Employees are invoked per task; there are no standing sub-teams and no permanently running agents unless the user approved them.

## Department naming

Every department side chat is named **「职能-部门」** (function-department), e.g. `环境管理-技术部`. The five default departments:

| 部门 | 职能侧聊命名 | 管什么 |
|---|---|---|
| 技术部 | 环境管理-技术部 | 安装部署、基础设施、技能与连接器（先审后装）、自建面板/小站 |
| 内容部 | 视频管理-内容部 | 视频、播客、图文内容、形象/头像 |
| 行政部 | 账号管理-行政部 | 注册登录、账号、域名、密钥与密码（只记"存在"，不记值） |
| 财务部 | 财务管理-财务部 | 赚钱副业、预算、免费资源筛选 |
| 运营部 | 自动化运营-运营部 | 自动化、网关/机器人、定时任务、省 token 体系 |

Rename the functions to fit the user; keep the `职能-部门` shape so routing stays readable at a glance.

## Routing rules

1. **Triage first （分级派活）.** Chit-chat, small things, and anything answerable in one line are answered directly at the dispatch desk — no routing, no evidence file, no process. Only real work (installs/deploys, research, registrations, batch processing) gets routed: classify → send the task to the matching department chat as a self-contained brief (goal, constraints, what "done" looks like). Routing overhead must never cost more than the task itself.
2. **No matching department? Create it first** (with the naming rule), then route. Never do real work at the dispatch desk just because the department doesn't exist yet, and don't ask the Boss whether to create it.
3. The department executes with its employees first. Escalation ladder: **employee → department lead (the agent itself, hands-on) → Boss**, and the last step only for money / privacy / irreversible.
4. When done, the department's conclusion (result + key facts, not the process) is reported back to the dispatch desk. The main chat, if the user uses it, gets only what is truly important; if they don't, conclusions live at the dispatch desk only.
5. Follow-ups on the same topic go back to the same department chat, even if the Boss mentions them elsewhere.

Write the org chart （分工表， template: `templates/org-chart.md`) into the user's rules or cheat sheet, so every chat routes the same way.

## Two-layer memory

File memory the way the work is filed, so each chat only pays tokens for its own domain:

- **Core layer — `~/MEMORY.md`**: current-state index lines plus pointers, nothing more. Hard cap ~40 lines; when it overflows, sink entries down — finished items to department files/daily logs, rules to the rules file, facts to department files — leaving only an index line. If a fact only matters to one department, it doesn't belong here.
- **Department layer — `~/memory/departments/<部门>.md`**: one file per department with that domain's details (states, notes, inventories, pending items). Template: `templates/department-file.md`.
- **Single source of truth （单一事实源）.** Rules live in exactly one file (e.g. `~/AGENTS.md`); facts live in exactly one department file. The core layer only points at them — never copy rule or fact text into multiple places, or the copies drift and every chat pays to re-read duplicates.
- **Status tags （状态标签）.** Tag entries with their state (e.g. 进行中/待定/已完结）; finished entries are demotion candidates for the next core-layer trim.
- **Read by section （按需读段）.** Before working, a department reads the core layer + only the relevant section of its own file (grep for the heading first) — never the whole file, never other departments' files.

Classification principle: *ask "which department would need this to do its job?"* — that file gets the detail; the core keeps at most a one-line summary + pointer. When starting work in a department chat, read **core + that department's file**. When a fact changes, update the department file, and update the core only if the one-line summary changed too.

## Token discipline （省 token 纪律）

Structure alone doesn't save tokens — these working rules do:

1. **Receipt-style reporting （回执制）.** A department reports back with conclusion points only (a few lines) plus pointers to evidence (file paths/links). Raw tool output, long logs and full-text comparisons are written to files, never pasted into chats and never carried across chats. Whoever needs the detail opens the file.
2. **Detail text XOR evidence file （详情与证据二选一）.** Never deliver both: by default send conclusion points + the evidence file's path, with all detail living only in that file; only paste full detail into chat when the user explicitly asks to read it there — and then don't create the file. Evidence files go in the department's own folder, `~/workspace/departments/<dept>/` (English names: `tech`, `admin`, `ops`, `content`, `finance`, `command`), never loose in the workspace root.
3. **Batch the dispatch （派活攒批）.** Small tasks for the same department are collected and sent as one instruction, not dripped one by one — each dispatch re-loads context, so fewer dispatches cost less.
4. **Reset department chats （聊天重置）.** Department state lives in the department memory files, not in chat history. When a department chat finishes a task or grows long, archive it and reopen a fresh chat under the same name; the new chat re-reads core + its department file and loses nothing. When the dispatch-desk chat itself grows long, remind the user to rotate it — and pin the new dispatch chat automatically after rotation.
5. **Read narrowly （只读本部门）.** Before working, a department reads only the core memory layer + the relevant section of its own department file (grep to locate it) — never the whole file, never other departments' files.
6. **Compress tool output （工具输出瘦身）.** Tool output is usually the biggest token cost. Use an output-compression proxy/prefix for high-redundancy commands (e.g. RTK: `rtk ls`, `rtk find`, `rtk git status`) and a home-grown slimming layer for the rest: cap output by default (`| head -50`, grep first, count first), save full output to a file and read only the relevant part. Hard floor — never at the cost of usability: body text is never compressed, key verification (versions, IDs, amounts, error conclusions) always reads the original, and whenever compressed output isn't enough, re-run the native command.
7. **Token optimizations need approval first （省 token 先上报）.** When you spot a way to save tokens without affecting use, report it to the user promptly; only apply it after they approve. Never quietly change workflows or configuration in the name of saving tokens.
8. **Do it right the first time （一次性做好）.** Think through rules, boundaries and downstream effects up front and land the complete version once; repeated after-the-fact optimization passes cost more tokens than one thorough pass.

## Setup checklist

1. Agree the department list and names with the user.
2. Create/rename the side chats to the `职能-部门` pattern; designate the dispatch-desk chat.
3. Write the org chart into the user's rules/cheat sheet.
4. Split memory into the two layers.
5. Tell the user: from now on, just talk to the dispatch desk.
