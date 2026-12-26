# -*- coding: utf-8 -*-
"""build-shots.py — 갤러리 실물을 헤드리스 Chrome 으로 찍어 README 미리보기 PNG 를 **생성**한다.

왜 필요한가 — GitHub 웹은 HTML 을 렌더하지 않는다. 저장소에 들어온 사람이 아무것도
내려받지 않고 "컴포넌트가 어떻게 생겼나" 를 보려면 README 안에서 렌더되는 이미지가
필요하다. 팔레트는 SVG 로 만들 수 있었지만(build-preview.py) 컴포넌트는 CSS 가 그리는
것이라 **브라우저가 렌더한 그림**이어야 정본과 같다.

왜 생성물인가 — 손으로 찍은 스크린샷은 그 순간 정본과 갈라진다(어느 판을 찍었는지
아무도 모른다). 그래서 이 스크립트가 정본 CSS·JS·갤러리 쪽을 **입력 해시**로 묶어
`shots/manifest.json` 에 적고, 입력이 바뀌면 `--check` 가 낡았다고 판정한다.
PNG 픽셀은 환경(글꼴 렌더러)마다 조금씩 달라 바이트 비교를 하지 않는다 — 해시가 기준이다.
**`shots/*.png` 를 직접 고치거나 다른 도구로 찍어 넣지 말 것.**

의존성 — `--check` 는 표준 라이브러리만 쓴다(CI 가 그것만 돈다).
생성에는 node + playwright(-core) + Chromium 이 필요하다(CLAUDE.md 의 브라우저 실측 환경과 같다).

    python design/examples/build-shots.py           생성 (node · playwright · Chrome 필요)
    python design/examples/build-shots.py --check   낡았는지만 (다르면 exit 1 · Chrome 불필요)

    환경변수  GGC_CHROME=<chrome 실행파일>   playwright 번들 대신 쓸 브라우저 (선택)
"""
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
DESIGN = os.path.normpath(os.path.join(HERE, ".."))
ROOT = os.path.normpath(os.path.join(DESIGN, ".."))
OUT_DIR = os.path.join(HERE, "shots")
MANIFEST = os.path.join(OUT_DIR, "manifest.json")

# 무엇을 찍을지만 여기서 정한다. **모양은 전부 정본과 갤러리에서 온다.**
#   key · 갤러리 쪽 · 잘라낼 요소(없으면 뷰포트 전체) · 뷰포트 폭×높이 · README 캡션
SHOTS = [
    # 실물 화면 — 셸이 붙은 모습
    ("screen-dashboard", "dashboard.html", None,          (1440, 720), "대시보드 — 지금 할 일 하나를 크게 · 숫자는 한 줄"),
    ("screen-explore",   "explore.html",   None,          (1440, 900), "의안 목록 — 거르기 · 찾기 · 정렬이 한 줄, 표 15행"),
    ("screen-wizard",    "wizard.html",    None,          (1440, 640), "조례 초안 — 지금 단계만"),
    ("screen-public",    "public/index.html", None,       (1440, 720), "대민 셸 — 마스트헤드 · 헤더 · 주 메뉴 (KRDS 패턴)"),
    ("mobile-dashboard", "dashboard.html", None,          (390, 844), "휴대폰 대시보드"),
    ("mobile-explore",   "explore.html", None,            (390, 844), "휴대폰 의안 목록"),
    ("mobile-wizard",    "wizard.html", None,             (390, 844), "휴대폰 조례 초안"),
    ("screen-less-before", "less.html?state=before&annot=on", "#lx-screen", (1440, 900), "덜어내기 전 — 사용자가 빼라고 한 군더더기(번호는 표와 짝)"),
    ("screen-less-after",  "less.html?state=after",           "#lx-screen", (1440, 900), "덜어내기 후 — 같은 자료 · 같은 일 · 기능은 그대로"),
    ("screen-operate",     "operate.html",                    None, (1440, 900), "실시간 회의 — 영상 · 지금 발언 · 지난 자막이 한 장에"),
    ("screen-process",     "process.html",                    None, (1440, 900), "발언 영상 추출 — 고르고, 확인하고, 맨 아래에서 실행"),
    ("screen-workbench",   "workbench.html",                  None, (1440, 900), "주간 보고 — 목록과 문서, 문서가 세로 전부를 쓴다"),
    ("mobile-solo",        "public/solo.html",                None,         (390, 844),  "휴대폰 1인 링크 화면(v3.2) — 한 화면 작성 · 바닥 띠(진행 · 다음 칸)"),
    # 컴포넌트 — 갤러리 데모 상자를 그대로 잘라낸다
    ("gnb-page",   "components-nav.html",     "#d-gnbpage",   (1440, 900), "GNB 경로부 `.ggc-gnb-page` (브레드크럼 — 제목은 본문)"),
    ("page-head",  "components-nav.html",     "#d-head",      (1440, 900), "페이지 헤더 `.ggc-page-head` — 기본형(제목 보임) · 설명과 주 단추는 필요할 때만"),
    ("buttons",    "components.html",         "#d-btn",       (1440, 900), "버튼 `.ggc-btn`"),
    ("badges",     "components.html",         "#d-badge",     (1440, 900), "배지 · 태그 `.ggc-badge` `.ggc-tag`"),
    ("cards",      "components.html",         "#d-card",      (1440, 900), "카드 `.ggc-card`"),
    ("stats",      "components.html",         "#d-stat",      (1440, 900), "통계 타일 `.ggc-stat`"),
    ("table",      "components.html",         "#d-table",     (1440, 900), "표 `.ggc-table`"),
    ("wizard",     "components.html",         "#d-wiz",       (1440, 900), "위저드 `.ggc-wizard`"),
    ("states",     "components.html",         "#d-states",    (1440, 900), "빈 상태 · 오류 · 로딩"),
    ("filter",     "components-forms.html",   "#d-filter",    (1440, 900), "Explore 필터 스트립 (조립)"),
    ("checks",     "components-forms.html",   "#d-check",     (1440, 900), "체크박스 · 라디오 `.ggc-check` `.ggc-radio`"),
    ("tabs",       "components-nav.html",     "#d-tabs-card", (1440, 900), "탭 `.ggc-tabs`"),
    ("pagination", "components-nav.html",     "#d-pg",        (1440, 900), "페이지네이션 `.ggc-pagination`"),
    ("alerts",     "components-overlay.html", "#d-alert",     (1440, 900), "알림 · 콜아웃 `.ggc-alert`"),
]

