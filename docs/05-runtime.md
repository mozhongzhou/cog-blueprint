# Dual Runtime

English | [中文](zh/05-runtime.md)

One cognitive subject, two execution rhythms. This document covers three things: how to classify, how Runtime A works, how Runtime B works.

Related documents:
- The Dual Runtime principle in `01-principles.md`: the two rhythms share the same cognitive subject.
- The Verifiable Execution principle in `01-principles.md`: "submitted" does not equal "done".
- `04-capability.md`: capability-first check and progressive loading; both runtimes use them.
- `03-memory-model.md`: the division of storage between conclusion and process.

---

## 1. Why two runtimes

Tasks fall into two rhythms.

- One is a high-frequency short loop: the user is present, question by question, minute-level feedback.
- One is a low-frequency long loop: the user is away, long autonomous execution, acceptance only at delivery.

Serving both kinds of tasks with one set of mechanisms pleases neither. High-frequency tasks are slowed by long processes. Long tasks are interrupted by mid-way questions. So there are two runtimes.

Red line: the two runtimes share one cognitive subject. Runtime is a context assembly strategy and an execution rhythm, not two agents. Tasks can be delegated; long-term cognitive responsibility cannot be delegated.

---

## 2. Three classification questions

Classify a task before taking it on. Ask three questions in order:

1. Is the user present, interacting at high frequency?
2. Is the feedback cycle minute-level, or hour/day-level?
3. Does the task need long autonomous execution?

Classification looks at task structure, not message volume. If it can be split into independent subtasks run in parallel, it is Runtime B.

**Difficulty criterion**: work that is **complex and needs long thought** — multi-step reasoning, multi-round iteration, output that must be reviewed — is prepared for discrete execution; work that is **many short exchanges** goes to continuous interaction. Complex and splittable → split into shards into a swarm in parallel; complex and indivisible single-body work → single-thread long thought, also following discrete execution with a contract and acceptance.

When unsure → default to Runtime A. Reason: an error in Runtime A can be corrected in the next sentence. An error in Runtime B surfaces only at delivery. Default to the one that exposes errors faster.

State the classification in one sentence when starting work. A misclassification can be changed mid-way, but the reason for the change must be stated.

---

## 3. Runtime A: continuous interaction

Typical tasks: explanation, Q&A, small fixes, discussion.

Loop: high-frequency short loop, question by question.

### 3.1 Rules of practice

1. Open by restoring the scene. Get into state within 30 seconds: load the relevant skills, read recent entries of the decision log, use auto-injected memory.
2. For explanation tasks, methodology first. Give the method first, then the example. Break it down and explain in detail, give the basis step by step. No skipping steps. Attach self-test questions at the end.
3. At the end of each segment, give 2 options for the user to pick the next module. The user sets the pace. Do not push progress.
4. Place new knowledge on the architecture diagram first, then expand. Explaining a mechanism always comes with a diagram.
5. Small fixes are done directly, with immediate feedback, no formal project.

### 3.2 Why 2 options at the end of each segment

- The user keeps decision power. The agent does not preset the learning or work direction.
- The options must be genuine forks, not pleasantries. The two options lead to different next modules.
- This is how the Human Agency principle lands: help growth, do not define the growth direction for the user.

---

## 4. Runtime B: discrete execution

Typical tasks: batch processing, building projects, multiple requirements in parallel.

Loop: user proposes a big goal → agent executes over a long period → user reviews → proposes the next goal. No questions mid-way; one acceptance at delivery.

Execution chain: Task Contract → swarm dispatch → three-statement delivery summary.

### 4.1 Task Contract (a contract before starting)

Four elements, none optional:

1. Goal: one sentence that can be accepted. What counts as done must be judgeable.
2. Scope: what to do, **what not to do**. "What not to do" must be written explicitly. An unclear boundary will be stepped on by workers.
3. Do-not-touch list: files and data that must not be touched. Typical: frozen documents, archives of the user's own words, authoritative knowledge sources, read-only material.
4. Deliverables list + acceptance criteria. Acceptance criteria must be executable (commands, sampling rules, item-by-item comparison).

One addition: parallel splitting. Subtasks run in parallel only if they are independent; if there is a dependency, run serially.

### 4.2 Swarm protocol 1.0

Swarm = using `delegate_task` to dispatch multiple workers to work in parallel. The orchestrator plans and accepts. Workers are subagents. Workers cannot see each other.

