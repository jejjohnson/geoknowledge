// ---------- The Gallery: figures to reuse, each one record; the pictures stay outside this page ----------
// Beside the published lexicon.html the pictures are in figures/; anywhere else, on the site.
const FIGURES_AT = "https://jejjohnson.github.io/geoknowledge/figures/";
const FIGURES = location.protocol !== "file:" && location.pathname.endsWith("/lexicon.html") ? "figures/" : FIGURES_AT;
const LEVELS = {intro: ["Intro", "for someone new to it"], working: ["Working", "for someone using the method"], deep: ["Deep", "for someone choosing or changing the method"]};
// the standard plots are described on geobench's site
const PLOTS_AT = "https://jejjohnson.github.io/geobench/standard-plots";
const plotNames = (entry) => entry.plots.map((name) => name.replace(/-/g, " "));
const GALLERY_FILTERS = {
  plot: ["Standard plot", plotNames],
  method: ["Method", (entry) => entry.methods],
  structure: ["Shape of the data", (entry) => [entry.data.structure]],
  dataset: ["Dataset", (entry) => [entry.data.dataset]],
  variable: ["What was measured", (entry) => [entry.data.variable]],
};
const gallery = {q: "", level: "intro", plot: "", method: "", structure: "", dataset: "", variable: ""};
const levelButtons = () => `<div class="filters" role="group" aria-label="Level of the caption">${Object.entries(LEVELS).map(([key, [label]]) => `<button data-level="${key}" aria-pressed="${gallery.level === key}">${label}</button>`).join("")}</div>`;

function figCard(entry, caption) {
  return `<a class="figcard" href="#${esc(entry.id)}"><img src="${FIGURES}${esc(entry.pictures[0])}.webp" alt="${esc(entry.shows)}" width="640" height="420" loading="lazy" decoding="async">` +
    `<span class="in"><b>${esc(entry.title)}</b>${caption ? `<span class="cap">${esc(caption)}</span><span class="row">${chip(entry.data.dataset)}${chip(words(entry.data.structure))}</span>` : ""}</span></a>`;
}

function galleryHits() {
  // every word of the search must be somewhere in the record: its title, captions, methods, aliases or data
  const wanted = gallery.q.toLowerCase().split(/\s+/).filter(Boolean);
  return local("figure").filter((entry) => {
    const said = [entry.title, entry.teaches, entry.shows, ...Object.values(entry.captions), ...Object.values(entry.data), entry.application || "", ...entry.plots, ...plotNames(entry),
      ...entry.methods.flatMap((id) => [id, id.replace(/_/g, " "), ...(E[id].aliases || [])])].join(" ").toLowerCase().replace(/_/g, " ");
    return wanted.every((word) => said.includes(word.replace(/_/g, " "))) && Object.entries(GALLERY_FILTERS).every(([key, [, of]]) => !gallery[key] || of(entry).includes(gallery[key]));
  });
}
function galleryResults() {
  const hits = galleryHits(), total = local("figure").length;
  return `<p class="soft" role="status">${hits.length} of ${total} figures</p>` +
    (hits.length ? `<div class="gal">${hits.map((entry) => figCard(entry, entry.captions[gallery.level])).join("")}</div>` : `<p class="empty">No figure matches. Clear a filter or try fewer words.</p>`);
}
function viewGallery() {
  const pick = ([key, [label, of]]) => {
    const names = [...new Set(local("figure").flatMap(of))].sort();
    // a choice that the place no longer offers would filter unseen
    if (!names.includes(gallery[key])) gallery[key] = "";
    return `<label>${label}<select data-gallery="${key}"><option value="">Any</option>${names.map((name) => `<option value="${esc(name)}"${gallery[key] === name ? " selected" : ""}>${words(name)}</option>`).join("")}</select></label>`;
  };
  return `<p class="lead">Figures to reuse in any course, tutorial or guide. Each has one record: the idea it teaches, a caption for every level, and the data and code it came from.</p>` +
    `<div class="galfind"><label class="wide">Search<input type="search" data-gallery="q" value="${esc(gallery.q)}" placeholder="clouds, extremes, Kalman…" autocomplete="off"></label>${Object.entries(GALLERY_FILTERS).map(pick).join("")}</div>` +
    `<div class="row"><span class="soft">Captions for the level</span>${levelButtons()}</div><div class="stack" id="galleryhits">${galleryResults()}</div>`;
}

