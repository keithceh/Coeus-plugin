#!/usr/bin/env node
/*
 * browser_check.mjs — atlas Phase 3 real-browser gate (atlas 1.5.0).
 *
 * Opens the rendered atlas in a real headless Chromium and checks that what a
 * reader sees matches atlas.json. Pattern borrowed from archify's `finalize`
 * gate (tt-a1i/archify, Apache-2.0): a typed intermediate, then a gate that
 * runs in a real browser, then one receipt. No archify code is copied.
 *
 * Usage:
 *   node skills/atlas/scripts/browser_check.mjs [Outputs-dir] [--json] [--shots <dir>]
 *
 * Exit codes:
 *   0  PASS         every check passed
 *   1  FAIL         at least one check failed (the receipt names it)
 *   2  UNAVAILABLE  no Playwright/Chromium here. This is NOT a pass: say so.
 *
 * Read-only on Outputs/. Screenshots go only to --shots, which must be
 * outside Outputs/ (the four-file rule). Every request that leaves file://
 * is blocked and counted as a failure: the atlas must open with no network.
 * Clicks use real pointer input (page.mouse), never dispatchEvent.
 */
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';

const VERSION = '1.0.0';
const args = process.argv.slice(2);
const asJson = args.includes('--json');
const shotsIdx = args.indexOf('--shots');
const shotsDir = shotsIdx >= 0 ? path.resolve(args[shotsIdx + 1] || '') : null;
const positional = args.filter((a, i) => !a.startsWith('--') && (shotsIdx < 0 || i !== shotsIdx + 1));
const outDir = path.resolve(positional[0] || 'Outputs');

const receipt = { tool: 'atlas-browser-check', version: VERSION, outputs: outDir,
  status: 'PASS', checks: [], network_blocked: [], errors: [] };

function finish(code) {
  if (asJson) process.stdout.write(JSON.stringify(receipt, null, 2) + '\n');
  else {
    for (const c of receipt.checks) process.stdout.write(`${c.ok ? 'PASS' : 'FAIL'}  ${c.id}  ${c.name}${c.ok ? '' : '  -> ' + c.detail}\n`);
    if (receipt.network_blocked.length) process.stdout.write('blocked requests: ' + receipt.network_blocked.join(', ') + '\n');
    for (const e of receipt.errors) process.stdout.write('error: ' + e + '\n');
    process.stdout.write(`\n${receipt.status}  (${receipt.checks.filter(c => c.ok).length}/${receipt.checks.length} checks)\n`);
  }
  process.exit(code);
}
function check(id, name, ok, detail) {
  receipt.checks.push({ id, name, ok: !!ok, detail: ok ? undefined : String(detail ?? '') });
  if (!ok) receipt.status = 'FAIL';
}

/* ---- locate Playwright without installing anything ---- */
async function loadPlaywright() {
  try { return await import('playwright'); } catch (e) { /* fall through */ }
  for (const base of [process.cwd(), path.dirname(new URL(import.meta.url).pathname)]) {
    try { return createRequire(path.join(base, 'noop.js'))('playwright'); } catch (e) { /* next */ }
  }
  return null;
}

