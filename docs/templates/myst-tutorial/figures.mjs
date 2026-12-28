const DATA = "@@DATA@@";
const COLOURS = `html { --paper: #ffffff; --panel: #E4ECEF; --ink: #0E1E28; --muted: #4E616C; --rule: #C6D3D9; --f1: #eb6834; --f2: #8a5cd0; --f3: #1baa7a; --f4: #2a78d6; }
html.dark { --paper: #1c1917; --panel: #12212A; --ink: #DAE5EA; --muted: #8DA1AB; --rule: #23353F; --f1: #e76624; --f2: #9887ef; --f3: #00a888; --f4: #338ced; }`;
@@VIEWER@@
let packed;
const figures = () => (packed ??= load(DATA));

function drawPlots(root) {
@@PLOTS@@
}

export default {
  async render({ model, el }) {
    if (!document.getElementById("gp-colours")) document.head.append(Object.assign(document.createElement("style"), { id: "gp-colours", textContent: COLOURS }));
    const style = el.querySelector("link");   // the plots measure themselves, so wait for their styles
    if (style && !style.sheet) await new Promise((go) => { style.onload = style.onerror = go; });
    const name = model.get("figure"), wanted = model.get("plots");
    if (name) {
      const root = make("div", el, "gb");
      root.setAttribute("role", "group"); root.setAttribute("aria-label", model.get("alt") || "");
      new IntersectionObserver((list, me) => { if (list.some((e) => e.isIntersecting)) { me.disconnect(); figures().then((all) => mount(root, all[name])); } }, { rootMargin: "900px" }).observe(root);
      return;
    }
    const key = make("div", el, "key");
    for (const [colour, words] of model.get("legend") || []) make("span", key, "", words).style.setProperty("--k", `var(--${colour})`);
    const row = make("div", el, wanted.length > 1 ? "two" : "plot");
    for (const p of wanted) {
      const box = make("div", row);
      if (p.title) make("b", box, "", p.title);
      const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
      svg.id = p.name; svg.setAttribute("role", "img"); svg.setAttribute("aria-label", p.alt); box.append(svg);
    }
    drawPlots(row);
  },
};
