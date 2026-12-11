// Usage: node html_to_pdf.js input.html output.pdf footerHtml
const { chromium } = require('playwright');
(async () => {
  const [inp, out, footer] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + inp, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready.then(() => true));
  await page.pdf({ path: out, format: 'A4', printBackground: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: footer,
    margin: { top: '14mm', bottom: '16mm', left: '15mm', right: '15mm' } });
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
