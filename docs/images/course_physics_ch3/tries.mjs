// The three things to try on docs/courses/course_physics_ch3.md, drawn by hand:
// "bucket" (a tap and a leak), "row" (five boxes in a row), "depth" (the depth of the warm layer).
// The SEA line is written by notebooks/courses/physics_ch03_conservation.py; edit the rest here.
const SEA = {"sea":[17.11,17.327,17.351,17.411,17.064,16.481,16.216,16.326,16.617,17.338,17.964,18.365,18.772,19.275,19.724,20.018,20.468,21.023,21.176,21.16,21.141,21.165,21.202,21.106,20.821,20.545,20.276,20.041,19.934,20.041,20.62,20.939,20.953,21.148,21.378,21.497,21.697,21.996,21.992,21.328,20.897,21.154,21.702,22.005,22.628,23.04,23.801,24.057,24.285,24.477,24.279,24.171,24.238,24.275,24.512,24.731,24.758,24.63,24.507,24.606,24.594,24.446,24.441,24.649,24.785,24.879,24.821,24.54,24.362,24.592,24.832,25.137,25.571,25.986,26.53,26.645,26.765,27.261,27.5,27.687,27.804,27.765,27.895,27.932,27.959,27.889,27.284,26.803,26.599,26.54,26.434,26.505],"net":[148.7,168.3,130.4,79.3,25.7,27.0,163.6,170.9,196.9,193.7,183.2,181.9,182.7,182.1,177.4,184.2,182.0,181.9,189.5,171.8,166.5,166.9,163.6,156.6,62.6,105.7,156.5,140.1,136.5,187.0,199.8,201.2,213.7,140.1,183.4,169.0,189.3,177.2,118.1,0.5,101.7,194.1,199.2,197.5,214.9,204.0,200.5,205.3,200.9,167.9,178.2,174.1,132.5,123.0,161.3,200.6,206.2,189.2,84.3,148.4,169.4,77.2,96.1,150.7,189.1,179.4,85.5,38.3,85.9,169.6,149.8,160.0,164.8,166.6,176.4,170.8,166.3,161.4,158.3,159.7,156.9,136.4,142.5,137.5,141.3,153.6,22.7,-14.3,103.2,119.4,47.8,87.7],"sun":[275.0,288.4,246.6,195.3,152.1,173.4,270.7,266.7,293.6,295.7,301.4,307.9,311.2,305.2,302.2,297.9,299.7,300.2,305.0,307.0,306.9,313.8,299.9,295.4,222.3,229.3,255.7,307.5,312.8,293.4,301.0,311.4,300.9,191.1,250.1,252.3,303.2,308.7,247.4,309.1,318.9,319.2,318.0,300.1,309.7,305.7,317.4,312.7,312.3,316.8,314.1,273.4,222.6,231.4,272.8,304.2,300.3,305.2,303.4,319.4,316.0,309.0,288.7,282.0,312.7,307.8,260.1,305.3,311.6,314.8,315.0,312.2,310.8,307.0,305.6,306.3,310.8,308.4,306.3,307.2,306.8,302.1,304.7,299.2,296.5,302.6,291.9,296.7,296.4,289.8,293.0,295.3],"sides":[59.72,-12.45,-64.01,-90.27,-127.22,-7.26,-38.53,-2.24,17.43,65.41,81.45,11.9,-51.85,-12.17,-51.96,-131.51,-109.54,-31.91,-98.17,-97.13,-75.69,-54.35,-87.59,-144.02,-223.48,-330.23,-380.39,-324.2,-272.33,-309.9,-242.41,-307.46,-212.94,-205.02,-171.04,-79.53,-48.33,21.36,91.72,63.35,59.93,14.01,17.87,6.09,-3.64,35.56,56.92,-9.97,-48.6,-155.98,-150.76,-259.39,-225.1,-178.84,-103.22,-92.28,-57.96,-145.03,-200.63,-248.03,-272.8,-288.06,-215.92,-144.22,-176.66,-199.71,-173.32,-200.81,-267.62,-306.97,-250.99,-121.84,8.25,12.89,-33.47,-11.31,24.37,-42.8,-121.27,-126.77,-160.19,-159.54,-153.23,-120.49,-51.1,-109.53,-151.81,-206.61,-175.45,-190.53,-82.51,-202.85]};

