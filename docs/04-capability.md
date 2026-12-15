# Capability Layer Governance

English | [中文](zh/04-capability.md)

The capability layer governs "what the agent can do". This document covers four things: what the capability layer consists of, how to write SKILL.md, how capabilities are loaded, and how the capability library is governed (capability-first check, single-source rule, registry reconciliation, cleanup criteria).

Related documents:
- The Selective Activation principle in `01-principles.md`: load only the capabilities the current task actually needs.
- The top-level structure in `02-architecture.md`: where the capability layer sits in the system.
- Docs-first in `06-governance.md`: write a proposal before changing a rule.

---

## 1. What the capability layer is

The capability layer has three kinds of parts: skill, tool, MCP. The three have different divisions of labor; do not conflate them.

### 1.1 skill = stable cognitive workflow

A skill is a methodology document. It teaches the agent "what steps this kind of task follows, and what pitfalls exist".

- A skill executes no action. A skill changes what the agent does.
- A skill takes the form of one `SKILL.md` in a directory plus several supporting files.
- Criterion: if a practice will be used repeatedly and is worth fixing in place, write it as a skill. Do not write one-off practices.

### 1.2 tool = external capability

A tool is an action the agent can call within a session. Reading and writing files, running commands, searching the web, dispatching workers — all are tools.

- A tool's boundary is "how far the hand can reach".
- Built-in tools ship with the agent and sit permanently in the session tool table.
- Deferred tools are loaded on demand (see §3.2).

### 1.3 MCP = external service

An MCP is an independent service connected via the Model Context Protocol. The service maintains its own data and tools. The agent calls it through the protocol.

- An MCP's boundary is "what exists outside".
- Typical form: wrapping a set of local data or a group of external APIs into a tool group so the agent can call them uniformly.
- The server carries its own version. Record the version when registering (see §6).

### 1.4 How the three work together

- skill gives method, tool gives action, MCP gives external data or compute.
- A single task usually uses all three at once.
- Example (analogy): a task to organize a batch of documents. The organizing process is a skill; reading and writing files is a tool; the document parsing service is an MCP.

### 1.5 Why govern

Capabilities multiply naturally. Without governance, three diseases are certain:

- Duplication: two skills write the same method; you change one and forget the other.
- Drift: an old skill teaches an old practice that conflicts with current rules.
- Disconnection: a tool or file referenced by a skill no longer exists.

The governance measures are the four sections that follow: capability-first check prevents reinvention, single-source rule prevents drift, registry reconciliation prevents disconnection, cleanup criteria prevent accumulation.

---

## 2. Structure of SKILL.md

A skill is a directory. The core is `SKILL.md`. Supporting files sit beside it.

```text
skills/<category>/<name>/
├── SKILL.md          Core: methods and rules
├── references/       Deep detail: contracts, recovery manuals, cases
├── templates/        Copyable templates
└── scripts/          Companion scripts
```

`SKILL.md` has three parts: frontmatter, body, references.

### 2.1 frontmatter

A YAML header. Required fields:

- `name`: the skill name. Lowercase, hyphenated.
- `description`: one sentence, written as "Use when <trigger condition>. <behavior>."
- `version`: semantic version.
- `tags`: classification tags.

Example:

```yaml
---
name: example-skill
description: "Use when <trigger condition>. <what this skill does>."
version: 1.0.0
tags: [example, workflow]
---
```

`description` is the sole basis for the load decision. The agent decides whether to load this skill from the name and description alone. Therefore:

- The description must state the trigger condition. No slogans.
- The trigger condition states "when to use this skill", not "this skill is good".
- The behavior states in one sentence what will be done once loaded.

### 2.2 Body

The body has a fixed set of sections:

- When to Use: when to use it, when not to use it (boundaries and counter-examples count too).
- Rules and steps: the method of doing the work. Steps use a numbered list, one action per step.
- Pitfalls: pitfalls already hit and how to avoid them. This section is the most valuable part of a skill.

Writing discipline:

- Write rules as imperatives. Do not write "it is suggested to consider ...".
- One skill handles one kind of workflow. If it handles two things, split it into two skills.
- One term, one meaning. Use the same word for the same thing throughout.
- The body is short; deep detail goes in references. A body that is not self-sufficient = a writing failure.

### 2.3 references / templates / scripts

Supporting files do not enter the body. The body writes only pointers: "For details on XX see `references/xx.md`".

- `references/`: contract documents, recovery manuals, long cases. Read on demand.
- `templates/`: copyable templates. The body references them and does not copy their content (single-source rule).
- `scripts/`: companion scripts. The body states clearly when to run them and how to verify them.

---

## 3. Progressive loading

### 3.1 Why

The context window is finite. Injecting all capabilities into context = no room left to work. So load only the capabilities the current task actually needs. This is how Selective Activation lands in the capability layer.

### 3.2 Three-level loading

Skills have three levels:

1. Description level: `skills_list` lists the name and description of every skill. This level sits permanently in context.
2. Body level: after a task hits the trigger condition, `skill_view` loads `SKILL.md`.
3. Supporting level: when deep detail is needed, `skill_view` reads the specific file in references, templates, or scripts.

