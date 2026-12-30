function viewRivals() {
  const R = DATA.rivals.filter((pair) => narrow([E[pair.first], E[pair.second]]).length === 2);
  let html = viewLead("dictionary", "rivals");
  return html + R.map((pair) => {
    const s = pair.shares;
    let card = `<div class="card"><div class="row">${link(pair.first)} ${link(pair.second)}</div>`;
    card += `<p class="soft">Both ${esc(words(s.verb))}, answering ${esc(words(s.question))} with ${link(s.requirement, words(s.requirement))}, contract ${E[s.contract] ? link(s.contract) : esc(s.contract)}.${pair.costs_differ.length ? ` Their declared ${pair.costs_differ.map(words).join(", ")} differ.` : " Their declared costs are the same."}</p>`;
    if (pair.similar.length) card += `<p><b>Separates similar pairs:</b> ${pair.similar.map((id) => link(id)).join(" ")}</p>`;
    if (pair.own_words.length) card += `<p><b>Named in their own entries:</b> ${pair.own_words.map((id) => link(id)).join(" ")}</p>`;
    const fields = Object.entries(pair.to_name);
    if (fields.length) card += `<p>${pill("to name", "wait")} Nothing in the vocabulary yet; where the entries differ:</p><table class="grid wrap"><thead><tr><th>Field</th><th>${esc(pair.first)}</th><th>${esc(pair.second)}</th></tr></thead><tbody>${fields.map(([field, value]) => Array.isArray(value) ? `<tr><td>${esc(field)}</td><td>${esc(value[0] || "")}</td><td>${esc(value[1] || "")}</td></tr>` : Object.entries(value).map(([key, [one, two]]) => `<tr><td>${esc(field)}: ${esc(words(key))}</td><td>${esc(String(one))}</td><td>${esc(String(two))}</td></tr>`).join("")).join("")}</tbody></table>`;
    return card + `</div>`;
  }).join("");
}

function viewDictionary() {
  const [pick, chosen] = subTabs("dictionary");
  // methods and words lead here; the other views carry their own lead
  return pick + (["methods", "words"].includes(chosen) ? viewLead("dictionary", chosen) : "") + (chosen === "methods" ? viewMethods() : chosen === "words" ? viewWords() : chosen === "notation" ? viewNotation() : chosen === "thesaurus" ? viewThesaurus() : chosen === "rivals" ? viewRivals() : chosen === "rosetta" ? viewRosetta() : viewCode());
}

const CLAIM_GROUPS = {
  source: ["Source", (claim) => (SOURCES[claim.source] || ["", claim.source])[1]],
  criterion: ["Criterion", (claim) => words(claim.criterion)],
  verb: ["Verb", (claim) => E[claim.about] ? E[claim.about].core_verb : "unknown"],
};

function viewEncyclopedia() {
  const [sub, chosen] = subTabs("encyclopedia");
  if (chosen === "usage") return sub + viewUsageGuide();
  if (chosen === "guide") return sub + viewFieldGuide();
  const [pick, key] = groupBy(CLAIM_GROUPS);
  const intro = sub + viewLead("encyclopedia", "claims");
  const principles = local("principle");
  const card = principles.length ? `<details class="group"><summary><span>Principles: statements true of the world</span><b>${principles.length}</b></summary><div class="stack">${principles.map(row).join("")}</div></details>` : "";
  // one card per method in each group, its claims listed inside it (time and memory side by side, not two cards)
  const byMethod = grouped(narrow(C, (claim) => E[claim.about]), key).map(([name, claims]) => {
    const methods = {};
    for (const claim of claims) (methods[claim.about] = methods[claim.about] || []).push(claim);
    return [name, Object.entries(methods).map(([about, list]) => ({about, claims: list}))];
  });
  const value = (claim) => typeof claim.value === "object" ? esc(Object.entries(claim.value).map(([k, v]) => `${k.replace(/_/g, " ")}: ${Array.isArray(v) ? v.join(" to ") : typeof v === "object" ? Object.entries(v).map(([variant, x]) => `${x} (${variant.replace(/_/g, " ")})`).join(", ") : v}`).join("; ")) : esc(claim.value);
  return intro + card + pick + groups(byMethod, (method) => `<button class="item" data-go="${esc(method.about)}"><span class="id">${esc(method.about)}</span>` +
    method.claims.map((claim) => `<span class="row">${chip(words(claim.criterion))}${sourcePill(claim.source)}<span class="soft">${value(claim)}</span></span>`).join("") + `</button>`);
}

