// ----- schematics: the two running examples drawn side by side -----
function parallelDiagram() {
  // the thermometer sentence and the Kalman sentence, part of speech by part of speech
  const rows = [
    ["What does it", ["noun", "the thermometer"], ["noun", "today's satellite tracks"]],
    ["The action", ["verb", "measured"], ["verb", "assimilate"]],
    ["What it gives", ["noun", "the temperature"], ["noun", "today's sea level map"]],
    ["What is true of it", ["property", "cold"], ["property", "Gaussian noise"]],
    ["How it is done", ["method", "a digital thermometer"], ["method", "the Kalman filter"]],
  ];
  const cell = ([k, text]) => `<span class="tok tok-${k}">${esc(text)}</span>`;
  return `<figure class="pd"><div class="pd-row pd-head"><span></span><b>In everyday language</b><b>Here</b></div>` +
    rows.map(([role, a, b]) => `<div class="pd-row"><span class="pd-role">${esc(role)}</span>${cell(a)}${cell(b)}</div>`).join("") +
    `<figcaption>The same parts of speech in both sentences. Nouns are outlined, verbs filled, properties dashed.</figcaption></figure>`;
}
function kalmanBlend() {
  // forecast 5 ± 2 °C, thermometer 3 ± 1 °C: gain 4 / (4 + 1) = 0.8, so 3.4 ± 0.89 °C
  const W = 460, H = 190, x0 = 30, x1 = W - 20, lo = -1, hi = 10, base = 150;
  const X = (t) => x0 + (t - lo) / (hi - lo) * (x1 - x0);
  const curve = (mu, sd) => {
    const pts = [];
    for (let i = 0; i <= 120; i++) {
      const t = lo + (hi - lo) * i / 120, y = Math.exp(-0.5 * ((t - mu) / sd) ** 2) / sd;
      pts.push(`${X(t).toFixed(1)},${(base - y * 110).toFixed(1)}`);
    }
    return pts.join(" ");
  };
  const ticks = [0, 2, 4, 6, 8].map((t) => `<line x1="${X(t)}" x2="${X(t)}" y1="${base}" y2="${base + 5}" class="kb-axis"/><text x="${X(t)}" y="${base + 20}" class="kb-tick">${t} °C</text>`).join("");
  const label = (t, y, cls, text) => `<text x="${X(t)}" y="${y}" class="kb-lab ${cls}">${text}</text>`;
  return `<figure class="kblend"><svg viewBox="0 0 ${W} ${H + 10}" role="img" aria-label="A forecast of 5 degrees and a thermometer reading of 3 degrees combine to 3.4 degrees">` +
    `<line x1="${x0}" x2="${x1}" y1="${base}" y2="${base}" class="kb-axis"/>${ticks}` +
    `<polyline points="${curve(5, 2)}" class="kb-f"/><polyline points="${curve(3, 1)}" class="kb-o"/><polyline points="${curve(3.4, 0.894)}" class="kb-a"/>` +
    label(8.2, 108, "kb-f", "forecast: 5 ± 2") + label(0.9, 62, "kb-o", "thermometer: 3 ± 1") + label(5.6, 40, "kb-a", "Kalman: 3.4 ± 0.9") +
    `</svg><figcaption>Yesterday's forecast says 5 °C, give or take 2. The thermometer says 3 °C, give or take 1. The Kalman filter trusts each by how sure it is (here 80 % the thermometer), and lands at 3.4 °C, give or take 0.9: nearer the surer one, and surer than either. Today's sea level map is the same blend, in every cell at once.</figcaption></figure>`;
}
function selectionFunnel() {
  // every method of the clause, sorted into its verdict, from the sea level sentence's stored parse
  const sentence = E.update_todays_sea_level_map;
  const parse = sentence && ((sentence.parses || []).find((p) => p.status === "accepted") || (sentence.parses || [])[0]);
  if (!parse) return "";
  const verdicts = parse.clauses[0].verdicts;
  const order = [["wrong_answer", "wrong answer", "miss", "cannot give this kind of answer"], ["undetermined", "undetermined", "wait", "needs a fact you didn't give"], ["unbound", "unbound", "wait", "nothing joins it to the step"], ["infeasible", "infeasible", "miss", "too costly for the budget"], ["admitted", "fits", "good", "goes on to be costed"]];
  const step = E[parse.clauses[0].id];
  return `<figure class="funnel"><div class="fn-top">Every method of <b>${esc(words(step.verb))}</b> <span class="soft">(${verdicts.length})</span></div>` +
    order.map(([key, label, tone, what]) => {
      const here = verdicts.filter((v) => v.verdict === key);
      return `<div class="fn-gate ${here.length ? "" : "fn-empty"}"><span class="pill ${tone}">${esc(label)}</span><span class="soft">${esc(what)}</span><span class="fn-who">${here.length ? here.map((v) => `<a href="#${esc(v.strategy)}">${esc(title(E[v.strategy]))}</a>`).join(", ") : "none"}</span></div>`;
    }).join(`<div class="fn-arrow">↓</div>`) +
    `<figcaption>Updating today's sea level map with error bars. Each method gets exactly one verdict, checked top to bottom; the ones that fit go on to be costed. Like a grammar check on “the thermometer ___ the temperature”: measured fits, weighed would need more, sang never fits.</figcaption></figure>`;
}
function layersLadder() {
  const rows = [
    ["core", "the words everyone shares", "air, measure, cold", "the eleven core verbs, such as inversion"],
    ["general", "what any educated speaker knows", "average, estimate", "the Kalman update, error propagation"],
    ["domain", "a trade's own jargon", "a forecaster's dew point", "sea level anomaly, along-track tracks"],
    ["implementation", "where the words are written down", "the dictionary on your shelf", "kalman_gain in gaussx, file and line"],
  ];
  return `<figure class="ladder"><div class="ld-row ld-head"><span></span><b>In everyday language</b><b>Here</b></div>` +
    rows.map(([layer, what, a, b], i) => `<div class="ld-row"><span class="ld-layer">${chip(layer, layer)}<small>${esc(what)}</small></span><span>${esc(a)}</span><span>${esc(b)}</span></div>` + (i < rows.length - 1 ? `<div class="ld-arrow">↓ built on the layer above</div>` : "")).join("") +
    `<figcaption>Each layer builds only on the ones above it. A forecaster's jargon is made of everyday words, never of a surveyor's jargon; sea level anomaly is made of general words, never of methane words.</figcaption></figure>`;
}

