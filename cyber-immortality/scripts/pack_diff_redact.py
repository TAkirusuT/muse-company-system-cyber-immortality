#!/usr/bin/env python3
"""Incremental pack diff + secret scan/redact.

Manifest lines in previous VERSION.md may be plain paths, or the richer form
this script writes with --write-manifest:
  - path | 1234 | sha256:<hex>
Diff: added / removed / changed (hash or size differs; plain-path manifests
can only prove added/removed, changed is reported as 'unknown-no-hash').
Secret scan: regexes for common key/token formats. Default = alert only,
exit 2 on hits, source untouched. --redact-to DIR copies the tree there with
hits replaced by [REDACTED-IN-SYNC-PACK]. Never prints secret values.
"""
import argparse, hashlib, pathlib, re, shutil, sys

PATTERNS = [
    ("openai-style key", re.compile(r"sk-[A-Za-z0-9_-]{20,}")),
    ("github token", re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}")),
    ("aws access key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("bearer token", re.compile(r"(?i)bearer\s+[A-Za-z0-9._-]{20,}")),
    ("private key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("assigned secret", re.compile(r"(?i)(api[_-]?key|access[_-]?token|secret|password)\s*[:=]\s*['\"]?[A-Za-z0-9._/+=-]{16,}")),
]
REDACTED = "[REDACTED-IN-SYNC-PACK]"

def sha(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()

def parse_manifest(path):
    entries = {}
    for line in pathlib.Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"\s*-\s+(\S+)(?:\s*\|\s*(\d+))?(?:\s*\|\s*sha256:([0-9a-f]{64}))?", line)
        if m and ("/" in m.group(1) or "." in m.group(1)):
            entries[m.group(1)] = (int(m.group(2)) if m.group(2) else None, m.group(3))
    return entries

def scan_text(text):
    hits = []
    for name, rx in PATTERNS:
        for m in rx.finditer(text):
            if REDACTED not in m.group(0):
                hits.append((name, text.count("\n", 0, m.start()) + 1))
    return hits

def redact_text(text):
    for _, rx in PATTERNS:
        text = rx.sub(REDACTED, text)
    return text

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("pack_dir")
    p.add_argument("--prev-version", help="previous pack's VERSION.md for diff")
    p.add_argument("--write-manifest", metavar="FILE", help="write fresh manifest (path|size|sha256) to FILE")
    p.add_argument("--redact-to", metavar="DIR", help="copy tree to DIR with secrets redacted")
    a = p.parse_args()
    root = pathlib.Path(a.pack_dir).expanduser()
    files = {str(f.relative_to(root)): f for f in sorted(root.rglob("*")) if f.is_file()}

    if a.prev_version:
        prev = parse_manifest(a.prev_version)
        added = sorted(set(files) - set(prev)); removed = sorted(set(prev) - set(files))
        changed, unknown = [], []
        for rel in sorted(set(files) & set(prev)):
            size, digest = prev[rel]
            if digest:
                if sha(files[rel]) != digest: changed.append(rel)
            elif size is not None:
                if files[rel].stat().st_size != size: changed.append(rel)
            else:
                unknown.append(rel)
        print(f"added ({len(added)}): " + (", ".join(added) or "-"))
        print(f"removed ({len(removed)}): " + (", ".join(removed) or "-"))
        print(f"changed ({len(changed)}): " + (", ".join(changed) or "-"))
        if unknown:
            print(f"unknown-no-hash ({len(unknown)}): prev manifest lacks size/hash; re-scan all: " + ", ".join(unknown))

    total_hits = 0
    for rel, f in files.items():
        try:
            text = f.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for name, lineno in scan_text(text):
            print(f"SECRET {rel}:{lineno} {name}"); total_hits += 1
    print(f"secret scan: {total_hits} hit(s)")

    if a.redact_to:
        dest = pathlib.Path(a.redact_to).expanduser()
        for rel, f in files.items():
            out = dest / rel; out.parent.mkdir(parents=True, exist_ok=True)
            try:
                out.write_text(redact_text(f.read_text(encoding="utf-8")), encoding="utf-8")
            except UnicodeDecodeError:
                shutil.copyfile(f, out)
        print(f"redacted copy written: {dest}")

    if a.write_manifest:
        lines = [f"- {rel} | {f.stat().st_size} | sha256:{sha(f)}" for rel, f in files.items()]
        pathlib.Path(a.write_manifest).write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"manifest written: {a.write_manifest} ({len(lines)} files)")
    return 2 if total_hits and not a.redact_to else 0

if __name__ == "__main__":
    sys.exit(main())