function tree(node) {
  // a grain or parts tree as nested lists, each name a link when it is an entry
  const label = node.part === "phrase" ? `<span class="soft">${esc(node.id)}</span>` : `${node.role ? `<span class="soft">${esc(words(node.role))}:</span> ` : ""}${link(node.id)}${node.part === "strategy" ? " " + chip("method") : ""}`;
  return `<li>${label}${node.children.length ? `<ul class="tree">${node.children.map(tree).join("")}</ul>` : ""}</li>`;
}

function viewAtlas() {
  const A = DATA.atlas, across = A.across;
  const parts = [...new Set(Object.values(across.layers).flatMap((p) => Object.keys(p)))].sort();
  let html = viewLead("grammar", "atlas");
  html += `<div class="card"><h3>Across: layers</h3><div style="overflow-x:auto"><table class="grid"><thead><tr><th></th>${parts.map((p) => `<th>${esc(p)}</th>`).join("")}</tr></thead><tbody>` +
    ["core", "general", "domain", "implementation"].filter((l) => across.layers[l]).map((layer) => `<tr><td>${chip(layer, layer)}</td>${parts.map((p) => `<td>${across.layers[layer][p] || '<span class="soft">·</span>'}</td>`).join("")}</tr>`).join("") + `</tbody></table></div>`;
  html += `<h3>Domain, by application</h3><div style="overflow-x:auto"><table class="grid"><thead><tr><th></th>${["sentence", "clause", "noun", "strategy"].map((p) => `<th>${p}</th>`).join("")}</tr></thead><tbody>` +
    Object.entries(across.applications).map(([name, counts]) => `<tr><td>${esc(words(name))}</td>${["sentence", "clause", "noun", "strategy"].map((p) => `<td>${counts[p] || '<span class="soft">·</span>'}</td>`).join("")}</tr>`).join("") + `</tbody></table></div></div>`;
  const reach = Object.entries(across.reach);
  const shared = reach.filter(([, apps]) => apps.length >= 2).sort((a, b) => b[1].length - a[1].length);
  const none = reach.filter(([, apps]) => !apps.length);
  html += `<div class="card"><h3>Across: reuse of general methods</h3><p>${shared.length} of ${reach.length} general methods are reached by sentences of two or more applications; ${none.length} by none.</p>` +
    `<details class="group"><summary><span>Shared by two or more applications</span><b>${shared.length}</b></summary><div class="stack">${shared.map(([name, apps]) => `<div class="row">${link(name)}${apps.map((a) => chip(words(a))).join("")}</div>`).join("")}</div></details>` +
    `<details class="group"><summary><span>Reached by no sentence</span><b>${none.length}</b></summary><div class="row" style="flex-wrap:wrap">${none.map(([name]) => link(name)).join(" ")}</div></details>` +
    `<h3>The stack's coverage</h3><div class="row">${Object.entries(across.coverage.status).map(([s, n]) => chip(`${n} ${words(s)}`)).join("")}</div><div class="row"><span class="soft">by notation</span>${Object.entries(across.coverage.notation).map(([s, n]) => chip(`${n} ${s}`)).join("")}</div></div>`;
  const bySentence = grouped(all("sentence"), (entry) => entry.application || "general");
  html += `<div class="card"><h3>Down: sentences</h3><p class="soft">Each sentence's chosen plan, unfolded: the clauses (a "for each" or "group by" phrase kept), the method chosen for each, and its steps.</p>` +
    bySentence.map(([app, items]) => `<details class="group"><summary><span>${esc(words(app))}</span><b>${items.length}</b></summary><div class="stack">${items.map((s) => `<details class="group"><summary><span class="id">${esc(s.id)}</span></summary><ul class="tree">${tree(A.grain[s.id])}</ul></details>`).join("")}</div></details>`).join("") + `</div>`;
  const compounds = Object.values(A.parts);
  html += `<div class="card"><h3>Down: nouns into parts</h3><details class="group"><summary><span>Compound nouns</span><b>${compounds.length}</b></summary><div class="stack">${compounds.map((node) => `<ul class="tree">${tree(node)}</ul>`).join("")}</div></details></div>`;
  return html;
}

