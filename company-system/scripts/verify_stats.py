#!/usr/bin/env python3
"""Verify-stats helper for reference/verify.md.

No universal log source exists, so input is a CSV or JSONL task log the
department keeps (one row per task):
  date,bytes_read,routed        e.g. 2026-01-05,12345,1
  {"date":"2026-01-05","bytes_read":12345,"routed":true}
routed=1/true means dispatched to a department, 0/false answered at desk.
Compares the 7 days before vs the 7 days from --split-date.
"""
import argparse, csv, datetime, json, pathlib, sys

def rows(path):
    text = pathlib.Path(path).read_text(encoding="utf-8")
    if path.endswith(".jsonl"):
        return [json.loads(l) for l in text.splitlines() if l.strip()]
    return list(csv.DictReader(text.splitlines()))

def truthy(v):
    return v is True or str(v).strip().lower() in ("1", "true", "yes", "routed")

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--log", required=True)
    p.add_argument("--split-date", required=True, help="YYYY-MM-DD, first day of 'after' week")
    a = p.parse_args()
    split = datetime.date.fromisoformat(a.split_date)
    buckets = {"before": [0, 0, 0], "after": [0, 0, 0]}  # tasks, bytes, routed
    for r in rows(a.log):
        d = datetime.date.fromisoformat(str(r["date"])[:10])
        if split - datetime.timedelta(days=7) <= d < split:
            b = buckets["before"]
        elif split <= d < split + datetime.timedelta(days=7):
            b = buckets["after"]
        else:
            continue
        b[0] += 1; b[1] += int(r.get("bytes_read") or 0); b[2] += truthy(r.get("routed"))
    for name, (tasks, byts, routed) in buckets.items():
        ratio = f"{routed/tasks:.1%}" if tasks else "n/a"
        avg = byts // tasks if tasks else 0
        print(f"{name}: tasks={tasks} bytes_read={byts} avg_bytes/task={avg} routed={routed} dispatch_ratio={ratio}")
    b, af = buckets["before"], buckets["after"]
    if b[0] and af[0]:
        print(f"delta avg_bytes/task: {af[1]//af[0] - b[1]//b[0]:+d}")
    else:
        print("WARN one side has no tasks in its 7-day window; comparison not valid yet")
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
