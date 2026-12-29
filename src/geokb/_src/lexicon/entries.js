function viewProgress() {
  const methods = all("strategy").length, links = P.links.status;
  const linkTotal = Object.values(links).reduce((a, b) => a + b, 0);
  const linked = (links.read || 0) + (links.run || 0);
  const readings = P.literature.readings, claimTotal = C.length;
  let html = `<p class="soft">The knowledge base is a language, shown here as four books. Each has its own board. The bench's progress is not here: it is <a href="https://github.com/jejjohnson/geobench/blob/main/docs/kb/results.md" target="_blank" rel="noopener">geobench's results page</a>.</p>`;
  html += `<div class="tiles">` +
    `<div class="tile"><b>${methods}</b><span>methods in the dictionary</span></div>` +
    `<div class="tile"><b>${all("sentence").length}</b><span>sentences in the literature</span></div>` +
    `<div class="tile"><b>${G.verbs.length}</b><span>verbs in the grammar</span></div>` +
    `<div class="tile"><b>${claimTotal}</b><span>claims in the encyclopedia</span></div></div>`;
  html += `<div class="card"><h3>Dictionary</h3><p class="soft">Each bar counts how many of the ${methods} methods have one piece filled in. Like a word that enters the dictionary once people write it, a method is attested when a problem uses it or a chapter teaches it; ${P.seeds} are seeds, taught in a course and not yet used by any problem.</p>${bars(P.coverage, "methods")}`;
  html += `<h3>Links to the stack</h3>${meter("linked to code", linked, linkTotal, "good")}${meter("searched for, not in the stack", links.not_found || 0, linkTotal, "miss")}`;
  html += `<h3>Links by library</h3>`;
  for (const [name, count] of Object.entries(P.links.library).sort((a, b) => b[1] - a[1])) html += meter(name === "nowhere" ? "searched for, not found" : name, count, linkTotal, name === "nowhere" ? "miss" : "");
  html += `<h3>Methods by course</h3>`;
  for (const [name, count] of Object.entries(P.courses).sort((a, b) => b[1] - a[1])) html += meter(name === "none yet" ? "no course yet (came from a sentence)" : words(name), count, methods);
  html += `<h3>Entries by part and layer</h3>`;
  const parts = Object.entries(P.counts).map(([part, layers]) => [part, layers, Object.values(layers).reduce((a, b) => a + b, 0)]).sort((a, b) => b[2] - a[2]);
  const most = parts[0][2];
  for (const [part, layers, total] of parts) {
    html += `<div class="meter"><div class="label"><span>${esc(part)}</span><b>${total}</b></div><div class="track">` +
      Object.entries(layers).map(([layer, count]) => `<i class="${layer}" style="width:${100 * count / most}%" title="${esc(layer)} ${count}"></i>`).join("") + `</div></div>`;
  }
  html += `<div class="row">${["core", "general", "domain", "implementation"].map((layer) => chip(layer, layer)).join("")}</div></div>`;
  html += `<div class="card"><h3>Literature</h3><p class="soft">Like everything written in a language, sentences such as ours: here, the problems with their steps, and the course chapters that teach the methods.</p><div class="tiles">` +
    `<div class="tile"><b>${all("sentence").length}</b><span>sentences, in ${Object.keys(P.applications).length} applications</span></div>` +
    `<div class="tile"><b>${readings.accepted || 0}</b><span>readings accepted</span></div>` +
    `<div class="tile"><b>${readings.rejected || 0}</b><span>readings rejected</span></div>` +
    `<div class="tile"><b>${P.literature.chapters.length}</b><span>chapters that teach blocks</span></div></div>`;
  for (const [name, ids] of Object.entries(P.applications)) html += `<div class="stack"><b>${esc(name)}</b>${ids.map((id) => `<div>${link(id)}<div class="soft">${esc(E[id].text)}</div></div>`).join("")}</div>`;
  html += `</div><div class="card"><h3>Grammar</h3><p class="soft">Like a grammar rule nobody writes a sentence with: how much of the grammar the problems use. A word no problem uses came too early, or a problem is still missing.</p>${bars(P.grammar, "")}</div>`;
  html += `<div class="card"><h3>Encyclopedia</h3><p class="soft">Like facts about thermometers with their footnotes: every claim about a method (what it costs, how accurate it is, how it behaved), by where it comes from.</p>`;
  for (const [source, count] of Object.entries(P.encyclopedia.by_source).sort((a, b) => b[1] - a[1])) {
    const [kind, label] = SOURCES[source] || ["wait", source];
    html += meter(label, count, claimTotal, kind, "claims");
  }
  html += `<h3>By criterion</h3>`;
  for (const [criterion, count] of Object.entries(P.encyclopedia.by_criterion).sort((a, b) => b[1] - a[1])) html += meter(words(criterion), count, claimTotal, "", "claims");
  return html + `</div>`;
}