const SVG = "http://www.w3.org/2000/svg";
const STYLE = `
:host, .try { font: 400 15px/1.5 system-ui, -apple-system, "Segoe UI", sans-serif; }
.try { border: 1px solid var(--gs-line); border-radius: 10px; padding: 14px; background: var(--gs-surface); color: inherit; }
.try svg { display: block; width: 100%; max-width: 480px; height: auto; margin: 0 auto; }
.try text { fill: currentColor; font: 500 14px system-ui, -apple-system, "Segoe UI", sans-serif; }
.try .soft { fill: var(--gs-muted); }
.say { margin: 8px 0 0; min-height: 3em; }
.say b { font-variant-numeric: tabular-nums; }
.knobs { display: grid; gap: 6px; margin-top: 8px; }
.knobs label { display: grid; grid-template-columns: minmax(0, 11em) 1fr 4.5em; gap: 10px; align-items: center; min-height: 40px; }
.knobs label.tick { grid-template-columns: 24px 1fr; }
.knobs output { text-align: right; font-variant-numeric: tabular-nums; }
input[type=range] { width: 100%; min-height: 32px; accent-color: var(--gs-physics); }
input[type=checkbox], input[type=radio] { width: 20px; height: 20px; accent-color: var(--gs-physics); margin: 0; }
.row { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; }
button { font: inherit; font-weight: 600; min-height: 44px; padding: 0 16px; border-radius: 8px; border: 1px solid var(--gs-physics); background: var(--gs-physics-band); color: inherit; cursor: pointer; }
button.plain { border-color: var(--gs-line); background: none; }
:focus-visible { outline: 3px solid var(--gs-describe); outline-offset: 2px; }
@media (max-width: 460px) { .knobs label { grid-template-columns: 1fr 4.5em; } .knobs label input[type=range] { grid-column: 1 / -1; grid-row: 2; } }
`;

function make(tag, parent, attrs = {}, words = "") {
  const node = ["svg", "g", "rect", "path", "text", "line"].includes(tag)
    ? document.createElementNS(SVG, tag) : document.createElement(tag);
  for (const [key, value] of Object.entries(attrs)) node.setAttribute(key, value);
  if (words) node.textContent = words;
  parent.append(node);
  return node;
}

/** A labelled slider that calls `draw` when it moves. */
function slider(box, words, unit, low, high, step, value, draw) {
  const label = make("label", box);
  make("span", label, {}, words);
  const input = make("input", label, { type: "range", min: low, max: high, step, value });
  const shown = make("output", label);
  const read = () => { shown.textContent = `${input.value} ${unit}`; };
  input.addEventListener("input", () => { read(); draw(); });
  read();
  return input;
}

function tick(box, words, draw, type = "checkbox", name = "") {
  const label = make("label", box, { class: "tick" });
  const input = make("input", label, { type, name });
  make("span", label, {}, words);
  input.addEventListener("change", draw);
  return input;
}

/** Axes for a small plot; returns the two scales. */
function axes(svg, wide, tall, xs, ys, xticks, yticks, unit) {
  const left = 40, right = wide - 10, top = 24, bottom = tall - 26;
  const x = (v) => left + (v - xs[0]) / (xs[1] - xs[0]) * (right - left);
  const y = (v) => bottom - (v - ys[0]) / (ys[1] - ys[0]) * (bottom - top);
  for (const v of yticks) {
    make("line", svg, { x1: left, x2: right, y1: y(v), y2: y(v), stroke: "var(--gs-line)" });
    make("text", svg, { x: left - 6, y: y(v) + 5, "text-anchor": "end", class: "soft" }, String(v));
  }
  for (const [v, words] of xticks) make("text", svg, { x: x(v), y: tall - 6, "text-anchor": "middle", class: "soft" }, words);
  make("text", svg, { x: left, y: 14, class: "soft" }, unit);
  return { x, y };
}

