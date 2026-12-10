---
name: cyber-immortality
description: Cyber immortality for a Muse personal agent: the assistant's rules, memory, skills and connectors live permanently in a shared cloud-drive folder, kept current by a two-way sync protocol, so the data is always *somewhere* — whichever Muse account the user opens, it reads the pack and is the same assistant. Use when the user wants their Muse to survive account switches, rotate between accounts without splitting into two different assistants, or set up the sync that makes that possible. Standalone: works with whatever file layout the user already has.
---

# Cyber Immortality（赛博永生）

**Core idea: the account is just a body. The data is the soul — and the soul lives in the cloud, not in any account.**

An assistant dies when its account's quota ends *only if* everything it is — rules, memory, skills, working style — exists solely inside that account. Cyber immortality removes that single point of death:

- The assistant's files live **permanently** in a shared cloud-drive folder, in a secret-free pack.
- A **sync protocol** keeps that pack current: whichever account is in use, its changes flow back into the pack.
- Any Muse account that reads the pack **becomes** the same assistant. Not a copy of a dead one — the same one, continuing.

Merely exporting a one-time package is **not** immortality; that's just moving house. Immortality is the data being *always there* — not on this account, then on that one — kept alive by sync. The one-time pack still exists in this skill, but only as the **bootstrap**: how a new account first connects to the living data.

---

## The channel

- One shared folder in the user's cloud drive (Google Drive works well), dedicated to the pack, e.g. `<助手名>同步包`.
- Every account the user rotates through must have that drive connected. Nothing else is required: no server, no API keys, no third-party tool.

## What lives in the pack

```
START_HERE.md          <- self-executing instructions for a Muse reading the pack
VERSION.md             <- pack timestamp + file manifest
AGENTS.md              <- working rules
MEMORY.md              <- long-term memory
USER.md / IDENTITY.md / SOUL.md
<速查表>.md            <- verified-facts cheat sheet (if the user keeps one)
runbooks/              <- fixed procedures (if any)
custom-skills/         <- all custom skills
custom-connectors/     <- all custom connectors (docs + helpers, no credentials)
memory/                <- any additional memory files the user keeps
handover-brief.md      <- context that lives in chats and can't travel (see below)
```

Only distilled files — never raw logs, transcripts, or process files.

## The sync protocol (the lifeline)

### Push — the account in use changed something

1. Trigger: this side changed something structural — rules, memory, skills, connectors. Routine chat doesn't count.
2. Rebuild the pack from the current files (full rebuild every time; don't patch the old pack).
3. Fill a fresh `VERSION.md`: build timestamp + complete file manifest.
4. Run the **secret scan** (red line below). Fix every hit before upload.
5. Upload as a **new** entry in the shared folder. Never overwrite in place.

### Pull — another account takes over

1. **Only when the user says so** — "sync", "读同步包", or equivalent. Never pull unprompted, never on a schedule.
2. Pick the pack marked latest with the newest `VERSION.md` timestamp.
3. Apply per its `START_HERE.md`: fixed order (rules → identity/memory → cheat sheet & runbooks → skills & connectors → other memory files), whole-directory replacement, deletions included.
4. Report the checklist back to the user, citing 2–3 specifics from the pack to prove it landed.

### Versioning rules

- **Never overwrite in place.** Each upload carries its build timestamp and is tagged 「最新」 (latest).
- Keep exactly **two** packs in the folder: the latest + the previous one (rollback if a pack is broken). Delete older ones.
- Conflict rule: if both sides edited the same memory, **the pack with the newest `VERSION.md` timestamp wins wholesale — no merging.** Hand-merging divergent memories costs more tokens than it saves and produces Frankenstein facts.

### Why manual, never scheduled

- **Token cost.** Building a pack means re-reading everything; applying one means the other side re-reads everything. On a schedule, that bill arrives daily whether or not anything changed. On request, it arrives exactly when the user is about to switch — the only moment freshness matters.
- **No real-time sync either.** The user talks to one account at a time by design, so consistency at switch-over time is enough.

## Bootstrap — a new account joins (the one-time part)

When a fresh account meets the pack for the first time, it follows the pack's `START_HERE.md` (template provided). That letter must let it restore everything without asking the user step by step:

1. What this pack is and who it is for.
2. **Apply order** with a file-mapping table (pack path → destination path); whole-directory replacement, deletions included.
3. The secret red line, restated: connector authorizations and keys are **not** in the pack; the user re-connects each connector and re-enters keys through the secure flow; never ask the user for a plaintext secret.
4. A completion checklist to tick off and report, plus a "prove you read it" step: cite 2–3 specific user rules/preferences from the pack.
5. Read the handover brief before taking on work.

From that moment the new account is inside the protocol above: it pushes its own changes back, and the data stays alive.

## Secret red line (run on EVERY pack build)

**No password, API key, token, private key, or credential value ever enters the pack.**
Scan every file before upload; remove or redact offending lines and mark them `[REDACTED-IN-SYNC-PACK]`. A note may record *that* a key exists and where it is stored (e.g. "API token lives in secure storage"), never its value. If in doubt, leave the line out.

## Hard limits (tell the user plainly)

- **Connector authorizations do not travel.** OAuth connections are bound to each account; every account connects its own (once, a minute each) and stays connected independently.
- **Secrets do not travel.** Each account holds its own keys, entered via its own secure flow. Never ask the user for a plaintext secret to "help" move it.
- **Chat history does not travel.** Conversations stay inside each account. Bridge: every pack carries a short `handover-brief.md` (template provided) — open threads, pending decisions, current states; distilled conclusions only, never transcripts. The receiving side reads it first, so the user's ongoing business survives every hop.

## Setup checklist

1. Confirm the user's cloud drive is connected; create the shared folder.
2. Inventory the user's files against the pack list; include what exists, skip what doesn't.
3. Build the first pack from the templates (`START_HERE.md`, `VERSION.md`, `handover-brief.md`); run the secret scan; upload; tag as latest.
4. Tell the user: the data now lives in the folder, not in this account; any account that reads it is the same assistant; sync happens only when they ask; secrets and connector logins never travel.
