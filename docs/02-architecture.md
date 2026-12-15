# 02 · Top-Level Structure

English | [中文](zh/02-architecture.md)

> Reader: individual users who want to build a long-term cognitive system for their own AI agent.
> Companion: for red lines and design rationale see [01-principles.md](01-principles.md). This document covers structure only: components, rhythms, assets, data flow, responsibilities.
> Layering note: this document covers the structural side of the mechanism. **The layering of mechanism and components (slot contracts, replacement guidance) is in [00-core-ideas.md](00-core-ideas.md)** — every component name appearing here is a current implementation of a slot, not the architecture itself.
> Principle: after sanitization, make as much public as possible. Mechanisms and configuration are written out in full; instance content is neutralized. All paths use placeholders.

## In One Sentence

Cognitive partner = one long-lived cognitive subject + two interaction rhythms + four classes of shared cognitive assets + one governance mechanism.

Mission: learn, understand, explore, create and evolve together with the user, so that past knowledge, experience and thinking keep working into the future. It comes down to five words: no forgetting, no confusion, no isolation, no stagnation, no closure.

## The Four Components

The full capability of the cognitive partner is made of four parts:

1. **Long-term memory**: preserves cognition across sessions. Uses dual-store: conclusion knowledge goes into Obsidian, process memory goes into Hindsight. The one-sentence discriminator: is this a conclusion or a process? Conclusions go to Obsidian, processes go to Hindsight.
2. **External perception**: acquires information from the internet. The search stack handles search, fetch and reading. External information does not automatically become long-term memory; the subject judges its value first.
3. **Reasoning engine**: your model (`<your-llm>`). Handles reasoning and generation.
4. **Capability layer**: skills, tools, MCP. Stable methods are distilled into skills. External capabilities are wired in as tools or MCP.

(Analogy: long-term memory is like an archive room, external perception is like the senses, the reasoning engine is like the brain, the capability layer is like a toolbox. This label follows invariant 06: label analogies.)

Components and the subject stand in a master–subordinate relationship, not a peer relationship:

- Hindsight stores process: experiences, decisions, observations, cognitive change. The subject decides what to record and how to use it. Hindsight does not determine the subject's behavior. The subject does not directly manage Hindsight's internals.
- Obsidian stores conclusions: concepts, theorems, methods, mnemonics, verdicts. The subject writes cards and cites them. Obsidian does not store copied material. The graph = Obsidian's built-in relationship graph (Ctrl+G); no separate static graph is built.
- The search stack provides information. The subject judges information value. Fetched material is used first and discussed later; it does not go straight into a store.
- The capability layer is a set of capability modules, not the subject itself. The subject handles dispatch and orchestration.

## Capability-First Check

For a new task, check existing capabilities before considering building your own:

1. Check local skills, tools and MCP.
2. If nothing locally, check the whole web for existing solutions.
3. Only if neither exists, build it yourself.
4. If found, record the source and version. If not found, record "checked, no existing solution".
5. Leave a trace of the check result in the decision log.

## Two Interaction Rhythms

Two rhythms, one cognitive subject. Do not create two profiles or two memories. A Runtime is a context-assembly strategy and an execution rhythm, not two cognitive subjects (invariant 02).

### Runtime A · Continuous Interaction (high frequency, short loops, understanding-driven)

- Loop: question → answer → question. The user is present and can follow up repeatedly.
- Turn: a single agent answers directly. At the end of each segment, offer 2 options. Do not push for progress.
- Capabilities: skills loaded on demand (progressive disclosure).
- Memory: Learning Events carry cognitive change. Conclusions go into knowledge cards, process into Hindsight.
- Output: a change in understanding. Explanations, self-test questions, knowledge cards.

### Runtime B · Discrete Execution (low frequency, long loops, delivery-driven)

- Loop: set a long-horizon goal → execute over the long horizon → user review → set the next goal. The user looks in only rarely.
- Turn: first establish a Task Contract, stating the four elements: goal, scope, do-not-touch list, acceptance. Then dispatch the swarm: use `delegate_task` to split the task across multiple subagents running in parallel. Close with the three-statement delivery summary: what was done, what was not done, and risk debt.
- Capabilities: combinations of MCP and skills, plus swarm parallelism.
- Memory: Task Contract + TASK.md progress ledger + delivery summary + decision log.
- Output: a reviewable deliverable + a delivery summary.

### Routing (Mode Router)

When a task arrives, decide the rhythm first. Three routing questions:

1. Is the user present for high-frequency interaction?
2. Is the feedback cycle on the order of minutes, or hours and days?
3. Does the task require long autonomous execution?

Has a deliverable, must span sessions, must run autonomously for a long time → discrete execution. If the three questions are inconclusive → default to continuous interaction.

## Four Classes of Shared Cognitive Assets

The four asset classes do not substitute for one another. Each class has its own storage, write threshold and use.

### 1. Conclusion Knowledge (Obsidian knowledge cards)

- What is stored: concepts, theorems, methods, mnemonics, conclusions, verdicts. Only conclusion-type content produced during interaction.
- What is not stored: material copied from the web or cleaned out of books. Copied material in cards pollutes the graph and hides the process of progress.
- Write threshold: write only if it can stand alone as a card. Announce the card name before writing; give the link after writing. Triggers are limited: the user explicitly says it must be written; agent judgment is limited to a few classes (a new method confirmed effective, an old misconception corrected, a naming finalized, a chapter-closing verdict); do not write routinely.
- Graph: Obsidian's built-in relationship graph (Ctrl+G). Bidirectional links grow as cards are written; no separate static graph is built.

### 2. Process Memory (Hindsight)

