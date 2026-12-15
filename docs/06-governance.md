# Documentation Governance

English | [中文](zh/06-governance.md)

This document explains how documentation is layered, how it is changed, how changes are recorded, and how cognitive assets are protected.
There is only one goal: keep what the documentation says and what the system does consistent over the long term.

Companion templates:

- `templates/decision-log.template.md` —— decision log
- `templates/task-contract.template.md` —— Task Contract
- `templates/swarm-brief.template.md` —— swarm worker brief

For task execution and swarm dispatch see `docs/05-runtime.md`. For capability registration and cleanup see `docs/04-capability.md`.

## 1. Document layers: what each of the five layers owns

Documentation has five layers. Each layer owns only its own business.

- **Design layer** (architecture baseline): what the system is. It holds the red-line invariants, top-level structure, and the not-to-do list. Changes here weigh the most.
- **Rules layer** (execution details): who does what and when. Process rules such as docs-first and capability-first check live here.
- **Mechanism layer** (mechanism policy): how a given mechanism runs. Example: the memory write gate, the rules for using search results.
- **Registry layer** (registry tables): the ledger of existing capabilities. Skill registry, tool registry. The ledger must match the capabilities actually loaded.
- **Decision layer** (decision log): the running record of every decision. Append-only, never overwritten.

Filing mnemonic: design goes in the design layer, rules in the rules layer, mechanisms in the mechanism layer, registrations in the registry layer, decisions in the decision layer.
Before a new document is written to disk, find its home with the mnemonic. If a document has no home, do not write it yet; first ask what it actually governs.

Authority hierarchy (when two documents conflict, resolve by this order, highest to lowest):

1. Identity constitution (SOUL)
2. Design layer
3. Rules layer
4. Mechanism layer
5. Registry layer
6. Manuals and indexes

Within a domain, newer law beats older law. For the current stance on a decision, the latest entry in the decision log governs.

## 2. A rule lives in only one place

- Each rule has exactly one authoritative source.
- When other documents mention the rule, they write only a pointer: file name plus section number. Do not copy the body text.
- Reason: copy the body twice and you update one copy and forget the other. The two slowly drift apart and nobody notices.
- If the same rule is found in two places: keep the authoritative source, turn the other place into a pointer.
- Quick-reference summaries, READMEs, and manuals carry pointers only. To change a rule, change the authoritative source, not the summary.

## 3. Docs-first

Before changing architecture, mechanisms, or institutions, write the documentation first. This is a process, not something that relies on memory.

### 3.1 Why it exists

Documentation that disagrees with reality = a hidden bug.
A typical incident: the documentation says "the scheduled task is registered" but it is not registered in practice. Nobody tested it, nobody noticed.
Docs-first turns "think it through before the change, verify alignment after the change" into a fixed action.

### 3.2 Triggers

If any one of these applies, run this process:

- A. Change rule-type documents: rules and stances in the design, rules, mechanism, and registry layers.
- B. Change capability or configuration semantics: adding, removing, or changing a skill's behavior contract; onboarding, starting, or stopping MCP, plugins, scheduled tasks; keys in config files that affect behavior; behavioral variables in environment variables.
- C. Change storage structure or conventions: memory store configuration, tag conventions, paths, ports, naming.
- D. Any operation that would make a sentence in existing documentation false. Including deleting files, archiving, renaming.

Exemptions (no proposal):

- Pure content output: knowledge cards, notes, organizing material.
- One-off scripts or probes.
- Read-only audits and investigations.
- One-off adjustments the user asks for verbally on the spot. They do not become a mechanism.

An exemption waives only the proposal, not "do not make documentation false".
If you incidentally make a sentence of documentation false, fix it in passing, or record it as pending.

### 3.3 Four steps (the order cannot be skipped)

**Step 1 · Proposal (before the change).** All four elements are required:

```
[Change proposal · YYYY-MM-DD] <title>
What changes: <file/mechanism/parameter, named down to the path or key>
Why: <the user's decision in their own words / measured gap (command output or file:line)>
Impact: <documents, registries, scripts that must follow; write "none" if none>
Acceptance criteria: <executable: command / spot-check criteria / the three questions>
```

- Where it lands: the day's entry in the decision log; record it as a forward-looking draft first.
- For changes that need the user's decision, wait for the user's go-ahead before executing.
- Small changes (single file, no ripples) need just one line: `Proposal: <what changes> | because <reason> | impact <none/…> | acceptance <…>`.
- Large changes (spanning multiple files) may get a proposal file of their own, with a pointer in the log.

**Step 2 · Execute.** Do it per the proposal, nothing smuggled in.
If during execution you find you need to touch something outside the proposal, stop and start a separate proposal.

**Step 3 · Synchronize three places (immediately after the change).**