function plans(parse) {
  if (!parse.plans.length) return "";
  const feasible = parse.plans.filter((plan) => plan.feasible);
  const shown = (feasible.length ? feasible : parse.plans).slice(0, 3);
  return `<h3>${feasible.length ? "Plans that fit the budget" : "No plan fits the budget"}</h3>` + shown.map((plan) => {
    const error = plan.accuracy === null ? "error to be measured" : `declared error ${plan.accuracy.toFixed(2)}`;
    const caveats = plan.caveats.map((caveat) => `<span class="soft" style="font-size:13px">caveat: ${esc(caveat)}</span>`).join("");
    return `<div class="stack"><div class="row">${plan.strategies.map((id) => link(id)).join('<span class="soft">→</span>')}</div>` +
      `<span class="soft">${Math.round(plan.time_seconds)} s, ${esc(error)}${plan.feasible ? "" : `; ${esc(plan.reason)}`}</span>${caveats}</div>`;
  }).join("");
}

function chain(parse) {
  let html = `<div class="chain">`, last = null;
  for (const item of parse.clauses) {
    const clause = E[item.id];
    if (clause.input !== last) html += `<div class="noun">${link(clause.input)}</div>`;
    const admitted = item.verdicts.filter((v) => v.verdict === "admitted");
    const others = item.verdicts.filter((v) => v.verdict !== "admitted");
    html += `<div class="arrow">│</div><div class="step"><span>${esc(clause.text)}</span>` +
      `<span class="row">${link(clause.id)}${item.repeat ? chip(`once per ${item.repeat}`) : ""}</span>` +
      `<span class="row">${admitted.map((v) => `${link(v.strategy)} ${pill("fits", "good")}`).join(" ")}</span>` +
      (others.length ? `<details><summary><span class="more">${others.length} other method${others.length > 1 ? "s" : ""} considered</span></summary><div class="stack" style="padding-top:6px">` +
        others.map((v) => `<div>${link(v.strategy)} ${pill(v.verdict.replace(/_/g, " "), VERDICT[v.verdict] || "wait")}<div class="soft">${esc(v.reason)}</div></div>`).join("") + `</div></details>` : "") +
      `</div><div class="arrow">▼</div><div class="noun">${link(clause.output)}</div>`;
    last = clause.output;
  }
  return html + `</div>`;
}

function viewSentence(entry) {
  let html = `<div class="card"><p>${esc(entry.text)}</p><dl>` +
    (entry.activity ? `<dt>activity</dt><dd><a href="${activityHref(entry.activity)}">${esc(placeName(entry.activity))}</a>${entry.attribution ? ` <span class="soft">· ${words(entry.attribution)}</span>` : ""}</dd>` : "") +
    `<dt>question</dt><dd>${value(entry.question)}</dd><dt>given</dt><dd>${value(Object.keys(entry.given || {}))}</dd>` +
    `<dt>sizes</dt><dd>${value(entry.sizes)}</dd><dt>budgets</dt><dd>${value(entry.budgets)}</dd></dl></div>`;
  for (const parse of entry.parses) {
    html += `<div class="card"><div class="row"><b>Reading: ${words(parse.id)}</b>${parse.status ? chip(parse.status) : ""}</div>${chain(parse)}${plans(parse)}</div>`;
  }
  if ((entry.alternatives || []).length) html += `<div class="card"><h3>Other readings, not written out</h3>${entry.alternatives.map((text) => `<p>${esc(text)}</p>`).join("")}</div>`;
  if ((entry.residue || []).length) html += `<div class="card"><h3>What the sentence leaves out</h3><p>${entry.residue.map(words).join(", ")}</p></div>`;
  return html;
}

