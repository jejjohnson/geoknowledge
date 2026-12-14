---
name: decipher
description: Turn a loose request (a rambling, an email, a paper's abstract) into a sentence of the knowledge base, checked by geokb, asking the person only what the check cannot answer. Use when someone describes a geoscience problem in their own words and wants to know what to compute and how, or when asked to decipher, parse or turn a request or a paper into a sentence.
---

# Decipher a request

The request is loose; the knowledge base is not. You propose readings, and `geokb` checks them: every way a reading fails comes back as a question, and you ask the person only those. Your guesses are the fuzzy step; nothing you guess counts until the check passes. The design is the "Intake" section of `docs/design/knowledge_base.md`; the worked cases are `tests/intake/*.yaml`.

Two skills sit on either side: `paper-to-case` when the request is a paper (it writes the request and its known reading as a case), and `fill-gap` when the check finds words the knowledge base does not have. Each step below ends with a **done when**; do not start the next until it holds.

## 1. Read the request for its parts

Before any tool, write down, in the request's own words:

- what answer is wanted (a number, a map, a yes or no, a ranking, an interval);
- what they have (data, products, a model, a curve);
- limits they state (time, accuracy, where it runs);
- facts about the data they mention (noise, linearity, what is known);
- what they said that the problem does not need (it becomes `residue`).

A paper: use `paper-to-case`, which writes the request someone would have sent before knowing the method.

**Done when** each of the five has the request's words or "not said"; nothing in the list is yours.

## 2. Look up the words

```bash
pixi run python -m geokb lookup <the request> --part sentence --part clause --part strategy
pixi run python -m geokb lookup <a part's words> --part noun
```

Lookup scores entries by the rare words they share with the request; it finds sentences and clauses far more often than methods, since people name the problem and not the method (`tests/intake/`: the right sentence is in the first ten for each case that passes; the method often is not). Read the methods off the clauses, never the other way round. Look up the nouns of what they have separately.

**Done when** you have a stored sentence to start from, or the closest clauses and nouns and a note of what lookup found nothing for.

## 3. Write a candidate

Write one sentence in the knowledge base's YAML form to `.plans/<id>.yaml` (gitignored): `id`, `text` (the request restated plainly), `question`, `given`, `declares` (only what the request says), `residue`, `budgets` (with `time_seconds`), `platform`, `parses`. The closest stored sentence is the best start: copy it and change what the request changes. Use only ids the knowledge base has; where it has no word for something, keep the word the request used, so the check names it.

Never fill a gap with a guess: a budget, a declared property or a given the request did not state stays out, so the check asks for it.

**Done when** every field of the candidate traces to the request or to the sentence you started from, and the file loads (`python -c "import yaml; yaml.safe_load(open('.plans/<id>.yaml'))"`).

## 4. Check, then ask

```bash
pixi run python -m geokb check .plans/<id>.yaml
```

Each line is a question (`ask` blocks the plan, `note` does not). Fix what you can from the request itself: a `join` question that names the clause that would join, an `unknown` word whose suggestion is plainly what was meant. Ask the person the rest, all blocking ones together (AskUserQuestion, one question per line, in their words, not the entry ids), then the notes in one line. Write their answers into the candidate and check again. Stop when it passes.

**Done when** the check passes, or every blocking question left is `unknown` with no suggestion that fits (a gap: go to step 5), or the person cannot answer (say which question stopped it).

### 4b. Review the reading

The check proves the candidate fits the knowledge base, not that it fits the person. Run the read-only `reading-reviewer` agent (`.claude/agents/reading-reviewer.md`) with the request, the candidate, the person's answers and the stored sentence you started from. It traces every field to the request, an answer or the stored sentence, and flags what was assumed or dropped. Ask the person about each assumed field that decides the plan; move dropped claims to `residue` or into a field.

**Done when** the reviewer's verdict is **faithful**, or every remaining finding is one the person accepted, said in your report.

## 5. Say what came out

- **Passes:** the sentence in one line, the plan selection chose with its time and error, the caveats beside it, and the alternatives the sentence lists.
- **A gap:** the words the knowledge base lacks (the `unknown` questions that no suggestion answers). That is a finding, not a failure: name the entries it would need (a noun, a clause, a strategy) and the source that attests them, and fill it with `fill-gap` when the source is in hand. `tests/intake/sauzede_poc_profiles.yaml` and `laparra_information_measures.yaml` were two, filled on 12 Dec 2026.

**Done when** the person has the plan or the gap in their words, with what was assumed and what is set aside.

## 6. Keep the case

When a request was worth deciphering, add it to `tests/intake/` as a case: the request (marked `illustrative: true` if you wrote it), its source, the reading (`reading:` a stored sentence plus `candidate:` changes, or a whole `candidate:`), `expect: passes` or `gap` with its `asks`, what `lookup` finds from the request, and a near miss or two with the question each must raise, stored under `near_misses:` on the reading's sentence in `kb/` (the case holds none). `pixi run test-fast tests/test_intake_cases.py tests/test_near_misses.py` checks them.

**Done when** the case passes the test, and its near misses each raise their named question.
