# 00 · Core Ideas: Mechanisms and Slots

English | [中文](zh/00-core-ideas.md)

> Role: the **mechanism-layer authority** for the whole blueprint. This document covers "what this is, why it exists, and what to do when a part is swapped."
> The maxim in one line: **Mechanisms are the substance; components are slots.** Swap tools freely; the method does not move.
> How to read: read this document first, then open `AGENT.md` to start work. The authoritative details are in 01–08; this document does not repeat their body text, only gives an at-a-glance view plus pointers.

## 1. What This Blueprint Is

This is a **method for using an agent**: grow an AI assistant into a cognitive partner that grows over time — it remembers your experience, holds its boundaries, understands you better the more you use it, rather than being a mere tool that starts from zero every session.

It solves three structural defects of general-purpose agents:

1. **Amnesia**: when a session ends, everything learned, every pitfall hit, every misunderstanding corrected evaporates.
2. **Distortion**: conclusions and logs are stirred together, copied material cannot be told apart from your own understanding, and retrieval turns into a mush.
3. **Normlessness**: rules are scattered in many places, change one and forget three, and what the docs say and what the system does slowly drift apart with nobody noticing.

These correspond to six mechanisms (at a glance; for the authoritative body text see each document):

| Defect | Mechanism | Authority |
|---|---|---|
| Amnesia | cognitive continuity, evolution trail | `01` invariants 01/07, `03` §7 |
| Distortion | dual-store discrimination, write gate, single-source rule | `03` §1–§5, `04` §5 |
| Normlessness | dual runtime, governance loop | `05`, `06` |

## 2. The Maxim: Mechanisms Are the Substance, Components Are Slots

- **Mechanism**: a behavioral rule that does not change with the tool. Telling "is this a conclusion or a process", passing the four questions before writing, leaving a trail for old cognition, one rule living in only one place, establishing a contract for large jobs, proposing before changing a rule — none of these have anything to do with any software.
- **Component**: the current implementation of a slot. Tools die, change their terms, raise prices, and run away. Mechanisms and data must live longer than tools.
- **Contract**: each slot defines "what capability it must provide". An implementation that satisfies the contract can take the job; one that does not is replaced.
- **Data sovereignty**: your cognitive assets are plain text and structure (markdown cards + bidirectional links, tagged memory facts, text documents), not locked into any tool's proprietary format. Swapping a part = export data + swap the renderer; the mechanisms keep running.

## 3. Contracts of the Four Slots

### 3.1 Knowledge-Layer Slot (storing and rendering conclusion knowledge)

- Responsibility: store conclusions that "still hold when detached from the context of the day", and render a browsable knowledge structure.
- Contract (required capabilities):
  1. Card-based: one card, one conclusion; readable on its own when the context is stripped away.
  2. Bidirectional links: explicit references, supporting paired backlinks.
  3. Searchable: by name, by full text.
  4. Renderable relationships: render a relationship graph from the bidirectional links.
  5. Plain-text storage: the entire knowledge base is an ordinary folder that can be copied and put into git.
- Current implementation: **Obsidian**. Its role in this blueprint is exactly that of a **knowledge renderer** — it reads markdown and bidirectional links and produces a graph. Replaceable at any time.
- Replacement candidates: any combination of "markdown + links + graph output". Other bidirectional-link note tools, a git repository + static site generator + a graphing script, can all fill this slot.
- Replacement steps: the knowledge base is just a folder. Point the new tool at the same folder → verify that bidirectional links jump and the graph renders → done. **The knowledge card itself is the migration unit; there is no export loss.**

### 3.2 Memory-Layer Slot (process memory)

- Responsibility: store "what happened" — decisions, preference framings, pitfalls and lessons, cognitive changes, observations.
- Contract (required capabilities):
  1. Write interface (retain semantics): write tagged facts into long-term memory.
  2. Retrieval interface (recall semantics): find specific history, specific facts.
  3. Synthesis interface (reflect semantics): induce long-term patterns across events.
  4. Attachable write-guidance prompt: the first gate for noise control (see `03` §5).
  5. Exportable: export the full set of tagged facts.
