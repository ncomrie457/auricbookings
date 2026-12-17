// Usage: node render.cjs <page.html> <out.pdf>
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [html, pdf] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(html));
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: pdf, width: '8.5in', height: '11in', printBackground: true,
                   margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  await browser.close();
})();