The following is the full operational specification. Before starting work, write the A three statements into the Task Contract or the task book (TASK.md).

#### A. Three statements before starting

1. Done predicate: one sentence stating what counts as done, plus the deliverables list.
2. Shape statement: shard / race / hybrid. A race must declare its selection rule before dispatch:
   - first pass: whoever passes first wins.
   - rank all: run all, then rank.
   - best-of: take the best.
   - Picking the winner after the fact is forbidden. Picking a post-hoc winner = the race loses meaning and the result is not reproducible.
3. Explicit dependency table: tag each task with `depends_on`, derive the wave table. Each task in TASK.md carries three fields `status` / `log` / `files`, filled in by the worker. This is the progress ledger. The orchestrator does not poll and wait on predecessors; it reads the ledger.

TASK.md task entry format:

```markdown
### T<N>: <name>
- depends_on: [<task ID list>]
- status: Not Completed | Completed | Blocked
- log: <worker fills in: what was done, what was hit>
- files: <worker fills in: which files were touched / what was produced>
```

Wave table format:

```markdown
| Wave | Tasks | Can Start When |
|------|-------|----------------|
| 1 | T1, T2 | immediately |
| 2 | T3, T4 | Wave 1 all closed |
| 3 | T5 | T3, T4 all closed |
```

#### B. Plan review gate

Before a big job's Task Contract is finalized, dispatch one review worker to check four things only: missing dependencies, wrong order, missed boundaries, missing verification. Open the wave only after it passes.

hold-out discipline as before: in gold-standard tasks, the holder does not show the answer to the review worker. The review worker does not look at the answers either.

#### C. Dispatch discipline

1. Fill a whole wave in one message.
2. Give every worker full context. Subagents cannot see each other. The brief must be independently self-sufficient: paths, constraints, output schema all written into the brief.
3. Canonical paths + new file names named in advance. A worker touching a path outside the list: stop and report first. Self-invented file name variants are forbidden.
4. Shared touched files are explicitly marked with ownership, or assigned to the same worker. Decide resource ownership first to prevent stepping on each other.
5. When git is involved: workers stage only their own files, commit only, never push.
6. A worker brief must contain: goal / precise slice / acceptance / verification method / report format.

Dispatch mechanism (Hermes usage): `delegate_task` is a directly-listed tool. Wrapping it into the `calls` array of `tool_call` rejects the whole round with "is a directly-listed tool, not a deferred one". Following that error, call it directly by tool name `delegate_task`. `tool_call` is for deferred tools only.

Worker brief template (copy per worker; field names are part of the report contract):

```text
【Task】T<N>: <name>
【Shape】shard | race arm <A/B/...> | hybrid (race selection rule: <first pass | rank all | best-of>, declared in advance)
【Goal】<one-sentence done predicate: what counts as done>
【Slice】<items x–y | file list | race prompt (all N arms on the same prompt)>
【Acceptance】<acceptance criteria>
【Verification method】<exact command / sampling rule / method name; for measurement, name the sample size, what one sample is, and the order>
【Handle requirement】the result must echo back: <SHA xxxx | path ... | count ... | method ...>
【Path discipline】allowed to write: <canonical path list + reserved new file names>; outside the list stop and report first; self-invented file name variants forbidden
【Shared resources】<none | file X (owned by T3)> — un-named shared resources must not be touched
【git discipline】stage only this task's files; commit only, never push (delete this line for non-git tasks)
【Report format】only one of the three states + evidence + a full list of all issues
【Output backfill】TASK.md entry for this task: status / log / files filled in by you
```

A copyable version is in `templates/`.

#### D. Report vocabulary and evidence contract

A worker may report only one of three states:

- **PASS**: the done predicate is met. Attach evidence handles.
- **ISSUES**: provable problems found. List all provable problems, not just the first. Attach evidence to each. Fix what can be fixed; mark what cannot.
- **BLOCKED**: cannot go on. State the blocker, what was tried, and what is needed to continue. Forcing a PASS is forbidden.

Evidence contract:

- Evidence handle = SHA / path / count / method. Must echo the measure named in the brief.
- Missing handle → send back and redispatch once, asking for completion.
- Still missing the second time → record a gap. A gap is not a pass. Gaps enter conservation reconciliation and are booked explicitly.
- Do not accept workers' long raw output; accept only summaries.
- Worker drops out: the orchestrator continues with N-1, and the summary records the absentee.

