// ----- the introduction: what the Lexicon is, one worked example through the four books, and where to start -----
const BOOK_SAYS = {
  literature: ["Worked problems", "the literature", "A problem, written as a sentence"],
  grammar: ["How it fits together", "the grammar", "Parsed: nouns, verbs and properties"],
  dictionary: ["Methods and words", "the dictionary", "Each step done by a method"],
  encyclopedia: ["Evidence", "the encyclopedia", "Each method with what it costs, and the source"],
};
const GLOSSARY = [
  ["Sentence", "A problem stated in words, with what is given and what the answer must be. Example: update today's sea level map with today's satellite tracks, and give each cell's error.", "Like “the thermometer measured the temperature of the cold morning air”, it says something complete."],
  ["Clause", "One step of a sentence: one verb, what it takes in and what it gives out.", "Like “the thermometer measured the temperature”: one verb and what it acts on. A longer sentence joins several."],
  ["Verb", "What a step does: detect, retrieve, assimilate, regrid… Narrow verbs sit under eleven core ones.", "Like measured, it is the action."],
  ["Noun", "What a step works on or produces: a scene, a column field, a detection.", "Like thermometer or temperature, it is a thing."],
  ["Property", "A fact about your data that a method may need, such as Gaussian noise or a linear regime.", "Like cold, an adjective, it describes."],
  ["Method", "One way to carry out a verb, with its maths, its code and its contract (what goes in and comes out).", "Like measuring with a digital thermometer rather than a glass one: one specific way to measure."],
  ["What the name hides", "The assumptions a method makes without saying so. Read this first.", "Like “the temperature of the morning air” hiding that it is the air on one balcony, in the sun or the shade."],
  ["Claim", "Something stated about a method (its time, memory or accuracy) together with where it comes from.", "Like a fact about thermometers in an encyclopedia, with its footnote."],
  ["Attested", "Used by at least one sentence, or taught in a course chapter. A seed is taught but not yet used.", "Like thermometer entering the dictionary only once people kept writing it."],
  ["Fits / needs a fact / ruled out", "Selection's verdict on a method for one step: it works, it would work once you state a fact, or it can't.", "Like measured fitting our sentence, weighed fitting only if it said what was weighed, and sang never fitting."],
];
function exampleChain() {
  // one sentence followed through the books: its steps, the method chosen for each, and a claim about one
  const sentence = E.update_todays_sea_level_map || E.detect_methane_plume || all("sentence").find((s) => (s.parses || []).length);
  if (!sentence) return "";
  const parse = sentence.parses.find((p) => p.status === "accepted") || sentence.parses[0];
  const steps = parse.clauses.slice(0, 3).map((item) => [E[item.id], (item.verdicts.find((v) => v.verdict === "admitted") || {}).strategy]);
  const method = steps.map(([, id]) => id).find((id) => id && C.some((c) => c.about === id));
  const claims = C.filter((c) => c.about === method).slice(0, 2);
  const declared = Object.entries(sentence.declares || {}).filter(([, v]) => v !== "unknown");
  const tok = (kindOf, id, value, label) => {
    const text = label ? esc(label) : words(id) + (value === undefined || value === null || value === true ? "" : ` = ${esc(String(value))}`);
    return id && E[id] ? `<a class="tok tok-${kindOf}" href="#${esc(id)}">${text}</a>` : `<span class="tok tok-${kindOf}">${text}</span>`;
  };
  const box = (book, body) => `<div class="eg eg-${book}"><span class="egb">${esc(BOOK_SAYS[book][2])}<i>${esc(BOOK_SAYS[book][0])}</i></span>${body}</div>`;
  return `<div class="chainx">` +
    box("literature", `<a href="#${esc(sentence.id)}">“${esc(sentence.text)}”</a>`) +
    `<span class="egarrow">↓</span>` +
    box("grammar", `<div class="parse">` + steps.map(([clause], index) =>
        (index === 0 ? `<div class="pn">${tok("noun", clause.input)}</div>` : "") +
        `<div class="pv"><span class="fa">↓</span>${tok("verb", clause.verb)}${(clause.given || []).length ? `<span class="soft">with ${clause.given.map((id) => tok("noun", id)).join(" ")}</span>` : ""}</div>` +
        `<div class="pn">${tok("noun", clause.output)}</div>`).join("") + `</div>` +
      (declared.length ? `<div class="sub"><span class="sl">Known about the data</span><div class="flowx">${declared.map(([k, v]) => tok("property", k, v)).join("")}</div></div>` : "") +
      `<div class="sub"><span class="sl">The answer it asks for</span><div class="flowx">${tok("question", sentence.question.kind)}${tok("requirement", sentence.question.requirement, Object.values(sentence.question.params || {})[0])}</div></div>` +
      `<p class="key">Outlined: nouns (data). Filled: verbs (actions). Dashed: properties (adjectives, facts about the data).</p>`) +
    `<span class="egarrow">↓</span>` +
    box("dictionary", steps.filter(([, id]) => id).map(([, id]) => {
      const needs = [...new Set((E[id].satisfies || []).flatMap((s) => Object.keys(s.preconditions || {})))];
      return `<div class="meth"><a href="#${esc(id)}"><b>${esc(title(E[id]))}</b></a><span class="soft">${esc(summaryOf(E[id]).slice(0, 110))}${summaryOf(E[id]).length > 110 ? "…" : ""}</span>` +
        (needs.length ? `<div class="flowx"><span class="soft">needs</span>${needs.map((k) => tok("property", k)).join("")}</div>` : "") + `</div>`;
    }).join("")) +
    (claims.length ? `<span class="egarrow">↓</span>` + box("encyclopedia", claims.map((c) => `<div class="meth"><div><a href="#${esc(c.about)}">${esc(title(E[c.about]))}</a>: ${esc(words(c.criterion))} <code>${esc(typeof c.value === "object" ? JSON.stringify(c.value) : c.value)}</code> <span class="soft">· ${esc((SOURCES[c.source] || ["", c.source])[1])}</span></div></div>`).join("")) : "") +
    `</div>`;
}
function viewIntro(full) {
  const paths = [
    ["I have a problem to solve", "Answer a few questions and see which methods fit.", "#finder"],
    ["I know what I'm looking for", "Search any method, word or problem by name.", "search"],
    ["I want to understand a method", "Browse every method by what it does.", bookHref("dictionary", "methods")],
    ["I want to see real examples", "Problems from the ocean, methane, epidemics and more, broken into steps.", bookHref("literature", "sentences")],
    ["I need a figure", "Pictures to reuse, by method, data and level, with captions ready.", bookHref("gallery")],
    ["I want to know how it's organised", "What the four books are here, and how they fit together.", "#/books"],
    ["I want to see how it works", "How it is built, organised, grown and checked.", "#/hood"],
    ["I want to learn it in order", "Each course's methods in an order you can follow.", bookHref("grammar", "syllabus")],
  ];
  return `<section class="intro"><div class="introtext"><h2>How the Lexicon works</h2>` +
    `<p>Think of how a language works. Words have meanings. Grammar combines them into sentences. A sentence says something complete, like “the thermometer measured the temperature of the cold morning air”: a verb, the things it acts on, and details that pin it down. That sentence comes back on every page, to explain each part of the Lexicon.</p>` +
    `<p>The Lexicon is a reference for the computing methods behind questions about the sea, the air, a population and more, written the same way. A <b>problem</b> is a sentence. It breaks into <b>steps</b>, each with one verb. Each step is done by a <b>method</b>, and every method comes with what its name hides, its maths, its code and the <b>evidence</b> on what it costs. Follow one real problem down the page, and click anything.</p>` +
    `<p class="soft">The four books are the same knowledge seen four ways: worked problems (the literature), how it fits together (the grammar), methods and words (the dictionary), and evidence (the encyclopedia). <a href="#/books">What each book is, and how they work</a>.</p>${parallelDiagram()}</div>` +
    exampleChain() + `</section>` +
    `<section class="stack"><h2>Where do you want to start?</h2><div class="paths">${paths.map(([t, d, href]) => href === "search" ? `<button class="path" data-palette="1" type="button"><b>${esc(t)}</b><span>${esc(d)}</span></button>` : `<a class="path" href="${href}"${href === "#finder" ? ' data-jump="finder"' : ""}><b>${esc(t)}</b><span>${esc(d)}</span></a>`).join("")}</div>` +
    `<p class="soft">Getting around: <kbd>/</kbd> searches from anywhere; every entry has its own link, so the back button and bookmarks work; on an entry, the right-hand side lists its sections and what it connects to.</p></section>` +
    `<details class="gloss"${full ? " open" : ""}><summary><h2>The words used here</h2></summary><dl>${GLOSSARY.map(([t, d, n]) => `<dt>${esc(t)}</dt><dd>${n ? `<span class="nat">${esc(n)}</span> ` : ""}${esc(d)}</dd>`).join("")}</dl></details>`;
}
