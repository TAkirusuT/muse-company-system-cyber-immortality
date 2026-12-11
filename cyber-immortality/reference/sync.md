# Sync reference — protocol, bootstrap, setup in full

Read this when: building/rebuilding a pack, pulling, or first-time setup.

## Push — the account in use changed something

1. Trigger: this side changed something structural — rules, memory, skills, connectors. Routine chat doesn't count.
2. **Incremental rebuild （增量重建）.** Diff current files against the manifest in the last pack's `VERSION.md` (path + size/mtime or hash); only changed/added/removed files are processed — unchanged files carry over untouched. First pack ever: full build. Run `../scripts/pack_diff_redact.py <pack> --prev-version <last VERSION.md> --write-manifest <file>` for the diff + a sha256 manifest to paste into the new `VERSION.md`; run `../scripts/inspect_pack.py <pack>` for the size caps.
3. Fill a fresh `VERSION.md`: build timestamp + complete file manifest (all files, not just changed ones).
4. Run the **secret scan** (`pack_diff_redact.py`, `--redact-to` for a redacted copy) on every changed/added file, plus a **manifest integrity check**: every manifest entry exists in the pack, every pack file is in the manifest, sizes match. Fix every hit before upload.
5. Upload as a **new** entry in the shared folder, tagged 「最新」. Never overwrite in place. Keep exactly **two** packs: latest + previous (rollback); delete older.

## Pull — another account takes over

1. **Only when the user says so** — "sync", "读同步包", or equivalent; or when their explicitly enabled `auto_sync` switch fires (see `auto-sync.md` gates). Never pull unprompted.
2. Pick the pack marked latest with the newest `VERSION.md` timestamp.
3. Apply per its `START_HERE.md`: fixed order (rules → identity/memory → cheat sheet & runbooks → skills & connectors → other memory files), whole-directory replacement, deletions included — except `memory/departments/*.md`, which go through `conflict_check.py` first (see Conflict rule).
4. Report the checklist back to the user, citing 2–3 specifics from the pack to prove it landed.

## Conflict rule

Rules/skills/templates: **the pack with the newest `VERSION.md` timestamp wins wholesale — no merging.** Hand-merging divergent rules costs more tokens than it saves and produces Frankenstein facts.

**Department memory files (`memory/departments/*.md`) are the one exception — concurrent edits there are real data loss, not drift.** Before applying a pull, run `../scripts/conflict_check.py --local ~/memory/departments --incoming <pack>/memory/departments --baseline <last applied VERSION.md>` (dry-run), then `--apply` once the list is understood:

- **判定标准 (sha256 decides, mtime is context only):** identical → skip; baseline proves only incoming changed → safe-apply; only local changed → keep local; **both changed since baseline, or files differ with no baseline to prove a side → conflict.**
- **On conflict:** local file stays untouched; incoming is preserved beside it as `<name>.conflict-<timestamp>.md`; report both paths to the user — never pick a winner silently, never overwrite the whole directory over a conflict.
- **恢复流程：** user picks one side or hand-merges into the local file → delete the `.conflict-*.md` copy → next push's `VERSION.md` manifest (with sha256, via `pack_diff_redact.py --write-manifest`) becomes the new baseline. Local-only files are never deleted by apply; deletions need explicit user confirmation.

## Why manual by default, auto only opt-in

- **Token cost.** Building a pack means re-reading files; applying one means the other side re-reads them. On a schedule, that bill arrives daily whether or not anything changed. On request, it arrives exactly when the user is about to switch — the only moment freshness matters. (Incremental rebuild cuts the push side; the pull side still reads the pack.)
- **No real-time sync either.** The user talks to one account at a time by design, so consistency at switch-over time is enough.
- **Opt-in exception:** if the user explicitly enables `auto_upload` and/or `auto_sync` (independent, default off), scheduled runs follow `auto-sync.md` — parameters (time, profile), gates, fail-stop. Without that explicit enable, the manual rule above stands unchanged.

## Bootstrap — a new account joins (the one-time part)

When a fresh account meets the pack for the first time, it follows the pack's `START_HERE.md` (template provided). That letter must let it restore everything without asking the user step by step:

1. What this pack is and who it is for.
2. **Apply order** with a file-mapping table (pack path → destination path); whole-directory replacement, deletions included.
3. The secret red line, restated: connector authorizations and keys are **not** in the pack; the user re-connects each connector and re-enters keys through the secure flow; never ask the user for a plaintext secret.
4. A completion checklist to tick off and report, plus a "prove you read it" step: cite 2–3 specific user rules/preferences from the pack.
5. Read the handover brief before taking on work.

From that moment the new account is inside the protocol: it pushes its own changes back, and the data stays alive.

## Secret red line (run on EVERY pack build)

**No password, API key, token, private key, or credential value ever enters the pack.** Scan changed/added files before upload; remove or redact offending lines and mark them `[REDACTED-IN-SYNC-PACK]`. A note may record *that* a key exists and where it is stored (e.g. "API token lives in secure storage"), never its value. If in doubt, leave the line out.

## Setup checklist

1. Confirm the user's cloud drive is connected; create the shared folder.
2. Inventory the user's files against `../templates/pack-layout.md`; include what exists, skip what doesn't.
3. Build the first pack from the templates (`START_HERE.md`, `VERSION.md`, `handover-brief.md`); run the secret scan; upload; tag as latest.
4. Tell the user: the data now lives in the folder, not in this account; any account that reads it is the same assistant; sync happens only when they ask; secrets and connector logins never travel.
