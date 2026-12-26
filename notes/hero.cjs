// hero.cjs -- print hero element boxes at several viewport sizes (overlap check). Needs the local server on 8791.
const { chromium } = require('/home/hermes/src/baselineis/baseline-frontend-v2/node_modules/playwright-core');
(async () => {
  const browser = await chromium.launch({ executablePath: '/home/hermes/.cache/ms-playwright/chromium-1223/chrome-linux64/chrome' });
  for (const [w, h] of [[1440, 900], [1920, 1080], [1280, 640], [1024, 768], [390, 800], [360, 640]]) {
    const page = await browser.newPage({ viewport: { width: w, height: h } });
    await page.goto('http://localhost:8791/index.html', { waitUntil: 'networkidle' });
    await new Promise(r => setTimeout(r, 500));
    const b = await page.evaluate(() => {
      const o = {};
      for (const [k, s] of [['h1', '.hero h1'], ['tag', '.hero .tag'], ['sub', '.hero .sub'], ['sticker', '.sticker'], ['sun', '.sun'], ['veh', '.hero .veh'], ['sign', '#signTxt']]) {
        const e = document.querySelector(s); const r = e.getBoundingClientRect(); o[k] = [r.left, r.top, r.right, r.bottom].map(Math.round);
      }
      const h1 = document.querySelector('.hero h1'), rg = document.createRange(); rg.selectNodeContents(h1);
      const tr = rg.getBoundingClientRect(); o.h1text = [Math.round(tr.left), Math.round(tr.right)]; o.lines = rg.getClientRects().length;
      const st = document.getElementById('signTxt'); o.signFit = st.scrollWidth <= st.clientWidth + 1;
      o.sw = document.documentElement.scrollWidth;
      return o;
    });
    console.log(w + 'x' + h, JSON.stringify(b));
    await page.close();
  }
  await browser.close();
})();
