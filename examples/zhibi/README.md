# Case: 织笔 (Zhibi) — a cog for a long-form novelist (complete fictional instance)

English | [中文](README.zh.md)

> **【Fictional case】** The protagonist, the novel, the settings and the card contents are all fictional. This case shows "what the whole system looks like once it is set up", for you to copy the shape, not the content.
> Correspondence: the SOUL of this case is `templates/SOUL.sample.md` (single-source rule; not duplicated here).

## Owner profile

- Occupation: long-form fantasy novelist, third year of serialization, currently writing book two.
- Pain points: settings that contradict each other, foreshadowing planted and then forgotten, details from the opening lost by the time they write the later chapters.

## Answers to the three kickoff questions (the §2 pattern from AGENT.md)

1. **Domain and use**: long-form fiction writing. Serves setting management, foreshadowing tracking, memory of the writing history.
2. **Rhythm preference**: mainly daily continuous interaction (writing and asking as they go); once a month a discrete big job (a foreshadowing audit of the whole book).
3. **Privacy boundary**: unpublished manuscript text never enters memory and is never shared externally; settings and character sketches may enter the knowledge base (locally).

## Five adaptations (what the §3 pattern from AGENT.md looks like implemented)

| What changes | This case's change | File |
|---|---|---|
| SOUL | mission = accumulate and call upon world/characters/foreshadowing; self-added principle 4.9 "no ghostwriting" | `templates/SOUL.sample.md` |
| Domain enumeration | writing / worldbuilding / research / life / admin | `domain-enum.md` |
| Knowledge card types | setting card / character card / foreshadowing card | `知识卡模板.md` |
| Memory guidance prompt | rewritten around "setting decisions, foreshadowing plantings and payoffs, writing pitfalls" | `bank-mission.json` |
| skill direction | the four general items installed as-is; domain item `plot-audit` (foreshadowing audit) grew out | see below |

## Case files

- `domain-enum.md` — final domain enumeration and the reasons for the split
- `知识卡模板.md` — the structure of the three card types
- `cards/` — three sample cards (setting card, character card, foreshadowing card) with paired bidirectional links
- `bank-mission.json` — the implemented version of the memory guidance prompt
- `decision-log.md` — what decisions and capability-first checks look like on record
- `task-contract-伏笔盘点.md` — the contract for one real task (the monthly big job)
- `acceptance.md` — a filled-in example of the ten replication acceptance items

## How to read

1. Start with the three cards in `cards/` — this is what the knowledge base looks like day to day.
2. Then `bank-mission.json` and `decision-log.md` — what memory and governance look like.
3. Finally `task-contract-伏笔盘点.md` and `acceptance.md` — what a big job and acceptance look like.
