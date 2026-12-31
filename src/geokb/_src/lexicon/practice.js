// ---------- Practice: problems a student works on, by system and by rule ----------
const PRACTICE = DATA.practice;
// the page of the course that works some of them out
const SOLVED_AT = "https://jejjohnson.github.io/geoknowledge/course-maths#";
const cornerOf = (problem) => placeName(problem.place);
// the words of a problem, with the formulas between dollar signs
const said = (text) => text.split(/\$([^$]+)\$/).map((piece, index) => index % 2 ? inlineMath(piece) : esc(piece)).join("");

function practiceItem(problem) {
  const links = (label, ids) => (ids || []).length ? `<span class="soft">${label}</span> ${ids.map((id) => link(id)).join(" ")}` : "";
  return `<details class="group"><summary><span>${esc(problem.title)}</span><b>${esc(problem.difficulty)}</b></summary><div class="stack"><p>${said(problem.text)}</p>` +
    `${problem.sources ? `<p class="soft">After ${problem.sources.map(esc).join("; ")}.</p>` : ""}` +
    `<div class="row">${chip(cornerOf(problem))}${problem.rules.map((id) => chip(placeName(id))).join("")}${links("practises", problem.practises)}${links("leads to", problem.leads_to)}` +
    `${problem.solved_in ? `<a href="${SOLVED_AT}${esc(problem.solved_in)}" target="_blank" rel="noopener">See it worked out</a>` : ""}</div></div></details>`;
}
const practiceCard = (heading, problems) => foldable(heading, problems, (items) => items.map(practiceItem).join(""));

function viewPractice() {
  // a problem belongs to its own place alone, so nothing is read from the places above
  const problems = PRACTICE.filter((each) => !AT || isIn(AT)(each) || !leftOut.add(each.id)), rules = TREE.rules.filter((kind) => problems.some((each) => each.rules.includes(kind.id)));
  if (!problems.length) return viewLead("literature", "practice") + `<p class="soft">${esc(placeName(AT))} has no practice problems yet.</p>`;
  const corners = grouped(problems, cornerOf);
  const cell = (n) => `<td>${n || '<span class="soft">·</span>'}</td>`;
  return viewLead("literature", "practice") + `<p class="soft">${count(problems.length, "problem")}, ${problems.filter((each) => each.solved_in).length} with a worked solution. A problem that needs two rules counts under both.</p>` +
    `<div class="card" style="overflow-x:auto"><table class="grid"><thead><tr><th></th>${rules.map((kind) => `<th>${esc(placeName(kind.id))}</th>`).join("")}<th>All</th></tr></thead><tbody>` +
    corners.map(([name, items]) => `<tr><td>${esc(name)}</td>${rules.map((kind) => cell(items.filter((each) => each.rules.includes(kind.id)).length)).join("")}${cell(items.length)}</tr>`).join("") + `</tbody></table></div>` +
    corners.map(([name, items]) => practiceCard(esc(name), items)).join("");
}
