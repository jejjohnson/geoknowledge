---
applyTo: "**"
---

# Code Review Instructions

When performing code review, use `/CODE_REVIEW.md` as the source of truth for:

- The review checklist (reuse and where things live, the knowledge base, pages and built chapters, tests, Python / dependencies / security)
- Output format and priority levels
- Suggestion type emojis and review tone

Key principles:
- Read "Boundaries" and "Reuse before you write" in `/AGENTS.md`, and the contracts in the `/.claude/rules/` files for what the change touches, first; the review procedure is `.claude/skills/geoknowledge-review/SKILL.md`, with the checklist in `.claude/agents/reuse-reviewer.md`.
- Sacrifice *cleverness* for *clarity*. Sacrifice *brevity* for *explicitness*.
- Don't worry about formatting — CI (ruff format, pre-commit) handles that automatically.
- Be **constructive** and **specific**. Acknowledge good patterns with 👍.
- Every suggestion must include a concrete alternative, not just criticism.

<!-- review-guidelines:start (copied from AGENTS.md by scripts/review_guidelines.py; edit it there) -->

## Review guidelines

Every reviewer reads this section: the geostack plugin's `review` skill and its seven reviewers, this repository's own reviewer in `.claude/agents/`, Codex, and GitHub Copilot, which gets a copy in `.github/instructions/code-review.instructions.md` (`pixi run review-guidelines` writes it; a test fails when it is stale). When a review misses something that a later review or a person catches, add it here with the PR linked.

### Stack-wide checks

The same in every repository of the stack; the plugin's reviewers hold the full checklists.

- Reuse: nothing the diff adds re-implements a name in this repository, its dependencies or a lower layer of the stack.
- Behaviour: no caller gets a different result unless the PR says so; edge cases (empty, length one, `None`, batch shapes, dtypes, `jit` / `vmap` / `grad`) are handled.
- Numerics: the code matches its maths term by term, uses the stable forms (`logsumexp`, `log1p`, solves over inverses), and keeps gradients finite.
- Tests: each new name, branch and error has a test that would fail on a wrong answer, checked against a known value, and light enough for every push.
- Docs: docstrings, comments and pages say what the code does, in the `style-python` and `style-math` styles, and the PR body's claims are true of the diff.
- Style: names, typing, module layout, errors and JAX idioms match the neighbouring code; nothing a linter already reports.
- API and boundaries: a removed or renamed public name is marked breaking; imports point down the stack; every import is declared.

### Knowledge-base and docs checks

- Entries: a new entry sits in the right layer and application, every reference resolves, and a new strategy has an implementation link or a recorded search; `pixi run kb-validate` passes.
- Generated files: `pages/strategies/`, `docs/courses/shared/kb/` and `docs/api/capabilities.md` were regenerated, not edited.
- Evidence: a number attributed to the bench comes from a copy in `evidence/geobench/` and names its commit.
- Built chapters: every number on the page comes from the chapter's build, the data is said to be illustrative, and the figure is drawn by its `make_svgs.py` in light and dark.
- Links: a link into GeoStack is `xref:geostack#label`; no GeoStack page is copied here.

### Commands a reviewer may run

- `pixi run check` runs lint, format, types and the tests; `pixi run kb-validate` checks the entries; a single test file runs with `pixi run pytest tests/test_<name>.py -o addopts=`.

### Known traps

- The strategy pages, the course fragments and the literature pages are generated: a hand edit passes review and fails CI (`tests/test_render.py` or `tests/test_literature.py`).
- The Lexicon page is written by the docs build and is not committed; a page that links to it builds only after `pixi run kb-lexicon`.

### Do not flag

- Lint in `notebooks/` and `marimo_notebooks/`: ruff skips them on purpose.
- The aligned shape comments in the docs' Python sketches: `ruff format` skips Markdown on purpose (code-sketch).

<!-- review-guidelines:end -->
