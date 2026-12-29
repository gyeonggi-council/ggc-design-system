// Run: node tools/check-responsive.cjs [--baseline]
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const assert = require('node:assert/strict');
const root = path.resolve(__dirname, '..');
const baseline = process.argv.includes('--baseline');
const out = path.join(root, 'docs/design-evidence', baseline ? 'before' : 'after');
const pages = ['index', 'tokens', 'components', 'components-forms', 'components-nav', 'components-overlay', 'dashboard', 'explore', 'wizard', 'login', 'less', 'operate', 'process', 'workbench', 'public/index', 'public/list', 'public/detail', 'public/form', 'public/solo', ...(!baseline ? ['examples-standalone', 'tune'] : [])];
const sizes = [320, 390, 768, 1024, 1440, 1920];
// 디자인 유형 견본 — 같은 세 쪽을 유형마다(ADR 0019 · 0020)
if (!baseline) for (const look of ['', '?look=wide', '?look=single', '?look=panes']) for (const p of ['status', 'list', 'task']) pages.push('looks/' + p + look);
const url = name => { const [p, q] = name.split('?'); return pathToFileURL(path.join(root, 'design/examples', p + '.html')).href + (q ? '?' + q : ''); };
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({ executablePath: process.env.GGC_CHROME || (process.platform === 'win32' ? 'C:/Program Files/Google/Chrome/Application/chrome.exe' : chromium.executablePath()) });
  const results = [], errors = [];
  const interactions = [];
  try {
    const queue = [...pages];   // 쪽마다 창이 따로라 셋씩 나란히 재도 결과가 같다
    const measure = async name => {
      const page = await browser.newPage();
      page.on('pageerror', e => errors.push(name + ': ' + e.message));
      page.on('console', m => { if (m.type() === 'error') errors.push(name + ': ' + m.text()); });
      for (const width of sizes) {
        await page.setViewportSize({ width, height: width < 768 ? 844 : 900 });
        await page.goto(url(name));
        await page.evaluate(() => document.fonts.ready);
        const metrics = await page.evaluate(() => {
          const d = document.documentElement;
          const first = [...document.querySelectorAll('main .ggc-list-row, main table tbody tr, main .ggc-work-record, main .ggc-field input, main .ggc-field textarea')].find(e => e.getClientRects().length);
          const record = [...document.querySelectorAll('main .ggc-list-row, main table tbody tr, main .ggc-work-record')].find(e => e.getClientRects().length);
          const culprits = d.scrollWidth > d.clientWidth ? [...document.querySelectorAll('body *')].filter(e => { const r = e.getBoundingClientRect(); return r.right > d.clientWidth + 1 && r.width && !e.closest('.ggc-lnb, .ggc-main-menu, .ggc-table-wrap, .ex-code'); }).slice(0, 8).map(e => ({ tag: e.tagName, class: e.className, text: e.textContent.slice(0, 60), right: e.getBoundingClientRect().right })) : [];
          // 2번 · 3번 유형(넓은 화면) — 메뉴가 잘리거나 이름 · 알림과 겹치지 않는다. 4번은 메뉴가 왼쪽 줄이라 본문과 겹치는지를 본다
          const nav = d.dataset.ggcLook && innerWidth > 900 && document.querySelector('.ggc-shell--work .ggc-lnb'), box = e => e.getBoundingClientRect();
          const items = nav ? [...nav.querySelectorAll('.ggc-lnb-item')] : [];
          const navBad = !!nav && d.dataset.ggcLook === 'panes' ? nav.scrollWidth > nav.clientWidth || nav.scrollHeight > nav.clientHeight || box(nav).right > box(document.querySelector('.ggc-page-head, .ggc-split, .ggc-shell-main')).left + 1 : !!nav && (nav.scrollWidth > nav.clientWidth || box(items[0]).left < box(document.querySelector('.ggc-gnb-title')).right || box(items.at(-1)).right > box(document.querySelector('.ggc-gnb > .ggc-icon-btn:not([data-ggc-lnb-toggle])')).left);
          return { navBad, overflow: d.scrollWidth - d.clientWidth, height: d.scrollHeight, firstContentY: first ? Math.round(first.getBoundingClientRect().top) : null, firstRecordY: record ? Math.round(record.getBoundingClientRect().top) : null, ...(culprits.length ? { culprits } : {}) };
        });
        results.push({ page: name, width, ...metrics });
        if (['dashboard', 'explore', 'wizard'].includes(name) && [390, 1440].includes(width)) {
          await page.screenshot({ path: path.join(out, name + '-' + width + '.png') });
        }
      }
      await page.close();
    };
    await Promise.all([1, 2, 3].map(async () => { while (queue.length) await measure(queue.shift()); }));
    results.sort((a, b) => pages.indexOf(a.page) - pages.indexOf(b.page) || a.width - b.width);
    fs.writeFileSync(path.join(out, 'responsive.json'), JSON.stringify({ results, errors }, null, 2) + '\n');
    console.log(JSON.stringify({ checks: results.length, overflow: results.filter(r => r.overflow > 0), errors, work: results.filter(r => ['dashboard', 'explore', 'wizard'].includes(r.page) && [390, 1440].includes(r.width)) }, null, 2));
    if (!baseline) {
      assert.equal(results.filter(r => r.overflow > 0).length, 0, 'Page overflow');
      assert.deepEqual(results.filter(r => r.navBad).map(r => r.page + ' ' + r.width), [], 'Menu clipped or overlapping');
      assert.equal(errors.length, 0, 'Browser errors');
      const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
      page.setDefaultTimeout(6000);
      page.on('pageerror', e => errors.push(e.message));
      page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
      const noOverflow = async () => assert.equal(await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth), 0);
      const shells = pages.filter(n => !n.startsWith('public/') && n !== 'login');
      for (const name of shells) {
        await page.goto(url(name));
        const toggle = page.locator('.ggc-shell > .ggc-gnb [data-ggc-drawer-toggle]');
        assert.equal(await page.locator('.ggc-shell-body > .ggc-lnb').evaluate(e => e.inert), true, name + ' closed menu is inert');
        // v3.2(ADR 0014): 「전체메뉴」는 GNB 맨 끝 · 서랍은 오른쪽에서
        assert.equal(await toggle.evaluate(e => e === e.parentElement.lastElementChild), true, name + ' menu button is last in GNB');
        await toggle.click();
        assert.equal(await page.locator('.ggc-shell-body > .ggc-lnb').getAttribute('aria-modal'), 'true');
        await page.waitForFunction(() => Math.abs(document.querySelector('.ggc-lnb').getBoundingClientRect().right - document.documentElement.clientWidth) < 1);
        await page.keyboard.press('Shift+Tab');
        assert.equal(await page.evaluate(() => document.activeElement.closest('.ggc-lnb') !== null), true);
        await page.keyboard.press('Tab');
        assert.equal(await page.locator('.ggc-drawer-close').evaluate(e => e === document.activeElement), true);
        await page.keyboard.press('Escape');
        assert.equal(await toggle.evaluate(e => e === document.activeElement), true);
        await toggle.click();
        await page.setViewportSize({ width: 1440, height: 900 });
        // The matchMedia change handler can run after viewport sizing resolves.
        await page.waitForFunction(() => !document.documentElement.hasAttribute('data-ggc-drawer-active'));
        assert.equal(await page.evaluate(() => document.documentElement.hasAttribute('data-ggc-drawer-active')), false);
        // PC 접기는 따로 나눈 단추(GNB 맨 앞) — 서랍 단추는 PC 에서 숨는다
        const collapse = page.locator('.ggc-shell > .ggc-gnb [data-ggc-lnb-toggle]');
        assert.equal(await toggle.isVisible(), false, name + ' menu button hidden on desktop');
        // v4.1(ADR 0017): 갤러리 LNB 는 data-ggc-lnb-collapse="hide" — 누르면 완전히 숨고, 다시 누르면 보인다(상태는 localStorage)
        if (name.includes('?look=')) {   // 메뉴가 상단 줄(4번은 왼쪽 좁은 줄)이라 접기 단추는 없고 메뉴는 늘 보인다
          assert.equal(await collapse.isVisible(), false, name + ' no collapse button');
          assert.equal(await page.locator('.ggc-lnb-item').first().isVisible(), true, name + ' menu visible');
          await page.setViewportSize({ width: 390, height: 844 });
          continue;
        }
        await collapse.click(); assert.equal(await page.locator('.ggc-shell-body > .ggc-lnb').evaluate(e => e.classList.contains('ggc-lnb--hidden') && getComputedStyle(e).display === 'none'), true, name + ' desktop hide');
        assert.equal(await collapse.getAttribute('aria-label'), '메뉴 표시');
        await collapse.click(); assert.equal(await page.locator('.ggc-shell-body > .ggc-lnb').evaluate(e => !e.classList.contains('ggc-lnb--hidden')), true, name + ' desktop show');
        await page.setViewportSize({ width: 390, height: 844 });
      }
      interactions.push(shells.length + ' shell pages: menu at GNB end, drawer from right, open/close, focus trap/restore, resize unlock, desktop hide/show button');
      // 3번 유형은 넓은 화면에서도 한 칸씩 — 칸을 바꿔도 초점이 사라지지 않는다(v4.2)
      await page.setViewportSize({ width: 1440, height: 900 });
      await page.goto(url('looks/task?look=single'));
      const inPane = sel => page.evaluate(s => !!document.activeElement.closest(s), sel);
      await page.locator('.ggc-split-back').focus(); await page.keyboard.press('Enter'); assert.equal(await inPane('.ggc-split-list'), true, 'single: focus moves to list');
      await page.locator('.lk-rows button').nth(2).focus(); await page.keyboard.press('Enter'); assert.equal(await inPane('.ggc-split-view'), true, 'single: focus moves to view');
      interactions.push('single look: one pane at desktop width, focus follows the pane');
      // 4번 유형의 목록 — 키보드로 행을 고르면 옆 판만 바뀐다. 거르면 옆 판도 목록에 있는 것으로 따라온다. 좁으면 링크가 답변 화면으로 간다(ADR 0020)
      await page.goto(url('looks/list?look=panes'));
      const row = page.locator('.lk-table tbody tr'), peek = page.locator('#pk-t');
      await row.nth(4).locator('.lead a').focus(); await page.keyboard.press('Enter');
      assert.equal(await peek.textContent(), (await row.nth(4).locator('.lead').textContent()), 'panes: side pane follows the row');
      assert.equal(await row.nth(4).getAttribute('aria-current'), 'true'); assert.equal(await page.evaluate(() => document.activeElement.closest('tr') !== null), true, 'panes: focus stays on the row');
      await page.locator('#lk-q').fill('도로'); assert.equal(await peek.textContent(), await page.locator('.lk-table tbody tr:not([hidden]) .lead').first().textContent(), 'panes: side pane follows the filter');
      await page.setViewportSize({ width: 1024, height: 768 }); await page.locator('#lk-q').fill('');
      await row.nth(1).locator('.lead a').click(); await page.waitForURL(/task\.html/);
      interactions.push('panes look: side pane follows row and filter; below 1100 the row opens the page');
      for (const width of [390, 1440]) {
        await page.setViewportSize({ width, height: width === 390 ? 844 : 900 });
        await page.goto(url('explore'));
        if (width === 1440) {
          const visibleRows = await page.locator('.ggc-work-results tbody tr').evaluateAll(rows => rows.filter(r => r.getBoundingClientRect().bottom <= innerHeight).length);
          assert.ok(visibleRows >= 15, 'Desktop must show 15 complete rows; got ' + visibleRows);
        }
        await page.locator('#work-q').fill('청년');
        assert.match(await page.locator('[data-work-count]').innerText(), /2건/);
        const downloadEvent = page.waitForEvent('download'); await page.locator('[data-work-export]').click();
        const csv = fs.readFileSync(await (await downloadEvent).path(), 'utf8');
        assert.equal(csv.trim().split('\r\n').length, 3, 'Filtered export includes header and two matching records');
        assert.match(csv, /2026-0147/);
        await page.locator('#work-q').fill('존재하지않는의안'); assert.equal(await page.locator('.ggc-work-results .ggc-empty').isVisible(), true);
        await page.getByRole('button', { name: '조건 지우기', exact: true }).click();
        await page.locator('[data-work-more]').click();
        await page.locator('#work-c').selectOption({ label: '기획재정위원회' });
        assert.match(await page.locator('[data-work-count]').innerText(), /5건/);
        await page.locator('.ggc-segmented label', { hasText: '접수' }).click(); assert.match(await page.locator('[data-work-count]').innerText(), /1건/);
        await noOverflow();
        await page.locator('button[type=reset]').click(); await page.locator('[data-work-more]').click();
        await page.locator('#work-sort').selectOption('oldest');
        const records = width === 390 ? page.locator('.ggc-work-list .title a') : page.locator('.ggc-work-results tbody .lead a');
        // 한 건의 정보는 오른쪽 정보 서랍(#bill-sheet) — 의안명은 머리, 나머지 7항목은 dl
        await records.first().click(); assert.match(await page.locator('#bill-sheet').innerText(), /2026-0127/);
        assert.equal(await page.locator('#bill-sheet dt').count(), 7); await page.locator('#bill-sheet').getByRole('button', { name: '닫기', exact: true }).click(); await noOverflow();
        const seen = [], next = page.locator('.ggc-pagination').getByRole('button', { name: '다음', exact: true });
        do {
          seen.push(...await records.allTextContents());
          if (await next.isDisabled()) break;
          await next.click();
        } while (seen.length < 100);
        assert.equal(new Set(seen).size, 21, 'All records reachable');
        await page.goto(url('wizard'));
        await page.locator('#w5').fill('검토 후 수정한 예시 조문');
        if (width === 390) {
          await page.locator('[data-work-pane=secondary]').click();
          assert.equal(await page.getByText('유사 조례', { exact: true }).last().isVisible(), true);
          await page.screenshot({ path: path.join(out, 'wizard-reference-390.png') });
          await page.locator('[data-work-pane=primary]').click();
        }
        assert.equal(await page.locator('#w5').inputValue(), '검토 후 수정한 예시 조문');
        await page.getByRole('button', { name: '조문 직접 추가', exact: true }).click();
        await page.locator('#work-extra-1').fill('추가 조문 예시');
        await page.locator('[data-work-save]').click(); await page.reload();
        assert.equal(await page.locator('#w5').inputValue(), '검토 후 수정한 예시 조문');
        assert.equal(await page.locator('#work-extra-1').inputValue(), '추가 조문 예시');
        await page.locator('main > .ggc-wizard').getByRole('button', { name: '1단계 개요 설정', exact: true }).click();
        await page.locator('#w1').fill('');
        await page.locator('main > .ggc-wizard').getByRole('button', { name: '4단계 검토 · 제출', exact: true }).click();
        await page.locator('[data-work-next]').click(); assert.equal(await page.locator('#w1').evaluate(e => e === document.activeElement), true);
        await page.locator('#w1').fill('반응형 검증 예시 조례');
        await page.locator('main > .ggc-wizard').getByRole('button', { name: '4단계 검토 · 제출', exact: true }).click();
        const draftEvent = page.waitForEvent('download'); await page.locator('[data-work-next]').click();
        const draft = fs.readFileSync(await (await draftEvent).path(), 'utf8'); assert.match(draft, /반응형 검증 예시 조례/); assert.equal(draft.split('추가 조문 예시').length, 2);
        await noOverflow();
        await page.evaluate(() => localStorage.clear());
        interactions.push(width + ': search, filters, reset, empty, sort, 21 records, info sheet 7 fields, CSV, wizard steps, reference, persistence, additional clauses, validation, export');
      }
      // 업무 화면의 약속(ADR 0018) — 한 장 화면 · 첫 결과 · 가림 없음 · 갱신해도 제자리
      for (const [width, height] of [[1440, 900], [390, 844]]) {
        await page.setViewportSize({ width, height });
        for (const name of ['workbench', 'operate', 'process']) {
          await page.goto(url(name));
          assert.ok(await page.evaluate(() => document.documentElement.scrollHeight - innerHeight) <= 1, name + ' must fit one screen at ' + width);
          assert.equal(await page.locator('.ggc-footer').count(), 0, name + ' has no footer');
        }
        await page.goto(url('process'));
        const run = page.locator('#pr-run'), before = await run.boundingBox();
        const [last, pane, bar] = await page.evaluate(() => { const l = document.querySelector('.pr-list'); l.scrollTop = l.scrollHeight; return [l.querySelector('li:last-child').getBoundingClientRect().bottom, l.getBoundingClientRect().bottom, document.querySelector('.ggc-toolbar--foot').getBoundingClientRect().top]; });
        assert.ok(last <= pane + 1 && pane <= bar + 1, 'last item stays above the action bar');
        for (const box of await page.locator('[name=pr]').all()) await box.uncheck({ force: true });
        assert.equal(await run.isDisabled(), true); const after = await run.boundingBox();
        assert.ok(Math.abs(before.x - after.x) <= 1 && Math.abs(before.y - after.y) <= 1, 'run button does not move');
        await page.goto(url('operate'));
        const linesBox = () => page.evaluate(() => { const r = document.querySelector('.ggc-lines').getBoundingClientRect(); return [r.top, r.height].join(); });
        const calm = await linesBox(); await page.evaluate(() => { document.querySelector('.ggc-lines').textContent = '긴 발언 '.repeat(200); });
        assert.equal(await linesBox(), calm, 'captions keep their place'); await noOverflow();
        await page.goto(url('explore'));
        const firstY = await page.locator('.ggc-work-list .ggc-list-row:visible, .ggc-work-results tbody tr:visible').first().evaluate(e => e.getBoundingClientRect().top);
        assert.ok(firstY <= height * 0.3, 'first result starts in the top 30%: ' + firstY);
      }
      await page.setViewportSize({ width: 1440, height: 900 });
      await page.goto(url('workbench'));
      const fits = () => page.evaluate(() => { const b = document.querySelector('.ggc-viewer-body').getBoundingClientRect(), p = document.querySelector('.ggc-viewer-page').getBoundingClientRect(); return { inside: p.height <= b.height, wide: p.width / b.width }; });
      await page.waitForFunction(() => document.querySelector('.ggc-viewer-page').getBoundingClientRect().height > 0);
      assert.equal((await fits()).inside, true, 'fit page shows the whole first page');
      await page.locator('[data-ggc-viewer-fit=width]').click(); assert.ok((await fits()).wide > 0.85, 'fit width');
      await page.locator('.wb-rows button').nth(2).click();
      assert.equal(await page.locator('#wb-t').innerText(), await page.locator('.wb-rows [aria-current] .t').innerText(), 'document title follows the list');
      interactions.push('Work screens: one screen, first result, action bar never covers, captions and buttons keep their place, viewer fit');
      await page.setViewportSize({ width: 390, height: 844 });
      await page.goto(url('dashboard')); await page.locator('[data-work-pane=secondary]').click(); await noOverflow();
      assert.equal(await page.getByText('이번 주 일정', { exact: true }).isVisible(), true);
      await page.screenshot({ path: path.join(out, 'dashboard-schedule-390.png') });
      await page.goto(url('examples-standalone') + '#explore');
      await page.locator('#work-q').fill('청년'); assert.match(await page.locator('[data-work-count]').innerText(), /2건/);
      await page.locator('main.ggc-work-explore .ggc-work-list .title a').first().click();
      await page.getByRole('link', { name: '초안 작성 화면', exact: true }).click();
      await page.locator('main.ggc-work-wizard').waitFor({ state: 'visible' });
      assert.equal(await page.locator('main.ggc-work-wizard').isVisible(), true); await noOverflow();
      await page.setViewportSize({ width: 1440, height: 900 });
      await page.locator('.ggc-shell > .ggc-gnb [data-ggc-lnb-toggle]').click();
      await page.evaluate(() => { location.hash = 'explore'; });   // 숨은 메뉴 항목은 누를 수 없다(v4.1) — 주소로 옮겨 숨김이 유지되는지 본다
      await page.locator('main.ggc-work-explore').waitFor({ state: 'visible' });
      assert.equal(await page.locator('.ggc-shell > .ggc-gnb [data-ggc-lnb-toggle]').getAttribute('aria-expanded'), 'false');
      interactions.push('Dashboard secondary content and standalone cross-page navigation');
      // 갤러리 검색 — 이름을 치고 Enter 를 누르면 그 부품 · 화면 · 토큰 · 유형의 자리로 간다
      const headingInView = id => page.waitForFunction(i => { const h = document.querySelector('#' + i + ' > h2'), r = h && h.getBoundingClientRect(); return !!r && r.height > 0 && r.top >= 40 && r.top < innerHeight / 2; }, id);
      for (const width of [1440, 390]) {
        await page.setViewportSize({ width, height: width < 768 ? 844 : 900 });
        for (const [from, word, want] of [
          ['index', '버튼', 'components.html#s-btn'], ['index', 'button', 'components.html#s-btn'], ['index', '나란히형', 'looks/list.html?look=panes'], ['index', '목록', 'explore.html'],
          ['components', '정보 서랍', 'components-overlay.html#s-sheet'], ['tokens', '--ggc-primary', 'tokens.html#s-brand'],
        ]) {
          await page.goto(url(from)); await page.locator('#q').fill(word); await page.keyboard.press('Enter');
          await page.waitForURL(u => u.href.endsWith('/' + want), { timeout: 5000 });
          if (want.includes('#')) await headingInView(want.split('#')[1]);
        }
        await page.goto(url('index')); const here = page.url(), found = page.locator('.ex-find');
        await page.locator('#q').fill('없는부품'); assert.match(await found.innerText(), /없는부품.*없/); await page.keyboard.press('Enter'); assert.equal(page.url(), here, 'no match stays here');
        await page.locator('#q').fill('표'); await page.keyboard.press('ArrowDown'); assert.equal(await page.evaluate(() => document.activeElement === document.querySelector('.ex-find a')), true, 'arrow moves into results'); await noOverflow();
        await page.keyboard.press('Escape'); assert.equal(await found.isVisible(), false); assert.equal(await page.evaluate(() => document.activeElement.id), 'q', 'escape returns to the field');
        await page.goto(url('examples-standalone')); await page.locator('#q').fill('정보 서랍'); await page.keyboard.press('Enter');
        await page.locator('main[data-page=overlay]').waitFor({ state: 'visible' }); await headingInView('s-sheet');
      }
      interactions.push('Gallery search: parts, screens, tokens, looks, no match, keyboard, standalone');
      const phone = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 3 });
      const phonePage = await phone.newPage();
      for (const name of ['dashboard', 'explore', 'wizard', 'examples-standalone']) {
        await phonePage.goto(url(name) + (name === 'examples-standalone' ? '#explore' : ''));
        assert.equal(await phonePage.evaluate(() => innerWidth), 390, name + ' must use the device viewport');
        assert.equal(await phonePage.evaluate(() => document.compatMode), 'CSS1Compat', name + ' must use standards mode');
        assert.equal(await phonePage.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth), 0);
      }
      await phonePage.locator('#work-q').fill('청년');
      await phonePage.locator('.ggc-work-list .title a').first().tap();
      assert.equal(await phonePage.locator('#bill-sheet').isVisible(), true);
      await phone.close();
      interactions.push('Touch device emulation: device viewport, standards mode, no overflow, standalone detail tap');
      assert.equal(errors.length, 0);
      fs.writeFileSync(path.join(out, 'interactions.json'), JSON.stringify({ interactions, errors }, null, 2) + '\n');
      console.log('Interaction checks passed: ' + interactions.length + ' suites');
      await page.close();
    }
  } finally { await browser.close(); }
})().catch(e => { console.error(e); process.exitCode = 1; });
