// Render a few stills for checking: node build/stills.js <outdir> <w> <h> t1 t2 ...
const { chromium } = require("playwright");
const path = require("path"), fs = require("fs");
(async () => {
  const [out, w, h, ...ts] = process.argv.slice(2);
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: +w, height: +h } });
  const errs = []; page.on("pageerror", e => errs.push(String(e))); page.on("console", m => m.type() === "error" && errs.push(m.text()));
  await page.goto("file://" + path.resolve(__dirname, "..", "index.html") + `?render=1&w=${w}&h=${h}`);
  await page.waitForFunction("window.READY === true", null, { timeout: 30000 });
  for (const t of ts) {
    await page.evaluate(t => window.renderAt(t), +t);
    await page.locator("canvas").screenshot({ path: `${out}/t${String(t).padStart(5, "0")}.png` });
  }
  if (errs.length) console.log("ERRORS:", errs);
  await browser.close();
})();
