# CLAUDE.md

The rules for every agent live in `AGENTS.md`; this file adds only what is specific to Claude Code.

@AGENTS.md

## Claude Code specifics

- **Reuse first.** Search `docs/api/capabilities.md` and GeoStack's capability indexes before writing a helper, and the knowledge base before adding an entry; the "Reuse before you write" table in `AGENTS.md` maps the usual hand-rolled work to what already exists.
- **One environment manager.** Everything runs through `pixi run <task>` (the `[tool.pixi.*]` tables in `pyproject.toml`; `pixi task list` shows them), the same commands CI runs.
- **Skills** in `.claude/skills/` load on their own when a task matches their description (or run them as `/<name>`):
  - courses: `build-course-chapter` (a chapter card built into a prose-led page, from `docs/templates/built-chapter.md`);
  - intake: `decipher` (a loose request or a paper turned into a checked sentence, cases in `tests/intake/`), `paper-to-case` (a paper turned into a case with its known reading), `fill-gap` (entries for what the knowledge base cannot say, from the source that attests it);
  - shipping: `pre-pr-check`, `geoknowledge-review`, `squash-commit`;
  - GitHub housekeeping: `link-gh-issues`.
- **Personal skills** from [jejagents](https://github.com/jejjohnson/jejagents), when installed in `~/.claude/skills/`, set the house style: `python-style` for any Python, `eman-style-math` for any maths, `code-sketch` for pseudocode, `eman-prose-tech` for write-ups, `derivation` / `derivation-myst` for derivations in the docs, `report` before `gh-issue`. The "House style" and "Personal skills" sections of `AGENTS.md` say which covers what; where a skill and `AGENTS.md` disagree, `AGENTS.md` wins.
- **Subagents** (`.claude/agents/`), both read-only:
  - `reuse-reviewer` (used by `geoknowledge-review`; run it on any diff that adds code, before committing): does the diff re-implement something in `src/geokb`, a GeoStack library or the knowledge base, or hand-write what `geokb` generates?
  - `reading-reviewer` (used by `decipher` and `paper-to-case`): does a candidate sentence say what its request said, no more and no less? Every field traced to the request, an answer or the stored sentence; assumed and dropped ones flagged.
- **GitHub.** GraphQL is blocked in Claude sessions, so issues, sub-issue and blocked-by links go through REST (`gh api repos/...`, as `link-gh-issues` and `.github/scripts/link-issues.sh` do). When the `gh` CLI is unavailable, use the GitHub MCP tools for the same operations (PRs, issues, review threads, check runs).
- **Commits.** No `Co-Authored-By: Claude` trailer and no "Generated with Claude Code" line, unless the maintainer asks.
