const DATA = /*DATA*/;
const E = DATA.entries, P = DATA.progress, G = DATA.grammar, C = DATA.claims;
const TABS = [["dictionary", "Dictionary"], ["literature", "Literature"], ["grammar", "Grammar"], ["encyclopedia", "Encyclopedia"], ["gallery", "Gallery"], ["progress", "Coverage"]];
const SUBS = {dictionary: [["methods", "Methods"], ["words", "Words"], ["notation", "Notation"], ["thesaurus", "Thesaurus"], ["rivals", "Unseparated rivals"], ["rosetta", "Rosetta Stone"], ["code", "Links to the stack"]],
  literature: [["sentences", "Sentences"], ["concordance", "Concordance"], ["practice", "Practice"]],
  encyclopedia: [["claims", "Claims"], ["usage", "Usage guide"], ["guide", "Field guide"]],
  grammar: [["grammar", "Parts and verbs"], ["phrasebook", "Phrasebook"], ["atlas", "Atlas"], ["syllabus", "Syllabus"]]};
// What each idiom of the Phrasebook means (geokb's phrasebook.PATTERNS).
const PATTERNS = {lifted_over_draw: "a point method applied to every draw, which answers with an interval", grouped_by: "a method applied to each group of a key, its result scattered back", lifted_over: "a method lifted over a dim it does not know, applied to each slice", dims_filled: "a contract's dim symbols filled in with the clause's dims", for_each_phrase: "a run of clauses repeated for each item of a sentence", group_by_phrase: "a run of clauses repeated for each group of a sentence", chain: "a run of verbs that recurs across sentences, each time with clauses of its own: the shape a phrase would take"};
// The Thesaurus's relations, in the order a method's neighbours are listed (geokb's thesaurus.RELATIONS).
const RELATIONS = {minimal_pair: "a minimal pair: one precondition tells them apart", preconditions: "told apart by several preconditions", contract: "told apart by what goes in or comes out", unseparated: "unseparated: only cost can choose", scale: "the same method at another scale", near_rival: "a near rival: the same question, another requirement", alias: "shares a name", shares_principles: "the same verb, resting on the same principles"};
const RELATION_SHORT = {minimal_pair: "minimal pair", preconditions: "preconditions", contract: "contract", unseparated: "unseparated", scale: "scale", near_rival: "near rival", alias: "alias", shares_principles: "same principles"};
// What each kind of "why not" cause means (geokb's usage.CAUSES).
const CAUSES = {mood: "gives another answer than the one asked", precondition: "a declared fact rules it out", undeclared: "a fact it needs was not declared", binding: "the clause does not bind it", budget: "over a budget on its own", other: "other"};
// How a concordance line reads each role (geokb's concordance.ROLES).
const ROLES = {verb: "verb of", kind: "the kind of", part: "part of", requires: "required by", step: "step of", answers: "answered by", input: "input of", output: "output of", given: "given to", binding: "bound by", group_by: "grouped by in", strategy: "implemented by", clause: "clause of", supplies: "supplied by", sentence: "sentence of", scale_of: "has the scale variant", notation: "notation of", declares: "declared by", asks: "asked about by", precondition: "needed by a precondition of", has: "held by"};
// The kinds of collocation (geokb's concordance.KINDS).
const KINDS = {same_clause: "Nouns in the same clause", verbs: "Verbs whose clauses take it", takes: "Nouns its clauses take, are given and give", declared_with: "Properties declared with it", runs: "Runs of clauses it is in"};
// What each source of a claim means, as the encyclopedia explains it.
const SOURCES = {
  illustrative: ["wait", "illustrative", "an order of magnitude written to make selection run, not a measurement"],
  data_dependent: ["wait", "depends on the data", "no single number holds; it depends on the data"],
  code_default: ["wait", "a code default", "taken from a default value in the code"],
  "not said": ["miss", "source not said", "no basis recorded"],
  bench: ["good", "the bench", "measured by geobench; true of that scenario, on made-up or on real data as its rung says"],
};
const WORDS = ["verb", "noun", "property", "question", "connective", "criterion", "principle"];
const MACROS = {"\\vect": "\\mathbf{#1}", "\\mat": "\\mathbf{#1}", "\\gvect": "\\boldsymbol{#1}", "\\gmat": "\\boldsymbol{#1}", "\\op": "\\mathrm{#1}", "\\rIn": "\\textcolor{##1d6bb5}{#1}", "\\rExt": "\\textcolor{##7a4cc2}{#1}", "\\rPar": "\\textcolor{##a85d00}{#1}", "\\rCon": "\\textcolor{##5b6672}{#1}", "\\rSta": "\\textcolor{##0a7a6e}{#1}", "\\rEst": "\\textcolor{##b02e74}{#1}", "\\rOut": "\\textcolor{##2b7a30}{#1}"};
const STATUS = {run: ["good", "linked"], read: ["good", "linked"], not_found: ["miss", "not in the stack"]};
const VERDICT = {admitted: "good", infeasible: "miss", wrong_answer: "miss", undetermined: "wait", unbound: "wait"};
let state = {tab: "dictionary", filter: {}, by: {}, sub: {}, finder: {core: "", verb: "", path: []}};

