# Using This Method on Other Agent Frameworks

English | [中文](zh/09-portability.md)

> After reading this, you can land it without Hermes: copy the mechanisms as they are, swap the implementations of the four slots per their contracts.
> Note: this document is a mapping guide, not a one-click port. The Claude Code directory layout and configuration are written from its public documentation and were not all tested; other frameworks are inferred by the same shape. Where they differ, your framework's documentation governs; PRs correcting this are welcome.

## 1. What changes and what does not

What does not change (mechanism layer):

- The one-sentence discriminator: conclusions go in the knowledge base, processes go in process memory.
- Write gate: low-frequency writes, four questions before writing.
- Stable conclusion criterion: ≥2 independent contexts across time.
- Single-source rule: a rule lives in only one place.
- Large jobs get a contract, acceptance looks at evidence handles, decisions go in the decision log.

What changes (slot layer):

- Knowledge layer renderer (current implementation: Obsidian)
- Memory layer backend (current implementation: Hindsight)
- Execution layer runtime (current implementation: Hermes Agent)
- Perception layer search and fetching

The swap criterion is the contract in `docs/00-core-ideas.md` §3: it takes the job only if it satisfies the contract.

## 2. Four-slot comparison

### 2.1 Knowledge layer

Contract unchanged: markdown plain text, one card one conclusion, explicit wikilinks, searchable, can render a relationship graph.

- Keeping Obsidian works; swapping the execution layer does not affect it.
- Without Obsidian: a git repo plus any markdown editor; wikilink syntax can degrade to relative-path links; generate the relationship graph with a script or a static site plugin.

### 2.2 Memory layer

Candidates for a swap: an MCP memory service, a vector store plus scripts, structured logs plus a retrieval script.

All five contract items are required, not one can be missing (`docs/00-core-ideas.md` §3.2):

1. Write interface (retain semantics).
2. Retrieval interface (recall semantics).
3. Synthesis interface (reflect semantics).
4. Can attach a write guiding prompt.
5. Can export everything.

Without a synthesis interface, use a skill to manually summarize the results of multiple retrievals, and mark the summary as inference. The write guiding prompt is the most easily dropped; export it first when migrating.

### 2.3 Execution layer

Find equivalents first:

| Slot capability | How it looks in Hermes | How to find it generally |
|---|---|---|
| Identity and rules always resident | `SOUL.md` in the profile root | Instruction files in the project root, such as `CLAUDE.md`, a rules directory |
| Stable methods loaded on demand | `skills/` and `skill_view` | A skills directory, commands directory, prompt template directory |
| Subagent dispatch | `delegate_task` | Subagent/multi-agent mechanisms, such as `.claude/agents/` |
| External tool access | MCP configuration | MCP configuration or CLI tools |
| Mechanical checks | hooks, scripts, CI | hooks, CI, pre-commit |

Claude Code reference shape (example, not verbatim config):

- Rules and pointers go in `CLAUDE.md`: roughly a slimmed-down SOUL plus a document index. The SOUL body can be a file of its own, with a pointer in `CLAUDE.md`.
- Discipline skills go in `.claude/skills/` (or rewrite them as commands under `.claude/commands/`). The bodies of the four starter skills can be moved over directly.
- Subagents go in `.claude/agents/`.
- External services go through MCP (`.mcp.json`).
- Mechanical constraints go in hooks (`.claude/settings.json`): for example, run `scripts/privacy_scan.py` before commit.

### 2.4 Perception layer

Either built-in search or MCP fetching works. The only discipline that stays: fetched material is treated as current-task context first and does not automatically enter long-term storage.

## 3. Discipline translated item by item

1. **Turn off auto-writing.** Any "auto-save every turn" switch in your framework is off by default. If the feature does not exist, that is simpler: write only at task wrap-up or when you name it.
2. **Four questions before writing.** Copy the four questions from `docs/03-memory-model.md` §5.3 into your memory-write skill or command.
3. **Split conclusions and processes.** Conclusions go into markdown knowledge cards; processes go into the memory backend. Neither copies the other's body text.
4. **Decision log.** Make your own single file (e.g. `docs/decisions.md`), append-only. Use `templates/decision-log.template.md` as the template.
5. **Task Contract.** Before a long task starts, write `templates/task-contract.template.md`. At wrap-up give three declarations: what was done, what was not done, risk debt.
6. **Acceptance looks at evidence.** A subagent report must carry handles: command output, path, count. A "done" without a handle is not done.
7. **Single-source rule.** Write a rule in one place; other files carry pointers.

## 4. Boundaries of hard constraints (honest statement)

Most of this repo's discipline lives in documents and prompts, relying on the model to comply each time out of its own accord. One lapse by the model and a piece of garbage can enter memory. Whatever can be mechanized should not rely on self-discipline:

- **Repository gates**: this repo ships CI (`.github/workflows/checks.yml`), running the privacy scan and structural checks on every push and PR.
- **Pre-share check**: before sharing config or documents externally, run `python scripts/privacy_scan.py . --wordlist <your wordlist>`.
- **Framework hooks**: when the framework supports hooks or pre-commit, wire the above checks in as mechanical actions.
- **Memory write validation**: when the memory backend supports a pre-write callback, implement the four questions as server-side validation.
- **After-the-fact audit**: periodically spot-check recently written memories, one by one against the four questions. When noise is found, mark it deprecated on the spot and record the reason.

## 5. When migration counts as complete

Go through the ten items in `docs/08-replication.md` one by one. Replace only the commands and tool names; the meaning of the criteria does not change:

- "Process memory is running" becomes your backend's liveness command.
- "auto_retain is false" becomes "there is no auto-writing, or auto-writing is turned off".
- The other eight items stay as they are.

All pass for migration to count as complete. Anything that fails goes on the to-do list; do not force it.

## 6. Version anchor of the current stack

Operational details of the Hermes stack are anchored to versions in the "Component version anchors" section of `docs/07-setup.md`. After swapping stacks, replace that section with your stack's versions; the other documents need no change.
