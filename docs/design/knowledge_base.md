---
title: "Knowledge base design"
subtitle: "Knowledge base · design · built · revised 14 December 2026"
short_title: "Design"
label: "design-knowledge-base"
description: "The design the knowledge base runs on: a small typed vocabulary, rules for composing it, selection of a method per step, and four uses of one source."
date: "2026-12-06"
---

+++ {"part": "abstract"}

The knowledge base turns a geoscience problem written in plain words into steps someone can act on, picks a justified method for each step, and uses the same source to document, to teach, to advise and to improve itself.
It is built as a grammar: a small typed vocabulary, rules for composing it, and a selection step taken from jejknowledge.
This page says why, and what the parts are; the pages it links to say how each part works.

+++

The knowledge base is kept as [four books](#kb-four-books): a grammar (how concepts combine), a dictionary (one entry per word and method), a literature (the sentences said with it) and an encyclopedia (claims about methods, each with its source).
A hundred and forty-three sentences, in six applications, run on this design today; [the sentences page](knowledge_base_sentences.md) works the first hundred and thirty-two through in full.
The entries and the tool are in this repository, [geoknowledge](https://github.com/jejjohnson/geoknowledge#readme): the entries in `kb/`, the tool in `src/geokb/`.
The bench that runs them against a truth it built is a separate experiment, in the geobench repository ([Evidence](#design-knowledge-base-evidence)).
Where something is planned and not built, the text says so; a decision taken and not yet built is set apart in a note headed *Decided, not built yet*, with its issue.

## Motivation

GeoStack's knowledge is written down many times over, and each copy drifts.
The same facts about a retrieval, a grid or a solver appear in thirteen course pages, three campaign pages, a tech-stack page, library design docs and agent skills.
Every copy is kept by hand, so they fall out of step.

The hard part of a GeoStack problem is the chain, not any single step.
Estimating a methane flux is retrieve, then convert units, then mask, then quantify the source.
Mapping sea level is select the valid tracks of each satellite, then map.
Most teaching material, and most of jejknowledge so far, treats steps one at a time.

The same knowledge serves different people.
A maintainer needs one place to record what exists and how it works.
A student needs to learn a method and apply it.
Someone deciding on a system needs the trade-offs and the reasons.
A researcher needs to see where the methods run out.
Today each gets a separate document.

The last attempt, jejknowledge, got the single step right and then grew outward too early: a learner model and a twelve-discipline atlas, over an implementation with four kinds of question and eight concepts.
This design keeps its core and adds what was missing.

## Objectives

The knowledge base succeeds if each of these holds.

1. **Translate.** Any GeoStack problem written in plain words can be broken into steps, each one a noun, a verb and a question, joined by named connectives.
2. **Decide.** For each step, the method is chosen by rule from what the problem declares, and every rejected method keeps its reason.
3. **Compose.** Steps chain into pipelines, and pipelines into larger ones, with a check that each output fits the next input.
4. **Write once, render anywhere.** Each idea is stored once, with math, a shapes-and-units contract and code in as many languages as it needs. Courses, campaigns, decision records and docs are generated from it.
5. **Serve four uses.** The same source lets a maintainer store and document, a student learn and apply, a consultant decipher and advise, and a researcher critique and improve.
6. **Improve with use.** Whatever fails to parse or select becomes a finding, and reviewed findings change the vocabulary.
7. **Stay small.** The top of the vocabulary is closed; growth happens underneath, and only on second use.
8. **Hold every claim to a source.** What the entries say of a method in the world (time, memory, accuracy) names where it comes from; the bench, a separate experiment, runs sentences on instances whose right answer is known, and what it finds comes back as claims.

## The design at a glance

A vocabulary and a syntax parse a problem into steps; selection picks a method for each and costs the whole chain on what the entries declare; what a bench found elsewhere is shown beside a plan as a caveat, never as a cost; four uses read the result.

```mermaid
flowchart TD
  V["Vocabulary<br/>nouns, properties, verbs, strategies, moods"] --> P
  S["Syntax<br/>rungs, connectives"] --> P
  Q(["a problem in words"]) --> P["Parse<br/>problem to clauses, plus what was dropped"]
  P --> X["Select<br/>a verdict per method per clause, then plans for the chain"]
  E(["Evidence<br/>bench runs the entries point at"]) -. caveats .-> X
  X --> D["Document"] & L["Learn"] & C["Decipher"] & I["Improve"]
  D -- new entries --> V
  I -- reviewed findings --> V
```

Each box of the figure has a page of its own:

- [The grammar](#design-knowledge-base-grammar): the vocabulary and its layers, how GeoStack fits, the knowledge areas, rungs and connectives, and grain (objectives 1, 3 and 7).
- [Entries](#design-knowledge-base-entries): the entry format, notations, links to code, the rules against bloat and the pages generated from entries (4 and 7).
- [Selection](#design-knowledge-base-selection): where constraints live, verdicts per clause, plans for the chain, decomposition (1, 2 and 3).
- [Evidence](#design-knowledge-base-evidence): where the knowledge base stops and the bench starts, and how bench results reach the entries (8).
- [Intake](#design-intake): from a request in loose words to a sentence the knowledge base can select a plan for (1 and 5).

What exists, the gaps, the next steps, the open questions and every decision by date are on the [roadmap](#design-knowledge-base-roadmap).
Three proposals have pages of their own and nothing built yet: [planning](#design-knowledge-base-planning), [intake models](#design-knowledge-base-intake-models) and [browsing views](#design-knowledge-base-views).

(kb-four-books)=
## Four books

The layers sort the vocabulary from general to specific; the books sort what the knowledge base holds by kind of knowledge.
A language has four kinds of book, and today the knowledge base is mostly a dictionary and a literature, with a small grammar, and encyclopedic claims mixed into the dictionary's entries.

- **Grammar** is the rules for combining words: the parts of speech (verb, noun, property, clause, connective, question), how clauses build a sentence, preconditions acting as agreement rules, and selection acting as the parser. It is small and closed, and changes only when a researcher shows, through review, that something cannot be said.
- **Dictionary** is one entry per word: what the name hides (its meaning), its notations in TeX, NumPy, JAX and the rest (its translations), its preconditions (usage notes) and its links to the stack (cross-references). It is large and open, and the maintainer adds to it. An entry is attested when a sentence uses it or a chapter teaches it.
- **Literature** is what has been said in the language: the sentences, the applications they belong to, the course chapters, and the papers a consultant parses into the language. Parsed and stored with their plans, it is a treebank: a corpus where every text carries its grammatical analysis.
- **Encyclopedia** is what is true about the things the words name, in the world. "IME adds up the excess mass over the plume and divides by a length" is a dictionary definition; "IME reads 13 to 21 % low on a steady plume seen through a linear spectrometer" is an encyclopedic fact, and so is "IME's accuracy is about 0.5", whoever wrote it. Every claim has a source, a scope (the conditions under which it holds) and a date, and it can be wrong in a way a definition cannot.

| Book | In the knowledge base on 14 Dec 2026 | Changed by |
| --- | --- | --- |
| Grammar | six parts of speech, clause and sentence structure, preconditions, selection | the researcher, through review |
| Dictionary | 245 strategies, 507 nouns, 42 verbs, 44 properties, 36 principles; every strategy says what its name hides and has an equation and code | the maintainer |
| Literature | 143 sentences in six applications; 3 strategies taught in a built chapter | anyone who brings an application, a course or a paper |
| Encyclopedia | 701 cost claims: 430 illustrative, 110 that depend on the data, 81 derived, 66 measured, 7 cited, 1 code default, 6 not said; and what the bench found, as caveats | evidence: papers and the bench, each with its scope |

```mermaid
flowchart TD
  A["Applications, courses<br/>new problems, chapters, papers to decipher"] -->|parsed into sentences| L["Literature<br/>sentences with their parses: a treebank"]
  B["Bench and studies<br/>experiments at a named rung, published results"] -->|scoped claims| E["Encyclopedia<br/>claims with a source, a scope and a date"]
  L -->|attests each entry| D["Dictionary<br/>one entry per word, cited by the literature using it"]
  L -->|what fails to parse, after review| G["Grammar<br/>parts of speech, clauses, preconditions, selection"]
  E -.->|claims about an entry| D
```

Literature drives the language side: it attests dictionary entries and, through review, forces changes to the grammar.
Evidence drives the encyclopedia, whose claims point at the entries they are about without becoming part of them.
The bench is not a fifth book: it is a laboratory that produces encyclopedic facts about one world at a time ([where the knowledge base stops and the bench starts](#design-knowledge-base-evidence)).

Each book is useful in a different way, and none in proportion to its size.
The dictionary is the most used day to day (library docs, agents choosing a function, students looking up what a name hides), and its value grows with attestation, not with entries.
The grammar is the most valuable and the least visible: it lets a sentence nobody wrote before still parse and select, and it is what selection, agents and the planner run on, which is why it moves slowly.
The literature is what makes the knowledge base useful to a consultant or a student, since worked examples are how people learn a language and recognise their own problem; it has grown fastest, and the encyclopedia is now the thinnest in substance, with 430 of its 701 cost claims illustrative.
The encyclopedia is what decision makers want most and the most dangerous to get wrong: facts go stale, hold only under their conditions, and an idealised one reads like a guarantee.

The [Lexicon](#design-knowledge-base-lexicon) counts each book again at every docs build, so its boards are the current figures.

## Starting point: jejknowledge

[jejknowledge](https://github.com/jejjohnson/jejknowledge) already answers one step of a problem: given a noun with its properties, a verb and the question asked, it picks the method.
What it lacks is a way to chain steps.
It records a pipeline as several unrelated problems, and its own spec notes that this loses the hard part.

jejknowledge stores the same things under plain keywords.
This doc pairs each grammar name with its keyword and drops the registry codes.

| Grammar name | Keyword |
| --- | --- |
| knowledge area | category |
| noun | shape |
| adjective | property |
| verb | action |
| adverb | strategy |
| language | notation |
| mood | demanded answer |
| principle | unit of mastery |
| method selection | selection |

**Kept from jejknowledge:** method selection with one verdict per method, the residue check, keeping rejected methods, and the three causes of a dead end.

**Added here:** syntax (the role ladder and connectives), the check between chained steps, and a layered lexicon that GeoStack fills in for geoscience.
Its three uses (teaching, consulting, research) are kept, and documenting is added as the first.

**Parked:** the learner model (belief tracking per learner) and the twelve-discipline atlas.
They are about 700 lines of spec over an implementation with four questions and eight concepts, and none of the eleven sentences needed them.

## Four uses: document, learn, decipher, improve

The same knowledge base serves four people.
Documenting comes first: it is what puts knowledge in.
The other three read it, and all of them parse and select the same way.
They differ in their goal, what they bring, what they get, and what they are allowed to change.
That last column is why they are uses, not just views.

| Use | Who | Goal | Brings | Gets | Rejected strategies become | Wants from the bench | May change |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Store and document | maintainer | one accurate record of what exists and how it works | a library, a method, a dataset, a worked example | library docs, agent skills, a searchable reference | the "when not to use this" notes | a pointer to where a strategy was exercised | entries under existing words: new strategies, notations, examples, costs, links to code |
| Learn and apply | student | parse and solve a problem on your own | a sentence, and where the learner is | lessons, exercises, a capstone | edge-case lessons | illustrations, labelled with their realism | nothing in the vocabulary; only the learner's progress |
| Decipher and advise | consultant | turn someone else's vague problem into a clear, answerable one | a client's problem in their own words, their constraints, their context | the parsed problem, what is missing or unanswerable as posed, and ranked options with trade-offs | the trade-offs, each with its reason | caveats beside the ranked options, labelled with their realism | values for this engagement, with their source |
| Critique and improve | researcher | a better vocabulary | sentences that fail to parse or select | findings: gaps, missing properties, new strategies | evidence for or against a strategy | evidence that a claim or a precondition is wrong, cited as the reason for a change | the structure: new top-level words, axes, splits and merges, after review |

Two uses write to the knowledge base, at different depths.
Documenting fills in entries beneath the existing words and follows the rules against bloat.
Research changes the structure itself, and only through review.
Learning and deciphering keep their state on the side (the learner's progress, the client's measurements).
The bench serves all four, always as evidence beside the language and never as part of it; the researcher reads it most closely.

The consultant deciphers; the client decides.
The knowledge base turns a problem stated in someone else's words into one it can answer, says what can't be answered with the data given, and ranks the options with their trade-offs.
The choice between them stays with the person who owns the problem.

**Learning has two modes: study and explore.**
A student studies: a goal, a path ordered by the principles each word requires, exercises, and progress tracked.
A scholar explores: no goal beyond understanding, no assessment, following links from one word to its neighbours across categories (where else does this verb appear, which strategies share this concept, how does this read in SQL and in JAX).
Both change nothing in the vocabulary, so by the permission test they are one use.
The difference is the shape of what they read: a path for study, the graph itself for exploration.
Exploring is also where cross-domain patterns get noticed, such as the same filter appearing in ocean mapping and in methane persistence, so a scholar's observations go into the improvement loop like anyone else's.

## Continuous improvement

Every parse does two jobs.
It translates a question into clauses someone can act on, and whatever fails to parse is a finding about the vocabulary.
The knowledge base improves as a side effect of being used.

```mermaid
flowchart LR
  Pr["Problem"] --> Pa["Parse"] --> Se["Select"] --> Ac["Act"]
  Pa -- unknown word, residue --> Fi["Findings"]
  Se -- no strategy --> Fi
  Ac -- outcome differs --> Fi
  Fi --> Re["Review<br/>second use, no bloat"] --> Vo["Vocabulary"]
  Vo -- used by every parse --> Pa
```

| Signal | Where it shows up | What it becomes |
| --- | --- | --- |
| A word the vocabulary doesn't have | parse | a candidate word; promoted on second use |
| Residue: a dropped fact the mood needed | parse | a missing property on a shape |
| A clause with no allowed strategy | select | a gap, after ruling out a bad parse and missing data |
| A strategy nothing ever rejects | select | a property or mood that is too coarse |
| A ranked-lower strategy that wins in practice | act | a corrected cost or dominance rule |

**Limits of "everything decomposes".**

- **Parses are not unique.** One question can parse several ways; keeping each one's rejections is what makes the difference teachable.
- **Solving every clause is not solving the problem.** The joins between clauses fail on their own: frames, units, timing. That is why the compatibility check exists, and why chaining is its own concept to master.
- **Some questions lose their point when stripped.** The residue check is the guard: if the dropped facts are the ones the answer needs, the parse is rejected.
- **Early on, most parses will fail.** That is the loop working, not the design failing.

**Measure it.**
Two numbers say whether the loop works: the share of incoming problems that parse and select fully should rise, and the rate of new top-level words should fall towards zero while the general and domain layers keep growing underneath.
For the whole, the measure is questions answered, not entries written: sentences parsed and selected, applications deciphered, chapters taught. An entry nobody cites is a word nobody speaks.

**Who runs the review.**
The review step is the critique-and-improve use: findings collect from every parse, from every use, and only a reviewed finding changes the vocabulary.
A learner's failed exercise and a client's surprising outcome are both findings.