function planStrip() {
  // one problem becoming a plan, stage by stage; each stage is the work of one book
  const sentence = E.update_todays_sea_level_map;
  const parse = sentence && ((sentence.parses || []).find((p) => p.status === "accepted") || (sentence.parses || [])[0]);
  if (!parse || !parse.clauses.length) return "";
  const clause = E[parse.clauses[0].id] || {}, verdicts = parse.clauses[0].verdicts || [];
  const link = (id) => E[id] ? `<a href="#${esc(id)}">${esc(title(E[id]))}</a>` : words(id);
  const noun = (id) => `<span class="tok tok-noun">${link(id)}</span>`;
  const bytes = (b) => b >= 1e9 ? `${+(b / 1e9).toFixed(1)} GB` : b >= 1e6 ? `${(b / 1e6).toFixed(1)} MB` : `${Math.round(b / 1e3)} kB`;
  // where a plan's number comes from: the basis its methods share, or "mixed"
  const basis = (plan, what) => {
    const bases = new Set(plan.strategies.map((id) => ((((E[id] || {}).costs || {})[what]) || {}).basis || "unstated"));
    return bases.size === 1 ? [...bases][0] : "mixed";
  };
  const time = (s) => s >= 90 ? `${Math.round(s / 60)} min` : `${Math.round(s)} s`;
  const fits = verdicts.filter((v) => v.verdict === "admitted");
  const plain = {wrong_answer: "gives the wrong kind of answer", undetermined: "needs a fact you didn't give", unbound: "nothing joins it to the step", infeasible: "too costly for the budget"};
  const plans = (parse.plans || []).filter((p) => p.feasible).sort((a, b) => a.time_seconds - b.time_seconds);
  const budget = (sentence.budgets || {}).time_seconds, machine = E[sentence.platform];
  const facts = {linear_regime: "the problem is close to linear", noise: "the errors are Gaussian", prior_covariance_declared: "yesterday's map comes with its errors"};
  const declared = Object.keys(sentence.declares || {}).filter((key) => facts[key] && sentence.declares[key] !== false).map((key) => facts[key]);
  const stages = [
    ["literature", "Say it", "The problem, as one sentence",
      "“The thermometer measured the temperature of the cold morning air.” One sentence says it all: what was done, to what, and under which conditions.",
      `<p class="ps-quote">${esc(sentence.text)}</p>`],
    ["grammar", "Parse it", "Split into steps, one verb each",
      "Measured is the verb. The thermometer does the measuring, the temperature is what comes out, and cold describes the air.",
      `<p>One step, whose verb is <span class="tok tok-verb">${words(clause.verb || "assimilate")}</span>. It takes in ${noun(clause.input)}, is given ${(clause.given || []).map(noun).join(" and ")}, and gives back ${noun(clause.output)}.</p>` +
      (declared.length ? `<p class="soft">It also says what is true of the data: ${esc(declared.join(", "))}.</p>` : "")],
    ["dictionary", "Sort the methods", "Every method of the verb gets one verdict",
      "A glass or a digital thermometer can do the measuring. Putting your hand out of the window cannot: it gives a feeling, not a number.",
      `<ul class="ps-list">${fits.map((v) => `<li><span class="pill good">fits</span>${link(v.strategy)}</li>`).join("")}` +
      verdicts.filter((v) => v.verdict !== "admitted").map((v) => `<li><span class="pill miss">out</span>${link(v.strategy)} <span class="soft">${esc(plain[v.verdict] || v.verdict)}</span></li>`).join("") + `</ul>`],
    ["encyclopedia", "Cost them", "Time and memory, each marked with where its number comes from",
      "The digital thermometer is quicker to read; the glass one is cheaper to buy. Both are good enough for a cold morning.",
      `<ul class="ps-list">${plans.map((p) => `<li><b>${p.strategies.map(link).join(" then ")}</b><span class="soft">${esc(time(p.time_seconds))} (${esc(basis(p, "time"))}), ${esc(bytes(p.memory_bytes))} (${esc(basis(p, "memory"))}${(p.caveats || []).length ? ", used beyond the sizes timed" : ""})</span></li>`).join("")}</ul>` +
      `<p class="soft">Against a budget of ${budget ? esc(time(budget)) : "no time limit"}${machine && machine.memory_bytes ? ` on one ${esc(bytes(machine.memory_bytes))} workstation` : ""}.</p>`],
    ["literature", "The plan", "What to run, quickest first by those estimates",
      "Read the digital thermometer on the balcony at 7:00. It says 3 °C.",
      plans.length ? `<p>Run <b>${plans[0].strategies.map(link).join(" then ")}</b>, in ${esc(time(plans[0].time_seconds))}.` +
        (plans.length > 1 ? ` If memory is short, ${plans.slice(1).map((p) => p.strategies.map(link).join(" then ")).join(" or ")} fits too, in ${esc(time(plans[1].time_seconds))} and far less memory.` : "") + `</p>` : `<p>No plan fits.</p>`],
  ];
  return `<figure class="ps"><div class="ps-head"><span></span><b>In everyday language</b><b>Here</b></div>` +
    stages.map(([book, name, what, natural, here], i) => `<div class="ps-stage ps-${book}"><div class="ps-dot">${i + 1}</div>` +
      `<div class="ps-body"><div class="ps-name"><b>${esc(name)}</b><span>${esc(what)}</span><a href="${bookHref(book)}">the ${esc(BOOK_NAME(book).toLowerCase())}</a></div>` +
      `<div class="ps-lanes"><p class="ps-lang">${esc(natural)}</p><div class="ps-here">${here}</div></div></div></div>`).join("") +
    `<figcaption>Updating today's sea level map, from the sentence to the plan. Each stage is the work of one book, coloured as that book: the literature states the problem, the grammar parses it, the dictionary sorts the methods, the encyclopedia costs them, and the plan goes back into the literature beside its sentence.</figcaption></figure>`;
}
// one short everyday version of each view, all from the thermometer sentence
const VIEW_LIKE = {
  sentences: "our sentence, whole", concordance: "every sentence that uses thermometer", practice: "now you read the thermometer",
  grammar: "measured is the verb, cold the adjective", phrasebook: "“in the shade”, learned once, reused", atlas: "the whole language at a glance", syllabus: "learn thermometer before measure",
  methods: "ways to measure: glass, digital, a hand", words: "thermometer, defined", notation: "T is temperature, never time", thesaurus: "read the thermometer, measure the temperature", rivals: "measured or recorded: either will do", rosetta: "the sentence in English, Spanish and a diary", code: "measure → medir",
  claims: "facts about thermometers, with sources", usage: "which morning air: the balcony, in the sun?", guide: "glass or digital? under the tongue or outside?",
};
function viewsMap() {
  // every view of every book on one page, laid out as the books lean on each other
  const book = (tab) => `<div class="vm-book vm-${tab}"><div class="vm-head"><a href="${bookHref(tab)}">The ${esc(BOOK_NAME(tab).toLowerCase())}</a><span>${esc(BOOK_SAYS[tab][0])}</span></div>` +
    `<ul>${SUBS[tab].map(([key, label]) => `<li><a href="${bookHref(tab, key)}">${esc(label)}</a><i>${esc(VIEW_LIKE[key] || "")}</i><span>${esc((BOOKS[tab].views[key] || [""])[0])}</span></li>`).join("")}</ul></div>`;
  return `<figure class="vm"><div class="vm-col">${book("literature")}${book("grammar")}</div><div class="vm-col">${book("dictionary")}${book("encyclopedia")}</div>` +
    `<figcaption>Every view of the four books. Under each name: the view in everyday language, from our thermometer sentence, then what it shows here.</figcaption></figure>`;
}