function viewStrategy(entry) {
  let html = `<div class="row" style="font-size:14px"><span class="soft">Verb</span>${link(entry.verb)}` +
    (entry.core_verb !== entry.verb ? `<span class="soft">a kind of</span>${link(entry.core_verb)}` : "") + `${chip(entry.rung)}` +
    ((entry.scales || []).length ? `<span class="soft">· lives</span>${entry.scales.map((scale) => chip(scale.replace(/_/g, " "))).join("")}` : "") + `</div>` +
    (entry.status === "seed" ? `<p>${pill("seed", "wait")} A course teaches it, and no sentence uses it yet. It was written from textbook knowledge, and the stack's code for it, where there is any, was read and not run.</p>` : "") +
    ((entry.courses || []).length ? `<p class="soft" style="font-size:14px">Taught in ${entry.courses.map((course) => `${words(course.name)} ch. ${course.chapter} (${words(course.family)})`).join("; ")}.</p>` : "");
  const tex = (entry.notations || {}).tex || [];
  if (entry.symbols) html += viewSymbols(entry) + viewSignature(entry);
  else if (tex.length || entry.math || (entry.steps || []).length) {
    html += `<div class="card"><h3>${(entry.steps || []).length ? `Its steps, joined by ${esc(entry.connective || "then")}` : "The maths"}</h3>`;
    if ((entry.steps || []).length) {
      entry.steps.forEach((id, index) => {
        const step = E[id], stepTex = (step.notations || {}).tex || [];
        html += `<div class="stack"><div>${index + 1}. ${link(id)}</div><span class="soft">${esc(step.text)}</span>${stepTex.length ? stepTex.map(math).join("") : step.math ? `<pre>${esc(step.math)}</pre>` : ""}</div>`;
      });
    } else html += tex.length ? tex.map(math).join("") : `<pre>${esc(entry.math)}</pre>`;
    html += `</div>`;
  }
  if (entry.contract && !entry.symbols) html += `<div class="card"><h3>What goes in and comes out</h3>${entry.named_contract ? `<p class="soft">The contract ${link(entry.named_contract)}, shared with ${all("strategy").filter((s) => s.named_contract === entry.named_contract && s.id !== entry.id).map((s) => link(s.id)).join(", ")}.</p>` : ""}${["inputs", "outputs"].map((side) => `<b>${side}</b><dl>${Object.entries(entry.contract[side] || {}).map(([name, spec]) => `<dt>${words(name)}</dt><dd>${esc((spec.dims || []).length ? `[${spec.dims.join(", ")}]` : "one number")} <span class="soft">${esc(spec.units || "")}</span></dd>`).join("")}</dl>`).join("")}</div>`;
  if (entry.model) html += viewModel(entry);
  html += viewUsage(entry) + viewNeighbours(entry);
  const facts = ["satisfies", "settings", "guarantees", "requires"].filter((key) => entry[key] && Object.keys(entry[key]).length);
  if (facts.length) html += `<div class="card">${facts.map((key) => `<details><summary><b>${words(key)}</b> <span class="more">open</span></summary><div style="padding-top:8px">${value(entry[key])}</div></details>`).join("")}</div>`;
  const about = C.filter((claim) => claim.about === entry.id);
  if (about.length) html += `<div class="card"><h3>What is claimed about it</h3><p class="soft">As an encyclopedia says how accurate a thermometer is and who found it out: what is known about this method, each with its source.</p>${about.map(claimRow).join("")}</div>`;
  if (entry.symbols) html += viewCodeTabs(entry);
  else {
    html += viewRosettaRow(entry);
    if (entry.links.length) html += `<div class="card"><h3>Where the stack implements it</h3>${entry.links.map(codeLink).join("")}</div>`;
  }
  if (entry.attested_by.length) html += `<div class="card"><h3>Attested by</h3><p class="soft">As a word earns its place once people write it: the problems that use this method.</p><div class="row">${entry.attested_by.map((id) => link(id)).join(" ")}</div></div>`;
  if (entry.taught_in.length) html += `<div class="card"><h3>Taught in</h3>${entry.taught_in.map((chapter) => `<p>Operators course, ${esc(chapter.title)}</p>`).join("")}</div>`;
  return html + viewSources(entry);
}

