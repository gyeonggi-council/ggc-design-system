# 업무 셸 — `.ggc-utility-bar` · `.ggc-gnb` · `.ggc-lnb` · `.ggc-shell-main` · `.ggc-footer` (v3.0 · 메뉴 v3.2)

구조와 치수는 [guides/layout-shell.md](../guides/layout-shell.md). 여기는 마크업이다 — `design/examples/dashboard.html` · `explore.html` 과 같다.
v3.0(ADR 0010): **브레드크럼은 GNB 경로부에, `<h1>` 은 본문 첫 줄 `.ggc-page-head` 에.** LNB 항목은 lucide 아이콘 + 라벨, 접힘 변형 `.ggc-lnb--icon`.
v3.2.1(2026-10-25): **유틸리티 바(통합서비스 띠)는 기본 숨김**이다 — 마크업은 그대로 둔다(계약 §2).
v3.2([ADR 0014](../decisions/0014-mobile-menu-right-and-shared-rules.md)): **메뉴 단추가 둘로 나뉜다.** PC(>900)는 GNB 맨 앞 접기 단추, 900 이하는 GNB 맨 끝 「전체메뉴」 → 오른쪽 서랍(대민 셸과 같은 자리 · 같은 말).


## 업무 작업 셸 — `.ggc-shell--work`

**새 업무 화면은 이 셸로 시작한다**([ADR 0018](../decisions/0018-work-screen-defaults.md)). `.ggc-shell` 에 클래스 하나를 더한다. 더하지 않은 화면은 그대로다.

```html
<div class="ggc-shell ggc-shell--work">
  <header class="ggc-gnb">
    <a class="ggc-gnb-brand" href="/">…</a>
    <strong class="ggc-gnb-now" aria-hidden="true">의안 목록</strong>   <!-- 휴대폰에서만 보이는 화면 이름 -->
    <span class="ggc-gnb-spacer"></span>
    …검색 · 알림…
  </header>
  <div class="ggc-shell-body">
    <nav class="ggc-lnb ggc-scroll" aria-label="주 메뉴" data-ggc-lnb-collapse="hide">…</nav>
    <main class="ggc-shell-main" id="main" aria-labelledby="page-title">
      <div class="ggc-page-head"><div class="row">
        <div class="lead"><h1 class="ggc-page-title" id="page-title">의안 목록</h1><span class="count" role="status">21건</span></div>
        <div class="actions">…</div>
      </div></div>
```

| 무엇 | 어떻게 |
|---|---|
| 상단 | 한 줄. 마크와 서비스 이름, 검색, 알림. **경로 줄 · 바닥 글이 없다** |
| 제목 줄 | `.lead` 에 이름과 건수 · 범위를 한 줄로. 설명 문장은 두지 않는다 |
| 한 장 화면 | `<main class="ggc-shell-main ggc-shell-main--fill">` — 화면은 움직이지 않고 칸 안에서만 스크롤한다. 작업대 · 실시간 화면. 자식은 `.ggc-toolbar`(위 · 아래)와 `.ggc-split` 또는 `.ggc-fill` |
| 휴대폰 | 화면 이름이 상단 줄로 올라가고 h1 은 눈에서만 숨는다. 전체메뉴는 **세 칸 격자**로 한 화면에 든다 |

`.ggc-gnb-now` 의 글자는 h1 과 같은 말이다. 화면을 옮길 때 함께 바꾼다.

## 마크업 — 기본 셸