/* ---- expectations derived from atlas.json, the only source of truth ---- */
const jsonPath = path.join(outDir, 'atlas.json');
const htmlPath = path.join(outDir, 'atlas.html');
const tocPath = path.join(outDir, 'atlas_toc.html');
if (!fs.existsSync(jsonPath) || !fs.existsSync(htmlPath)) {
  receipt.status = 'FAIL';
  receipt.errors.push(`need atlas.json and atlas.html in ${outDir}`);
  finish(1);
}
if (shotsDir && path.resolve(shotsDir).startsWith(outDir + path.sep)) {
  receipt.status = 'FAIL';
  receipt.errors.push('--shots must be outside Outputs/ (four-file rule)');
  finish(1);
}
const A = JSON.parse(fs.readFileSync(jsonPath, 'utf8'));
const nodes = (A.map && A.map.nodes) || [];
const edges = (A.map && A.map.edges) || [];
const declared = ((A.layout && A.layout.group_order) || ((A.map && A.map.groups) || []).map(g => g.id));
const groupOf = Object.fromEntries(nodes.map(n => [n.id, n.group]));
const gOrder = declared.slice();
nodes.forEach(n => { if (n.group && !gOrder.includes(n.group)) gOrder.push(n.group); });
const members = Object.fromEntries(gOrder.map(g => [g, nodes.filter(n => n.group === g)]));
const intra = Object.fromEntries(gOrder.map(g => [g, 0]));
const pairs = new Set();
edges.forEach(e => {
  const a = groupOf[e.from], b = groupOf[e.to];
  if (a === undefined || b === undefined) return;
  if (a === b) intra[a] += 1; else pairs.add(a + '>' + b);
});

const pw = await loadPlaywright();
if (!pw) {
  receipt.status = 'UNAVAILABLE';
  receipt.errors.push('Playwright not found. The browser gate did not run; this is not a pass. ' +
    'Static checks (Phase 3 steps 1-3) still apply. To enable: install the playwright package and a Chromium, ' +
    'or set ATLAS_CHROMIUM to a Chromium binary.');
  finish(2);
}

const launchOpts = {};
if (process.env.ATLAS_CHROMIUM) launchOpts.executablePath = process.env.ATLAS_CHROMIUM;
let browser;
try { browser = await pw.chromium.launch(launchOpts); }
catch (e) {
  receipt.status = 'UNAVAILABLE';
  receipt.errors.push('Chromium would not launch: ' + String(e.message || e).split('\n')[0] + '. This is not a pass.');
  finish(2);
}

async function openPage(file, opts = {}) {
  const ctx = await browser.newContext({ viewport: opts.viewport || { width: 1400, height: 950 },
    javaScriptEnabled: opts.js !== false, colorScheme: opts.scheme || 'light' });
  const page = await ctx.newPage();
  const errs = [];
  page.on('pageerror', e => errs.push('pageerror: ' + e.message));
  page.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  await page.route('**/*', route => {
    const u = route.request().url();
    if (u.startsWith('file:') || u.startsWith('data:') || u.startsWith('about:')) return route.continue();
    receipt.network_blocked.push(u); return route.abort();
  });
  await page.goto(pathToFileURL(file).href, { waitUntil: 'load' });
  return { ctx, page, errs };
}
async function realClick(page, locator) {
  await locator.scrollIntoViewIfNeeded();
  const b = await locator.boundingBox();
  if (!b) throw new Error('element has no box');
  await page.mouse.click(b.x + b.width / 2, b.y + Math.min(b.height / 2, 30));
}
async function shot(page, name) {
  if (!shotsDir) return;
  fs.mkdirSync(shotsDir, { recursive: true });
  await page.screenshot({ path: path.join(shotsDir, name), fullPage: false });
}
const safe = async (id, name, fn) => {
  try { const r = await fn(); check(id, name, r === true, r === true ? '' : r); }
  catch (e) { check(id, name, false, String(e.message || e).split('\n')[0]); }
};

/* ================= atlas.html ================= */
const netBefore = receipt.network_blocked.length;
const { ctx, page, errs } = await openPage(htmlPath);
await shot(page, 'atlas-overview.png');

