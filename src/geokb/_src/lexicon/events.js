// ----- drawing a route -----
function render() {
  readPlace();
  leftOut = new Set();
  const r = route(), main = document.getElementById("main"), shell = document.getElementById("shell");
  const tab = r.page === "book" ? r.tab : r.page === "entry" ? (BOOK_OF[E[r.id].part] || "dictionary") : "";
  document.getElementById("books").innerHTML = TABS.map(([key, label]) => `<a href="${bookHref(key)}" aria-current="${tab === key}">${label}</a>`).join("");
  shell.className = "shell" + (HOMELIKE.includes(r.page) ? " home" : r.page === "entry" ? "" : " wide");
  let html;
  if (r.page === "home") html = viewHome();
  else if (r.page === "help") html = viewHelp();
  else if (r.page === "books") html = viewBooks();
  else if (r.page === "place") html = viewPlace(r.id);
  else if (r.page === "rule") html = viewRule(r.id);
  else if (r.page === "activity") html = viewActivity(E[r.id]);
  else if (r.page === "hood") html = viewHood();
  else if (SUBS[r.tab] && !r.sub) { state.tab = r.tab; html = viewBookHome(r.tab); }
  else if (r.page === "search") html = viewSearch(r.query);
  else if (r.page === "missing") html = `<h2>No entry is called <span class="id">${esc(r.id)}</span></h2><p><a href="#/search/${encodeURIComponent(r.id)}">Search for it</a> or go <a href="#">home</a>.</p>`;
  else if (r.page === "entry") html = viewEntry(E[r.id]);
  else {
    state.tab = r.tab;
    if (SUBS[r.tab]) state.sub[r.tab] = SUBS[r.tab].some(([key]) => key === r.sub) ? r.sub : SUBS[r.tab][0][0];
    const label = (TABS.find(([key]) => key === r.tab) || ["", ""])[1];
    const subLabel = SUBS[r.tab] ? (SUBS[r.tab].find(([key]) => key === state.sub[r.tab]) || ["", ""])[1] : "";
    html = `<div class="stack" style="gap:4px"><div class="crumb">${esc(label)}</div><h1>${esc(subLabel || label)}</h1></div>` +
      (r.tab === "progress" ? viewProgress() : r.tab === "gallery" ? viewGallery() : r.tab === "dictionary" ? viewDictionary() : r.tab === "encyclopedia" ? viewEncyclopedia() : r.tab === "grammar" ? viewGrammar() : viewLiterature());
  }
  main.innerHTML = viewPlaceNote(r) + html;
  document.getElementById("at").value = AT;
  document.getElementById("findtext").innerHTML = `Search<span> ${Object.values(E).filter(here).length} entries</span>`;
  fitGlyphs(main);
  if (document.fonts) document.fonts.ready.then(() => fitGlyphs(main));
  document.getElementById("side").innerHTML = viewSide(r);
  document.getElementById("rail").innerHTML = r.page === "entry" ? viewRail(E[r.id]) : "";
  const filter = document.getElementById("filter");
  if (filter) filter.addEventListener("input", () => filterIndex(filter.value));
  const mark = document.querySelector('#idx a[aria-current="true"]'), side = document.getElementById("side");
  if (mark) side.scrollTop = mark.offsetTop - side.clientHeight / 2;
  document.title = r.page === "entry" ? `${title(E[r.id])} · Lexicon` : ["place", "rule", "activity"].includes(r.page) ? `${placeName(r.id)} · Lexicon` : "Lexicon · GeoStack knowledge base";
  document.body.classList.remove("drawer");
}
function draw() { render(); window.scrollTo(0, 0); }

window.addEventListener("resize", () => fitGlyphs(document.getElementById("main")));
window.addEventListener("hashchange", () => {
  scrolls[current] = window.scrollY;
  render();
  // render writes the place into the address, so read it after
  current = location.hash;
  window.scrollTo(0, fresh ? 0 : (scrolls[current] || 0));
  fresh = false;
  // after the browser's own scroll for an empty fragment
  if (jumpTo) { const id = jumpTo; jumpTo = ""; setTimeout(() => { const there = document.getElementById(id); if (there) there.scrollIntoView({block: "start"}); }, 0); }
});

document.addEventListener("input", (event) => {
  // the search and the filters of the Gallery redraw its cards and leave the form alone
  const key = event.target.dataset.gallery;
  if (!key) return;
  gallery[key] = event.target.value;
  document.getElementById("galleryhits").innerHTML = galleryResults();
});

