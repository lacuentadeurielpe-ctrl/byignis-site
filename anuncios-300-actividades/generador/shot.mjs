import { chromium } from '/opt/node-tools/node_modules/playwright/index.mjs';
import fs from 'fs';
const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
const dir = process.argv[2];
for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.html')).sort()) {
  await p.goto('file://' + dir + '/' + f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: dir + '/' + f.replace('.html', '.png') });
}
await b.close();