1. Documentation: change the authoritative source itself. Changing only the summary copy does not count.
2. Decision log: append the result and the landing status (proposal → done / dropped).
3. Registry: update the ledgers as needed — the skill registry, capability registry, and so on.

**Step 4 · Acceptance.** Pass the three-question checklist (see 3.4).

### 3.4 Three-question checklist

- [ ] **Was the documentation changed?** The authoritative source, not the summary copy.
- [ ] **Was the log/registry recorded?**
- [ ] **Is it aligned?** Run a real spot check against the acceptance criteria: the literal wording of the documentation matches reality. Give command output or file:line.

All three must pass to count as done.
If any one fails, it is not done. Write it into pending, or keep fixing.

### 3.5 Iron rules

1. No proposal, no change to architecture documents and mechanisms. The exception is zero-semantic fixes (typos), with one line recorded after the fact.
2. Documentation that disagrees with reality = a bug. On finding it, record it as pending and fix it on the spot or schedule the fix. "Leave it for now, deal with it later" is not allowed.
3. After a change you must verify it yourself. Writing only "updated" does not count.
4. The user's decision in their own words is not rewritten. The original words are kept on file, not a character changed.
5. A rule has only one authoritative source.
6. The body of a FROZEN document is untouched, zero bytes changed. For the revision process see section 6.

### 3.6 Common misuse (counter-examples)

- Changed a skill's behavior rule but did not touch the registry table. Result: ledger and reality disagree.
- Documentation says "registered, live" but no command was run to check. Result: the documentation lies. Verification looks at the actual state: for scheduled tasks, the task list; for plugins, the enabled list in the config; for MCP, the server config.
- Saying "we will do XX later" in chat counts as a rule. Result: nothing on disk, so it does not count.
- Changed only the summary, not the authoritative source. Result: the authoritative source is still old.

## 4. Documentation that disagrees with reality = a bug

- Criterion: some sentence in the documentation does not match the system's actual behavior or actual state.
- Handling: record pending → fix on the spot or schedule the fix → run the three questions after the fix.
- Verification must be a real test: give command output or file:line. "Looks right" is not accepted.

## 5. Decision log

- Role: the single running record of every decision.
- Append-only: do not overwrite, do not delete old entries. To change a stance, append a new entry.
- Format: see `templates/decision-log.template.md`.
- Location: the single file in the decision layer. New entries go at the newest position.
- When stances conflict, the latest entry in the decision log governs.

## 6. FROZEN document process

- FROZEN means: the body and header are untouched, zero bytes changed.
- Which documents should be FROZEN: stable identity baselines such as the identity constitution (SOUL).
- SOUL is a frozen identity baseline, not a configurable system parameter.
- Revision conditions: both must hold at once. One, the user explicitly agrees. Two, the decision log records it.
- What the record contains: the reason for the change, what changed, the version number increment, and a statement of what was not changed.
- Order of operations: write the proposal first → wait for the user's agreement → execute → record in the decision log → update the version status.

## 7. Permission levels L1 / L2 / L3

- **L1**: search, read, analyze, draft, local tests. The agent executes autonomously.
- **L2**: change project files, local changes. Limited to within the workspace, record a change summary.
- **L3**: publishing, deleting important data, large spending. Requires explicit user authorization. The agent stops and waits for authorization.
  - Publishing includes: submitting a PR, public release, uploading to an external platform.
- Subagents do not inherit L3 permission. For a subagent to perform an L3 action, it must be explicitly whitelisted.
- When unsure which level applies, treat it as the higher level.

## 8. Zero physical deletion

- Protected objects: cognitive assets and unique information. Examples: skills, long-term memory, project files, stored credentials.
- These objects are not physically deleted. Permitted operations: demote, annotate, archive.
- Exception: pure copies with no unique information, and superseded drafts. Deletable only when two conditions are met: the reference check passes, the hash evidence is recorded.
- The deletion process has five steps:
  1. Reference check: list who references it, hard link or soft reference.
  2. Fix links first: point references to the new location, or mark them invalid.
  3. Evidence: record the hash (e.g. sha256), size, time.
  4. Delete.
  5. Final sweep: confirm no dangling references remain.
- An explicit delete order from the user counts as L3 authorization.

## 9. Protecting the user's original words

- The user's original words are not rewritten. The original words are kept on file, not a character changed.
- Agent annotations are isolated with a fixed marker. Suggested format: `[Annotation: <content>]`.
- The marker name is up to you. What matters: fixed, conspicuous, separate from the original words.
- Reason: the original words are evidence of intent. A rewritten "original quote" makes later sessions misjudge the user's intent.
- The same holds for the cognitive evolution trail: new conclusions are added alongside old ones, keeping the trail. Old ones are not deleted.