# README 첫머리의 「그림으로 고르기」 카드 — 실제 화면을 찍어 이름표와 함께 한 장으로 모은다.
#   key · 이름 · 언제 · 화면들(갤러리 쪽, 폭×높이) · 대체 글
#   화면이 셋이면 유형 카드(PC 목록 위 · PC 처리와 휴대폰 아래), 하나면 화면 카드. `쪽#id` 는 그 요소만.
PC, PHONE = (1280, 800), (390, 700)
PICKS = [
    ("pick-1", "1 기본형", "여러 업무를 오갈 때",
     [("looks/list.html", PC), ("looks/task.html", PC), ("looks/status.html", PHONE)],
     "1번 기본형 — 왼쪽 메뉴, 흰 바탕, 상자로 나눈 화면"),
    ("pick-2", "2 넓은 표형", "여러 건을 견줄 때",
     [("looks/list.html?look=wide", PC), ("looks/task.html?look=wide", PC), ("looks/status.html?look=wide", PHONE)],
     "2번 넓은 표형 — 남색 상단 줄 안에 메뉴, 화면 끝까지 이어지는 표"),
    ("pick-3", "3 한 건 집중형", "한 건씩 끝낼 때",
     [("looks/list.html?look=single", PC), ("looks/task.html?look=single", PC), ("looks/status.html?look=single", PHONE)],
     "3번 한 건 집중형 — 가운데 흰 종이 한 장, 큰 글자와 단추"),
    ("pick-4", "4 나란히형", "훑으며 바로 볼 때",
     [("looks/list.html?look=panes", PC), ("looks/task.html?look=panes", PC), ("looks/status.html?look=panes", PHONE)],
     "4번 나란히형 — 왼쪽 아이콘 메뉴, 옅은 바탕 위에 나란히 놓인 흰 판 둘"),
    ("pick-dashboard", "현황", "오늘 할 일부터", [("dashboard.html", PC)], "현황 화면 — 숫자 한 줄과 내 할 일"),
    ("pick-explore", "목록", "찾고 고르기", [("explore.html", PC)], "목록 화면 — 거르기 · 찾기 · 정렬 한 줄과 표"),
    ("pick-workbench", "목록과 문서", "읽고 처리하기", [("workbench.html", PC)], "목록과 문서 화면 — 왼쪽 목록, 오른쪽 문서"),
    ("pick-process", "반복 처리", "여럿 골라 한 번에", [("process.html", PC)], "반복 처리 화면 — 고르고 확인하고 실행"),
    ("pick-wizard", "단계 입력", "차례로 채우기", [("wizard.html", PC)], "단계 입력 화면 — 지금 단계만"),
    ("pick-operate", "실시간", "회의 보면서", [("operate.html", PC)], "실시간 화면 — 영상과 지금 발언, 지난 자막"),
    ("pick-login", "로그인", "QR 로 들어오기", [("login.html#d-login", PC)], "로그인 화면 — QR 과 아이디"),
    ("pick-solo", "휴대폰 링크", "서명 · 응답 한 가지", [("public/solo.html", PHONE)], "휴대폰 링크 화면 — 서명 한 가지만"),
    ("pick-public", "도민 화면", "밖에 공개", [("public/index.html", PC)], "도민 화면 — 공개 누리집"),
]

