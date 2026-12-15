# Dual-Store Memory Model

English | [中文](zh/03-memory-model.md)

The cognitive partner's memory is split across two stores. The knowledge base handles conclusions. Process memory handles process.
This document covers four things: how to decide which store content goes into; how to write knowledge cards; the write gate for process memory; how to read memory.
Layering note: the discrimination, gating and evolution rules in this document are **mechanisms** (tool-agnostic); Obsidian / Hindsight here are the **current implementations** of the knowledge-layer and memory-layer slots (replaceable). For slot contracts and replacement steps see `docs/00-core-ideas.md` §3.

## 0. Terminology

One meaning throughout; the naming does not change later:

- **Knowledge base**: the Obsidian vault. The single authoritative copy of conclusion knowledge.
- **Knowledge card**: one note in the knowledge base. One conclusion that stands on its own.
- **Process memory**: the Hindsight memory store. Experiences, decisions, observations, cognitive change.
- **Gate**: the filter rule applied before writing. If it hits a banned item, do not write.
- **Learning Event**: the state fact of one learning event. For example, "a certain method was confirmed effective".
- **Domain tag**: the `domain:<value>` tag applied on write. It marks which cognitive domain this memory belongs to.
- **Bidirectional link**: a note-to-note link in the form `[[card name]]`. Obsidian resolves the target by file name.
- **Graph**: Obsidian's built-in relationship graph (Ctrl+G). It grows live with the bidirectional links.

## 1. The One-Sentence Discriminator

**Is this a conclusion or a process? Conclusions go to the knowledge base, process goes to process memory.**

- Conclusion: knowledge that still holds when detached from the day's context. Concepts, theorems, methods, mnemonics, verdicts.
- Process: things that happened. Decisions, preference conventions, pitfalls and lessons, cognitive change, observations.

The test is not length; it is whether the content expires with time.
"Method X holds under condition Y" is a conclusion.
"Today we confirmed method X works well" is a process.

(Analogy) The knowledge base is like a textbook, process memory is like a work log. A new textbook edition rewrites entries; a log only appends. This is an analogy; the two actual mechanisms differ.

Design rationale: the two kinds of content have different lifecycles.

- Conclusions must be concise, searchable and graphable. Conclusions evolve; new conclusions supersede old ones.
- Process must be complete, time-stamped and traceable. Process is append-only, never overwritten.
- Mixing them in one store has two consequences: the graph is polluted by logs; retrieval is diluted by material.

## 2. Division of Labor Between the Two Stores

### 2.1 What the Knowledge Base (Obsidian) Stores

Stores: conclusion-type content produced in interaction with the agent. Concept cards, method cards, mnemonics, system diagrams, verdicts.
Criterion: this is output you have digested yourself.

Does not store: copied material. Material copied from the web or text cleaned out of books does not go into the knowledge base.
Rationale: copied material pollutes the graph. The graph draws only your own knowledge skeleton. Copied material shows no progress in understanding and duplicates knowledge cards.

Two iron rules:

- **Single source for visualization**: the sole owner of the knowledge graph is Obsidian's built-in relationship graph (Ctrl+G). Do not build a separate static graph that presents the same thing. Code-drawn graphics are used only for knowledge summary diagrams and explanatory figures.
- **Single-source rule**: one piece of knowledge exists as one authoritative copy in the whole base. When duplicate copies are found, first verify file by file that the content is identical, register the list, then delete the copies.

### 2.2 What Process Memory (Hindsight) Stores

Stores: what happened. Decisions, preference conventions, pitfalls and lessons, milestones, learning progress, to-dos.
Positioning: stores process plus pointers only. Knowledge text does not go in. Text belongs to the knowledge base; process memory keeps only path pointers.

Hindsight divides memory into five semantic types:

- **World**: facts about the user, other people, objects, the world. What the user says goes here.
- **Experience**: the agent's first-person experiences, actions, observations.
- **Observation**: stable beliefs induced from multiple facts. Generated automatically by Hindsight's consolidation pipeline, with an evidence chain attached. The agent does not write these directly.
- **Mental Model**: pre-written answer documents for recurring questions. Refreshed automatically in the background. Optional. Not configuring it loses nothing; each refresh goes through an LLM loop and has a cost.
- **Entity / Relationship**: entities and relations involved in memories. Used for retrieval. It is not a domain knowledge graph.

Three operations and their semantics:

