#!/usr/bin/env python3
"""Auto upload/sync gatekeeper: config, due-check, profile manifest, safety gates.

Pure stdlib. This script NEVER talks to a cloud drive: the scheduled agent
does upload/pull via its connector. This script only decides deterministically
whether a job may run and what may be included. Default config = all off.

Exit codes: 0 ok/due/pass, 1 warning-pass (gate), 2 config error or hard
block (size/secret/stale version), 3 conflict block, 4 disabled/not due.
"""
import argparse, datetime, fnmatch, json, pathlib, re, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
NEVER_PARTS = {".ssh", ".aws", ".gnupg", ".git", "node_modules", "__pycache__",
               "chats", "side-chats", "transcripts", "chat-history"}
NEVER_NAME = re.compile(r"(^\.env($|\.)|credential|secret|\.pem$|\.key$|^id_rsa|^\.netrc$|\.jsonl$)", re.I)
CORE_TOP = {"AGENTS.md", "MEMORY.md", "USER.md", "IDENTITY.md", "SOUL.md",
            "PROACTIVE_PREFERENCES.md", "handover-brief.md", "START_HERE.md", "VERSION.md"}
CORE_PREFIX = ("memory/", "runbooks/", "custom-skills/", "custom-connectors/")
BINARY_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".mp4", ".mp3", ".wav",
              ".zip", ".tar", ".gz", ".pdf", ".db", ".sqlite"}
CORE_MAX_BYTES = 1_000_000

def load_config(path):
    cfg = json.loads(pathlib.Path(path).expanduser().read_text(encoding="utf-8"))
    for job in ("auto_upload", "auto_sync"):
        j = cfg.setdefault(job, {})
        j.setdefault("enabled", False)
        s = j.setdefault("schedule", {})
        s.setdefault("frequency", "daily"); s.setdefault("weekdays", [])
        s.setdefault("time", "21:30"); s.setdefault("window_minutes", 90)
        if s["frequency"] not in ("daily", "weekly"):
            raise ValueError(f"{job}.schedule.frequency must be daily|weekly")
        if not re.fullmatch(r"([01]\d|2[0-3]):[0-5]\d", s["time"]):
            raise ValueError(f"{job}.schedule.time must be HH:MM")
        if s["frequency"] == "weekly" and not s["weekdays"]:
            raise ValueError(f"{job}: weekly needs weekdays [1..7] (Mon=1)")
        if any(d not in range(1, 8) for d in s["weekdays"]):
            raise ValueError(f"{job}.schedule.weekdays must be 1..7 (Mon=1)")
    up = cfg["auto_upload"]
    up.setdefault("profile", "full"); up.setdefault("custom_include", [])
    if up["profile"] not in ("full", "core", "custom"):
        raise ValueError("auto_upload.profile must be full|core|custom")
    if up["profile"] == "custom" and not up["custom_include"]:
        raise ValueError("custom profile needs non-empty custom_include")
    return cfg

def now_in(cfg, override):
    if override:
        return datetime.datetime.fromisoformat(override)
    tz = cfg.get("timezone")
    if tz:
        try:
            from zoneinfo import ZoneInfo
            return datetime.datetime.now(ZoneInfo(tz)).replace(tzinfo=None)
        except Exception:
            pass
    return datetime.datetime.now()

def is_due(job, now):
    if not job["enabled"]:
        return False, "DISABLED"
    s = job["schedule"]
    if s["frequency"] == "weekly" and now.isoweekday() not in s["weekdays"]:
        return False, "NOT_DUE weekday"
    h, m = map(int, s["time"].split(":"))
    start = now.replace(hour=h, minute=m, second=0, microsecond=0)
    end = start + datetime.timedelta(minutes=int(s["window_minutes"]))
    return (start <= now < end), ("DUE" if start <= now < end else "NOT_DUE time")

def never(rel):
    parts = rel.split("/")
    return any(p in NEVER_PARTS for p in parts) or bool(NEVER_NAME.search(parts[-1]))

def norm(rel):
    return rel[len("workspace/"):] if rel.startswith("workspace/") else rel

def included(rel, size, profile, custom):
    if never(rel):
        return False  # secrets/auth/chat history: no profile may include them
    n = norm(rel)
    if profile == "full":
        return True
    if profile == "custom":
        return any(fnmatch.fnmatch(rel, p) or fnmatch.fnmatch(n, p) for p in custom)
    # core: memory + rules + skills; no evidence dirs, binaries, or big files
    if n.startswith("departments/"):  # evidence dirs only; memory/departments is memory, kept
        return False
    if pathlib.PurePosixPath(n).suffix.lower() in BINARY_EXT or size > CORE_MAX_BYTES:
        return False
    if "/" not in n:
        return n in CORE_TOP or n.endswith("速查表.md")
    return n.startswith(CORE_PREFIX)

