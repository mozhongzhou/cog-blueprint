# Case: the real reference instance (redacted) — where cog-blueprint came from

English | [中文](README.zh.md)

> This case is a **system really in operation** (not fictional): the cog-blueprint methodology was distilled from its operating practice.
> It has been redacted to its privacy boundary. Compare with `examples/zhibi/` (the fictional case) to see "how to adapt across domains"; compare with this case to see "what the original reference instance looks like".

## What redaction removed (teaching point: how a privacy boundary is drawn)

1. **Identity and local traces**: usernames, real names, accounts, absolute paths, port details → all placeholders or omitted.
2. **Domain details**: the owner's specific exam-preparation track, game content-creation projects, legal matters → generalized into domain values (one hobby-type domain value is left as the `<hobby>` placeholder, demonstrating "hide it but keep the structure").
3. **Instance counts and IDs**: number of knowledge cards, number of entries, decision numbers, commit SHAs → none of them included.
4. **Knowledge content**: the text of real knowledge cards is not made public. The three sample cards in this case are **public content newly written to the same shape**.
5. **Private asset names**: backup repo, internal document names, the names of personal skills → not shown.

What is kept (and this is what to look at): **architecture shape, mechanism usage, governance habits, template structure, operating rhythm**.

## Owner portrait (generalized)

A personal user running several domains in parallel: learning (systematically grinding through a hard course), software development, infrastructure and toolchain maintenance, research, content creation, personal affairs, plus one hobby-type domain. Pain points: forgetting across sessions, repeatedly stepping into methods already corrected, rules changed without remembering which version.

## Answers to the three kickoff questions (how the real instance answered)

1. **Domain and use**: a personal cognitive system running several domains in parallel. Learning and work share one cognitive subject.
2. **Rhythm preference**: both, equally weighted — the learning side is continuous interaction (high-frequency follow-up questions, until it is explained through); the work side is discrete big jobs (swarm parallelism, delivery review).
3. **Privacy boundary**: knowledge content, process memory and decision history never leave the house; externally only the architecture method is shared (which is this repository).

## Five adaptations (how the real instance implemented them)

| What changes | This instance's change | File |
|---|---|---|
| SOUL | mission = let past knowledge, experience and thinking keep doing their work; 8 core principles including "docs match reality" | see `templates/SOUL.template.md` for the shape (the real one is FROZEN and not public) |
| Domain enumeration | 7 values (6 actual + 1 hidden) | `domain-enum.md` |
| Knowledge card types | anchor-question type / tool-card type / quick-pass type | `知识卡模板.md` |
| Memory guidance prompt | rewritten around "decisions, wording conventions, pitfalls, milestones" | `bank-mission.json` |
| skill direction | general discipline skills + learning method skills + engineering tool skills, dozens in total, managed by a register | see "Capability layer in practice" below |

## What it looks like in practice (redacted)

- **Knowledge layer**: one folder in an Obsidian vault. Knowledge cards are organized in three levels — "subject/chapter/card" — with decimal hierarchical naming (chapter `N.名称`, card `N.M.名称`). The graph is the built-in relation graph; nothing custom was built. Source material and the authoritative text library live in separate directories outside the vault (five-way division of labor; see `docs/03` §2.3).
- **Memory layer**: Hindsight deployed locally, one profile to one bank. `auto_retain` is usually off; writes happen at only two moments — wrap-up of a complex task, and an explicit owner request. Each entry carries a domain tag.
- **Execution layer**: Hermes Agent, single profile. The learning side runs the continuous-interaction protocol (methodology first, 2 options per segment); the work side runs Task Contract + swarm (real big-job examples: skill library governance, knowledge base inventory, config migration; see `task-contract-知识库治理.md`).
- **Capability layer**: dozens of skills, grouped by category (memory/learning/engineering/research/documents, etc.), with the register reconciled against reality at regular intervals. New tasks start with a capability-first check, recorded in the decision log.
- **Governance**: five documentation layers implemented — design layer (architecture baseline), rules layer (execution declarations / handbooks / precedence rules / gate details), mechanism layer (memory and search policy), register layer (four ledgers: skill/tool/mcp/plugin), decision layer (decision log, append-only). Revisions to FROZEN documents require explicit authorization.
- **Privacy**: the true-value word list is stored locally; anything published externally passes a privacy scan first; the backup repo and the release repo are strictly separated.

## Case files

- `domain-enum.md` — domain enumeration (including the hidden-value demonstration)
- `知识卡模板.md` — templates for the three card types (anchor question / tool card / quick pass)
- `cards/` — three sample cards (shape = the real ones, content = newly written public content)
- `bank-mission.json` — memory guidance prompt (redacted)
- `decision-log.md` — three kinds of decision records (redacted)
- `task-contract-知识库治理.md` — a contract shaped like a real big job
- `acceptance.md` — the ten acceptance records (redacted evidence handles)
