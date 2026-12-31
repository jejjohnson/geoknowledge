// ---------- The shell: routes, the index, the rail, the home page and the search palette ----------
// A route is the page's address after #: nothing is the home page, "/<book>/<view>" a view of a book,
// "/systems/<place>" a system or an application, "/rules/<name>" a kind of rule,
// "/activities/<name>" what people ask of any system,
// "/search/<words>" the search results, and anything else an entry's id.
// Any address but an entry's can end in "?in=<place>", the system or application the reader is in.
const AT_MARK = /\?in=([\w/]*)$/;
const BOOK_OF = {strategy: "dictionary", sentence: "literature", clause: "literature", symbol: "dictionary", figure: "gallery"};
const title = (entry) => entry.part === "figure" ? entry.title : entry.part === "symbol" ? entry.name.charAt(0).toUpperCase() + entry.name.slice(1) : entry.part === "implementation" || entry.part === "dim" ? entry.id : (entry.id.charAt(0).toUpperCase() + entry.id.slice(1)).replace(/[_]/g, " ").replace(/\./g, " · ");
const summaryOf = (entry) => entry.summary || entry.text || entry.intent || entry.statement || "";
const kind = (entry) => `<span class="kind ${esc(entry.part)}">${esc(entry.part === "strategy" ? "method" : entry.part)}</span>`;
const scrolls = {};
let current = "", fresh = false, jumpTo = "";

// The pages with no index beside them.
const HOMELIKE = ["home", "help", "books", "hood", "place", "rule", "activity"];
function placeAddress() {
  // the address of this page from where the reader is; an entry, a system and a rule open the same for everyone, so they carry no place
  const bare = location.hash.replace(/\?in=.*$/, "") || "#";
  return AT && !["entry", "place", "rule", "missing"].includes(route().page) ? `${bare}?in=${AT}` : bare;
}
function readPlace() {
  // an address that names no place leaves the choice as it was
  const found = AT_MARK.exec(location.hash);
  if (found) AT = TREE.reads[found[1]] ? found[1] : "";
  if (placeAddress() !== (location.hash || "#")) history.replaceState(null, "", placeAddress());
}
function choosePlace(place) {
  const scroll = window.scrollY;
  AT = place;
  history.replaceState(null, "", placeAddress());
  render();
  current = location.hash;
  window.scrollTo(0, scroll);
}
// The books that tell of the whole knowledge base, whatever is chosen.
const WHOLE = ["grammar", "progress"];
function viewPlaceNote(r) {
  // what the choice leaves out of this page, so that nothing goes missing unseen
  if (!AT || ["home", "books", "help", "place", "rule", "missing"].includes(r.page)) return "";
  const at = `You are in <b>${esc(placeName(AT))}</b>`;
  if (r.page === "entry") return here(E[r.id]) ? "" : `<p class="placenote">${at}, and this entry belongs to <b>${esc(placeName(E[r.id].place))}</b>. ${everything()}</p>`;
  if (r.page === "hood" || WHOLE.includes(r.tab)) return `<p class="placenote">${at}. This page covers the whole knowledge base, so nothing is left out.</p>`;
  const count = leftOut.size === 1 ? "1 entry from elsewhere is" : `${leftOut.size} entries from elsewhere are`;
  return `<p class="placenote">${at}. ${leftOut.size ? `${count} left out.` : "Nothing is left out of this page."} ${everything()}</p>`;
}
function route() {
  const hash = decodeURIComponent(location.hash.slice(1)).replace(AT_MARK, "");
  if (!hash) return {page: "home"};
  if (hash.startsWith("/search/")) return {page: "search", query: hash.slice(8)};
  if (hash === "/help") return {page: "help"};
  if (hash.startsWith("/systems/") && TREE.reads[hash.slice(9)]) return {page: "place", id: hash.slice(9)};
  if (hash.startsWith("/rules/") && TREE.rules.some((kind) => kind.id === "rule." + hash.slice(7))) return {page: "rule", id: "rule." + hash.slice(7)};
  if (hash.startsWith("/activities/") && E["activity." + hash.slice(12)]) return {page: "activity", id: "activity." + hash.slice(12)};
  if (hash === "/books") return {page: "books"};
  if (hash === "/hood") return {page: "hood"};
  if (hash.startsWith("/")) {
    const [tab, sub] = hash.slice(1).split("/");
    if (TABS.some(([key]) => key === tab)) return {page: "book", tab, sub};
  }
  if (E[hash]) return {page: E[hash].part === "activity" ? "activity" : "entry", id: hash};
  return {page: "missing", id: hash};
}
const bookHref = (tab, sub) => `#/${tab}${sub ? `/${sub}` : ""}`;
function go(id) { fresh = true; location.hash = encodeURIComponent(id).replace(/%2F/g, "/"); }

