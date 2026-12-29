# Code Review Agent Instructions

Standing instructions for **all** agents performing code reviews on this repository. geoknowledge holds the knowledge base (YAML entries and the `geokb` tool that checks them) and the site built on it (lenses, courses, applications): most defects worth finding are about **truth** (a number on a page that no build or evidence copy produced, an entry whose reference or parse does not hold, a generated file edited by hand) or about **where things live** (a GeoStack page copied instead of linked, a method described here that belongs in a library), not style. Read "Boundaries" and "Reuse before you write" in [`AGENTS.md`](AGENTS.md), and the contracts in the [`.claude/rules/`](.claude/rules/) files for what the change touches, first; this file is the checklist and the report format.

---

## How to Obtain the Diff

Use the following command to get the diff for review:

```bash
BASE_BRANCH="$(git rev-parse --verify main >/dev/null 2>&1 && echo main || echo master)"
git --no-pager diff --no-prefix --minimal $(git merge-base --fork-point "$BASE_BRANCH")...HEAD
```

If that fails (e.g. detached HEAD, shallow clone), fall back to:

```bash
git --no-pager diff --no-prefix --minimal "$BASE_BRANCH"...HEAD
```

### Reading the diff

| Prefix | Meaning |
|--------|---------|
| `+` | Added line |
| `-` | Removed line |
| ` ` (space) | Unchanged context |
| `@@` | Hunk header |

---

## Review Checklist

Skip anything ruff, ty, the validator or the tests already enforce; review what they cannot see.

### 1. Reuse and where things live

- Every function or module the diff **adds** to `src/geokb` has been checked against the package's `_src` modules; a helper duplicated across modules or test files is a **High** finding, with the existing one to use.
- A GeoStack page's content copied here is a **High** finding: link it with `xref:geostack#label`.
- A method's code described in an entry belongs in the GeoStack library that owns it; the entry links to it at a fixed commit.

### 2. The knowledge base

- A new entry sits in the right layer and application; an entry never builds on another field or another application.
- Every new strategy has an implementation link or a recorded search; every `exercised_in` pointer names an evidence copy that holds what it claims.
- `pages/strategies/` and `docs/courses/shared/kb/` were regenerated (`pixi run kb-render`, `python -m geokb fragment`), not edited.

### 3. Pages and built chapters

- A new page is in the `myst.yml` toc and builds with no warnings; labels are unique.
- A built chapter's numbers come from its build, its data is said to be illustrative, its figure is drawn by a `make_svgs.py` in light and dark, and its card carries the `seealso` note.
- References are BibTeX entries in `references.bib` cited with `[@key]`.

### 4. Tests

- New package code has tests in `tests/` or doctests, against a hand computation or a small fixture (`tmp_path` for files); no network.

### 5. Python, dependencies and security

- Type hints on every public function; `X | None`; specific exceptions with `raise … from …`; Google-style docstrings in the `python-style` layout with the defining equation in Unicode (`eman-style-math`; `$…$` in a docstring is a finding).
- `python-style` comments and naming: comments above the line, never beside it; descriptive names; one operation per line.
- New CLIs use `cyclopts` and `loguru`, not argparse, click, typer, `print` progress or stdlib `logging`.
- Maths in MyST pages uses the `eman-style-math` macros, defines every symbol with its shape and has no spacing macros; prose follows `eman-prose-tech`.
- A new runtime dependency is in `[tool.pixi.dependencies]` with `pixi.lock` regenerated (and in `[project] dependencies` when the package imports it).
- No credentials or tokens in the diff.

---

## Output Format

Format each review using this structure:

````
# Code Review for ${feature_description}

Overview of the changes, including the purpose, context, and files involved.

## Suggestions

### ${emoji} ${Summary of suggestion with necessary context}

* **Priority**: ${priority_emoji} ${priority_label}
* **File**: `${relative/path/to/file.py}`
* **Line(s)**: ${line_numbers}
* **Details**: Explanation of the issue and why it matters
* **Current Code**:
  ```python
  # problematic code
  ```
* **Suggested Change**:
  ```python
  # improved code with explanation
  ```

### (additional suggestions…)

## Summary

Brief summary of overall code quality and key action items.
````

---

## Priority Levels

| Emoji | Level | Use when |
|-------|-------|----------|
| 🔥 | **Critical** | Bugs, security issues, or code that will fail |
| ⚠️ | **High** | Significant issues affecting maintainability or correctness |
| 🟡 | **Medium** | Improvements for code quality or consistency |
| 🟢 | **Low** | Minor polish or optional enhancements |

## Suggestion Type Emojis

Prefix each suggestion title with a type indicator:

| Emoji | Type |
|-------|------|
| 🐛 | Bug or potential bug |
| 🔒 | Security concern |
| 🔧 | Change request (must fix) |
| ♻️ | Refactor suggestion |
| 📝 | Documentation improvement |
| 🎨 | Style / formatting issue |
| ⚡ | Performance consideration |
| 🧪 | Testing suggestion |
| ❓ | Question or clarification needed |
| ⛏️ | Nitpick (very minor) |
| 💭 | Design consideration |
| 👍 | Positive feedback (highlight good patterns) |
| 🌱 | Future consideration (not blocking) |

---

## Review Tone

- Be **constructive** and **specific**
- **Acknowledge** good patterns and decisions (use 👍 liberally)
- Explain the *why* behind every suggestion
- Offer **concrete alternatives**, not just criticism
- Recognize that context matters — ask clarifying questions when needed
- Keep feedback **actionable**: every suggestion should have a clear next step
- Don't nitpick what linters and formatters catch, or code the change did not touch