const curve = (xs, ys, at) => xs.map((v, i) => `${i ? "L" : "M"}${at.x(v).toFixed(1)} ${at.y(ys[i]).toFixed(1)}`).join("");

function bucket(root) {
  const svg = make("svg", root, { viewBox: "0 0 360 210", role: "img", "aria-label": "Litres in the bucket over ten minutes" });
  const knobs = make("div", root, { class: "knobs" });
  const draw = () => {
    svg.replaceChildren();
    const net = tap.value - leak.value, ten = 10 + 10 * net;
    const at = axes(svg, 360, 210, [0, 10], [0, 60], [[0, "0"], [5, "5 minutes"], [10, "10"]], [0, 20, 40, 60], "litres in the bucket");
    // A bucket cannot hold less than nothing.
    const minutes = Array.from({ length: 101 }, (_, i) => i / 10);
    make("path", svg, { d: curve(minutes, minutes.map((m) => Math.max(0, 10 + m * net)), at), fill: "none", stroke: "var(--gs-physics)", "stroke-width": 3 });
    const empty = net < 0 && ten < 0 ? ` It is empty after ${(10 / -net).toFixed(1)} minutes.` : "";
    say.innerHTML = `Every minute: ${tap.value} in, ${leak.value} out, so the bucket changes by <b>${net > 0 ? "+" : ""}${net}</b> litres. After ten minutes it holds <b>${Math.max(0, ten)}</b>.${empty}`;
  };
  const tap = slider(knobs, "Tap, in", "L/min", 0, 5, 1, 3, () => draw());
  const leak = slider(knobs, "Leak, out", "L/min", 0, 5, 1, 1, () => draw());
  const say = make("p", root, { class: "say", "aria-live": "polite" });
  draw();
}

function row(root) {
  const start = [16, 0, 0, 0, 0];
  let boxes = [...start], steps = 0, last = [0, 0, 0, 0];
  const svg = make("svg", root, { viewBox: "0 0 360 190", role: "img", "aria-label": "Five boxes in a row and what crossed each wall between them" });
  const knobs = make("div", root, { class: "knobs" });
  const carried = tick(knobs, "The water moves to the right, and takes half of each box along", () => again(), "radio", "how");
  const swapped = tick(knobs, "Neighbours swap water, a quarter of each box every step", () => again(), "radio", "how");
  carried.checked = true;
  const buttons = make("div", root, { class: "row" });
  const say = make("p", root, { class: "say", "aria-live": "polite" });
  const nice = (v) => (Math.abs(v) < 0.005 ? "0" : String(+v.toFixed(2)));
  const draw = () => {
    svg.replaceChildren();
    boxes.forEach((held, i) => {
      const x = 6 + i * 72, tall = held / 16 * 96;
      make("rect", svg, { x, y: 138 - tall, width: 60, height: tall, fill: "var(--gs-data)", opacity: 0.45 });
      make("rect", svg, { x, y: 42, width: 60, height: 96, fill: "none", stroke: "var(--gs-data)", "stroke-width": 1.5 });
      make("text", svg, { x: x + 30, y: 160, "text-anchor": "middle" }, nice(held));
    });
    last.forEach((moved, i) => {
      const x = 72 + i * 72;
      make("text", svg, { x, y: 14, "text-anchor": "middle", style: "fill:var(--gs-physics)" }, nice(moved));
      make("path", svg, { d: `M${x - 16} 26H${x + 12}M${x + 5} 20L${x + 13} 26L${x + 5} 32`, fill: "none", stroke: moved ? "var(--gs-physics)" : "var(--gs-line)", "stroke-width": 2.5 });
    });
    const total = boxes.reduce((a, b) => a + b, 0);
    make("text", svg, { x: 6, y: 184, class: "soft" }, `all five boxes: ${nice(total)}`);
    const done = steps === 1 ? "1 step" : `${steps} steps`;
    say.innerHTML = steps
      ? `After ${done}. The numbers on the arrows are what crossed each wall in the last step. Box 2 got ${nice(last[0])} and gave ${nice(last[1])}.`
      : "Nothing has moved yet. All of it is in the first box.";
  };
  const step = () => {
    // One number for each inner wall; the two outer walls are closed.
    last = [0, 1, 2, 3].map((i) => carried.checked ? boxes[i] / 2 : (boxes[i] - boxes[i + 1]) / 4);
    boxes = boxes.map((held, i) => held + (last[i - 1] || 0) - (last[i] || 0));
    steps += 1; draw();
  };
  const again = () => { boxes = [...start]; steps = 0; last = [0, 0, 0, 0]; draw(); };
  make("button", buttons, { type: "button" }, "One step").addEventListener("click", step);
  make("button", buttons, { type: "button", class: "plain" }, "Start again").addEventListener("click", again);
  draw();
}

