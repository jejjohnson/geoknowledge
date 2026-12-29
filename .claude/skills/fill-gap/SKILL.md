---
name: fill-gap
description: Fill a gap the knowledge base cannot say — an intake case whose words are unknown, or a method a paper uses that no entry has — with entries attested by a source, sentence first, then nouns, clauses, strategies and their GeoStack links, until the case passes. Use when an intake case expects a gap, when decipher or check reports unknown words with no good suggestion, or when asked to add a method, a noun or a sentence from a paper.
---

# Fill a gap

The literature comes before the dictionary: a gap is filled because a source attests it, and the sentence is written first, so every new word is there because a sentence needs it. The worked example is the intake gaps of 12 Dec 2026 (PR #24): `shared_information_at_a_mooring` and `particle_backscatter_profiles_from_floats`, with their strategies in `kb/general/` and links in `kb/implementation/geostack.yaml`.

Each step ends with a **done when**.

## 1. State the gap and its source

From the case or the check: the `unknown` words, and the source that attests them (a paper, a course chapter). No source, no entry: say so and stop.

**Done when** you can name, for each missing word, the sentence of the source that needs it.

## 2. Make sure it is really missing

```bash
pixi run python -m geokb lookup <the missing idea in plain words> --part strategy --part noun --part clause
```

Read the closest hits and the layer the entry would join (`kb/general/strategies_*.yaml` by family, `kb/domain/earth/strategies.yaml` for what holds only on the Earth, `kb/domain/earth/<application>/`). A word that exists under another name gets an alias, not a new entry.

**Done when** each word is either confirmed missing or mapped to an existing entry.

## 3. Write the sentence

In the application it belongs to, `kb/domain/<system>/<application>/sentences/<id>.yaml`, from the closest stored sentence: `text`, `question` (with `needs`), `declares` (only what the source states; leave open what it leaves open), `given`, `residue` (what the source sets aside, with a comment), `sizes` (illustrative, said so in the header comment), `budgets`, `platform`, `parses`, `alternatives`.

**Done when** a reader of the sentence alone knows what is asked, from what, and what is left out.

## 4. Write the nouns and the clause

Nouns: `kind`, `dims` (names shared with the strategy's contract through the binding's `dims`), `summary`, `declares: {units}`; a compound noun has `parts` and `main`. The clause: `verb`, `text`, `input`, `given`, `output`, `preserves`, `question`, and one binding per strategy that could answer it, mapping every contract argument, its `units` (`{}` when the contract has none) and `dims`, with `sizes` for the strategy's own symbols.

**Done when** `pixi run kb-validate` reports no binding, dims or units problem.

## 5. Write the strategies, with their rivals

For each method, and for each rival the source compares or rules out (a rival makes selection mean something):

- `summary` that a newcomer understands; `hides`: what the name leaves out and where it breaks;
- `math` in Unicode, and `notations.tex` with the site macros (`\vect`, `\mat`, `\gvect`, `\op{argmin}`), no spacing macros;
- at least one line of code in another notation (`numpy`, `scipy`, `sklearn`, …);
- `contract` with placeholder dims and units; `satisfies` with the requirement the clause asks for and the `preconditions` that rule it in or out (a new property goes in `kb/core/nouns.yaml`, a new principle in `kb/general/principles.yaml`, or in `kb/general/<rule>/` when it is a law of physics, chemistry, biology or behaviour);
- `costs` for time, memory and accuracy, each with a basis: `derived` with its derivation, `cited` with its source, `illustrative` otherwise, `data_dependent` for an accuracy only the data decide; never `measured` without the bench;
- `requires` (principles), `guarantees`, `sources` (published work by others that you looked up and read, never our own pages; `unsourced` with the reason where there is none).

**Done when** `pixi run python -m geokb select --sentence <id>` gives the plan the source used, and every rival's verdict has the reason the source would give.

## 6. Look for it in GeoStack

Search the libraries at the commits geostack pins (`git -C ../geostack ls-tree HEAD references/<layer>/<lib>`) for the method's names and equations. Found: an implementation record, `status: read`, with file, name and line, and `differs` saying honestly where the code departs from the entry. Not found: `status: not_found` with what was searched where. A bug met on the way is an issue on that library (ask for repository access if needed), cited in `differs`.

**Done when** every new strategy has a record, and every doubt about the code is either in `differs` or an issue.

## 7. Test it and close the case

- A sentence test (`tests/test_<batch>.py`, like `tests/test_intake_gaps.py`): each sentence joins and selects its plan, and one test per rival verdict that matters.
- The intake case: `reading:` the new sentence, `expect: passes` and the `lookup:` hits; the near misses, with their questions, go under `near_misses:` on the new sentence.
- Tests that list every candidate of a verb (`grep -rn "wrong_answer" tests`) gain the new rival with a comment.

**Done when** `pixi run check` passes.

## 8. Regenerate and recount

```bash
pixi run kb-validate && pixi run kb-render
pixi run python -c "from pathlib import Path; from geokb._src import entries, browse, evidence; kb = entries.load(Path('kb')); import collections; print(len(kb), {p: len(entries.by_part(kb, p)) for p in ('strategy', 'noun', 'verb', 'property', 'sentence')}); print(collections.Counter(c['source'] for c in browse.claims(kb, evidence.load(Path('evidence'))))); print(sum(1 for v in browse.attestations(kb).values() if v))"
```

Update the counts the docs type by hand: the design page (batches table, the four books, what exists, the milestone line), the hub (count and the application's row), the worked sentences page (a section for the new sentences), `README.md` and `docs/api/reference.md`.

**Done when** every count in those files matches the command's output, and the design page's next steps say what was filled.
