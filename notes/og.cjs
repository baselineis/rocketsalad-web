// og.cjs -- render src/og.png (1200x630) from the hero. Run: node notes/og.cjs
const { chromium } = require('/home/hermes/src/baselineis/baseline-frontend-v2/node_modules/playwright-core');
(async () => {
  const browser = await chromium.launch({ executablePath: '/home/hermes/.cache/ms-playwright/chromium-1223/chrome-linux64/chrome' });
  const page = await browser.newPage({ viewport: { width: 1200, height: 630 } });
  await page.goto('http://localhost:8791/index.html', { waitUntil: 'networkidle' });
  await page.addStyleTag({ content: '.nav,.scrollcue{display:none!important}' });
  await new Promise(r => setTimeout(r, 600));
  await page.screenshot({ path: __dirname + '/../src/og.png' });
  await browser.close();
})();
