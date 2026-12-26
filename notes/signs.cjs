// signs.cjs -- click through every warning sign and check the legend fits its panel. Needs the local server on 8791.
const { chromium } = require('/home/hermes/src/baselineis/baseline-frontend-v2/node_modules/playwright-core');
(async () => {
  const browser = await chromium.launch({ executablePath: '/home/hermes/.cache/ms-playwright/chromium-1223/chrome-linux64/chrome' });
  for (const [w, h] of [[1440, 900], [900, 700], [390, 800], [340, 640]]) {
    const page = await browser.newPage({ viewport: { width: w, height: h } });
    const errs = []; page.on('pageerror', e => errs.push(String(e)));
    await page.goto('http://localhost:8791/index.html', { waitUntil: 'networkidle' });
    await page.addStyleTag({ content: 'html{scroll-behavior:auto!important}' });
    await page.evaluate(() => document.getElementById('name').scrollIntoView());
    const n = await page.evaluate(() => SIGNS_COUNT());
    let bad = 0, out = [];
    for (let i = 0; i < n; i++) {
      await new Promise(r => setTimeout(r, 400));
      const m = await page.evaluate(() => {
        const t = document.getElementById('signTxt'), b = t.getBoundingClientRect(), rg = document.createRange(); rg.selectNodeContents(t);
        const r = rg.getBoundingClientRect();
        return { txt: t.textContent, where: document.getElementById('signWhere').textContent, box: [b.width, b.height].map(Math.round), text: [r.width, r.height].map(Math.round), fit: r.width <= b.width + 1 && r.height <= b.height + 1 && t.scrollWidth <= t.clientWidth + 1, fs: t.style.getPropertyValue('--fs'), kind: document.getElementById('sign').className, lines: new Set([...rg.getClientRects()].map(c => Math.round(c.top))).size };
      });
      if (!m.fit) bad++;
      out.push(`${m.fit ? 'ok ' : 'BAD'} ${m.lines}L fs${m.fs} [${m.kind}] text ${m.text} in ${m.box} | ${m.txt} | ${m.where}`);
      if (w === 1440) await (await page.$('#sign')).screenshot({ path: __dirname + `/shots/sign-${i}.png` });
      await page.click('#nameGo');
    }
    console.log(`== ${w}x${h} bad=${bad} errs=${JSON.stringify(errs)} sw=${await page.evaluate(() => document.documentElement.scrollWidth)}`);
    if (w === 1440 || bad) console.log(out.join('\n'));
    
    await page.close();
  }
  await browser.close();
})();
