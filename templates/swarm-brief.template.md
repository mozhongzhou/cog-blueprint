# Swarm Worker Brief (Template)

English | [中文](zh/swarm-brief.template.md)

<!-- Fill in: usage. The orchestrator writes one brief per worker from this template. Each brief stands on its own; workers cannot see each other. Delete the comments when you are done. -->

Background mechanisms in `docs/05-runtime.md`. For the task contract use `templates/task-contract.template.md`.

## 1. Worker brief (copy per worker)

```
[Task] T<N>: <name>
[Goal] <one-sentence completion criterion: what counts as done>
[Slice] <items x–y | file list | race prompt (all arms get the same prompt)>
[Acceptance] <acceptance criteria>
[Verification method] <exact command / sampling basis / method name; for measurements, name the sample size, what the first sample is, and the order>
[Handle requirement] Results must echo back: <SHA xxxx | path ... | count ... | method ...>
[Path discipline] Allowed to write: <canonical path list + planned new file names>; outside the list, stop and report first; inventing file name variants is forbidden
[Shared resources] <none | file X (owned by T3)>——shared resources not named here must not be touched
[git discipline] Stage only this task's files; commit only, no push (delete this line for non-git tasks)
[Report format] Only one of three states + evidence handle + full list of issues (see below)
[Fill back output] TASK.md entry for this task: you fill back the three fields status / log / files
```

## 2. How to write the four fields

- **Goal**: a one-sentence completion criterion. After reading it, a worker can tell whether it is done.
- **Exact slice**: name the range. Slices use a positional window (e.g. items x–y) or a file list. Race arms get the same prompt.
  - For large batches of homogeneous tasks, slices are kept from overlapping by deterministic windowing: every worker uses the same remaining-pool recipe (minus completed batches plus hold-out samples), takes a segment by positional window, and proves its intersection with already-generated batches is 0. Workers cannot see each other, so division of labor comes from the recipe, not from coordination.
- **Acceptance criteria**: executable criteria. Give at least one of the three: command, count, sampling basis.
- **Verification method**: write the command or the basis. For measurements, name the sample size, the sampling order, and what the first sample is.

## 3. Report vocabulary (workers may use only these three states)

- **PASS** —— the completion criterion is met. Attach an evidence handle, and echo back exactly what the brief names.
- **ISSUES** —— provable problems found. List every provable problem, not just the first. Attach evidence to each. Fix what can be fixed, flag what cannot.
- **BLOCKED** —— cannot proceed. State the blocker, what was tried, and what is needed to continue. Forcing a PASS is forbidden.

There are four kinds of evidence handle: SHA, path, count, method.
A report without a handle is not a report.
Worker goes offline: the orchestrator continues with N-1 and records the absentee in the summary.

## 4. Discipline points

Path discipline:

- Canonical paths are named up front. The brief states the allowed path list and the planned new file names.
- Outside the list: stop and report first. To touch a path outside the list, stop and report to the orchestrator; do not decide on your own.
- Inventing file name variants is forbidden.
- Assign ownership of shared files before touching them. Shared resources not named in the brief must not be touched.

git discipline:

- Stage only this task's files.
- Commit only, no push.

Report discipline:

- A report missing a handle is sent back once, then recorded as a gap. Missing handle → send back and re-dispatch once, asking for the handle to be supplied. Still missing on the second round → record a gap.
- A gap does not count as a pass. Gaps are explicitly booked into the reconciliation ledger; they must not be quietly glossed over.
- Do not collect the worker's raw long output, only the summary.

Wave discipline:

- Dispatch a full wave in one message. Give every worker full context: paths, constraints, output format. Workers cannot see each other.
- Release the next wave only after every worker's PASS / ISSUES in the current wave has been handled.
- Retry limit on failure is 2, with exponential backoff. A second failure escalates to the user.
- Transcription with no progress is declared dead → the task is reclaimed and re-dispatched.
- Mid-run you may add work or call the troops back. Report failures honestly; never fabricate.

Quality discipline:

- Hold-out for gold-standard tasks: the exam holder does not show the answer to workers.
- A worker judging its own gold standard proves only self-consistency, not correctness. The orchestrator must verify by sampling.
- Sampling must cover rare categories. Random sampling drops whole categories.
- Write to the official store only after re-verification passes. Keep the blind judgment original on file; do not revise it to match the answer key.
- Small reversible validation first → then scale up. On persistent failure, stop and find the root cause.
- While workers work, the orchestrator does work that does not depend on results. Accept everything together once collected.

Stand-down discipline:

- Two-phase stand-down. First order all workers to submit their final reports; collect them all before standing down.
- Confirm no workers are running and every status in TASK.md is closed out before calling it done.