function viewFigure(entry) {
  const name = entry.pictures[0], at = (file) => `${FIGURES}${esc(file)}`;
  const base = `https://github.com/${entry.source.repo}/blob/${entry.source.commit}/`;
  const code = `:::{iframe} ${FIGURES_AT}${name}.html\n:width: 100%\n:placeholder: ${FIGURES_AT}${name}.png\n${entry.captions[gallery.level]}\n:::`;
  let html = `<div class="figfull"><a href="${at(name)}.html" target="_blank" rel="noopener"><img src="${at(name)}.png" alt="${esc(entry.shows)}"></a></div>` +
    `<div class="row"><a class="act" href="${at(name)}.html" target="_blank" rel="noopener">Open the interactive figure</a><a class="act plain" href="${at(name)}.png" target="_blank" rel="noopener">Open the image</a></div>`;
  if (entry.pictures.length > 1) html += `<div class="card"><h3>Simpler versions</h3>${entry.variants.map((item, index) => `<p><a href="${at(entry.pictures[index + 1])}.html" target="_blank" rel="noopener">${words(item.name)}</a>: ${esc(item.shows)}</p>`).join("")}</div>`;
  html += `<div class="card"><h3>What to say about it</h3>${Object.entries(LEVELS).map(([key, [label, who]]) => `<div class="stack" style="gap:2px"><b>${label} <span class="soft" style="font-weight:400">${who}</span></b><p>${esc(entry.captions[key])}</p></div>`).join("")}</div>`;
  html += `<div class="card"><h3>What it shows</h3><dl><dt>methods</dt><dd>${entry.methods.map((id) => link(id)).join(", ")}</dd>${(entry.about || []).length ? `<dt>problem</dt><dd>${entry.about.map((id) => link(id)).join(", ")}</dd>` : ""}` +
    `<dt>dataset</dt><dd>${esc(entry.data.dataset)}</dd><dt>measured</dt><dd>${esc(entry.data.variable)}</dd><dt>shape</dt><dd>${words(entry.data.structure)}</dd><dt><a href="${PLOTS_AT}" target="_blank" rel="noopener">standard plots</a></dt><dd>${entry.plots.length ? entry.plots.map((name, index) => `${esc(plotNames(entry)[index])}: ${esc(entry.answers[name])}`).join("<br>") : "none of them fits"}</dd></dl></div>`;
  html += `<div class="card"><h3>Used in</h3>${entry.shown_in.length ? entry.shown_in.map((page) => `<p><a href="${REPO}docs/${esc(page)}" target="_blank" rel="noopener">${esc(page)}</a></p>`).join("") : `<p class="soft">No page uses it yet.</p>`}</div>`;
  html += `<div class="card"><h3>Put it on a page</h3><p class="soft">For a MyST page, with the caption of the level you choose. The page then shows up under “Used in”.</p>${levelButtons()}<pre id="figcode">${esc(code)}</pre><div class="row"><button class="act plain" type="button" data-copy="figcode">Copy</button></div></div>`;
  html += `<div class="card"><h3>Where it comes from</h3><p>Drawn by <a class="id" href="${esc(base + entry.source.script)}" target="_blank" rel="noopener">${esc(entry.source.script)}</a> in ${esc(entry.source.repo)}${(entry.source.fits || []).length ? `, from the saved fit${entry.source.fits.length > 1 ? "s" : ""}, so nothing has to be fitted again:` : ", from the observations alone."}</p>${(entry.source.fits || []).map((fit) => `<span class="id soft">${esc(fit)}</span>`).join("")}</div>`;
  return html;
}

function viewFiguresOf(entry) {
  // on a method's or a problem's page: the figures whose record names it
  const found = all("figure").filter((figure) => figure.points_at.includes(entry.id));
  if (!found.length) return "";
  return `<div class="card"><h3>Figures of this ${entry.part === "strategy" ? "method" : "problem"}</h3><div class="figrow">${found.map((figure) => figCard(figure)).join("")}</div></div>`;
}
