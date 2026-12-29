# -*- coding: utf-8 -*-
"""build-standalone.py — 갤러리 9쪽을 **자기완결 단일 HTML** 로 합친다.

왜 필요한가 — `design/examples/` 는 정본을 상대경로로 링크하고 파일이 열두 개라,
"링크 하나로 열어 보게 해 달라" 는 요청에 답할 수 없다. 이 스크립트가 정본 CSS·JS·
브랜드 자산을 인라인하고 5쪽을 한 파일에 담아, 어디에 올려도 그대로 열리게 한다.
외부 요청이 0 이라 망분리 환경과 오프라인에서도 그대로 뜬다.

⚠ **이것은 사본이다.** 갤러리가 지키는 "사본을 두지 않는다" 와 정면으로 부딪친다.
   그래서 **손으로 만들지 않고 생성한다.** 정본이 바뀌면 다시 생성해야 하고,
   낡았는지는 `--check` 와 `check_design.py --canon` 이 본다.
   `examples-standalone.html` 을 직접 고치지 말 것.

의존성 0 — 표준 라이브러리만 쓴다.

    python design/examples/build-standalone.py           생성
    python design/examples/build-standalone.py --check   낡았는지만 (다르면 exit 1)
"""
import base64
import io
import json
import os
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
DESIGN = os.path.normpath(os.path.join(HERE, ".."))
OUT = os.path.join(HERE, "examples-standalone.html")
SEARCH = os.path.join(HERE, "search-index.js")

# 키 · 파일 · LNB 라벨 · GNB 서비스명 (각 쪽의 .svc 를 그대로 옮긴다)
PAGES = [
    ("index",      "index.html",      "개요",               "공통 디자인 시스템"),
    ("tokens",     "tokens.html",     "토큰 · 팔레트",       "공통 디자인 시스템"),
    ("components", "components.html", "컴포넌트 카탈로그",    "공통 디자인 시스템"),
    ("forms",      "components-forms.html",   "폼 컨트롤",            "공통 디자인 시스템"),
    ("nav",        "components-nav.html",     "내비게이션 · 탭",       "공통 디자인 시스템"),
    ("overlay",    "components-overlay.html", "오버레이 · 상태 · 본문", "공통 디자인 시스템"),
    ("dashboard",  "dashboard.html",  "대시보드",       "의정지원 플랫폼"),
    ("explore",    "explore.html",    "의안 목록",      "의안관리"),
    ("workbench",  "workbench.html",  "주간 보고",      "주간 업무 보고"),
    ("operate",    "operate.html",    "실시간 회의",    "회의 실시간 자막"),
    ("process",    "process.html",    "발언 영상 추출", "회의 실시간 자막"),
    ("wizard",     "wizard.html",     "조례 초안 작성", "의안관리"),
    ("login",      "login.html",      "QR 로그인",      "공통 디자인 시스템"),
    ("less",       "less.html",       "덜어내기",       "공통 디자인 시스템"),
]

MAIN_RE = re.compile(r"<main\b([^>]*)>(.*)</main>", re.S)
# 쪽 전용 <style>(head 안)과 인라인 <script>(src 없는 것) — 합본에 그대로 실어 나른다.
# 클래스 이름이 쪽마다 고유(ex-qr- · lx- · op-)라 한 문서에 모아도 부딪히지 않는다(2026-10-18 — 그 전에는 login 의 격자가 합본에서 빠져 있었다).
HEAD_RE = re.compile(r"<head>(.*?)</head>", re.S)
STYLE_RE = re.compile(r"<style>(.*?)</style>", re.S)
INLINE_JS_RE = re.compile(r"<script>(.*?)</script>", re.S)
CLASS_RE = re.compile(r'class="([^"]*)"')
# 갤러리 검색의 목록 — 손으로 적지 않고 메뉴 · 유형 그림 · 부품과 토큰 쪽의 절 제목에서 읽는다
PARTS = ("components.html", "components-forms.html", "components-nav.html", "components-overlay.html", "tokens.html")

# 원본 index.html 의 "이 페이지가 예제다" 문단은 **상대경로 링크**를 근거로 삼는다.
# 합본은 인라인이라 그 말이 더 이상 참이 아니다. 페이지가 거짓말하게 두지 않는다.
CLAIM_OLD = """        <code>../ggc-tokens.css</code> 와 <code>../ggc-components.css</code> 를
        <b>상대경로로 직접</b> 링크해 그린다."""
CLAIM_NEW = """        <code>ggc-tokens.css</code> 와 <code>ggc-components.css</code> 로만 그린다."""

