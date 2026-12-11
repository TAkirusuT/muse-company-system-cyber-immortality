#!/usr/bin/env python3
"""Sync-pack patrol: pack size + handover brief size.
Exit: 0 ok, 1 warning (pack >5MB or handover >8KB), 2 hard (pack >10MB)."""
import argparse, pathlib, sys
MB = 1024 * 1024

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("pack_dir")
    p.add_argument("--handover", default="handover-brief.md", help="name inside pack, or path")
    a = p.parse_args()
    root = pathlib.Path(a.pack_dir).expanduser()
    if not root.is_dir():
        print(f"HARD pack dir not found: {root}"); return 2
    total = sum(f.stat().st_size for f in root.rglob("*") if f.is_file())
    code = 0
    if total > 10 * MB:
        print(f"HARD pack {total/MB:.2f}MB >10MB: trim before upload"); code = 2
    elif total > 5 * MB:
        print(f"WARN pack {total/MB:.2f}MB >5MB"); code = 1
    else:
        print(f"OK pack {total/MB:.2f}MB <=5MB")
    h = pathlib.Path(a.handover).expanduser()
    if not h.is_absolute():
        h = root / h
    if not h.exists():
        print(f"WARN handover not found: {h}"); code = max(code, 1)
    elif h.stat().st_size > 8 * 1024:
        print(f"WARN handover {h.stat().st_size}B >8KB: trim"); code = max(code, 1)
    else:
        print(f"OK handover {h.stat().st_size}B <=8KB")
    return code

if __name__ == "__main__":
    sys.exit(main())
