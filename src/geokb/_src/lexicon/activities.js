// ---------- Activities: what people ask of any system, a row under the map and a page for each ----------
// An activity's page is "/activities/<name>", narrowed by the chooser as a view of a book is.
const activityHref = (name) => `#/activities/${name}`;
const nameOf = (activity) => activity.id.slice("activity.".length);
const asked = (activity) => all("sentence").filter((sentence) => sentence.activity === nameOf(activity));

function activityTiles(now) {
  return `<div class="tc four">${DATA.activities.map((id) => {
    const each = E[id];
    const held = asked(each).filter(here).length;
    return tile(each === now ? "activity on" : "activity", activityHref(nameOf(each)), placeName(each.id), each.summary, held ? count(held, "question") : "no question yet");
  }).join("")}</div>`;
}
const viewActivityRow = () => `<section class="stack"><h2>Or start from what you are asking</h2><p class="soft">Four questions people bring to any system${AT ? `, here for ${esc(placeName(AT))}` : ""}.</p>${activityTiles()}</section>`;

function activityQuestions(activity) {
  const questions = narrow(asked(activity)), where = (sentence) => `<span class="soft">${esc(placeName(sentence.place))}</span>`;
  const none = `<p class="soft">No question yet.</p>`;
  if (activity.kinds) return Object.entries(activity.kinds).map(([kind, says]) => {
    // a kind nobody has asked yet is shown, since the gap is worth knowing
    const [ask, ...rest] = says.split("? "), found = questions.filter((sentence) => sentence.attribution === kind);
    return `<div class="card"><h3>${esc(ask)}?</h3><p class="soft">${esc(rest.join("? "))}</p>${found.length ? methodList(found, where) : none}</div>`;
  }).join("");
  if (!questions.length) return `<div class="card"><h3>The questions</h3>${none}</div>`;
  return grouped(questions, (sentence) => placeName(sentence.place)).map(([name, items]) => foldable(esc(name), items, methodList)).join("");
}

function viewActivity(activity) {
  const ids = new Set(asked(activity).filter(here).map((sentence) => sentence.id)), uses = (method) => (method.attested_by || []).filter((id) => ids.has(id)).length;
  const methods = all("strategy").filter((method) => here(method) && uses(method)).sort((a, b) => uses(b) - uses(a) || a.id.localeCompare(b.id));
  return activityTiles(activity) + `<h1>${esc(placeName(activity.id))}</h1><p class="lead">${esc(activity.summary)}</p><p class="soft">Like ${esc(activity.like)}</p>` +
    `<div class="hides"><b>Check first</b>${esc(activity.check_first)}</div>` + activityQuestions(activity) +
    `<div class="card"><h3>What a good answer is scored on</h3><p>${esc(activity.scored_on)}</p></div>` +
    foldable("Methods that answer these", methods, (items) => methodList(items, (method) => `<span class="soft">${count(uses(method), "question")}</span>`));
}