/** Temperature of a box since 1 May; the same sums as `warming` in the notebook. */
export function boxTemperature(depth, floor, sides) {
  const capacity = 1025 * 3990 * depth;
  const left = floor ? 0.58 * Math.exp(-depth / 0.35) + 0.42 * Math.exp(-depth / 23) : 0;
  const rate = SEA.net.map((q, i) => (q - left * SEA.sun[i]) / capacity + (sides ? SEA.sides[i] * 1e-9 : 0));
  const out = [SEA.sea[0]];
  for (let i = 1; i < rate.length; i += 1) out.push(out[i - 1] + (rate[i] + rate[i - 1]) / 2 * 86400);
  return out;
}

export const typicalMiss = (said) => Math.sqrt(said.reduce((sum, t, i) => sum + (t - SEA.sea[i]) ** 2, 0) / said.length);

function depth(root) {
  const svg = make("svg", root, { viewBox: "0 0 360 240", role: "img", "aria-label": "Temperature of the box and of the sea from May to July 2022" });
  const knobs = make("div", root, { class: "knobs" });
  const days = SEA.sea.map((_, i) => i);
  const draw = () => {
    svg.replaceChildren();
    const said = boxTemperature(+deep.value, floor.checked, sides.checked), end = said.at(-1);
    const at = axes(svg, 360, 240, [0, 91], [15, 45], [[0, "1 May"], [31, "1 June"], [61, "1 July"]], [20, 30, 40], "°C");
    const kept = said.findIndex((t) => t > 45), shown = kept < 0 ? said : said.slice(0, kept);
    make("path", svg, { d: curve(days.slice(0, shown.length), shown, at), fill: "none", stroke: "var(--gs-describe)", "stroke-width": 3, "stroke-dasharray": "7 4" });
    make("path", svg, { d: curve(days, SEA.sea, at), fill: "none", stroke: "var(--gs-flag)", "stroke-width": 3 });
    make("text", svg, { x: 250, y: 180, style: "fill:var(--gs-describe)" }, "- -  your box");
    make("text", svg, { x: 250, y: 198, style: "fill:var(--gs-flag)" }, "—  the sea");
    say.innerHTML = `Your box ends July at <b>${end.toFixed(1)} °C</b>, the sea at <b>${SEA.sea.at(-1).toFixed(1)} °C</b>. On a typical day they are <b>${typicalMiss(said).toFixed(1)} °C</b> apart.`;
  };
  const deep = slider(knobs, "Depth of the box", "m", 5, 60, 1, 40, () => draw());
  const floor = tick(knobs, "Let light out through the floor", () => draw());
  const sides = tick(knobs, "Let the currents carry heat through the sides", () => draw());
  const say = make("p", root, { class: "say", "aria-live": "polite" });
  draw();
}

const TRIES = { bucket, row, depth };

export default {
  render({ model, el }) {
    make("style", el, {}, STYLE);
    const root = make("div", el, { class: "try", role: "group", "aria-label": model.get("alt") || "" });
    TRIES[model.get("try")](root);
  },
};
