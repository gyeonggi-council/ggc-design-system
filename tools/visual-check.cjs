// visual-check.cjs — 화면을 실제로 그려 데스크톱 · 태블릿 · 모바일에서 찍고 잰다 (ADR 0020)
//
//   node tools/visual-check.cjs <파일.html | http(s) 주소>… [--out 폴더] [--wide]
//   node tools/visual-check.cjs --self-check      일부러 결함을 심은 화면으로 이 도구를 검사한다
//
// 폭 넷: 390 · 768 · 1024 · 1440 (--wide 면 1920 추가). 결과: <폴더>/<화면>-<폭>.png · visual-check.json
// 결함이 있으면 exit 1. 고치고 다시 돌려 0 이 될 때까지 되풀이한다. 그림은 사람(에이전트)이 반드시 열어 본다 — 이 도구는 「보기 좋은가」를 모른다.
// 필요: playwright-core(NODE_PATH) · Chrome(GGC_CHROME). 로그인이 필요한 화면은 서비스의 시험 서버 주소로 준다.
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const path = require('node:path');
const { pathToFileURL } = require('node:url');

const argv = process.argv.slice(2), wide = argv.includes('--wide'), o = argv.indexOf('--out');
const out = o < 0 ? 'visual-check' : argv[o + 1];
const targets = argv.filter((a, i) => !a.startsWith('--') && !(o >= 0 && i === o + 1));
const self = argv.includes('--self-check');
if (!targets.length && !self) { console.error('쓰는 법: node tools/visual-check.cjs <파일.html | 주소>… [--out 폴더] [--wide]'); process.exit(2); }
const sizes = [[390, 844], [768, 1024], [1024, 768], [1440, 900], ...(wide ? [[1920, 1080]] : [])];
const toUrl = t => { if (/^(https?|file):/.test(t)) return t; const [f, q] = t.split('?'); return pathToFileURL(path.resolve(f)).href + (q ? '?' + q : ''); };
const nameOf = u => { const p = new URL(u); return (decodeURIComponent(p.pathname).split('/').filter(Boolean).slice(-2).join('-').replace(/\.html$/, '') + p.search).replace(/[^\w가-힣.-]+/g, '-') || 'index'; };