```html
<a class="ggc-skip-link" href="#main">본문 바로가기</a>
<!-- 정적 HTML · file:// 이면 <body> 첫 줄에 아이콘 스프라이트 인라인(guides/icons.md) -->
<div class="ggc-shell">
  <div class="ggc-utility-bar">                               <!-- 기본 숨김(v3.2.1) — 마크업은 둔다 -->
    <div class="inner">
      <a class="brand" href="/">경기도의회 업무플랫폼</a>
      <nav>
        <span class="label">통합서비스</span>
        <a class="active" href="/">입법역량지원</a>
        <a href="…">의안처리</a>
        <span class="disabled">의사일정 (내부망)</span>
      </nav>
    </div>
  </div>

  <header class="ggc-gnb">
    <a class="ggc-gnb-brand" href="/">
      <img src="assembly-mark.png" alt="">
      <span class="ggc-gnb-title"><span class="org">경기도의회</span><span class="svc">의안관리</span></span>
    </a>
    <div class="ggc-gnb-page">                                   <!-- 경로부: 브레드크럼만 (v3.0). 홈은 비워 둔다 -->
      <nav class="ggc-breadcrumb" aria-label="현재 경로">
        <ol><li><a href="/">홈</a></li><li><a href="/bills">의안</a></li><li aria-current="page">의안 목록</li></ol>
      </nav>
    </div>
    <div class="ggc-search">
      <svg class="ggc-icon" aria-hidden="true"><use href="#i-search"/></svg>
      <label for="q" class="ggc-sr">의안 · 조례 검색</label><input id="q" type="search" placeholder="의안 · 조례 검색">
    </div>
    <button class="ggc-icon-btn" type="button" aria-label="알림 3건"><svg class="ggc-icon" aria-hidden="true"><use href="#i-bell"/></svg></button>
    <button class="ggc-gnb-menu" type="button" data-ggc-drawer-toggle aria-expanded="false" aria-controls="lnb">
      <svg class="ggc-icon" aria-hidden="true"><use href="#i-menu"/></svg><span>전체메뉴</span>
    </button>                                                 <!-- ≤900 에서만 보인다 · GNB 맨 끝(대민 셸과 같은 자리) -->
  </header>

  <div class="ggc-shell-body">
    <nav class="ggc-lnb ggc-scroll" id="lnb" aria-label="주 메뉴" data-ggc-lnb-collapse="hide">   <!-- v4.1: PC 단추가 메뉴를 숨긴다(없으면 아이콘 줄) -->
      <div class="ggc-lnb-group">의안</div>
      <a class="ggc-lnb-item" href="…" aria-current="page"><svg class="ggc-icon" aria-hidden="true"><use href="#i-layout-dashboard"/></svg><span class="label">대시보드</span></a>
      <a class="ggc-lnb-item" href="…"><svg class="ggc-icon" aria-hidden="true"><use href="#i-table-2"/></svg><span class="label">의안 목록</span></a>
      <div class="ggc-lnb-divider"></div>
      <div class="ggc-lnb-group">관리</div>
      <a class="ggc-lnb-item" href="…"><svg class="ggc-icon" aria-hidden="true"><use href="#i-settings"/></svg><span class="label">설정</span></a>
    </nav>
    <main class="ggc-shell-main ggc-shell-main--wide" id="main" aria-labelledby="page-title">
      <div class="ggc-page-head">                                <!-- 본문 첫 줄: h1 24 + 주 액션 (page-head.md · 설명 줄은 쓰임이 있을 때만, ADR 0012) -->
        <div class="row">
          <div><h1 class="ggc-page-title" id="page-title">의안 목록</h1></div>
          <div class="actions"><button class="ggc-btn ggc-btn--primary" type="button"><svg class="ggc-icon" aria-hidden="true"><use href="#i-plus"/></svg>의안 등록</button></div>
        </div>
      </div>
      …
    </main>
  </div>

  <footer class="ggc-footer"><div class="inner">경기도의회 의회사무처 공간정보화과 · 통합 의정정보시스템</div></footer>
</div>
```

## 부분