Deferred tools use the same three levels:

1. `tool_search` to see name and description.
2. `tool_describe` to see the parameter schema.
3. `tool_call` to actually invoke.

Iron rule: search before you call. Do not guess tool names from memory. Guessing a name from memory = calling the wrong tool or calling nothing.

### 3.3 Requirements for writers

Progressive loading determines how a skill is written:

- The description must let the agent classify on its own. It must be possible to judge whether to load without reading the body.
- The body must be self-sufficient. The main flow must be completable without reading references.
- Deep detail goes at the third level. The body keeps only the trunk.

---

## 4. Capability-first check

When facing a new task you have not done before, look for an existing capability first, then consider building your own.

### 4.1 Triggers

Hit any one and run the first check:

- The task type is being done for the first time; you are not sure how to do it.
- You may be reinventing the wheel (writing a script, setting up a workflow, connecting an external service).
- You do not know which tool to use for it.

Exemption: tasks that an existing skill explicitly covers. Loading that skill and executing it is itself a first-check hit; no separate record is needed.

**Auto-trigger**: hit any one and the first-check process starts automatically, without waiting for the owner's order. This is the agent's default action, not a to-do item. The moment a new type of work appears, the first check has already begun.

### 4.2 Three steps (fixed order, no skipping)

1. Local check. Scan the names and descriptions of all skills. Check the tools available in this session. Check the MCP tools already connected. Check the capability registry (see §6). On a hit, load it and look closely.
2. Whole-web check. Search open-source options, official tools, community practice. Selection preference: official, high-star, recently maintained.
3. None of the above → only then build your own.

All three steps require actual action. You must be able to say "what I scanned, what I looked at". Going through the motions does not count as a first check.

### 4.3 Report and selection (must tell the user after the check)

After checking, do not just start working in silence. **Proactively report** three things to help the user take fewer detours and hit fewer pitfalls — this is the reason the capability-first check mechanism exists:

1. **List of existing options**: what was found (name + version + source), local or whole-web.
2. **Selection trade-offs**: what the most cutting-edge one is (new, strong, possibly unstable) and what the most stable one is (long-proven, possibly conservative), and where they differ. Check reviews, check issues, check maintenance activity; speak with facts.
3. **Recommendation and reasoning**: which one is recommended, why, and the known pitfalls. If unsure, give two options for the user to choose from.

Act only after the user makes the call. Checking and not reporting is half-finished; deciding on the user's behalf is overreach.

### 4.4 Record keeping

Write the first-check result into the decision log (see `06-governance.md`). One entry per line:

```text
[capability-first check · YYYY-MM-DD] Task: <one sentence>
 Local: <what was scanned; hit/miss>
 Whole web: <checked or not; if any, write source + version>
 Trade-off: <cutting-edge option vs stable option; the difference in one sentence>
 Conclusion: reuse <name@version> | build (checked, no existing option)
 Report: <told the user; decision: reuse X / build / defer>
```

Rules:

- Found an existing one: record source + version, reuse it directly. Do not rebuild.
- Did not find one: must record "checked, no existing option" before starting work.
- Small tasks can be noted in one line in the session. Major tasks must go into the log.

Why keep records:

- Without recording source and version, the same task gets re-checked next time, or an incompatible version gets reused.
- Without recording "checked, no existing option", later readers cannot distinguish "checked and found none" from "did not check". The two states mean completely different things.

### 4.5 Counter-examples

- Writing it by hand without checking locally. A skill may already cover it.
- Building after searching a bit and finding nothing, and not recording "checked, no existing option".
- Finding one but not using it, or not keeping the version.
- Going through the three steps as a formality with no actual query action.
- **Starting work without reporting after the check**. The user does not learn that a better option exists, and the chance to avoid detours is thrown away for nothing.
- Reporting only one option without a trade-off. Cutting-edge and stable each have a cost; the user has no choice if they have never seen both.

---

## 5. Single-source rule

A rule lives in exactly one place. That place is the authority source. Other documents write only pointers.

### 5.1 Rules

- Before a new rule lands on disk, find its home: which document owns this rule? Decide the home, then write.
- A same-named rule appears in a second place → turn the second place into a pointer.
- Overview and summary documents must be marked "authority text = XX".
- To change a rule, change only the authority source. Overviews that follow along change only their pointers.

Pointer sentence form: "For details on XX see <document name> §<section>".

### 5.2 Why

Two copies will drift. Two copies of the same rule will eventually disagree. Disagreeing rules are worse than no rule: the reader does not know which one to trust, and the agent picks one at random to execute.

### 5.3 Common forms

- Manual-type documents reference detail-type documents with pointers only; they do not copy the body.
- An old long document superseded by a new decision is rewritten as a thin-shell pointer: title + one sentence on supersession + authority pointer + a few lines on trigger timing. Do not leave hundreds of lines of outdated long text in the library misleading loading.
- The same applies between skills: two skills writing the same rule = two copies. Keep one, turn the other into a pointer.