function codeLink(item) {
  const [kind, label] = STATUS[item.status] || ["wait", item.status];
  return `<div class="stack"><div class="row">${pill(label, kind)}${item.library ? `<b>${esc(item.library)}</b>` : ""}</div>` +
    ((item.symbols || []).length ? `<div class="row">${item.symbols.map((symbol) => `<a class="id" href="${esc(symbol.url)}" target="_blank" rel="noopener">${esc(symbol.name)}</a>`).join(" ")}</div>` : "") +
    (item.differs ? `<p><span class="soft">How the code differs:</span> ${esc(item.differs)}</p>` : "") +
    (item.searched ? `<p><span class="soft">Searched:</span> ${value(item.searched)}</p>` : "") +
    `</div>`;
}

function viewGeneric(entry) {
  const skip = new Set(["id", "part", "layer", "text", "file", "application", "points_at", "pointed_at_by", "summary", "intent", "statement", "used_in", "found_with", "usage", "neighbours", "rosetta", "sources", "unsourced"]);
  const keys = Object.keys(entry).filter((key) => !skip.has(key));
  let html = entry.text && entry.summary && entry.text !== entry.summary ? `<div class="card"><p>${esc(entry.text)}</p></div>` : "";
  if (keys.length) html += `<div class="card">${keys.map((key) => `<div class="stack"><h3>${words(key)}</h3><div>${value(entry[key])}</div></div>`).join("")}</div>`;
  return html + viewSources(entry);
}

function viewEntry(entry) {
  let html = viewEntryHead(entry) + viewFiguresOf(entry);
  html += entry.part === "sentence" ? viewSentence(entry) : entry.part === "strategy" ? viewStrategy(entry) : entry.part === "symbol" ? viewSymbol(entry) : entry.part === "figure" ? viewFigure(entry) : entry.part === "card" ? viewCard(entry) + viewSources(entry) : viewGeneric(entry);
  html += entry.part === "strategy" ? practiceCard("Practise it", PRACTICE.filter((each) => (each.practises || []).includes(entry.id))) : entry.part === "sentence" ? practiceCard("Practise first", PRACTICE.filter((each) => (each.leads_to || []).includes(entry.id))) : "";
  if (entry.used_in) html += viewUsedIn(entry) + viewFoundWith(entry);
  else if (entry.pointed_at_by.length) {
    const groups = {};
    for (const id of entry.pointed_at_by) (groups[E[id].part] = groups[E[id].part] || []).push(id);
    html += `<div class="card"><h3>Used by</h3>${Object.entries(groups).map(([part, ids]) => `<div class="stack"><span class="soft">${esc(part)}</span><div class="row">${ids.map((id) => link(id)).join(" ")}</div></div>`).join("")}</div>`;
  }
  return html;
}

