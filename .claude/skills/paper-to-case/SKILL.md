---
name: paper-to-case
description: Turn a paper into an intake case — the request someone would have sent before knowing the method, the reading the paper's methods give, and the near misses the check must catch — and run it against the knowledge base. Use when given a paper (title, DOI, arXiv id or link) to test the knowledge base on, or when asked whether the knowledge base can say what a paper does.
---

# Paper to intake case

A paper is a request with a known answer: its methods section is the reading. The case keeps both, so the agent's half of intake (`decipher`) is tested on loose words with ground truth. The cases live in `tests/intake/`; `tests/test_intake_cases.py` runs them. Worked examples: `collazo_spain_extremes.yaml`, `east_annual_point_sources.yaml`.

Each step ends with a **done when**; do not start the next until it holds.

## 1. Find the paper, never recall it

1. Get its title, authors, venue, year and DOI (or arXiv id) from the publisher, arXiv, EarthArXiv or the DOI resolver. Google Scholar pages refuse robots: ask for the title or DOI instead.
2. Read the abstract and, where it is open, the methods. Note the data (instrument, period, size), the question, the method and anything it assumes.
3. Add the entry to `references.bib` with only the names and numbers the sources show; initials where a first name is not shown.

**Done when** every field of the bib entry and every fact you will use has a page you read behind it.

## 2. Split the paper into the parts of a sentence

Write down, in the paper's terms:

| Part | Ask | Becomes |
| --- | --- | --- |
| answer | a number, a map, a profile, an interval, a yes or no? | `question` (kind, requirement) |
| data | what was given to start from | `given` |
| limits | time, accuracy, machine | `budgets`, `platform` |
| facts | noise, linearity, representativeness, what is known | `declares` |
| method | what the paper did | the plan the reading should select |
| left out | what the paper sets aside or cannot do | `residue` |

**Done when** each row has an entry or an explicit "not said".

## 3. Write the request before the method

Write the request as the person with the problem would have sent it before reading the paper: their words, no method names, no numbers they would not know, one or two vague phrases ("give or take", "proper uncertainty"). Mark it `illustrative: true`.

**Done when** someone could send it, and it names no method or entry id.

## 4. Find the reading

```bash
pixi run python -m geokb lookup <the request> --part sentence --part clause --part strategy
```

- A stored sentence fits: the case's `reading:` is its id, and `candidate:` changes what the paper changes (`id`, `text`, `residue`, …).
- None fits: write the closest `candidate:` with the paper's own words for what is missing, and set `expect: gap`; the gap goes to `fill-gap`.

Record in `lookup:` the entries lookup finds from the request in its first ten that the reading uses; a miss is a finding, not a failure (say why in a comment).

**Done when** `pixi run python -m geokb check` on the reading gives what the case will expect: passes, or a gap whose blocking questions are all `unknown`; and the read-only `reading-reviewer` agent, given the request and the reading, finds no field that the request does not support. A field inherited from the stored sentence that the request does not state (a declared fact, a given, a size) goes into the request if the paper states it, or becomes a near miss if it decides the plan.

## 5. Name the near misses

Two or three, each one thing the paper needed that a hurried reading drops: a given (the detection curve, the warming covariate), a declared fact (the floats are representative), a budget, a step of the chain. Write each as `remove:` (dotted paths) or `change:`, with the question it must raise in `asks:`, under `near_misses:` on the sentence the case reads as (in `kb/`, not in the case): a near miss is a fact about the sentence, and `tests/test_near_misses.py` checks every stored one.

**Done when** each near miss fails the check with exactly its named question among the blocking ones.

## 6. Run and keep

```bash
pixi run test-fast tests/test_intake_cases.py
```

**Done when** it passes, and the case's comment at the top says what the paper did in one or two sentences with the bib key, so a reader need not open the paper to judge the case.