- `retain()`: write into long-term memory. The only active write operation.
- `recall()`: find specific history, specific facts.
- `reflect()`: synthesize long-term patterns, trends, cognitive change, cross-event analysis.
- Discriminator: use recall for specific historical facts; use reflect for long-term patterns. Do not use reflect to look up specific facts.
- recall and reflect are read-only. Results from reflect must not bypass write discipline to become writes. Writes go through retain only.

Default behavior on the Hermes side: automatic recall each turn (prefetching relevant memories). auto_retain is off, so nothing is written automatically. For the write gate see §5.

### 2.3 Three Prohibited Zones

1. **Authoritative text does not enter knowledge cards.** Authoritative material (outline provisions, standard wording, textbook text) stays in the authoritative material store and is read by dedicated tools. Knowledge cards hold only your own understanding and methods. Link back to the identifier of the authoritative entry.
2. **Knowledge text does not enter process memory.** Theorems, formulas, derivations do not go into Hindsight. Process memory records only state facts such as "when it was learned, which convention was confirmed". Text keeps a path pointer to the knowledge base.
3. **Experience logs do not enter knowledge cards.** What was done on which day, pitfalls and lessons, decisions belong to process memory. Knowledge cards do not copy conversation logs.

Design rationale: one thing, one store; no duplication, no omission. If the same content is stored in two places, one will inevitably go stale. Each asset class has exactly one authoritative location and one write exit.

The full asset division (five kinds):

- **Raw material**: read-only. Not processed, not moved.
- **Authoritative text store**: the single authoritative copy of standard wording. Tools read it directly. Do not rewrite authoritative content yourself.
- **skills**: stable methods. Reusable workflows.
- **Knowledge cards**: conclusion knowledge. Your own digested output.
- **Artifact files**: the raw output of a project workspace. They stay in place and are only referenced.

### 2.4 Boundaries Between Memory and Other Parts of the System

- Store only information with long-term value. Current transient state stays in the session or task files. Do not mechanically sync it into process memory.
- Memory may influence concrete behavior. Memory must not automatically rewrite SOUL's identity, mission or principles.
- Skills define what you can do. Process memory provides what you remember. Neither substitutes for the other.
- External material does not enter process memory. Search results are by default context for the current task. Only when they form new durable cognition are they written under the §5 gate.

## 3. Knowledge Cards: Write Triggers and Hard Thresholds

Do not write cards routinely. Writing a card is an exception.
Rationale: knowledge cards are written for your future self to read. A card store stuffed with scattered conclusions is the same as no card store.

### 3.1 Three Triggers for Card Creation

Write only if one of these is met:

1. **The user explicitly says it must be written.** A conclusion the user names for keeping.
2. **Agent judgment**, limited to four classes only:
   - a new method is confirmed effective;
   - an old misconception is corrected;
   - a mnemonic or naming is finalized;
   - a chapter- or module-closing verdict.
3. **Everything else is not written.** Scattered conclusions in chat stay in the conversation.

### 3.2 Two Hard Thresholds

After a trigger, two more gates must be passed. Miss one and you do not write.

1. **It can stand alone as a card.** Remove that day's conversation and the card is still understandable on its own. It has an object, a condition, a conclusion. Fragments do not make a card.
2. **No copied material.** Copied material and cleaned-up source text do not enter cards. A card holds your own understanding.

### 3.3 Card-Writing Actions

- Announce the card name before writing; give the link after writing. The user always knows what was written and where it landed.
- The card header's frontmatter carries `domain`, `tags`, `source`. `source` marks the pointer to the learning event. For process details, look in process memory.
- Bidirectional links are written as `[[card name]]`. Relations go in the `## 关联` section at the end of the card: `- [[target card name]] (relation phrase)`. The relation phrase states why they are related. If A links to B, B must link back to A.
- Names and mnemonics coined by the user are used verbatim as card names and bidirectional-link targets. Do not rewrite them, do not invent other labels.
- Verify links after adding or renaming: scan the whole base for `[[...]]` and check one by one that the target file exists. Renaming outside Obsidian does not update links automatically.

## 4. Three Card Templates

The three card types each have a fixed structure. Template files live in the vault's template directory (e.g. `模板/`). Obsidian's Templates plugin points at it.

- **Anchor-question type (problem → solution → insight)**: one card per problem. Three sections: problem statement, solution, insight (common errors and the key step). Suited to representative problems.
- **Tool-card type (trigger · hook · key)**: a usage card for one tool. Three sections: trigger (which situation brings it to mind), hook (which feature identifies it), key (how to use it). Suited to methods, routines and mnemonics.
- **Quick-pass type (outline → level N)**: a system card. The outline fits on one screen. Expands level by level down to level N. Suited to chapter closures and system diagrams.