| 클래스 | 무엇 |
|---|---|
| `.ggc-utility-bar` `.brand` `nav a.active` `.disabled` | 최상단 띠(토큰 파일 정의) — **기본 숨김**(v3.2.1). 다시 보일 곳만 서비스 CSS 에서 `display` 를 되돌린다. 내부망 전용 시스템은 외부 배포본에서 `span.disabled` + "(내부망)" |
| `.ggc-gnb-brand` `.org` `.svc` | 마크 40px + 기관 + 서비스명. 폭이 LNB 와 같아 세로선이 이어진다. 앞에 접기 단추가 있으면(>900) 폭을 내용에 맞춘다 · 900 이하에서는 왼쪽에 붙고 나머지를 오른쪽으로 민다 |
| `.ggc-gnb-page` | **경로부** — 브레드크럼만. 브랜드 슬롯과 검색 사이(`flex:1 · min-width:0`), 검색은 밀리지 않는다. 마지막 항목만 말줄임. 홈은 비운다. `.ggc-gnb-page-title` 은 폐기 예정(v3.1 삭제) |
| `.ggc-search` | 300×`--ggc-search-h`(36). 아이콘은 스프라이트. ≤600 에서는 알림 단추와 같은 정사각 아이콘으로 접히고, 누르면(`:focus-within`) GNB 폭으로 펼쳐진다 — 스크립트 없음 |
| `.ggc-icon-btn` | `--ggc-control-h`(36) 정사각 아이콘 버튼 — `aria-label` 필수 |
| `[data-ggc-lnb-toggle]` | **PC(>900) 접기 단추** — `.ggc-icon-btn` + lucide `menu`. **GNB 맨 앞.** `aria-label` 「메뉴 접기」/「메뉴 펼치기」(숨김 방식이면 「메뉴 숨기기」/「메뉴 표시」) · `aria-expanded`. 900 이하에서 숨는다. 없으면 behaviors ③ 이 만든다 |
| `.ggc-gnb-menu` `[data-ggc-drawer-toggle]` | **「전체메뉴」 단추**(≤900) — lucide `menu` + 글자 「전체메뉴」. **GNB 맨 끝**(대민 `.action.menu` 와 같은 자리). 글자가 이름이라 `aria-label` 을 따로 두지 않는다. 900 초과에서 숨는다 |
| `.ggc-drawer-head` (`.title` · `.ggc-drawer-close`) | 서랍 머리 — 「전체메뉴」 + 닫기 아이콘 단추(`aria-label` 「메뉴 닫기」). behaviors ③ 이 LNB 맨 앞에 만든다. ≤900 에서만 보인다 |
| `.ggc-lnb-group` · `.ggc-lnb-item` (`svg` · `.label` · `.count`) · `.ggc-lnb-divider` | 캡션 · 항목(높이 32 · 14px · 아이콘 16 · 우측 건수) · 구분선. 현재 항목은 `aria-current="page"` |
| `.ggc-lnb--icon` | 접힌 사이드바 — 라벨·캡션·건수는 시각만 숨김. PC 접기 단추가 켜고 끈다. 서랍(≤900)은 늘 펼친 모양이고, PC 폭으로 돌아오면 접힘을 되살린다. 항목 이름은 디자인 툴팁(`.ggc-tooltip--float`)으로 보인다(v4.1) |
| `[data-ggc-lnb-collapse="hide"]` · `.ggc-lnb--hidden` | **완전 숨김**(v4.1, ADR 0017) — LNB 에 이 속성을 두면 PC 접기 단추가 아이콘 줄 대신 메뉴를 숨기고 본문이 그 폭을 갖는다. 숨은 링크에는 Tab 이 들어가지 않는다. 새 화면은 이 방식을 쓴다 |
| `[data-ggc-lnb-key]` | 접힘 · 숨김을 기억하는 열쇠(선택). 없으면 주소의 첫 경로 조각 — 같은 주소 아래 서비스가 둘이면 서로 다른 값을 준다 |
| `.ggc-shell-main` (`--wide` `--split`) | 본문 1320 / 1360. Converse 화면만 `--split` |
| `.ggc-scroll` | 커스텀 스크롤바 (LNB · 대화 스트림) |

## 규칙

`ggc-behaviors.js` ③ 을 로드하면 빠진 단추 둘(PC 접기 · 「전체메뉴」)과 서랍 머리 · 배경을 만든다.
옛 마크업이 `[data-ggc-drawer-toggle]` 을 GNB 맨 앞에 두었어도 스크립트가 맨 끝으로 옮긴다 — 서비스는 마크업을 고치지 않아도 된다.
새 마크업은 위 예시처럼 맨 끝(알림 다음)에 둔다.
닫힌 서랍은 `inert` 로 포커스 진입을 막는다. 열면 닫기 단추로 포커스를 옮기고 Tab 을 서랍 안에서 돌린다.
`Esc` · 배경 클릭 · 메뉴 링크 클릭으로 닫히고, 포커스는 여는 단추로 돌아온다.
화면을 PC 폭으로 바꾸면 서랍을 닫고 잠금을 푼다.
PC 의 접힘 · 숨김은 **처음엔 펼침**이고, 사용자가 바꾸면 `localStorage` 에 서비스마다 기억한다(v4.1 — 전에는 그 화면에서만).
저장이 막히면 펼친 채 동작한다. ≤900 은 늘 닫힌 「전체메뉴」로 시작한다. [정보 서랍](sheet.md)을 열면 열린 「전체메뉴」 서랍은 닫힌다.

