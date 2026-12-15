# Replication Acceptance Checklist

English | [中文](zh/08-replication.md)

After you have built the system following `docs/07-setup.md`, use these ten items to check "replication completeness".
Each is verifiable: it either passes or it does not; there is no "close enough".

> These ten items are **structural acceptance** (whether the system runs per the architecture); they do not measure cognitive effectiveness. To verify "is it actually better", self-test with a probe set following `docs/10-evaluation.md`.

First, be clear about the boundaries of replication:

- **What can be replicated**: architecture, governance, discipline, configuration shape. Verify with this document.
- **What cannot be replicated**: domain skills and accumulated memory. Those are time assets each person builds through use; starting from an empty store is normal.

## 0. Install the starter skill pack

1. Copy this repo's `skills/` directory into your profile (`<profile>/skills/`).
2. Restart the session and confirm `skills_list` shows the four skills memory-gate, capability-first, doc-first, swarm-dispatch.
3. These four are the starter kit for operating discipline. You may rewrite them, but before changing them read the single-source rule in `docs/04-capability.md`.

## The ten acceptance criteria

### 1. Identity constitution in place

- [ ] `SOUL.md` is in the profile root, status FROZEN.
- [ ] At the start of a new session, the agent's behavior matches the principles in SOUL (spot-check one: how does it explain "user autonomy").

### 2. Process memory is running

- [ ] `GET http://localhost:8888/version` returns 200.
- [ ] The bank exists; its name matches `bank_id` in `hindsight/config.json` character for character.
- [ ] The bank's guiding prompt (retain_mission) is configured, stating clearly what is recorded and what is not.

### 3. Write gate in effect

- [ ] `auto_retain` is `false`.
- [ ] Watch several rounds of conversation and confirm there is no "auto-write every turn" (the memory count does not grow linearly with the number of conversation turns).

### 4. Read/write loop closed

- [ ] Explicitly retain one probe memory.
- [ ] recall retrieves that probe.

### 5. Knowledge base in place

- [ ] The knowledge card directory and template files are in place, and the Obsidian template plugin points to the template directory.
- [ ] Write a real card: a `[[wikilink]]` is clickable and jumps, and this node shows in the Ctrl+G graph.

### 6. Card-entry discipline observed

- [ ] Watch one day of normal use: scattered conclusions from chat are not written into cards at random.
- [ ] When card writing is triggered, the agent reports the card name before writing and gives the link after.

### 7. Capability layer is alive

- [ ] At least 1 skill is loaded and used in a real task.
- [ ] At least 1 MCP tool appears in the tool list and is called successfully.
- [ ] The decision log has at least 1 capability-first check trace (local → whole web → build your own, including the conclusion).

### 8. Swarm runs one real task through

- [ ] Pick a small piece of work that can be parallelized and run the full flow: Task Contract → brief → worker report (three states PASS/ISSUES/BLOCKED) → delivery summary three declarations.
- [ ] The report contains evidence handles (SHA/path/count/method).

### 9. Governance is turning

- [ ] The decision log has at least 3 decisions, with complete entry fields (problem/options/choice/impact/landing status).
- [ ] At least once, a "rule change" went through docs-first: proposal → execute → three-place sync → three-question checklist.

### 10. Privacy boundary held

- [ ] Before sharing any config or document externally, ran `scripts/privacy_scan.py` (with your own real-term wordlist), zero hits.

## After acceptance

All ten pass = the system is running per the architecture. Next, let it grow:

- Content comes from time: knowledge cards, memories, and the skill library grow slowly through real use.
- Governance comes from habit: decisions go in the decision log, rule changes start with a proposal; do it three times and it becomes muscle memory.
- Evolution comes from evidence: before changing the architecture, look at the invariants in `docs/01-principles.md`, then go through docs-first per `docs/06-governance.md`.
- Effectiveness comes from self-testing: build a probe set per `docs/10-evaluation.md` and run a before/after comparison.

> For a filled-in example see `examples/zhibi/acceptance.md` (the acceptance record of a fictional case).
