# 01 · Architecture Red-Line Invariants

English | [中文](zh/01-principles.md)

> Audience: individual users who want to build a long-term cognitive system for their own AI agent.
> Role: these eleven are the constitutional layer of the whole system. Implementations may change; the invariants may not be violated.
> Companion: for structure and components see [02-architecture.md](02-architecture.md).

## Where These Invariants Come From

- These eleven come from accumulated practice, not from a priori design. They are not a perfect architecture diagram drawn on some day, but baseline rules distilled after repeatedly hitting pitfalls in long-term real operation.
- Behind each one is a concrete bad smell: knowledge copied into two copies that then disagree, documentation drift after which nobody knows the truth, a single performance taken as a stable conclusion.
- The entries were finalized in two batches. The first ten converged into written form gradually through use. The eleventh (doc-reality alignment) was added later, because documentation drift later became the biggest real hazard.
- The promotion path is fixed: lesson → convention → invariant. When the same lesson appears a second time, write it down as a convention; if the convention is still violated, promote it to an invariant.
- How to use: when building your own system, treat these eleven as an acceptance checklist. Each entry gives four parts: name, meaning, why, consequence of violation.
- Amendment discipline: changing an invariant is changing the constitution. First write a proposal stating what changes, why, the impact surface, and the acceptance criteria. Once reviewed and approved, record it on file. Do not change them casually.
- Note on rewriting: this document is distilled from the internal design documents of a system in use. Instance data (paths, counts, proper names) has all been replaced with placeholders or omitted. Mechanisms and design rationale are preserved.

## The Eleven Invariants

### 01 Cognitive Continuity

**Meaning**: the user's long-term cognitive experience must be continuous, unbroken across domains, across sessions, and across models.

**Why**: all the value of a cognitive partner comes from accumulation. What the user learned today, the pitfalls they hit, the decisions they made — all of it must still be callable tomorrow. Changing sessions, models, or tools only changes the carrier. Cognition itself should not reset. Old cognition may be updated, but the evolution trail must be kept: old cognition + new cognition = cognitive evolution trail, not old cognition → delete → new cognition.

**Consequence of violation**: every session starts from zero. The user has to explain the background again. The system's advice is disconnected from the user's past experience. Long-term use produces no compounding; the user leaves.

### 02 Dual Runtime, Same Cognitive Subject

**Meaning**: continuous interaction and discrete execution use two sets of runtime mechanisms, but share the same cognitive subject and the same long-term memory.

**Why**: the mechanistic differences between the two rhythms are real. Feedback cycles, autonomy duration, and output forms differ, so the mechanisms must differ. But the cognition is one and the same. Split it into two subjects and you get two memories that do not know each other. A runtime is only a context-assembly strategy and an execution rhythm, not two cognitive subjects.

**Consequence of violation**: experience accumulated on the learning side cannot be used on the work side. The two sides' understanding of the user diverges. Maintaining two memories doubles the cost and contaminates both.

### 03 Unified Knowledge

**Meaning**: the same knowledge entity has only one authoritative storage location; it is not copied per agent; one rule lives in only one place.

**Why**: copying means drift. Two copies, once maintained separately, will disagree. Only a unique authoritative location makes it possible to know which copy to trust and which to change. Other documents write only pointers, not copies of the body.

**Consequence of violation**: when two copies conflict there is no way to adjudicate. Missing one place in an update produces a stale copy. Retrieval results mix old and new versions.

### 04 Unique Domain Ownership

**Meaning**: each type of asset has a single primary storage location, maintenance responsibility, and write exit.

**Why**: different assets have different read/write patterns. Conclusions favor reorganization, process favors appending, authoritative material is read-only, methods are reused. Mixing them contaminates each other. With clear boundaries, you know where to write when writing and where to look when retrieving.

**Consequence of violation**: assets land in the wrong store. Copied material gets mixed into the conclusion store, and the graph is polluted. Many write exits overwrite each other and responsibility becomes unclear.

### 05 Selective Activation

**Meaning**: knowledge may expand without limit, but the information entering the context must be finite and relevant, loaded with only what the current task truly needs.