- Current implementation: **Hindsight** (local API + bank).
- Replacement candidates: any store of "tagged facts + semantic retrieval" — a memory service, a vector store plus a script, or even structured logs plus a retrieval script.
- Replacement steps: full export (including mental models and directives) → import into the new backend → verify record count + probe recall → change the config to point at it → pass the acceptance checks in `08`.
- **The easiest thing to lose is the guidance prompt, not the data.** The guidance prompt determines memory quality; export it first when migrating.

### 3.3 Execution-Layer Slot (agent runtime)

- Responsibility: sessions, inference scheduling, tool calls, subagent dispatch, skill loading.
- Contract (required capabilities):
  1. On-demand skill loading (progressive disclosure).
  2. Tool scheduling and MCP integration.
  3. Subagent dispatch (the precondition for the swarm, see `05`).
  4. Versionable configuration and documentation (a profile is a directory that can go into git).
  5. Attachable memory layer.
- Current implementation: **Hermes Agent** (profile-based).
- Replacement candidates: any agent framework that has the notion of "skills / tools / subagents".
- Replacement note: SOUL, docs, and skills are all plain text. Cross-framework migration = move directories + adjust frontmatter to fit.

### 3.4 Perception-Layer Slot (external information)

- Responsibility: searching, fetching, and reading external material.
- Contract: findable, fetchable, readable; **outputs never enter any long-term store automatically** — the principal first judges their value.
- Current implementation: the search stack (search backend + fetch backend + reading tool).
- Replacement: swap freely with the API ecosystem. The mechanisms are unconcerned.

## 4. General Rules for Swapping Parts (Pitfall Avoidance)

1. Three steps for a swap: **define the contract → export the data → verify the loop**. Verifying the loop = write one record, recall it once, render once; only when all three succeed is the migration complete.
2. Data sovereignty checklist: Is the knowledge plain text? Can memory be exported in full? Is the configuration text? If any one of these is locked in a proprietary format, the design is wrong — fix that first before talking about swapping parts.
3. After a migration, pass the ten acceptance checks in `docs/08-replication.md`. Without passing acceptance, the migration is not complete.
4. When writing your own documents, write "memory layer / knowledge layer" in rules, not tool names. Tool names appear only in "current implementation" and in the configuration manual.

## 5. What This Method Says at the Level of "Using an Agent"

Five practices for living with an agent over the long term. Tool-agnostic; they hold on any agent framework:

1. **Set the contract before starting work**: for a large job, first write a Task Contract (goal / scope / do-not-touch / acceptance). Agents have strong execution and a weak sense of boundaries; the contract supplies the boundaries. (`05` §4.1)
2. **Judge acceptance by evidence**: whether a job is done is judged by tangible artifacts (command output / paths / counts), not by the agent's self-report. (`05` §4.2)
3. **Record every decision**: every decision goes into the decision log, append-only. Three weeks later, this is the only record of "why it was done that way at the time". (`06` §5)
4. **Propose before changing a rule**: the four documentation-first steps + the three-question checklist. Prevents "the docs say one thing and the system does another". (`06` §3)
5. **Check what already exists before building capability**: a new type of work automatically triggers a first search — local → web-wide → build your own; after searching, **report proactively** (existing options, the trade-off between frontier and stable, recommendation and reasoning), and start work only after the user decides. Prevents working behind closed doors, reinventing the wheel, and missing better options. (`04` §4)

Why it works: an agent is a collaborator with strong execution and weak memory. Externalize **memory** to documents and the memory layer, leave **judgment** to the human, and dispatch **execution** to the swarm. The more fluent you become with this division of labor, the more the agent resembles a partner and the less it resembles a mere tool.

## 6. Pointers

- Red-line invariants: `01-principles.md`
- Top-level structure: `02-architecture.md`
- Memory mechanism details: `03-memory-model.md`
- Capability-layer governance: `04-capability.md`
- Dual runtime and swarm: `05-runtime.md`
- Documentation governance: `06-governance.md`
- Configuration manual: `07-setup.md`
- Acceptance checklist: `08-replication.md`
- Framework migration in practice: `09-portability.md`
- Self-evaluation: `10-evaluation.md`
- Kickoff protocol: `AGENT.md` at the repository root