await safe('A1', 'render error banner not showing', async () => {
  const shown = await page.$eval('#err', e => e.classList.contains('show') ? e.textContent : '');
  return shown ? shown : true;
});
await safe('A2', `Overview draws one box per group (${gOrder.length})`, async () => {
  const n = await page.locator('#v-overview g.gbox').count();
  return n === gOrder.length ? true : `drew ${n}`;
});
await safe('A3', `one labelled aggregated edge per group pair (${pairs.size})`, async () => {
  const n = await page.locator('#v-overview path.agg').count();
  const labels = await page.$$eval('#v-overview g.agglab', gs => gs.map(g => g.textContent.trim()));
  if (n !== pairs.size) return `drew ${n} aggregated edges`;
  if (labels.length !== n || labels.some(t => !t)) return 'an aggregated edge has no verb label';
  return true;
});
const firstG = gOrder.find(g => members[g].length) || gOrder[0];
await safe('A4', `real click on a group opens its members (${firstG})`, async () => {
  await realClick(page, page.locator(`#v-overview g.gbox[data-group="${firstG}"]`));
  const open = await page.$eval('#members', e => e.classList.contains('show'));
  const n = await page.locator('#memlist li').count();
  if (!open) return 'member panel did not open on a real mouse click';
  return n === members[firstG].length ? true : `listed ${n}, expected ${members[firstG].length}`;
});
await shot(page, 'atlas-members.png');
const egoNode = members[firstG][0];
if (egoNode) {
  await safe('A5', `ego view counts parents/children (${egoNode.id})`, async () => {
    await realClick(page, page.locator(`#memlist button.mrow[data-id="${egoNode.id}"]`));
    const open = await page.$eval('#ego', e => e.classList.contains('show'));
    const p = Number(await page.getAttribute('#egocount', 'data-parents'));
    const c = Number(await page.getAttribute('#egocount', 'data-children'));
    const ep = edges.filter(e => e.to === egoNode.id).length, ec = edges.filter(e => e.from === egoNode.id).length;
    if (!open) return 'ego view did not open';
    return (p === ep && c === ec) ? true : `parents ${p}/${ep}, children ${c}/${ec}`;
  });
  await shot(page, 'atlas-ego.png');
  await page.keyboard.press('Escape');
  const stillOpen = await page.$eval('#ego', e => e.classList.contains('show'));
  if (stillOpen) await realClick(page, page.locator('#egoclose'));
}
await safe('A6', 'List view carries every edge at least once', async () => {
  await realClick(page, page.locator('#viewbar button[data-view="list"]'));
  const chips = await page.$$eval('#v-list button.rchip', bs => bs.map(b => b.dataset.from + '>' + b.dataset.to));
  const have = new Set(chips);
  const missing = edges.filter(e => !have.has(e.from + '>' + e.to)).map(e => e.from + '>' + e.to);
  return missing.length ? 'missing ' + missing.join(', ') : true;
});
await safe('A7', `Grid cells sum to the edge count (${edges.length}) and diagonal = internal edges`, async () => {
  await realClick(page, page.locator('#viewbar button[data-view="grid"]'));
  const cells = await page.$$eval('#v-grid g.gcell', gs => gs.map(g => ({ r: g.dataset.row, c: g.dataset.col, v: Number(g.dataset.count) })));
  const counted = edges.filter(e => groupOf[e.from] !== undefined && groupOf[e.to] !== undefined).length;
  const sum = cells.reduce((s, c) => s + c.v, 0);
  if (sum !== counted) return `cells sum to ${sum}`;
  const bad = cells.filter(c => c.r === c.c && c.v !== intra[c.r]);
  if (cells.length !== gOrder.length * gOrder.length) return `${cells.length} cells, expected ${gOrder.length ** 2} (empty cells must be shown)`;
  return bad.length ? 'diagonal mismatch at ' + bad.map(b => b.r).join(', ') : true;
});
await shot(page, 'atlas-grid.png');
await safe('A8', 'search finds a node and opens its ego view', async () => {
  await realClick(page, page.locator('#viewbar button[data-view="overview"]'));
  const probe = nodes.find(n => (n.label || '').replace(/[^A-Za-z0-9 ]/g, '').trim().length >= 3);
  if (!probe) return true;
  await page.fill('#q', probe.label.replace(/[^A-Za-z0-9 ]/g, '').trim().slice(0, 12));
  const open = await page.$eval('#ego', e => e.classList.contains('show'));
  await page.keyboard.press('Escape');
  await realClick(page, page.locator('#clr'));
  return open ? true : `searching "${probe.label}" opened nothing`;
});
await safe('A9', 'theme toggle cycles System > Light > Dark > System', async () => {
  const seen = [];
  for (let i = 0; i < 3; i++) {
    await realClick(page, page.locator('#themebtn'));
    seen.push(await page.evaluate(() => document.documentElement.getAttribute('data-theme') || 'system'));
  }
  return JSON.stringify(seen) === JSON.stringify(['light', 'dark', 'system']) ? true : 'cycled ' + seen.join('>');
});
await safe('A10', 'no script or console errors during the run', async () => errs.length ? errs.join(' | ') : true);
await ctx.close();