Design rationale: with fixed card types, writing a card does not require inventing a structure each time. Reading follows the type. Node shapes on the graph are consistent, which makes comparison and reuse easier.

## 5. The Write Gate for Process Memory

Without a gate, process memory fills up with noise. Four gates control writes.
General principle: low frequency, low noise; every write is worth a high budget.

### 5.1 Gate One: auto_retain Off by Default

- Set `auto_retain` to `false` in `hindsight/config.json`. This turns off per-turn automatic writes.
- Explicitly call retain in two situations only:
  1. Wrapping up a stretch of complex work. The agent recognizes a stage is complete and records result, decisions, pitfalls, pointers.
  2. The user explicitly asks for something to be recorded.
- Rationale: automatic writing is the main source of noise. Most of a conversation is not worth long-term memory. Low-frequency writes pair with a high budget (`budget: high`, `recall_max_tokens` raised), so every write can pass the gate.

### 5.2 Gate Two: Agent-Generated Process Output Is Banned from Memory

Self-check before calling retain. If any of the following traits is hit, never write:

- option menus ("two choices for the next step: A… B…")
- enumerations of candidate plans ("options 1/2/3 for you to decide")
- confirmation requests ("shall we…?" "please confirm…")
- progress-report templates, boilerplate text of delivery summaries
- waiting-status sentences ("it's running; I'll report when the results come back")

Exception: the user's decision on an option may itself be recorded. The menu itself is never written.
Rationale: these are the agent's work noise, not things that happened. In the memory store they crowd out the real signal at retrieval time.
Supporting pair of gates: the bank's `retain_mission` guidance prompt filters at the source, and the agent's self-check gate acts as a backstop. Write only when both gates pass.

### 5.3 Gate Three: The Four Questions Before Writing

Every explicit retain must pass the four questions:

1. **Should this be written at all?** Is it "what happened, what was decided, what pitfall was hit"? Is it the user's decision or exact words, or the agent's inference? Inferences are not written; wait for confirmation.
2. **Does it hit a banned item?** Option menus, candidate plans, confirmation requests, report templates, waiting sentences, knowledge text, credentials, pleasantries. If hit, do not write.
3. **Is it self-contained?** A fact that is understandable on its own. Object + context + time anchor. The user's exact words are kept in quotation marks. Self-coined names are kept verbatim.
4. **Is anything missing?** A close-out of complex work covers four things: result, decisions and their force, pitfalls (symptom → root cause → fix), pointers (document paths, knowledge card paths, authoritative entry identifiers). Write only declarative sentences about what has already happened. Do not write "I plan to…" or "awaiting your confirmation…".

Recommended form for a task close-out summary:

- Event: one sentence saying what was done.
- Result and decisions: what was decided. Conditions under which it applies or stops applying.
- Pitfalls and lessons: symptom → root cause → fix.
- Pointers: related documents, knowledge cards, code paths.

### 5.4 Gate Four: Stable-Conclusion Test

- **Across time, ≥2 independent situations are required for a stable conclusion.** A single occurrence counts only as an observation.
- How independent situations are judged: different dates + different tasks or topics. Repeated mentions within one session do not count.
- Rationale: a single occurrence may be chance. One failure does not mean "bad at it"; one success does not mean "mastered". Judgments about growth require evidence.
- Cross-domain transfer is allowed, but analogies must be labeled as analogies. Do not disguise a conclusion from one domain as a fact in another.

### 5.5 Time-Limited Decisions: decision_scope

- When a time-limited decision is written, keep its validity period and scope. For example, "do not do this at all during this phase".
- Once expired, it must not be cited as a current rule. Check validity first when retrieval hits it. Expired decisions serve only as historical evidence.

### 5.6 Learning Event

The smallest recording unit of the learning loop. Records three classes:

1. a new method confirmed effective by the user (a mnemonic or routine made permanent);
2. an old misconception corrected (cognitive change);
3. a milestone where a chapter or module is completed.

How to record: retain one state fact, with a domain tag. Knowledge text leaves only a path pointer to the knowledge base.
What not to do: do not push for progress, do not proactively remind about review. The user controls the rhythm.

## 6. Domain Tag System

