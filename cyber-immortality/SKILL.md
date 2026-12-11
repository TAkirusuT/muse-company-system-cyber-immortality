---
name: cyber-immortality
description: Use when the user wants their Muse to survive account switches or rotate accounts as the same assistant — rules/memory/skills live in a cloud-drive pack kept current by a sync protocol (manual by default, opt-in auto upload/sync switches). Standalone; any file layout.
---

# Cyber Immortality（赛博永生）

**Core idea: the account is just a body; the data is the soul, and the soul lives in the cloud** — a secret-free pack permanently in a shared drive folder, kept current by sync; any account that reads it is the same assistant. A one-time export alone is just moving house, not immortality. (Why: repo README.)

## Every-sync judgments （每次必用）

1. **Channel:** one dedicated folder in the user's cloud drive; every rotating account connects that drive. Nothing else required.
2. **Push** when this side changed something structural (rules/memory/skills/connectors; routine chat doesn't count): **incremental rebuild** — diff against last pack's `VERSION.md` manifest, process only changed/added/removed files; fresh `VERSION.md` (timestamp + complete manifest); secret-scan changed files + manifest integrity check; upload as a **new** entry tagged 「最新」, never overwrite in place. Keep exactly **two** packs (latest + previous).
3. **Default manual, opt-in auto:** push/pull only when the user says so — unless they explicitly enabled `auto_upload`/`auto_sync` (independent switches, default off; time + data-profile parameters). Enabled = run by parameters under the safety gates (newer-only, conflict check, snapshot, no auto-deletions, fail-stop, one-line report). Take the 「最新」 pack with newest `VERSION.md`; apply per its `START_HERE.md`; report the checklist, citing 2–3 specifics to prove it landed. Detail: `reference/auto-sync.md`.
4. **Conflict:** newest `VERSION.md` wins for rules/skills — no merging. **Exception, department memory files** (`memory/departments/*.md`): never silently overwrite. Run `scripts/conflict_check.py` before applying; both-sides-changed (or differing with no baseline) keeps local untouched, preserves incoming as a `.conflict-<timestamp>.md` copy, and the user decides. Detail: `reference/sync.md`.
5. **Secret red line, every build:** no password/API key/token/credential value ever enters the pack; redact hits as `[REDACTED-IN-SYNC-PACK]`; record only that a key exists and where. Never ask the user for a plaintext secret.
6. **Size caps:** pack warn >5 MB, hard-stop/trim >10 MB; handover brief warn >8 KB.
7. **Hard limits, tell the user plainly:** connector authorizations don't travel (each account connects its own); secrets don't travel (secure entry per account); chat history doesn't travel (bridged by `handover-brief.md` in every pack).
8. **MEMORY.md definition:** the core index layer (~40-line cap in layered setups; standalone, it may hold the whole long-term memory). The pack syncs that core index as `MEMORY.md`; department/detail files travel too, under their own `memory/…` paths in the manifest — separate path, still in the pack, never merged into `MEMORY.md`.

## Must-read references （防跳过细节）

- **Building or rebuilding a pack** → read `templates/pack-layout.md` (what belongs in the pack) and `reference/sync.md` (push/pull/bootstrap in full) first.
- **First-time setup** → `reference/sync.md` setup checklist + templates `START_HERE.md` / `VERSION.md` / `handover-brief.md`.
- **Deterministic checks (run, don't eyeball):** `scripts/inspect_pack.py` (size caps), `scripts/pack_diff_redact.py` (incremental diff vs last `VERSION.md` + secret scan/redact), `scripts/conflict_check.py` (department-file conflicts), `scripts/auto_sync.py` (auto switch config/due/profile/gates; never talks to the drive itself); usage in `scripts/README.md`.
- **Enabling/disabling auto upload or auto sync, or an auto job fires** → read `reference/auto-sync.md` first; config template `templates/auto-sync.config.example.json` (default all off).
