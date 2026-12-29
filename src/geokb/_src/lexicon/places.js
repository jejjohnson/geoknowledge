// ---------- The map of systems and rules, a page for each, and where a method is used ----------
// A system or an application's page is "/systems/<place>", a kind of rule's "/rules/<name>".
// Systems that are agreed and have no entry yet, with what they would hold first.
const PLANNED = [["Observing", "satellites, stations"], ["Human body", "a drug, exercise"], ["Economy", "prices, a bar"], ["Kitchen", "cooking"]];
const placeHref = (place) => place.startsWith("rule.") ? `#/rules/${place.slice(5)}` : `#/systems/${place}`;
const applications = TREE.systems.flatMap((system) => system.applications);
// the rules that hold everywhere, such as computation, are declared by no application
const obeyed = (application) => [...TREE.everywhere, ...application.obeys];
const inPlace = (part, place) => all(part).filter((entry) => entry.place === place || entry.place.startsWith(place + "/"));
const count = (n, one) => `${n} ${one}${n === 1 ? "" : "s"}`;
// the applications whose worked problems use this method, each with how many
const usedAt = (method) => Object.entries((method.attested_by || []).map((id) => E[id].place).reduce((sum, place) => ({...sum, [place]: (sum[place] || 0) + 1}), {}));

