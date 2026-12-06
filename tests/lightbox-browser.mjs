// Headless check that the shared lightbox opens and closes on topic pages.
const _pw = await import(process.env.PLAYWRIGHT_MODULE || 'playwright');
const chromium = _pw.chromium || (_pw.default && _pw.default.chromium);
import assert from 'node:assert/strict';

const browser = await chromium.launch({channel: 'chrome', headless: true});
const page = await browser.newPage({viewport: {width: 1280, height: 900}});
const errors = [];
page.on('pageerror', e => errors.push(e.message));
const base = (process.argv[2] || 'http://localhost:8769').replace(/\/$/, '');

async function isOpen() {
  return page.evaluate(() => {
    const d = document.getElementById('lightbox');
    return !!(d && d.open);
  });
}

async function visitAndOpen(path, imgNth = 0) {
  await page.goto(base + path, {waitUntil: 'domcontentloaded'});
  const imgs = page.locator('main img.js-lightbox');
  const n = await imgs.count();
  assert.ok(n > 0, `expected lightboxable images on ${path}`);
  const img = imgs.nth(Math.min(imgNth, n - 1));
  await img.scrollIntoViewIfNeeded();
  await img.click();
  await page.waitForFunction(() => {
    const d = document.getElementById('lightbox');
    return d && d.open;
  });
  assert.equal(await isOpen(), true);
  const visible = await page.locator('#lightbox .lightbox-image').isVisible();
  assert.equal(visible, true, 'enlarged image should be visible');
  return n;
}

// Topic 146: paintings and figures, plus close via button, Esc, and backdrop.
const n146 = await visitAndOpen('/topics/146-socrates-courage-trial-and-death/', 0);
assert.ok(n146 >= 4, `topic 146 should have several figures, got ${n146}`);
await page.locator('#lightbox .lightbox-close').click();
assert.equal(await isOpen(), false, 'close button should close the lightbox');

await page.locator('main img.js-lightbox').nth(2).scrollIntoViewIfNeeded();
await page.locator('main img.js-lightbox').nth(2).click();
assert.equal(await isOpen(), true);
await page.keyboard.press('Escape');
assert.equal(await isOpen(), false, 'Escape should close the lightbox');

// Arrow keys move between images on the same page.
await page.locator('main img.js-lightbox').nth(0).click();
const firstSrc = await page.locator('#lightbox .lightbox-image').getAttribute('src');
await page.keyboard.press('ArrowRight');
const secondSrc = await page.locator('#lightbox .lightbox-image').getAttribute('src');
assert.notEqual(secondSrc, firstSrc, 'ArrowRight should show a different image');
await page.keyboard.press('ArrowLeft');
const backSrc = await page.locator('#lightbox .lightbox-image').getAttribute('src');
assert.equal(backSrc, firstSrc, 'ArrowLeft should return to the first image');
const live = await page.locator('#lightbox .lightbox-live').innerText();
assert.match(live, /1 of /);

// Click the darkened stage/dialog background to close.
await page.locator('#lightbox').click({position: {x: 8, y: 40}});
assert.equal(await isOpen(), false, 'clicking the backdrop should close the lightbox');

// Linked images that point elsewhere must not become lightbox triggers.
const foreign = await page.evaluate(() => {
  return [...document.querySelectorAll('main a[href] img')].filter(img => {
    if (!img.classList.contains('js-lightbox')) return false;
    try {
      const h = new URL(img.closest('a').href);
      const s = new URL(img.currentSrc || img.src);
      return h.pathname !== s.pathname;
    } catch (e) { return true; }
  }).length;
});
assert.equal(foreign, 0, 'images linking elsewhere should not be lightbox triggers');

// An older topic: Galileo (46) has several figures.
const n46 = await visitAndOpen('/topics/46-galileo/', 0);
assert.ok(n46 >= 2, `older topic 46 should have images, got ${n46}`);
await page.keyboard.press('Escape');
assert.equal(await isOpen(), false);

// Keyboard activation (Enter) on a focused image.
await page.goto(base + '/topics/144-the-moon-illusion-and-the-orange-moon/', {waitUntil: 'domcontentloaded'});
await page.locator('main img.js-lightbox').first().focus();
await page.keyboard.press('Enter');
assert.equal(await isOpen(), true, 'Enter on a focused image should open the lightbox');
await page.keyboard.press('Escape');

// Mobile viewport: open, swipe-equivalent via buttons, close.
await page.setViewportSize({width: 390, height: 844});
await visitAndOpen('/topics/146-socrates-courage-trial-and-death/', 1);
assert.equal(await page.locator('#lightbox .lightbox-close').isVisible(), true);
await page.locator('#lightbox .lightbox-next').click();
assert.equal(await isOpen(), true);
await page.locator('#lightbox .lightbox-close').click();
assert.equal(await isOpen(), false);

assert.deepEqual(errors, []);
console.log(`PASS: lightbox opens and closes on topic 146 (${n146} images), topic 46 (${n46} images), and topic 144; Esc, button, backdrop, arrows, Enter, and a 390px viewport all work.`);
await browser.close();