function viewEntryHead(entry) {
  const book = BOOK_OF[entry.part] || "dictionary";
  const label = (TABS.find(([key]) => key === book) || ["", ""])[1];
  const verb = entry.part === "symbol" ? ` › <a href="${bookHref("dictionary", "notation")}">Notation</a> › ${esc(((DATA.notation.topics[entry.topic] || [entry.topic])[0]))}` : entry.core_verb ? ` › <a href="${bookHref("dictionary", "methods")}" data-verb="${esc(entry.core_verb)}">${words(entry.core_verb)}</a>${entry.verb && entry.verb !== entry.core_verb ? ` › ${link(entry.verb, words(entry.verb))}` : ""}` : entry.application ? ` › ${esc(words(entry.application))}` : ` › ${esc(entry.part)}`;
  const aliases = (entry.aliases || []).length ? ` · also called ${entry.aliases.map(esc).join(", ")}` : "";
  let tags = kind(entry) + chip(entry.layer, entry.layer);
  if (entry.links && entry.links.length) tags += entry.links.some((item) => STATUS[item.status] && STATUS[item.status][0] === "good") ? pill(`linked · ${[...new Set(entry.links.map((item) => item.library).filter(Boolean))].join(", ") || "stack"}`, "good") : pill("not in the stack", "miss");
  if ((entry.attested_by || []).length) tags += chip(`${entry.attested_by.length} sentence${entry.attested_by.length === 1 ? "" : "s"}`);
  if (entry.status === "seed") tags += pill("seed", "wait");
  return `<div class="stack" style="gap:6px"><div class="crumb"><a href="${bookHref(book)}">${esc(label)}</a>${verb}</div>` +
    `<h1>${esc(title(entry))}</h1><div class="idline">${esc(entry.id)}${aliases}</div><div class="row">${tags}</div></div>` +
    (summaryOf(entry) && entry.part !== "sentence" ? `<p class="lead">${esc(summaryOf(entry))}</p>` : "") +
    (entry.hides ? `<div class="hides"><b>What the name hides</b>${esc(entry.hides)}</div>` : "") +
    (entry.part === "strategy" ? viewWhereUsed(entry) : "");
}