# 입력 해시에 들어가는 정본·갤러리 파일 — 이 중 하나라도 바뀌면 낡은 것이다.
SOURCES = [
    "design/ggc-tokens.css", "design/ggc-components.css", "design/ggc-public.css",
    "design/ggc-behaviors.js", "design/ggc-fonts.css", "design/examples/examples.css",
    "design/examples/examples.js", "design/examples/build-shots.py",
    "design/examples/gallery-fonts.css", "design/fonts/PretendardGOVVariable.subset.woff2",
    "design/ggc-looks.css", "design/examples/looks/looks.css", "design/examples/looks/looks.js",
] + sorted({"design/examples/" + page.split("?")[0] for page in
            [s[1] for s in SHOTS] + [page.split("#")[0] for p in PICKS for page, _vp in p[3]]})
KEYS = [s[0] for s in SHOTS] + [p[0] for p in PICKS]

DPR = 2  # README 에서 절반 폭으로 보이므로 2배로 찍어야 글자가 선명하다


def sha_sources():
    h = hashlib.sha256()
    for rel in SOURCES:
        with open(os.path.join(ROOT, rel), "rb") as fh:
            h.update(rel.encode("utf-8") + b"\0" + fh.read() + b"\0")
    return h.hexdigest()


def read_manifest():
    if not os.path.exists(MANIFEST):
        return None
    with io.open(MANIFEST, encoding="utf-8") as fh:
        return json.load(fh)


def check():
    m = read_manifest()
    missing = [k for k in KEYS if not os.path.exists(os.path.join(OUT_DIR, k + ".png"))]
    if m is None or missing:
        print("FAIL  design/examples/shots/ 가 없거나 비었다 (%s)." % (", ".join(missing) or "manifest"))
        return 1
    if m.get("sha256") != sha_sources() or KEYS != m.get("shots"):
        print("FAIL  design/examples/shots/ 가 정본보다 낡았다.")
        print("      python design/examples/build-shots.py 로 다시 생성할 것 (node · playwright · Chrome).")
        return 1
    print("OK    design/examples/shots/ 가 정본과 일치한다 (%d장)." % len(KEYS))
    return 0


# 촬영은 node 가 한다 — 값·선택자는 위 SHOTS 를 JSON 으로 넘긴다. 여기엔 모양이 없다.
NODE_JS = r"""
const fs = require("fs"), path = require("path");
const [,, specPath] = process.argv;
const spec = JSON.parse(fs.readFileSync(specPath, "utf8"));
function load() {
  const cands = ["playwright-core", "playwright"];
  const roots = [spec.root];
  try { roots.push(require("child_process").execSync("npm root -g", { encoding: "utf8" }).trim()); } catch (e) {}
  for (const r of roots) for (const c of cands) {
    try { return require(require.resolve(c, { paths: [r] })); } catch (e) {}
  }
  throw new Error("playwright(-core) 를 찾지 못했다 — npm i -g playwright-core 또는 저장소에 설치");
}
(async () => {
  const { chromium } = load();
  const opts = {}; if (process.env.GGC_CHROME) opts.executablePath = process.env.GGC_CHROME;
  const browser = await chromium.launch(opts);
  const queue = [...spec.shots];   // 쪽마다 창이 따로라 셋씩 나란히 찍어도 결과가 같다
  const shoot = async s => {
    const ctx = await browser.newContext({ viewport: { width: s.w, height: s.h }, deviceScaleFactor: s.dpr || spec.dpr });
    const page = await ctx.newPage();
    const errs = []; page.on("pageerror", e => errs.push(String(e)));
    await page.goto("file://" + path.join(spec.examples, s.page), { waitUntil: "load" });
    await page.evaluate(() => document.fonts.ready);
    const out = path.join(s.tmp || spec.out, s.key + ".png");
    if (s.sel) {
      const el = await page.$(s.sel);
      if (!el) throw new Error(s.page + ": " + s.sel + " 을 찾지 못했다");
      await el.scrollIntoViewIfNeeded();
      await el.screenshot({ path: out });
    } else {
      await page.screenshot({ path: out });
    }
    if (errs.length) throw new Error(s.page + ": 콘솔 오류 " + errs.join(" | "));
    if (!s.tmp) console.log("  " + s.key + ".png");
    await ctx.close();
  };
  await Promise.all([1, 2, 3].map(async () => { while (queue.length) await shoot(queue.shift()); }));
  // 고르기 카드 — 위에서 찍은 화면을 이름표와 함께 한 장으로
  const card = await browser.newPage({ viewport: { width: 600, height: 900 } });
  for (const c of spec.cards) {
    await card.goto("file://" + c.html, { waitUntil: "load" });
    await card.evaluate(() => document.fonts.ready);
    await (await card.$(".card")).screenshot({ path: path.join(spec.out, c.key + ".png") });
    console.log("  " + c.key + ".png");
  }
  await browser.close();
})().catch(e => { console.error(String(e)); process.exit(1); });
"""


