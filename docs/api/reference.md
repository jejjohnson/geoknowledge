# API Reference

The `geokb` package is a command line over the knowledge base in `kb/`; its modules live under `geokb._src` and export nothing public yet, so the [capability index](capabilities.md) is short.
Each command runs as `python -m geokb <command>`, or through the pixi task named beside it.

| Command | pixi task | What it does |
| --- | --- | --- |
| `validate` | `kb-validate` | Checks references, layers, applications, bindings, the joins of every stored parse, the tags of every practice problem, the card of an application and every link between two systems; exits non-zero on any problem |
| `select` | `kb-select` | One verdict per strategy per clause, then the joint plans |
| `render` | `kb-render` | Writes one Markdown page per strategy under `pages/strategies/` |
| `sentences` | `kb-sentences` | Writes the literature pages under `docs/design/`: an index, a page per application and a parse figure per sentence |
| `notation` | `kb-notation` | Writes the [Notation page](../design/notation.md), one table per topic of every `symbol` entry, and `docs/design/notation.tsv`, one tab-separated line per symbol for agents |
| `practice` | `kb-practice` | Writes the coverage grid and the list of [the Problem Bank](../courses/course_problem_bank.md) from the practice problems in `kb/**/practice/` |
| `lexicon` | `kb-lexicon` | Writes the Lexicon, one HTML page of the four books and their progress, to `docs/design/pages/lexicon.html` (not committed; the docs build writes it) |
| `reuse` | `kb-reuse` | For each sentence, how much of what it reaches was already general |
| `compare <model> <model>` | | Lists the slots in which two models of one card differ |
| `looked-up` | | Lists the entries by the day their sources were last read, the longest ago first |
| `links` | | Lists the links between systems and, for each one that watches, what it reads directly, what the watched card's rates carry to it, and what stays hidden |
| `patterns` | | Lists the shared patterns: each one's shape, the number it turns on, and the systems and applications it was seen in |
| `allowed` | | Lists whether the data each card sees may be used and kept, whether it is about people, and who a wrong decision could hurt |
| `lookup <words>… [--part <part>…] [--limit n]` | | The entries a request's words point at, best first: each entry scored by the rare words it shares with the request, cut to their stems (twice for a word in its id or aliases), ties by id, so the same words give the same list |
| `symbol <letter or words>… [--limit n]` | | The symbols a query points at, best first: a letter as written (`a`, `Σ_x`, `\gmat{\Sigma}_x`, `kappa`, a code name such as `state_size`), then a letter papers use (`B`, `Q_c`, `m(x)`), then words in the name and meaning, rare words counting more; each with its LaTeX, Unicode, shape, units, code name, meaning, the letters papers use and the forms never to write |
| `check <candidate.yaml>` | | Checks a candidate sentence kept outside `kb/` (fields, words, the joins of each parse, selection) and prints each way it fails as a question to the person who asked, blocking ones first, then the plans; exits non-zero while anything blocks |
| `fragment <strategy>…` | | Writes a MyST block of each strategy under `docs/courses/shared/kb/`, for a course page to include |
| `evidence [--geobench <checkout>]` | | Copies the GeoBench metrics files into `evidence/geobench/` with the commit they came from, then checks every evidence pointer against the copies |

The design of the knowledge base is [](#design-knowledge-base), and its sentences are on [the sentences pages](#design-knowledge-base-sentences), written by `python -m geokb sentences`.