// 브라우저 안에서 돈다. 돌려주는 것: { 종류: [무엇이 어디서] }
function measure() {
  const W = document.documentElement.clientWidth, box = e => e.getBoundingClientRect(), css = e => getComputedStyle(e);
  const shown = e => e.checkVisibility({ opacityProperty: true, visibilityProperty: true }) && box(e).width > 1 && box(e).height > 1 && !e.closest('[inert]');
  // 화면낭독기용으로 숨긴 글(1px · clip)과 닫힌 서랍은 눈에 보이는 화면이 아니다
  const hiddenText = e => { for (let n = e; n && n !== document.body; n = n.parentElement) { const s = css(n); if (s.clipPath !== 'none' || s.clip !== 'auto' || box(n).width <= 1) return true; } return false; };
  const all = [...document.body.querySelectorAll('*')].filter(e => !(e instanceof SVGElement) && shown(e) && !hiddenText(e));
  const id = e => (e.tagName.toLowerCase() + (typeof e.className === 'string' && e.className ? '.' + e.className.trim().split(/\s+/).slice(0, 2).join('.') : '') + ' 「' + e.textContent.trim().replace(/\s+/g, ' ').slice(0, 24) + '」');
  const ownText = e => [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
  const found = { 넘침: [], 숨은열: [], 잘림: [], 겹침: [], 어긋남: [], 여백: [], 작은단추: [], 작은글자: [], 위계: [] };

  // 넘침 — 페이지가 옆으로 밀린다
  if (document.documentElement.scrollWidth > W) for (const e of all) if (box(e).right > W + 1 && ![...e.children].some(c => box(c).right > W + 1)) found.넘침.push(id(e) + ' +' + Math.round(box(e).right - W));
  for (const e of all) {
    const s = css(e);
    // 숨은 열 — 표가 제 칸 안에서 밀려 처음 화면에 안 보이는 열이 있다
    if (e.tagName === 'TABLE') for (let p = e.parentElement; p && p !== document.body; p = p.parentElement) if (/auto|scroll/.test(css(p).overflowX) && p.scrollWidth > p.clientWidth + 1) {
      const edge = box(p).left + p.clientWidth, cut = [...e.querySelectorAll('thead th')].filter(h => box(h).right > edge + 1).map(h => h.textContent.trim());
      if (cut.length) found.숨은열.push(cut.join(' · ')); break;
    }
    // 잘림 — 말줄임 없이 글이 칸 밖으로 잘린다
    if (ownText(e) && /hidden|clip/.test(s.overflowX + s.overflowY) && s.textOverflow !== 'ellipsis' && (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 2)) found.잘림.push(id(e));
    // 작은 글자
    if (ownText(e) && parseFloat(s.fontSize) < 12) found.작은글자.push(id(e) + ' ' + s.fontSize);
    // 여백 — 글이 상자 테두리에 붙었다
    if (parseFloat(s.borderLeftWidth) >= 1 && s.borderLeftColor !== 'rgba(0, 0, 0, 0)' && ownText(e) && !/inline$/.test(s.display) && parseFloat(s.paddingLeft) < 4 && s.textAlign !== 'center' && s.justifyContent !== 'center') found.여백.push(id(e));
  }
  // 어긋남 — 위아래로 쌓인 형제의 왼쪽 글 시작선이 1~5px 다르다(같게 하려다 만 것)
  const start = e => { const r = document.createRange(); let x = Infinity; const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); for (let n; (n = w.nextNode());) if (n.textContent.trim() && !n.parentElement.closest('button, label, select, summary, [class*="btn"], [class*="badge"], [class*="tag"]') && !hiddenText(n.parentElement) && shown(n.parentElement)) { r.selectNodeContents(n); const b = r.getBoundingClientRect(); if (b.width) x = Math.min(x, b.left); } return x; };
  for (const p of all) {
    const kids = [...p.children].filter(c => all.includes(c) && !/absolute|fixed/.test(css(c).position) && css(c).textAlign !== 'center' && !c.matches('button, a, input, select, textarea, label'));
    for (let i = 1; i < kids.length; i++) if (box(kids[i]).top >= box(kids[i - 1]).bottom - 1 && Math.abs(box(kids[i]).width - box(kids[i - 1]).width) < 8) {
      const a = start(kids[i - 1]), b = start(kids[i]), d = Math.abs(a - b);
      if (d >= 1.5 && d <= 5) found.어긋남.push(id(kids[i - 1]) + ' ↔ ' + id(kids[i]) + ' ' + d.toFixed(1) + 'px');
    }
  }
  // 겹침 · 작은 단추 — 누르는 것끼리
  const hits = all.filter(e => e.matches('button, a[href], select, input:not([type="hidden"]), textarea, summary') && css(e).pointerEvents !== 'none' && !e.closest('dialog:not([open])'));
  const inText = e => e.tagName === 'A' && css(e).display === 'inline';   // 글 속 링크는 크기 기준의 예외다(WCAG 2.5.8)
  // 스크롤 칸 밖으로 밀려 가려진 부분은 눈에 보이지 않는다 — 보이는 부분끼리만 겹침을 잰다
  const seen = e => { let { left, right, top, bottom } = box(e); for (let n = e.parentElement; n && n !== document.body; n = n.parentElement) { const s = css(n), r = box(n); if (s.overflowX !== 'visible') { left = Math.max(left, r.left); right = Math.min(right, r.right); } if (s.overflowY !== 'visible') { top = Math.max(top, r.top); bottom = Math.min(bottom, r.bottom); } } return { left, right, top, bottom }; };
  for (const [i, a] of hits.entries()) {
    const A = box(a);
    // 24 보다 작아도 지름 24 원이 옆 단추와 닿지 않으면 된다(WCAG 2.5.8 간격 예외)
    const small = e => Math.min(box(e).width, box(e).height) < 24, mid = e => [box(e).left + box(e).width / 2, box(e).top + box(e).height / 2];
    const crowded = b => { if (b === a || a.contains(b) || b.contains(a)) return false; const [x, y] = mid(a), B = box(b), [bx, by] = mid(b);
      return small(b) ? Math.hypot(x - bx, y - by) < 24 : Math.hypot(Math.max(B.left - x, 0, x - B.right), Math.max(B.top - y, 0, y - B.bottom)) < 12; };
    if (small(a) && !inText(a) && !a.matches('input[type="radio"], input[type="checkbox"]') && hits.some(crowded)) found.작은단추.push(id(a) + ' ' + Math.round(A.width) + '×' + Math.round(A.height));
    for (const b of hits.slice(i + 1)) {
      if (a.contains(b) || b.contains(a) || a.closest('label') && a.closest('label') === b.closest('label')) continue;
      const P = seen(a), Q = seen(b), x = Math.min(P.right, Q.right) - Math.max(P.left, Q.left), y = Math.min(P.bottom, Q.bottom) - Math.max(P.top, Q.top);
      if (x > 3 && y > 3 && [a, b].every(e => { const r = box(e); return r.top >= 0 && r.bottom <= innerHeight; }) && !['sticky', 'fixed'].some(k => [a, b].some(e => { for (let n = e; n && n !== document.body; n = n.parentElement) if (css(n).position === k) return true; return false; }))) found.겹침.push(id(a) + ' × ' + id(b));
    }
  }
  // 위계 — 화면 제목은 하나, 가장 진한 단추도 한 화면에 하나
  // 숨은 칸 · 접힌 단계의 제목은 여럿이어도 된다(지금 보이는 것이 하나면 된다). 아예 없으면 안 된다
  const h1 = [...document.querySelectorAll('h1')].filter(e => !e.closest('dialog')), now = h1.filter(e => e.checkVisibility()).length;
  if (!h1.length || now > 1) found.위계.push('h1 ' + now + '개');
  const strong = hits.filter(e => e.matches('.ggc-btn--primary') && box(e).top < innerHeight && box(e).bottom > 0);
  if (strong.length > 1) found.위계.push('진한 단추 ' + strong.length + '개: ' + strong.map(id).join(' · '));
  return Object.fromEntries(Object.entries(found).map(([k, v]) => [k, [...new Set(v)]]).filter(([, v]) => v.length));
}