STANDALONE_NOTE = """
      <div class="ex-note ex-note--warn">
        <p><b>이 파일은 생성물이다.</b> 업무 갤러리 전 쪽과 정본 CSS·JS·브랜드 자산을
        한 파일로 합친 것이고, <code>design/examples/build-standalone.py</code> 가
        정본에서 다시 만든다. <b>직접 고치지 말 것</b> — 다음 생성에서 덮어써진다.</p>
        <p>저장소의 원본 갤러리는 정본을 <b>상대경로로 직접 링크</b>해 사본을 두지 않는다.
        이 합본만 예외이며, 링크 하나로 열어 보기 위한 것이다.
        낡았는지는 <code>--check</code> 와 <code>check_design.py --canon</code> 이 본다.</p>
      </div>
"""


def read(p):
    return io.open(p, encoding="utf-8").read()


def inline_js(src):
    return src.replace("</script", "<\\/script")


def data_uri(path, mime):
    with open(path, "rb") as fh:
        return "data:%s;base64,%s" % (mime, base64.b64encode(fh.read()).decode())


def rows(name):
    return [l.split("\t") for l in read(os.path.join(DESIGN, name)).splitlines() if l and not l.startswith("#")]


def search_items():
    """t 이름 · p 어디 · u 주소 · k 함께 찾을 말(클래스 · 토큰 이름 · 인벤토리의 이름)."""
    index, items, label = read(os.path.join(HERE, "index.html")), [], {}
    names = {r[4].split("/")[-1]: r[1] for r in rows("templates.tsv") if "/public/" not in r[4]}
    group = ""
    for g, href, text in re.findall(r'<div class="ggc-lnb-group">([^<]*)|<a class="ggc-lnb-item" href="([^"]*)".*?<span class="label">([^<]*)', index):
        if g:
            group = g
            continue
        label[href] = text
        items.append({"t": text, "p": group, "u": href, "k": "" if href in PARTS else names.get(href, "")})
    looks = re.findall(r'<a href="(looks/[^"]*)"><img [^>]*alt="([^"]*)"', index)
    assert len(looks) == 4, "index.html 에서 디자인 유형 넷을 읽지 못했다"
    items += [{"t": alt, "p": "디자인 유형", "u": href, "k": ""} for href, alt in looks]
    parts = [(set(re.findall(r"\.ggc-[\w-]+", r[2])), r[0] + " " + r[1]) for r in rows("components.tsv")]
    for fn in PARTS:
        for sec in re.split(r'(?=<section class="ex-section")', MAIN_RE.search(read(os.path.join(HERE, fn))).group(2))[1:]:
            m = re.match(r'<section class="ex-section" id="([\w-]+)">\s*<h2>(.*?)</h2>', sec, re.S)
            assert m, "%s: 절에 id 가 없다 — 검색이 데려갈 자리가 없다: %s" % (fn, sec[:120])
            title, cls = m.group(2).split("<span")[0].strip(), re.findall(r"\.ggc-[\w-]+", m.group(2))
            keys = cls + [k for have, k in parts if have & set(cls)] if fn != "tokens.html" else sorted(set(re.findall(r'data-token="(--ggc-[\w-]+)"', sec)))
            items.append({"t": title, "p": label[fn], "u": "%s#%s" % (fn, m.group(1)), "k": " ".join(keys)})
    return items


def search_js(items):
    return ("/* Generated by build-standalone.py. Do not edit. */\nwindow.GGC_SEARCH = [\n"
            + ",\n".join(json.dumps(i, ensure_ascii=False) for i in items) + "\n];\n")


