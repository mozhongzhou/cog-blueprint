# Contributing

English | [中文](CONTRIBUTING.zh.md)

Thank you for your interest in cog-blueprint. The short version:

- **Accepted**: incremental content — new skills, templates, configuration improvements, security hardening, documentation fixes.
- **Not accepted**: major architectural changes — the red-line invariants, the dual-store division of labor, the dual runtimes and the documentation governance skeleton are out of scope for PRs.

## What you can open a PR for

1. New skills or templates (matching the existing structure and naming conventions).
2. Configuration improvements: config patterns that are more reliable, safer, more resource-efficient.
3. Security hardening: stronger privacy scan rules, better credential management, more complete permission gating.
4. Documentation fixes: typos, broken links, outdated information, unclear wording.

## What does not go through a PR

The top-level architecture (the core structure of `docs/01`, `docs/02`) is what this blueprint stands on, and it stays stable.
If you have architecture-level ideas, open an issue to discuss them. Design evolution is decided by the maintainers; the pace is slow and changes are careful.

## Checks before opening a PR

1. One PR does one thing.
2. Keep content generic: no real names, accounts, absolute paths or personal project information.
3. Run `python scripts/privacy_scan.py .` and `python scripts/repo_check.py` and make sure both pass (CI runs both too; using your own word list is better still).
4. Chinese documentation follows the plain-Chinese style: one idea per sentence, active voice, one meaning per term.

## Review and merge

1. Every PR is reviewed by a maintainer before it is merged.
2. Review focus: correctness of content, privacy and safety, consistency with existing docs.
3. Maintainers run the privacy scan once more before merging.
4. CI (`.github/workflows/checks.yml`) runs the privacy scan and the repository structure check automatically on every push and PR; both must pass to merge.

## Code of conduct

Discuss the technology; don't attack people. Assume good faith, stick to the point.
