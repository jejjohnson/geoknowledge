---
title: "Browsing views"
subtitle: "Knowledge base · proposal · 13 December 2026"
short_title: "Views"
label: "design-knowledge-base-views"
description: "Seven views computed from the four books (Thesaurus, Field Guide, Concordance, Usage Guide, Rosetta Stone, Phrasebook, Atlas and Syllabus): a review of the proposal and the design to build them."
date: "2026-12-13"
---

This page reviews seven derived views proposed by Gemini, and designs how to build them. Each view's section says so when it is built, and from then on describes the view as it is.

The four books (Grammar, Dictionary, Literature, Encyclopedia) hold what is authored.
The views below are computed from them, never authored, so they add no second source of truth.
The first part reviews the proposal against the entries; the second says, for each view, what the foundation gives, what it cannot yet say, and the change that would let it.

## Review of the proposal

### Verdict

All seven views make sense and can be built. Four can start on the foundation as it stands; every one needs some foundation change to be whole, and eleven changes (F1 to F11, [Design](#design-knowledge-base-views-design)) cover them all.

The framing is right and fits the design: each view is a query over the four primary books, never authored, so it adds no second source of truth (rule 10, "pages are generated"). What each needs from the foundation:

- **Thesaurus:** computable now from verbs, moods, preconditions and contracts; whole once requirements are a closed list (F2), contracts can be shared by name (F5) and scale variants are one entry (F10).
- **Usage Guide:** computable now from `hides`, `differs`, `reveals` and caveats; whole once near misses live in `kb/` (F1) and verdicts carry a cause (F4).
- **Concordance and collocations:** need `references()` to return each use with its role, and parses walked as trees rather than flattened (F3).
- **Field Guide:** a first key after F4 and a check that cost symbols are bound (F11); whole after F2 and sensitivity and quality as criteria (F6).
- **Atlas and Syllabus:** the Atlas is computable now; the Syllabus needs prerequisites among principles (F7).
- **Rosetta Stone:** needs the notation as an entry, with a glossary of bindings and the notation named on each code link (F8).
- **Phrasebook:** binding idioms are computable now from the 262 bindings; chain idioms need a phrase, a recipe written on noun kinds (F9).

### What Gemini proposes

Seven derived books over the four primary ones, grouped by how a reader comes in: by similarity, by usage or by a decision. Each is meant to be computed from entries that already exist, and its empty spots become findings for the knowledge base.

| Book | The reader's question | Computed from |
| --- | --- | --- |
| Thesaurus | What is like X, and what tells them apart? | verb, mood, preconditions, steps, principles |
| Field Guide | I know my constraints; which method fits? | question kind, biting properties, cost cliffs |
| Concordance and collocations | Where is X used, and what keeps appearing next to it? | sentences, their parses and selection results |
| Usage Guide | What does X hide, and how does it fail? | `hides`, rejected readings, `differs`, caveats |
| Rosetta Stone | How is X written in another notation or at another scale? | `notations`, `scales`, implementation links |
| Phrasebook | What are the standard two- and three-step idioms? | recurring sub-chains in the literature |
| Atlas and Syllabus | What does the whole terrain look like, and in what order do I learn it? | `requires`, `layer`, reuse across applications |

Gemini also proposes one similarity score for the Thesaurus, a weighted sum of overlaps in steps, principles, verb and preconditions.

### Checked against the knowledge base

Gemini's figures are close but come from an older snapshot, and three of its assumptions about the data do not hold: rejected readings are rare, `differs` lives on links not methods, and few methods list their steps.

| Gemini says | Measured at a972803 | What it changes |
| --- | --- | --- |
| 130 parsed sentences, 1,355 entries | 132 sentences, 1,376 entries | nothing |
| 82 % of verdicts are wrong answers | true, but because every method of a clause's verb is a candidate and the question kind rules most out | it argues for keeping wrong answers as the Usage Guide's "why not" record |
| 61 shared hubs | 61 of 208 general strategies serve two or more applications | nothing; `geokb reuse` already counts it |
| 46 strategies missing from the stack | 46 of the 161 strategies a course teaches have no code in the stack | nothing |
| Rejected parses as a source of pitfalls | 2 rejected readings stored, against 135 accepted; the near misses are in the 8 intake cases under `tests/intake/` | the Usage Guide needs near misses stored as rejected readings |
| Each strategy's `differs` note | `differs` is on 166 implementation links, none on strategies | the Usage Guide reads it from the links |
| Similarity from shared steps | 30 of 214 strategies list steps; 109 list principles they require | weight principles and contracts, not steps |
| Splits on biting properties | 67 of 234 moods carry preconditions | the Field Guide splits mostly on question kind and cost |
| Recurring sub-chains | the best plans hold 42 adjacent pairs of methods; 1 pair recurs in two sentences | chain collocations stay few until longer sentences arrive |

### How full each view would be today

How much a view shows depends on content, which grows with use; this is what each would show on today's entries, and what its blanks would ask us to write. It is not a reason to build a view or not.

| View | What it would show today | What its blanks ask for |
| --- | --- | --- |
| Thesaurus | 53 groups of rivals, 97 mood pairs: 43 differ by one precondition, 31 by none (28 pairs of methods, 16 with the same contract too) | a property, a quality criterion or grounded costs for each of the 16 |
| Usage Guide | `hides` on all 214 strategies, `differs` on 166 links, 22 of 130 plans with a cost used beyond its timed sizes, 2 rejected readings | near misses stored as rejected readings (14 in the intake cases) |
| Concordance | uses of every entry; 120 nouns counted unused, of which 97 are parts of compounds, 19 general kinds and 4 true orphans | attestations for the orphans (rule 11) |
| Collocations | 26 sentences of two or more clauses; one adjacent pair of methods recurs | longer sentences, from papers and real requests |
| Field Guide | 67 of 234 moods have preconditions, so many keys stop after the answer kind and cost | properties that bite where rivals split |
| Atlas and Syllabus | 61 of 208 general strategies serve two or more applications; 25 principles, 109 strategies listing them | the order between principles |
| Rosetta Stone | `tex` on 214, `numpy` 110, `scipy` 35, `sql` 23, `jax` 7; scales `in_memory` 113, `at_rest` 15, `distributed` 7 | JAX forms: the stack's own notation is the least written |
| Phrasebook | 14 lifted bindings, 7 grouped, 211 with dim symbols | chain idioms, once phrases exist |

### What the first fill already shows

The **Thesaurus's minimal pairs** are what a consultant needs: what flips the choice. Examples from the scan: binary search and the as-of join differ on `sorted_input`; f-plane and blended beta-plane geostrophy on `away_from_equator`; a random holdout and a cloud-shaped holdout on `missing_at_random`; the bootstrap and posterior sampling on `stationary`.

Its **16 unseparated pairs are the work list (the design below files each one)**. Some are honest cost trade-offs (direct against FFT convolution, an exact against a sketched distinct count). Others look like a property we have not written: the IME flux and the cross-sectional flux answer the same question with the same preconditions, yet they assume different things about the wind and the plume.

The **Usage Guide** is a pure gathering of fields already written, so it costs a page and no new entries. It becomes much stronger once intake near misses are stored as rejected readings, which also makes the intake cases part of the literature rather than only tests.

### What I would change in the framing

- **Call them views or indexes, not lenses.** geoknowledge already has five lenses, and the design already calls a computed page a view (the Views table in the knowledge base design).
- **No single similarity score.** The weights in Gemini's formula would be chosen by hand, and one number hides which axis matched. Rank within each relation and show the badge: minimal pair, told apart by contract, unseparated, near rival, alias, shares principles.
- **A Phrasebook needs phrases the grammar can say.** Lifting over a draw dim, scattering a grouped result back and gathering after "for each" are rows of the Gaps table; once they are grammar and a phrase can be stored (F9), the Phrasebook lists them with their uses rather than holding them itself.
- **The Field Guide is selection drawn as a tree.** Its questions are the ones `check` asks, in the order selection judges, so a key per verb is rendered from the entries, never authored.
- **Every view reports its own blanks.** A pair the Thesaurus cannot separate, a Rosetta cell with no form, a key that stops after one question: each is a finding for the improvement loop, which is how the views help collect content as well as organise it.
- **Tabs of the Lexicon, not separate apps.** The Lexicon is already one page regenerated at every docs build. The Field Guide could also become its own app, as a front end to `decipher`.

### Order of work

Three phases, by the foundation changes each needs: A needs none (Thesaurus, Atlas, the Usage Guide's existing fields, binding idioms); B needs six small changes; C needs four decisions first. The foundation check, the changes, a design per view and the decisions are in [the design below](#design-knowledge-base-views-design).

### How the numbers were measured

One read-only script over `kb/` at geoknowledge commit a972803, using `geokb`'s own loader and selection; nothing was written to the repository.

- **Rivals:** strategies that share a verb, a question kind and a requirement in `satisfies`; a minimal pair differs in exactly one precondition.
- **Clauses per sentence:** the first accepted parse of each sentence, flattened with `entries.flatten` (1 clause: 106, 2: 15, 3: 7, 4: 2, 5: 2).
- **Adjacent pairs:** consecutive methods in each sentence's best plan from `selection.select_sentence`.
- **Field counts:** strategies with a non-empty field; `differs` counted on implementation entries.
- **From the design page:** the 61 of 208 shared strategies, the 46 of 161 taught strategies not in the stack, and the 82 % wrong answers.

Source: Gemini's note as pasted in chat, 13 Dec 2026.

(design-knowledge-base-views-design)=
## Design

All seven views are possible and worth building. Five can be computed from the foundation as it stands, with small changes; the Rosetta Stone and the Phrasebook's chains need a change to the foundation first. This part says, for each view, what the foundation already gives, what it cannot yet say, and the change that would let it. How full each view is depends on content, which grows with use; that is noted, not counted against a view. Counts are from geoknowledge at a972803, before any view was built; a built view's section gives its own.

### Rests on

Most of what these views need is already written into the design pages; the views mostly render records the design asked to keep, and close gaps it already named.

| Part of the design | What it already says | What it gives the new views |
| --- | --- | --- |
| Four books | the literature is a treebank: every text carries its analysis | misreadings belong in the literature, beside the reading they are not |
| Selection | "the rejected rows are kept: they become the edge-case lessons in a course and the trade-off record in a design review" | the Usage Guide is that record; the Thesaurus is the trade-off |
| Selection | a stored parse marked rejected must keep failing, and a test checks it | the same rule, applied to near misses moved into `kb/` |
| Rules against bloat, 3 | one word, many aliases | the Thesaurus's alias badge (112 strategies carry aliases) |
| Rules against bloat, 7 | scale is an adverb | `distributed_mean` and `sample_mean` are an unseparated pair that rule 7 says should be one entry |
| Rules against bloat, 8 | properties must bite | an unseparated pair with no cost difference is a property not yet written |
| Rules against bloat, 10 and 11 | pages are generated; no entry without an attestation | every view is a query; the Concordance shows attestation for every part, not only strategies |
| Entry format | `hides` on strategies, `differs` on implementation links, `reveals` on principles | the Usage Guide's three sources: 214, 166 and 25 entries |
| Continuous improvement | "a strategy nothing ever rejects" signals a property or mood that is too coarse | the Thesaurus's work list is that signal, computed |
| Views | Course page, Decision record and Gap report are planned and not built | the Thesaurus and Usage Guide feed the Gap report; the Course page is the Syllabus |
| Gaps | requirements are free text; quality criteria nobody states; ungrounded claims that decide; wrong answers by the dozen | each unseparated pair lands on one of these rows (Thesaurus) |
| Intake | near misses in `tests/intake/` must raise a named question | the misreadings to store (F1) |
| Lexicon | one page, a tab per book; the Grammar tab already lists each property with who needs and who declares it | the new views are Lexicon tabs, built in `browse.py` |
| Open questions | where bindings live; how a sentence asks for a sensitivity; stating shared preconditions once | what the Rosetta Stone and the Field Guide wait on |

### Foundation check

Every view is a query over entries, so the question for each is what the entries let it ask. The foundation already carries most of it; the gaps are a handful of things the schema, the grammar or `geokb` cannot yet express.

| View | The foundation already gives | What it cannot yet say | Changes |
| --- | --- | --- | --- |
| Thesaurus | verb, moods with preconditions, contracts, aliases (112), `requires` (109) | that two requirements mean the same (149 free-text strings); that two contracts are one contract; that two entries are one method at two scales | F2, F5, F10 |
| Usage Guide | `hides` (214), `differs` (166 links), `reveals` (25 principles), rejected parses, verdicts, extrapolated-cost caveats | near misses, which live outside `kb/`; why a method was ruled out, as a cause rather than a sentence of text | F1, F4 |
| Concordance and collocations | `points_at` and `pointed_at_by`, `attested_by`, selection per strategy per sentence, the Grammar board | the role a word plays where it is used; a sentence's declared properties as uses (no property is reached from a sentence through `references()`, 0 of 40); a parse's `for each` and `group by` structure, which `flatten` drops | F3 |
| Field Guide | question kinds, requirements, preconditions with who needs and who declares them, costs per platform, the questions `check` asks | when two requirements are one; a detector's sensitivity; quality such as order or stability; where a cost crossover falls, since a cost's symbols are not checked against the bindings | F2, F4, F6, F11 |
| Atlas and Syllabus | layers, applications, the reuse report, rungs, `steps` (30), compound nouns' `parts` (103 nouns are parts), `requires`, course chapters | which principle comes before which (a principle has only `statement` and `reveals`) | F7 |
| Rosetta Stone | `notations` on 214 strategies under 32 keys, `scales` on 120, 240 implementation links | what a notation is (the keys mix languages such as `numpy` and `sql`, libraries such as `lineax` and `plumax`, and dialects such as `sql_rollup`); how a noun is typed in each notation; which notation a linked function is written in; which translations were checked against each other | F8, F10 |
| Phrasebook | 262 bindings: 211 with `dims`, 14 with `lifted_over` (over draws 3, cells 3, members 2, patches 2, four others), 7 `grouped` | a reusable chain of clauses on its own ("a recipe of recipes is a recipe" has never been used, and all 179 clauses are domain-layer); the draw dim, scattering back and gathering after "for each" as grammar rather than convention | F9 |

The binding idioms (lift a point method over draws to get an interval, group by a calendar key, lift over cells) can be listed today; chain idioms need F9.

### Foundation changes

Eleven changes cover every view, and each closes a row the design already has open; four of them are decisions before they are code.

| Change | What it adds | Unlocks | Design row it closes | Kind |
| --- | --- | --- | --- | --- |
| F1 | near misses stored on their sentence | Usage Guide | Intake; Selection's rule that a rejected reading keeps failing | small |
| F2 | requirements as a closed list, like verbs | Thesaurus, Field Guide | Gaps: requirements | decision, then a review of 149 strings |
| F3 | `references()` returns each id with its role; parses are walked as trees, not flattened | Concordance and collocations, Atlas | Rules against bloat 11 (attestation) | small |
| F4 | a cause on every verdict: the missing mood, the failed precondition, the unbound slot or the budget | Usage Guide, Field Guide | Gaps: wrong answers by the dozen | small; `Verdict.undeclared` already does it for one kind |
| F5 | a named contract several strategies point to | Thesaurus | Gaps: shared contracts; bindings repeated between applications | medium |
| F6 | sensitivity and quality (order, stability, approximation) as criteria a strategy declares and a sentence budgets | Field Guide, Thesaurus | Open question: sensitivity; Gaps: quality criteria nobody states | decision |
| F7 | `requires` on principles | Syllabus | Views: Course page | small schema |
| F8 | a notation as an entry (language, library, the scale it serves), a glossary of bindings per notation, `notation` on implementation links, checked translations recorded | Rosetta Stone | Open question: where bindings live; Languages: translations are checked, not trusted; Gaps: a notation that changes the cost | decision, then medium |
| F9 | a phrase: a recipe at the general layer whose slots are noun kinds, usable inside a sentence | Phrasebook | Syntax rule 2 (a recipe of recipes); Gaps: nested recipes, the draw dim, scattering back, gathering | decision, then medium |
| F10 | scale variants as one entry with scale adverbs | Thesaurus, Rosetta Stone | Rules against bloat 7 | small (one pair known) |
| F11 | every cost's symbols checked against the clause's bindings | Field Guide | Gaps: a size a measured form needs and a clause does not bind | small |

### Order of work

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" aria-label="Order of work for the views" style="max-width: 600px"><div class="gs-step gs-step-assemble"><span class="gs-name">A · no change needed</span><span class="gs-q">can start at once</span><span class="gs-libs">Thesaurus · Atlas · Usage Guide, in part · Phrasebook, in part: binding idioms</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-data"><span class="gs-name">B · small changes: F1, F3, F4, F7, F10, F11</span><span class="gs-q">independent of each other</span><span class="gs-libs">Usage Guide, whole · Concordance · Collocations · Syllabus · Field Guide, first key</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe gs-step-dashed"><span class="gs-name">C · decide, then build: F2, F5, F6, F8, F9</span><span class="gs-q">each begins with a decision (D5 to D8)</span><span class="gs-libs">Thesaurus, whole · Field Guide, whole · Rosetta Stone · Phrasebook, whole</span></div></div>

:::{div}
:class: gs-figcap
Phase A needs nothing new from the foundation, phase B six small and independent changes, and phase C a decision each before it is built (dashed).
:::
::::

Phase A needs no change to the foundation, so it can start at once. Phase B's six changes are small and independent of each other. Phase C's five begin with a decision each (D5 to D8 below), which is why they come last, not because their views matter less.

### F1: misreadings in the literature (for the Usage Guide)

Move each intake case's near misses onto the sentence it reads as, so the literature holds both kinds of "why not" and the Usage Guide can read them from `kb/`.

The literature has two kinds of wrong reading, and today they live in different places:

| Kind | What is wrong | Where it lives today | How many |
| --- | --- | --- | --- |
| Rejected parse | the wrong chain of clauses ("is there a plume" read as "is the flux above zero") | `parses:` of the sentence, `status: rejected` with a `reason` | 2, in two methane sentences |
| Near miss | the right chain with a fact missing (no detection curve given; nobody said whether it is known) | `near_misses:` of an intake case, as `why`, `remove`, `change` and `asks` | 14, in the 8 cases |

A near miss says nothing about the person's loose words: it removes a field from the reading and names the question the check must ask. It is a fact about the sentence, so it belongs on the sentence; the request, the lookup expectation and the outcome stay in the case. All eight cases read as a stored sentence, so every near miss has a home.

```yaml
# kb/domain/geoscience/methane/sentences/estimate_annual_emissions_from_overpasses.yaml
near_misses:
  - why: no detection curve, so a pass with nothing seen cannot be weighed
    remove: [given.detection_probability_curve]
    asks: [given, detection_probability_curve]
  - why: nobody said whether the satellites' chance of seeing a plume is known
    remove: [declares.detection_probability_known]
    asks: [property, detection_probability_known]
```

**Needs.**

- The sentence schema in `validate.py` gains `near_misses` (each `remove` path must exist in the sentence; `asks` names a question kind and an entry).
- `near_miss()` moves from `tests/test_intake_cases.py` into `geokb._src.check`, so the package and the tests apply a miss the same way.
- `tests/test_intake_cases.py` reads the misses from the sentence; a new test runs every stored near miss, as the rejected parses' test does: a miss must keep raising its question.
- The `paper-to-case` and `decipher` skills write near misses into the sentence, not the case.

**Done when** the 14 near misses are on their sentences, the cases hold none, and the suite passes.

### Thesaurus

For each strategy, list its neighbours by kind of likeness and name what tells them apart; the pairs nothing tells apart become a list that only shrinks, like `tests/ungrounded_claims.yaml`.

**Relations, strongest first.** No single score: each neighbour carries the relation that matched and what differs.

| Relation | Defined as | Count today |
| --- | --- | --- |
| Minimal pair | rivals (same verb, question kind and requirement) whose preconditions differ in one property | 43 mood pairs |
| Told apart by contract | rivals with the same preconditions whose inputs or outputs differ, so selection's `unbound` verdict separates them | 12 method pairs |
| Unseparated | rivals with the same preconditions and the same contract: only cost can choose | 16 method pairs |
| Near rival | same verb and question kind, a different requirement | 34 of 62 verb and question groups use more than one requirement |
| Alias | another name for the same entry (rule 3) | 112 strategies carry aliases |
| Shares principles | the same entries in `requires` | 109 strategies list principles |

The review tab's 31 unseparated pairs count one per shared mood; as pairs of methods they are 28, of which 12 the contract already tells apart.

**The 16 that nothing tells apart**, each landing on a row of the design (my first reading; each needs a look):

| Class | Pairs | Examples | Design row | What resolves it |
| --- | --- | --- | --- | --- |
| Cost or accuracy trade-off | 9 (7 with an ungrounded claim) | direct and FFT convolution; Cholesky and conjugate gradients; exact and sketched distinct count; optimal interpolation and its local version | Gaps: ungrounded claims that decide | ground both sides' claims; the pair stays, marked as a trade-off |
| Quality nobody states | 4 | explicit Euler and Runge-Kutta; Lie-Trotter and operator splitting; posterior sampling and variational inference; Tikhonov and truncated SVD | Gaps: quality criteria nobody states | declare order, stability or approximation quality where the pair differs |
| Property not yet written | 2 | IME flux and cross-sectional flux; GEV and GPD-Poisson return periods | Rules against bloat 8; Continuous improvement | a property that bites, declared by the sentences that need it |
| Sensitivity | 1 | connected-excess and peak-exceedance detection tests | Open question: how a sentence asks for a sensitivity; Selection: what it still cannot do | a sensitivity budget |

One of the nine is also a rule 7 finding: `distributed_mean` and `sample_mean` should be one entry with a scale adverb.

**Near rivals depend on the requirements gap.** There are 149 distinct requirement strings across 234 moods, written as free text, so two moods that mean the same thing do not count as rivals. The Thesaurus shows near rivals so a reader can spot them, and each one it shows is a candidate for the closed list of requirements the Gaps table proposes.

```python
# proposed: geokb/_src/thesaurus.py

@dataclasses.dataclass(frozen=True)
class Neighbour:
    """Another strategy like this one, how, and what tells them apart."""

    other: str
    # minimal_pair | contract | unseparated | near_rival | alias | shares_principles
    relation: str
    # the property, input or requirement that differs; empty when nothing does
    differs_on: tuple[str, ...]


def neighbours(knowledge_base: KnowledgeBase, strategy: str) -> list[Neighbour]:
    """Every neighbour of a strategy, strongest relation first, then by id."""


def unseparated(knowledge_base: KnowledgeBase) -> list[tuple[str, str]]:
    """Pairs of rivals with the same preconditions and the same contract."""
```

**Needs.**

- `geokb/_src/thesaurus.py` with the two functions above, and their doctests.
- `tests/unseparated_rivals.yaml` in two lists: `trade_offs` (pairs that stay, whose claims must be grounded or in `ungrounded_claims.yaml`) and `to_separate` (the other seven, a list that only shrinks). A test fails on a new pair and on one that is no longer unseparated.
- `browse.py` adds each strategy's neighbours to its record, and a Thesaurus tab groups rivals by verb with their badges.

**Done when** every strategy page in the Lexicon shows its neighbours, the 16 pairs are filed in the two lists, and the suite passes.

### Usage Guide

Gather, per strategy, everything the knowledge base already says about how it misleads or fails, from six fields that live on four kinds of entry. It needs no new entries; F1 gives it the near misses, and F4 lets it group the "why not" lines by cause.

| Section | Read from | Count today |
| --- | --- | --- |
| What the name hides | `hides` on the strategy | 214 of 214 |
| How the code differs | `differs` on its implementation links | 166 links |
| Misreadings | rejected parses (`reason`) and near misses (`why`, `asks`) of the sentences whose clauses it can serve | 2 + 14 after step 1 |
| Why not here | its `wrong_answer`, `undetermined` and `unbound` verdicts with their `reason`, grouped by reason | 82 % of all verdicts are wrong answers |
| Caveats | measured costs a plan uses beyond the sizes the bench timed (`selection.extrapolated`), and bench caveats from `exercised_in` | 22 of 130 chosen plans |
| Principles at risk | `reveals` of each principle the strategy `requires`: what its absence looks like from outside | 25 of 25 principles |

**It answers the gap "Wrong answers by the dozen".** The gap proposes keeping wrong answers as the "why not" record and hiding them on the pages. The Usage Guide is where the record goes, grouped by reason so 82 % of verdicts collapse to a few lines per strategy; the Literature tab can then show admitted methods only.

```python
# proposed: geokb/_src/usage.py

@dataclasses.dataclass(frozen=True)
class Usage:
    """How one strategy misleads or fails, from what the entries already say."""

    strategy: str
    hides: str
    # (implementation id, differs text)
    differs: tuple[tuple[str, str], ...]
    # (sentence, parse or near miss, why)
    misreadings: tuple[tuple[str, str, str], ...]
    # reason -> the clauses where selection gave it
    why_not: dict[str, tuple[str, ...]]
    caveats: tuple[str, ...]
    # (principle, reveals)
    at_risk: tuple[tuple[str, str], ...]


def usage(knowledge_base: KnowledgeBase, strategy: str, bench: dict[str, Entry]) -> Usage:
    """Gather the six sections for one strategy."""
```

**Needs.**

- `geokb/_src/usage.py`, reusing `selection.select_sentence` and `selection.extrapolated`; nothing recomputed by hand.
- Selection runs once per sentence for the whole page: the strategy pages already call it per strategy (`render._uses`), so both should share one pass.
- A Usage tab in the Lexicon, grouped by verb, and a section on each strategy page.

**Done when** each strategy page shows its six sections, and a test checks that a strategy's "why not" lines add up to its verdicts.

### Concordance and collocations

:::{note} Built 15 December 2026
`geokb._src.concordance` ([#45](https://github.com/jejjohnson/geoknowledge/issues/45)); in the Lexicon under Literature → Concordance, and on every noun, verb, property and clause page.
:::

Every noun, verb and property has the "used in" list strategies already had, with the role it plays, and attestation is counted from that list rather than from the clause fields alone.

**Concordance.** `concordance(knowledge_base, name)` returns lines of `(entry, clause, role)`. The roles are those of `validate.uses` (F3) and two more that no reference rule checks: `precondition`, a property a mood needs, and `has`, a property a noun holds. A use inside a clause is shown in each sentence that reads through that clause, as `(sentence, clause, role)`; a clause no sentence reads, and every other use, is `(entry, "", role)`. Rejected parses are left out: they are misreadings, not uses.

| Part | Roles a line names |
| --- | --- |
| Noun | input, output or given of a clause; supplied by a sentence; part of a compound; the kind of another noun; grouped by in a clause |
| Verb | the verb of a clause or a strategy; the kind of a narrower verb |
| Property | declared by a sentence; needed by a mood's precondition; held by a noun; asked about by a near miss |

**Collocations.** `collocations(knowledge_base, name)` counts, over every accepted reading of every sentence, nouns in the same clause, the verbs whose clauses take a noun, the nouns a verb's clauses take, are given and give, properties declared by the same sentence, and the runs of two or three clauses a clause is in. A run never crosses a `for each` or `group by` phrase: the parse is walked as a tree (`entries.walk`), and a phrase's clauses make runs of their own.

**Attestation.** The Grammar board counts a word as in use when the concordance has a line for it. Of 507 nouns, 42 verbs and 44 properties, four nouns are unused: `gaussian_field_estimate`, `graph`, `tree` and `valued_point_set`, the true orphans, listed in `tests/unattested_words.yaml` as candidates under rule 11 (a list that only shrinks). The properties the board once counted as unused (`frame`, `grid`, `units`) are held by nouns.

**Tested** (`tests/test_concordance.py`): the unused words are exactly the listed ones; every property a sentence declares has a `declares` line; a clause's uses appear in every sentence that reads through it; no run crosses a phrase; a noun's verb counts add up to the clauses it is in; rejected readings are left out.

### Field Guide

For each verb, a key that walks a reader from what they know about their problem to the methods that fit, asking the questions selection would ask, in the order selection asks them.

**How the key is built.** Selection already judges in a fixed order (wrong answer, undetermined, unbound, infeasible), so the key branches in that order. Each branch is a question in the words `check` uses, and each leaf is a set of strategies with a link to their Usage Guide.

1. **What kind of answer?** The question kind (`point_value`, `distribution`, `element_set`, …).
2. **What must the answer be?** The requirement, among those the verb's strategies satisfy for that kind.
3. **What do you know about your data?** Each property a remaining mood's preconditions read, asked first where it splits the remaining strategies most evenly; the Grammar tab already lists who needs each property.
4. **What do you have?** The givens a strategy's contract needs and its rivals' do not (selection's `unbound`).
5. **How big, and on what?** Where two remaining rivals' costs cross on the reader's platform: the size at which one becomes cheaper, shown with each cost's basis.

**What the foundation gives.** Question kinds, moods with preconditions, properties with `needed_by` and `declared_by`, contracts, costs as expressions in size symbols, platforms with their rates, and `check`'s question kinds.

**What it lacks.** Step 2 branches on free text, so two requirements that mean the same make two branches (F2). A branch labelled by a cause needs verdicts that carry one (F4). Detectors cannot be split on sensitivity, nor steppers on order or stability, because no criterion holds them (F6). A crossover needs each cost's symbols to be bound by the clause, which the validator does not check (F11).

```python
# proposed: geokb/_src/field_guide.py

@dataclasses.dataclass(frozen=True)
class Branch:
    """One question of the key, and where each answer leads."""

    # answer_kind | requirement | property | given | size
    asks: str
    subject: str
    # each answer leads to another branch or to the strategies left
    answers: dict[str, "Branch | tuple[str, ...]"]


def key(knowledge_base: KnowledgeBase, verb: str, platform: str) -> Branch:
    """The key for one verb, built from the strategies that carry it or a narrower verb."""
```

**Done when** every verb has a key in the Lexicon, each leaf names the strategies selection would admit for that path, and a test checks a sample of paths against `select_clause` on a sentence built from the path's answers.

The key is also the one view that could be its own app: a front end to `decipher` that asks a person the key's questions before any agent runs.

### Atlas and Syllabus

The Atlas is the knowledge base seen whole, across and down; the Syllabus is the same graph put in an order a learner can follow. The Atlas needs only F3; the Syllabus needs F7.

**Atlas, across.** Entries by layer, the domain layer by application, and each general strategy by how many applications reach it: 61 of 208 serve two or more, 11 are reached by no plan (the reuse report, `geokb reuse`, already computes this). Beside it, the stack's coverage from the implementation links: 166 with code, 74 searched and not found.

**Atlas, down.** The design's Grain section already describes it: a sentence unfolds into clauses, a clause into the strategy chosen, a strategy into its `steps` down to primitives, and a noun into its `parts`. The Atlas draws that hierarchy and lets a reader zoom from an application to a primitive, or from a compound noun to its columns.

**Syllabus.** An order over the same graph, from three relations the entries already hold and one they do not:

| Relation | Means | In the foundation |
| --- | --- | --- |
| `steps` | learn the parts before the method built from them | yes, 30 strategies |
| `requires` | learn the principle before the method that needs it | yes, 109 strategies |
| `courses: {name, chapter}` | the order a course teaches in | yes, on the strategies courses teach |
| principle before principle | learn error propagation before sampling adequacy, say | no: a principle holds only `statement` and `reveals` (F7) |

Scoped to one course or knowledge area, the Syllabus is the Views table's Course page ("all words in one category, ordered by the principles they require, with sentences as exercises"); the sentences that use each word, from the Concordance, are its exercises.

```python
# proposed: geokb/_src/atlas.py

def atlas(knowledge_base: KnowledgeBase) -> dict[str, Any]:
    """Entries by layer and application, reuse of general strategies, and the grain tree."""


def syllabus(knowledge_base: KnowledgeBase, scope: str | None = None) -> list[list[str]]:
    """Entries in learning order, as layers of a topological sort; ties broken by chapter, then id."""
```

**Done when** the Lexicon has an Atlas tab across and down, and a Syllabus per course whose order a test checks is acyclic and respects every `steps` and `requires` edge.

### Rosetta Stone

Every strategy against every notation and scale, with each noun typed as that notation types it. The design's Languages section already describes it (one meaning, many forms; notation follows scale; translations are checked, not trusted); the foundation lacks the notation itself as something an entry can point at.

**What the foundation gives.** `notations` on all 214 strategies, `scales` on 120 (`in_memory` 113, `at_rest` 15, `distributed` 7), the stack's code through 240 implementation links, and two translations checked by the bench (the methane chain through radtrax and plumax, the sea level mapping through kernellib and gaussx).

**What it lacks (F8).**

| Missing | Today | Proposed |
| --- | --- | --- |
| What a notation is | 32 free keys that mix languages (`numpy`, `jax`, `sql`, `tex`), libraries (`lineax`, `optax`, `numpyro`, `plumax`, `scipy`, `xarray`) and dialects (`sql_rollup`) | a notation entry: its language, the libraries it may use, and the scale it serves; a strategy's keys must name one |
| How a noun is typed in it | nowhere; the open question proposes a glossary per notation | a glossary on the notation entry, one line per noun kind: a field as `Float[Array, "cell"]` in JAX, a table as rows in SQL, a scene as a 2-D `mdspan` in C++ |
| Which notation linked code is in | implementation links have repo, commit, symbols, status and `differs`, no notation | `notation` on each link, so plumax's function sits in the JAX column |
| Which translations agree | two, in geobench's tests, invisible to the knowledge base | `checked` on a notation of a strategy: against which other notation, by which test or bench file, at what tolerance |
| One method at two scales | `distributed_mean` and `sample_mean` are two entries | one entry with both scales (F10), each with its notation |

Grouping the 32 keys is a decision for review: one reading gives about six notations (TeX; NumPy with SciPy and the other array libraries; JAX with lineax, Optax and the stack's libraries; SQL with its rollup dialect; Dask for distributed; DVC for orchestration).

**The view.** A grid of strategies by notation, grouped by verb, that filters ("has a NumPy form and no JAX form") and opens to one strategy written in each notation side by side, its nouns typed from the glossaries, checked translations marked, and the linked code under its column. Scale is a second axis, so an in-memory lookup and its at-rest join sit in one row.

**Done when** every `notations` key names a notation entry, every implementation link names its notation, the glossaries cover the noun kinds the sentences use, and the Lexicon has the grid.

### Phrasebook

The patterns bigger than a method and smaller than a sentence, each with the sentences that use it. They come in two shapes, and the foundation already holds one of them.

**Binding idioms, today.** How a clause fits a method to its nouns is written in its bindings, so these patterns can be listed now from the 262 bindings: a point method lifted over `draw`, which turns a best estimate into an interval (the design's fourth rule of lifting); a method applied per group of a calendar key (`grouped`); a method lifted over cells, members or patches (`lifted_over`); a contract's dim symbols filled in (`dims`). Each pattern is shown with the clauses and applications that use it and the mood it changes.

**Chain idioms, after F9.** A run of clauses that recurs, such as retrieve, then convert units, then mask, cannot be named today: every one of the 179 clauses is written on a domain noun, and "a recipe of recipes is a recipe" has never been used. F9 adds a phrase: a general-layer recipe whose slots are noun kinds, which a sentence can use as one of its steps. Three conventions the Gaps table names become grammar in the same change, so the phrases that rely on them can be written down: the draw dim (mark a dim as a sample on the noun), scattering back (name the two ways a grouped result returns), and gathering after "for each".

```yaml
# proposed shape of a phrase (F9); names illustrative
id: interval_from_draws
layer: general
part: phrase
rung: recipe
summary: Turn a point answer into an interval by applying the method to every draw of a fitted model.
slots:
  data: <noun kind of the sample>
  fit: <draws of the parameters>
  answer: <the quantity asked, one per draw>
connective: then
clauses:
  - {verb: fit_distribution, input: data, output: fit}
  - {verb: summarise_distribution, input: fit, output: answer, lifted_over: [draw]}
answers: {question: distribution, requirement: calibrated_interval}
```

**How phrases enter.** The Concordance's collocations find runs of clauses that recur; review promotes one to a phrase on its second use, the rule words already follow (rules against bloat, 2).

**Done when** the Lexicon lists every binding idiom with its uses, phrases can be stored and used inside a sentence with their joins type-checked, and the Phrasebook shows both kinds together.

### Decisions to make before building

Nine choices shape the work, four of them foundation changes that need review before code; each has a recommendation, and none is settled until you say so.

| Decision | Options | Recommended | Why |
| --- | --- | --- | --- |
| D1. Where near misses live (F1) | on the sentence in `kb/`; in the intake case; both | on the sentence | they are facts about the sentence, the package reads only `kb/`, and the rejected-parse rule then covers them |
| D2. What counts as a rival | exact requirement match; same verb and question kind | exact match, with near rivals under their own badge, until F2 | the near rivals are the evidence F2's review needs |
| D3. Pairs only cost can choose | a trade-off that stays, with grounded claims; a pair to separate by a new property | trade-off, for the 9 cost pairs | rule 8 says a property must bite; one invented to split convolution from FFT convolution would not |
| D4. Where the views appear | Lexicon tabs and entry pages; also the generated strategy pages; separate apps | the Lexicon first; the Field Guide later as an app in front of `decipher` | the strategy pages are checked in CI, so each new section there is a large diff; the Lexicon is regenerated at every docs build |
| D5. Requirements (F2) | a closed list per question kind; one list for all; free text with declared synonyms | a closed list per question kind, built by merging the 149 strings | the question kind already scopes what a requirement can mean, and the Thesaurus's near rivals name the merges |
| D6. Sensitivity and quality (F6) | criteria declared on strategies and budgeted by sentences; properties instead | criteria, as the Gaps table proposes | they are things a method is judged on, not facts about the data; the closed list of criteria already names stability and robustness |
| D7. Notations (F8) | a new part, `notation`, like `platform`; a file of notations outside the parts | a new part | a strategy's keys, a link's notation and a glossary all need something to point at, and the validator checks only references to entries |
| D8. Phrases (F9) | a new part, `phrase`; the problem half of a sentence, once the Next steps item "split a sentence into the problem and a run of it" is done | the problem half: a problem written on noun kinds at the general layer is a phrase | it closes the "problem and run" gap in the same move and adds no part |
| D9. Where this design lives | this doc; a page in `docs/design/` with a row in the Views table | a design page, `knowledge_base_views.md`, when building starts | the design keeps one page per subject, and the Views table already lists views that are not built |