def build():
    mark = data_uri(os.path.join(DESIGN, "brand", "dist", "assembly-mark.png"),
                    "image/png")

    # --- 각 쪽의 <main> 만 떼어 온다 -----------------------------------------
    mains, claim_hits = [], 0
    page_css, page_js = [], []
    for key, fn, _label, _svc in PAGES:
        src = read(os.path.join(HERE, fn))
        if key == "index":
            assert CLAIM_OLD in src, (
                "index.html 의 '상대경로로 직접 링크' 문단을 찾지 못했다. "
                "원문이 바뀌었으면 CLAIM_OLD 를 맞춰야 한다 — "
                "그러지 않으면 합본이 사실이 아닌 말을 하게 된다.")
            src = src.replace(CLAIM_OLD, CLAIM_NEW, 1)
            claim_hits += 1
            # 유형 견본(looks/)은 합본에 없다 — 그리로 가는 그림도 뺀다
            src = re.sub(r"\s*<!-- standalone:skip -->.*?<!-- /standalone:skip -->", "", src, flags=re.S)
        m = MAIN_RE.search(src)
        assert m, "%s: <main> 을 찾지 못했다" % fn
        head = HEAD_RE.search(src)
        for css in STYLE_RE.findall(head.group(1) if head else ""):
            page_css.append("/* ---- design/examples/%s (쪽 전용) ---- */\n%s" % (fn, css.strip()))
        for js in INLINE_JS_RE.findall(src[m.end():]):
            page_js.append("/* ---- design/examples/%s (쪽 전용) ---- */\n%s" % (fn, js.strip()))
        cm = CLASS_RE.search(m.group(1))
        cls = cm.group(1) if cm else "ggc-shell-main"
        body = m.group(2)
        # 각 쪽의 h1 은 id="page-title" — 합본은 main 이 여럿이라 쪽별로 id 를 나눈다(중복 id 금지)
        body = body.replace(' id="page-title"', ' id="page-title-%s"' % key)
        if key == "index":
            body = STANDALONE_NOTE + body
        # 쪽 사이 이동을 해시로 바꾼다
        for k2, fn2, _l, _s in PAGES:
            body = body.replace('href="%s"' % fn2, 'href="#%s"' % k2)
        mains.append((key, cls, body))
    assert claim_hits == 1, "index.html 문단 치환 실패"

    # LNB 항목 아이콘 — 낱장 갤러리와 같은 lucide 심볼(v3.0). 스프라이트는 @@ICONS@@ 로 인라인된다
    ICONS = {"index": "house", "tokens": "sliders-horizontal", "components": "columns-3", "forms": "square-check",
             "nav": "list", "overlay": "message-square", "dashboard": "layout-dashboard", "explore": "table-2",
             "wizard": "file-text", "process": "download", "login": "qr-code", "less": "eye-off", "operate": "circle-dot",
             "workbench": "panel-left"}
    lnb_rows = []
    for key, _fn, label, _svc in PAGES:
        if key == "dashboard":
            lnb_rows.append('      <div class="ggc-lnb-divider"></div>')
            lnb_rows.append('      <div class="ggc-lnb-group">업무 화면</div>')
        lnb_rows.append(
            '      <a class="ggc-lnb-item" href="#%s" data-page="%s">'
            '<svg class="ggc-icon" aria-hidden="true"><use href="#i-%s"/></svg><span class="label">%s</span></a>'
            % (key, key, ICONS.get(key, "circle"), label))

    mains_html = "\n".join(
        '      <main class="%s" data-page="%s" aria-labelledby="page-title-%s"%s>%s</main>'
        % (cls, key, key, "" if key == "index" else " hidden", body)
        for key, cls, body in mains)

    # 인라인 아이콘 스프라이트 — 각 쪽의 <body> 첫 줄(build-icons.py 생성물)에서 한 번만 가져온다
    ib = re.search(r"<!-- ggc-icons:begin[^>]*-->.*?<!-- ggc-icons:end -->", read(os.path.join(HERE, "index.html")), re.S)
    assert ib, "index.html 에 인라인 아이콘 스프라이트가 없다 — python design/build-icons.py"
    icons_block = ib.group(0)
    svc_map = "{" + ", ".join('%s: "%s"' % (k, s) for k, _f, _l, s in PAGES) + "}"
    # 휴대폰 머리의 화면 이름(.ggc-gnb-now) — 쪽마다 바뀐다
    now_map = "{" + ", ".join('%s: "%s"' % (k, label) for k, _f, label, _s in PAGES) + "}"

    # ⚠ %-포맷도 str.format 도 쓰지 않는다 — 인라인되는 CSS 에 `100%` 와 `{` 가
    #   가득해서 둘 다 그 자리에서 깨진다. 고유 표식을 넣고 replace 로 채운다.
    # 합본에 없는 쪽(유형 견본 · 공통 값 고치기 · 대민)은 찾아지지 않게 하고, 주소는 해시로 바꾼다
    keys = {fn: k for k, fn, _l, _s in PAGES}
    found = [dict(i, u="#" + (i["u"].split("#")[1] if "#" in i["u"] else keys[i["u"]]))
             for i in search_items() if i["u"].split("#")[0] in keys]

    slots = {
        "@@TOKENS@@": read(os.path.join(DESIGN, "ggc-tokens.css")),
        "@@COMPONENTS@@": read(os.path.join(DESIGN, "ggc-components.css")),
        "@@EXAMPLES_CSS@@": read(os.path.join(HERE, "examples.css")).replace(
            '@import url("gallery-fonts.css");',
            read(os.path.join(DESIGN, "ggc-fonts.css")).replace(
                './PretendardGOVVariable.subset.woff2',
                data_uri(os.path.join(DESIGN, "fonts", "PretendardGOVVariable.subset.woff2"), 'font/woff2'))),
        # 인라인 <script> 는 본문 속 "</script" 에서 끝난다 — behaviors.js 주석의 사용 예가 그것을 담고 있어
        # 합본에서 동작 스크립트 전체가 SyntaxError 로 죽어 있었다. 정본을 고치지 않고 인라인할 때만 이스케이프한다.
        "@@BEHAVIORS_JS@@": inline_js(read(os.path.join(DESIGN, "ggc-behaviors.js"))),
        "@@EXAMPLES_JS@@": inline_js(search_js(found) + read(os.path.join(HERE, "examples.js"))),
        "@@PAGE_CSS@@": "\n".join(page_css),
        "@@PAGE_JS@@": inline_js("\n".join(page_js)),
        "@@MARK@@": mark,
        "@@LNB@@": "\n".join(lnb_rows),
        "@@MAINS@@": mains_html,
        "@@SVCMAP@@": svc_map,
        "@@NOWMAP@@": now_map,
        "@@ICONS@@": icons_block,
    }
    html = SHELL
    for k, v in slots.items():
        assert k in html, "표식이 템플릿에 없다: " + k
        html = html.replace(k, v, 1)
    left = re.findall(r"@@[A-Z_]+@@", html)
    assert not left, "치환되지 않은 표식: %s" % left
    return html