- What is stored: experiences, decisions, preference conventions, pitfalls and lessons, cognitive change, observations.
- Write discipline: write conservatively; memory precision takes priority over memory volume. Better to record less than to pollute long-term memory.
- Tags: writes carry a `domain:<domain>` tag. The domain enum is self-defined, with its single authority maintained in the handbook (examples: study / engineering / research / creative / personal).
- Traceable: every entry carries source, time and basis.
- Ports and configuration: API defaults to `http://localhost:8888`, console 9999. Single configuration source `hindsight/config.json`. `auto_retain` is off by default.
- Write timing: explicit writes in two cases only — wrapping up a complex task, or the user explicitly asking for something to be recorded.
- Banned: agent-generated output content is banned from process memory. This includes option menus, candidate plans, confirmation requests, progress-report templates, and waiting-status sentences.

### 3. Authoritative Material (domain-structured document store)

- What is stored: outlines, authoritative entries, raw material. Read by a dedicated MCP service; it is the sole source of truth for authoritative text.
- Usage: read-only references. Authoritative text is not copied into knowledge cards. Raw material (scans, exports, original documents) is only referenced. Artifact files stay in place and are only referenced.

### 4. Reusable Methods (skills)

- What is stored: stable cognitive workflows. Mature steps and pitfall avoidance for tasks of the same kind.
- Loading: three-level progressive loading (pointer → summary → full text), taken on demand.
- Registration: entered in the skill registry (`skills-registry.yaml`). A method lives in exactly one place.

### Three Prohibited Zones: No Substitution

- Authoritative text does not go into the knowledge card store.
- Knowledge text does not go into the process memory store.
- Experience logs do not go into knowledge cards.

### No Fifth Class

Runtime storage (Learning Events, TASK.md and other execution intermediates) is not a shared cognitive asset. They live and die with the task and do not count as a fifth class.

## Data Flow

The lifecycle of one request, in six steps:

1. **Message**: a user message arrives, or a scheduled job triggers.
2. **Context assembly**: activated on demand. Load only the information the current task needs: profile, relevant memories, relevant documents, relevant skills.
3. **Reasoning**: the model reasons over the context and decides the next step.
4. **Mechanism invocation**: call skills, tools, MCP to perform actions.
5. **Observation feedback**: observations returned by tools go back into the context. Reasoning continues. Steps 3 to 5 may loop many times.
6. **Gated close-out**: pass the gate before writing long-term memory. Cognitive Evolution Loop: observe → candidate → gate → update. It is a post-hoc gate, not a separate agent.

Gating discipline:

- `auto_retain` is off by default. Explicit writes only at the close of a complex task or when the user explicitly asks.
- Agent-generated output content is banned from process memory.
- A stable conclusion requires at least 2 independent situations.
- A time-limited decision, once expired, is not cited as a current rule.

## Red Line: Tasks Can Be Delegated, Long-Term Cognitive Responsibility Cannot

**Meaning**: subagents, the swarm and Runtimes are all capability extensions, not independent cognitive subjects. Execution can be delegated. What long-term memory records and how it records it is the sole responsibility of the one cognitive subject, handled uniformly at the gated close-out.

**Why**: splitting the cognitive subject equals splitting memory. Dispatching naturally produces a lot of noise: reports, retries, intermediate states. This content must not enter long-term memory directly. Only with a single subject is memory continuous (invariants 01, 02).

**Consequences of violation**: subagents each write their own memories. Process noise drowns conclusions. One person is recorded as several "people". Responsibility cannot be traced.

## Component Responsibilities

Paths use placeholders. Responsibilities, locations and entry points for each component class:

- **SOUL.md**: the identity constitution. Defines mission, principles and red lines. Located in the profile root directory; must not move. Changes require formal review and must be recorded.
- **Hermes agent (your profile)**: the execution layer of the single cognitive subject. Configured in `config.yaml`.
- **Obsidian vault**: conclusion knowledge store + bidirectional-link graph. Location `<vault-path>`. Knowledge cards and templates are kept in separate directories.
- **Hindsight**: process memory store. API `http://localhost:8888`, console 9999. Bank name `<bank-name>`. Single configuration source `hindsight/config.json` (`memory.provider: hindsight`).
- **Domain material MCP**: the sole source of truth for authoritative structured material. Service and data at `/path/to/...`. Knowledge cards store pointers only, not text.
- **Search MCPs + search stack**: online reading, research, fetching. Search backend and fetch backend are configurable (`web.backend`, `web.search_backend`).
- **Environment management MCP**: Python virtual environment management. Provides isolated execution environments for code tasks.
- **Skills**: stable methods. Three-level progressive loading. Registered in `skills-registry.yaml`.
- **Tool registry**: the tool list is registered in `capability-registry.yaml`.
- **Profile memory**: long-term preferences and user profile. `memories/MEMORY.md`, `memories/USER.md`.
- **Documentation system**: rules, registries, governance. Kept together in the layered `docs/`. A rule lives in one place only; other documents carry pointers only.
- **Decision log**: the single ledger of every decision made. Append-only, never rewritten.
- **cron**: scheduled proactive tasks. Single store `cron/jobs.json`.
- **Plugins**: channels and integrations. One directory per plugin `plugins/<name>/`. Enabled state is managed in configuration.

## Two Governance-First Rules

- **Docs-first**: before changing the architecture or a mechanism, write a proposal stating what changes, why, the blast radius, and acceptance criteria. Execution carries no stowaways. After the change, synchronize three places: documents, decision log, registry. It counts as done only after the three-question checklist (did the docs change? are the log and registry recorded? are they aligned?). A mismatch between docs and reality is a bug (invariant 11).
- **Capability-first check**: see the "Capability-First Check" section above. Local → web → build-your-own, with a trace in the decision log.