### 5.4 Linkage

Changing the authority source is a rule change. Run the docs-first process (see `06-governance.md`): propose first, synchronize after the change, pass the three-question checklist.

---

## 6. Registry

The three capability types each have a registry:

- skill registry: `skills-registry.yaml`. One entry per skill.
- tool registry: `capability-registry.yaml`. One entry per external capability.
- MCP registry: the MCP domain index. One entry per service.

Minimum fields of a registry entry:

- `name`: name.
- `version`: version.
- `status`: active / candidate deprecated / deprecated.
- `owner`: who maintains it, which domain it belongs to.
- pointer: where the entity is (directory, service address, config key).

A registry is a ledger, not a manual. A ledger's obligation is to agree with reality.

### 6.1 Reconciliation

Reconcile periodically (for example at each governance audit). Three numbers must be able to explain each other:

- Number of registry entries.
- Number of on-disk entities (how many skill directories actually exist, how many tool installs).
- Number loaded at runtime (how many the agent can actually load).

Differences have only three legitimate causes:

- Unrecorded: the entity exists, the registry lacks an entry.
- One entity, two entries: the same entity is registered twice.
- Platform-gated, not loaded: the entity is registered, but the current platform does not load it.

Any difference outside these three = ledger-reality mismatch. Fix it on the spot, or record it as pending and schedule the fix.

### 6.2 Document claims must answer to the runtime ledger

Before a document writes "registered / live", check against the runtime ledger:

- MCP: see `mcp_servers` in the config.
- Plugins: see `plugins.enabled` / `plugins.disabled`.
- Scheduled tasks: see cron's `jobs.json`.
- Number of loadable skills: see Hermes's skill snapshot (`.skills_prompt_snapshot.json`).

Do not use documents to prove documents. Only write "live" after actual measurement. Measured counts must carry a date and note that they vary.

---

## 7. Skill cleanup criteria

The skill library keeps only what is useful and maintainable. Cleanup uses four criteria. Hit any one, and the skill is not in your core need domain, and it can be deleted.

1. No consumer: what the skill needs does not exist on this machine. How to check: for an API key, see whether `.env` configures it; for a CLI, see whether the command exists; for hardware, see whether there is a device.
2. Duplicate or superseded: another skill already covers the same workflow.
3. Contradicts the rules: the practice the skill teaches conflicts with the rules you have set.
4. Zero use: use count is 0 and it is not in the core need domain.

### 7.1 Delete directly vs research first

Delete directly, no need to ask:

- Old drafts in the archive directory.
- Ones already marked "candidate deprecated" in the registry.
- Ones whose platform gate does not include the current platform (per the `platforms` field in the skill snapshot).
- After deletion, clear remnant shells that contain only a readme or are empty directories.

Research first, give a recommendation, wait for the decision:

- Duplicates and suspected-useless ones.
- Research material: line count, use count (`use_count`), last-used time (`last_used_at`), whether the tools declared in `requires_tools` exist on this machine, whether the content is already covered by another skill or mechanism document.
- For each one, give one of three choices — "delete / merge / revise" — with the basis (how many times used, how many lines, duplicate of whom).

### 7.2 Synchronized ledger when deleting a skill

Deleting or renaming a skill requires synchronizing five places. Miss one = ledger-reality mismatch.

1. Delete the directory.
2. Delete the corresponding entry in the skill registry.
3. Delete the corresponding entry in the skill snapshot.
4. Update counts in documents, such as "N loadable".
5. Grep the name across the whole library and fix all pointer sentences (the `related_skills` field, body references like "see skill X").

When merging into a new skill: add a new registry entry, note the merge source in note. Clear the old entries in sync.

### 7.3 Anti-redundancy: one home per piece of knowledge

Before new knowledge lands in a card or a skill, check whether an existing skill has already absorbed it. If absorbed, close the case and record the absorbed status. Two homes for the same knowledge = a redundancy incident.

Process-type skills superseded by a new decision: rewrite them as thin-shell pointers (see §5.3). Keep the old version in history. Do not let outdated long text stay in the skill library and get loaded.

The full protocol for batch memory-audit swarms (version bumps, rework accountability, merging, orphan handling, conservation reconciliation) lives in your own governance skill; this document does not repeat it. That too obeys the single-source rule.

---

## 8. Common misuses

- Using synonyms for the same capability. The registry calls it A, the document calls it B, and grep finds nothing.
- Writing the description as promotional copy. The agent cannot classify it, and the skill is never loaded.
- Copying the full template into the body. When the template changes, the body becomes false. The body writes pointers only.
- Doing only the whole-web check in the capability-first check, not the local check. Rebuilding what already exists locally.
- Finding an existing option without keeping the version. After an upgrade changes behavior, nobody knows.
- Writing the registry without reconciling. By audit time, mismatches have accumulated beyond explanation.
- Writing "live" in a document without measuring. Document != actuality = a bug.
- Deleting the directory during cleanup without fixing pointers. Leaving a pile of broken links.
