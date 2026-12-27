// news.cjs -- layout + submit-payload check for the signup form (request is intercepted, nothing is sent). Needs server on 8791.
const { chromium } = require('/home/hermes/src/baselineis/baseline-frontend-v2/node_modules/playwright-core');
(async () => {
  const browser = await chromium.launch({ executablePath: '/home/hermes/.cache/ms-playwright/chromium-1223/chrome-linux64/chrome' });
  for (const [w, h] of [[1440, 900], [390, 800], [340, 640]]) {
    const page = await browser.newPage({ viewport: { width: w, height: h } });
    const errs = []; page.on('pageerror', e => errs.push(String(e)));
    let sent = null;
    await page.route('https://sendy.baseline.is/**', r => { sent = r.request().method() + ' ' + r.request().url() + ' ' + r.request().postData(); r.fulfill({ status: 200, body: 'intercepted' }); });
    await page.goto('http://localhost:8791/index.html', { waitUntil: 'networkidle' });
    await page.addStyleTag({ content: 'html{scroll-behavior:auto!important}' });
    await page.evaluate(() => document.getElementById('news').scrollIntoView());
    const b = await page.evaluate(() => { const o = {}; for (const [k, s] of [['sec', '#news'], ['h2', '.news h2'], ['form', '.news form'], ['email', '#nl-email'], ['btn', '.news .btn'], ['navbtn', '.nav .btn'], ['brand', '.nav .brand']]) { const r = document.querySelector(s).getBoundingClientRect(); o[k] = [r.left, r.top, r.right, r.bottom].map(Math.round); } o.sw = document.documentElement.scrollWidth; o.nameSection = document.getElementById('name').tagName; o.hp = getComputedStyle(document.getElementById('hp').parentNode).display; return o; });
    await page.click('.news .btn'); await page.waitForTimeout(300);
    const blockedEmpty = sent === null;
    await page.fill('#nl-name', 'Test Driver'); await page.fill('#nl-email', 'test@example.com');
    await page.click('.news .btn'); await page.waitForTimeout(800);
    console.log(w + 'x' + h, JSON.stringify(b), 'emptyBlocked', blockedEmpty, 'errs', JSON.stringify(errs), '\n   sent:', sent);
    if (w !== 340) await page.goBack().catch(() => {}), await page.evaluate(() => document.getElementById('news').scrollIntoView()).catch(() => {}), await page.screenshot({ path: __dirname + `/shots/news-${w}.png` }).catch(() => {});
    await page.close();
  }
  await browser.close();
})();