// ----- the index on the left -----
function indexFor(r) {
  // which list the index holds: the book's own, or the one the open entry belongs to
  const entry = r.page === "entry" ? E[r.id] : null;
  if (entry && entry.part === "sentence") return "sentences";
  if ((entry && entry.part === "figure") || (r.page === "book" && r.tab === "gallery")) return "figures";
  if (entry && WORDS.includes(entry.part)) return "words";
  if ((entry && entry.part === "symbol") || (r.page === "book" && r.tab === "dictionary" && r.sub === "notation")) return "symbols";
  if (r.page === "book" && r.tab === "literature") return "sentences";
  if (r.page === "book" && r.tab === "dictionary" && (r.sub === "words")) return "words";
  if (r.page === "book" && r.tab === "grammar") return "words";
  return "methods";
}
function indexGroups(which) {
  if (which === "figures") return grouped(local("figure"), (entry) => entry.data.structure);
  if (which === "sentences") return grouped(local("sentence"), (entry) => entry.application || "general");
  if (which === "symbols") return symbolTopics().map(([topic, items]) => [DATA.notation.topics[topic][0], items]);
  if (which === "words") return grouped(narrow(Object.values(E).filter((entry) => WORDS.includes(entry.part))), (entry) => entry.part);
  return grouped(local("strategy"), (entry) => entry.core_verb);
}
function viewSide(r) {
  const tab = r.page === "book" ? r.tab : r.page === "entry" ? (BOOK_OF[E[r.id].part] || "dictionary") : "";
  // the menu opens this drawer at every width: the books first, then this book's views, then the index
  let html = `<div class="drawerbooks"><div class="navhead">Books</div><div class="subnav"><a href="#" aria-current="${r.page === "home"}">Home</a><a href="#/books" aria-current="${r.page === "books"}">The four books</a>` +
    TABS.map(([key, label]) => `<a href="${bookHref(key)}" aria-current="${tab === key}">${esc(label)}</a>`).join("") + `<a href="#/hood" aria-current="${r.page === "hood"}">Under the hood</a><a href="#/help" aria-current="${r.page === "help"}">Help</a></div></div>`;
  if (HOMELIKE.includes(r.page)) return html;
  if (tab && SUBS[tab]) {
    const chosen = r.page === "book" ? (r.sub || "") : null;
    html += `<div class="navhead">${esc((TABS.find(([key]) => key === tab) || ["", ""])[1])}${BOOK_SAYS[tab] ? ` · ${esc(BOOK_SAYS[tab][0])}` : ""}</div><div class="subnav"><a href="${bookHref(tab)}" aria-current="${chosen === ""}">Overview</a>` +
      SUBS[tab].map(([key, label]) => `<a href="${bookHref(tab, key)}" aria-current="${chosen === key}">${esc(label)}</a>`).join("") + `</div>`;
  }
  const which = indexFor(r), open = r.page === "entry" ? E[r.id] : null;
  const groupOf = (entry) => which === "figures" ? entry.data.structure : which === "symbols" ? (DATA.notation.topics[entry.topic] || [entry.topic])[0] : which === "sentences" ? (entry.application || "general") : which === "words" ? entry.part : entry.core_verb;
  const heading = {methods: "Methods by verb", words: "Words by part", sentences: "Sentences by application", symbols: "Symbols by topic", figures: "Figures by shape of the data"}[which];
  html += `<div class="navhead">${heading}</div><input id="filter" type="search" placeholder="Filter the index" aria-label="Filter the index"><div class="idx" id="idx">` +
    indexGroups(which).map(([name, items]) => {
      const isOpen = open && groupOf(open) === name;
      return `<details data-name="${esc(name)}"${isOpen ? " open" : ""}><summary><span>${words(name)}</span><b>${items.length}</b></summary>` +
        items.map((entry) => `<a href="#${esc(entry.id)}" title="${esc(entry.id)}" data-id="${esc(entry.id)}" aria-current="${open && open.id === entry.id}">${esc(which === "symbols" ? `${entry.unicode || ""}  ${entry.name}` : which === "figures" ? entry.title : entry.id)}</a>`).join("") + `</details>`;
    }).join("") + `</div>`;
  return html;
}
function filterIndex(text) {
  const needle = text.trim().toLowerCase();
  document.querySelectorAll("#idx details").forEach((group) => {
    let shown = 0;
    group.querySelectorAll("a").forEach((a) => { const hit = !needle || (a.dataset.id + " " + a.textContent).toLowerCase().includes(needle); a.hidden = !hit; shown += hit; });
    group.hidden = !shown;
    if (needle) group.open = shown > 0;
  });
}