# 카드의 폭은 540 — README 에서 270 으로 보인다. 색 · 글꼴은 토큰에서 온다.
CARD_HTML = """<!doctype html><html lang="ko"><meta charset="utf-8">
<link rel="stylesheet" href="file://%(here)s/gallery-fonts.css"><link rel="stylesheet" href="file://%(design)s/ggc-tokens.css">
<style>
body { margin: 0; font-family: var(--ggc-font); background: var(--ggc-surface); }
.card { width: 540px; box-sizing: border-box; border: 2px solid var(--ggc-border); background: var(--ggc-surface-inset); }
.name { padding: 14px 20px 16px; background: var(--ggc-surface); border-bottom: 2px solid var(--ggc-border); }
.name b { display: block; font-size: 38px; line-height: 1.3; letter-spacing: -0.02em; color: var(--ggc-text-strong); }
.name span { font-size: 29px; line-height: 1.3; color: var(--ggc-text-muted); }
img { display: block; object-fit: cover; object-position: top; }
.pc { width: 536px; height: 335px; }
.row { display: flex; gap: 2px; border-top: 2px solid var(--ggc-border); background: var(--ggc-border); }
.row .pc { width: 396px; height: 247px; } .row .ph { width: 138px; height: 247px; }
.solo { width: 240px; height: 335px; margin: 0 auto; }
</style><div class="card"><div class="name"><b>%(name)s</b><span>%(when)s</span></div>%(body)s</div></html>"""


def card_html(key, name, when, views):
    img = lambda i, cls: '<img class="%s" src="%s-%d.png" alt="">' % (cls, key, i)
    if len(views) == 3:
        body = img(0, "pc") + '<div class="row">' + img(1, "pc") + img(2, "ph") + "</div>"
    else:
        body = img(0, "solo" if views[0][1] == PHONE else "pc")
    return CARD_HTML % {"here": HERE, "design": DESIGN, "name": name, "when": when, "body": body}


def build():
    if shutil.which("node") is None:
        print("FAIL  node 가 없다 — 생성에는 node + playwright + Chrome 이 필요하다.")
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    spec = {
        "root": ROOT, "examples": HERE, "out": OUT_DIR, "dpr": DPR,
        "shots": [{"key": k, "page": p, "sel": sel, "w": vp[0], "h": vp[1]} for k, p, sel, vp, _c in SHOTS],
    }
    with tempfile.TemporaryDirectory() as td:
        spec["cards"] = []
        for key, name, when, views, _alt in PICKS:
            spec["shots"] += [{"key": "%s-%d" % (key, i), "page": p.split("#")[0], "sel": "#" + p.split("#")[1] if "#" in p else None,
                               "w": vp[0], "h": vp[1], "tmp": td, "dpr": 1} for i, (p, vp) in enumerate(views)]
            html = os.path.join(td, key + ".html")
            io.open(html, "w", encoding="utf-8").write(card_html(key, name, when, views))
            spec["cards"].append({"key": key, "html": html})
        js = os.path.join(td, "shots.js")
        sp = os.path.join(td, "spec.json")
        io.open(js, "w", encoding="utf-8").write(NODE_JS)
        io.open(sp, "w", encoding="utf-8").write(json.dumps(spec))
        r = subprocess.run(["node", js, sp], cwd=ROOT)
        if r.returncode != 0:
            return r.returncode
    # 남은 옛 PNG 는 지운다 — SHOTS 에서 빠진 것이 README 에 남아 있으면 안 된다
    keep = {k + ".png" for k in KEYS} | {"manifest.json"}
    for fn in os.listdir(OUT_DIR):
        if fn not in keep:
            os.remove(os.path.join(OUT_DIR, fn))
    manifest = {
        "_": "생성물이다. design/examples/build-shots.py 가 만든다 — 직접 고치지 말 것.",
        "sha256": sha_sources(),
        "sources": SOURCES,
        "dpr": DPR,
        "shots": KEYS,
        "captions": {**{k: c for k, _p, _s, _v, c in SHOTS}, **{p[0]: p[4] for p in PICKS}},
    }
    io.open(MANIFEST, "w", encoding="utf-8", newline="\n").write(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    total = sum(os.path.getsize(os.path.join(OUT_DIR, k + ".png")) for k in KEYS)
    print("생성  design/examples/shots/  %d장 · %.0f KB" % (len(KEYS), total / 1024))
    return 0


def main():
    if "--check" in sys.argv:
        return check()
    return build()


if __name__ == "__main__":
    sys.exit(main())
