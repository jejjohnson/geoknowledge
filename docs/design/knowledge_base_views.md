---
title: "Browsing views"
subtitle: "Knowledge base · design · built 15 December 2026"
short_title: "Views"
label: "design-knowledge-base-views"
description: "Seven views computed from the four books (Thesaurus, Field Guide, Concordance, Usage Guide, Rosetta Stone, Phrasebook, Atlas and Syllabus): a review of the proposal and the design to build them."
date: "2026-12-13"
---

This page reviews seven derived views proposed by Gemini, and designs how to build them. Each view's section says so when it is built, and from then on describes the view as it is.

:::{note} Built 15 December 2026
All seven views are in the Lexicon, with an eighth beside the Thesaurus: the Thesaurus and the unseparated rivals and the Rosetta Stone under Dictionary, the Usage Guide and the Field Guide under Encyclopedia, the Phrasebook, the Atlas and the Syllabus under Grammar, and the Concordance under Literature ([#50](https://github.com/jejjohnson/geoknowledge/issues/50)). The foundation changes they waited on are built too: closed requirements (F2), named contracts (F5), and sensitivity and approximation as criteria (F6). One stays open by its own decision: stored phrases (F9, [#42](https://github.com/jejjohnson/geoknowledge/issues/42)) wait on a chain of clauses written twice, and the Phrasebook's chain idioms are where that second use will show. The review below is kept as it was written; the sections after it describe what was built.
:::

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
| F2 | requirements as a closed list, like verbs (built 15 Dec 2026: 170 entries, [#39](https://github.com/jejjohnson/geoknowledge/issues/39)) | Thesaurus, Field Guide | Gaps: requirements | decision, then a review of 149 strings |
| F3 | `references()` returns each id with its role; parses are walked as trees, not flattened | Concordance and collocations, Atlas | Rules against bloat 11 (attestation) | small |
| F4 | a cause on every verdict: the missing mood, the failed precondition, the unbound slot or the budget | Usage Guide, Field Guide | Gaps: wrong answers by the dozen | small; `Verdict.undeclared` already does it for one kind |
| F5 | a named contract several strategies point to (built 15 Dec 2026, [#40](https://github.com/jejjohnson/geoknowledge/issues/40)) | Thesaurus | Gaps: shared contracts; bindings repeated between applications | medium |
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

:::{note} Built 15 December 2026
`geokb._src.thesaurus` ([#43](https://github.com/jejjohnson/geoknowledge/issues/43)); in the Lexicon under Dictionary → Thesaurus, and as "Neighbours" on every method's page. The unseparated pairs are filed in `tests/unseparated_rivals.yaml`.
:::

For each strategy, its neighbours by kind of likeness and what tells them apart; the pairs nothing tells apart are a list that only shrinks, like `tests/ungrounded_claims.yaml`.

**Relations.** No single score: each neighbour carries the closest relation it has and what differs. Two strategies are rivals when they share a mood (the same verb, question kind and requirement); rivals that share several moods are judged by the closest.

| Relation | Defined as | Neighbour pairs |
| --- | --- | --- |
| Minimal pair | rivals whose preconditions differ in one property | 43 |
| Several preconditions | rivals whose preconditions differ in more than one | 22 |
| Told apart by contract | rivals with the same preconditions whose inputs or outputs differ, so selection's `unbound` verdict separates them | 12 |
| Unseparated | rivals with the same preconditions and the same contract: only cost can choose | 14 |
| Same method, other scale | `scale_of` (F10): `sample_mean` and `distributed_mean`, never counted as unseparated | 1 |
| Near rival | the same verb and question kind, no requirement in common | 517 |
| Alias | a name one strategy uses for itself or as an alias, used by another too | 1 |
| Shares principles | the same verb and the same set of principles in `requires` | 32 |

Shared principles are counted within a verb only: 31 strategies of many verbs rest on `sampling_adequacy` alone, and listing them all as neighbours would say nothing.

**The 14 unseparated pairs**, filed in `tests/unseparated_rivals.yaml`:

| List | Pairs | What resolves it |
| --- | --- | --- |
| `trade_offs` (10) | Bloom filter and exact membership; Cholesky and conjugate gradients; content-addressed cache and recompute; direct and FFT convolution; sketched and exact distinct count; histogram and RBIG total correlation; optimal interpolation and its local version; least squares and stochastic gradient descent; connected-excess and peak-exceedance detection tests; posterior sampling and variational inference | nothing: the pair stays, and a test checks that each side's claims are grounded or on the ungrounded list. The last two are told apart once a sentence budgets `sensitivity` or `approximation` (F6), which no stored sentence does yet |
| `to_separate`, quality (2) | explicit Euler and Runge-Kutta; Lie-Trotter and operator splitting | a quality criterion for order or stability, which F6 left open |
| `to_separate`, property (2) | IME flux and cross-sectional flux; GEV and GPD-Poisson return periods | a property that bites, declared by the sentences that need it |

`distributed_mean` and `sample_mean`, the ninth trade-off in the first reading, are linked by `scale_of` since F10 and are neighbours by scale.

**Near rivals and the requirements.** Requirements are a closed list per question kind since F2 ([#39](https://github.com/jejjohnson/geoknowledge/issues/39)), so two moods that mean the same thing are rivals once their words are one; a near rival a reader still spots is a candidate for the next merge.

**Tested** (`tests/test_thesaurus.py`): the unseparated pairs are exactly the filed ones; a trade-off's claims are grounded or known to be ungrounded; `sample_mean` and `distributed_mean` are scale neighbours, not unseparated; `cohens_kappa` and `percent_agreement` are a minimal pair on `chance_agreement_negligible`; neighbours are symmetric; rivals share a mood and near rivals do not.

### Unseparated rivals

:::{note} Built 15 December 2026
`geokb._src.rivals` ([#64](https://github.com/jejjohnson/geoknowledge/issues/64)); in the Lexicon under Dictionary → Unseparated rivals.
:::

The Thesaurus's unseparated pairs, less those a sentence's budget already tells apart, each with what might separate it. A pair is listed when the two strategies share a mood, its preconditions and their contract, declare no quality a sentence can budget (`sensitivity`, `approximation`) differently, and do not both declare an accuracy that differs (which the sentence's `relative_tolerance` decides). Each pair is offered, in this order:

1. **Separates similar pairs:** the properties that tell other rivals of the same verb and question kind apart (the Thesaurus's minimal pairs and several preconditions), and the quality criteria those strategies declare.
2. **Named in their own entries:** a property, or a quality or guarantee criterion, whose id or alias appears as words in either entry's summary, `hides` or `math`. Resource criteria (time, memory) are left out, since a budget on them already separates by cost.
3. **To name:** when neither finds one, the fields in which the two entries differ (`hides`, `math`, `guarantees`, the declared costs), for a person to name the property through `fill-gap`.

On 15 December the view lists six pairs: the cache against recomputing, direct against FFT convolution, GEV against Poisson-GPD return periods, histogram against RBIG total correlation, optimal interpolation against its local version, and least squares against stochastic gradient descent. Only the return periods have no candidate and show their fields to name. Six more of the Thesaurus's unseparated pairs are left out because their declared accuracies differ, among them explicit Euler against Runge–Kutta (error of order h against h⁴) and the two plume fluxes (0.20 against 0.5). Undoing F6 on a copy (no sensitivity, no approximation, no `spectral_gap`) lists the three pairs F6 separated, which is how the view would have found them.

**Tested** (`tests/test_rivals.py`): every pair is unseparated in the Thesaurus; every pair has a candidate or fields to name; a pair filed under `to_separate` is listed exactly when no tolerance separates it; the pairs F6 separated by a quality or a precondition, and Cohen's kappa against percent agreement, are not; the F6 pairs are listed once F6 is undone.

### Usage Guide

:::{note} Built 15 December 2026
`geokb._src.usage` ([#44](https://github.com/jejjohnson/geoknowledge/issues/44)); in the Lexicon under Encyclopedia → Usage guide, and as "How it misleads or fails" on every method's page.
:::

Per strategy, everything the knowledge base already says about how it misleads or fails, gathered from six fields on four kinds of entry. It adds no entries.

| Section | Read from |
| --- | --- |
| What the name hides | `hides` on the strategy (every one of 245) |
| How the code differs | `differs` on its implementation links |
| Misreadings | rejected parses (`reason`) and near misses (`why`) of the sentences whose clauses it can serve: a verdict other than a wrong answer or unbound |
| Why not here | its verdicts other than `admitted`, grouped by `Verdict.cause` (F4): a mood that gives another answer, a precondition a declared fact rules out, a fact not declared, an unbound clause, or a budget |
| Caveats | measured costs a clause uses beyond the sizes the bench timed (`selection.extrapolated`), and what the bench found for the plans that use it (`Plan.caveats`) |
| Principles at risk | `reveals` of each principle it requires, and of the principles those require (F7) |

`usage_index(knowledge_base, bench)` runs selection once per sentence for every strategy; `usage(knowledge_base, name, bench)` gives one. Of 245 methods, 206 have a "why not" line, 25 a misreading and 54 a caveat. Grouping by cause answers the gap "Wrong answers by the dozen": a method judged wrong in dozens of clauses gets one line per cause, with the clauses under it.

**Tested** (`tests/test_usage.py`): a method's "why not" lines are exactly its verdicts other than `admitted`, over every sentence; every method has a guide and a `hides`; `percent_agreement` shows the `chance_agreement_negligible` precondition; `estimate_methane_flux`'s near misses reach every method its clauses admit; the principles at risk follow what principles require.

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

:::{note} Built 15 December 2026
`geokb._src.field_guide` ([#46](https://github.com/jejjohnson/geoknowledge/issues/46)); in the Lexicon under Encyclopedia → Field guide, one key per verb some method answers for.

- **The questions.** Steps 1 to 3 are branches: the kind of answer, the requirement, then each fact two or more remaining methods' preconditions read, the most even split first. A fact is offered as each value a mood needs, a value that meets none (`something else`, or below the lowest minimum), and `not known`. A fact only one method reads is not asked: it is shown in the leaf as that method's condition. Branching on every fact multiplied out over facts that tell nothing apart (54 744 paths for the core verb `estimation` alone); branching on shared facts gives 444 paths over all 43 keys.
- **The leaves.** A leaf lists the methods selection admits once a clause binds them and their own conditions hold, each condition, and the methods that would wait on a fact answered `not known`; the facts are judged by selection's own `first_failed_fact`, in each mood's order, and the candidates are selection's own `candidates`.
- **Steps 4 and 5, as a table.** Where a leaf holds more than one method, it shows the inputs each method's contract needs that the others' do not, and each one's declared time, sensitivity and approximation with their basis. The size at which two costs cross is not computed: that waits on cost symbols being checked against the bindings (F11).
- **Tested** (`tests/test_field_guide.py`): on every path of every verb's key, the leaf's methods are exactly what `select_clause` leaves `unbound` on a clause with that question and a sentence declaring the path's facts and the leaf's conditions, and with the path's facts alone every waiting method and every method with a condition is `undetermined`; every method of a verb is reachable; percent agreement's `chance_agreement_negligible` is its condition, not a branch; the keys stay under 2000 paths; the two plume tests' leaf shows their sensitivities.
:::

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

:::{note} Built 15 December 2026
`geokb._src.atlas` ([#47](https://github.com/jejjohnson/geoknowledge/issues/47)); in the Lexicon under Grammar → Atlas and Grammar → Syllabus.
:::

The Atlas is the knowledge base seen whole, across and down; the Syllabus is the same graph put in an order a learner can follow.

**Across.** `across(knowledge_base)` counts entries by layer and part, the domain layer by application, and reads each general strategy's reach: the applications whose sentences reach it through their accepted readings (`reuse.reached`). On 15 Dec 2026, 58 of 243 general methods are reached by sentences of two or more applications and 27 by none. Beside it, the stack's coverage from the implementation links: 177 read, 8 run and 88 searched and not found; 121 in JAX, 44 in NumPy.

**Down.** `grain(knowledge_base, sentence, plan)` unfolds a sentence's chosen plan (`chosen_plan`: the first feasible one): its clauses, a `for each` or `group by` phrase kept as a node, the method chosen for each clause, and that method's `steps` down to the primitives. `parts_tree` unfolds a compound noun into its parts.

**Syllabus.** `syllabus(knowledge_base, scope)` puts a course's methods (every method and principle for no scope), the steps they are built from and the principles they rest on in layers of a topological sort: a step before the method built from it, a principle before the methods and principles that require it (F7), and within a layer the course's chapter order, then the id. A cycle is refused. The sentences that use a method, from the Concordance, are its exercises.

**Tested** (`tests/test_atlas.py`): a syllabus respects every `steps` and `requires` edge, for every course and for the whole; every course's methods are in its syllabus; a cycle is refused; the grain tree reaches every method of the chosen plan, for every sentence with one; across counts every entry once.

### Rosetta Stone

:::{note} Built 15 December 2026
`geokb._src.rosetta` ([#48](https://github.com/jejjohnson/geoknowledge/issues/48)); in the Lexicon under Dictionary → Rosetta Stone, and as "In every notation" on every method's page. Notations are entries since F8 ([#38](https://github.com/jejjohnson/geoknowledge/pull/38)); `checked` is new with it.
:::

Every strategy against every notation, with each noun typed as that notation types it, the stack's code under its notation, and the translations that were run against each other marked.

**What it reads.** The eight notations (`tex`, `python`, `numpy`, `jax`, `array_api`, `sql`, `dask`, `dvc`), each with its language, libraries, scales and glossary; a strategy's `notations` keys, each naming a notation or one of its libraries (`notation_of`); `notation` on implementation links; `scales` and `scale_of`; and `checked`.

**Checked translations.** A `checked` record on a strategy names the notation it is written in, the notation it was run against, the bench's test at a full commit, and the tolerance the test holds. Five are recorded, from geobench's two backend comparisons at `ad58345`:

| Strategy | Test | Tolerance |
| --- | --- | --- |
| `matched_filter` | the column radtrax retrieves against the NumPy filter | noise within 0.1 %, each column within 0.1 % of the noise plus 0.1 % |
| `scale_by_constant` | plumax's conversion against the clause's factor | within 0.1 % |
| `ime_flux`, `cross_sectional_flux` | plumax against NumPy on the baseline | relative flux error within 0.10 absolute |
| `local_optimal_interpolation` | the bench's kernellib and gaussx assembly against NumPy | mean within 1e-9, variance within 1e-12 |

**The view.** `grid(knowledge_base)` gives, per verb, each strategy's row of notations, a strategy at another scale folded into the row of the one it points at, so `sample_mean` and `distributed_mean` share a row. `row(knowledge_base, name)` gives one method in each notation side by side: its forms, its nouns typed from each glossary (the nouns of the clauses that bind it, each resolved to its core kind), the linked code, and the checked records. The Lexicon's grid filters by a notation a method has and one it lacks ("has a NumPy form and no JAX form").

**Tested** (`tests/test_rosetta.py`): every cell comes from a key or a link; a filter finds what a notation lacks; one method at two scales shares a row; a checked translation shows on both its notations; the validator refuses a loose record; each record's test exists at its commit, when a geobench checkout is at hand (`GEOBENCH`, or a sibling directory).

### Phrasebook

:::{note} Binding idioms built 15 December 2026
`geokb._src.phrasebook` ([#49](https://github.com/jejjohnson/geoknowledge/issues/49)); in the Lexicon under Grammar → Phrasebook. Chain idioms, as recurring runs of verbs, built the same day; stored phrases still wait on F9.
:::

The patterns bigger than a method and smaller than a sentence, each with the sentences that use it. They come in two shapes, and the foundation already holds one of them.

**Binding idioms, built.** How a clause fits a method to its nouns is written in its bindings, so `idioms(knowledge_base)` reads these patterns from the 277 bindings: a point method lifted over `draw`, which turns a best estimate into an interval (selection's rule for lifting, marked as changing the mood; 3 uses); a method applied per group of a key (`grouped`, 7); a method lifted over cells, members, patches or another dim (`lifted_over`, 8); a contract's dim symbols filled in (`dims`, 203). A binding that lifts and groups at once is filed under the first of these that holds, so each falls in exactly one idiom. Beside them, the `for each` and `group by` phrases of the accepted parses (11 uses over 9 kinds of item). Each idiom is shown with the clauses or sentences that use it and the applications they belong to.

**Tested** (`tests/test_phrasebook.py`): every binding with `lifted_over`, `grouped` or `dims` falls in exactly one idiom; only lifting over `draw` changes the mood, as selection treats it; every phrase of an accepted reading is listed.

**Chain idioms, built as runs of verbs.** `chain_idioms(knowledge_base)` lists every run of two or three verbs, read from the Concordance's runs of clauses inside one phrase of an accepted reading, that recurs in two or more sentences, each time with clauses of its own; a run held by a longer one in the same sentences is left out. On 15 December there are three, none yet shared between applications: fit then summarise the draws (three times in the extremes: the heatwave attribution and both readings of the return period), estimate statistics then mask (twice in the extremes), and map then estimate statistics (twice in the ocean). No run of clauses recurs, so no chain is yet one phrase written twice: the three fit-then-summarise uses differ in family, sample dim, sizes and the summary method, which is why F9 waits ([#42](https://github.com/jejjohnson/geoknowledge/issues/42), status 15 December). Tested: the fit-then-summarise chain is found with its three clause runs; every chain recurs; no chain inside a longer one with the same sentences is kept.

**Stored phrases, after F9.** A run of clauses that recurs, such as retrieve, then convert units, then mask, cannot be named today: every one of the 179 clauses is written on a domain noun, and "a recipe of recipes is a recipe" has never been used. F9 adds a phrase: a general-layer recipe whose slots are noun kinds, which a sentence can use as one of its steps. Three conventions the Gaps table names become grammar in the same change, so the phrases that rely on them can be written down: the draw dim (mark a dim as a sample on the noun), scattering back (name the two ways a grouped result returns), and gathering after "for each".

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
