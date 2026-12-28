// 「공통 값 고치기」 화면(design/examples/tune.html)을 http 로 열어 실제로 조작한다 — 미리 보기가 iframe 안을 읽으므로 file:// 로는 돌지 않는다.
// Run: node tools/check-tune.cjs [--shots <폴더>]      필요: playwright-core · Chrome(GGC_CHROME) · python3
const { chromium } = require('playwright-core');
const fs = require('node:fs'), os = require('node:os'), path = require('node:path'), http = require('node:http');
const { execFileSync } = require('node:child_process');
const assert = require('node:assert/strict');
const root = path.resolve(__dirname, '..'), at = process.argv.indexOf('--shots'), shots = at > 0 && process.argv[at + 1];
const types = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2' };
const server = http.createServer((q, r) => {
  const f = path.join(root, path.normalize(decodeURIComponent(q.url.split('?')[0])));
  fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(e ? '' : b); });
});
const rules = JSON.parse(fs.readFileSync(path.join(root, 'design/tunable.json'), 'utf8'));
const knobs = rules.groups.flatMap(g => g.knobs);

(async () => {
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const home = `http://127.0.0.1:${server.address().port}/design/examples/tune.html`;
  const browser = await chromium.launch({ executablePath: process.env.GGC_CHROME || chromium.executablePath() });
  const errors = [], bodies = [];
  const open = async (hash = '', viewport = { width: 1440, height: 900 }) => {
    const page = await browser.newPage({ viewport }); page.setDefaultTimeout(8000);
    page.on('pageerror', e => errors.push(e.message)); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
    await page.goto(home + hash); await settled(page); return page;
  };
  const settled = async page => { await page.waitForFunction(() => { const f = document.querySelector('#tu-preview'); return f.style.visibility === '' && f.contentDocument.readyState === 'complete' && document.querySelectorAll('#tu-calc > div').length >= 2; }); await page.waitForTimeout(180); };
  // 지금 값이 무엇이든 돌게 — 범위의 끝 가운데 지금 값과 다른 쪽을 고른다
  const other = async (page, id) => { const k = knobs.find(k => k.id === id), [lo, hi] = k.both || k.work; const n = +await page.locator('#k-' + id).inputValue() === hi ? lo : hi; await slide(page, id, n); return n; };
  const inside = (page, token) => page.evaluate(t => getComputedStyle(document.querySelector('#tu-preview').contentDocument.documentElement).getPropertyValue('--ggc-' + t).trim(), token);
  const slide = async (page, id, n) => { await page.locator('#k-' + id).fill(String(n)); await page.waitForTimeout(200); };
  const pick = async (page, id) => { await page.locator('#tu-screen').selectOption(id); await page.waitForTimeout(60); await settled(page); };
  const body = page => page.evaluate(() => new URL(document.querySelector('#tu-go').href).searchParams.get('body'));

  const basics = async () => {
    const page = await open();
    assert.equal(await page.locator('.tu-knob').count(), knobs.filter(k => k.work || k.both).length, '업무 화면의 손잡이 수');
    assert.equal(await page.locator('#tu-problem').isVisible(), false, '처음에는 문제가 없다');
    await page.locator('#tu-send').click(); assert.match(await page.locator('#tu-problem').innerText(), /바꾼 값이 없습니다/);
    const was = await inside(page, 'text-base');
    await page.locator('#k-base').focus(); const step = parseInt(was) < knobs.find(k => k.id === 'base').work[1] ? 1 : -1;
    await page.keyboard.press(step > 0 ? 'ArrowRight' : 'ArrowLeft'); await page.waitForTimeout(200);
    const next = parseInt(was) + step + 'px', lgWas = await inside(page, 'radius-lg'), cellX = (await inside(page, 'cell-pad')).split(' ')[1];
    for (const t of ['text-base', 'control-font', 'label-font']) assert.equal(await inside(page, t), next, '키보드로 한 칸 — ' + t);
    assert.match(await page.locator('.tu-knob:has(#k-base) .value').innerText(), new RegExp(parseInt(was) + ' → ' + parseInt(next)));
    await page.locator('#tu-before').click(); assert.equal(await inside(page, 'text-base'), was, '고치기 전 보기');
    await page.locator('#tu-before').click(); assert.equal(await inside(page, 'text-base'), next);
    const lg = await other(page, 'r-lg');
    await page.reload(); await settled(page); assert.equal(await inside(page, 'text-base'), next, '새로 고쳐도 남는다'); assert.equal(await inside(page, 'radius-lg'), lg + 'px');
    // 「본문 바로가기」도 주소를 바꾼다 — 고치던 값이 남아 있어야 한다
    await page.locator('a[href="#main"]').first().focus(); await page.keyboard.press('Enter'); await page.waitForTimeout(250); assert.equal(await inside(page, 'text-base'), next, '본문 바로가기 뒤에도 남는다'); assert.match(page.url(), /v=/);
    // 이 화면에 쓰이지 않는 값 → 보이는 화면으로
    const cellY = await other(page, 'cell-y'); assert.match(await page.locator('#tu-note').innerText(), /이 화면에 쓰이지 않습니다/);
    await page.locator('#tu-note button').click(); await page.waitForTimeout(80); await settled(page); assert.equal(await page.locator('#tu-screen').inputValue(), 'parts'); assert.equal(await inside(page, 'cell-pad'), `${cellY}px ${cellX}`);
    // 반영
    await page.locator('#tu-send').click(); assert.equal(await page.locator('#tu-modal').isVisible(), true);
    assert.equal(await page.locator('#tu-changes tr').count(), 3); await page.locator('#tu-why').fill('글자가 작다는 의견');
    assert.match(await page.locator('#tu-go').getAttribute('href'), new RegExp('^https://github.com/' + rules.repo + '/issues/new\\?'));
    assert.match(await body(page), /"reason":"글자가 작다는 의견"/); bodies.push(['반영 창', await body(page), true]);
    if (shots) await page.screenshot({ path: path.join(shots, 'tune-modal-1440.png') });
    await page.keyboard.press('Escape'); assert.equal(await page.locator('#tu-send').evaluate(e => e === document.activeElement), true, '닫으면 반영 단추로');
    // 하나씩 · 모두 되돌리기
    await page.locator('.tu-knob:has(#k-r-lg) button').click(); await page.waitForTimeout(200); assert.equal(await inside(page, 'radius-lg'), lgWas);
    await page.locator('#tu-undo').click(); await page.waitForTimeout(200); assert.equal(await inside(page, 'text-base'), was); assert.doesNotMatch(page.url(), /v=/);
    // 견본 안의 메뉴로 옮겨도 고르기와 값이 따라온다
    const r = await other(page, 'r'); await page.frameLocator('#tu-preview').locator('.ggc-lnb-item[href="dashboard.html"]').click(); await page.waitForTimeout(300); await settled(page);
    assert.equal(await page.locator('#tu-screen').inputValue(), 'dashboard'); assert.equal(await inside(page, 'radius'), r + 'px');
    // 고르기에 없는 쪽 · 바깥 누리집으로 나가도 멈추지 않는다
    await page.frameLocator('#tu-preview').locator('.ggc-lnb-item[href="index.html"]').click(); await page.waitForTimeout(300); await settled(page); assert.equal(await page.locator('#tu-screen').inputValue(), ''); assert.equal(await inside(page, 'radius'), r + 'px');
    await page.evaluate(() => { document.querySelector('#tu-preview').src = 'data:text/html,outside'; }); await page.waitForTimeout(400); await settled(page); assert.equal(await page.locator('#tu-screen').inputValue(), 'dashboard');
    // 도민 화면은 값이 따로다
    await pick(page, 'p-list'); assert.equal(await page.locator('.tu-knob').count(), knobs.filter(k => k.public || k.both).length); await slide(page, 'base', 17); assert.equal(await inside(page, 'text-base'), '17px'); await pick(page, 'explore'); assert.equal(await inside(page, 'text-base'), was, '업무 값은 그대로'); await page.close();
  };
  const stops = async () => {   // 걸리는 값은 반영 창이 열리지 않는다
    const page = await open();
    // 주소에 손잡이로 만들 수 없는 값을 적어도 들어오지 않는다
    await page.evaluate(() => { location.hash = 'v=root.row-pad:12px 99px,root.control-font-lg:16px,root.primary:%23123456,root.radius:99px'; }); await page.waitForTimeout(300); await settled(page);
    assert.doesNotMatch(decodeURIComponent(page.url()), /99px|control-font-lg|primary/); await page.locator('#tu-undo').click();
    await page.evaluate(() => { location.hash = 'v=root.text-subtle:%236a6f77'; }); await page.waitForTimeout(300); await settled(page); assert.match(await page.locator('#tu-problem').innerText(), /흐려/); await page.locator('#tu-send').click(); assert.equal(await page.locator('#tu-modal').isVisible(), false);
    await page.locator('#tu-undo').click(); await slide(page, 'small', 15); await slide(page, 'base', 13); assert.match(await page.locator('#tu-problem').innerText(), /순서/);
    await page.locator('#tu-undo').click(); await slide(page, 'h', 44); await slide(page, 'title', 24);
    const lines = await page.locator('#tu-calc').innerText(); console.log('  가장 높은 단추 + 가장 큰 제목 →', lines.match(/\d+줄/)[0]); await page.close();
  };
  const longest = async () => {   // 두 프로필의 손잡이를 전부 끝으로 · 이유도 가득 — 주소가 로그인을 거쳐도 살아남는 길이여야 한다
    const page = await open();
    for (const id of ['explore', 'p-list']) { await pick(page, id); for (const i of await page.locator('#tu-knobs input').all()) await i.evaluate(e => { e.value = e.value === e.max ? e.min : e.max; e.dispatchEvent(new Event('input')); }); }
    await page.waitForTimeout(300); await page.evaluate(() => { const w = document.querySelector('#tu-why'); w.value = '가'.repeat(100); w.dispatchEvent(new Event('input')); });
    const n = (await page.locator('#tu-go').getAttribute('href')).length; console.log('  가장 긴 주소 →', n + '자'); assert.ok(n < 4500, '주소가 너무 길다: ' + n); await page.close();
  };
  const offline = async () => {   // 연결이 끊기면 되풀이해 부르지 않고 알린다
    const page = await browser.newPage({ viewport: { width: 1440, height: 900 } }); await page.goto(home + '#screen=explore'); await settled(page);
    let asked = 0; await page.route('**/dashboard.html', r => { asked++; r.abort(); }); await page.locator('#tu-screen').selectOption('dashboard'); await page.locator('#tu-note button').waitFor(); await page.waitForTimeout(400); assert.equal(asked, 2, '두 번만 부른다');
    await page.unroute('**/dashboard.html'); await page.locator('#tu-note button').click(); await settled(page); assert.equal(await page.locator('#tu-note').innerText(), '');
    await page.route('**/tunable.json', r => r.abort()); await page.reload(); await page.locator('#tu-off').waitFor(); assert.match(await page.locator('#tu-off').innerText(), /불러오지 못했습니다/); await page.close();
  };
  const limits = async side => {   // 손잡이마다 끝에서 끝까지: 화면의 판정과 도구의 판정이 같고, 적어 둔 화면에서 실제로 바뀐다
    const page = await open('#screen=' + (side === 'public' ? 'p-list' : 'explore'));
    for (const k of knobs.filter(k => k[side] || k.both).sort((a, b) => a.show[side] < b.show[side] ? -1 : 1)) {
      if (await page.locator('#tu-screen').inputValue() !== k.show[side]) await pick(page, k.show[side]);
      for (const n of k[side] || k.both) {
        await slide(page, k.id, n); const note = await page.locator('#tu-note').innerText(); assert.equal(note, '', `${side} ${k.id}=${n}: 「${k.show[side]}」 화면에서 바뀌어야 한다`);
        const b = await page.evaluate(() => { document.querySelector('#tu-why').dispatchEvent(new Event('input')); return new URL(document.querySelector('#tu-go').href).searchParams.get('body'); });
        const problem = await page.locator('#tu-problem').innerText(); if (/"changes":\{\}/.test(b)) continue;
        bodies.push([side + ' ' + k.id + '=' + n, b, !problem || /줄이 다|옆으로/.test(problem)]);   // 줄 수 · 넘침은 도구가 아니라 화면 검사가 본다
        if (/줄이 다|옆으로/.test(problem)) console.log('  ', side, k.id, n, problem);
      }
      await page.locator('#tu-undo').click();
    }
    await page.close();
  };
  const widths = async () => {
    for (const [width, height] of [[390, 844], [768, 1024], [1024, 768], [1440, 900]]) {
      const page = await open('#screen=explore&v=root.radius-lg:17px', { width, height });
      const flat = async () => assert.equal(await page.evaluate(() => Math.max(document.documentElement.scrollWidth - innerWidth, document.documentElement.scrollHeight - innerHeight, 0)), 0, width + ' 한 장에 들어온다');
      await flat(); if (shots) await page.screenshot({ path: path.join(shots, `tune-${width}.png`) });
      if (width <= 1100) {   // 접힌 미리 보기는 재지 않는다 · 펴면 잰다 · 쓰이는 값을 「쓰이지 않는다」고 하지 않는다
        await slide(page, 'small', 12); await slide(page, 'base', 15); assert.doesNotMatch(await page.locator('#tu-calc').innerText(), /넘침/); await page.getByRole('button', { name: '미리 보기', exact: true }).click(); await page.waitForTimeout(250); await flat(); assert.equal(await page.locator('#tu-note').innerText(), ''); assert.match(await page.locator('#tu-calc').textContent(), /넘침/); assert.ok(await page.locator('#tu-frame').evaluate(e => e.getBoundingClientRect().width) > 300, width + ' 미리 보기 폭'); if (shots) await page.screenshot({ path: path.join(shots, `tune-${width}-view.png`) }); await page.getByRole('button', { name: '조절판', exact: true }).click(); assert.equal(await page.locator('#tu-knobs').isVisible(), true); }
      await page.close();
    }
  };
  try {
    if (shots) fs.mkdirSync(shots, { recursive: true });
    await Promise.all([basics(), limits('work'), limits('public'), (async () => { await stops(); await longest(); await offline(); await widths(); })()]);
    const file = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'tune-')), 'bodies.json'); fs.writeFileSync(file, JSON.stringify(bodies.map(b => b[1])));
    const said = JSON.parse(execFileSync(process.env.PYTHON || 'python3', [path.join(root, 'tools/tune.py'), 'verify', '--event', file], { encoding: 'utf8' }));
    assert.deepEqual(bodies.map((b, i) => [b[0], !said[i], said[i]]).filter((b, i) => b[1] !== bodies[i][2]), [], '화면과 도구의 판정이 다르다');
    assert.deepEqual(errors, [], '콘솔 오류');
    console.log(`check-tune: 통과 — 요청 ${bodies.length}개의 판정이 화면과 도구에서 같다(받음 ${said.filter(s => !s).length} · 거절 ${said.filter(Boolean).length})`);
  } finally { await browser.close(); server.close(); }
})().catch(e => { console.error(e); process.exitCode = 1; });
