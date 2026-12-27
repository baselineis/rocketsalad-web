// toy.cjs -- run the hill toy through every setup; report message, rut depth, particles, errors. Needs server on 8791.
const { chromium } = require('/home/hermes/src/baselineis/baseline-frontend-v2/node_modules/playwright-core');
(async () => {
  const browser = await chromium.launch({ executablePath: '/home/hermes/.cache/ms-playwright/chromium-1223/chrome-linux64/chrome' });
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; page.on('pageerror', e => errs.push(String(e)));
  await page.goto('http://localhost:8791/index.html', { waitUntil: 'networkidle' });
  await page.addStyleTag({ content: 'html{scroll-behavior:auto!important}' });
  await page.evaluate(() => document.getElementById('toySvg').scrollIntoView({ block: 'center' }));
  const set = async (range, diff, psi, tyres) => page.evaluate(([range, diff, psi, tyres]) => {
    const f = document.getElementById('toyForm');
    f.querySelector(`[name=range][value=${range}]`).checked = true; f.querySelector(`[name=diff][value=${diff}]`).checked = true;
    f.querySelector(`[name=tyres][value=${tyres}]`).checked = true; const p = f.querySelector('[name=psi]'); p.value = psi; p.dispatchEvent(new Event('input', { bubbles: true }));
  }, [range, diff, psi, tyres]);
  const snap = () => page.evaluate(() => {
    const pts = document.getElementById('toySvg').querySelectorAll('g[fill="#553a26"] circle').length;
    const g = [...document.querySelectorAll('#toySvg > g')].find(g => g.querySelector('svg'));
    const shade = document.querySelector('#toySvg path[stroke="#4a3222"]').getAttribute('d').length;
    return { msg: document.getElementById('toyMsg').textContent.slice(0, 46), tr: g.getAttribute('transform').slice(0, 44), particles: pts, rutPathLen: shade };
  });
  for (const cfg of [['high', 'open', 32, 'road'], ['low', 'open', 32, 'road'], ['low', 'locked', 32, 'road'], ['low', 'locked', 15, 'at'], ['low', 'locked', 15, 'mud']]) {
    await set(...cfg); await page.click('#toyGo');
    let maxP = 0, mid = null, xs = [];
    for (let i = 0; i < 70; i++) { await page.waitForTimeout(100); const s = await snap(); maxP = Math.max(maxP, s.particles); xs.push(parseFloat(s.tr.slice(10))); if (i === 22) { mid = s; if (cfg[3] === 'mud' || cfg[0] === 'high') await page.locator('.toy-scene').screenshot({ path: __dirname + `/shots/toy-${cfg[0]}-${cfg[3]}.png` }); } }
    let back = 0; for (let i = 1; i < xs.length; i++) if (xs[i] < xs[i - 1] - 0.3) back++;
    console.log(cfg.join('/'), '| mid', JSON.stringify(mid), '| end', JSON.stringify(await snap()), '| maxParticles', maxP, '| maxX', Math.max(...xs).toFixed(0));
  }
  console.log('errors', JSON.stringify(errs));
  await browser.close();
})();