// The Field Guide's questions (geokb's field_guide.ASKS).
const GUIDE_ASKS = {answer_kind: "What kind of answer?", requirement: "What must the answer be?", property: "What do you know about your data?"};
function guideNode(node, depth) {
  if (node.admitted) {
    const fits = narrow(node.admitted, (id) => E[id]);
    let html = fits.length ? `<div class="row">${fits.map((id) => link(id)).join(" ")}</div>` : `<p class="soft">No method fits.</p>`;
    const conditions = narrow(Object.entries(node.conditions || {}), ([id]) => E[id]);
    if (conditions.length) html += `<p class="soft">Each fits once what only it needs holds: ${conditions.map(([id, facts]) => `${link(id)} needs ${facts.map(([fact, value]) => `${link(fact, words(fact))} = ${esc(value)}`).join(", ")}`).join("; ")}.</p>`;
    const waiting = narrow(node.waiting, (id) => E[id]);
    if (waiting.length) html += `<p class="soft">Would also fit once you know what they wait on: ${waiting.map((id) => link(id)).join(" ")}</p>`;
    const apart = narrow(Object.entries(node.apart || {}), ([id]) => E[id]);
    if (apart.length) html += `<table class="grid"><thead><tr><th>Method</th><th>Needs that the others do not</th><th>Costs</th></tr></thead><tbody>${apart.map(([id, a]) => `<tr><td>${link(id)}</td><td>${a.needs.length ? a.needs.map(words).join(", ") : "nothing more"}</td><td>${Object.entries(a.costs).map(([criterion, [expr, basis]]) => `${esc(words(criterion))} <code>${esc(expr)}</code> <span class="soft">${esc(words(basis))}</span>`).join("<br>")}</td></tr>`).join("")}</tbody></table>`;
    return html;
  }
  const subject = node.asks === "property" ? ` ${link(node.subject, words(node.subject))}` : "";
  const answers = Object.entries(node.answers).map(([answer, below]) => {
    const label = esc(node.asks === "property" ? answer : words(answer));
    return `<li><details${depth < 1 ? " open" : ""}><summary>${label}</summary>${guideNode(below, depth + 1)}</details></li>`;
  }).join("");
  return `<div class="stack"><b>${esc(GUIDE_ASKS[node.asks])}</b>${subject}<ul class="tree">${answers}</ul></div>`;
}
function viewFieldGuide() {
  const G = DATA.field_guide, verbs = Object.keys(G);
  const chosen = verbs.includes(state.filter["guide"]) ? state.filter["guide"] : verbs[0];
  let html = viewLead("encyclopedia", "guide");
  html += `<div class="filters" role="group" aria-label="Verb">${verbs.map((verb) => `<button data-guide="${esc(verb)}" aria-pressed="${verb === chosen}">${esc(words(verb))}</button>`).join("")}</div>`;
  return html + `<div class="card guide">${guideNode(G[chosen], 0)}</div>`;
}