function viewRosettaRow(entry) {
  // the Rosetta Stone: the method in every notation, side by side, with its nouns typed
  const r = entry.rosetta;
  if (!r) return "";
  const cells = Object.entries(r.notations).filter(([name]) => name !== "tex");
  if (!cells.length) return "";
  const variants = r.scales.length > 1 ? `<div class="row"><span class="soft">One method at several scales:</span>${r.scales.map((item) => `${link(item.strategy)}${item.scales.length ? `<span class="soft">(${esc(item.scales.join(", ").replace(/_/g, " "))})</span>` : ""}`).join(" ")}</div>` : "";
  const block = ([name, cell]) => `<div class="stack" style="border-top:1px solid var(--line);padding-top:8px"><div class="row">${E[name] ? link(name) : `<b>${esc(name)}</b>`}${cell.checked.length ? pill("checked", "good") : ""}${cell.code.length ? chip("stack code") : ""}</div>` +
    Object.entries(cell.forms).map(([key, [strategy, notation]]) => `${key !== name ? `<span class="soft">${esc(words(key))}</span>` : ""}${codeBlock(notation, E[strategy].notations[notation])}`).join("") +
    (Object.keys(cell.typed).length ? `<dl>${Object.entries(cell.typed).map(([noun, type]) => `<dt>${link(noun)}</dt><dd>${esc(type)}</dd>`).join("")}</dl>` : "") +
    (cell.code.length ? `<div class="row"><span class="soft">code:</span>${cell.code.map((id) => `<span class="id">${esc(id)}</span>`).join(" ")}</div>` : "") +
    cell.checked.map((check) => `<p class="soft">Checked ${esc(check.notation)} against ${esc(check.against)} by <span class="id">${esc(check.by.test)}</span> at geobench ${esc(check.by.commit.slice(0, 7))}: ${esc(check.tolerance)}.</p>`).join("") + `</div>`;
  return `<div class="card"><h3>In every notation</h3><p class="soft">As our sentence reads the same in English, in Spanish and in a weather diary: this method in each notation it is written in, with the stack's code beside it, and ✓ where one form was checked against another.</p>${variants}${cells.map(block).join("")}</div>`;
}

function viewRosetta() {
  // a grid of methods by notation, grouped by verb, with a filter for what a form lacks
  const notations = all("notation").map((n) => n.id).filter((id) => id !== "tex");
  const has = state.filter["rosetta/has"] || "", lacks = state.filter["rosetta/lacks"] || "";
  const pick = (key, chosen, label) => `<div class="filters" role="group" aria-label="${label}"><span class="soft" style="align-self:center">${label}</span>` +
    [["", "any"], ...notations.map((id) => [id, id])].map(([id, text]) => `<button data-rosetta="${key}:${id}" aria-pressed="${chosen === id}">${esc(text)}</button>`).join("") + `</div>`;
  const intro = viewLead("dictionary", "rosetta");
  const mark = (id, name) => {
    const cell = ((E[id].rosetta || {}).notations || {})[name];
    if (!cell) return `<td class="soft">·</td>`;
    const sign = (Object.keys(cell.forms).length ? "form" : "") + (cell.code.length ? (Object.keys(cell.forms).length ? " + code" : "code") : "");
    return `<td>${esc(sign)}${cell.checked.length ? " ✓" : ""}</td>`;
  };
  let html = intro + pick("has", has, "Written in") + pick("lacks", lacks, "Not in");
  let shown = 0;
  for (const [verb, rows] of Object.entries(DATA.rosetta)) {
    const names = Object.entries(rows).filter(([, cells]) => (!has || cells.includes(has)) && (!lacks || !cells.includes(lacks))).map(([name]) => name).filter((name) => narrow([E[name]]).length);
    if (!names.length) continue;
    shown += names.length;
    html += `<details class="group"${has || lacks ? " open" : ""}><summary><span>${words(verb)}</span><b>${names.length}</b></summary><div style="overflow-x:auto"><table class="grid"><thead><tr><th></th>${notations.map((id) => `<th>${esc(id)}</th>`).join("")}</tr></thead><tbody>` +
      names.map((name) => `<tr><td>${link(name)}</td>${notations.map((id) => mark(name, id)).join("")}</tr>`).join("") + `</tbody></table></div></details>`;
  }
  return html + `<p class="soft">${shown} methods shown; ✓ marks a translation checked against another.</p>`;
}

