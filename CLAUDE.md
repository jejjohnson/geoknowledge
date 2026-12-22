# CLAUDE.md

@AGENTS.md

## Claude Code specifics

- **Subagents** (`.claude/agents/`), both read-only:
  - `reuse-reviewer`: run it on a diff that adds code, once, before the pull request.
  - `reading-reviewer` (used by `decipher` and `paper-to-case`): does a candidate sentence say what its request said, no more and no less?
- **GitHub.** Issues, sub-issue and blocked-by links go through REST (`gh api repos/...`), as `link-gh-issues` and `.github/scripts/link-issues.sh` do.
