// qa.cjs -- screenshots + text rects for contrast.py. Run: node notes/qa.cjs [baseUrl]
const { chromium } = require('/home/hermes/src/baselineis/baseline-frontend-v2/node_modules/playwright-core');
const fs = require('fs'), path = require('path');
const out = path.join(__dirname, 'shots');
const base = process.argv[2] || 'http://localhost:8791/index.html';
const SCENES = ['sand', 'stone', 'mud', 'water', 'snow'];
const sleep = ms => new Promise(r => setTimeout(r, ms));

(async () => {
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({ executablePath: '/home/hermes/.cache/ms-playwright/chromium-1223/chrome-linux64/chrome' });
  const items = [];
  for (const [prefix, w, h, mobile] of [['d', 1440, 900, false], ['m', 390, 800, true]]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, isMobile: mobile, hasTouch: mobile });
    const page = await ctx.newPage();
    const errs = [];
    page.on('pageerror', e => errs.push(String(e)));
    page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await page.goto(base, { waitUntil: 'networkidle' });
    await page.addStyleTag({ content: 'html{scroll-behavior:auto!important}' });
    await sleep(800);
    const offs = await page.evaluate(() => [...document.querySelectorAll('main>section')].map(s => [s.id, s.offsetTop, s.offsetHeight]));
    const cap = async (name, y, sel, hide) => {
      await page.evaluate(yy => window.scrollTo(0, yy), Math.round(y));
      await sleep(350);
      const rects = await page.evaluate(sel => [...document.querySelectorAll(sel)].map(e => {
        const r = e.getBoundingClientRect(), c = getComputedStyle(e).color.match(/[\d.]+/g).slice(0, 3).map(Number);
        return { tag: (e.className || e.tagName).toString().split(' ')[0], rect: [r.left, r.top, r.right, r.bottom], color: c };
      }), sel);
      await page.screenshot({ path: `${out}/${name}.png` });
      await page.evaluate(hide => document.querySelectorAll(hide).forEach(e => e.style.visibility = 'hidden'), hide);
      await page.screenshot({ path: `${out}/bg-${name}.png` });
      await page.evaluate(hide => document.querySelectorAll(hide).forEach(e => e.style.visibility = ''), hide);
      rects.forEach(r => items.push({ name: `${name} ${r.tag}`, shot: `bg-${name}.png`, rect: r.rect, color: r.color }));
    };
    const box = sel => page.evaluate(sel => { const e = document.querySelector(sel); if (!e) return null; const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom].map(Math.round); }, sel);
    for (const [sid, top, hh] of offs) {
      if (sid === 'top') {
        await cap(`${prefix}-hero`, 0, '.hero h1,.hero .tag,.hero .sub,.hero .eyebrow', '.hero-copy,.nav');
        console.log(prefix, 'hero copy', await box('#heroCopy'), 'veh', await box('.hero .veh'), 'sticker', await box('.sticker'), 'sun', await box('.sun'));
      } else if (SCENES.includes(sid)) {
        for (const fr of [0.12, 0.5, 0.88]) {
          await cap(`${prefix}-${sid}-${Math.round(fr * 100)}`, top + (hh - h) * fr, `#${sid} .copy h2,#${sid} .copy .body,#${sid} .copy .note,#${sid} .copy .num`, `#${sid} .copy,.nav`);
          console.log(prefix, sid, fr, 'veh', await box(`#${sid} .veh`), 'copy', await box(`#${sid} .copy`), 'status:', await page.evaluate(s => document.querySelector(`#${s} .status`).textContent, sid));
        }
      } else {
        await page.evaluate(yy => window.scrollTo(0, yy), top); await sleep(300);
        await page.screenshot({ path: `${out}/${prefix}-${sid}.png` });
        if (sid === 'rig') { await page.evaluate(yy => window.scrollTo(0, yy), top + hh - h); await sleep(300); await page.screenshot({ path: `${out}/${prefix}-rig2.png` }); }
        if (sid === 'name') console.log(prefix, 'sign', await box('.sign'), 'signTxt', await box('#signTxt'), 'h2', await box('.name h2'));
      }
    }
    console.log(prefix, 'errors:', JSON.stringify(errs), 'scrollWidth', await page.evaluate(() => document.documentElement.scrollWidth));
    await ctx.close();
  }
  fs.writeFileSync(`${out}/rects.json`, JSON.stringify(items));
  await browser.close();
})();
