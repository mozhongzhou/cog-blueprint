---
name: capability-first
description: "Use when facing a new task you have not done before, possibly reinventing the wheel, or unsure which tool to use. Executes the capability-first check in three steps with a record."
version: 1.0.0
tags: [discipline, capability]
---

# capability-first — Capability-First Check

English | [中文](SKILL.zh.md)

> Operational entry point. For design rationale see `docs/04-capability.md` §4 in the cog-blueprint repo.

## When to Use

- The task type is new and you are unsure how to do it.
- You may be reinventing the wheel: writing a script, building a flow, integrating an external service.
- You do not know which tool to use for the task.
- Exemption: tasks already explicitly covered by an existing skill. Loading and running that skill is itself a capability-first hit; no separate record needed.

## Rules and Steps

Fixed order; none of the three steps may be skipped:

1. **Check locally**. Scan the names and descriptions of all skills; check tools available in this session; check connected MCP tools; check the capability registry. On a hit, load it and read it closely.
2. **Search the web**. Search open-source solutions, official tools, community practice. Selection preference: official, high-star, recently maintained.
3. **Build your own**. Only when the first two steps find nothing, write it yourself. Before starting, record "no existing solution found after searching".

Each step must involve a real action. You must be able to say "what was scanned, what was read". Going through the motions is not capability-first.

**Auto-trigger**: any hit starts the capability-first check automatically, without waiting for the owner's instruction. The check has begun the moment a new type of work appears.

### Report and Selection (must inform the user after checking; no working in silence)

1. Report the list of existing solutions (name + version + source).
2. Report the trade-offs: cutting-edge vs most stable, and where they differ (check reviews, issues, maintenance activity).
3. Report the recommendation and the reason; if unsure, give two options for the user to choose. Act only after the user decides.

Rationale: checking without telling is half-finished work; deciding for the user oversteps authority. The point of the capability-first check is to help the user take fewer detours and avoid pitfalls.

### Record (goes into the decision log)

```text
[capability-first · YYYY-MM-DD] Task: <one sentence>
 Local: <what was scanned; hit / miss>
 Web: <searched or not; if found, write source + version>
 Conclusion: reuse <name@version> | build your own (no existing solution found after searching)
```

- Found an existing one: record source plus version, reuse directly, do not rebuild.
- Not found: must record "no existing solution found after searching" before starting.
- Small tasks: note one line in the session. Major tasks: must write to the log.

## Pitfalls

- Writing by hand without checking locally. Local coverage usually already exists.
- Building after a quick search finds nothing, and not recording "no existing solution found after searching". Later readers cannot tell "searched" from "not searched".
- Finding a solution but not using it, or reusing it without recording the version. After an upgrade changes behavior, nobody knows.
- Treating "searched" as "checked". A web search means actually reading the candidates, not just reading result titles.
