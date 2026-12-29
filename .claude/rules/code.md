---
paths:
  - "src/**"
  - "scripts/**"
  - "tests/**"
---

# Code and tests

## Layout

| Path | Owns |
|---|---|
| `src/geokb/` | The tool, `python -m geokb <command>`: `validate`, `select`, `lookup`, `check`, `render`, `sentences`, `notation`, `symbol`, `practice`, `lexicon`, `figures`, `reuse`, `fragment`, `evidence`; the logic lives in `src/geokb/_src/` (one module per command or concern; `docs/api/capabilities.md` lists its names) and nothing is exported yet |
| `src/geokb/_src/lexicon.html`, `src/geokb/_src/lexicon/` | The Lexicon's page: the frame, and its styles and scripts, one file per concern. The frame lists the parts in the order they run, `browse.page_template` puts them back together, and all scripts share one scope, so a new part needs its `/*PART name*/` line and names no other part uses |
| `scripts/` | `capabilities.py` (the capability index), `review_guidelines.py` (Copilot's copy of "Review guidelines"), `convert_notebooks.py`, `pack_figures.py` (the Gallery's pictures, for a release) |

## The contract

- `src/geokb/` is typed, documented in the `python-style` layout and tested; its functions take paths and entries as arguments and write files only when that is their job.
- Doctests run with the suite (`--doctest-modules`), so a docstring example is a test.

## What it is built on

| Tool | Used for | The rule it brings |
|---|---|---|
| **pixi** (`[tool.pixi.*]` in `pyproject.toml`, `pixi.lock`) | The one environment manager and task runner, locally and in CI | Everything runs through `pixi run <task>`; a dependency goes into `[tool.pixi.dependencies]` (and `[project] dependencies` if the package imports it) and the lock is regenerated (`pixi lock`; where conda-forge's mapping is unreachable, push and let `pixi-lock.yml` commit it). Never `pip install` into an environment by hand. |
| **PyYAML**, **cyclopts**, **loguru** | Loading the entries, the command line, its output | Entries are plain YAML; the CLI is cyclopts and reports with loguru, never `print` or argparse. |
| **MyST** (`mystmd`, `myst.yml`) | The site, with citations from `references.bib` and cross-site references to GeoStack | Pages are MyST Markdown listed in the toc; cite with `[@key]`; labels are unique across the site. |
| **pytest**, **ruff**, **ty** | Tests (with doctests in `src/geokb`), lint and format (line length 88), type checks | See "Before every commit". |
| **DVC** (`dvc.yaml`, `.dvc/`) | Tracks the Gallery's pictures (`gallery/published.dvc`), on Azure | The pipeline has no stages. The store is geobench's, so never run `dvc gc --cloud` here. |

## What enforces the rules

| Check | Enforces |
|---|---|
| `pixi run kb-validate` (CI) | references, layers, applications, bindings, the joins of every stored parse and the tags of every practice problem |
| `tests/test_render.py` | the strategy pages and the course fragments are current |
| `tests/test_practice.py` | the Problem Bank page is current, and a core problem reads the same in the course |
| `tests/` (CI, `pixi run test`) | the stored sentences, selection, reuse, rendering, evidence, the fragments the courses include, the Lexicon's data; doctests in `src/geokb` |
| `tests/test_capabilities.py` | `docs/api/capabilities.md` is current |
| `tests/test_review_guidelines.py` | Copilot's review instructions carry the current "Review guidelines" of `AGENTS.md` |
| ruff (`pixi run lint`), ty (`pixi run typecheck`) | Lint (`E F I UP B SIM RUF`) on the repo, types on `src/` |
| `.pre-commit-config.yaml` (`pixi run precommit`, and in `lint.yml`) | ruff, ruff-format, whitespace, a final newline, YAML / JSON syntax, files over 5 MB |
| `pages.yml` | the site builds and deploys on every push to `main`, with the Lexicon written and the Gallery's pictures downloaded first |
| `conventional-commits.yml` | PR titles are Conventional Commits with a lowercase subject |

## Tests

The suite takes about a minute; `pixi run test-fast tests/test_<name>.py` runs one file. `filterwarnings = ["error", "ignore::DeprecationWarning"]` turns any other warning into a failure, and `xfail_strict = true`.

## Python

`python-style` is the house style. Its general rules hold for the package, the scripts and the notebooks:

- Python 3.12+, `from __future__ import annotations` in every module, type hints on every public function, `X | None` over `Optional`, `pathlib.Path` for filesystem work, specific exceptions with `raise … from …`, ruff with line length 88.
- Every module opens with a docstring saying what it holds, in one or two sentences.
- Docstrings are Google style in the `python-style` layout; `Examples:` gives two or three cases (typical, edge, composition), and `References:` names the paper (a `references.bib` key) when one defines the method.
- Comments go above the line, never beside it. A mathematical line has its Unicode equation above it (`# ŷ = W x + b`), a long function is split into stages with step headers (`# --- whiten ---`), and every other comment says why, not what.
- Names are descriptive (`posterior_precision`, not `Lam`); the symbol lives only in the equation comment.
- One operation per line, no nested calls that hide an intermediate result.
- One package base error; subclasses are named by what failed.
- Extract only real duplicates (code that must change together); code that merely looks alike stays separate.

**CLIs and scripts** use `cyclopts` for arguments and `loguru` for output; never argparse, click, typer, progress `print`s or stdlib `logging`. `scripts/capabilities.py` and `scripts/convert_notebooks.py` still use `argparse`; move them over when you next change them.