document.addEventListener("click", (event) => {
  const target = event.target.closest("[data-at], [data-decision], [data-go], [data-back], [data-filter], [data-by], [data-sub], [data-rosetta], [data-syllabus], [data-guide], [data-code], [data-scroll], [data-palette], [data-jump], [data-verb-pick], [data-verb-narrow], [data-answer], [data-hit], [data-verb], [data-level], [data-copy]");
  if (!target) {
    if (event.target.id === "palette") closePalette();
    return;
  }
  if (target.dataset.at !== undefined) { choosePlace(target.dataset.at); return; }
  if (target.dataset.level) {
    gallery.level = target.dataset.level;
    const at = window.scrollY;
    render();
    window.scrollTo(0, at);
    const again = document.querySelector(`[data-level="${gallery.level}"]`);
    if (again) again.focus({preventScroll: true});
    return;
  }
  if (target.dataset.copy) {
    navigator.clipboard.writeText(document.getElementById(target.dataset.copy).textContent).then(() => { target.textContent = "Copied"; }, () => { target.textContent = "Select the text to copy it"; });
    return;
  }
  if (target.dataset.code !== undefined) {
    // a code tab: show its panel, hide the others in the same card
    const box = target.closest(".codetabs");
    box.querySelectorAll("[data-code]").forEach((button) => button.setAttribute("aria-pressed", String(button === target)));
    box.querySelectorAll("[data-panel]").forEach((panel) => { panel.hidden = panel.dataset.panel !== target.dataset.code; });
    return;
  }
  if (target.dataset.decision) {
    event.preventDefault();
    state.by["dictionary/notation"] = "decision";
    const number = target.dataset.decision;
    const show = () => { const there = document.getElementById(`decision-${number}`); if (there) there.scrollIntoView({block: "start"}); };
    if (location.hash.replace(AT_MARK, "") === "#/dictionary/notation") { render(); show(); } else { jumpTo = `decision-${number}`; fresh = true; location.hash = "/dictionary/notation"; }
    return;
  }
  if (target.dataset.scroll) { document.getElementById(target.dataset.scroll).scrollIntoView({behavior: "smooth", block: "start"}); return; }
  if (target.dataset.palette) { openPalette(); return; }
  if (target.dataset.jump) {
    event.preventDefault();
    const there = document.getElementById(target.dataset.jump);
    if (there) there.scrollIntoView({behavior: "smooth", block: "start"});
    else { jumpTo = target.dataset.jump; fresh = true; location.hash = ""; }
    return;
  }
  if (target.dataset.hit !== undefined) { const entry = palHits[Number(target.dataset.hit)]; closePalette(); go(entry.id); return; }
  if (target.dataset.verbPick !== undefined) { const f = state.finder; const same = f.core === target.dataset.verbPick; state.finder = {core: same ? "" : target.dataset.verbPick, verb: "", path: []}; render(); return; }
  if (target.dataset.verbNarrow !== undefined) { state.finder.verb = target.dataset.verbNarrow; state.finder.path = []; render(); return; }
  if (target.dataset.answer !== undefined) { const depth = Number(target.dataset.answer); state.finder.path = state.finder.path.slice(0, depth).concat(state.finder.path[depth] === target.dataset.value ? [] : [target.dataset.value]); render(); return; }
  if (target.dataset.verb) { event.preventDefault(); state.by["dictionary/methods"] = "verb"; state.filter["dictionary/methods"] = target.dataset.verb; if (location.hash === "#/dictionary/methods") draw(); else { fresh = true; location.hash = "/dictionary/methods"; } return; }
  if (target.dataset.guide) { state.filter["guide"] = target.dataset.guide; render(); return; }
  if (target.dataset.syllabus) { state.filter["syllabus"] = target.dataset.syllabus; draw(); return; }
  if (target.dataset.rosetta) { const [key, value] = target.dataset.rosetta.split(":"); state.filter[`rosetta/${key}`] = value; render(); return; }
  if (target.dataset.sub) { fresh = true; location.hash = `/${state.tab}/${target.dataset.sub}`; }
  else if (target.dataset.by) { state.by[view()] = target.dataset.by; state.filter[view()] = ""; render(); }
  else if (target.dataset.filter !== undefined) { state.filter[view()] = target.dataset.filter; render(); const first = document.querySelector("#main .grp"); if (first && target.dataset.filter) first.scrollIntoView({block: "start"}); }
  else if (target.dataset.go) { event.preventDefault(); go(target.dataset.go); }
  else history.back();
});
document.addEventListener("click", (event) => { if (event.target.closest("#idx a, .subnav a, .books a, .shelf, .brand")) fresh = true; }, true);

document.getElementById("find").addEventListener("click", openPalette);
document.addEventListener("click", (event) => {
  if (document.body.classList.contains("drawer") && !event.target.closest("#side, #menu")) {
    document.body.classList.remove("drawer");
    document.getElementById("menu").setAttribute("aria-expanded", "false");
  }
});
document.getElementById("menu").addEventListener("click", () => {
  const open = document.body.classList.toggle("drawer");
  document.getElementById("menu").setAttribute("aria-expanded", String(open));
});
document.getElementById("q").addEventListener("input", drawHits);
document.getElementById("q").addEventListener("keydown", (event) => {
  if (event.key === "ArrowDown") { event.preventDefault(); moveHit(1); }
  else if (event.key === "ArrowUp") { event.preventDefault(); moveHit(-1); }
  else if (event.key === "Enter") { event.preventDefault(); const entry = palHits[palAt]; if (entry) { closePalette(); go(entry.id); } }
});
document.getElementById("allhits").addEventListener("click", () => { fresh = true; closePalette(); });
document.addEventListener("keydown", (event) => {
  const typing = /^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName);
  if (event.key === "Escape") { closePalette(); document.body.classList.remove("drawer"); }
  else if ((event.key === "/" && !typing) || (event.key.toLowerCase() === "k" && (event.metaKey || event.ctrlKey))) { event.preventDefault(); openPalette(); }
});
document.getElementById("at").innerHTML = `<option value="">Everything</option>` + TREE.systems.map((system) => `<optgroup label="${esc(placeName(system.place))}"><option value="${system.place}">${esc(placeName(system.place))}, all of it</option>${system.applications.map((each) => `<option value="${each.place}">${esc(placeName(each.place))}</option>`).join("")}</optgroup>`).join("");
document.getElementById("at").addEventListener("change", (event) => choosePlace(event.target.value));
render();
current = location.hash;
