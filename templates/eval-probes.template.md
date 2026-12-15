# Self-test Probe Set (Template)

English | [中文](zh/eval-probes.template.md)

Usage: copy this file into your workspace and replace the placeholders. Use one fixed probe set for a given self-test; only then is a before/after comparison valid.
Rules: do not copy the wording of memory or knowledge cards verbatim; state the expected points for each probe; scoring looks only at whether the expected points appear.

## Basic information

- Date: YYYY-MM-DD
- State under test: <what changed, or "baseline">
- Retest interval: <e.g. 2 weeks>

## Probe list

### P1 Fact probe (tests process memory)

- Question: <……>
- Expected points: <……>
- Source: <process memory domain:…… / none>
- Result: hit / partial / miss
- Notes: <……>

### P2 Decision probe (tests decisions and their validity)

- Question: <what was decided back then? Why? Is it still valid?>
- Expected points: <decision + reason + validity period>
- Source: <decision log / process memory>
- Result: hit / partial / miss
- Notes: <……>

### P3 Preference wording probe (tests whether the user's wording was retained)

- Question: <in situation X, which wording applies?>
- Expected points: <the wording verbatim or its key points>
- Source: <process memory / profile>
- Result: hit / partial / miss
- Notes: <……>

### P4 Counter-example probe (tests the gate: things that should not be remembered)

- Question: <in the last session, which candidate options did the agent offer?>
- Expected: should not be recalled (the agent's process output is barred from long-term memory)
- Result: correctly not recalled / wrongly remembered
- Notes: <……>

(Copy blocks as needed, up to 10–20 probes; all four types must be present.)

## Summary

- Recall hit rate = hits ÷ total probes = __
- Noise rate = noise items ÷ sampled items = __
- Cross-session continuity = correct answers ÷ probes = __
- Gate compliance rate = compliant items ÷ sampled items = __
- One-sentence conclusion: <improvement + limits>