function viewSyllabus() {
  const S = DATA.atlas.syllabus, names = Object.keys(S);
  const chosen = names.includes(state.filter["syllabus"]) ? state.filter["syllabus"] : names[0];
  let html = viewLead("grammar", "syllabus");
  html += `<div class="filters" role="group" aria-label="Course">${names.map((name) => `<button data-syllabus="${esc(name)}" aria-pressed="${name === chosen}">${esc(words(name))}</button>`).join("")}</div>`;
  html += S[chosen].map((layer, index) => `<div class="card"><h3>Step ${index + 1}</h3><div class="stack">${layer.map((id) => {
    const entry = E[id], course = (entry.courses || []).find((c) => c.name === chosen);
    const exercises = (entry.attested_by || []).length;
    return `<div class="row">${link(id)}${chip(entry.part)}${course ? `<span class="soft">ch. ${course.chapter}</span>` : ""}${exercises ? chip(`${exercises} exercise${exercises === 1 ? "" : "s"}`) : ""}</div>`;
  }).join("")}</div></div>`).join("");
  return html;
}

function viewPhrasebook() {
  // binding idioms and phrases, each with its uses and the applications that share it
  let html = viewLead("grammar", "phrasebook");
  for (const pattern of Object.keys(PATTERNS)) {
    const items = DATA.phrasebook.filter((idiom) => idiom.pattern === pattern);
    if (!items.length) continue;
    html += `<div class="card"><h3>${esc(words(pattern))}</h3><p class="soft">${esc(PATTERNS[pattern])}.</p>` + items.map((idiom) => {
      const isPhrase = pattern.endsWith("_phrase");
      const use = ([first, second]) => `<div class="row">${link(first)}${pattern === "chain" ? `<span class="soft">as</span>${second.split(", ").map((c) => link(c)).join(" ")}` : isPhrase ? "" : `<span class="soft">binds</span>${link(second)}`}</div>`;
      return `<details class="group"><summary><span>${pattern === "chain" ? `<span class="id">${esc(idiom.over)}</span>` : idiom.over ? `over <span class="id">${esc(idiom.over)}</span>` : "every contract"}${idiom.changes_mood ? " " + pill("changes the mood", "wait") : ""}</span><b>${idiom.uses.length}</b></summary><div class="stack"><div class="row">${idiom.applications.map((a) => chip(words(a))).join("")}</div>${idiom.uses.slice(0, 60).map(use).join("")}${idiom.uses.length > 60 ? `<p class="soft">and ${idiom.uses.length - 60} more</p>` : ""}</div></details>`;
    }).join("") + `</div>`;
  }
  return html;
}

function viewGrammar() {
  const [sub, chosen] = subTabs("grammar");
  if (chosen === "phrasebook") return sub + viewPhrasebook();
  if (chosen === "atlas") return sub + viewAtlas();
  if (chosen === "syllabus") return sub + viewSyllabus();
  let html = sub + viewLead("grammar", "grammar");
  html += `<div class="card"><h3>Parts of speech</h3><dl>${G.parts.map((part) => `<dt>${esc(part.part)} <span class="soft">· ${part.count}</span></dt><dd>${esc(part.what)}</dd>`).join("")}</dl>` +
    `<h3>Not grammar</h3><p class="soft">Words the dictionary holds that belong to another book.</p><dl>${G.other_parts.map((part) => `<dt>${esc(part.part)} <span class="soft">· ${part.count}</span></dt><dd>${esc(part.what)} <span class="soft">(${esc(part.book)})</span></dd>`).join("")}</dl></div>`;
  const verb = Object.fromEntries(G.verbs.map((v) => [v.id, v]));
  const verbBody = (v) => `<div class="stack" style="padding:6px 0;border-top:1px solid var(--line)"><div class="row">${link(v.id)}${v.strategies.length ? chip(`${v.strategies.length} methods`) : chip("no method yet")}</div>` +
    `<span class="soft">${esc(v.intent)}</span>` +
    (v.takes.length ? `<div class="stack">${v.takes.map(([input, output]) => `<div class="row">${link(input)}<span class="soft">→</span>${link(output)}</div>`).join("")}</div>` : `<span class="soft">no sentence uses it yet</span>`) + `</div>`;
  html += `<div class="card"><h3>The verb tree</h3><p class="soft">The closed list of core verbs, the narrower verbs under each, and for each the nouns its clauses take and give in the literature.</p>`;
  for (const core of G.verbs.filter((v) => !v.is)) {
    const narrower = core.narrower.map((id) => verb[id]);
    html += `<details class="group"><summary><span>${words(core.id)}</span><b>${narrower.length} narrower</b></summary><div class="stack">${verbBody(core)}${narrower.map(verbBody).join("")}</div></details>`;
  }
  html += `</div><div class="card"><h3>Properties</h3><p class="soft">Conditions that hold of data. A method's precondition needs one; a sentence declares which hold.</p>`;
  for (const prop of G.properties) {
    html += `<div class="stack" style="border-top:1px solid var(--line);padding-top:8px">${link(prop.id)}<span class="soft">${esc(prop.summary)}</span>` +
      `<div class="row"><span class="soft">needed by</span>${prop.needed_by.length ? prop.needed_by.map((id) => link(id)).join(" ") : '<span class="soft">no method</span>'}</div>` +
      `<div class="row"><span class="soft">declared by</span>${prop.declared_by.length ? prop.declared_by.map((id) => link(id)).join(" ") : '<span class="soft">no sentence</span>'}</div></div>`;
  }
  html += `</div><div class="card"><h3>Gaps</h3><p class="soft">Words nothing uses yet, in any role: the concordance in the literature lists every use.</p>${bars(P.grammar, "")}</div>`;
  return html;
}