SHELL = """<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>경기도의회 디자인 시스템</title>
<!-- =============================================================================
  생성물이다. design/examples/build-standalone.py 가 정본에서 만든다.
  직접 고치지 말 것 — 다음 생성에서 덮어써진다.

  담긴 것: ggc-tokens.css v2.0 · ggc-components.css v2.0 · ggc-behaviors.js ·
  examples.css · examples.js · 의회 마크(data URI) · 업무 갤러리 전 쪽의 본문과 쪽 전용 스타일·스크립트.
  외부 요청 0 — 망분리 환경과 오프라인에서도 그대로 열린다.

  <meta charset> 은 head 첫머리에 둔다. 표준 모드와 모바일 viewport를 선언해
  휴대폰에서도 실제 화면 폭에 맞게 배치한다.
============================================================================= -->
<style>
/* ---- design/ggc-tokens.css (정본) ---------------------------------------- */
@@TOKENS@@
/* ---- design/ggc-components.css (정본) ------------------------------------ */
@@COMPONENTS@@
/* ---- design/examples/examples.css (갤러리 전용) -------------------------- */
@@EXAMPLES_CSS@@
/* ---- 쪽 전용 스타일 (각 쪽 head 의 <style>) ------------------------------- */
@@PAGE_CSS@@
/* ---- 합본 전용 ------------------------------------------------------------
 * 이 디자인은 **단일 라이트 세계로 확정**돼 있다 — 계약이 다크모드를 비범위로 뒀고,
 * 고대비는 팔레트를 하나 더 만드는 대신 forced-colors·prefers-contrast 로 대응한다
 * (토큰 파일 참조). 그래서 테마 토글을 두지 않되, **배경과 글자색을 명시**해
 * 어떤 호스트 위에 얹혀도 그대로 서게 한다. */
body {
  background: var(--ggc-bg);
  color: var(--ggc-text);
  font-family: var(--ggc-font);
}
[hidden] { display: none !important; }
</style>
</head>
<body>

<a class="ggc-skip-link" href="#main">본문 바로가기</a>
@@ICONS@@

<div class="ggc-shell ggc-shell--work">

  <div class="ggc-utility-bar">
    <div class="inner">
      <a class="brand" href="#index">경기도의회 업무플랫폼</a>
      <nav>
        <span class="label">통합서비스</span>
        <a class="active" href="#index">디자인 시스템</a>
        <span class="disabled">의정지원</span>
        <span class="disabled">표창관리</span>
        <span class="disabled">실시간 자막</span>
      </nav>
    </div>
  </div>

  <header class="ggc-gnb">
    <a class="ggc-gnb-brand" href="#index">
      <img src="@@MARK@@" alt="">
      <span class="ggc-gnb-title">
        <span class="org">경기도의회</span>
        <span class="svc" id="svc">공통 디자인 시스템</span>
      </span>
    </a>
    <strong class="ggc-gnb-now" id="gnb-now" aria-hidden="true">개요</strong>
    <span class="ggc-gnb-spacer"></span>
    <div class="ggc-search">
      <svg class="ggc-icon" aria-hidden="true"><use href="#i-search"/></svg>
      <label for="q" class="ex-sr">예제 검색</label>
      <input id="q" type="search" data-gallery-search placeholder="예제 검색">
    </div>
    <button class="ggc-icon-btn" type="button" aria-label="알림 3건">
      <svg class="ggc-icon" aria-hidden="true"><use href="#i-bell"/></svg>
    </button>
  </header>

  <div class="ggc-shell-body">
    <nav class="ggc-lnb ggc-scroll" aria-label="예제 목록" data-ggc-lnb-collapse="hide">
      <div class="ggc-lnb-group">갤러리</div>
@@LNB@@
    </nav>

@@MAINS@@
  </div>
</div>

<script>
/* ---- design/ggc-behaviors.js (정본) ------------------------------------- */
@@BEHAVIORS_JS@@
</script>
<script>
@@EXAMPLES_JS@@
</script>
<script>
@@PAGE_JS@@
</script>
<script>
/* 쪽 전환 — 합본 전용. 원본 갤러리는 파일이 나뉘어 있어 이 코드가 없다. */
(function () {
  "use strict";
  var SVC = @@SVCMAP@@, NOW = @@NOWMAP@@;
  var mains = document.querySelectorAll("main[data-page]");
  var items = document.querySelectorAll(".ggc-lnb-item[data-page]");
  var svc = document.getElementById("svc");
  var now = document.getElementById("gnb-now");

  function show(key) {
    if (!Object.prototype.hasOwnProperty.call(SVC, key)) key = "index";
    mains.forEach(function (m) {
      var on = m.getAttribute("data-page") === key;
      m.hidden = !on;
      /* '본문 바로가기' 가 항상 **보이는** 본문으로 가게 한다 */
      if (on) { m.id = "main"; } else { m.removeAttribute("id"); }
    });
    items.forEach(function (a) {
      if (a.getAttribute("data-page") === key) {
        a.setAttribute("aria-current", "page");
      } else {
        a.removeAttribute("aria-current");
      }
    });
    svc.textContent = SVC[key];
    now.textContent = NOW[key];
  }

  /* 해시는 쪽 이름이거나 쪽 안의 절(#s-btn)이다 — 절이면 그 쪽을 열고 절로 간다 */
  function fromHash() {
    var id = (location.hash || "#index").slice(1), at = SVC[id] ? null : document.getElementById(id);
    var page = at && at.closest("main[data-page]");
    show(page ? page.getAttribute("data-page") : id);
    if (page) at.scrollIntoView(); else window.scrollTo(0, 0);
  }

  window.addEventListener("hashchange", fromHash);
  fromHash();
})();
</script>
</body>
</html>
"""