function viewNeighbours(entry) {
  // the Thesaurus: the methods like this one, by relation, and what tells them apart
  const found = entry.neighbours || [];
  if (!found.length) return "";
  const byRelation = {};
  for (const item of found) (byRelation[item[1]] = byRelation[item[1]] || []).push(item);
  const label = (relation) => relation === "shares_principles" ? "shares" : relation === "near_rival" ? "answers" : relation === "alias" ? "name" : "differs on";
  const line = ([other, relation, differs]) => `<div class="row">${link(other)}${differs.length ? `<span class="soft">${label(relation)}</span>${differs.map((name) => E[name] ? link(name) : `<span class="id soft">${esc(name)}</span>`).join(" ")}` : ""}</div>`;
  return `<div class="card"><h3>Neighbours</h3><p class="soft">As you read the thermometer but measure the temperature: the methods close to this one, and the fact about your data, or what goes in and comes out, that tells them apart.</p>` +
    Object.keys(RELATIONS).filter((relation) => byRelation[relation]).map((relation) => `<details class="group"${relation !== "near_rival" && relation !== "shares_principles" ? " open" : ""}><summary><span>${esc(RELATIONS[relation])}</span><b>${byRelation[relation].length}</b></summary><div class="stack">${byRelation[relation].map(line).join("")}</div></details>`).join("") + `</div>`;
}

const THESAURUS_GROUPS = {
  verb: ["Verb", (entry) => entry.core_verb],
  relation: ["Closest neighbour", (entry) => (entry.neighbours || []).length ? RELATION_SHORT[entry.neighbours[0][1]] : "no neighbour yet"],
};

function viewThesaurus() {
  const intro = viewLead("dictionary", "thesaurus");
  const pairs = (DATA.unseparated || []).filter((pair) => narrow(pair.map((id) => E[id])).length === pair.length);
  const card = pairs.length ? `<details class="group"><summary><span>Unseparated rivals: only cost can choose</span><b>${pairs.length}</b></summary><div class="stack">${pairs.map(([a, b]) => `<div class="row">${link(a)}<span class="soft">and</span>${link(b)}</div>`).join("")}<p class="soft">Each is either a trade-off that stays, with its claims grounded, or a pair to separate by writing what tells them apart; the list only shrinks.</p></div></details>` : "";
  const [pick, key] = groupBy(THESAURUS_GROUPS);
  return intro + card + pick + groups(grouped(local("strategy"), key), (entry) => {
    const counts = {};
    for (const [, relation] of entry.neighbours || []) counts[relation] = (counts[relation] || 0) + 1;
    return `<button class="item" data-go="${esc(entry.id)}"><span class="id">${esc(entry.id)}</span><span class="row">${Object.keys(RELATIONS).filter((r) => counts[r]).map((r) => chip(`${counts[r]} ${RELATION_SHORT[r]}`)).join("")}</span></button>`;
  });
}

function viewUsage(entry) {
  // the Usage Guide: how the method misleads or fails, gathered from other entries
  const u = entry.usage;
  if (!u) return "";
  const parts = [];
  if (u.differs.length) parts.push(["How the code differs", u.differs.length, u.differs.map(([id, text]) => `<div class="stack"><span class="id soft">${esc(id)}</span><span>${esc(text)}</span></div>`).join("")]);
  if (u.misreadings.length) parts.push(["Misreadings of the sentences it serves", u.misreadings.length, u.misreadings.map(([sentence, which, why]) => `<div class="stack"><div class="row">${link(sentence)}${chip(which)}</div><span>${esc(why)}</span></div>`).join("")]);
  if (u.why_not.length) parts.push(["Why selection did not take it", u.why_not.length, u.why_not.map(([kind, subject, clauses]) => `<div class="stack"><div class="row">${pill(CAUSES[kind] || kind, kind === "mood" ? "wait" : "miss")}${E[subject] ? link(subject) : `<span class="soft">${esc(words(subject))}</span>`}</div><div class="row"><span class="soft">in ${clauses.length} clause${clauses.length === 1 ? "" : "s"}:</span>${clauses.slice(0, 12).map((id) => link(id)).join(" ")}${clauses.length > 12 ? `<span class="soft">and ${clauses.length - 12} more</span>` : ""}</div></div>`).join("")]);
  if (u.caveats.length) parts.push(["Caveats on the plans that use it", u.caveats.length, u.caveats.map((line) => `<p>${esc(line)}</p>`).join("")]);
  if (u.at_risk.length) parts.push(["Principles at risk: what going wrong looks like", u.at_risk.length, u.at_risk.map(([principle, reveals]) => `<div class="row">${link(principle)}<span>${esc(reveals)}</span></div>`).join("")]);
  if (!parts.length) return "";
  return `<div class="card"><h3>How it misleads or fails</h3><p class="soft">As “the temperature of the morning air” hides that it was one balcony: where this method misleads, gathered from its code, the problems it serves, the bench and why it was passed over.</p>` +
    parts.map(([title, count, body]) => `<details class="group"><summary><span>${esc(title)}</span><b>${count}</b></summary><div class="stack">${body}</div></details>`).join("") + `</div>`;
}

