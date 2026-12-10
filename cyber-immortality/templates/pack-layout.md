# Pack layout — what lives in the pack

```
START_HERE.md          <- self-executing instructions for a Muse reading the pack
VERSION.md             <- pack timestamp + complete file manifest
AGENTS.md              <- working rules
MEMORY.md              <- memory core/index (standalone use: may hold the whole long-term memory)
USER.md / IDENTITY.md / SOUL.md
<速查表>.md            <- verified-facts cheat sheet (if the user keeps one)
runbooks/              <- fixed procedures (if any)
custom-skills/         <- all custom skills
custom-connectors/     <- all custom connectors (docs + helpers, no credentials)
memory/                <- additional memory files, incl. memory/departments/ detail files
handover-brief.md      <- context that lives in chats and can't travel
```

Only distilled files — never raw logs, transcripts, or process files.

**MEMORY.md vs detail files:** the pack syncs the core index as `MEMORY.md`; department/detail files travel too, under their own `memory/…` paths in the manifest — separate path, still in the pack, never merged into `MEMORY.md`, never left out.

**Size caps （体积上限）.** Pack total: warn above **5 MB**, hard-stop and trim above **10 MB** (usual culprits: node_modules, media, caches sneaking into skill folders). Handover brief: warn above **8 KB** — distilled conclusions, not a transcript; if it keeps growing, stale items aren't being closed.
