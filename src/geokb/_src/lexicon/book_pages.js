// ----- the four books: what each one is here, and how it works -----
// Each book leads with the name people already know, then what that name means in the Lexicon.
const BOOKS = {
  literature: {
    usually: "Everything written in a language: weather reports, diaries, novels. It is where a sentence like “the thermometer measured the temperature of the cold morning air” actually turns up, and it shows how words are used, not just the rules.",
    here: "Real problems from the ocean, methane, floods and other applications, each written as one sentence: what is given, and what the answer must be. Take updating today's sea level map: yesterday's map is the forecast, today's satellite tracks are the observations, and the answer is a new map with each cell's error. The Lexicon parses it into steps and, for each step, lists the methods that fit (here the Kalman filter) and why the others don't.",
    when: ["You want to see how a method is used on a real problem.", "You have a problem of your own and want one like it to start from."],
    example: "update_todays_sea_level_map",
    views: {
      sentences: ["Every worked problem, grouped by application.",
        "A sentence is one problem stated in full: what you are given, what you want, and how good the answer must be. The Lexicon parses it into clauses, one per step, and lists for each step the methods that fit and why the others don't. Updating today's sea level map has one step, assimilate, where the Kalman filter fits, Laplace 4D-Var fits too, and plain 4D-Var gives the wrong kind of answer.",
        "One row per sentence, with its summary. Group them by application (ocean, methane, extremes…) or by the kind of answer they ask for.",
        "update_todays_sea_level_map",
        "the problem the Kalman filter is chosen for."],
      concordance: ["Every word, with each sentence that uses it and the role it plays there.",
        "Every noun, verb and property, with each place it is used and the role it plays there: what a step takes in, what it gives back, or what it is given. Look up assimilate, the Kalman filter's verb, and you find it in both sea level problems, each time taking satellite tracks and giving back a sea level map.",
        "One row per word, with how many uses it has. A word no sentence uses yet is flagged: it is waiting for its first real use.",
        "assimilate",
        "the Kalman filter's verb, and the sentences that use it."],
      practice: ["Problems to work on yourself, by system and by rule.",
        "A practice problem is for you to solve. It is not one of the sentences, which the Lexicon parses and plans. It can point at one, and at the methods it trains: before you trust the Kalman filter with a sea level map, you may want to combine two uncertain readings by hand.",
        "A grid of systems against rules, where an empty cell is a corner with nothing to practise yet, then every problem. Each says how hard it is, which method it practises, and where its solution is, when it has one.",
        "gev_return_period",
        "the method behind the problem of two 100-year floods in ten years."],
    },
  },
  grammar: {
    usually: "The rules for how words combine. “The thermometer measured the temperature” is a sentence; “temperature the measured thermometer” is not, though the words are the same. And “the temperature measured the thermometer” is well formed but means nothing.",
    here: "Which nouns each verb takes in and gives out, which facts about your data a method needs, the phrases that keep coming back, and the order to learn things in. The Kalman filter's verb, assimilate, takes a forecast and observations and gives back an updated state, and it sits under the core verb inversion. Grammar is what lets the Lexicon say that a plan means something, not just that it is well formed.",
    when: ["You want to know what a verb like assimilate takes and gives.", "You want to learn the field in an order that builds up."],
    example: "assimilate",
    views: {
      grammar: ["The parts of speech and the verbs, from the eleven core verbs down.",
        "The parts of speech: verbs (what a step does), nouns (what it works on), properties (facts about the data), clauses (one step), questions (the kind of answer wanted) and requirements (how good it must be). Then the verbs as a tree: eleven core verbs, with narrower verbs under them. Assimilate, the Kalman filter's verb, sits under inversion.",
        "A card for the parts of speech, each told with our sentence first. Then the verb tree, one core verb at a time with its narrower verbs and their methods, and the facts about data that methods need.",
        "assimilate",
        "it takes a forecast and observations and gives an updated map; three methods carry it out."],
      phrasebook: ["Patterns of steps that recur across applications.",
        "Patterns bigger than one method and smaller than a whole problem, which come back across applications, so you learn them once. Updating today's sea level map is a single step, the Kalman filter, so it needs no pattern. Longer problems do: map, then estimate is a chain that fills the gaps in a sea surface temperature map and then gives its error, and fills the gaps in a tide gauge record and then gives its spectrum.",
        "One card per pattern, with each place it is used and the applications that share it. Open one to see the steps it joins.",
        "",
        ""],
      atlas: ["The whole knowledge base at once: across the layers, and down from a sentence to its primitives.",
        "The knowledge base seen whole. Across: how many entries each layer (core, general, domain, implementation) and each application holds, and how much the stack implements. Down: a sentence broken into clauses, then the method chosen for each, such as the Kalman filter, then the steps under it, down to the primitives.",
        "Across: a table of how many entries each layer and each application holds, and which general methods several applications share. Down: each problem opened into its steps, the method chosen for each, and what that method is built from.",
        "",
        ""],
      syllabus: ["Each course's methods in an order you can follow.",
        "For each course, its words in an order you can learn them: anything a method is built from comes before it. The Kalman filter comes after error propagation, which it is built on. The sentences that use a method are its exercises.",
        "Pick a course. Each step lists what to learn, its chapter, and how many exercises (sentences that use it) it has.",
        "",
        ""],
    },
  },
  dictionary: {
    usually: "Where you look up thermometer, measure or cold: what each means, its part of speech, how it is used, and words like it.",
    here: "One entry for every method and every word. The Kalman filter's entry says what it does (correct a forecast with an observation, weighting each by how uncertain it is), what its name hides (Gaussian, unrelated errors with covariances you rarely know), its maths, its code, and its contract: what goes in, what comes out, and what must be true of your data.",
    when: ["You met a method in a paper and want to know what it really assumes.", "You want the maths or the code behind a name."],
    example: "kalman_update",
    views: {
      methods: ["Every method, grouped by the verb it carries out.",
        "A method is one way to carry out a verb: the Kalman filter is one way to assimilate, 4D-Var another. Each comes with its maths, its code, what its name hides, and a contract: what goes in, what comes out, and what must be true of your data.",
        "One row per method, with its summary. Group them by verb, by course, by family, by scale, or by status.",
        "kalman_update",
        "its name hides Gaussian, unrelated errors with covariances you rarely know."],
      words: ["The nouns, verbs and properties that methods are described with.",
        "The vocabulary that methods and problems are written in. Nouns are what a step works on or produces (a forecast, today's satellite tracks). Verbs are what a step does (assimilate). Properties are facts about your data that a method may need: the Kalman filter's error bars need a linear regime and Gaussian noise.",
        "One row per word, with its definition. Group them by part of speech, by layer, or by application.",
        "linear_regime",
        "a property the Kalman filter needs before its error bars can be trusted."],
      notation: ["The house notation: one letter, one meaning, for every symbol the maths uses.",
        "Every symbol the maths of the methods is written in, with one meaning each: the letter, its shape, where it is known, its name in code, what papers write instead, and what never to write. The Kalman filter's update reads x̂ = x + K (y − h(x)): x the state, y the observations, h the observation operator, K the Kalman gain, each a symbol here. Each decision that settled a clash (λ for wavelength, not longitude, on a page with a spectrum) is listed with what it changed.",
        "One card per symbol: the symbol in its box, its meaning, and chips for its shape, where it is known and its code name. Group them by topic, by letter, by what papers write, or see the decisions.",
        "sym.gain",
        "the K of the Kalman filter, what papers write for it, and what it never means."],
      thesaurus: ["Each method's neighbours, and what tells them apart.",
        "For each method, the methods close to it and what tells them apart. The Kalman filter's neighbour is Laplace 4D-Var: both assimilate and give the same kind of answer, and two facts about your data separate them, whether a forward model is available and whether the regime is linear. Two rivals that differ in only one fact are a minimal pair, like two words that differ in only one letter.",
        "One row per method, with how many neighbours it has of each kind: rivals, the same method at another scale, near rivals that answer with a different requirement. Open it to see them and what tells them apart.",
        "kalman_update",
        "its one neighbour, and the two facts that separate them."],
      rivals: ["Methods that nothing in a problem can tell apart, so only cost chooses.",
        "Pairs of methods that nothing you could say about your problem tells apart: the same question, the same requirement, the same preconditions, the same contract. Selection keeps both and ranks them by time and memory alone. The Kalman filter has no such twin, because something always separates it from 4D-Var; convolution and FFT convolution do.",
        "One card per pair: what they share, and what might separate them. Naming the fact that tells a pair apart is a change to the knowledge base.",
        "convolution",
        "it and FFT convolution give the same answer; only the cost differs."],
      rosetta: ["Each method written in every notation: maths, Python, and more.",
        "Every method against every notation it is written in: the maths, NumPy, JAX, Rust and so on, like the same decree carved in several scripts. The Kalman filter is written in four: TeX, NumPy, JAX and Rust. An empty cell is a method with no form in that notation yet.",
        "A grid: methods down, notations across, ✓ where one form was checked against another. Pick a notation it has and one it lacks to find what is missing.",
        "kalman_update",
        "one method, four notations, side by side."],
      code: ["Where each method lives in the GeoStack libraries.",
        "Every link from a method to the code that carries it out in the GeoStack libraries, pinned to one version of that code, with the state of the link. The Kalman filter points to two functions in gaussx: kalman_gain, which weighs the forecast against the observations, and etkf_analysis, an ensemble form of the same update.",
        "One row per link: the method, the library, and the functions it points to. Group them by library or by the state of the link.",
        "kalman_update",
        "its two functions in gaussx."],
    },
  },
  encyclopedia: {
    usually: "Facts about the world the words describe, each with a source. The dictionary says what a thermometer is; the encyclopedia says how it works, how accurate it is, and who found that out.",
    here: "Claims about each method, each with its source: how its time and memory grow, how accurate it is, how its code behaved on the bench. For the Kalman filter, its memory grows as the square of the number of map cells, measured on the bench. It also holds how each method misleads or fails, and the field guide that narrows a verb down to the methods that fit.",
    when: ["You need to choose between methods that would all work.", "You want to know how a method goes wrong before you trust it."],
    example: "kalman_update",
    views: {
      claims: ["Every claim, grouped by source, by criterion or by verb.",
        "A claim is one statement about a method, with its source: how its time or memory grows, how accurate it is, or how its code behaved when the bench ran it. The Kalman filter has three: its time, an illustrative figure; its memory, measured on the bench, which grows as the square of the number of map cells; and its accuracy, which depends on the data. A bench claim is true of the simulated world that produced it, not of real scenes.",
        "One card per method, with its claims side by side. Group them by source, by criterion (time, memory, accuracy), or by verb.",
        "kalman_update",
        "three claims, each with where it comes from."],
      usage: ["How each method misleads or fails, and why selection passed it over.",
        "How each method misleads or fails: what its name hides, where the code differs from the maths, how the problems it serves get misread, why selection passed it over, and the caveats on the plans that use it. For the Kalman filter: a sea level problem that never says what the noise is like is misread, and the plans for today's sea level map use it on more cells than it was ever timed on.",
        "One row per method, with how many warnings of each kind it has. Group them by verb, or by why selection passed them over.",
        "kalman_update",
        "every warning about it, in one place."],
      guide: ["The questions that narrow a verb down to the methods that fit.",
        "A key, like a field guide. For each verb it asks what you know about your problem, in the order selection judges methods (the kind of answer, how good it must be, then facts about your data), until only the methods that fit remain. Assimilate, asking for a distribution with minimum variance, ends at the Kalman filter.",
        "Pick a verb, then follow the questions down to the methods. Where only one method needs a fact, it is shown beside that method; at the end, what still tells the methods apart and what each costs.",
        "",
        ""],
    },
  },
};
const NATURAL = {
  sentences: "“The thermometer measured the temperature of the cold morning air” says something complete: a verb (measured), the things it acts on (the thermometer, the temperature), and details that pin it down (cold, morning).",
  concordance: "A concordance lists every sentence a word appears in, and the part it plays there. Look up measured and you find our sentence, with the thermometer doing the measuring and the temperature being measured: how the word is really used, not only how it is defined.",
  practice: "Nobody learns to read a thermometer from the word alone. You hang one outside, write down the temperature every morning, and see where you go wrong.",
  grammar: "In our sentence, thermometer, temperature and air are nouns, measured is the verb, and cold is an adjective. Each verb takes certain nouns: the thermometer measured the temperature, but the temperature cannot measure the thermometer.",
  phrasebook: "Some phrases come back whole: “of the cold morning air” follows measured, read and recorded alike. You learn it once and reuse it.",
  atlas: "Step back from our one sentence to the whole language: how many words it has, which are everyday words and which belong to weather forecasters, and how they relate.",
  syllabus: "To read our sentence you first learn thermometer, temperature and measure, then how they combine. Each lesson uses only what came before.",
  methods: "Measure is a general verb. You can measure the temperature with a glass thermometer, with a digital one, or by putting your hand out of the window: all ways to measure, and which you pick depends on what you have and how exact you need to be.",
  notation: "A weather diary writes the cold morning air as T = 3 °C: one letter for the temperature, declared once at the front, so nobody reads T as the time. A key of abbreviations at the front of a dictionary does the same for the whole book.",
  words: "Our sentence's words are nouns (thermometer, temperature, air), a verb (measured) and an adjective (cold). A dictionary defines each one and says which part of speech it is.",
  thesaurus: "Measured, read and checked are close in meaning but not the same: you read the thermometer, you measure the temperature. The difference decides which word fits.",
  rivals: "Sometimes two words really are interchangeable: the thermometer measured, or recorded, the temperature. Nothing in the sentence picks one, so you choose by taste.",
  rosetta: "Our sentence in English, in Spanish (“el termómetro midió la temperatura del aire frío de la mañana”) and as a line in a weather diary (“7:00, 3 °C”) says the same thing in three scripts. Reading one against the others checks each.",
  code: "A bilingual dictionary gives, for measure, its translation: medir. Here the other language is code.",
  claims: "The dictionary says what a thermometer is. The encyclopedia states facts about thermometers, each with a reference: how accurate one is in cold morning air, how long it takes to settle, how a digital one works.",
  usage: "A usage guide warns where words mislead: “the temperature of the morning air” sounds like the air over the whole town, but the thermometer measured the air on one balcony, in the sun or in the shade.",
  guide: "A field guide asks questions until one answer is left: is the thermometer glass or digital? does it hang in the sun or in the shade? Answer them and you know which one measured the cold morning air.",
};
const BOOK_ORDER = ["literature", "grammar", "dictionary", "encyclopedia"];
const BOOK_COLOUR = {literature: "sentence", grammar: "verb", dictionary: "method", encyclopedia: "code"};
const BOOK_NAME = (tab) => (TABS.find(([key]) => key === tab) || ["", ""])[1];
function bookCount(tab) {
  if (tab === "literature") return `${local("sentence").length} worked problems`;
  if (tab === "grammar") return `${G.verbs.length} verbs, ${G.parts.length} parts of speech`;
  if (tab === "dictionary") return `${local("strategy").length} methods, ${narrow(Object.values(E).filter((entry) => WORDS.includes(entry.part))).length} words`;
  return `${narrow(C, (claim) => E[claim.about]).length} claims`;
}
function booksMap() {
  // how the books lean on each other: a U from the literature round to the encyclopedia
  const node = (tab) => `<a class="bm-node bm-${tab}" href="${bookHref(tab)}"><b>${esc(BOOK_NAME(tab))}</b><span>${esc(BOOK_SAYS[tab][0])}</span><small>${esc(bookCount(tab))}</small></a>`;
  const arrow = (area, across, label) => `<div class="bm-arrow" style="grid-area:${area}"><i class="h">${across}</i><i class="v">↓</i><span>${esc(label)}</span></div>`;
  return `<div class="booksmap">` + node("literature") + arrow("a1", "→", "each problem is parsed by") + node("grammar") +
    arrow("a2", "↓", "each step is done by a method in") + node("dictionary") + arrow("a3", "←", "each method is backed by") + node("encyclopedia") + `</div>`;
}
function bookViews(tab) {
  return `<div class="paths">${SUBS[tab].map(([key, label]) => `<a class="path" href="${bookHref(tab, key)}"><b>${esc(label)}</b><span>${esc((BOOKS[tab].views[key] || [""])[0])}</span></a>`).join("")}</div>`;
}
function bookViewsFull(tab) {
  // each view explained: what it is, what you see there, and one entry to try
  return `<div class="vws">${SUBS[tab].map(([key, label]) => {
    const [, what, see, tryId, why] = BOOKS[tab].views[key] || [];
    return `<div class="vw"><div class="vw-head"><h3>${esc(label)}</h3><a class="vw-open" href="${bookHref(tab, key)}">Open ${esc(label.toLowerCase())} →</a></div>` +
      (NATURAL[key] ? `<div class="vw-lang"><span class="sl">In everyday language</span><p>${esc(NATURAL[key])}</p></div>` : "") +
      `<div><span class="sl">Here</span><p>${esc(what || "")}</p></div><div class="vw-more"><div><span class="sl">What you'll see</span><p>${esc(see || "")}</p></div>` +
      (tryId && E[tryId] ? `<div><span class="sl">Try</span><p><a href="#${esc(tryId)}"><b>${esc(title(E[tryId]))}</b></a>: ${esc(why)}</p></div>` : "") + `</div></div>`;
  }).join("")}</div>`;
}
function bookBody(tab) {
  const book = BOOKS[tab], example = E[book.example];
  return `<div class="bk-says"><div><span class="sl">In everyday language</span><p>${esc(book.usually)}</p></div><div><span class="sl">Here</span><p>${esc(book.here)}</p></div></div>` +
    `<div><span class="sl">Come here when</span><ul class="bk-when">${book.when.map((line) => `<li>${esc(line)}</li>`).join("")}</ul></div>` +
    (example ? `<div><span class="sl">A page to try</span><p><a href="#${esc(example.id)}"><b>${esc(title(example))}</b></a> <span class="soft">${esc(summaryOf(example).slice(0, 120))}${summaryOf(example).length > 120 ? "…" : ""}</span></p></div>` : "");
}
function viewBooks() {
  return `<div class="stack" style="gap:4px"><div class="crumb"><a href="#">Home</a> › The four books</div><h1>The four books</h1></div>` +
    `<p class="lead">Every language comes with four kinds of book. A <b>dictionary</b> says what each word means. A <b>grammar</b> says how words combine into sentences that make sense. Its <b>literature</b> is what people have actually written with it. And an <b>encyclopedia</b> says what is true of the world the words describe.</p>` +
    `<p class="lead">The Lexicon treats computing about the world as a language. Its words are methods and the data they work on; a problem is a sentence. So it has the same four books, each the same knowledge seen a different way. Here is what each one means here, and how they lean on each other.</p>` +
    `<section class="stack"><h2>How they fit together</h2>${booksMap()}<p class="soft">Take updating today's sea level map. The literature holds the problem as a sentence. The grammar parses it into a step whose verb is assimilate: correct yesterday's map with today's satellite tracks. The dictionary holds the method for that step, the Kalman filter, with what it assumes. The encyclopedia holds what it costs, how its memory grows with the size of the map, and where those numbers come from.</p><p class="soft">Step by step, with the numbers: <a href="${bookHref("literature")}">one problem, drawn</a>.</p></section>` +
    `<section class="stack"><h2>What each book holds</h2><p>Each book is read in a few ways, called views. Here they all are on one map.</p>${viewsMap()}</section>` +
    BOOK_ORDER.map((tab) => `<section class="bk bk-${BOOK_COLOUR[tab]}"><div class="bk-head"><h2><a href="${bookHref(tab)}">The ${esc(BOOK_NAME(tab).toLowerCase())}</a></h2><span>${esc(BOOK_SAYS[tab][0])} · ${esc(bookCount(tab))}</span></div>` +
      bookBody(tab) + `<div><span class="sl">Inside</span>${bookViews(tab)}</div></section>`).join("") +
    `<section class="stack"><h2>And one more: coverage</h2><p>Not a book but a progress report: how much of each book is filled in, what nothing uses yet, and how much of it the stack implements. <a href="${bookHref("progress")}">Open coverage</a>.</p><p>How the books are built, checked and grown: <a href="#/hood">under the hood</a>.</p></section>`;
}
function viewBookHome(tab) {
  return `<div class="stack" style="gap:4px"><div class="crumb"><a href="#/books">The four books</a> › ${esc(BOOK_NAME(tab))}</div><h1>The ${esc(BOOK_NAME(tab).toLowerCase())}</h1><div class="idline">${esc(BOOK_SAYS[tab][0])} · ${esc(bookCount(tab))}</div></div>` +
    `<section class="bk bk-${BOOK_COLOUR[tab]}">${bookBody(tab)}</section>` +
    (tab === "literature" ? `<section class="stack"><h2>One problem, drawn</h2><p>A sentence here is a problem stated in full. The Lexicon turns it into a plan in five stages, each the work of one book. With today's sea level map:</p>${planStrip()}</section>` : "") +
    (tab === "dictionary" ? `<section class="stack"><h2>One entry, drawn</h2><p>The Kalman filter's entry says it corrects a forecast with an observation, weighting each by how sure it is. With a thermometer:</p>${kalmanBlend()}</section>` : "") +
    (tab === "encyclopedia" ? `<section class="stack"><h2>One choice, drawn</h2><p>Evidence matters most when more than one method fits. For today's sea level map, selection sorts every method of the step:</p>${selectionFunnel()}</section>` : "") +
    `<section class="stack"><h2>What's inside</h2>${bookViewsFull(tab)}</section>` +
    `<p class="soft">How this book connects to the other three: <a href="#/books">the four books</a>.</p>`;
}