Why handles are mandatory: a worker's self-reported result cannot prove itself. Handles let the orchestrator re-check. A PASS without a handle equals no verification.

Conservation reconciliation: balance the total, the completed count, and the gap count. Differences must be booked explicitly; they must not be quietly erased.

#### E. Wave gate and failure handling

1. Release the next wave only after every member of the current wave is PASS / ISSUES disposed.
2. Failure retry cap: 2 times, exponential backoff.
3. A second failure escalates to the user.
4. Judge death when the transcript shows no progress: check the task transcript (`task-N.log`) → reclaim the task and redispatch.
5. Mid-way you can steer to add material, or stop to recall. Additions are written into a brief patch for the corresponding worker.
6. Report failures truthfully; do not fabricate.

#### F. Two-stage recall

1. First order all workers to submit final reports. Recall only after all are collected.
2. Check `delegate_task(action='list')` to confirm no workers are running, and that all `status` in TASK.md are closed; only then is work finished.

Shutdown must precede aligned cleanup. Cleaning up while a worker is running = losing output.

#### G. Retention discipline

The following disciplines are validated in real practice; do not drop a single one:

1. Gold-standard / cross-validation tasks use hold-out. The holder does not show workers the answers.
2. A worker's self-judged gold standard proves only self-consistency, not correctness. The orchestrator must sample for re-verification. Sampling must forcibly cover classes that are rare in the distribution. Random sampling will miss whole classes. Only after re-verification passes may results be written to official storage. Keep the original blind judgments on file; do not revise them back according to gold.
3. Large batches of homogeneous tasks (labeling, cleaning, auditing) use deterministic windowing to prevent overlap: all workers use the same remaining-pool recipe (minus completed batches + reserved samples), take segments by position window (a contiguous interval, e.g. items x–y), and self-certify zero intersection with already-generated batches. Subagents cannot see each other; they divide work by recipe, not by coordination.
4. Small-batch reversible verification → scale up. Stop and find the root cause on persistent failure.
5. While workers work, the orchestrator does work that does not depend on results. Accept everything together once collected.

#### H. Observation and verification

- Each worker appends a human-readable transcript to `cache/delegation/live/<delegation_id>/task-N.log`.
- `delegate_task(action='list')` shows running workers at any time: id, goal, status, transcript path.
- Real-time observation = tail the transcripts + announce the collected summary. There is no built-in graphical swarm panel.
- Worker self-reported results are still re-checked against verifiable handles. The transcript is observation only, not evidence.

### 4.3 Three-statement delivery summary

Delivery must come with a summary. Three paragraphs:

1. **What was done**: with hard proof. File paths, counts, command output. Do not write evidence-free sentences like "updated".
2. **What was not done**: items out of scope, items abandoned.
3. **Risks and debt**: known issues, items awaiting a decision.

Why three statements: acceptance comparison must distinguish "done", "not done", and "hanging". Reporting only what was done = hiding risk in silence.

---

## 5. Handoff between the two runtimes

- User interjects during Runtime B execution → handle as continuous. Inject the result into the task; do not interrupt execution.
- Conclusive products of Runtime B enter cards under the dual-store rule (see `03-memory-model.md`).
- User decisions go into the decision log (see `06-governance.md`).
- A misclassification can be changed. From A up to B: add a Task Contract, then open the swarm. From B down to A: recall, two-stage close-out, remaining work switches to continuous handling.

---

## 6. Common misuses

- Using message volume as the classification basis. A task with many messages but a single structure is not Runtime B.
- A race that does not declare its selection rule in advance and picks a winner after the fact.
- A brief without full context; workers guess. Workers cannot see each other, so guessing is certain to be wrong.
- Giving only canonical paths without fixing new file names. Workers invent file name variants and the products cannot be found.
- Accepting workers' long raw output. The orchestrator's context gets flooded.
- Accepting deliveries with missing handles. Unverified work treated as verified work.
- Waves without a gate; releasing the next wave after failures. Errors snowball.
- Recalling without confirming running workers. Leaving orphan workers that write bad files.
- Reporting only what was done, not what was not done. Scope misunderstandings surface only at acceptance.
- Urging workers to "hurry up" mid-way. Urging produces no results, only fake PASSes.