// 자체 검사 — 결함마다 하나씩 심은 화면에서 그 결함만 나오고, 고친 화면에서는 아무것도 나오지 않는다
const CASES = {
  넘침: ['<div style="width:120vw">넓다</div>', '<div>좁다</div>'],
  숨은열: ['<div style="overflow-x:auto"><table style="min-width:2000px"><thead><tr><th>이름</th><th>마감</th></tr></thead></table></div>', '<div style="overflow-x:auto"><table><thead><tr><th>이름</th><th>마감</th></tr></thead></table></div>'],
  잘림: ['<p style="width:40px;overflow:hidden;white-space:nowrap">잘리는 긴 문장입니다</p>', '<p style="width:40px;overflow:hidden;white-space:nowrap;text-overflow:ellipsis">잘리는 긴 문장입니다</p>'],
  겹침: ['<button style="position:relative">첫째 단추</button><button style="position:relative;left:-30px">둘째 단추</button>', '<button>첫째 단추</button> <button>둘째 단추</button>',
    '<div style="height:30px;overflow:auto"><div style="height:24px"></div><button style="display:block;height:30px">스크롤에 가려진 단추</button></div><button style="display:block;height:30px">바로 아래 단추</button>'],
  어긋남: ['<section><div style="padding-left:16px">제목</div><div style="padding-left:20px">본문</div></section>', '<section><div style="padding-left:16px">제목</div><div style="padding-left:16px">본문</div></section>'],
  여백: ['<div style="border:1px solid #000">붙은 글</div>', '<div style="border:1px solid #000;padding:8px">띄운 글</div>'],
  작은단추: ['<button style="height:16px;width:16px;padding:0;margin:0">가</button><button style="height:16px;width:16px;padding:0;margin:0">나</button>', '<button style="height:32px;width:32px;padding:0">가</button><button style="height:32px;width:32px;padding:0">나</button>'],
  작은글자: ['<p style="font-size:10px">작다</p>', '<p style="font-size:12px">괜찮다</p>'],
  위계: ['<h1>둘째 제목</h1>', ''],
};
async function selfCheck(browser) {
  let bad = 0;
  for (const [kind, pair] of Object.entries(CASES)) for (const [i, html] of pair.entries()) {
    const page = await browser.newPage({ viewport: { width: 800, height: 600 } });
    await page.setContent('<!doctype html><html lang="ko"><body style="margin:20px;font:14px sans-serif"><h1>제목</h1><main>' + html + '</main></body></html>');
    const got = Object.keys(await page.evaluate(measure)), want = i ? [] : [kind], ok = got.join() === want.join();
    if (!ok) bad++;
    console.log((ok ? 'OK    ' : 'FAIL  ') + kind + (i ? ' (고친 화면)' : ' (심은 화면)') + (ok ? '' : ' — 기대 [' + want + '] 실제 [' + got + ']'));
    await page.close();
  }
  return bad;
}

