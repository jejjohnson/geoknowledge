// Typeset TeX expressions as SVG with MathJax, for the figure scripts' svg_tex.py.
// Reads {"macros": {...}, "exprs": [...]} on stdin and writes a JSON list of SVG strings,
// one per expression, in the same order. Glyphs are paths (fontCache "none"), so each
// SVG stands alone and needs no font.
import { createRequire } from "node:module";
import { readFileSync } from "node:fs";

const require = createRequire(process.env.MATHJAX_PREFIX + "/node_modules/");
const { mathjax } = require("mathjax-full/js/mathjax.js");
const { TeX } = require("mathjax-full/js/input/tex.js");
const { SVG } = require("mathjax-full/js/output/svg.js");
const { liteAdaptor } = require("mathjax-full/js/adaptors/liteAdaptor.js");
const { RegisterHTMLHandler } = require("mathjax-full/js/handlers/html.js");
const { AllPackages } = require("mathjax-full/js/input/tex/AllPackages.js");

const request = JSON.parse(readFileSync(0, "utf8"));
const adaptor = liteAdaptor();
RegisterHTMLHandler(adaptor);
const tex = new TeX({ packages: AllPackages, macros: request.macros });
const svg = new SVG({ fontCache: "none" });
const doc = mathjax.document("", { InputJax: tex, OutputJax: svg });

const out = request.exprs.map((expr) => {
  const node = doc.convert(expr, { display: false });
  return adaptor.innerHTML(node);
});
process.stdout.write(JSON.stringify(out));
