// ----- under the hood: how the Lexicon is built, organised, grown and checked -----
const REPO = "https://github.com/jejjohnson/geoknowledge/blob/main/";
function hoodSection(title, natural, body) {
  return `<section class="vw hood"><h2>${esc(title)}</h2>` +
    `<div class="vw-lang"><span class="sl">In everyday language</span><p>${esc(natural)}</p></div>` +
    `<div class="stack">${body}</div></section>`;
}
function hoodFlow(steps) {
  // a vertical chain of boxes joined by labelled arrows
  return `<div class="hflow">${steps.map(([name, what, arrow], index) =>
    `<div class="hstep"><b>${esc(name)}</b><span>${esc(what)}</span></div>` +
    (index < steps.length - 1 ? `<div class="harrow"><i>↓</i><span>${esc(arrow || "")}</span></div>` : "")).join("")}</div>`;
}
function viewHood() {
  const layers = {};
  for (const entry of Object.values(E)) layers[entry.layer] = (layers[entry.layer] || 0) + 1;
  const parts = {};
  for (const entry of Object.values(E)) parts[entry.part] = (parts[entry.part] || 0) + 1;
  const n = (k) => (layers[k] || 0);
  const table = (head, rows) => `<div style="overflow-x:auto"><table class="grid"><thead><tr>${head.map((h) => `<th>${esc(h)}</th>`).join("")}</tr></thead><tbody>` +
    rows.map((row) => `<tr>${row.map((cell, i) => `<td>${i === 0 ? `<b>${esc(cell)}</b>` : esc(cell)}</td>`).join("")}</tr>`).join("") + `</tbody></table></div>`;
  const doc = (file, text) => `<a href="${REPO}${file}" target="_blank" rel="noopener">${esc(text)}</a>`;
  const oi = E.kalman_update ? `<a href="#kalman_update">the Kalman filter</a>` : "the Kalman filter";

  return `<div class="stack" style="gap:4px"><div class="crumb"><a href="#">Home</a> › Under the hood</div><h1>Under the hood</h1></div>` +
    `<p class="lead">How the Lexicon is built, how it is organised, how it grows and how it is checked. Every section starts from how a natural language does the same job, and the same method as everywhere else, the Kalman filter, using the same sentence as everywhere else, “the thermometer measured the temperature of the cold morning air”, then says what happens here.</p>` +

    hoodSection("From files to this page",
      "A dictionary starts as slips of paper: one per word, each with a quotation showing it in use, such as “the thermometer measured the temperature of the cold morning air”. Editors file them, check them against each other, and only then typeset the book.",
      `<p>Here the slips are YAML files. Every word, method and problem is one entry in a folder under <code>kb/</code>. A small Python tool, <code>geokb</code>, reads them, checks them, parses the problems and picks methods, and writes everything you see.</p>` +
      hoodFlow([
        ["Entries", `${Object.keys(E).length} YAML entries under kb/, written by hand and reviewed`, "geokb validate: every reference exists, every chain joins"],
        ["The checked knowledge base", "the same entries, now known to agree with each other", "geokb parses each sentence and selects methods"],
        ["Verdicts and plans", "for every step, every method's verdict; for every problem, the plans that fit", "geokb writes the pages"],
        ["Pages", "one page per method, the literature pages, course fragments, and this Lexicon"],
      ]) +
      `<p class="soft">Nothing you read here is typed twice. A page is generated from entries, so fixing an entry fixes every page that shows it.</p>`) +

    hoodSection("How it is organised",
      "English has a core everyone shares (air, measure, cold), general words any educated speaker knows (average, estimate), and each trade's jargon (a forecaster's dew point and isobar). Jargon is built from the common words, never from another trade's jargon.",
      `<p>The entries sit in four layers, each built only on the ones above it:</p>` + layersLadder() +
      `<p class="soft">How many entries each layer holds:</p>` + table(["Layer", "Holds", "Entries"], [
        ["core", "Closed lists that rarely change: the eleven core verbs, the kinds of question, the kinds of noun, the criteria", String(n("core"))],
        ["general", "Nouns, methods and principles any scientific computing uses: a Kalman update, a gridded field; and the laws of physics, chemistry, biology and behaviour", String(n("general"))],
        ["domain", "The words of one system (the Earth, a population), then one folder per application (methane, ocean, epidemic…)", String(n("domain"))],
        ["implementation", "Where GeoStack implements each method: library, file, name and line", String(n("implementation"))],
      ]) +
      `<p>Across the layers, every entry has a part of speech. The main ones: ${["strategy", "noun", "verb", "property", "clause", "sentence", "principle"].filter((p) => parts[p]).map((p) => `${p === "strategy" ? "method" : p} (${parts[p]})`).join(", ")}.</p>` +
      `<p class="soft">One rule matters most: an application builds on the core, the general layer and its system's shared nouns, never on another application, and only on the kinds of rule it obeys. What methane and ocean share goes up into the general layer. The validator enforces it.</p>`) +

    hoodSection("What an entry holds",
      "The dictionary entry for thermometer gives its part of speech, its definition, usage notes, and a quotation in use, such as our sentence.",
      `<p>A method's entry has the same parts, made precise. Here is ${oi}, shortened:</p>` +
      `<p>What the Kalman filter does, drawn with the thermometer:</p>` + kalmanBlend() + `<p>And its entry, shortened:</p>` + `<pre class="yaml">id: kalman_update
part: strategy            # its part of speech: a method
verb: assimilate          # what it does
aliases: [Kalman filter analysis, Bayesian linear update]
summary: Correct a forecast with a new observation, weighting each
         by how uncertain it is.
hides: That forecast and observation errors are Gaussian, unbiased
       and unrelated, and that both covariances are known.
math: "G = P Hᵀ (H P Hᵀ + σ² I)⁻¹;  μ⁺ = μ + G (y − H μ)"
satisfies:                # what it can answer, and what it needs to
  - question: distribution
    requirement: minimum_variance_linear_estimate
  - question: distribution
    requirement: calibrated_interval
    preconditions: {linear_regime: true, prior_covariance_declared: true,
                    noise: gaussian}
costs:
  memory: {expr: "0.902*N**2 + 4.29*N*M", basis: measured}
sources: ["Kalman (1960), J. Basic Eng. 82, 35–45"]</pre>` +
      `<p>The <b>contract</b> is what goes in and what comes out, with dimensions and units. <b>Satisfies</b> lists each kind of answer it gives and the facts about your data that answer needs: the minimum-variance estimate needs nothing more, but reading its variance as an error bar needs a linear regime, a declared covariance and Gaussian noise. <b>Costs</b> say how time and memory grow, and where the numbers come from.</p>`) +

    hoodSection("How a problem is parsed",
      "At school you diagram our sentence: measured is the verb, the thermometer does it, the temperature is what it measures, cold describes the air, and morning says when. It has one clause; a longer sentence joins several with words such as then or and.",
      `<p>A problem is stored as a sentence: what is given, what is known about the data, and the answer it asks for. Its parse breaks it into clauses, one verb each, with the noun it takes in and the noun it gives out, joined by connectives such as <i>then</i> or <i>for each</i>. Each clause's output must be the next clause's input, or the chain does not join.</p>` +
      `<p>Constraints are never words of their own. Each attaches to one place in the grammar:</p>` +
      table(["Constraint", "Like", "Example"], [
        ["A fact about the data", "an adjective on a noun", "the errors are Gaussian; the grid is uniform"],
        ["A demand on the answer", "the mood of a verb", "an error below 2 cm; a calibrated interval"],
        ["What a method needs", "an adverb", "the Kalman filter's error bars need Gaussian noise"],
        ["A budget", "the whole sentence", "results within an hour"],
        ["Agreement between steps", "a connective", "same grid, same units"],
      ]) +
      `<p class="soft">What a parse leaves out is kept as residue, and a parse whose answer needs a fact it dropped is rejected. Design: ${doc("docs/design/knowledge_base_grammar.md", "the grammar")}.</p>`) +

    hoodSection("How methods are picked",
      "A grammar check reads each word in its place: measured fits our sentence, weighed would fit only if it said what was weighed, and sang never fits. Among the words that fit, a good editor picks the shortest.",
      `<p>Selection works in two stages. First, every method whose verb matches a clause gets exactly one verdict, checked in this order:</p>` +
      table(["Verdict", "Meaning"], [
        ["wrong answer", "it cannot give this kind of answer, or a fact it needs is false"],
        ["undetermined", "it needs a fact the problem left unknown"],
        ["unbound", "it could answer, but nothing joins the clause's nouns to its contract"],
        ["infeasible", "its time or memory alone breaks the budget or the machine"],
        ["admitted", "none of the above: it fits"],
      ]) +
      `<p>Here is that stage for the running example:</p>` + selectionFunnel() +
      `<p>Then the admitted methods are combined, one per clause, and each plan is costed: times add up (t = Σ nᵢ tᵢ, with nᵢ the repeats inside a "for each"), memory is the largest step's (m = max mᵢ), and relative errors add in quadrature, given nouns such as the wind included (ε = √(Σ εᵢ² + Σ ε_g²)).</p>` +
      `<p class="soft">Rejected rows are kept, because "not possible" and "possible, but too costly here" are different things to tell someone. Ties break by id, so the same problem always gives the same plans. Design: ${doc("docs/design/knowledge_base_selection.md", "selection")}.</p>`) +

    hoodSection("How it grows",
      "Lexicographers add a word when they find it in print, and cite where. Thermometer earned its entry once people kept writing it; a word used only once stays inside its quotation.",
      hoodFlow([
        ["A request in loose words", "an email, a rambling, a paper's abstract", "an agent proposes a sentence (the decipher skill)"],
        ["A candidate sentence", "kept outside kb/ until it passes", "geokb lookup and geokb check"],
        ["Questions or plans", "each failure becomes a question to the person: a missing fact, an unknown word, a step that does not join", "fill-gap adds entries from the source that attests them"],
        ["New entries", "reviewed, validated, and in the next build"],
      ]) +
      `<p>The rules that keep it small:</p><ul class="bk-when">` +
      ["Closed lists at the top: the eleven core verbs and the kinds of question don't grow without review.",
        "Second use: a word enters only when two sentences need it.",
        "One word, many aliases: regrid, resample and remap are one verb.",
        "A named method is an alias for a phrase, with its steps listed.",
        "Properties must bite: a fact about data is kept only if it changes which methods are allowed."].map((line) => `<li>${esc(line)}</li>`).join("") + `</ul>` +
      `<p class="soft">Design: ${doc("docs/design/knowledge_base_entries.md", "entries")} and ${doc("docs/design/knowledge_base_intake.md", "intake")}.</p>`) +

    hoodSection("How it is checked",
      "A good dictionary is proofread, the quotation behind our thermometer sentence is checked against the book it came from, and each new edition is compared with the last.",
      `<ul class="bk-when">` +
      [["Validation", "every reference names an entry that exists, every parse joins, and no application leans on another (geokb validate)."],
        ["Tests", "every stored sentence must parse and select the plans it states; a test shuffles the order entries load in and expects the same answer."],
        ["Intake cases", "requests in loose words, four from papers, each with the reading that answers it and the near misses check must catch."],
        ["Evidence", "bench results are copied, never typed, with the commit they came from; a bench claim is a caveat beside a plan, never part of its cost."],
        ["Links to code", "every method points to GeoStack code at a fixed commit, or to a recorded search that found none."],
        ["Generated pages", "regenerated, never edited, and the tests fail if a committed page differs from what the entries give."]]
        .map(([t, d]) => `<li><b>${esc(t)}:</b> ${esc(d)}</li>`).join("") + `</ul>` +
      `<p class="soft">Every pull request runs all of this in CI, and the same input always gives the same bytes out.</p>`) +

    hoodSection("The technology",
      "A printed dictionary needs paper, type and a binding. None of it changes what thermometer means, but each choice decides how easy the book is to use.",
      table(["Piece", "What it is"], [
        ["Entries", "plain YAML in kb/, one entry per id, reviewed like code"],
        ["geokb", "a typed Python package: PyYAML to load, cyclopts for the command line, loguru to report"],
        ["Environment", "pixi, the same tasks locally and in CI; pytest, ruff and ty"],
        ["The site", "MyST Markdown, with citations and links into the GeoStack site"],
        ["This Lexicon", "one HTML file with no framework: geokb lexicon writes the whole knowledge base into it as one JSON record, and plain JavaScript draws each page from it. Every page has its own address after the #, so links, bookmarks and the back button work. KaTeX draws the maths and highlight.js the code."],
      ]) +
      `<p class="soft">Source: ${doc("src/geokb/_src/lexicon.html", "the page")}, ${doc("src/geokb/_src/browse.py", "the data it reads")}, and the ${doc("docs/design/knowledge_base.md", "knowledge base design")}.</p>`);
}