const esc = (text) => String(text).replace(/[&<>"]/g, (c) => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]));
// a citation, with its DOI, arXiv number or address as a link
const cite = (text) => String(text).split(/(doi:10\.\S+|arXiv:\d{4}\.\d+|https:\/\/\S+)/).map((piece, index) => {
  if (index % 2 === 0) return esc(piece);
  const url = piece.startsWith("doi:") ? `https://doi.org/${encodeURI(piece.slice(4))}` : piece.startsWith("arXiv:") ? `https://arxiv.org/abs/${piece.slice(6)}` : piece;
  return `<a class="link" href="${esc(url)}" target="_blank" rel="noopener">${esc(piece)}</a>`;
}).join("");
const viewSources = (entry) => (entry.sources || []).length ? `<div class="card"><h3>Sources</h3>${entry.sources.map((text) => `<p>${cite(text)}</p>`).join("")}</div>`
  : entry.unsourced ? `<div class="card"><h3>Sources</h3><p>No published source: ${esc(entry.unsourced)}.</p></div>` : "";
const all = (part) => Object.values(E).filter((entry) => entry.part === part);
// ----- the chooser: the system or the application the reader is in; "" is everything -----
// What a place reads comes from geokb, which asks the validator's own rule (tree.readable).
let AT = "";
let leftOut = new Set();
const TREE = DATA.tree;
const here = (entry) => !AT || !entry || !entry.place || TREE.reads[AT].includes(entry.place);
// keeps the items whose entry can be read from here, and remembers the entries it leaves out
const narrow = (items, entryOf = (item) => item) => items.filter((item) => here(entryOf(item)) || !leftOut.add(entryOf(item).id));
const local = (part) => narrow(all(part));
const placeName = (place) => { const name = place.replace(/^(rule|activity)\./, "").split("/").pop().replace(/_/g, " "); return name.charAt(0).toUpperCase() + name.slice(1); };
const everything = () => `<button class="linkish" data-at="">Show everything</button>`;
const link = (id, label) => E[id] ? `<a class="link" href="#${esc(id)}" data-go="${esc(id)}">${esc(label || id)}</a>` : `<span class="id">${esc(label || id)}</span>`;
const chip = (text, kind) => `<span class="chip ${kind || ""}">${esc(text)}</span>`;
const pill = (text, kind) => `<span class="pill ${kind}">${esc(text)}</span>`;
// a list keeps its own grouping and filter in each tab and each part of the dictionary
const view = () => state.tab + "/" + (state.sub[state.tab] || "");
const words = (text) => esc(String(text).replace(/_/g, " "));

const ROLE = {input: ["rIn", "in", "Input"], external: ["rExt", "ext", "External input"], parameter: ["rPar", "par", "Parameter"], constant: ["rCon", "con", "Constant"], state: ["rSta", "sta", "State"], estimated: ["rEst", "est", "Estimated"], output: ["rOut", "out", "Output"]};
function codeBlock(key, lines) {
  // each notation is highlighted in its own language: Python, Rust, SQL or YAML
  // a library's line (scipy, sql_rollup) takes the language of the notation that lists it
  const notation = E[key] || all("notation").find((n) => (n.libraries || []).includes(key)) || {};
  const source = [].concat(lines).join("\n"), named = notation.language || "";
  const language = /^Rust/.test(named) ? "rust" : /^SQL/.test(named) ? "sql" : /dvc\.yaml/.test(named) ? "yaml" : /Python/.test(named) ? "python" : "";
  if (window.hljs && language && hljs.getLanguage(language)) {
    try { return `<pre data-language="${language}">${hljs.highlight(source, {language}).value}</pre>`; } catch (error) { /* fall through to the plain text */ }
  }
  return `<pre>${esc(source)}</pre>`;
}
const CODE_NAMES = {jax: "JAX", rust: "Rust", duckdb: "DuckDB", polars: "Polars", numpy: "NumPy", scipy: "SciPy", sql: "SQL", pandas: "pandas"};
function inlineMath(tex) {
  if (typeof katex !== "undefined") {
    try { return katex.renderToString(tex, {displayMode: false, macros: MACROS, throwOnError: false}); } catch (error) { /* fall through to the source */ }
  }
  return `<code>${esc(tex)}</code>`;
}
function roleTex(role, tex) { return ROLE[role] ? `\\${ROLE[role][0]}{${tex}}` : tex; }
function roleChip(role) { return ROLE[role] ? `<span class="role role-${ROLE[role][1]}">${ROLE[role][2]}</span>` : `<span class="soft">·</span>`; }

function viewSymbols(entry) {
  // the maths with each symbol coloured by its role, and the symbols in a table
  const s = entry.symbols, tex = (entry.notations || {}).tex || [];
  let html = `<div class="card"><h3>The maths</h3>${tex.map(math).join("")}`;
  html += `<table class="grid sym"><thead><tr><th>Role</th><th>Symbol</th><th>Name</th><th>Shape</th><th>Unit</th></tr></thead><tbody>` +
    s.rows.map((row) => `<tr><td class="t">${roleChip(row.role)}</td><td class="t">${inlineMath(roleTex(row.role, row.symbol))}${row.element ? `, ${inlineMath(roleTex(row.role, row.element))}` : ""}</td>` +
      `<td class="n">${row.contract ? `<span class="id">${esc(row.name)}</span>` : esc(row.name)}</td>` +
      `<td class="t">${row.shape ? inlineMath(row.shape) : row.dims.length ? `<code>(${esc(row.dims.join(", "))})</code>` : ""}</td><td class="t">${esc(row.units || "")}</td></tr>`).join("") +
    `</tbody></table>`;
  if ((entry.steps || []).length) html += `<p class="soft">The name stands for these steps, joined by ${esc(entry.connective || "then")}: ${entry.steps.map((id) => link(id)).join(", ")}.</p>`;
  return html + `</div>`;
}

function viewSignature(entry) {
  // the contract as the code types it: arrays in jaxtyping, carriers and tables by their own types
  const s = entry.symbols;
  const shared = entry.named_contract ? `<p class="soft">The contract ${link(entry.named_contract)}, shared with ${all("strategy").filter((x) => x.named_contract === entry.named_contract && x.id !== entry.id).map((x) => link(x.id)).join(", ")}.</p>` : "";
  return `<div class="card"><h3>What goes in and comes out</h3>${shared}<table class="grid sym"><thead><tr><th></th><th>Name</th><th>Symbol</th><th>Type</th><th>Units</th></tr></thead><tbody>` +
    s.contract.map((item) => `<tr><td class="t soft">${item.side === "inputs" ? "in" : "out"}</td><td class="t"><span class="id">${esc(item.name)}</span></td><td class="t">${item.symbol ? inlineMath(roleTex(item.role, item.symbol)) : ""}</td><td class="n"><code>${esc(item.type)}</code></td><td class="t">${esc(item.units)}</td></tr>`).join("") +
    `</tbody></table></div>`;
}

function viewCodeTabs(entry) {
  // the code in tabs: JAX and Rust for arrays, DuckDB and Polars for tables, then the stack's own
  const tabs = entry.symbols.code.map((key) => [key, CODE_NAMES[key] || words(key)]);
  if (entry.links.length) tabs.push(["geostack", "In GeoStack"]);
  if (!tabs.length) return "";
  const checked = (key) => (entry.checked || []).filter((check) => check.notation === key || check.against === key)
    .map((check) => `<p class="soft">Checked ${esc(check.notation)} against ${esc(check.against)} by <span class="id">${esc(check.by.test)}</span> at geobench ${esc(check.by.commit.slice(0, 7))}: ${esc(check.tolerance)}.</p>`).join("");
  const panel = ([key], index) => `<div class="stack" data-panel="${index}"${index ? " hidden" : ""}>` +
    (key === "geostack" ? entry.links.map(codeLink).join("") : `${codeBlock(key, entry.notations[key])}${checked(key)}`) + `</div>`;
  return `<div class="card codetabs"><h3>In code</h3><div class="filters" role="tablist">${tabs.map(([, label], index) => `<button data-code="${index}" aria-pressed="${index === 0}">${esc(label)}</button>`).join("")}</div>${tabs.map(panel).join("")}</div>`;
}

function math(tex) {
  if (window.katex) {
    try { return `<div class="math">${katex.renderToString(tex, {displayMode: true, macros: MACROS, throwOnError: false})}</div>`; } catch (error) { /* fall through to the source */ }
  }
  return `<pre>${esc(tex)}</pre>`;
}

function value(item) {
  if (item === null || item === undefined || item === "") return '<span class="soft">none</span>';
  if (Array.isArray(item)) return item.length ? item.map(value).join(", ") : '<span class="soft">none</span>';
  if (typeof item === "object") {
    const keys = Object.keys(item);
    if (!keys.length) return '<span class="soft">none</span>';
    return `<dl>${keys.map((key) => `<dt>${E[key] ? link(key) : words(key)}</dt><dd>${value(item[key])}</dd>`).join("")}</dl>`;
  }
  if (typeof item === "string" && E[item]) return link(item);
  return esc(item);
}

function row(entry) {
  const what = entry.summary || entry.text || entry.intent || entry.statement || "";
  return `<button class="item" data-go="${esc(entry.id)}"><span class="row">${kind(entry)}<span class="id">${esc(entry.id)}</span>${entry.status === "seed" ? pill("seed", "wait") : ""}</span>` +
    (what ? `<span class="d">${esc(what)}</span>` : "") +
    (entry.application ? `<span class="row">${chip(entry.application)}</span>` : "") + `</button>`;
}

function meter(label, have, of, kind, unit) {
  const share = of ? Math.round(100 * have / of) : 0;
  return `<div class="meter"><div class="label"><span>${esc(label)}</span><b>${have} of ${of}${unit ? ` ${unit}` : ""}</b></div>` +
    `<div class="track"><i class="${kind || ""}" style="width:${share}%"></i></div></div>`;
}

function bars(lines, unit) {
  // one meter per line; tap it to list what it does not count yet
  return lines.map((line) => `<details><summary>${meter(line.label, line.have, line.of, "", unit)}<span class="more">${line.missing.length ? `${line.missing.length} do not yet: list them` : "all of them do"}</span></summary>` +
    `<div class="row" style="padding-top:8px">${line.missing.map((id) => link(id)).join(" ")}</div></details>`).join("");
}