// ----- the rail on the right -----
function miniGraph(entry) {
  // the entry and what it points at and what points at it, one step out, at most twelve
  const ids = [...new Set([...(entry.points_at || []), ...(entry.pointed_at_by || [])])].filter((id) => E[id] && id !== entry.id).slice(0, 12);
  if (!ids.length) return "";
  const colour = (part) => part === "strategy" ? "var(--k-method)" : part === "verb" ? "var(--k-verb)" : part === "sentence" || part === "clause" ? "var(--k-sentence)" : part === "implementation" || part === "notation" ? "var(--k-code)" : "var(--k-word)";
  const W = 240, H = 150, cx = W / 2, cy = H / 2, R = 60;
  let edges = "", nodes = "";
  ids.forEach((id, index) => {
    const angle = -Math.PI / 2 + 2 * Math.PI * index / ids.length;
    const x = cx + R * Math.cos(angle), y = cy + R * Math.sin(angle) * 0.8;
    const label = id.length > 16 ? id.slice(0, 15) + "…" : id;
    const anchor = Math.cos(angle) > 0.3 ? "start" : Math.cos(angle) < -0.3 ? "end" : "middle";
    const dx = anchor === "start" ? 8 : anchor === "end" ? -8 : 0, dy = anchor === "middle" ? (Math.sin(angle) > 0 ? 16 : -9) : 4;
    edges += `<line x1="${cx}" y1="${cy}" x2="${x.toFixed(1)}" y2="${y.toFixed(1)}" stroke="var(--line)" stroke-width="1.5"/>`;
    nodes += `<g data-go="${esc(id)}"><title>${esc(id)}</title><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="5.5" fill="${colour(E[id].part)}"/><text x="${(x + dx).toFixed(1)}" y="${(y + dy).toFixed(1)}" text-anchor="${anchor}">${esc(label)}</text></g>`;
  });
  nodes += `<circle cx="${cx}" cy="${cy}" r="11" fill="${colour(entry.part)}"/>`;
  return `<h4>Its neighbourhood</h4><svg class="graph" viewBox="-70 0 ${W + 140} ${H}" role="img" aria-label="What ${esc(entry.id)} points at and what points at it">${edges}${nodes}</svg>`;
}
function viewRail(entry) {
  let html = "";
  const heads = [...document.querySelectorAll("#main .card > h3, #main .card > .row > b")];
  heads.forEach((head, index) => { head.id = `s${index}`; });
  if (heads.length > 1) html += `<h4>On this page</h4><ol>${heads.map((head) => `<li><button data-scroll="${head.id}">${esc(head.textContent)}</button></li>`).join("")}</ol>`;
  html += miniGraph(entry);
  const near = (entry.neighbours || []).slice(0, 6);
  if (near.length) html += `<h4>Neighbours</h4>${near.map(([id, relation]) => `<span class="ln">${link(id)} <span class="soft">· ${esc(RELATION_SHORT[relation] || relation)}</span></span>`).join("")}`;
  const users = (entry.pointed_at_by || []).filter((id) => E[id]);
  if (users.length) html += `<h4>Used by · ${users.length}</h4>${users.slice(0, 10).map((id) => `<span class="ln">${link(id)}</span>`).join("")}${users.length > 10 ? `<span class="soft">and ${users.length - 10} more</span>` : ""}`;
  const symbols = (entry.links || []).flatMap((item) => item.symbols || []);
  if (symbols.length) html += `<h4>In the stack</h4>${symbols.slice(0, 8).map((s) => `<span class="ln"><a class="id" href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.name)} ↗</a></span>`).join("")}`;
  if ((entry.courses || []).length) html += `<h4>Taught in</h4><span class="soft">${entry.courses.map((c) => `${words(c.name)} ch. ${c.chapter}`).join(" · ")}</span>`;
  html += `<h4>Source</h4><span class="id soft">kb/${esc(entry.file || "")}</span>`;
  return html;
}
