---
name: doc-first
description: "Use when changing architecture, mechanisms, rules, or config semantics. Executes the docs-first four steps and the three-question checklist."
version: 1.0.0
tags: [discipline, governance]
---

# doc-first — Docs-First

English | [中文](SKILL.zh.md)

> Operational entry point. For the full flow and rationale see `docs/06-governance.md` §3 in the cog-blueprint repo.

## When to Use

Any hit runs this flow:

1. Changing rule-type docs: rules and conventions at the design, rule, mechanism, and registry layers.
2. Changing capability or config semantics: skill behavior contracts, MCP/plugin/scheduled-task integration and enable/disable, config keys that affect behavior.
3. Changing storage structure or conventions: memory store config, tag conventions, paths, ports, naming.
4. Any operation that would make a sentence of existing docs false. Including deleting files, archiving, renaming.

Exemption (no proposal needed, but docs still must not be made false): pure content output, one-off scripts, read-only audits, one-off ad-hoc adjustments the user requests verbally.

## Rules and Steps

Four steps, order cannot be skipped:

1. **Proposal (before the change)**, all four elements required: what to change (named down to path or key) | why (the user's deciding words or the measured gap) | impact (docs, registries, scripts that must change along with it; write "none" if none) | acceptance criteria (a runnable command or spot-check convention). A small change needs only a one-liner.
2. **Execute** as proposed, no extras. To touch anything outside the proposal, stop and start a separate proposal.
3. **Sync in three places (immediately after)**: ① edit the authoritative source doc itself; ② append the result and landing status to the decision log; ③ update the registry as needed.
4. **Verify** against the three-question checklist:
   - [ ] Docs changed? (the authoritative source, not the quick-view copy)
   - [ ] Log/registry recorded?
   - [ ] Aligned? (actual spot check, with command output or file:line)

Only when all three pass is it complete. Any fail: record pending and keep fixing.

## Iron Rules

1. No proposal, no changes to architecture docs and mechanisms. Typos excepted; record a line afterwards.
2. Docs inconsistent with reality = bug. On discovery, record pending; fix on the spot or schedule the fix.
3. One rule has only one authoritative source. Other docs carry only pointers.
4. Do not paraphrase the user's deciding words.

## Pitfalls

- Changed a behavior rule, did not touch the registry. Result: books do not match reality.
- Docs say "shipped" without running a command to verify. Result: docs lie. Verification must read the actual state file.
- Saying "from now on XX" only in chat and counting it as a rule. Not on disk, so it does not count.
- Only editing the quick-view copy, not the authoritative source. The authoritative source stays stale.
