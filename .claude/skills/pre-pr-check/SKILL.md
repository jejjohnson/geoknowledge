---
name: pre-pr-check
description: Run geoknowledge's full pre-PR verification — the knowledge-base validator and the generated pages, tests with doctests, ruff lint and format on the whole repo, ty, the capability index, the docs build, and the lockfile — the way CI runs them. Use before committing, pushing or opening a pull request, and after any change to the entries, the package, dependencies or docs.
---

# Pre-PR check

Run from the repo root and fix what fails before committing. Report results honestly: what ran, what passed, what was skipped and why.

## Always

```bash
pixi run kb-validate    # references, layers, applications, bindings, joins
pixi run kb-render && git diff --exit-code -- pages   # the strategy pages are current
pixi run check          # lint (entire repo), format check, ty, the tests with coverage and doctests
```

CI runs the first and the last (`ci.yml`, `lint.yml`, `typecheck.yml`), with the tests on Ubuntu, and on macOS once a week; there `tests/test_render.py` checks the strategy pages. `pixi run test-fast` skips coverage for quick iterations; the whole suite takes about a minute.

## When an entry a course page includes changed

```bash
pixi run python -m geokb fragment <strategy>
pixi run pytest tests/test_render.py -o addopts=
```

…and commit `docs/courses/shared/kb/<strategy>.md`.

## When the package's public names changed

```bash
pixi run capabilities
pixi run pytest tests/test_capabilities.py -v -o addopts=
```

…and commit `docs/api/capabilities.md`.

## When dependencies changed

`pixi lock` and commit `pixi.lock` (a runtime dependency belongs in `[tool.pixi.dependencies]`, and in `[project] dependencies` too when the package imports it). Where conda-forge's mapping is unreachable, push the branch and let `pixi-lock.yml` commit the lock.

## When docs, `myst.yml`, `references.bib` or `CITATION.cff` changed

```bash
pixi run kb-lexicon                                   # the Lexicon page the docs link to
pixi run -e docs docs-build                           # read the ⛔️ / ⚠️ lines for your pages
uvx cffconvert --validate -i CITATION.cff             # what citation.yml runs
```

Cross-site references (`xref:geostack#label`) resolve against the GeoStack site; a missing label is a warning to fix. If the theme download is blocked, the `build-course-chapter` skill says how to build against a local clone of the theme.

## Before pushing

- `git status` shows no stray files (`.plans/`, `_build/`, generated `.ipynb`, `docs/design/pages/lexicon.html`).
- Conventional Commits title with a lowercase subject; `!` and a `BREAKING CHANGE:` footer for a breaking change.
- Push only to your feature branch, only when asked.
- No AI attribution in commits or the PR description (no `Co-Authored-By:` trailer for an AI, no "Generated with …" line) unless the maintainer asks.
- The PR description is for a human who did not watch the work: why first, a small before/after table, what stays the same, one or two bullets on testing, one `Closes #N` line per issue.