def main():
    html = build()
    check = "--check" in sys.argv
    # Canonical font declaration with only the gallery-relative asset URL adapted.
    font_path = os.path.join(HERE, 'gallery-fonts.css')
    font_css = '/* Generated by build-standalone.py. Do not edit. */\n' + read(os.path.join(DESIGN, 'ggc-fonts.css')).replace(
        './PretendardGOVVariable.subset.woff2', '../fonts/PretendardGOVVariable.subset.woff2')
    if not os.path.exists(font_path) or read(font_path) != font_css:
        if check:
            print('FAIL  gallery-fonts.css is stale')
            return 1
        io.open(font_path, 'w', encoding='utf-8', newline='\n').write(font_css)
    search = search_js(search_items())
    if not os.path.exists(SEARCH) or read(SEARCH) != search:
        if check:
            print('FAIL  search-index.js is stale')
            return 1
        io.open(SEARCH, 'w', encoding='utf-8', newline='\n').write(search)
    cur = read(OUT) if os.path.exists(OUT) else None
    rel = os.path.relpath(OUT, os.path.join(DESIGN, ".."))
    if cur == html:
        print("OK    %s 가 정본과 일치한다." % rel)
        return 0
    if check:
        print("FAIL  %s 가 정본보다 낡았다." % rel)
        print("      python design/examples/build-standalone.py 로 다시 생성할 것.")
        return 1
    io.open(OUT, "w", encoding="utf-8", newline="\n").write(html)
    print("생성  %s  (%.0f KB)" % (rel, len(html.encode("utf-8")) / 1024))
    return 0


if __name__ == "__main__":
    sys.exit(main())
