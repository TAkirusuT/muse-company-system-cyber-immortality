#!/usr/bin/env python3
"""Token audit: bytes/lines/longest-line for always-loaded files + skill descriptions.
Usage: audit.py [file ...]  (default: ~/MEMORY.md ~/AGENTS.md ~/SOUL.md if present)
Exit 0 ok, 1 warning (any file >8KB), 2 hard (any file >12KB)."""
import pathlib, sys
home = pathlib.Path.home()
paths = [pathlib.Path(p).expanduser() for p in sys.argv[1:]] or \
        [home/n for n in ("MEMORY.md", "AGENTS.md", "SOUL.md")]
code = 0; total = 0
for f in paths:
    if not f.exists():
        print(f"MISS {f}"); continue
    b = f.stat().st_size; total += b
    lines = f.read_text(errors="replace").splitlines()
    longest = max((len(l) for l in lines), default=0)
    flag = "HARD >12KB" if b > 12288 else "WARN >8KB" if b > 8192 else "OK"
    code = max(code, 2 if b > 12288 else 1 if b > 8192 else 0)
    print(f"{flag} {f.name}: {b} bytes, {len(lines)} lines, longest {longest} chars")
print(f"TOTAL resident: {total} bytes")
skills = list((home/"workspace/custom-skills").glob("*/SKILL.md"))
desc = sum(len(l) for s in skills for l in s.read_text(errors="replace").splitlines()
           if l.startswith("description:"))
if skills:
    print(f"skills: {len(skills)}, description lines total {desc} bytes")
sys.exit(code)