def manifest(root, profile, custom):
    root = pathlib.Path(root).expanduser()
    out = []
    for f in sorted(root.rglob("*")):
        if f.is_file():
            rel = f.relative_to(root).as_posix()
            if included(rel, f.stat().st_size, profile, custom):
                out.append(rel)
    return out

def run_gate(script, args):
    r = subprocess.run([sys.executable, str(HERE / script), *args],
                       capture_output=True, text=True)
    sys.stdout.write(r.stdout); sys.stderr.write(r.stderr)
    return r.returncode

def parse_ts(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00")).replace(tzinfo=None)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("check", "manifest", "gate"):
        q = sub.add_parser(name)
        q.add_argument("--config", required=True)
        q.add_argument("--job", choices=("upload", "sync"), default="upload")
        q.add_argument("--now", help="ISO datetime override (testing)")
        q.add_argument("--root", help="manifest: source tree root")
        q.add_argument("--profile", choices=("full", "core", "custom"))
        q.add_argument("--pack", help="gate upload: staged pack dir")
        q.add_argument("--prev-version", help="gate upload: last VERSION.md")
        q.add_argument("--local-departments"); q.add_argument("--incoming-departments")
        q.add_argument("--baseline")
        q.add_argument("--local-version", help="gate sync: local VERSION timestamp ISO")
        q.add_argument("--incoming-version", help="gate sync: incoming VERSION timestamp ISO")
        q.add_argument("--backup-src", help="gate sync: dir to snapshot before apply")
        q.add_argument("--backup-dst", help="gate sync: snapshot parent dir")
    a = p.parse_args()
    try:
        cfg = load_config(a.config)
    except Exception as e:
        print(f"CONFIG-ERROR {e}"); return 2
    job = cfg["auto_upload" if a.job == "upload" else "auto_sync"]
    if a.cmd == "check":
        due, why = is_due(job, now_in(cfg, a.now))
        print(f"{why} job={a.job} enabled={job['enabled']} schedule={job['schedule']}")
        return 0 if due else 4
    if a.cmd == "manifest":
        if not a.root:
            print("CONFIG-ERROR manifest needs --root"); return 2
        prof = a.profile or cfg["auto_upload"]["profile"]
        for rel in manifest(a.root, prof, cfg["auto_upload"]["custom_include"]):
            print(rel)
        return 0
    # gate
    due, why = is_due(job, now_in(cfg, a.now))
    if not due:
        print(f"BLOCKED {why}: auto job not enabled/due, do not run"); return 4
    if a.job == "upload":
        if not a.pack:
            print("CONFIG-ERROR gate upload needs --pack"); return 2
        codes = [run_gate("inspect_pack.py", [a.pack])]
        args = [a.pack] + (["--prev-version", a.prev_version] if a.prev_version else [])
        codes.append(run_gate("pack_diff_redact.py", args))
        if 2 in codes:
            print("BLOCKED hard size/secret gate; fix before upload"); return 2
        print("PASS upload gates" + (" (warnings above)" if 1 in codes else ""))
        return 1 if 1 in codes else 0
    # sync gates: newer version only, conflict check mandatory, then snapshot
    if a.local_version and a.incoming_version:
        if parse_ts(a.incoming_version) <= parse_ts(a.local_version):
            print("BLOCKED incoming VERSION not newer than local; nothing to apply"); return 2
    if a.local_departments and a.incoming_departments:
        args = ["--local", a.local_departments, "--incoming", a.incoming_departments]
        if a.baseline:
            args += ["--baseline", a.baseline]
        if run_gate("conflict_check.py", args) == 3:
            print("BLOCKED-CONFLICT notify user, apply nothing"); return 3
    if a.backup_src and a.backup_dst:
        stamp = now_in(cfg, a.now).strftime("%Y%m%d-%H%M%S")
        dst = pathlib.Path(a.backup_dst).expanduser() / f"pre-sync-{stamp}"
        shutil.copytree(pathlib.Path(a.backup_src).expanduser(), dst)
        print(f"BACKUP {dst}")
    print("PASS sync gates; agent may apply (deletions still never automatic)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