- Every retain carries a `domain:<value>` tag. The value comes from a fixed enum.
- Enum examples: `study`, `engineering`, `infrastructure`, `research`, `creative`, `personal`. Add or remove values to fit your own cognitive map. Reserved values can be reserved first without being enabled.
- Three uses of domain tags:
  - Retrieval filtering. Recall by domain; no unbounded full-store recall.
  - Observation scope. Hindsight aggregates long-term observations by domain. Cross-domain patterns are labeled cross-domain.
  - Cross-domain entries explicitly state their scope. This prevents a conclusion from one domain being misapplied to another domain.
- The enum must have one authoritative location, written into the governance document. New domains enter the enum first, then are written.
- Do not build a tag system with no consumer. Building tags without wiring retrieval means the mechanism is only half built.
- Tags apply only to new writes. Existing memories are not back-filled. Historical entries keep their historical form.

## 7. Cognitive Evolution Trail

**A wrong understanding kept as history and later corrected is the most valuable data in the system.**

- Cognition is not erasable. Cognitive change is written as an evolution trail: formerly believed A → later found A had a problem → now understands B.
- Do not delete the old and write the new. Old conclusions may be down-weighted, annotated, archived. No physical deletion.
- When a new observation conflicts with an old one, the new observation explicitly marks the supersession relation. No silent deletion.
- Using `PATCH text` to edit memory text is forbidden. It triggers re-embedding and discards derived data. To express a new fact, issue a separate retain.
- Memory text is rewritten into declarative fact sentences by the retain pipeline. The user's exact words are kept at the document layer in `original_text`. Any design for protecting original wording must not rely on the memory text field.
- Design rationale: the evolution trail answers "how did you come to understand this". A system that keeps only final conclusions cannot show progress in understanding, and cannot stop the same wrong understanding from making a comeback.

## 8. Memory Is Not Ground Truth

Memory records what happened. Memory does not adjudicate whether facts are true.

- When citing a memory, state its time.
- A time-limited decision, once expired, serves only as historical evidence.
- Current context takes precedence over historical memory. The user's current explicit statement overrides historical memory.
- Conflicting memories are not modified. Present the conflict faithfully side by side and explain the difference. Do not force a definite conclusion.
- Inferences must be labeled as inferences. Do not disguise inference as memory. Limited evidence is not promoted to a stable conclusion.
- If you cannot find it, say you cannot find it. Do not fabricate.
- Credentials (passwords, API keys, tokens) do not enter memory. Sensitive information retrieved is not proactively propagated.
- Analogies must be labeled as analogies. Do not disguise an analogy as a fact.

Two reading-side habits:

- Focused queries. Carry an object and a time range. Counter-example: "recall everything about the user". Good example: "the architecture decision made earlier for project X".
- Minimal sufficient context. Take only the history needed to supplement the current task. Do not dump unrelated memories.

## 9. Review, Association and Recall Quality

### 9.1 Visual Review and Association

The knowledge base and graph are not just a place to store things; they are **an interface for review and association**:

- **The review entry point is the quick-pass card.** One screen for the outline of the whole system, expanding level by level down to a specific card. Reviewing a chapter takes ten minutes.
- **The association interface is the built-in relationship graph** (Ctrl+G). Bidirectional links are paired back-links; following links is the path of association: from one concept you reach its prerequisites, its parts, its applications.
- **Immediate review**: give the link after writing a card, and look right then at where the card sits and what it connects to.
- **Periodic review**: regularly take stock of big work — verify links, find orphan cards, track loose ends not yet closed. Orphan nodes and broken links make cognitive gaps visible.
- The graph lays "thought I understood it" out in front of you. A lonely node or a broken link makes the gap visible.

### 9.2 Recall Quality Is Double-Edged

The value of a memory module is cashed out in its recall hit rate. Both sides must be managed:

- **Write side, prevent noise**: four gates (§5) + conservative writing. Only if junk stays out can recall avoid being crowded. **The cost of storing one piece of junk by mistake is that it gets in the way of every future retrieval.**
- **Retrieval side, keep hits**: focused queries (with object and time range); filter by domain; minimal sufficient context; use recall for specific history and reflect for long-term patterns.
- Neither side can be skipped. Writing without retrieval = treasure buried and unfindable, the module installed for nothing; retrieval without writing = recalling junk with side effects, more annoying with use. Write discipline sets the ceiling; retrieval posture sets the hit rate.

## 10. Related Documents

- `docs/02-architecture.md`: where the dual store sits in the top-level structure.
- `docs/07-setup.md`: actual configuration of Hindsight and Obsidian.
- `docs/06-governance.md`: rule layering, change traceability.
