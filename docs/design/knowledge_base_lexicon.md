---
title: "The Lexicon"
subtitle: "Knowledge base · design · built · 10 December 2026"
short_title: Lexicon
label: design-knowledge-base-lexicon
description: "The Lexicon is one HTML page, written from the knowledge base's entries at every docs build, that shows the dictionary, the encyclopedia, the grammar and the literature, each with a progress board, and a gallery of figures to reuse."
date: 2026-12-10
keywords:
  - knowledge base
  - lexicon
  - geokb
---

+++ {"part": "abstract"}

The Lexicon is the knowledge base read as four books: a dictionary, an encyclopedia, a grammar and a literature, each with a board that says how far it has come. It is one HTML page, written from the entries in `kb/` every time the docs are built, so the page on this site is always the knowledge base at the commit the site was built from.

+++

{button}`Open the Lexicon <https://jejjohnson.github.io/geoknowledge/lexicon.html>`

**Status.** Built; redesigned on 17 December 2026 as a reference with a contents menu. The page opens on a search and a finder; everything below says what it shows and how it is made.

## What it is

The knowledge base is a few hundred YAML entries, and a person cannot read it as files.
The Lexicon is the reader for it: one page that works on a phone and a laptop, laid out like a library's reference docs.
It replaces the page that was called "GeoStack knowledge base"; that name stays with the project (the entries, `geokb`, [the design](#design-knowledge-base)).

## The layout

- **Two running examples** carry every explanation. Each starts from everyday language, with one sentence everyone knows ("the thermometer measured the temperature of the cold morning air"), then says what the part means here, with one method most technical readers know: the Kalman filter, updating today's sea level map (`update_todays_sea_level_map`).
- **The home page** says how the Lexicon works (the two sentences side by side, then one problem followed through the four books), offers where to start, and ends with a search and a finder that walks the field guide one question at a time (the verb, the kind of answer, what the answer must be, then each fact that tells the remaining methods apart) and shows the methods that fit, with what each still needs.
- **The four books** (`#/books`) say what each book usually is and what it is here, with a map of how they lean on each other; each book opens on an overview (`#/dictionary` and so on) that explains each of its views, with an entry to try.
- **Under the hood** (`#/hood`) says how the entries become this page, how they are organised, parsed, selected, grown and checked, and the technology; **Help** (`#/help`) holds the glossary.
- **Practice** (`#/literature/practice`) holds the problems a student works on, from the `practice/` folders: a grid of systems against rules, then each problem with its difficulty, the method it practises and, when there is one, its solution in the maths course. The same problems are listed on the page of their system, their rule, their method and the sentence they lead to.
- **Activities** (`#/activities/discovery`, and the same for monitoring, attribution and analysis) hold the questions people ask of any system. A row under the map opens them, and the chooser narrows them. Each page says what to check first and what a good answer is scored on, then lists the questions that name the activity and the methods that answer them. A kind of attribution with no question yet is shown as a gap.
- **The map** opens the home page: the systems, the rules they obey, and the grammar both are written in. Each system, each of its applications (`#/systems/earth/ocean`) and each kind of rule (`#/rules/physics`) has a page: its worked problems, its own methods, and the shared methods those problems use. An application with a card (`card.yaml`) also shows what the card says: what there is, what changes it, how it is seen, what to do about it, and the models that answer it. A model's page lists the choices it makes. A dashed system is agreed and holds no entry yet; the list is `PLANNED` in `lexicon/places.js`, and a name leaves it when the system gets its `system.yaml`. A method's page says **where it is used**, by application, and which others could use it.
- **The app bar** holds the menu, the chooser, the search and help. The menu opens one contents drawer at every width: the books and the pages above, then the open book's views, then every entry of its kind (methods by verb, words by part, sentences by application), with a filter.
- **The chooser** ("In: Everything") says which system, or which of its applications, the reader is in. It narrows the books, the counts, the search and the finder to the entries that place may build on: its own, its system's, and those of the rules it obeys. The validator's rule decides (`entries.may_build_on`, read through `tree.py`), so the page never offers what a stored sentence could not use. Each narrowed page says how many entries it leaves out, an entry outside the place still opens, and the pages about the whole knowledge base (the Grammar, Progress, Under the hood) are never narrowed.
- **Schematics** draw the running examples: the two sentences part by part, the Kalman blend as a forecast and a thermometer reading, selection's verdicts as a funnel (from the stored parse), and the layers as a ladder.
- **The entry**, in the middle, opens with its readable name, its id, its tags, what it does and what the name hides, then the sections below.
- **The Gallery** (`#/gallery`) is a section beside the books, not a book: figures to reuse, with a search and filters (see below). A method's page shows its own under "Figures of this method".
- **The rail**, on the right, lists the entry's sections, draws its neighbourhood (what it points at and what points at it), and links its neighbours, its users, its code in the stack and its chapters. Under 1180 px it moves below the entry.
- **The search** (`/` or Ctrl-K) ranks a name that starts with the words first, then one that holds them, then an alias, then the text; arrow keys move and Enter opens.
- **Every page has an address**: `lexicon.html#kalman_update` is an entry, `#/dictionary/thesaurus` a view of a book, `#/search/plume` a search, `#/books`, `#/hood` and `#/help` the guide pages. The browser's back button and links from the docs work. Every address but an entry's can end in `?in=earth/ocean`, the place chosen.

The four books are set out in the design; in short:

- the **grammar** is how concepts combine (parts of speech, clauses, preconditions, selection);
- the **dictionary** is one entry per word and method (what the name hides, its notations, its links to the stack);
- the **literature** is what has been said (the sentences with their parses, the applications and the chapters);
- the **encyclopedia** is every claim about a method in the world (time, memory, accuracy, how it behaved on the bench), each with its source.

## The books

| Tab | Shows | Each item opens |
| --- | --- | --- |
| Progress | one board per book (below) | the entries a bar counts as missing |
| Dictionary | five lists: **methods**, grouped by verb, course, family, scale or status; **words** (nouns, verbs, properties and the other parts), grouped by part, layer or application; the **thesaurus**, every method grouped by verb or by its closest neighbour, with the rival pairs nothing tells apart; the **unseparated rivals**, the pairs no precondition or quality budget tells apart, each with the properties that might; the **Rosetta Stone**, a grid of methods by notation, grouped by verb, filtered by a notation a method has and one it lacks; and **links to the stack**, grouped by library, status, stack layer or verb | an entry page: what the name hides, its notations (equation and code), its contract and preconditions, its links to the stack, the sentences and chapters that attest it, the claims about it, its neighbours in the Thesaurus, and the method in every notation side by side |
| Encyclopedia | two lists: **claims** about each method, grouped by source, by criterion (time, memory, accuracy and the rest) or by verb; and the **usage guide**, every method grouped by verb or by why selection passed it over | the method it is about; its page shows "How it misleads or fails" (the Usage Guide) |
| Grammar | four views: **parts and verbs** (the parts of speech; the verb tree, with the core verbs, the narrower verbs under them, the nouns each takes in the literature and the methods that carry it out; the properties, with who needs and who declares them; the words nothing uses yet, in any role); the **Phrasebook**, every binding idiom and phrase with its uses; the **Atlas**, across (entries by layer and application, the reuse of general methods, the stack's coverage) and down (each sentence's chosen plan unfolded to its primitives, each compound noun into its parts); and the **syllabus** of each course, its words in learning order | the verbs, nouns, properties and sentences it names |
| Literature | two lists: **sentences**, grouped by application or by question, each with its parse tree, the verdict on every method in every clause, and its plans, with the chapters of the courses that include a generated block; and the **concordance**, every noun, verb and property grouped by part or by the role it plays where it is used | the words and methods in each parse; a word's page, with its uses by role ("Used in") and what it is found with ("Found with") |
| Gallery | every figure as a small preview with its caption, searched by any word and filtered by standard plot, method, shape of the data, dataset and what was measured; a switch chooses the caption's level (intro, working or deep) | the figure's page: the image, the interactive version, the three captions, its methods and data, the pages that use it, a MyST block to paste, and the script and saved fits it was drawn from |

Every name on an entry page that is an entry is a link, so the page can be read as a graph as well as a list.

## What the boards count

Each book keeps its own board, and none counts what the bench has done: the bench's progress is [geobench's results page](https://github.com/jejjohnson/geobench/blob/main/docs/kb/results.md).

| Book | Counts |
| --- | --- |
| Dictionary | for every strategy: says what its name hides; has an equation; has a line of code; was looked for in the stack; is linked to code in the stack; is used by a sentence; is taught in a built chapter; is attested (used by a sentence or taught). Also the links to the stack by status and by library, and the strategies per course |
| Literature | the sentences by application, the readings accepted and rejected, and the chapters that teach a block |
| Grammar | the verbs, nouns and properties that at least one sentence exercises |
| Encyclopedia | the claims by source (illustrative, depends on the data, the bench, a code default, not said) and by criterion |

A bar that is not full links to what is missing, by name, so the board is also a to-do list.
The dictionary's first bars are full today; its attestation bar is not, and that is the one the design says to fill, by writing sentences rather than entries (Rules against bloat, rule 11).

## The Gallery

One figure often serves several pages: the map of a wrong reading in Spain opens a first lesson on outliers, and also supports a tutorial on expectation propagation.
So a figure is an entry of its own, `fig.<slug>`, and a page reuses it instead of drawing it again.

```yaml
- id: fig.spain_misdated_reading
  part: figure
  title: One wrong reading, two noise models
  teaches: >                       # one idea, in one sentence
    With Gaussian noise one wrong reading bends the map; with Student-t noise the map ignores it.
  shows: >                         # what the picture holds, for a reader who cannot see it
    Three maps of Spain on 8 March 2016: …
  methods: [gaussian_process_regression, expectation_propagation]
  plots: [field-map, difference-maps]
  data: {dataset: GHCN-Daily, variable: daily maximum temperature, structure: point_network}
  captions: {intro: …, working: …, deep: …}
  source: {repo: …, commit: …, script: …, html: …, png: …, fits: [ … ]}
```

- **Tags, not folders.** A figure is found by its methods, standard plots, dataset, variable and shape of the data, so it can be found from several sides and moves nowhere.
- **Plots are named by the question they answer.** `plots` lists the [standard plots](https://jejjohnson.github.io/geobench/standard-plots) that the figure's panels hold, so the same plot can be compared across methods: `mean-and-spread` finds every map drawn beside its uncertainty. It says what a panel is for, not that geobench's function drew it. Three names are the Gallery's own and not among geobench's defaults: `track-map` (where the readings are), `cloud-gaps` (what the satellite really saw) and `filled-gap` (a hidden stretch of a series, predicted). An empty list says that no plot of the list fits.
- **Levels are captions.** The picture is the same for a newcomer and an expert; what is said about it changes. A simpler version of the picture is a `variants` item of the same id, with its own `name`, `shows`, `html` and `png`.
- **Used in is read, not typed.** The docs pages are searched for the figure's address, `figures/<slug>.html` or `.png`, each time the Lexicon is written.
- **A figure is not a use.** It does not attest a word or a method: only a sentence or a chapter does.

**The pictures are outside this page and outside git.** The Lexicon holds the records; a card loads its small preview when it comes into view, and the image and the interactive version open on a tap.
DVC tracks them in `gallery/published/`: git holds only the pointer, `gallery/published.dvc`, and the files are in the same Azure store as geobench's results, so a picture geobench already tracks takes no extra space.
The docs workflow pulls them and publishes them at fixed addresses: `https://jejjohnson.github.io/geoknowledge/figures/<slug>.html`, with `.png` for the image and `.webp` for the preview.

To add or redraw a figure:

1. Write or change its record in the `figures.yaml` beside its application's entries, and run `pixi run kb-validate`.
2. In a geobench checkout with its data (`pixi run data-pull`), have the page and the still where `source` says.
3. Run `pixi run pack-figures <geobench checkout>`, which gathers the pictures and makes the previews, then `pixi run data-add` and `pixi run data-push`. Commit `gallery/published.dvc`.

`data-push` and `data-pull` read the store's address and its token from the `AZURE_STORAGE_*` variables (`.env.example`), and the docs workflow reads them from the repository's Actions secrets of the same names.
The workflow keeps the pictures it pulled in its cache, so it needs the token again only when the figures change or the cache is dropped (GitHub drops one that is unused for a week).
If the token has expired by then, the site is still deployed, with the last pictures in the cache if there are any, and the run carries a warning that says what to replace.

## How it is made

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" aria-label="How the Lexicon page is written" style="max-width: 520px"><div class="gs-pair"><div class="gs-step gs-step-data"><span class="gs-name">kb/*.yaml</span><span class="gs-q">the entries</span></div><div class="gs-step gs-step-fit"><span class="gs-name">docs/courses/</span><span class="gs-q">which chapters include a block</span></div></div>
<div class="gs-join"><span class="gs-join-head"></span></div>
<div class="gs-step gs-step-describe"><span class="gs-name">browser_data</span><span class="gs-q">one JSON record: entries, grammar, claims, progress</span><span class="gs-libs">geokb lexicon: load and check</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">written into</span></div>
<div class="gs-step gs-step-none"><span class="gs-name">lexicon.html, the template</span><span class="gs-q">the frame of the page; its styles and script come from the parts in lexicon/</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-assemble"><span class="gs-name">docs/design/pages/lexicon.html</span><span class="gs-q">the page this site serves at /lexicon.html, rewritten at every docs build</span></div></div>

:::{div}
:class: gs-figcap
The Lexicon is a view, not a source: it is written from the entries and the course pages at every docs build.
:::
::::

`python -m geokb lexicon` loads the entries, reads the course pages for the chapters that include a generated block, and turns both into one JSON record: every entry with its fields, the ids it points at and the ids that point at it, the grammar, the claims and the progress.
It writes that record into a template whose script draws the tabs from it, so the page is one file and needs no server.
The template is kept in parts: `src/geokb/_src/lexicon.html` holds the frame and lists the styles and scripts of `src/geokb/_src/lexicon/`, one file per concern, and the build puts them back together in that order.
Only the maths typesetting (KaTeX), the fonts and the Gallery's pictures are fetched from the web.

**The page is deterministic.** Entries, keys and lists are written in a fixed order and nothing reads the clock, so the same entries give the same bytes.
That is what lets the site build it and not keep it: the docs workflow runs `pixi run kb-lexicon` and, when its cache lacks the pictures, `pixi run data-pull` before `myst build`, at every push to `main`, and the file is not committed (`.gitignore`).
A change to an entry therefore reaches the page with the next deploy, and the page cannot fall behind the entries the way a committed copy could.

The build then copies it to `lexicon.html` at the root of the site, so its address stays the same however often the page changes. A file a page links to directly would be published by MyST under a name with a hash of its content, a new address at every change, so the pages link to the fixed one.

**It shows, it does not decide.** The Lexicon computes nothing that selection, the validator or the renderer do not compute already; it lays their results out.
A verdict on the page is the verdict `python -m geokb select` prints, and a claim is the claim stored in its entry.

## Write it yourself

```bash
pixi run kb-lexicon                                    # docs/design/pages/lexicon.html
pixi run python -m geokb lexicon --out /tmp/lexicon.html   # anywhere else
pixi run data-pull                                     # the Gallery's pictures, into gallery/published/
```

Run `pixi run kb-lexicon` before `pixi run docs` or `pixi run docs-serve`, so the button above works in a local build too.
