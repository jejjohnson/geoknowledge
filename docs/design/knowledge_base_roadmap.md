---
title: "Roadmap"
subtitle: "Knowledge base · living · 14 December 2026"
short_title: "Roadmap"
label: "design-knowledge-base-roadmap"
description: "What is built, the gaps the sentences have found, what comes next, the open questions, and every decision by date."
date: "2026-12-06"
---

+++ {"part": "abstract"}

What the knowledge base has today, what it cannot yet say, and what comes next.
The design pages state the design as it stands; the decisions that brought it there are at the end, by date.

+++

## What exists

On 14 December 2026.

| Piece | Where | State |
| --- | --- | --- |
| Entries | `kb/` | 1518, of thirteen parts (scenarios are in geobench; notations joined on 14 Dec 2026); 245 are strategies, fifteen of them seeds of the three courses outlined on 14 Dec 2026; a hundred and forty-three are sentences, in six applications; two platforms |
| Validator | `python -m geokb validate` | references, layers, bindings, joins of every parse, steps, measurements |
| Evidence | `evidence/geobench/`, `python -m geokb evidence` | seven metrics files of geobench (four NumPy runs, three GeoStack runs) and four cost files (forty-two strategies timed, five of them in a libraries environment), with the commit they came from and their earlier runs under `costs/history/`; the four strategy pointers and the eight code-link pointers resolve against them, and the 66 measured costs refit to their files' pooled runs |
| Selection | `python -m geokb select` | verdicts, plans on declared costs, chain rules, bench caveats |
| Reuse | `python -m geokb reuse` | for each sentence, how much of what it reaches was already general |
| Pages | `python -m geokb render` | one per strategy |
| Course fragments | `python -m geokb fragment` | a MyST block of a strategy that a course page includes; three so far, one in each built chapter of the [Operators](#course-operators) course |
| Links to GeoStack code | `kb/implementation/` | 273: 177 read, 88 searched and not found, and eight that the bench in geobench runs |
| Lexicon | `python -m geokb lexicon` | one HTML page in four books (dictionary, encyclopedia, grammar, literature) with a progress board for each |
| Tests | `pytest` | 547 |

## Gaps

| Gap | Why it matters | Proposal |
| --- | --- | --- |
| Uncertainty that travels | a field goes through the chain with no uncertainty attached, so a reported interval treats a bias as noise | let a noun carry its error, at least as a declared property |
| A clause that knows what comes next | the retrieval clause asks for physical units, which rules out an index that would have served detection | let a clause's answer depend on the clause that consumes it, or write a second clause |
| Branching | "then" is a straight chain | a connective for steps that split and rejoin |
| Ranking feasible plans | time alone decides, so a few operations can choose between two plans | rank on more than one criterion, or report ties |
| Requirements | a requirement is free text, and two that mean the same thing do not match | a closed list, like verbs |
| A value in every cell | no question kind says "a value in every pixel"; a requirement stands in for it | a kind for fields, or a rule for lifting a kind over a grid |
| Gathering | `group by` gathers one result per group; after "for each satellite" the results are still treated as one set, and nothing says so | make `for each` gather as `group by` does |
| The draw dim is a convention | lifting over a dim named `draw` is what turns a point answer into a distribution, and nothing declares which dims are samples | mark a dim as a sample on the noun that carries it |
| Wrong answers by the dozen | candidates are every method of the clause's verb, and the question asked does the choosing: 82 % of all verdicts are wrong answers, and 123 of 176 clauses have one method left | judge only methods that answer the same kind of question, or keep the wrong answers as the "why not" record and hide them on the pages |
| Quality criteria nobody states | stability and robustness are on the closed list, and no strategy declares them or sentence budgets them | declare them where a pair differs on them (float32 against float64, a median against a mean), or take them off the list |
| Ungrounded claims that decide | 32 claims of 25 strategies that compete in a clause are still illustrative or not said (`tests/ungrounded_claims.yaml`, a list that only shrinks; it held 160 on 11 Dec 2026) | cite, derive or measure them, batch by batch |
| Forms that still do not hold | with a second term, the Cholesky solve (a fixed cost and n³), the eigendecomposition (n² and n³), the window aggregate (n and n·w) and, timed at five sizes, the SVD (m n² and n³, spread 1.92) hold; the Kalman update's time grows like N² at a fixed M, from reading the columns of an N by N covariance, and the blended currents' spreads 2.44 over N; a stable sort costs more per comparison as its keys leave the cache, which no fixed cost lessens, and its clauses ask for n from 40 to 10⁸; the direct convolution costs less per product when the kernel is long | a form that names the level of the memory hierarchy the data sits in, for the sort and the convolution |
| A measured cost outside its timed sizes | a constant is a fit between the smallest and the largest size geobench timed, and selection applies it wherever a clause binds the strategy; a plan now carries a caveat naming each measured cost it uses beyond those sizes and how far (with the mirror of the bench, `selection.extrapolated`), and a strategy's page shows the sizes each measured cost was timed at. 22 of the 130 chosen plans use one: the matched filter at 1.59·10⁶ pixels (timed up to 200 000), local optimal interpolation at 40 000 cells (2 000), the sampler at 6 000 parameters (64), the Dask mean at 2·10¹¹ values (4·10⁷), and smaller ones below their timed sizes, where a fixed cost the form leaves out can dominate | time the sizes the clauses ask for where a machine holds them, and let a caveat that crosses a level of the memory hierarchy say so |
| Rounding left out | a derived accuracy of 0 says a method has no error of its own; for a factorisation, a convolution or a mean, its derivation names the rounding it leaves out, of order κ u for a solve, which an ill-conditioned problem makes large | let an accuracy name the condition number a clause binds, `cond*u` |
| Forms that only just fail | a fixed limit of 2 turned a hair's difference into a verdict, and each rerun of the batches moved a different handful of times across it (packed bits, the radix sort, binary search, the FFT convolution, the Cholesky solve, f-plane geostrophy, optimal interpolation, semi-Lagrangian advection, each failing in one run and holding in another); a time is now judged on every run the mirror holds, and geobench reruns a batch only when a package it runs on moves. Pooled over three runs, packed bits, the radix sort, binary search and the FFT convolution hold again; the spectral derivative (2 of 9 rounds), the SVD (3 of 9), the Kalman update and the blended currents (0 of 6) do not | time on a machine of its own, to see how much of the noise is the machine |
| A size a measured form needs and a clause does not bind | overlap tracking's memory, `1.2*(T*N) + 1.99*(E**2)`, needed a number of areas E the flood clause did not state; it now states E = 500, an illustrative count. The validator still does not check that a cost's symbols are bound; a test caught it | the validator checks every cost's symbols against each binding |
| A cost that depends on the operator | conjugate gradients costs K matrix products, n per product for a stencil and n² for a dense matrix, and one claim serves both clauses | let a strategy's cost name the cost of an operator it applies, which the binding fills |
| A notation that changes the cost | the FFT convolution padded to exactly P + w − 1 cost up to five times what padding to a fast length costs | a measured cost names the notation it timed; a notation is chosen for speed where it changes the claim |
| A plan can mix forms | each clause is selected alone, so nothing checks that the method chosen for one clause fills what the method chosen for the next one reads | check a plan's bindings against each other, not only each against its contract |
| Reuse inside an application | the reuse report counts a method shared by two applications, not by two sentences of one | count reuse between sentences as well |
| A random draw | resampling is filed under the verb for stepping a model in time, for want of a closer one | decide whether drawing at random is a twelfth core verb |
| Words that still name their first use | two steps written for assimilation now serve a likelihood fit, and their arguments are still called the initial state and the analysis | rename an argument when a second use arrives |
| Scattering back | marking the days above their group's threshold writes each group's answer back in place, and the binding says so only by its dims | name the two ways a grouped result returns: one value per group, or one per member |
| Arithmetic | subtracting one column from another needed a new verb, `combine`, filed under transformation | decide whether combining aligned collections is a core verb |
| Fairness of a comparison | the ranking compares what was seen with what was reported, and how often each facility was looked at is in the residue | a property for how a sample was collected, which the average's precondition can read |
| Code tied to two dims | the linked code for joining and for summarising regions takes a two-dimensional map only | say in a link which dims the code accepts |
| Shared contracts | three mapping strategies share one contract and one binding, by repetition | a named contract several strategies point to |
| How general the general layer is | one sentence written to test reuse found it for mapping, and a third application reused three steps; 61 of 208 general strategies now serve two or more applications, and 36 have still only served methane | the same test for the retrieval, the mask and the detection tests, from a field that is not methane |
| Bindings repeated between applications | the column map's clauses copy the sea level ones with other nouns and units | the shared contract below would remove the copy |
| Where general code lives | fourteen general strategies are implemented in radtrax and plumax, where only methane users will find them | the layering rule allows it; decide whether they should move to Core libraries |
| Nested recipes | "a recipe of recipes is a recipe" has never been used | a sentence that contains another |
| Problem and run | a sentence entry mixes the reusable problem with one run of it | two entries |
| Unit arithmetic | units are compared as text, so `m s-1` and `m/s` differ | a units library |
| Namespaces | entry ids are global, and two parts have already collided on a name | a namespace per part |
| Verbs for input/output and delivery | load, store, query, plot, publish, serve and alert fit none of the eleven verbs | decide whether the core needs more verbs, or show each is a narrower existing one |
| Datasets | nouns are kinds, but problems run on real data | datasets as instances of domain nouns, each pointing at a STAC catalog |
| The parser | an agent proposes the sentence; lookup and check are the interface, and nothing parses free text in code | more intake cases, from requests people actually sent, so the agent's half is measured on loose words we did not write |
| Prose for teaching | entries hold a summary and what a name hides, and no narrative | decide what a course page needs beyond the entries |
| Populating it | the knowledge exists today in 13 courses, the tech-stack page and library docs | extract entries from those pages, sentence by sentence |

## Next steps

The first milestone, one real problem end to end, is passed a hundred and forty-three times over. What is left, newest last; what was done is in the decisions below.

- [ ] Expose as settings the choices the code makes differently (plume length, threshold rule, groups kept).
- [ ] Act on the code findings: plumax issues 484 and 485.
- [ ] Compute one of the last three sentences, so that its entries meet numbers.
- [ ] A sentence from outside remote sensing, such as a station time series, to test whether the nouns are tied to grids.
- [ ] A course or campaign page, compared with the hand-kept one.
- [ ] Split a sentence into the problem and a run of it.
- [ ] Ground the other 32 (`tests/ungrounded_claims.yaml`): the claims that need review (geoknowledge#14), the times that do not hold (the Kalman update, the blended currents, the SVD, the spectral derivative), an operator's cost, and the Hessian-vector products; and measure each platform's rate on its own machine.
- [ ] Measure which model each intake step needs: run `decipher` on the intake cases with each model as proposer, and plant faults for each model as reviewer ([](#design-knowledge-base-intake-models)).

## Open questions

- [ ] **Where do bindings live?** Inside the clause today. They could be entries of their own once many clauses share methods. Proposed: a glossary per notation, kept beside the language; a binding is neither the language (a scene means the same thing in every notation) nor the code (the code uses it and does not define it).
- [ ] **How is a model stored?** A model is a strategy that needs fitted state. The three in the knowledge base are all "undetermined" in every sentence, because no trained model is declared, so nothing has tested the format.
- [ ] **Where do events in time go?** Eddies, heatwaves and persistent emitters are not shapes in space.
- [ ] **Where does code-only detail live?** Chunking, caching and IO have no math. Proposed: scale adverbs and orchestration connectives, never new verbs.
- [ ] **How does a sentence ask for a sensitivity?** Detection needs a budget such as "see a source of 50 kg/h nine times in ten" before selection can rank its tests.
- [ ] **Should shared preconditions be stated once?** They are repeated in every mood of a strategy.
- [ ] **Who reads it first?** People browsing generated pages, or agents in the repos.
- [ ] **Who reviews findings?** A person, a pull request, or an automated check with a person signing off.
- [ ] **Is exploring its own use?** Proposed: a mode of learning, since it changes nothing.
- [ ] **Do input/output and delivery need core verbs?**
- [ ] **Where does cadence go?** "Daily" fits as a mood parameter and as a time budget.
- [ ] **Does documenting need a gate?** A strategy needs a link to code or a recorded search. It does not need to pass a scenario.
- [ ] **Is there a verb for validating?** Scenarios have metrics (relative error, skill, calibration, detection rate), and no clause checks an answer.
- [ ] **Which categories do the other courses query?** Maths, geospatial, numerical methods, scientific ML, modelling, operators, visualisation and apps have none.

## How we got here

Every decision is already written into the pages above as the design itself; this list only says when each was taken and why, oldest first.

:::{dropdown} Decisions, by date
| Date | Decision | Why |
| --- | --- | --- |
| 6 Dec 2026 | The bench is a core component: generators, referee physics, scenarios with known truth, and flaws that each name the concept, precondition or constraint they test | without known truth, verdicts, costs, translations and parses are unverified claims |
| 6 Dec 2026 | Constraints attach to one place each (property, mood, precondition, budget, compatibility); system constraints are ten declared cost axes plus two derived ones (money, energy), composed through the connectives | lets a whole pipeline be checked against its budget, not only each step |
| 6 Dec 2026 | Four uses (store and document, learn and apply, decipher and advise, critique and improve), separated by what each may change; pages are views those uses render | the uses share one selection but need different permissions; documenting fills in entries, only research changes the structure |
| 6 Dec 2026 | One math entry and contract per strategy, any number of code notations, checked against each other | the same strategy runs in SciPy, JAX, SQL or Rust depending on scale |
| 6 Dec 2026 | Plain keywords (category, shape, property, action, strategy, notation, demanded answer, unit of mastery), no registry codes | the codes carried no meaning and made the design hard to read |
| 6 Dec 2026 | Build on jejknowledge rather than start again; park its learner model and atlas | its selection already works; the parked parts outran the implementation |
| 6 Dec 2026 | Add syntax: the role ladder as phrase size, connectives as composition, nested recipes as recursion | jejknowledge can't express a pipeline, which is where GeoStack problems are hard |
| 6 Dec 2026 | A four-layer lexicon (core, general, domain, implementation); GeoStack is the geoscience domain plus one implementation, and a library may only implement words from its own layer or above | keeps the top of the vocabulary closed while it grows underneath |
| 6 Dec 2026 | The demanded answer is the mood, an input to selection, not a language | the same verb asked as a different question picks a different strategy |
| 6 Dec 2026 | Two leaves: rung ① primitives for computation, units of mastery for understanding | they answer different questions and both are needed |
| 6 Dec 2026 | A model sits on rung ③: a verb bound to its fitted nouns | settles noun versus verb for models |
| 6 Dec 2026 | The compatibility check between clauses is required for sentences | it is the type check that makes a parse valid |
| 8 Dec 2026 | A strategy is a method with one verb and a rung (primitive, algorithm or model); settings are a field of it | "strategy" had three meanings |
| 8 Dec 2026 | Selection has two stages: a verdict per clause, then plans for the chain under a rule per axis; a sentence may replace a rule | a chain can break a budget every step meets, and errors are not always independent |
| 8 Dec 2026 | A clause binds its nouns to a strategy's array contract | methods know nothing about the domain |
| 8 Dec 2026 | Preconditions are per mood | a method can be valid for one question and not another |
| 8 Dec 2026 | A named method is an alias for a phrase of steps, with a field for what it hides; a step must be an entry | names such as "matched filter" hide information |
| 8 Dec 2026 | Narrower verbs, each tied to a core verb, choose the candidates for a clause | a method for retrieving a column should not be offered for assimilating a state |
| 8 Dec 2026 | A method's verb is that of the step that produces its answer | the mass enhancement was filed as an integral and is an inversion |
| 8 Dec 2026 | Every strategy has a link to GeoStack code at a fixed commit, or a recorded search; the link says how the code differs | the code corrected two numbers in the entries, and the entries produced two design issues in the code |
| 8 Dec 2026 | Selection uses what the bench measured for a chain on the same sentence, in place of what its steps declare | a declared 50 % rejected a method the bench found within tolerance |
| 8 Dec 2026 | The knowledge base lives in the geostack repository, under `knowledge/`, with the design in `docs/design/` | it describes the whole stack, not one library |
| 8 Dec 2026 | The wind is one noun with a speed and a direction as parts; both flux methods bind both | each method reads the direction, and a contract that omitted it hid an input |
| 8 Dec 2026 | The bench leaves the knowledge base: runners, scenarios and results are parked in geobench (`dev`, `kb_bench/`), and the entries keep only the measurements | the bench is a separate task, and it was taking the effort the vocabulary needed |
| 8 Dec 2026 | A contract's dims may be symbols that a binding fills, with lifting and grouping; `group by` is the fifth connective | no strategy could take a field over time, and no phrase could loop over groups the data defines |
| 8 Dec 2026 | Two steps written for assimilation (the downhill update, the error from the curvature) take a symbol for their dims and serve a likelihood fit as well | the fit needed exactly those steps, and a second copy would have been the duplication the base exists to prevent |
| 8 Dec 2026 | A table is a compound noun of columns that share a dim; the heatwave table is rewritten so, and the `[record, field]` noun is removed | each column then carries its own units, and a group key can be one column |
| 8 Dec 2026 | A fitted model is kept as draws of its parameters, and a point method lifted over the draws answers with a distribution | a mean and a covariance forced a large-sample error formula on the step after a fit that had just been refused one |
| 8 Dec 2026 | Lifting multiplies time and memory by the size of the lifted dims; an input may lack them | a lifted cost was a number the binding made up |
| 8 Dec 2026 | A binding may state a cost of its own | the error of a conversion belongs to its factor, not to multiplying |
| 8 Dec 2026 | The domain layer is split by application, and an application may not build on another | reuse between applications has to go through the general layer, where it can be counted |
| 9 Dec 2026 | A course may seed a strategy before a sentence needs it; a seed is marked, names its course, chapter and family, and is invisible to selection until a clause binds it | the courses name the fundamentals of each area, and waiting for two sentences to need a sort left the most basic verbs nearly empty |
| 9 Dec 2026 | A strategy says at which scales it lives (in memory, at rest, distributed), and a word two courses teach at two scales is one entry | rule 7 had no field to be written in, and the first batch of seeds held five such doubles |
| 9 Dec 2026 | A strategy that came from a sentence may also name the courses that teach it, without becoming a seed | grouping by course left every older strategy in one pile, and a seed that restated an older one would have been a second entry for one word |
| 9 Dec 2026 | A seed's contract may be changed when a clause first binds it, and not after without a second sentence agreeing | four of the first eight seeds that were bound lacked an input or a dim symbol that only a noun made visible |
| 9 Dec 2026 | A power written after a unit symbol applies to the whole unit, so a unit of several factors is put in parentheses there | the variance of a rate in kg/h was checked against `kg h-12` |
| 9 Dec 2026 | A property `well_sampled` (no gap between two samples is longer than the shortest variation asked about), which linear interpolation needs | the tides sentence has two readings, and only the length of the gaps in the record decides between them |
| 9 Dec 2026 | The reduction of a group-by is a setting of the method | its second use reduced a pair of weights to an amplitude, where the first took a mean |
| 9 Dec 2026 | A property `independent_errors`, which the textbook error of a least squares fit needs; the trend sentence asks for an interval and declares it false | a sentence that reports a rate with no error was the weakest of the eleven, and the plain fit's error is wrong for monthly sea level |
| 9 Dec 2026 | A verb `regress` under estimation, and `map` for the two interpolations | a method filed under a core verb is a rival for every clause of that core; least squares was being judged for a spectrum |
| 9 Dec 2026 | Each of the four seed sentences has a clause where two methods compete, decided by a declared property (`free_of_outliers`, `indexed_on_key`, with the two above) | a sentence with one admitted method per clause tests the entries and not selection |
| 9 Dec 2026 | A strategy that is a step of a bound strategy counts as bound | `range_pruning` is used through the pruned scan; leaving it a seed would hide that |
| 9 Dec 2026 | Every strategy says what its name hides, and has an equation and a line of code; a test keeps it so | the browser's first three bars stood at 137, 100 and 145 of 166, and a page or a chapter that includes an entry showed a gap where one was missing |
| 9 Dec 2026 | The catalogue is a fourth application: sentences asked of the table that describes the data, with no pixel read | filed under methane or the ocean, the table of scenes would belong to one field, and the other could not build on it |
| 9 Dec 2026 | Measured numbers are copied from the bench's committed metrics files with the commit they came from, never typed; a record names its file under `evidence` | the four records had been typed from log lines that nothing kept, so no one could say which run they came from |
| 9 Dec 2026 | A link counts as run, and a strategy as measured, only with an evidence file | the progress bars counted claims; "Were run" falls from 7 to 0 until the GeoStack backend is a stage |
| 9 Dec 2026 | A `ran` record names the GeoStack run of its scenario as evidence, and its link names the commit that ran | geobench's `kb_geostack` stage runs the code at this repository's submodule commits; "Were run" is 7 again, now from files. The links moved to those commits: the linked code is unchanged, and two gaussx lines moved |
| 10 Dec 2026 | The page that shows the knowledge base is the Lexicon, in four books with a board each; its dictionary counts the language only, and bench runs and measurements are claims in its encyclopedia | the bench's progress sat on the knowledge base's board, as if the language were incomplete without it |
| 10 Dec 2026 | Four parts are renamed for what they are: `answer` → `question` (the kind of reply a sentence asks for), `axis` → `criterion` (what a method is judged on), `concept` → `principle` (a statement true of the world), `context` → `platform` (where a sentence is asked); inside a mood, `criterion` → `requirement`. Only verb, noun, property, clause, connective and question are grammar | the old names were not intuitive, and listing all of them as parts of speech hid which book each belongs to |
| 10 Dec 2026 | Five rules set the boundaries between the knowledge base, the bench, the stack and the courses ([Evidence](#design-knowledge-base-evidence)); selection ranks on declared claims and bench numbers become pointers (`exercised_in`), both agreed and not built | a number from the referee rung that replaces a declared claim swaps an honest guess for an optimistic one, because the referee's world is the one the matched filter assumes |
| 10 Dec 2026 | Built both: selection costs plans on declared claims only and attaches what the bench found as caveats with the scenario and its rung; `measured_by` and `ran` become `exercised_in` pointers, checked by `python -m geokb evidence` (was `measured`), and pages read the numbers from the mirror of the bench's files | rules 1 and 3 hold; the methane flux now selects the cross-sectional flux, since the mass enhancement's declared ±50 % is over the tolerance and a referee-rung number does not overrule it |
| 10 Dec 2026 | Thirteen sentences from the applications, each from a paper: geoapps and floods become applications with folders of their own, and three verbs (`cluster`, `differentiate`, `track`), fourteen principles, two criteria (`latency`, `human_effort`) and 26 strategies join the vocabulary | to see how the knowledge base grows when the applications, not the courses, ask the questions; no new question kind was needed, and every new clause has a rival method that one declared property rules out |
| 10 Dec 2026 | Fifteen sentences from the courses' tables of contents bind eighteen seeds; union-find moves to `cluster`, and the two ways of carrying an error, with their sampler, to a new verb `propagate_uncertainty` | so that the courses' methods are tested by questions a monitoring system asks; a method under a core verb is offered for every clause of that core, so a seed gets a narrower verb when it is bound |
| 11 Dec 2026 | Sixteen sentences from the operators course bind fourteen seeds; three verbs are added (`solve`, `regrid`, `decompose`), the factorisations and the Fourier transform move to `decompose` and the convolution to `observe`, and a regridding clause keeps the frame and not the grid | so that the operators course's methods meet their rivals on the course's own plume; rivals are given a shared mood where they answer the same question, and each pair has a property, a size or a tolerance that flips it |
| 11 Dec 2026 | Seventeen sentences from the numerical methods and scientific ML courses bind seventeen seeds and add no strategy; two verbs are added (`verify`, `decide`), and five seeds move off a core verb as they are bound | so that the courses' Gulf Stream example tests the stack's numerics and learning; the steppers are costed over a run and scored by the error their order leaves, so that a tolerance can decide between them |
| 11 Dec 2026 | The gaps the course batches left are closed: platforms are per worker and a sentence may be asked on several (`also_on`); reductions get the verb `aggregate`, apart from integrals; a test holds every general verb to two sentences; the expected-loss decision gets a fixed-threshold rival; the rivals the pages named are no longer seeds | so that memory no longer decides only because one machine was assumed, a clause sees only methods of its own kind, the rule of second use is checked and not just stated, and every rival a page names is judged |
| 11 Dec 2026 | Ten sentences bind the operators course's chapters 0, 12 and 15 and the last seeds of the numerical methods, scientific ML and modelling courses; three strategies are added, each linked to the stack | so that no method of those four courses waits as a seed, and the neural operator and the hypergradient each meet the rival their chapter sets against them |
| 11 Dec 2026 | Eighteen sentences for floods, extremes, the ocean, the catalogue and geoapps, each chosen plan a method first written for methane; the covariance contracts lose their methane dims | so that the general layer is tested as general: general strategies serving two or more applications go from 26 to 59, and two pairs of methods choose the other way when another application declares otherwise |
| 11 Dec 2026 | Twenty-seven sentences bind the last 31 seeds; five verbs are added (`transform_coordinates`, `visualise`, `encode`, `tile`, `smooth`) and nineteen seeds move off core verbs; patches loop by `for each`, one in memory at a time | so that every method the courses seeded is used by a sentence; the seed status stays for methods a course adds later |
| 11 Dec 2026 | Selection budgets storage, requests, latency and human effort, each from its criterion's `budget` key; a criterion says what a step that declares nothing counts (`undeclared`: zero, or its own time); a platform states `seconds_per_request`, and requests add to time; strategy pages list every declared criterion | the four were on the closed list and nothing compared them; with them, run lengths and packed bits, a cache and running again, have rivals that the bytes kept and the requests made decide. No earlier plan changes |
| 11 Dec 2026 | A cost's basis may be `cited`, `derived` or `measured`, each with what lets a reader check it; a measured cost is a constant fitted, by the knowledge base, to a geobench cost file at a cited form, and holds only if the form spreads at most twice; time, memory, storage and requests may be measured without review, accuracy only with one; a test holds the claims of competing strategies to a basis, with a list that only shrinks | the 184 claims that decide between methods were chosen by hand. The first batch grounds 24 of them (9 times, 15 memories) and changes no chosen plan; six times stay illustrative because their form does not hold at the sizes the clauses ask for |
| 11 Dec 2026 | A measured form may have two terms, a lower-order or fixed term and the leading one; the constants are those under which the form spreads least, scaled by the median, which for one term is the fit as before, and two more sizes than terms must have been timed | the dense solves spent as much at n ≤ 400 on moving the matrix and on the calls as on the n³ arithmetic: three more times are grounded, and no chosen plan changes |
| 11 Dec 2026 | The cost batch was run again with the SVD at five sizes, and every measured constant refitted to the new run; a constant moves with the machine's noise, and a form is kept only while it holds on the committed run | three sizes left the SVD's two-term fit one size to test it, and on five the form proposed first failed; the form Golub and Van Loan give holds at 1.92, the fourth form tried on that file. All 27 earlier forms still hold, the largest spread 1.83, and no chosen plan changes |
| 11 Dec 2026 | Sixty-one claims are grounded without a new measurement: an exact method's accuracy is derived as 0, with the rounding it leaves out named; orders of error and the sketches' bounds are cited; a time is derived only where it counts calls to a cost the clause binds (F, R, c), and a memory where it counts the arrays the method holds | a flop count derived by hand would sit beside measured operations in another unit, so array arithmetic waits for the bench; four numbers change to what their derivation gives (HyperLogLog's error 0.0163, a Bloom filter's 10 n / 64 numbers and 0.0082 false positives, 16 bytes a run) and no chosen plan changes |
| 11 Dec 2026 | A second cost batch times fifteen strategies whose notation runs as written, the detection tests and fluxes as the backend's own steps; its thirteen memories are measured, with the fewest terms that hold, and its times are held | memories are counts and came out the same on every run; times on the shared machine did not, so adopting a time on one run's spread would follow the noise; no chosen plan changes |
| 12 Dec 2026 | The knowledge base, the lenses and the courses move to their own repository, geoknowledge: the entries in `kb/`, the tool as the package `geokb` in `src/geokb/`, the pages in `docs/` | the libraries and their designs stay in geostack, and what the stack teaches and knows can grow and be published on its own site |
| 12 Dec 2026 | A measured time holds only if its form holds in every round of a file timed in rounds, as well as on the median its constants are fitted to; geobench times each batch three times over with the machine's rate beside each size | one run's spread followed the noise of a shared machine: rerun, three of thirteen measured times failed. On three rounds eight hold and five go back to illustrative, and the list of ungrounded claims grows for the first time, by those five; seven new times hold. No chosen plan changes; twenty times move |
| 12 Dec 2026 | A reverse-mode time is derived from the cheap gradient principle: a function with its vector-Jacobian product costs at most about four evaluations of the function (Griewank and Walther 2008), so a backward footprint is `4*M*R` and unrolled differentiation `4*K*F*N`; a cost of Hessian-vector products stays illustrative, as no constant for them is published; the flood clause states E = 500 areas, an illustrative count | the bound is an upper bound, so these times are conservative against the forward methods they compete with; no chosen plan changes, and the week of tower footprints takes four times as long |
| 12 Dec 2026 | A notation shows all the work its claim counts, so seven were completed (the Kalman update reads the covariance's columns, optimal interpolation returns its variance, the matched filter estimates its background), and the sampler's notation is HMC with a fixed number L of leapfrog steps, the L its claim counts; the strategies stated with a library are timed by geobench in an environment of its own | a claim fitted to code that does less than it counts is low, and a sampler whose steps adapt has no L to fit; one environment per batch of libraries keeps the default one small |
| 12 Dec 2026 | A measured cost used beyond the sizes the bench timed is marked, not refused: the plan keeps the declared number and carries a caveat with each size outside its range and the factor past the edge, read from the mirror of the bench as the bench's other caveats are | the form is the best guess outside the range, and refusing it would leave most large clauses with no cost; a caveat tells the reader which numbers rest on the form alone |
| 12 Dec 2026 | A measured time is judged on every run of its cost file the mirror holds: copying a new run keeps the last one under `costs/history/<batch>/<commit>.json`, the constants are fitted to each size's median over all their rounds, and the form must hold there and in most rounds, not in every one; geobench reruns a batch only when one of its packages moves | each rerun had moved a different handful of borderline times across the limit; pooled, a verdict is a property of the code and the machine, not of whichever run was mirrored last |
:::
