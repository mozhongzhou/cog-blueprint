# Decision Log (Template)

English | [中文](zh/decision-log.template.md)

<!-- Fill in: usage. Copy this template into the formal file of the decision layer, e.g. docs/<decision-layer>/decision-log.md. Delete the comments when you are done. -->

Positioning: the single ledger of every decision.
When two wordings conflict, the newest entry in this file wins.

## Header format

```markdown
# Decision Log

> The single ledger of decisions. Append only: never overwrite, never delete old entries.
> On conflicting wordings, the newest entry in this file wins.
> Format notes in templates/decision-log.template.md.
```

## Append-only statement

- New entries go at the end of the file.
- Old entries are not changed by a single word. To change a wording, append a new entry and write "supersedes the YYYY-MM-DD entry".
- Entries are never deleted. For a voided entry, append status dropped and state the reason.
- The user's own words are never rewritten. Keep the original wording on file, verbatim. Agent annotations are isolated with `【Note: <content>】`.

## Entry format

Each entry has one topic line and seven fields.
Field order is fixed: date · topic, question, options, choice, impact, landing status, three questions.

```markdown
## YYYY-MM-DD · <topic>

- Question: <what this entry decides, in one sentence>
- Options: <A: … | B: … | C: …>
- Choice: <the decision. The user's wording goes on file verbatim>
- Impact: <documents, registries, mechanisms, scripts to change accordingly; write "none" if there are none>
- Landing status: proposal → done / dropped
- Three questions: docs updated? ☐ | log/registry recorded? ☐ | aligned? ☐
```

Field notes:

- **Date**: the day of the decision, format YYYY-MM-DD.
- **Topic**: a noun phrase. What was decided, at a glance.
- **Question**: state the focus. Usually pick one of two or one of many.
- **Options**: every option that was considered. Keep the rejected ones too.
- **Choice**: the decision. State who decided and on what basis.
- **Impact**: the blast radius. Write "none" if there is no impact; leaving it blank is not allowed.
- **Landing status**: proposal (proposed, not executed) → done (all three questions pass) / dropped (abandoned, state the reason).
- **Three questions**: only when all three boxes are ticked is the entry done. If any box is unticked, the entry stays at proposal or is recorded as pending.

One-line form for small changes (single-file, ripple-free changes may be folded into that day's entry):

```
Proposal: <what changes> | because <reason> | impact <none/…> | acceptance <…>
```

For the full text of the four docs-first steps and the three-question checklist, see `docs/06-governance.md`.

## Appendix: capability-first-check trace format

When a new task may mean reinventing the wheel, check for an existing capability first. Leave a one-line trace in that day's entry in this log.

```markdown
[Capability first check · YYYY-MM-DD] Task: <one sentence>
 Local: <what was scanned; hit / miss>
 Web: <searched or not; if found, write source + version / link>
 Conclusion: reuse <name@version> | build (checked, no existing solution)
```

- Found an existing one: record source plus version, reuse it directly, do not rebuild.
- Not found: you must record "checked, no existing solution" before you start work.
- All three steps must show real action: what was searched, what was looked at, all written into the trace.