- 유틸리티 바의 스위처 항목 이름은 통합서비스 목록과 같아야 한다. 현재 시스템은 `.active`.
- 사용자 표기(GNB 우측)는 **실명 · 역할 · 부서** — UUID 금지.
- **화면의 `<h1>` 은 본문 첫 줄 `.ggc-page-head` 에 하나다**(24px). GNB 에 두지 않는다 — 크롬처럼 읽힌다(ADR 0010). `<main aria-labelledby="page-title">`.
- **메뉴를 숨길 수 있는 셸은 h1 을 보인다**(기본형). 간결형 제목(h1 시각 숨김)은 펼친 메뉴의 현재 항목이 조건이라, 메뉴를 숨기면 현재 위치가 사라진다(ADR 0012 · 0015).
- **LNB 를 쓰는 기준** — 목적지(화면) 5개 이하면 ⓐ 유틸리티 바만, 넘으면 ⓑ 풀셸(이 셸)([layout-shell.md](../guides/layout-shell.md)). 2단까지, 3단은 만들지 않는다. 메뉴 옆 건수(`.count`)는 처리할 건이 있을 때만([less.md](../guides/less.md) 군더더기 9).
- 헤더에는 **화면마다 자리가 같은 정보**만: 경로 · 검색 · 알림. ≤900px 브레드크럼 숨김(경로는 「전체메뉴」 서랍의 현재 항목).
- ≤900 GNB 순서는 **CI 왼쪽 → 검색 → 알림 → 「전체메뉴」 맨 오른쪽**이고, 서랍도 오른쪽에서 나온다(폭 · 그림자 · 머리는 대민 `.ggc-main-menu` 패널과 같다). 대민 셸과 같은 자리라, 두 셸을 오가도 손이 같은 곳으로 간다.
- **하단 탭 바를 두지 않는다**(ADR 0014). 서비스 메뉴가 4~12개 · 2단이라 탭 몇 칸에 담기지 않는다. 바닥은 이미 `.ggc-actionbar` · `.ggc-solo-bar` · `.ggc-work-actions` 자리이고, 카톡 인앱 도구 막대 · iOS 홈 막대와 부딪힌다.
- 휴대폰(≤600)에서 셸 안 단추 · 쪽 번호는 최소 높이 `--ggc-space-8`(40) — 손가락 목표다.
- LNB 항목에는 아이콘을 둔다 — 접었을 때 아이콘만 남는다. 이모지 금지(guides/icons.md).
- 로그인 화면(`login.html`)은 GNB/LNB 없이 유틸리티 바(기본 숨김) + `.ggc-login` 컨테이너만.
- 대민 화면에는 이 셸을 쓰지 않는다 — 검사기 D3 가 FAIL 로 잡는다.

## Tier 2

`@ggc/ggc-shell` (v3, shadcn sidebar 기반) — `Shell` `ShellFrame` `AppSidebar brand groups systems user` `ShellInset` `ShellHeader breadcrumb search notifications` `ShellMain wide titleId` `SkipLink`.
사이드바는 `collapsible="icon"`(⌘B), ≤768 은 Sheet. Tier 2 는 아직 shadcn 기본 배치(헤더 맨 앞 토글 · 왼쪽 Sheet)라 위 v3.2 Tier 1 배치와 다르다 — 맞추는 일은 다음 PR(ADR 0014). 시스템 스위처는 사이드바 머리 드롭다운(`systems`) 또는 `@ggc/ggc-utility-bar` 중 하나.
제목은 `@ggc/ggc-page-head` 가 그린다.

## 근거

계약 §2 · ggc-components.css §9 · §10 · ggc-tokens.css 유틸리티 바/푸터 · shadcn dashboard-01 · [ADR 0009](../decisions/0009-work-profile-shadcn-density.md) · [ADR 0010](../decisions/0010-page-title-in-content.md) · [ADR 0014](../decisions/0014-mobile-menu-right-and-shared-rules.md).