(async () => {
  if (self) {
    const browser = await chromium.launch(process.env.GGC_CHROME ? { executablePath: process.env.GGC_CHROME } : {});
    const bad = await selfCheck(browser).finally(() => browser.close());
    process.exit(bad ? 1 : 0);
  }
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch(process.env.GGC_CHROME ? { executablePath: process.env.GGC_CHROME } : {});
  const results = [];
  try {
    const queue = targets.flatMap(t => sizes.map(size => [t, size]));   // 화면마다 창이 따로라 나란히 재도 결과가 같다
    const work = async ([t, [width, height]]) => {
      const url = toUrl(t), page = await browser.newPage({ viewport: { width, height } }), errors = [];
      page.on('pageerror', e => errors.push(e.message));
      page.on('console', m => m.type() === 'error' && errors.push(m.text()));
      const res = await page.goto(url, { waitUntil: 'load' });
      if (res && res.status() >= 400) errors.push('HTTP ' + res.status());
      await page.evaluate(() => document.fonts.ready);
      const shot = nameOf(url) + '-' + width + '.png';
      await page.screenshot({ path: path.join(out, shot) });
      const found = await page.evaluate(measure);
      if (errors.length) found.콘솔 = errors;
      results.push({ page: t, width, shot, found });
      await page.close();
    };
    await Promise.all([1, 2, 3].map(async () => { while (queue.length) await work(queue.shift()); }));
    results.sort((a, b) => targets.indexOf(a.page) - targets.indexOf(b.page) || a.width - b.width);
  } finally { await browser.close(); }
  fs.writeFileSync(path.join(out, 'visual-check.json'), JSON.stringify(results, null, 2) + '\n');
  let bad = 0;
  for (const r of results) {
    const n = Object.values(r.found).flat().length; bad += n;
    console.log((n ? 'FAIL  ' : 'OK    ') + r.page + '  ' + r.width);
    for (const [k, v] of Object.entries(r.found)) { v.slice(0, 5).forEach(x => console.log('        ' + k + '  ' + x)); if (v.length > 5) console.log('        ' + k + '  … 외 ' + (v.length - 5)); }
  }
  console.log(`\n화면 ${targets.length} × 폭 ${sizes.length} · 결함 ${bad} · 그림 ${path.resolve(out)}`);
  process.exit(bad ? 1 : 0);
})();