const CONCORDANCE_GROUPS = {
  part: ["Part", (entry) => entry.part],
  role: ["Role", (entry) => entry.used_in.length ? [...new Set(entry.used_in.map(([, , role]) => ROLES[role] || role))] : "not used yet"],
};

function viewConcordance() {
  const intro = viewLead("literature", "concordance");
  const [pick, key] = groupBy(CONCORDANCE_GROUPS);
  const words_ = narrow(Object.values(E).filter((entry) => ["noun", "verb", "property"].includes(entry.part)));
  return intro + pick + groups(grouped(words_, key), (entry) => `<button class="item" data-go="${esc(entry.id)}"><span class="id">${esc(entry.id)}</span>` +
    `<span class="row">${chip(entry.part)}${entry.used_in.length ? chip(`${entry.used_in.length} uses`) : pill("not used yet", "wait")}</span></button>`);
}

function viewLiterature() {
  const [pick, chosen] = subTabs("literature");
  let html = pick;
  if (chosen === "concordance") return html + viewConcordance();
  if (chosen === "practice") return html + viewPractice();
  html += viewLead("literature", "sentences") + viewSentences();
  if (P.literature.chapters.length) html += `<div class="card"><h3>Chapters that teach blocks</h3>${P.literature.chapters.map((chapter) => `<div class="stack"><b>${esc(chapter.title)}</b><div class="row">${chapter.teaches.map((id) => link(id)).join(" ")}</div></div>`).join("")}</div>`;
  return html;
}

function viewMethods() {
  const [pick, key] = groupBy(METHOD_GROUPS);
  return pick + list(local("strategy"), key);
}

function viewCode() {
  const pairs = [];
  for (const method of local("strategy")) for (const item of method.links) pairs.push({method, item});
  const [pick, key] = groupBy(CODE_GROUPS);
  return viewLead("dictionary", "code") + pick + groups(grouped(pairs, key), ({method, item}) => {
    const [kind, label] = STATUS[item.status] || ["wait", item.status];
    return `<button class="item" data-go="${esc(method.id)}"><span class="id">${esc(method.id)}</span><span class="row">${pill(label, kind)}${item.library ? chip(item.library) : ""}${(item.symbols || []).slice(0, 3).map((symbol) => `<span class="id soft">${esc(symbol.name)}</span>`).join("")}</span></button>`;
  });
}

function viewWords() {
  const [pick, key] = groupBy(WORD_GROUPS);
  return pick + list(narrow(Object.values(E).filter((entry) => WORDS.includes(entry.part))), key);
}

function viewSentences() {
  const [pick, key] = groupBy(SENTENCE_GROUPS);
  return pick + list(local("sentence"), key);
}
