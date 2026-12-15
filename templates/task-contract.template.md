# Task Contract (Template)

English | [中文](zh/task-contract.template.md)

<!-- Fill in: usage. Draw up a contract before starting large work that runs in installments. When done, paste it into TASK.md in the task directory or into a contract file. Delete the comments when you are done. -->

Background mechanisms in `docs/05-runtime.md`. For swarm dispatching use `templates/swarm-brief.template.md`.

## 1. Goal

<!-- Fill in: a one-sentence, acceptance-ready completion criterion. A third party can tell after reading it whether it is done. Do not use unbounded words like "done well" or "optimize". -->

Goal: <one-sentence completion criterion>

## 2. Scope

What to do:

- <!-- Fill in: list item by item. One checkable action per item. -->

What not to do:

- <!-- Fill in: list item by item. Write "this task does not touch X". Without this line, workers will expand the scope themselves. -->

## 3. Do-not-modify list

The following items are not modified by this task at all:

- FROZEN documents. Objects that stay fixed to the byte, such as the identity constitution.
- The user's original wording on file.
- <!-- Fill in: your high-value assets: knowledge base body text, long-term memory, registries…… name each one down to its path. -->

<!-- Fill in: name each do-not-modify item down to its path. For paths outside the list, workers stop and report first. -->

## 4. Deliverables list + acceptance criteria

<!-- Fill in: one entry per deliverable. Acceptance criteria must be executable. -->

- Deliverable: <file/output, named down to the path>
  Acceptance criteria: <executable criteria: command output / count / sampling basis>
- Deliverable: <…>
  Acceptance criteria: <…>

## 5. Parallel split

Shape declaration: <shard / race / mixed>

<!-- Fill in: pick one of the three. A race must declare its selection rule before dispatching: first pass / rank all / best-of. Picking the winner after the fact is forbidden. -->
<!-- Fill in: parallel only when independent; serial when there are dependencies. -->

Dependency table (depends_on):

- T1 <name> —— depends_on: []
- T2 <name> —— depends_on: []
- T3 <name> —— depends_on: [T1]

Wave table:

| Wave | Tasks | Start condition |
|---|---|---|
| 1 | T1, T2 | immediately |
| 2 | T3 | wave 1 fully closed out |

Release the next wave only after the current wave passes verification.

## 6. TASK.md progress ledger format

One progress ledger entry per task, filled back by the worker.
The orchestrator does not poll for prerequisites. The orchestrator reads status from the progress ledger.

```markdown
### T<N>: <name>

- depends_on: [<task ID list>]
- status: Not Completed | Completed | Blocked
- log: <worker fills back: what was done, what was hit>
- files: <worker fills back: which files/outputs were touched>
```

- status has three values: Not Completed, Completed, Blocked.
- log: write facts, not feelings.
- files: name down to the path. If no files were touched, write "none".

## 7. Three declarations before starting (checklist)

- [ ] One-sentence completion criterion + deliverables list
- [ ] Shape declaration (shard / race / mixed; a race carries its selection rule)
- [ ] Explicit dependency table depends_on → wave table

Before a large job is finalized, you may dispatch a review worker to check four things first: missing dependencies, wrong order, missed boundaries, missing verification. Open the wave only after it passes.

## 8. Definition of done

- Every task entry's status is closed out.
- Every deliverable has been verified against its acceptance criteria, with evidence attached: command output, count, hash, or path.
- The delivery summary makes three declarations:
  1. What was done (with hard proof: files, counts, command output)
  2. What was not done (out of scope and abandoned items)
  3. Risks and debts (known issues, items awaiting a decision)
