---
name: geoknowledge-review
description: Review a change or pull request in geoknowledge against its own rules — CODE_REVIEW.md, the knowledge-base, package, docs and course contracts in .claude/rules/, and the house style. Use when asked to review a diff, branch or PR in this repo.
---

# Review a change

1. **Get the diff** as `CODE_REVIEW.md` describes, or from the PR. Note what it touches: the entries in `kb/`, the `geokb` package, the evidence copies, the pages in `docs/`, the figure scripts, the agent files.
2. **Reuse** — run the `reuse-reviewer` subagent on the diff: a helper in `src/geokb/_src/` or a test that re-implements what the package already has, or a course build that hand-rolls what a GeoStack library provides.
3. **Knowledge base** — `pixi run kb-validate` passes; a new strategy has its implementation link or a recorded search; a sentence's parse joins; `pixi run kb-render` leaves `pages/strategies/` unchanged, and a course page's included fragment (`docs/courses/shared/kb/`) is regenerated when its strategy changes.
4. **Docs** — every new page is in the `myst.yml` toc; labels are unique; links into GeoStack's pages are `xref:geostack#label`, never a copy of the page; a built chapter follows `docs/templates/built-chapter.md` and the `build-course-chapter` skill, with every number from a build that ran and every figure drawn by its `make_svgs.py` in light and dark.
5. **Checklist** — the rest of `CODE_REVIEW.md`, skipping what ruff, ty or the tests already enforce.
6. **House style** — `.claude/rules/code.md` and `.claude/rules/docs.md` (or the personal skills when installed): Python per `python-style`, maths per `eman-style-math`, prose in the maintainer's voice (`eman-prose-tech`), no em dashes, no ASCII diagrams.
7. **Verify claims** — for anything you flag as a bug, run it: the test, the validator, the docs build, the chapter's build script.

Report in the format `CODE_REVIEW.md` gives (overview, suggestions with priority, file, lines and a concrete change, summary).
