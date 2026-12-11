#!/usr/bin/env python3
"""Company-system patrol: core-memory lines + chat-archive triggers.

Exit: 0 ok, 1 warning (>40 lines or archive threshold hit), 2 hard (>45 lines).
Thresholds: 40 = target cap, 45 = sink-now hard trigger (see reference/memory.md).
Archive prompt: department chat >=40 user turns OR >=120 tool calls.
"""
import argparse, pathlib, sys

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--memory", default=str(pathlib.Path.home() / "MEMORY.md"))
    p.add_argument("--turns", type=int, default=0, help="user turns in current department chat")
    p.add_argument("--tool-calls", type=int, default=0, help="tool calls in current department chat")
    a = p.parse_args()
    code = 0
    f = pathlib.Path(a.memory).expanduser()
    if not f.exists():
        print(f"WARN memory not found: {f}"); code = max(code, 1)
    else:
        n = len(f.read_text(encoding="utf-8", errors="replace").splitlines())
        if n > 45:
            print(f"HARD MEMORY.md {n} lines >45: sink entries now, before other work"); code = 2
        elif n > 40:
            print(f"WARN MEMORY.md {n} lines >40 target cap: sink at next receipt/memory write"); code = max(code, 1)
        else:
            print(f"OK MEMORY.md {n} lines <=40")
    if a.turns >= 40 or a.tool_calls >= 120:
        print(f"WARN archive trigger: turns={a.turns} (>=40) tool_calls={a.tool_calls} (>=120); "
              "finish current task, then archive + reopen same-name department chat")
        code = max(code, 1)
    else:
        print(f"OK archive trigger not hit: turns={a.turns}/40 tool_calls={a.tool_calls}/120")
    return code

if __name__ == "__main__":
    sys.exit(main())
