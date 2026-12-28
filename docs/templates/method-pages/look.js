// node look.js page.html out   Look at a page as a reader does: wide and light, then a phone in dark mode.
// Every figure is pointed at or tapped, and what it says is printed; a screenshot of each goes to out_<name>_<width>.png,
// and the whole page to out_page_<width>.png. Needs Playwright. MATHJAX=path/to/tex-svg-full.js uses a local copy of MathJax.
const { chromium } = require("playwright");
(async () => {
  const [page, out] = process.argv.slice(2);
  const browser = await chromium.launch();
  for (const [width, theme, touch] of [[1100, "light", false], [375, "dark", true]]) {
    const tab = await browser.newPage({ viewport: { width, height: 900 }, colorScheme: theme, hasTouch: touch, isMobile: touch });
    tab.on("pageerror", (e) => console.log(width, "script error:", e.message));
    if (process.env.MATHJAX) await tab.route("**/*", (r) => {
      const url = r.request().url();
      if (url.startsWith("file:")) return r.continue();
      if (url.includes("mathjax")) return r.fulfill({ path: process.env.MATHJAX, contentType: "text/javascript" });
      return r.abort();
    });
    await tab.goto("file://" + require("path").resolve(page));
    await tab.waitForTimeout(4000);
    for (const figure of await tab.locator("[data-gb]").all()) {
      await figure.scrollIntoViewIfNeeded(); await tab.waitForTimeout(500);
      const name = await figure.getAttribute("data-gb"), box = await figure.locator(".stage").first().boundingBox();
      if (!box) { console.log(width, name, "was not drawn"); continue; }
      const at = [box.x + box.width * 0.6, box.y + box.height * 0.45];
      if (touch) await tab.touchscreen.tap(...at); else await tab.mouse.move(...at);
      await tab.waitForTimeout(200);
      console.log(width, name, "|", await figure.locator(".gb-where").innerText(), "|", (await figure.locator(".value").allInnerTexts()).join(" | "));
      await figure.screenshot({ path: `${out}_${name}_${width}.png` });
    }
    console.log(width, "sideways scroll:", await tab.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth), "px, maths errors:", await tab.locator("mjx-merror").count());
    await tab.evaluate(() => scrollTo(0, 0));
    await tab.screenshot({ path: `${out}_page_${width}.png`, fullPage: true });
    await tab.close();
  }
  await browser.close();
})();
