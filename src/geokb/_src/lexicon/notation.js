// ----- the notation -----
const NOTATION_GROUPS = {topic: ["Topic"], letter: ["Letter"], papers: ["What papers write"], decision: ["Decisions"]};
const LETTERLESS = ["macro", "convention", "decoration", "relation"];
function symbolTopics() {
  // the symbols in the notation page's order, one group per topic
  const out = [];
  for (const id of DATA.notation.order) {
    const entry = E[id];
    if (!entry || !narrow([entry]).length) continue;
    if (!out.length || out[out.length - 1][0] !== entry.topic) out.push([entry.topic, []]);
    out[out.length - 1][1].push(entry);
  }
  return out;
}
function texPieces(macro) {
  // a macro's forms at its top-level commas, one line each in the symbol's box
  const out = []; let depth = 0, start = 0;
  for (let i = 0; i < macro.length; i++) {
    const c = macro[i];
    if ("{([".includes(c)) depth++;
    else if ("})]".includes(c)) depth--;
    else if (c === "," && depth === 0 && macro[i + 1] === " " && macro[i - 1] !== "\\") { out.push(macro.slice(start, i)); start = i + 2; }
  }
  out.push(macro.slice(start));
  return out.map((piece) => piece.trim()).filter(Boolean);
}
function fitLine(line) {
  // shrink a line of a symbol's box until it fits; the size it needed, 99 when it fit already
  line.style.fontSize = "";
  const room = line.clientWidth, need = line.scrollWidth;
  if (need <= room + 1) return 99;
  const size = Math.floor(parseFloat(getComputedStyle(line).fontSize) * room / need);
  line.style.fontSize = Math.max(11, size) + "px";
  return size;
}
function fitGlyphs(root) {
  // a symbol that would need less than 14px takes the card's whole width, above its text
  if (!root) return;
  root.querySelectorAll(".symcard").forEach((card) => {
    card.classList.remove("wide");
    const lines = [...card.querySelectorAll(".glyph .ln")];
    if (lines.length && Math.min(...lines.map(fitLine)) < 14) { card.classList.add("wide"); lines.forEach(fitLine); }
  });
}
function symbolTags(entry) {
  const tags = [];
  if (entry.shape) tags.push(`<span class="chip"><b>shape</b>${inlineMath(entry.shape)}</span>`);
  if (entry.domain) tags.push(`<span class="chip"><b>on</b>${inlineMath(entry.domain)}</span>`);
  if (entry.units) tags.push(`<span class="chip"><b>units</b>${esc(entry.units)}</span>`);
  if (entry.code && entry.code.name) tags.push(`<span class="chip"><b>code</b><code>${esc(entry.code.name)}${entry.code.dims ? ` (${esc(entry.code.dims.join(", "))})` : ""}</code></span>`);
  for (const number of entry.decided || []) tags.push(`<a class="chip" href="#/dictionary/notation" data-decision="${esc(number)}">decided ${esc(number)}</a>`);
  for (const number of entry.open || []) tags.push(pill(`open ${number}`, "wait"));
  return `<div class="tags">${tags.join("")}</div>`;
}
function symbolGlyph(entry) {
  return `<div class="glyph"><span class="lns">${texPieces(entry.macro).map((piece) => `<span class="ln">${inlineMath(piece)}</span>`).join("")}</span></div>`;
}
function symbolCard(entry) {
  return `<article class="symcard" id="card-${esc(entry.id)}">${symbolGlyph(entry)}<div class="body"><h3><a class="sym-name" href="#${esc(entry.id)}" data-go="${esc(entry.id)}">${esc(title(entry))}</a></h3><p>${esc(entry.meaning)}</p>${symbolTags(entry)}</div></article>`;
}
function splitClassic(text) {
  // "\\mathcal{H} (DA)" is the paper's form, then who writes it
  const found = /^(.*?)\s*\(([^()]*)\)\s*$/.exec(text);
  return found ? [found[1], found[2]] : [text, ""];
}
function viewNotation() {
  const N = DATA.notation, chosen = NOTATION_GROUPS[state.by[view()]] ? state.by[view()] : "topic";
  const pick = `<div class="filters" role="group" aria-label="Group by"><span class="soft" style="align-self:center">Group by</span>` +
    Object.entries(NOTATION_GROUPS).map(([key, [label]]) => `<button data-by="${key}" aria-pressed="${chosen === key}">${label}</button>`).join("") + `</div>`;
  let html = viewLead("dictionary", "notation") + pick;
  if (chosen === "topic") {
    html += symbolTopics().map(([topic, items]) => {
      const [name, line] = N.topics[topic] || [topic, ""];
      let body = "", group = null;
      for (const entry of items) {
        if (entry.group && entry.group !== group) {
          group = entry.group;
          const [gName, gLine] = N.groups[group] || [group, ""];
          body += `<h4>${esc(gName)}</h4><p class="soft">${esc(gLine)}</p>`;
        }
        body += symbolCard(entry);
      }
      return `<section class="grp" id="topic-${esc(topic)}"><h3>${esc(name)} <b>${items.length}</b></h3><p class="soft">${esc(line)}</p><div class="sym-list">${body}</div></section>`;
    }).join("");
  } else if (chosen === "letter") {
    const byLetter = {};
    for (const id of N.order) {
      const entry = E[id];
      if (!entry || !narrow([entry]).length || LETTERLESS.includes(entry.object) || !entry.unicode) continue;
      const letter = [...entry.unicode.normalize("NFC")][0];
      (byLetter[letter] = byLetter[letter] || []).push(entry);
    }
    const letters = Object.keys(byLetter).sort((a, b) => a.localeCompare(b));
    html += `<p class="soft">Each letter and every symbol written with it. A letter with several symbols is told apart by its subscript or its typeface; three or more is worth a look.</p>`;
    html += letters.map((letter) => `<section class="grp"><h3>${esc(letter)} <b>${byLetter[letter].length}</b></h3><div class="sym-list">${byLetter[letter].map(symbolCard).join("")}</div></section>`).join("");
  } else if (chosen === "papers") {
    const rows = [];
    for (const id of N.order.filter((id) => narrow([E[id]]).length)) for (const text of E[id].classic || []) rows.push([text, E[id]]);
    html += `<p class="soft">What other papers write, and the house symbol it becomes here. Read a paper with this beside it.</p><table class="grid wrap"><thead><tr><th>Papers write</th><th>Who</th><th>Here</th></tr></thead><tbody>` +
      rows.map(([text, entry]) => { const [maths, who] = splitClassic(text); return `<tr><td>${inlineMath(maths)}</td><td class="soft">${esc(who)}</td><td>${inlineMath(texPieces(entry.macro)[0])} ${link(entry.id, title(entry))}</td></tr>`; }).join("") + `</tbody></table>`;
  } else {
    html += `<p class="soft">Each clash between letters, and how it was settled. The symbols each decision touched are listed with it.</p>`;
    html += N.decisions.map((row) => {
      const touched = N.order.filter((id) => (E[id].decided || []).includes(row.number));
      return `<div class="card" id="decision-${esc(row.number)}"><h3>${esc(row.number)} · ${esc(row.what)}</h3><p>${esc(row.decided)}</p><p class="soft">Follows in: ${esc(row.follows.replace(/`/g, ""))}</p>${touched.length ? `<div class="row">${touched.map((id) => link(id, title(E[id]))).join(" ")}</div>` : ""}</div>`;
    }).join("");
  }
  return html;
}
function viewSymbol(entry) {
  // a symbol's own page: its box, then every field the notation keeps for it
  const rows = [];
  const add = (label, html) => { if (html) rows.push(`<span>${esc(label)}</span><span>${html}</span>`); };
  add("LaTeX", `<code>${esc(entry.macro)}</code>`);
  add("In comments", entry.unicode ? `<code>${esc(entry.unicode)}</code>` : "");
  add("Shape", entry.shape ? inlineMath(entry.shape) : "");
  add("Known on", entry.domain ? inlineMath(entry.domain) : "");
  add("Units", entry.units ? esc(entry.units) : "");
  add("Code", entry.code && entry.code.name ? `<code>${esc(entry.code.name)}</code>${entry.code.dims ? ` over <code>${esc(entry.code.dims.join(", "))}</code>` : ""}` : entry.code && entry.code.dims ? `dims <code>${esc(entry.code.dims.join(", "))}</code>` : "");
  add("Papers write", (entry.classic || []).map((text) => { const [maths, who] = splitClassic(text); return `${inlineMath(maths)} <span class="soft">${esc(who)}</span>`; }).join("<br>"));
  add("Never", (entry.avoid || []).map((text) => `<code>${esc(text)}</code>`).join("<br>"));
  add("See also", (entry.see_also || []).filter((id) => E[id]).map((id) => `${inlineMath(texPieces(E[id].macro)[0])} ${link(id, title(E[id]))}`).join("<br>"));
  add("Decided", (entry.decided || []).map((number) => { const row = DATA.notation.decisions.find((d) => d.number === number); return `<b>${esc(number)}</b>${row ? ` ${esc(row.what)}: ${esc(row.decided)}` : ""}`; }).join("<br>"));
  add("Taken from", esc((entry.source || []).join("; ")));
  return `<article class="symcard">${symbolGlyph(entry)}<div class="body"><p>${esc(entry.meaning)}</p>${symbolTags(entry)}</div></article>` +
    `<div class="card"><div class="sym-rows">${rows.join("")}</div></div>`;
}
