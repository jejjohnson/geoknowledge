function groups(pairs, body) {
  // pairs: [name, items]; a row of buttons to show one group, then every group shown under its heading
  const chosen = state.filter[view()] || "";
  const names = pairs.map(([name]) => name);
  const total = new Set(pairs.flatMap(([, items]) => items)).size;
  let html = `<div class="filters" role="group" aria-label="Show">` +
    `<button data-filter="" aria-pressed="${chosen === "" || !names.includes(chosen)}">All · ${total}</button>` +
    pairs.map(([name, items]) => `<button data-filter="${esc(name)}" aria-pressed="${chosen === name}">${words(name)} · ${items.length}</button>`).join("") + `</div>`;
  const shown = names.includes(chosen) ? pairs.filter(([name]) => name === chosen) : pairs;
  html += shown.map(([name, items]) => `<section class="grp"><h3>${words(name)} <b>${items.length}</b></h3><div class="items">${items.map(body).join("")}</div></section>`).join("");
  return html;
}

function grouped(entries, key) {
  // key gives one group name or several: an entry taught in two courses is in both
  const found = {};
  for (const entry of entries) for (const name of [].concat(key(entry))) (found[name] = found[name] || []).push(entry);
  return Object.keys(found).sort().map((name) => [name, found[name]]);
}

function list(entries, group) {
  if (!entries.length) return `<p class="empty">Nothing here.</p>`;
  if (!group) return entries.map(row).join("");
  return groups(grouped(entries, group), row);
}

const METHOD_GROUPS = {
  verb: ["Verb", (entry) => entry.core_verb],
  course: ["Course", (entry) => (entry.courses || []).length ? [...new Set(entry.courses.map((course) => course.name))] : "no course yet"],
  family: ["Family", (entry) => (entry.courses || []).length ? [...new Set(entry.courses.map((course) => course.family))] : "no family yet"],
  scale: ["Scale", (entry) => (entry.scales || []).length ? entry.scales : "not said"],
  status: ["Status", (entry) => entry.status === "seed" ? "seed, no sentence uses it" : "used by a sentence, or a step of one"],
};

const WORD_GROUPS = {
  part: ["Part", (entry) => entry.part],
  layer: ["Layer", (entry) => entry.layer],
  application: ["Application", (entry) => entry.application || "shared by all"],
};
const SENTENCE_GROUPS = {
  application: ["Application", (entry) => entry.application || "general"],
  question: ["Question", (entry) => (entry.question || {}).kind || "not said"],
};
const CODE_GROUPS = {
  library: ["Library", (pair) => pair.item.library || "searched for, not found"],
  status: ["Status", (pair) => (STATUS[pair.item.status] || ["", pair.item.status])[1]],
  stack: ["Stack layer", (pair) => pair.item.stack_layer || "none"],
  verb: ["Verb", (pair) => pair.method.core_verb],
};

function groupBy(options) {
  // the row of buttons that chooses how a tab's list is grouped, and the chosen grouping
  const chosen = options[state.by[view()]] ? state.by[view()] : Object.keys(options)[0];
  const pick = `<div class="filters" role="group" aria-label="Group by"><span class="soft" style="align-self:center">Group by</span>` +
    Object.entries(options).map(([key, [label]]) => `<button data-by="${key}" aria-pressed="${chosen === key}">${label}</button>`).join("") + `</div>`;
  return [pick, options[chosen][1]];
}

function sourcePill(source) {
  const [kind, label] = SOURCES[source] || ["wait", source];
  return pill(label, kind);
}

function claimRow(claim) {
  const [kind, label, meaning] = SOURCES[claim.source] || ["wait", claim.source, ""];
  const where = claim.scenario ? `<span class="soft">in scenario <span class="id">${esc(claim.scenario)}</span>${claim.realism ? ` (${esc(words(claim.realism))} rung)` : ""}${claim.evidence ? `, from <span class="id">evidence/${esc(claim.evidence)}</span>` : ""}</span>` : "";
  return `<div class="stack" style="border-top:1px solid var(--line);padding-top:8px"><div class="row">${chip(words(claim.criterion))}${pill(label, kind)}</div>` +
    `<div>${typeof claim.value === "object" ? value(claim.value) : `<code>${esc(claim.value)}</code>`}</div>${where}<span class="soft" style="font-size:13px">${esc(meaning)}</span></div>`;
}

function subTabs(tab) {
  const options = SUBS[tab], chosen = state.sub[tab] || options[0][0];
  return [`<div class="filters subpills" role="group" aria-label="Show">${options.map(([key, label]) => `<button data-sub="${key}" aria-pressed="${chosen === key}">${label}</button>`).join("")}</div>`, chosen];
}
function viewLead(tab, key) {
  // the top of every view: the everyday sentence first, then what the view is here, then what you'll see
  const [, what, see] = BOOKS[tab].views[key] || [];
  return `<div class="vw-lead">` +
    (NATURAL[key] ? `<div class="vw-lang"><span class="sl">In everyday language</span><p>${esc(NATURAL[key])}</p></div>` : "") +
    (what ? `<div><span class="sl">Here</span><p>${esc(what)}</p></div>` : "") +
    (see ? `<div><span class="sl">What you'll see</span><p>${esc(see)}</p></div>` : "") + `</div>`;
}