const USAGE_GROUPS = {
  verb: ["Verb", (entry) => entry.core_verb],
  cause: ["Why not", (entry) => entry.usage.why_not.length ? [...new Set(entry.usage.why_not.map(([kind]) => CAUSES[kind] || kind))] : "always taken where judged"],
};

function viewUsageGuide() {
  const intro = viewLead("encyclopedia", "usage");
  const [pick, key] = groupBy(USAGE_GROUPS);
  return intro + pick + groups(grouped(local("strategy"), key), (entry) => {
    const u = entry.usage;
    return `<button class="item" data-go="${esc(entry.id)}"><span class="id">${esc(entry.id)}</span><span class="row">` +
      (u.why_not.length ? chip(`${u.why_not.length} causes`) : "") + (u.misreadings.length ? chip(`${u.misreadings.length} misreadings`) : "") +
      (u.caveats.length ? chip(`${u.caveats.length} caveats`) : "") + (u.at_risk.length ? chip(`${u.at_risk.length} at risk`) : "") + `</span></button>`;
  });
}

function viewUsedIn(entry) {
  // the concordance: every use, by the role it plays, each in the sentence that reads it
  if (!entry.used_in.length) return `<div class="card"><h3>Used in</h3><p class="soft">Nothing uses it yet. Like a new word, it earns its place once sentences start to use it.</p></div>`;
  const byRole = {};
  for (const [user, clause, role] of entry.used_in) (byRole[role] = byRole[role] || []).push([user, clause]);
  const line = ([user, clause]) => `<div class="row">${link(user)}${clause ? `<span class="soft">through</span>${link(clause)}` : ""}</div>`;
  return `<div class="card"><h3>Used in</h3><p class="soft">As a concordance lists every sentence a word appears in: ${entry.used_in.length} uses, by the part the word plays in each.</p>` +
    Object.entries(byRole).sort((a, b) => b[1].length - a[1].length).map(([role, lines]) => `<details class="group"><summary><span>${esc(ROLES[role] || role)}</span><b>${lines.length}</b></summary><div class="stack">${lines.map(line).join("")}</div></details>`).join("") + `</div>`;
}

function viewFoundWith(entry) {
  // collocations: what the word is found with across the readings of the literature
  const kinds = Object.entries(entry.found_with || {});
  if (!kinds.length) return "";
  const other = ([name, count]) => `<span class="row" style="gap:4px">${E[name] ? link(name) : `<span class="id">${esc(name)}</span>`}<span class="soft">× ${count}</span></span>`;
  return `<div class="card"><h3>Found with</h3><p class="soft">As thermometer keeps company with measured and temperature: the words this one turns up beside, counted over every problem.</p>` +
    kinds.map(([kind, pairs]) => `<details class="group"${kinds.length === 1 ? " open" : ""}><summary><span>${esc(KINDS[kind] || kind)}</span><b>${pairs.length}</b></summary><div class="row" style="flex-wrap:wrap;gap:6px 14px">${pairs.slice(0, 40).map(other).join("")}</div></details>`).join("") + `</div>`;
}
