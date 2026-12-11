import { chromium } from '/opt/node-tools/node_modules/playwright/index.mjs';
const [,, html, pdf] = process.argv;
const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
const p = await b.newPage();
await p.goto('file://' + html, { waitUntil: 'load', timeout: 0 });
await p.evaluate(() => document.fonts.ready);
await p.pdf({ path: pdf, printBackground: true, preferCSSPageSize: true, timeout: 0 });
await b.close();
