---
name: memory-gate
description: "Use when writing information into long-term memory (retain). Executes the memory write gate: timing check, prohibition self-check, and four questions."
version: 1.0.0
tags: [discipline, memory]
---

# memory-gate — Memory Write Gate

English | [中文](SKILL.zh.md)

> Operational entry point. For design rationale and background see `docs/03-memory-model.md` in the cog-blueprint repo; when the two differ, docs is the knowledge authority and this skill is the execution entry point.

## When to Use

- About to call retain to write long-term memory (whether auto-triggered or written explicitly).
- Wrapping up a complex task, or the user explicitly asks for a record.
- Not for: querying memory (recall/reflect are read-only operations and do not pass this gate).

## Rules and Steps

### Timing (first decide whether to write at this moment)

1. Only two moments allow writing: ① wrapping up a complex task; ② the user explicitly asks for a record.
2. Keep `auto_retain` off. Auto-writing every turn is the main source of noise.

### Prohibition Self-Check (any hit: do not write)

1. Agent process output: option menus, lists of candidate options, confirmation requests, progress report templates, status lines waiting for a reply.
2. Knowledge body: theorems, formulas, long derivations. Bodies belong in the knowledge base; memory keeps only state facts plus pointers.
3. Credentials: passwords, API keys, tokens.
4. One-off pleasantries.

Exception: the user's decision on an option is itself recordable. The menu itself is never written.

### Four Questions (answer each; write only if all pass)

1. **Should it be written**: is this "what happened, what was decided, what pitfall was hit"? Is it the user's decision or exact words, or your own inference? Do not write inferences; wait for confirmation.
2. **Does it hit a prohibition**: check against the four prohibitions above.
3. **Is it self-contained**: a single fact readable on its own. Subject + context + time anchor. Keep the user's exact words in quotes; keep self-invented names as-is.
4. **Is it complete enough**: wrapping up a complex task covers four things — result, decisions and their effect, pitfalls (symptom → root cause → fix), pointers (doc paths, knowledge card names). Write only declarative sentences about what has already happened.

### Write Format (recommended)

- Event: one sentence on what was done.
- Result and decisions: what was decided, and the conditions under which it holds or lapses.
- Pitfalls and lessons: symptom → root cause → fix.
- Pointers: related docs, knowledge cards, code paths.
- With domain tag `domain:<value>`, value taken from your domain enum.

### Stable Conclusion Rule

- Only ≥2 independent contexts across time count as a stable conclusion. A single occurrence is an observation only.
- Independent context = different date + different task or topic. Repeated mentions in the same session do not count.
- Time-bound decisions keep their validity window and scope; after expiry they serve only as historical evidence.

## Pitfalls

- Writing "I plan to…" or "awaiting your confirmation…" into memory. Memory takes only declarative sentences about what has already happened.
- Editing memory text with PATCH. That triggers re-embedding and loses derived data. To express a new fact, retain a new record.
- Letting subagents write memory on their own. Long-term cognition responsibility rests with the orchestrator; write once at wrap-up.
- Recording "mastered" after one good performance. Wait for a second independent context.
