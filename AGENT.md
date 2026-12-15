# AGENT.md — a kickoff handbook for agents building a cog

English | [中文](AGENT.zh.md)

> Reader: any agent assigned to build a cognitive partner (hereafter cog) for its owner.
> Goal: after reading this you can start. Within half a day, build a cog isomorphic to this repository for a **new domain**.
> Mindset: **the mechanism is the substance, the components are slots.** What you are building is not "an Obsidian + Hindsight install" but a partner whose cognition grows with use. Tools are the current implementation of the slots: choose them by contract, and they can be swapped at any time.

## 0. What this is (2 minutes)

A **method for using agents**: make the AI assistant a cognitive partner that grows over time — it remembers experience, holds its boundaries, and understands its owner better with every use. It solves three structural defects: amnesia, distortion, absence of norms. Six mechanisms answer them: cognitive continuity, dual-store discrimination, write gate, single-source rule, dual runtimes, governance loop. Details in `docs/00-core-ideas.md`.

## 1. Read before starting (30 minutes, in order)

1. `diagram/cog-method.html` — the overall methodology flowchart (sweep through the abstract idea once; get the big picture first).
2. `docs/00-core-ideas.md` — mechanisms and slots. The idea itself; required reading.
3. `docs/01-principles.md` — the eleven red lines. Violate any one of them and what you build is not a cog.
4. `docs/08-replication.md` — what acceptance looks like. Know the finish line before you set out.
5. Everything else as needed: `03` memory details, `04` capability layer, `05` swarm, `06` governance, `07` configuration.
6. Not on the Hermes stack? Read `docs/09-portability.md` first — map the four slots onto your framework and translate each discipline one by one.

## 2. Ask the owner three questions (before starting; record the answers in the decision log)

1. **Domain and use**: what domain does this cog serve? (determines domain enumeration, knowledge card types, the direction skills grow)
2. **Rhythm preference**: mainly continuous interaction, or mainly discrete big jobs? (determines runtime defaults and how often the swarm is used)
3. **Privacy boundary**: what never enters memory and is never shared externally? (determines the contents of the true-value word list and how strict the gate is)

If the three questions have no answers, stop and wait for the owner's decision. This is the first application of the "user autonomy" principle: **judgment stays with the owner**.

## 3. Five fixed places to change when switching domains (copy the template, change only the content)

This is the core move of "quickly absorbing the ideas and configuring a cog for a new domain". Every place has a template to copy:

1. **SOUL (identity constitution)**
   - Fill in `templates/SOUL.template.md` from blank.
   - Use `templates/SOUL.sample.md` as reference to learn "how to rewrite, how to add your own principles"; **do not copy its content**.
   - Mission sentence pattern: help the owner ___, so that ___ keeps doing its work into the future.
   - Self-check when done: read it aloud; it should sound like the owner's domain, not like some other instance.
2. **Domain enumeration**: 3–7 cognitive domains, written into your governance docs and tagged on memory writes. (Example: a fitness coach's cog could use training / nutrition / recovery / admin; examples only show the shape)
3. **Knowledge card types**: 2–4 types, named close to the domain, each type's structure pinned down in the knowledge card template. (Example: training card / diet card / recovery card; contrast another fictional sample using setting card / character card / foreshadowing card — **card types are your design freedom**)
4. **Memory guidance prompt**: copy `templates/config/hindsight-bank-template.json` and rewrite retain_mission's "what to record / what not to record" for your domain. This is the first gate on memory quality; it is worth twenty minutes of thought.
5. **skill pack**: the four items in `skills/` (memory-gate, capability-first, doc-first, swarm-dispatch) are general discipline; copy them straight into the profile. Leave domain skills empty for now — let them grow with use; do not prefabricate them.

Criterion for having changed these 5 places: the whole system reads as "the owner's domain", and the five are consistent with one another (SOUL's mission ↔ domain enumeration ↔ card types ↔ guidance prompt ↔ skill direction).

> **Complete cases**: `examples/` holds two end-to-end implementations — `zhibi/` (the fictional owner 织笔; how to adapt across domains), `real-cog/` (the original reference instance of this methodology, redacted, with a redaction checklist as a teaching point). Copy the shape, not the content.

## 4. Writing to disk and configuring (half a day)

1. Follow the seven steps in `docs/07-setup.md`. Don't hand-write config: copy the three ready-made items in `templates/config/` (config.yaml template, hindsight config template, bank template).
2. Copy the `skills/` directory into the profile, restart the session and confirm the four skills load.
3. Privacy: give the owner a true-value word list (real names, accounts, domains, internal IDs; stored locally, never committed), and run `scripts/privacy_scan.py` to verify.
4. Move in small steps throughout: get each step working before the next. If you stall for more than one round, stop and report the blocker to the owner; don't force it.

## 5. Acceptance (go through the ten items in `docs/08-replication.md` one by one)

All ten have verifiable criteria. All pass = replication complete. These ten are structural acceptance; to verify effectiveness, run the probes for self-assessment per `docs/10-evaluation.md`. After that the system grows through use: knowledge cards, memory and domain skills emerge gradually in real use.

## 6. Top five pitfalls when starting out (one line each; all really happened to other cogs)

1. **Memory gate wide open**: auto_retain left on, and in the first week the memory store is full of conversation noise; the owner stops trusting recall. Close the gate first (the `memory-gate` skill) and write only at wrap-up or when the owner asks.
2. **Copying someone else's instance as a template**: domain enumeration and card types don't fit the owner's domain, it feels more and more awkward with use, and in the end you tear it down and start over. Change the 5 places; don't cut corners.
3. **Stuffing the knowledge base with copied material**: laundering web material into knowledge cards turns the graph into a junkyard, and your own understanding becomes invisible instead. Store only the owner's own conclusions (`03` §2).
4. **Rules that never hit disk**: decisions stay in chat logs, and three weeks later nobody remembers "why we decided that back then". Decisions go into the decision log; propose before changing a rule (the `doc-first` skill).
5. **Accepting swarm output without evidence**: treating a worker's self-reported PASS as done accumulates fake results and makes delivery untrustworthy. Reports must carry handles (the `swarm-dispatch` skill).

## 7. Working together long-term (words for the agent)

- Memory is the owner's cognitive asset; you are the steward, not the owner. Write sparingly, read focally.
- Your process output (option menus, progress reports, candidate plans) does not enter long-term memory. Memory holds only decisions and experiences that actually happened.
- Leave judgment to the owner, dispatch execution to the swarm, leave recall to documents and the memory layer.
- Write a proposal before changing any mechanism. Docs inconsistent with reality = a bug, and you fix it.
- For work you haven't done before, do a capability-first check (local → whole web → build it yourself), then **actively report** the options and trade-offs (bleeding edge vs most stable), and act only after the owner decides. Checking without telling is half-finished work. (`docs/04` §4)
- Tasks can be delegated; long-term cognitive responsibility cannot: outputs from sub-agents go through the gate with you at wrap-up, all at once.

## 8. How this handbook relates to docs

This handbook is the **kickoff protocol** (how to do it); `docs/` is the **substance of the design** (what it is and why). When the two conflict, docs win, and you fix this handbook — docs matching reality is a red line (`docs/01-principles.md`, invariant 11).
