# token-saver

A small, dependency-free skill for cutting AI-agent token spend — measured,
not vibes. Works for anyone running an agent with resident rules/memory,
subagents, and tool output.

## What it does
- **Audit first**: `scripts/audit.py` reports bytes/lines/longest-line of
  always-loaded files and total skill-description size.
- **Resident budget**: byte caps (not just line caps) on everything injected
  every turn; sink detail behind pointers.
- **Tiered dispatch + receipts**: trivial work inline; real work delegated,
  returning conclusion + evidence path instead of transcripts.
- **Output compression**: filter shell output, extract web pages to
  markdown, grep before reading.
- **Scripted thresholds**: warn/hard limits checked by scripts, monthly
  evidence merging, secret-scan gates before sharing.

## Install
Copy this folder into your agent's skills directory. No dependencies,
no network calls, no data collection. Python 3 stdlib only for the audit.

## Layout
- `SKILL.md` — the always-loaded core (kept ~1.5KB)
- `reference/methods.md` — full method detail, loaded on demand
- `scripts/audit.py` — resident-context audit

MIT licensed.
