# Auto upload / auto sync — opt-in switches (default OFF)

Read this when: the user asks to enable/disable automatic upload or sync, or a
scheduled auto job fires. **Default is manual**: nothing uploads or pulls
automatically until the user explicitly turns a switch on. This replaces any
older "only when the user says so, never scheduled" wording with: *default
manual; after the user enables a switch, run by its parameters.*

## Two independent switches

| Switch | Meaning | May run alone |
|---|---|---|
| `auto_upload` | At its scheduled time, build the pack (incremental, per `sync.md`) and upload it as the new 「最新」 | yes |
| `auto_sync` | At its scheduled time, pull the newest 「最新」 pack and apply it under the safety gates below | yes |

Config lives **locally, outside the pack** (it is per-account state):
`~/workspace/cyber-immortality-auto.json` (copy
`../templates/auto-sync.config.example.json` there on first enable). Both
switches ship `enabled: false`. The config file itself never enters the pack.

## Command flow （口令流程）

- 「开启自动上传 每天21:30 全量」→ write config (`auto_upload.enabled=true`,
  schedule daily 21:30, profile full) **and** create the matching scheduled
  job whose instructions are: run `scripts/auto_sync.py check --job upload`
  first; only if DUE, build+gate+upload per below; report one line to the
  command chat. Confirm back: switch, time, profile.
- 「开启自动同步 每周一/四 22:30」→ same for `auto_sync` (weekly, weekdays
  Mon=1..Sun=7).
- 「关闭自动上传」/「关闭自动同步」/「关闭自动」→ set `enabled=false` **and**
  remove/disable that scheduled job. Both halves, every time — config off with
  a live job, or job removed with config on, is a bug.
- No explicit enable from the user = never create the job, never run it.
  Changing time/profile = update config + job together, confirm the new values.

## Parameter 1 — time

`frequency` daily|weekly, `weekdays` (weekly only, Mon=1..Sun=7), `time`
HH:MM in the config `timezone` (local time), `window_minutes` (default 90:
the job counts as due from `time` until `time+window`, so a late-firing
scheduler still runs once, an all-day window never does).
Upload and sync may have different times. **Sync should be later than upload**
(e.g. upload 21:30, sync 22:30): the uploading side must finish building,
gating and uploading first, otherwise the syncing side pulls a half-built or
stale pack and either applies old data or trips the not-newer gate.

## Parameter 2 — data selection (upload profile)

| Profile | Includes | Excludes |
|---|---|---|
| `full` 全量 | Everything in the current pack layout (`../templates/pack-layout.md`), incl. evidence/department work files | Never-list below |
| `core` 核心 | Memory (`MEMORY.md`, `memory/**`), rules (`AGENTS.md` & top-level rule/identity md, cheat sheet, `runbooks/**`), skills/connectors (`custom-skills/**`, `custom-connectors/**`), pack meta (`START_HERE.md`, `VERSION.md`, `handover-brief.md`) | Evidence dirs (`departments/**`), binaries/media, any file >1 MB, never-list |
| `custom` 自定义 | Only paths matching `custom_include` globs (relative, `workspace/` prefix optional) | Everything not matched, never-list |

**Never-list, every profile, no override:** secrets/credentials (`.env*`,
`*credential*`, `*secret*`, `*.pem`, `*.key`, `id_rsa*`, `.ssh/`, `.aws/`,
`.gnupg/`, `.netrc`), connector authorizations, and chat history (`chats/`,
`side-chats/`, `transcripts/`, `*.jsonl`). Enforced in
`scripts/auto_sync.py manifest`, not by eyeballing.

## Division of labour （脚本与 agent 边界）

`scripts/auto_sync.py` (pure stdlib) only decides: config parse/validate,
due-check, profile manifest, and gate verdicts (it shells out to
`inspect_pack.py` / `pack_diff_redact.py` / `conflict_check.py`). It does
**not** talk to the drive. The scheduled agent does the actual drive
upload/pull through its connector, and only after the script says DUE + PASS.

Auto-upload run: `check --job upload` → build staged pack from `manifest`
output (incremental per `sync.md`) → `gate --job upload --pack <dir>
--prev-version <last VERSION.md>` → PASS: upload as new 「最新」, keep two
packs; BLOCKED: upload nothing, report the block.

## Auto-sync safety gates （全部必过，任一不过停机汇报）

1. **Newer only:** incoming `VERSION.md` timestamp must be strictly newer
   than the last applied one, else nothing applies.
2. **Conflict check mandatory:** `gate --job sync` runs `conflict_check.py`
   on department memory files before any apply; conflict → apply nothing,
   notify the user, wait for their ruling (never overwrite).
3. **Snapshot first:** before applying, copy the local tree being replaced to
   a timestamped `pre-sync-<stamp>` backup (`--backup-src/--backup-dst`).
4. **Deletions never automatic:** files present locally but absent in the
   pack are kept and listed in the report; deleting needs explicit user OK.
5. **Fail = stop:** any error stops the run and reports; no retry loop, no
   partial-apply-and-continue.
6. **Report:** every automatic run (success, blocked, or failed) sends one
   line to the command chat: job, version, result.

## Cost note

Auto mode trades tokens for freshness: each run re-reads/builds even when
little changed (incremental build softens the upload side). That is why it is
opt-in per switch — enable only the side(s) actually wanted.
