# Methods (detail, load on demand)

## Where tokens actually go
- Resident injection every turn: rules + memory + skill/connector lists.
  A 16KB memory file costs more than any single tool call. Measure bytes.
- Tool outputs: logs, JSON, HTML, search results. Usually the second sink.
- Relaying: the same detail pasted worker→lead→user triples its cost.
- Re-reading: whole files when a grep for one section would do.

## Memory: two layers + byte cap
Core file = current state + pointers only (target ≤40 lines AND ≤8KB;
>12KB = sink now). Facts live in topic files read on demand (grep the
section first). Rules live in one rules file; never duplicate a rule in
memory — point to it. Completed items sink to a monthly summary file.

## Tiered dispatch + receipts
Small/trivial: answer directly, no subagent, no file, no process.
Real work: delegate with a brief; worker returns a few conclusion lines +
evidence file path. Detail text XOR evidence file, never both. Batch small
items for the same worker into one dispatch.

## Output compression
- Shell: filter/noise-strip command output before the model reads it
  (RTK or equivalent); keep the original reachable.
- Web: extract to markdown (defuddle/readability class tools) or render
  JS pages to text (headless text browsers); never feed raw HTML.
- Files/logs: head/tail/grep with line caps; summarise counts, not rows.
- Replies: conclusion first, shortest form that keeps the facts.

## Context budget & compression ladder
1. Drop duplicates and stale state. 2. Sink detail behind pointers.
3. Summarise completed threads into state lines. 4. Archive long chats and
reopen fresh — state lives in files, not chat history. Watch position bias:
put the operative instruction last / repeat the key constraint in the brief.

## Scripted thresholds
Deterministic checks beat judgement: memory lines+bytes, chat turns/tool
calls for archive prompts, pack/file size gates, secret scans before
sharing. Warn level = fix at next write; hard level = fix before other work.

## External tools (evaluate, don't stack)
Context compressors (Headroom/pithio class) help most on JSON/logs and are
reversible; output-style compression (Caveman class) overlaps with terse
reply rules; prompt-pruning libraries (LLMLingua class) are lossy and heavy
— never on rules/memory. Proxy-based tools only work where you control the
model call path; otherwise use them as manual CLI pre-compressors.
Compare overlap/increment/replacement against what you already run, prefer
permanently-free open source, audit data exfiltration before installing.

## Audit checklist
Resident bytes per file + longest lines; skill description total; evidence
file count/size; duplicate rules; relay duplication; then propose ranked by
bytes-saved-per-turn ÷ risk. Optimisation changes need owner approval;
report before/after with real numbers.

## Context budget ratio 20/30/30/20
Budget a working context roughly: 20% resident rules/memory, 30% current
task evidence, 30% tool output, 20% headroom for the reply and surprises.
If resident exceeds ~20%, sink it before adding anything else. If tool
output exceeds ~30%, compress/filter before reading more.

## Memory writing discipline
Record outcomes and decisions, not process or error trails. Teaching/
explanation content the user asked to learn is not memory — don't store it.
Cancelled work ("forget it") is not recorded at all. This keeps memory small
and stops stale process detail from being re-read every turn.

## Bypass the browser with APIs and helpers
Reading a page through a full browser is the most expensive route. Prefer:
official APIs, dedicated read helpers/CLIs, feed/JSON endpoints, markdown
extraction. Reserve browser automation for actions that truly need a UI.
Same fact, a fraction of the tokens.

## Skill description slimming
Skill lists inject every description every turn. Cap each at ~160 chars /
first sentence; move triggers and detail into the skill body (loaded only
when used). Audit the total: dozens of verbose descriptions quietly become
a resident file of their own.

## Pack/share gate (scripts before shipping)
Before packaging or publishing anything: inspect size gates, diff against
the previous version (added/removed/changed with hashes), scan for secrets
and redact hits in a copy (never edit originals silently), and conflict-
check before applying incoming files over local ones. Deterministic script
verdicts, stop on block, report one line.

## Approval batching
Each approval prompt costs a round-trip and user attention. Batch related
actions into one dispatch, write instructions complete and correct the
first time, reuse existing authorisations, and prefer routes already
approved. Fewer, bigger, correct requests beat many small ones.