**Why**: the context window is finite, and attention is diluted by irrelevant information. Knowledge exists in full in the store; it is fetched on demand when entering the context. The same goes for skills: loaded on demand (progressive disclosure), not spread out all at once.

**Consequence of violation**: the context is flooded with irrelevant knowledge and answer quality drops. Token costs run out of control. The system seems to know a lot but answers inaccurately.

### 06 Label Analogies

**Meaning**: evidence-backed cross-domain transfer of experience is allowed, but an analogy must be labeled as an analogy and must not be disguised as fact.

**Why**: cross-domain transfer is an important source of learning, and a grounded analogy can speed up understanding. But an analogy is a heuristic, not evidence. Label it, and the user can judge the boundary of the transfer for themselves. Verification and inference must be kept separate.

**Consequence of violation**: the user cites an analogy as fact. Errors spread as knowledge and harden into the knowledge base. Trust collapses.

### 07 Evidence-Driven Evolution

**Meaning**: judgments about growth, knowledge relationships, and method updates must be evidence-based; a single performance does not constitute a stable conclusion.

**Why**: a single performance is noisy. Only when a lesson has appeared in at least two independent situations does it count as a stable conclusion. Memory stores what the system believes is worth keeping long-term, not absolutely correct world knowledge. An incorrect cognition can be recorded and later corrected; that evolution trail is itself valuable data. Decisions with a time limit are not cited as current rules once they expire.

**Consequence of violation**: the system labels the user based on one performance. Methodology is pulled off course by an accidental success or failure. The memory store becomes a store of biases.

### 08 Human Agency

**Meaning**: help the user grow and create, but do not define the growth direction for them; a judgment is a hypothesis, not a label.

**Why**: a cognitive partner is a tool and a partner, not a decision-maker. It may proactively identify cognitive gaps, propose expansion, and guide thinking. It may not decide for the user, force adoption of a suggestion, or change an important state without the user's confirmation. The user's explicit statement takes precedence over historical memory. Action tiers: search, reading, analysis, drafts, and local tests may be executed autonomously; modifying project files is limited to the workspace and requires a change summary; publishing, making public, deleting important data, and large expenditures require explicit user authorization.

**Consequence of violation**: the system oversteps and the user loses the sense of control. Responsibility for wrong decisions becomes murky. The user stops trusting the system's suggestions.

### 09 Progressive Capability

**Meaning**: specialized capability may be extended step by step and need not arrive all at once; the basis for splitting comes from real bottlenecks, not from a diagram drawn in advance.

**Why**: specialized modules split in advance mostly go unused. Only when a real bottleneck appears do you know where to split. Do not add infrastructure for architectural completeness; do not split agents because of the number of skills. Complexity must follow value.

**Consequence of violation**: a pile of subsystems nobody uses gets built. Complexity grows ahead of value. Maintenance cost drags down the main body.

### 10 Verifiable Execution

**Meaning**: a work task must have clear goals, deliverables, and acceptance criteria; "submitted" does not equal "done".

**Why**: in discrete execution the user reviews only after a long interval. Without acceptance criteria, the user cannot judge completion. Before starting, establish a Task Contract with four elements: goal, scope, do-not-touch list, acceptance. At the end, give a delivery summary with three declarations: what was done, what was not done, risks and debts.

**Consequence of violation**: deliverables do not match expectations. Rework. The user no longer dares to hand off long-cycle tasks.

### 11 Doc-Reality Alignment

**Meaning**: write the doc before changing a mechanism (docs first); after the change, the doc, the decision log, and the registry must be synchronized in all three places and pass the three-question checklist before the change counts as complete. A mismatch between doc and reality is a bug.

**Why**: the system is understood by future sessions and maintainers through its docs. Once docs drift, nobody knows which one is true. Docs first forces you to think it through before acting. Three-question checklist: was the doc changed? were the log and registry recorded? are they aligned?

**Consequence of violation**: docs become lies. Later sessions act on outdated docs and the error hardens. When troubleshooting, you cannot tell whether it is designed that way or the implementation has drifted.
