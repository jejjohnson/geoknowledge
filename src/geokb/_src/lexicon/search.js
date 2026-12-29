// ----- search -----
function rank(query) {
  // a name that starts with the words first, then one that holds them, then an alias, then the text
  const needle = query.trim().toLowerCase().replace(/\s+/g, "_");
  const plain = query.trim().toLowerCase();
  if (!plain) return [];
  const scored = [];
  for (const entry of Object.values(E)) {
    const id = entry.id.toLowerCase();
    let score = id === needle ? 0 : id.startsWith(needle) ? 1 : id.includes(needle) ? 2 : (entry.aliases || []).some((a) => a.toLowerCase().includes(plain)) ? 3 : (summaryOf(entry) + " " + (entry.text || "") + " " + (entry.part === "figure" ? entry.title : "")).toLowerCase().includes(plain) ? 4 : -1;
    if (score < 0) continue;
    if (entry.part === "strategy") score -= 0.5;
    scored.push([score, entry.id.length, entry]);
  }
  return narrow(scored.sort((a, b) => a[0] - b[0] || a[1] - b[1]).map(([, , entry]) => entry));
}
function viewSearch(query) {
  const hits = rank(query);
  return `<h2>${hits.length} entries match “${esc(query)}”</h2>` + (hits.length ? `<div class="items">${hits.slice(0, 200).map(row).join("")}</div>` : `<p class="empty">Nothing matches${AT ? ` in ${placeName(AT)}` : ""}. Try fewer words.</p>`);
}
let palHits = [], palAt = 0;
function openPalette() { const box = document.getElementById("palette"); box.classList.add("open"); const q = document.getElementById("q"); q.value = ""; drawHits(); q.focus(); }
function closePalette() { document.getElementById("palette").classList.remove("open"); }
function drawHits() {
  const query = document.getElementById("q").value;
  leftOut = new Set();
  palHits = rank(query).slice(0, 30); palAt = 0;
  document.getElementById("hits").innerHTML = query.trim() ? (palHits.length ? palHits.map((entry, index) => `<button class="ph" role="option" data-hit="${index}" aria-selected="${index === 0}">${kind(entry)}<span class="id">${esc(entry.id)}</span><small>${esc(summaryOf(entry))}</small></button>`).join("") : `<p class="empty">Nothing matches${AT ? ` in ${placeName(AT)}` : ""}.</p>`) : `<p class="soft" style="padding:10px">Type a name, part of one, or words from what it does.</p>`;
  const all_ = document.getElementById("allhits");
  all_.textContent = query.trim() ? "All results" + (leftOut.size ? ` · ${leftOut.size} more outside ${placeName(AT)}` : "") : "";
  all_.href = `#/search/${encodeURIComponent(query.trim())}`;
}
function moveHit(step) {
  if (!palHits.length) return;
  palAt = (palAt + step + palHits.length) % palHits.length;
  document.querySelectorAll("#hits .ph").forEach((button, index) => button.setAttribute("aria-selected", String(index === palAt)));
  document.querySelector(`#hits [data-hit="${palAt}"]`).scrollIntoView({block: "nearest"});
}
