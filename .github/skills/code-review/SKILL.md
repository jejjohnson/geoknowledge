---
name: code-review
description: Review a change or pull request in this repository against CODE_REVIEW.md, the contracts and the review guidelines in AGENTS.md, reuse of what the package, the knowledge base and GeoStack already provide, and the truth of every number on its pages.
---

# Code review

Read "Reuse before you write", "The contracts", "What enforces them" and "Review guidelines" in [`AGENTS.md`](../../../AGENTS.md); for every function, class or module the diff adds, search [`docs/api/capabilities.md`](../../../docs/api/capabilities.md) for an existing equivalent; then apply [`CODE_REVIEW.md`](../../../CODE_REVIEW.md) and report in its format.

The full procedure is the `geoknowledge-review` recipe in [`.claude/skills/geoknowledge-review/SKILL.md`](../../../.claude/skills/geoknowledge-review/SKILL.md), with the checklist of the reviewer in [`.claude/agents/reuse-reviewer.md`](../../../.claude/agents/reuse-reviewer.md).