function tile(kindOf, href, name, says, holds) {
  const inside = `<b>${esc(name)}</b><span>${esc(says)}</span><i>${esc(holds)}</i>`;
  return href ? `<a class="tn ${kindOf}" href="${href}">${inside}</a>` : `<span class="tn none">${inside}</span>`;
}
function ruleTile(kind) {
  const methods = inPlace("strategy", kind.id).length, principles = inPlace("principle", kind.id).length;
  const by = applications.filter((each) => obeyed(each).includes(kind.id));
  return tile("rule", placeHref(kind.id), placeName(kind.id), by.length === applications.length ? "holds everywhere" : by.map((each) => placeName(each.place)).join(", ") || "nothing obeys it yet", [methods && count(methods, "method"), principles && count(principles, "principle")].filter(Boolean).join(", ") || "no method yet");
}
function viewMap() {
  const band = (name, says, tiles) => `<div class="tband"><div class="tl"><b>${name}</b><span>${says}</span></div><div class="tc">${tiles.join("")}</div></div>`;
  const systems = TREE.systems.map((system) => tile("sys", placeHref(system.place), placeName(system.place), system.applications.map((each) => placeName(each.place)).join(", "), count(inPlace("sentence", system.place).length, "worked problem")));
  return `<section class="stack tree" id="map"><h2>Everything on one map</h2><p class="soft">The same thermometer works in the sea, under your tongue and in the oven. How it works is a <b>rule</b>. Where you put it is a <b>system</b>.</p>` +
    band("Systems", "what you are looking at", [...systems, ...PLANNED.map(([name, says]) => tile("", "", name, says, "nothing yet"))]) + `<div class="tarrow">obey ↓</div>` +
    band("Rules", "true in any system", TREE.rules.map(ruleTile)) + `<div class="tarrow">are written in ↓</div>` +
    band("Grammar", "the words themselves", [tile("gram", bookHref("grammar"), "Verbs, nouns and kinds of answer", "one language for all of it", `${G.verbs.filter((verb) => !verb.is).length} core verbs, ${count(all("question").length, "kind")} of answer`)]) + `</section>`;
}
const methodList = (methods, note = () => "") => `<div class="items">${methods.map((method) => `<button class="item" data-go="${esc(method.id)}"><b>${esc(title(method))}</b><span class="d">${esc(summaryOf(method))}</span>${note(method)}</button>`).join("")}</div>`;
const foldable = (heading, items, body) => items.length ? `<details class="card"${items.length <= 12 ? " open" : ""}><summary><h3>${heading} · ${items.length}</h3></summary>${body(items)}</details>` : "";
function viewPlace(place) {
  const [name] = place.split("/"), system = TREE.systems.find((each) => each.place === name);
  const parts = place === name ? system.applications : system.applications.filter((each) => each.place === place);
  const problems = inPlace("sentence", place), own = inPlace("strategy", place);
  const borrowed = all("strategy").filter((method) => !own.includes(method) && usedAt(method).some(([at]) => parts.some((each) => each.place === at)));
  const rules = TREE.rules.filter((kind) => parts.some((each) => obeyed(each).includes(kind.id)));
  const elsewhere = (method) => { const others = usedAt(method).filter(([at]) => at.split("/")[0] !== name).map(([at]) => placeName(at)); return others.length ? `<span class="soft">also used in ${esc(others.join(", "))}</span>` : ""; };
  let html = `<div class="stack" style="gap:6px"><div class="crumb"><a href="#">Home</a> › ${place === name ? "Systems" : `<a href="${placeHref(name)}">${esc(placeName(name))}</a>`}</div><h1>${esc(placeName(place))}</h1></div>`;
  html += `<p class="lead">${esc(place === name ? system.summary : `One part of ${placeName(name)}, with ${count(problems.length, "worked problem")}.`)}</p>`;
  html += AT === place ? `<p class="placenote">Every book, the search and the finder show what can be used here. ${everything()}</p>` : `<div class="row"><button class="narrow" data-at="${esc(place)}">Show only what can be used for ${esc(placeName(place))}</button></div>`;
  if (place === name) html += `<div class="card"><h3>Its parts</h3><div class="tc">${parts.map((each) => tile("sys", placeHref(each.place), placeName(each.place), each.obeys.map(placeName).join(", "), count(inPlace("sentence", each.place).length, "worked problem"))).join("")}</div></div>`;
  html += `<div class="card"><h3>The rules it obeys</h3><div class="tc">${rules.map(ruleTile).join("")}</div></div>`;
  html += `<div class="card"><h3>Where its methods come from</h3><div class="share">${borrowed.length ? `<i style="flex:${borrowed.length}">${borrowed.length} shared</i>` : ""}${own.length ? `<u style="flex:${own.length}">${own.length} its own</u>` : ""}</div><p class="soft">Shared methods come from the rules${place === name ? "" : ` or from ${esc(placeName(name))}`}, and are counted when a worked problem here uses them. Many methods of its own can mean that a rule is missing.</p></div>`;
  return html + foldable("Its worked problems", problems, methodList) + foldable("Its own methods", own, methodList) + foldable("Shared methods it uses", borrowed, (items) => methodList(items, elsewhere));
}
function viewRule(id) {
  const kind = TREE.rules.find((each) => each.id === id), by = applications.filter((each) => obeyed(each).includes(id));
  const principles = inPlace("principle", id), methods = inPlace("strategy", id);
  return `<div class="stack" style="gap:6px"><div class="crumb"><a href="#">Home</a> › Rules</div><h1>${esc(placeName(id))}</h1></div><p class="lead">${esc(kind.summary)}</p>` +
    `<div class="card"><h3>What obeys it</h3>${by.length ? `<div class="tc">${by.map((each) => tile("sys", placeHref(each.place), placeName(each.place), placeName(each.place.split("/")[0]), count(inPlace("sentence", each.place).length, "worked problem"))).join("")}</div>` : `<p class="soft">No system obeys it yet.</p>`}</div>` +
    foldable("Its principles", principles, methodList) + foldable("Its methods", methods, methodList) +
    (principles.length + methods.length ? "" : `<p class="soft">Nothing is filed under this rule yet. It is here because a system says that it obeys it.</p>`);
}
function viewWhereUsed(method) {
  // on a method's page: every application, with the worked problems there that use it
  const used = Object.fromEntries(usedAt(method));
  const from = method.place.startsWith("rule.") ? `It is a <a href="${placeHref(method.place)}">${esc(placeName(method.place))}</a> method, so any system that obeys that rule can use it.` : `It belongs to <a href="${placeHref(method.place)}">${esc(placeName(method.place))}</a>, and only that part of the tree can use it.`;
  return `<div class="where"><p><b>Where it is used</b> ${from}</p>${applications.filter((each) => TREE.reads[each.place].includes(method.place)).map((each) => `<a class="${used[each.place] ? "on" : ""}" href="${placeHref(each.place)}"><b>${esc(placeName(each.place))}</b><small>${used[each.place] ? count(used[each.place], "problem") : "not yet"}</small></a>`).join("")}</div>`;
}
