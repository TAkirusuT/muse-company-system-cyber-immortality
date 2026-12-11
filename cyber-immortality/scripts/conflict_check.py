#!/usr/bin/env python3
"""Department-file conflict guard for pull/apply. Never silently overwrites.

Compares incoming memory/departments/*.md against local ones by sha256
(mtime shown for context). Optional --baseline MANIFEST (path|size|sha256
lines, e.g. last applied VERSION.md) proves which side changed:
  local==baseline, incoming changed  -> safe to apply
  incoming==baseline, local changed  -> keep local
  both changed / no baseline + differ -> CONFLICT
Default dry-run. --apply: safe files copied; conflicts keep local untouched
and save incoming as <name>.conflict-<timestamp>.md beside it, then the user
must be told. Exit: 0 clean, 3 conflicts present.
"""
import argparse, datetime, hashlib, pathlib, re, shutil, sys

def sha(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()

def baseline_hashes(path):
    out = {}
    for line in pathlib.Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"\s*-\s+(\S+).*sha256:([0-9a-f]{64})", line)
        if m:
            out[pathlib.PurePosixPath(m.group(1)).name] = m.group(2)
    return out

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--local", required=True, help="local memory/departments dir")
    p.add_argument("--incoming", required=True, help="incoming pack's memory/departments dir")
    p.add_argument("--baseline", help="last applied VERSION.md manifest with sha256")
    p.add_argument("--apply", action="store_true")
    a = p.parse_args()
    local, incoming = pathlib.Path(a.local).expanduser(), pathlib.Path(a.incoming).expanduser()
    base = baseline_hashes(a.baseline) if a.baseline else {}
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    conflicts = 0
    names = sorted({f.name for f in incoming.glob("*.md")} | {f.name for f in local.glob("*.md")})
    for name in names:
        lf, inf = local / name, incoming / name
        if not lf.exists():
            print(f"NEW {name}: incoming only" + (" -> copied" if a.apply else ""))
            if a.apply:
                local.mkdir(parents=True, exist_ok=True); shutil.copyfile(inf, lf)
            continue
        if not inf.exists():
            print(f"LOCAL-ONLY {name}: keep (deletion needs explicit user confirmation)")
            continue
        lh, ih = sha(lf), sha(inf)
        if lh == ih:
            print(f"SAME {name}"); continue
        bh = base.get(name)
        if bh and lh == bh:
            print(f"SAFE-UPDATE {name}: only incoming changed" + (" -> applied" if a.apply else ""))
            if a.apply: shutil.copyfile(inf, lf)
        elif bh and ih == bh:
            print(f"KEEP-LOCAL {name}: only local changed")
        else:
            conflicts += 1
            why = "both changed since baseline" if bh else "differs, no baseline to prove which side changed"
            print(f"CONFLICT {name}: {why}; local mtime={datetime.datetime.fromtimestamp(lf.stat().st_mtime):%F %T} "
                  f"incoming mtime={datetime.datetime.fromtimestamp(inf.stat().st_mtime):%F %T}")
            if a.apply:
                copy = local / f"{lf.stem}.conflict-{stamp}.md"
                shutil.copyfile(inf, copy)
                print(f"  local untouched; incoming preserved as {copy.name}; ask user which wins / merge by hand")
    if conflicts:
        print(f"{conflicts} conflict(s): do NOT overwrite; report to user with the conflict copies")
        return 3
    print("no conflicts")
    return 0

if __name__ == "__main__":
    sys.exit(main())
