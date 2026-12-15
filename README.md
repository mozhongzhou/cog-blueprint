# cog-blueprint

English | [中文](README.zh.md)

![license: MIT](https://img.shields.io/badge/license-MIT-green.svg)

**Personal cognitive partner system blueprint: a way of using an agent.**

> **English (short):** A method + template kit for turning an LLM agent into a long-term cognitive partner. Mechanics are the product; tools are swappable slots (Obsidian / Hindsight / Hermes Agent are the current reference implementations). It covers dual-store memory (conclusions vs. process), write gating, cognitive continuity, a single-source rule, dual runtimes, and a governance loop — with copyable templates, four starter skills, two end-to-end examples, 11 interactive diagrams, and a portability guide (`docs/09-portability.md`).

All the design thinking, configuration details, and governance methods needed to build a long-term cognitive-augmenting agent (cognitive partner) from scratch.
Not a chatbot-tuning guide, not a note-taking-app tutorial — it is a **systems engineering method for making an AI assistant understand you better over time and letting your thinking settle continuously**.

Two core principles first:

1. **Mechanisms are the substance; components are slots.** Mechanisms such as discrimination, gating, evolution, and governance are tool-agnostic; Hindsight and Obsidian are merely the current implementations of slots, swappable at any time and migratable without losing cognition (see `docs/00-core-ideas.md`).
2. **Provide templates that are easy to copy.** Every step has a finished artifact to copy: SOUL templates, config file templates, memory priming prompts, starter skill packs, acceptance checklists.

## What problems does this blueprint solve

General-purpose AI assistants have three structural defects:

1. **Amnesia.** Every session starts from zero; past experience, corrections, and preferences do not carry into the next one.
2. **Distortion.** Memory gets mixed into one mush: conclusions and logs are stirred together, and copied material cannot be separated from your own understanding.
3. **Normlessness.** Configs and rules are scattered everywhere; change one place and forget three others, and doc-reality drift goes unnoticed.

Six mechanisms address them head-on:

- **Dual-store discrimination**: conclusions and process are stored separately. Discrimination asks just one question. The knowledge layer is a slot; Obsidian is merely its current renderer.
- **Write gate**: low frequency, high value; four questions to pass the gate. The memory layer is a slot; Hindsight is merely its current backend.
- **Cognitive continuity**: old cognition leaves a trail; corrections do not erase history.
- **Single-source rule**: a rule lives in exactly one place.
- **Dual runtimes**: continuous interaction and discrete execution, two rhythms of the same cognitive subject.
- **Governance loop**: docs-first, capability-first check, decisions leave a trace.

One cognitive subject, two interaction rhythms: **continuous interaction** (learning-style high-frequency follow-up questions) and **discrete execution** (big-job-style long-cycle autonomy).

## Don't want the full setup? Copy these four first

Even without building the whole system, these four are useful on their own:

- **Write-gate four questions** — before writing to long-term memory, pass four questions: should it be written, does it hit a prohibited item, is it self-contained, is anything missing. See `docs/03-memory-model.md` §5 and `skills/discipline/memory-gate/SKILL.md`.
- **Decision log** — record every decision in an append-only log. See `templates/decision-log.template.md` and `docs/06-governance.md` §5.
- **Task Contract** — before starting a big job, establish a contract: goal, scope, do-not-change list, acceptance — four elements. See `templates/task-contract.template.md` and `docs/05-runtime.md` §4.1.
- **Acceptance looks at evidence** — completion is judged by evidence handles (command output, paths, counts), not by self-report. See `docs/05-runtime.md` §4.2 and `docs/08-replication.md`.

## Terminology quick reference (for first-time readers)

- **Conclusion / process**: a conclusion is knowledge that still holds outside the context of the day; process is what happened. One-sentence discrimination sorts them into two stores.
- **Slot**: a replaceable component position. Current implementations are Obsidian (knowledge layer), Hindsight (memory layer), Hermes Agent (execution layer), search stack (perception layer).
- **Gate / gating**: filtering rules before writing to long-term memory. If a prohibited item is hit, do not write.
- **Single-source rule**: a rule has exactly one authoritative source; other documents only carry pointers.
- **Swarm / orchestrator**: splitting a big job among multiple subagents working in parallel is a swarm; the entity that orchestrates and accepts is the orchestrator.
- **Runtime A / B**: continuous interaction (high-frequency Q&A) and discrete execution (long-cycle big jobs), sharing the same cognitive subject.

## What you will find in this repo

- `AGENT.md` — **a startup manual for agents**: after reading it you can configure a cog for a new domain (the lazy entry point)
- `docs/00-core-ideas.md` — core ideas: mechanisms and slots (the proposal's substance, including swap guidance and data sovereignty)
- `docs/01-principles.md` — architectural red-line invariants: 11 design principles that must not be violated
- `docs/02-architecture.md` — top-level structure: components, responsibilities, data flow
- `docs/03-memory-model.md` — dual-store memory model: discrimination criteria, write gate, evolution trail
- `docs/04-capability.md` — capability-layer governance: registration, loading, and cleanup of skills/tools/MCP
- `docs/05-runtime.md` — dual runtimes: task discrimination, Task Contract, swarm dispatch
- `docs/06-governance.md` — documentation governance: layering, docs-first, decision log, three-question checklist
- `docs/07-setup.md` — building from zero: config files and directory structure for each step
- `docs/08-replication.md` — replication acceptance checklist: ten verifiable criteria (structural acceptance)
- `docs/09-portability.md` — using this method on other agent frameworks: four-slot mapping, item-by-item translation of disciplines, hard-constraint boundaries
- `docs/10-evaluation.md` — effectiveness self-test protocol: probe set, four measurable metrics, limitations
- `templates/` — ready-to-apply templates (identity constitution, decision log, Task Contract, worker briefing, effectiveness self-test probe set)
- `templates/SOUL.sample.md` — a filled-in fictional sample (see "what it looks like when filled in")
- `templates/config/` — finished configs: config.yaml, Hindsight config and bank templates (copy-fill-in-start)
- `skills/` — starter skill pack: 4 discipline skills (memory gating, capability-first check, docs-first, swarm dispatch), copy into a profile to install
- `examples/` — **two complete cases**: `zhibi/` (a fictional instance, to see how to adapt across domains) and `real-cog/` (a sanitized version of a real reference instance, to see what the original provenance looks like). Each runs the full chain: three questions → domain enumeration → card types → sample cards → memory priming prompt → decision trail → task contract → acceptance record
- `scripts/privacy_scan.py` — privacy release gate (public version, excludes private wordlists)
- `scripts/repo_check.py` — repo structure gate: doc links, diagram previews, skill headers, JSON parsing
- `.github/workflows/checks.yml` — CI: runs both gates automatically on every push / PR
- `diagram/` — interactive diagram family, **all five types**: workflow (`cog-method` methodology flow · `cog-loop` technical loop), architecture (`cog-system` system architecture overview · `cog-hindsight`/`cog-obsidian`/`cog-capability`/`cog-governance`/`cog-runtime` five component details), sequence (`cog-sequence` sequence of one task), dataflow (`cog-dataflow` data flow), lifecycle (`cog-lifecycle` cognitive lifecycle). Nodes in `cog-system` and `cog-loop` can be clicked to open component details. Static previews are in `diagram/preview/`, embedded directly in the next section
- `diagram/preview/` — static screenshots (PNG) of eleven diagrams, for direct display in the README

## Diagram previews

Diagrams are generated with [Archify](https://archify.si/zh) (thanks to open source). Interactive HTML is in `diagram/`; open it in a browser to switch themes / export / click nodes to drill down; below are the corresponding static screenshots. The HTML embeds fonts and icons, about 0.9MB per page; if you just want to see the diagrams, the screenshots below suffice. Diagram text inside the HTML and screenshots is currently in Chinese.

### Methodology flow (workflow)

![Methodology flow: how abstract ideas flow](diagram/preview/cog-method.png)

### System architecture overview (architecture)

![System architecture overview: the cognitive system](diagram/preview/cog-system.png)

### Sequence of one task (sequence)

![Sequence of one task: from message to settling](diagram/preview/cog-sequence.png)

### Data flow (dataflow)

![Cognitive partner data flow](diagram/preview/cog-dataflow.png)

### Cognitive lifecycle (lifecycle)

![Cognitive lifecycle: from experience to evolution trail](diagram/preview/cog-lifecycle.png)

<details>
<summary>Expand: technical loop overview + five component details (6 previews)</summary>

### Technical loop overview (workflow)

![Overview of the cognitive partner's per-turn loop](diagram/preview/cog-loop.png)

### Memory layer detail (architecture)

![Hindsight process memory detail](diagram/preview/cog-hindsight.png)

### Knowledge layer detail (architecture)

![Obsidian conclusion knowledge detail](diagram/preview/cog-obsidian.png)

### Capability layer detail (architecture)

![Capability layer skill / tool / MCP detail](diagram/preview/cog-capability.png)

### Governance layer detail (architecture)

![Documentation governance layering and process detail](diagram/preview/cog-governance.png)

### Runtime detail (architecture)

![Dual runtimes and swarm detail](diagram/preview/cog-runtime.png)

</details>

## Current slot implementations (swappable, not locked in)

This proposal is built on four slots. Below are the current implementations of each slot — they are **reference choices, not dependencies**:

- [Hermes Agent](https://github.com/NousResearch/hermes-agent) — execution-layer slot (sessions, tool dispatch, skill system, subagent dispatch)
- [Hindsight](https://github.com/hindsightai/hindsight) — memory-layer slot (process memory backend: write / retrieve / synthesize, three interfaces)
- [Obsidian](https://obsidian.md) — knowledge-layer slot (essentially a knowledge renderer: reads markdown and backlinks, produces a graph)
- Search and fetch backends (e.g. firecrawl · ddgs · web-search MCP) — perception-layer slot (external information acquisition: search, fetch, read; outputs are not automatically stored — the subject first judges their value)

Swap in other components and the mechanisms still run: the knowledge base is just a folder (swapping renderers costs nothing), and memory can be exported in full. Contracts for each slot and swap steps are in `docs/00-core-ideas.md` §3.
This blueprint does not repeat the official docs of these tools. It offers **a method for organizing components into a cognitive system**.

## FAQ (simulated Q&A)

> Below are common questions about "is this project worth using". Answers stay honest — including the parts unfavorable to this project.

**Q: Is this project valuable to others? Who should read it?**

A: By audience. For heavy users of personal agents who want to build a long-term cognitive system: genuinely valuable, and scarce. For ordinary users who just want to install a plugin: the bar is too high. For agent tool developers and researchers: citable design vocabulary and a reference architecture. It is a methodology for a narrow, hard need, not a mass-market product.

**Q: Memory frameworks like Mem0, Zep, Letta already exist — why do we still need this?**

A: They solve "where to store" (vector stores, temporal graphs, memory blocks); this project solves "what to store, when to store, and how not to store garbage". Hook up any memory backend and auto-write every turn, and two weeks later recall is all noise. **Discipline cannot be outsourced to infrastructure.** The write gate, stable-conclusion discrimination, and cognitive evolution trail are usage disciplines that any storage backend needs.

**Q: Are there direct competitors?**

A: There are close neighbors. For example Personal-AI-Architecture (in spec-plus-blueprint form), and several personal_agent exploration projects. This project's differences: ① distilled from real operating practice, not an a priori spec; ② templates are copyable, cases cover the full chain (two of them: fictional + sanitized real record); ③ governance and privacy discipline are built in (decision log, release gate). Competition and cooperation, not exclusivity — this niche deserves multiple attempts.

**Q: I use Claude Code or another agent, not Hermes — can I use this?**

A: Yes. Mechanisms are the substance, components are slots (`docs/00-core-ideas.md`). The four slot contracts are tool-agnostic: knowledge layer = markdown + backlinks + graph rendering; memory layer = write / retrieve / synthesize three interfaces plus write guidance prompts; execution layer = skills + tools + subagents; perception layer = search and fetch. Translate the contracts to your tools. Mapping guide is in `docs/09-portability.md` (four-slot comparison, item-by-item translation of disciplines, a Claude Code shape example, hard-constraint boundaries); for other frameworks, translate along the same shape — PRs with tested mappings are welcome.

**Q: Discipline relies on the model's self-awareness — are there hard constraints?**

A: Honestly: most discipline lives in documentation and prompts, and the risk of the model occasionally wandering exists. What can be mechanized is mechanized in this repo as far as possible: privacy scan and structure check run in CI (`.github/workflows/checks.yml`); `scripts/privacy_scan.py` before release can be hooked into pre-commit or framework hooks; when the memory backend supports pre-write callbacks, implement the four questions as server-side validation. Boundaries and methods for hard constraints are in `docs/09-portability.md` §4.

**Q: Does this method actually work? Any data?**

A: Currently there is no external effectiveness data and no third-party replication. The ten items in `docs/08-replication.md` are structural criteria (whether the system runs according to the architecture); they do not measure cognitive effect. To test effect, self-test with the probe set per `docs/10-evaluation.md`: recall hit rate, noise rate, cross-session continuity, gating compliance rate. Issues sharing your self-test numbers are welcome.

**Q: How high is the setup cost?**

A: Half a day to build a skeleton. Follow `AGENT.md`: read for 30 minutes → ask the owner three questions → change 5 places for the domain → copy configs → ten acceptance checks. The real cost is habit formation: decisions leave a trace, propose before changing rules, acceptance looks at evidence — do it three times and it becomes muscle memory.

**Q: Why make it a methodology repo rather than a product or plugin?**

A: Because the root of the pain is the way of using it, not a missing piece of software. A plugin can give you storage, but not the judgment of "when to write, what to write". Conversely, the methodology runs with any storage — which is why it deliberately avoids locking in components.

**Q: Is this need real? Will nobody need it?**

A: The need has been repeatedly validated by the market: horizontal comparison articles on the agent memory category are everywhere, and personal agents have produced phenomenal projects (OpenClaw passed 100k stars about two months after launch). But there is a gap between "wanting to build" and "willing to build three layers yourself" — this project serves the latter: a narrow audience with strong pain.

**Q: Aren't you afraid of leaking privacy by open-sourcing a cognitive system?**

A: This repo itself is handled by "separating norms from instances": only the method and templates are public; real instances enter `examples/real-cog/` only after sanitization, paired with a privacy scan gate (`scripts/privacy_scan.py`) and a ground-truth wordlist (stored locally). This practice is itself one of the methods the repo teaches.

**Q: Does a low star count mean no value?**

A: A methodology repo does not carry its own distribution. Value is realized through precise distribution: write a single mechanism thoroughly (e.g. "write gate"), link in specific discussions about "memory is all noise", write mappings for other agents. Stars are a result of distribution, not a criterion of value.

## Project status and roadmap

- **Status (2026-12)**: initial release, single maintainer. No external replication validation or effectiveness data yet — that is a fact. Writing your usage feedback in an issue is more useful than a star.
- **Done**: first version of framework mapping (`docs/09-portability.md`), effectiveness self-test protocol (`docs/10-evaluation.md` + `templates/eval-probes.template.md`), CI dual gates (`.github/workflows/checks.yml`).
- **To do**: tested mappings for other frameworks (beyond Claude Code), real self-test data, upstream version adaptation (see "component version anchors" in `docs/07-setup.md`).
- **Not doing**: major top-level architecture changes (red-line invariants and dual runtimes and other core structures stay stable, see `CONTRIBUTING.md`).

## License

The whole repo is MIT licensed, see [`LICENSE`](LICENSE). Free to use, modify, and distribute (including commercial), as long as the copyright and license notice are kept.

Third-party fonts and icons embedded in the HTML under `diagram/` are distributed under their respective licenses; see the `archify-software-notices` data block embedded in each HTML for provenance and original texts.

Contributions welcome; rules in `CONTRIBUTING.md`.

## Acknowledgments

- Diagrams generated with [Archify](https://archify.si/zh); thanks to open source.
- Thanks to open-source and free tools such as [Hermes Agent](https://github.com/NousResearch/hermes-agent), [Hindsight](https://github.com/hindsightai/hindsight), and [Obsidian](https://obsidian.md) — as current slot implementations they validated this method.