await safe('A11', 'dark scheme and a 390 px phone viewport both render', async () => {
  const o = await openPage(htmlPath, { viewport: { width: 390, height: 844 }, scheme: 'dark' });
  const n = await o.page.locator('#v-overview g.gbox').count();
  const banner = await o.page.$eval('#err', e => e.classList.contains('show'));
  await shot(o.page, 'atlas-phone-dark.png');
  await o.ctx.close();
  if (o.errs.length) return o.errs.join(' | ');
  return (!banner && n === gOrder.length) ? true : `boxes ${n}, banner ${banner}`;
});
check('A12', 'atlas.html made zero network requests', receipt.network_blocked.length === netBefore,
  'tried ' + receipt.network_blocked.slice(netBefore).join(', '));

/* ================= atlas_toc.html ================= */
if (fs.existsSync(tocPath)) {
  const net0 = receipt.network_blocked.length;
  await safe('T1', 'ToC reads in full with scripting off (every node listed and on the Panorama)', async () => {
    const o = await openPage(tocPath, { js: false });
    const listed = await o.page.$$eval('li[id^="n-"]', ls => ls.map(l => l.id.slice(2)));
    const marks = await o.page.locator('a.pn-node').count();
    await o.ctx.close();
    const missing = nodes.filter(n => !listed.includes(n.id)).map(n => n.id);
    if (missing.length) return 'not listed: ' + missing.join(', ');
    return marks === nodes.length ? true : `Panorama has ${marks} node marks, expected ${nodes.length}`;
  });
  await safe('T2', 'ToC Panorama: real hover draws the node\'s relations and the node stays clickable', async () => {
    const o = await openPage(tocPath);
    const probe = nodes.find(n => edges.some(e => e.from === n.id || e.to === n.id)) || nodes[0];
    if (!probe) { await o.ctx.close(); return true; }
    const a = o.page.locator(`a.pn-node[data-node="${probe.id}"]`);
    await a.scrollIntoViewIfNeeded();
    const b = await a.boundingBox();
    const x = b.x + b.width / 2, y = b.y + b.height / 2;
    await o.page.mouse.move(x, y);
    const drawn = await o.page.locator('#pn-edges path').count();
    const want = edges.filter(e => e.from === probe.id || e.to === probe.id).length;
    const onTop = await o.page.evaluate(([px, py, id]) => {
      const el = document.elementFromPoint(px, py);
      const link = el && el.closest ? el.closest('a.pn-node') : null;
      return link ? link.getAttribute('data-node') === id : false;
    }, [x, y, probe.id]);
    await shot(o.page, 'toc-hover.png');
    await o.ctx.close();
    if (o.errs.length) return o.errs.join(' | ');
    if (drawn !== want) return `hover drew ${drawn} relation edges, expected ${want}`;
    return onTop ? true : 'a drawn edge sits over the node: a click there misses the link';
  });
  check('T3', 'atlas_toc.html made zero network requests', receipt.network_blocked.length === net0,
    'tried ' + receipt.network_blocked.slice(net0).join(', '));
} else {
  check('T0', 'atlas_toc.html exists beside atlas.html', false, 'missing');
}

await browser.close();
finish(receipt.status === 'PASS' ? 0 : 1);
