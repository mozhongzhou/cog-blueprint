---
name: swarm-dispatch
description: "Use when a large job must be split across multiple subagents running in parallel (swarm dispatch). Executes the full flow: contract, dispatch, acceptance, stand-down."
version: 1.0.0
tags: [orchestration, swarm]
---

# swarm-dispatch — Swarm Dispatch

English | [中文](SKILL.zh.md)

> Operational entry point. For the full protocol and rationale see `docs/05-runtime.md` §4 in the cog-blueprint repo. Use `templates/swarm-brief.template.md` for the brief format.

## When to Use

- The task splits into independent subtasks that run in parallel, with the user away and long-horizon autonomy (Runtime B).
- Not for: high-frequency Q&A with the user present (that is Runtime A; just do it).
- Three typing questions: is the user present for high-frequency interaction? Is the feedback loop minutes-level or hours/days-level? Is long autonomous execution needed? When unsure, default to Runtime A.

## Rules and Steps

1. **Establish the Task Contract** (four elements): goal (one verifiable sentence) | scope (what to do, and explicitly what not to do) | do-not-touch list | deliverable list + acceptance criteria. Parallel split: only independent work runs in parallel; dependencies run serially.
2. **Three declarations before starting**: completion criteria + deliverables | shape declaration (shard / race / hybrid; before race dispatch declare the selection rule first pass / rank all / best-of; no picking the winner after the fact) | dependency table depends_on → wave table + TASK.md progress ledger.
3. **Plan review gate**: before finalizing, assign a reviewer worker to check specifically for missing dependencies, wrong order, missed boundaries, and missing verification. Open the wave only after it passes.
4. **Dispatch**: send a full wave in one message; give every worker full context (they cannot see each other); name canonical paths + new filenames up front; settle ownership of shared resources first; workers stage only their own files, commit only, never push.
5. **Collect reports**: workers may report only one of three states — PASS (with evidence handle) / ISSUES (list all issues) / BLOCKED (state the blocker). A handle = SHA / path / count / method. Missing handle: send back once; still missing the second time: record a gap; a gap is not a pass and enters the reconciliation ledger.
6. **Wave gate**: the next wave opens only after every worker in the current wave is handled. Failed retries capped at 2 with exponential backoff; a second failure escalates to the user. A transcript with no progress is judged dead and reclaimed.
7. **Two-phase stand-down**: first order all workers to submit final reports; collect them all before standing down; only with no running workers confirmed and TASK.md fully closed is the job done.
8. **Delivery summary three declarations**: what was done (with hard evidence) | what was not done | risks and debts.

## Iron Rules

- Tasks can be delegated; long-term cognition responsibility cannot. Worker output does not go directly into long-term memory; the orchestrator writes once at wrap-up.
- A worker's self-judgment proves consistency, not correctness. The orchestrator must spot-check; sampling must force coverage of rare categories.
- Report failures truthfully; never fabricate.

## Pitfalls

- Using message volume as the typing criterion. A large single-structured chat is not Runtime B.
- Briefs without full context. Workers cannot see each other; guessing is guaranteed to be wrong.
- Accepting deliverables without handles. Unverified work treated as verified makes all later work wasted.
- Standing down without confirming running workers. Orphan workers left behind corrupt files.
- Reporting only what was done. Scope misunderstanding surfaces only at acceptance.
- Urging workers to "hurry up" mid-way. Urging yields no results, only fake PASSes.
