// ----- the home page: a search and the finder, which walks the field guide -----
function viewFinder() {
  const FG = DATA.field_guide, f = state.finder;
  const cores = G.verbs.filter((v) => !v.is && FG[v.id]);
  let html = `<section class="finder" id="finder"><h2>Find a method from what you know</h2>`;
  html += `<div class="ask"><b><i>1</i>What are you doing?</b><div class="choices">${cores.map((v) => `<button class="core" data-verb-pick="${esc(v.id)}" aria-pressed="${f.core === v.id}">${words(v.id)}</button>`).join("")}</div></div>`;
  if (!f.core) return html + `<p class="soft">Pick a verb. Each step asks what selection asks, in the order it judges methods: the kind of answer, what the answer must be, then each fact about your data that tells the remaining methods apart.</p></section>`;
  const core = G.verbs.find((v) => v.id === f.core);
  const narrower = core.narrower.filter((id) => FG[id]);
  if (narrower.length) html += `<div class="ask"><b><i>·</i>More precisely?</b><div class="choices"><button data-verb-narrow="" aria-pressed="${!f.verb || f.verb === f.core}">any ${words(f.core)}</button>${narrower.map((id) => `<button data-verb-narrow="${esc(id)}" aria-pressed="${f.verb === id}">${words(id)}</button>`).join("")}</div></div>`;
  let node = FG[f.verb || f.core], step = 2;
  for (let depth = 0; node && !node.admitted; depth++) {
    const ask = node.asks === "property" ? `Is ${words(node.subject)}…?` : GUIDE_ASKS[node.asks];
    const picked = f.path[depth];
    html += `<div class="ask"><b><i>${step++}</i>${esc(ask)}</b><div class="choices">${Object.keys(node.answers).map((answer) => `<button data-answer="${depth}" data-value="${esc(answer)}" aria-pressed="${picked === answer}">${esc(node.asks === "property" ? words(answer) : words(answer))}</button>`).join("")}</div></div>`;
    if (picked === undefined || !node.answers[picked]) return html + `</section>`;
    node = node.answers[picked];
  }
  const card = (id, verdict, kindOf, note) => `<button class="hit" data-go="${esc(id)}"><span class="v ${kindOf}">${esc(verdict)}</span><span class="t">${esc(title(E[id]))}</span><p>${esc(summaryOf(E[id]))}</p>${note ? `<p>${note}</p>` : ""}</button>`;
  const needs = (id) => ((node.conditions || {})[id] || []).map(([fact, value]) => `${words(fact)} = ${esc(value)}`).join(", ");
  const cards = node.admitted.map((id) => card(id, needs(id) ? "fits, if…" : "fits", needs(id) ? "wait" : "good", needs(id) ? `Needs ${needs(id)}.` : ""))
    .concat(node.waiting.map((id) => card(id, "needs a fact you haven't given", "wait", "")));
  html += `<div class="ask"><b>${node.admitted.length ? `${node.admitted.length} method${node.admitted.length === 1 ? " fits" : "s fit"}` : "No method fits yet"}</b>${cards.length ? `<div class="found">${cards.join("")}</div>` : `<p class="soft">Nothing in the knowledge base answers this yet.</p>`}</div>`;
  return html + `</section>`;
}
function viewHome() {
  const counts = {methods: all("strategy").length, sentences: all("sentence").length, claims: C.length};
  return `<section class="hero"><h1>The Lexicon of geoscience computing</h1><p>${counts.methods} methods, ${counts.sentences} worked problems and ${counts.claims} pieces of evidence: what each method does, what it assumes without saying, and when to use it.</p>` +
    `<button class="big" data-palette="1" type="button">Search a method, a word or a problem<kbd>/</kbd></button></section>` +
    viewIntro(false) + viewFinder();
}
function viewHelp() {
  return `<div class="stack" style="gap:4px"><div class="crumb">Help</div><h1>How the Lexicon works</h1></div>` + viewIntro(true);
}
