# How to Verify That It Is Useful

English | [中文](zh/10-evaluation.md)

> Honest statement: this repo has only structural acceptance (`docs/08-replication.md`), **no effectiveness data**. This document gives a minimal self-test protocol you can run yourself. Self-reported improvement is fine; do not treat the results as scientific conclusions.

## 1. Two kinds of criteria, do not mix them

- **Structural acceptance**: whether the system runs per the architecture. Ten items, checkable on the spot.
- **Effectiveness validation**: whether it is really better after use. Look at recall, look at noise, look at cross-session memory. It needs a probe set and a before/after comparison.

Passing all structural items does not equal being effective. Measure both, record them separately.

## 2. Four measurable metrics

All cheap, all computable yourself.

1. **Recall hit rate**: ask the system probe questions; if the expected key point appears in the recall results it counts as a hit. Hit count ÷ total probes.
2. **Noise rate**: randomly draw K memories from those injected into context, label each "useful" or "noise". Noise count ÷ K.
3. **Cross-session continuity**: open a new session 3 or more days later and ask about things decided earlier. A correct answer counts as remembering. Correct count ÷ probe count.
4. **Gate compliance rate**: spot-check the most recent N written memories, each against the four questions before writing (`docs/03-memory-model.md` §5.3). Ones that should have been written count as compliant. Compliant count ÷ N.

## 3. Minimal self-test steps

1. **Build a probe set.** Copy `templates/eval-probes.template.md`, write 10–20 items. Cover four types: facts, decisions, preference stances, counter-examples (process output that should not be remembered).
2. **Rules for writing probes.** Do not copy the original wording of a memory or knowledge card in how you phrase the question; for each item state the expected key point and the scoring criterion.
3. **Run a baseline.** Run the current system (or the new system while its store is empty) once and record the four numbers.
4. **Change one mechanism at a time.** For example, only turn on the write gate, or only change the guiding prompt.
5. **Use normally for 2–4 weeks.** Write at wrap-up as usual; do not manufacture data.
6. **Re-test with the same probe set.** Compare against the baseline and record the numbers in the decision log or a record file of your own.
7. **Write a conclusion.** One sentence on the improvement, one sentence on sample limits (how many weeks, how many probes, not generalizable).

## 4. Limitations (write them into your conclusion)

- Single-person self-test, no control group.
- You wrote the probes yourself; you may favor your own judgment.
- 10–20 items is enough to see a trend, not enough for a statistical conclusion.
- Memory effectiveness varies with time and domain; long-term conclusions need re-testing quarterly.
- The benchmark of the underlying memory backend tests the backend; it does not replace your own results in use.

## 5. What indicates it is not working

- The gate is on and the noise rate did not drop: check whether the guiding prompt and the four questions are really in place (`docs/03-memory-model.md` §5).
- Recall hit rate stays low for a long time: the query is not focused (`docs/03-memory-model.md` §9.2), or the knowledge never got into cards at all.
- Cross-session continuity is poor: the memory backend is not running, or the bank name does not match the configuration (`docs/07-setup.md` step 2).

## 6. Share your results

You are welcome to open an issue and post one of your self-tests (the four numbers, what you changed, the limitations). Real data helps later readers judge when this method is useful and when it is not more than stars do.
