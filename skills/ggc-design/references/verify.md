# 검증 — 증거와 실패 시 복귀 지점

## 그려 보고 고치기 — 화면을 건드릴 때마다 (v4.3, ADR 0020)

```
읽기 → 만들기 → 그리기 → 보기 → 고치기 ─┐
                  ↑                      │
                  └──── 결함이 있으면 ───┘
```

```bash
node <저장소>/tools/visual-check.cjs <화면.html | http://localhost:…/화면>… --out <서비스>/docs/design-evidence
```

폭 넷(390×844 · 768×1024 · 1024×768 · 1440×900)으로 그려 PNG 와 `visual-check.json` 을 남긴다. 결함이 하나라도 있으면 exit 1 이다.
필요한 것은 node · `playwright-core`(`NODE_PATH`) · Chrome(`GGC_CHROME`). 로그인 뒤의 화면은 로컬 시험 서버 주소로 준다 — 운영 자료를 찍어 저장소에 넣지 않는다.

| 결함 | 뜻 | 먼저 볼 자리 |
|---|---|---|
| 넘침 | 페이지가 옆으로 밀린다 | 고정폭 격자 · `min-width: 0` 없는 `nowrap` · `.ggc-table-wrap` 없는 표 |
| 숨은열 | 표가 제 칸 안에서 밀려 뒤쪽 열이 안 보인다 | 이름 열에 `.ggc-table--lead`, 덜 중요한 열은 정보 서랍으로. 휴대폰은 두 줄 목록 |
| 잘림 | 글이 말줄임 없이 끊긴다 | 고정 높이 · `overflow: hidden` |
| 겹침 | 누르는 것 둘이 포개진다 | `position: absolute` · 음수 여백 |
| 어긋남 | 위아래로 쌓인 것의 시작선이 1~5px 다르다 | 같은 판 안의 `padding` 이 서로 다른 토큰이다 |
| 여백 | 글이 테두리에 붙었다 | `--ggc-cell-pad` · `--ggc-card-pad` |
| 작은단추 | 24px 보다 작고 옆 단추와 가깝다(WCAG 2.5.8) | `--ggc-control-h-sm` 이상 |
| 작은글자 | 12px 보다 작다 | `--ggc-text-xs` 가 바닥이다 |
| 위계 | 보이는 h1 이 하나가 아니다 · 진한 단추가 둘 이상이다 | `.ggc-page-head` · less R1 |
| 콘솔 | 스크립트 오류 · 못 받은 파일 | 경로 · 로드 순서 |

**결함 0 은 절반이다.** 도구는 「보기 좋은가」를 모른다. PNG 를 하나씩 열어 셋을 본다 — 가장 먼저 보이는 것이 가장 중요한 것인가 · 묶음 안보다 묶음 사이가 넓은가 · 태블릿에서 빈 자리나 외톨이 칸이 없는가.
일부러 그런 것이면(예: 넓은 비교표) 결함을 숨기지 말고 `design-decisions.md` 에 이유를 적는다.
도구 자체는 `--self-check` 로 검사한다 — 결함을 하나씩 심은 화면에서 그 결함만 나와야 한다.

## 검사기

```bash
CHK=<저장소>/design/check_design.py

python $CHK --canon                                   # 정본 자체 (서비스 인자 없음)
python $CHK --report <서비스경로>
python $CHK --gate   <서비스경로> --aa=observe
python $CHK --all    <서비스루트>                      # 전 서비스 요약 (또는 GGC_SERVICES)
```

`--report` 는 항상 exit 0(판정만), `--gate` 는 FAIL 이면 exit 1.
`check-design.sh` 는 같은 것의 래퍼다 — bash 게이트에서 쓴다.

**허용집합은 매 실행 시 정본 CSS 에서 파생한다.** 락파일이 없다 —
락파일은 "정본과 같아야 하는 파일" 을 하나 더 만드는 것이고, 그게 지금 문제의 형태다.

## 검사 7종

| ID | 무엇을 본다 | FAIL 조건 |
|---|---|---|
| **D1** TOKENS-COPY | 정본 6파일(tokens · components · public · fonts · behaviors · icons) 사본 | 정본과 내용이 다르다 (LF 정규화 후 대조) |
| **D2** PALETTE | 소스의 색 리터럴 | 허용집합 밖 · 폐기값(`#256ef4`·`#246BEB`) |
| **D3** SHELL | 로드 순서 · 프로필별 셸 · 파비콘 | 토큰이 자기 스타일보다 늦게 로드된다 · 대민 화면에 업무 GNB/LNB |
| **D4** FONT | 외부 폰트 CDN | jsDelivr·Google Fonts·unpkg·cdnjs 참조 |
| **D5** A11Y | 포커스 · 대비 | `:focus-visible` 부재 · 대체 없는 `outline:none` · (`enforce` 면) AA 미달 |
| **D6** CANON | 정본 자체 | 계약↔파일 불일치 · 토큰 AA 미달 · 프로필 블록에 치수 외 토큰 · 인벤토리↔CSS 불일치 · 생성물(갤러리 합본·DESIGN.md·레지스트리) 낡음 |
| **D7** REGISTRY | Tier 2 소비 프로젝트(`components.json` 있음) | 토큰 `@import` 없음 · `:root` 매핑에 `var(--ggc-*)` 아닌 값 · (WARN) `.dark` 팔레트 |

**D2 가 본체다.** `diff -q` 로는 **원리상 판정할 수 없던** 인라인형(`hipass`·`hr`)을
판정 가능하게 만든다 — 비교할 파일이 없어도 값을 본다.

**D6 은 서비스가 아니라 정본을 본다.** 여기서 나오는 WARN 은 **정본 개정으로만 해소된다.**
서비스가 할 일이 아니다. 매번 출력되므로 잊히지 않는다 — 계약 v1.2 와 파일 v1.1 이
두 달간 어긋나 있던 것은 아무도 그 갭을 보지 않아서였다.

## 예외 등록

```css
/* ggc-design-allow: #13778e — 표창관리 이관 브랜드. 리스킨 대기 */
```

**사유 없는 예외는 불가능하다.** 등록된 예외 전부를 `<서비스>/docs/design-decisions.md` 의 "예외" 절에 모아
총량이 보이게 한다. 예외는 늘어나기 마련이고, **보이지 않는 예외가 드리프트다.**

## 증거 3종

`<서비스>/docs/design-evidence/` 에 파일로 남긴다 — `check_design.txt` · `<화면>-<폭>.png` 넷 · `visual-check.json`.

1. **검사기 출력 전문** — `--gate` 의 stdout. 요약 줄만 붙이지 않는다
2. **스크린샷** — 390×844 · 768×1024 · 1024×768 · 1440×900 (확폭 채택 시 `--wide` 로 1920×1080 추가 — 계약 §8-5)
3. **브라우저 콘솔 0건** — 페이지 로드부터 주요 동선까지.
   > CSS 가 `hidden` 을 덮어써 여러 화면이 동시에 보인 사고가 실재한다.
   > 콘솔이 조용해도 화면이 틀릴 수 있으니 스크린샷과 함께 본다.

리스킨이면 **기준선 스크린샷과 전후 비교**를 덧붙인다.

### 가로 오버플로는 눈으로 보지 말고 재라

스크린샷으로는 **8px 초과를 못 본다.** 실제로 그렇게 놓쳤다(2026-08-22, 대시보드
우측 레일). `visual-check.cjs` 가 잰다. node 를 못 쓰는 PC 에서는 아래를 브라우저 콘솔에 붙여 다섯 폭을 한 번에 잰다.

```js
for (const w of [390, 768, 1024, 1440, 1920]) {
  const f = document.createElement('iframe');
  f.style.cssText = 'position:fixed;left:-9999px;width:' + w + 'px;height:900px;border:0';
  document.body.appendChild(f);
  await new Promise(r => { f.onload = r; f.src = location.href; });
  await new Promise(r => setTimeout(r, 300));
  const d = f.contentDocument.documentElement;
  const ov = d.scrollWidth - d.clientWidth;
  if (ov > 0) {
    // 누가 넘치는지까지 짚어 준다
    const who = [...f.contentDocument.querySelectorAll('*')]
      .filter(e => e.getBoundingClientRect().right > d.clientWidth + 1)
      .map(e => e.tagName + '.' + (e.className.baseVal ?? e.className));
    console.log(w, '+' + ov + 'px', [...new Set(who)].slice(0, 4));
  }
  f.remove();
}
```

**기대값은 0 이다.** 넘치면 원인은 대개 셋 중 하나다 —
고정폭 2단 격자 · `min-width:0` 없는 `nowrap` 텍스트 · `overflow-x` 컨테이너 없는 넓은 표.
`references/contract.md` 의 “가로 오버플로” 절에 회피법이 있다.

## 자산이 실제로 서빙되는지

배포 후 확인한다. **200 이 떠도 옛 이미지가 돌고 있으면 옛 바이트가 온다** — 해시까지 본다.

```bash
curl -sk https://27.96.x.x/kb/favicon-32.png | sha256sum
# design/brand/dist/MANIFEST.sha256 의 값과 일치해야 배포가 실제로 닿은 것이다
```

렌더된 HTML 에서 `rel="icon"` 개수도 센다 — **페이지당 정확히 1**이어야 한다.
`ggc-ai-live-transcribe` 의 40건은 "페이지당 2" 였다. 개수를 기준선으로 기록하면 회귀가 보인다.
Next 는 href 에 해시가 붙으므로 정규식이 쿼리스트링을 허용해야 한다.

**선언된 href 를 그대로 GET 한다** — basePath 회귀는 오직 이것으로만 잡힌다
(`/icon.png` 404 vs `/hr/icon.png` 200).

## 사람 눈이 필요한 것

자동화할 수 없다. 하지 않았으면 하지 않았다고 적는다.

- **16px 탭에서 무엇으로 보이는가** — 밝은 테마·어두운 테마 양쪽
- **Tab 키 순회** — `:focus-visible` 링이 실제로 보이는가, 순서가 화면 순서와 맞는가
- **390px 실물** — 가로 스크롤 0, 「전체메뉴」 서랍이 열리고 닫히는가(닫기 · `Esc` · 바깥 · 링크), 주요 동선 도달 가능한가
- **iOS 홈 화면** — 시뮬레이터로는 알파 합성 사고가 안 잡힌다
- **리스킨 서비스의 부조화** — 파비콘만 바꾸면 남은 팔레트와 충돌할 수 있다

**v3.2 부품 — 실기기(사람 눈).** 카톡 인앱 실동작은 헤드리스로 검증할 수 없다. 확인하지 않았으면 「미확인」으로 적는다.

- **서명 · 입력이 남는가** — 카톡 인앱(안드로이드 · iOS 각각)에서 주소창이 오르내리고, 키보드가 뜨고, 화면을 돌린 뒤에도 서명 획과 입력값이 그대로인가(`.ggc-signature` · `.ggc-solo`)
- **바닥 띠가 입력칸을 가리지 않는가** — 키보드가 뜬 채 각 칸에 초점을 옮겨 본다. iOS 는 띠가 문서 끝으로 내려가야 한다(`html[data-ggc-typing]`)
- **한글 미리보기가 원본과 다르면 안내가 뜨는가** — 글꼴 대체 · 표 · 도형이 있는 실제 문서를 한글 원본과 나란히 놓고 본다(`.ggc-viewer-note`)
- **두 칸 폭이 다시 열어도 같은가** — 경계를 옮기고 새로 고친 뒤 · 창을 닫고 다시 연 뒤 폭이 남는가. 접힘은 남지 않아야 한다(`.ggc-split`)

**v3.2 메뉴 · 목록 행 · 줄바꿈** ([ADR 0014](../../../docs/decisions/0014-mobile-menu-right-and-shared-rules.md)) — 390 과 1440 에서 본다.

- **≤900 「전체메뉴」가 GNB 맨 오른쪽인가** — CI 왼쪽 → 검색 → 알림 → 「전체메뉴」. 서랍이 **오른쪽**에서 나오고, 열면 포커스가 「메뉴 닫기」로 가고, 닫으면 여는 단추로 돌아오는가.
  콘솔 확인: `document.querySelector('.ggc-gnb').lastElementChild.matches('[data-ggc-drawer-toggle]')` → `true`
- **>900 접기 단추가 GNB 맨 앞인가** — 사이드바를 아이콘 줄로 접고 펴는가. 「전체메뉴」 단추는 안 보이는가.
- **하단 탭 바가 없는가** — 바닥은 `.ggc-actionbar` · `.ggc-solo-bar` · `.ggc-work-actions` 자리다.
- **목록 행 오른쪽 칸** — 상태 배지가 위, 단추가 아래, 둘 다 오른쪽 끝인가. 행 제목이 말줄임 없이 줄을 바꾸는가.
- **한글이 낱말 가운데서 끊기지 않는가** — 표 · 목록 · 카드에서 「기획재 / 정위원회」 같은 줄바꿈이 없는가. 넓은 표는 `.ggc-table-wrap` 안에서만 가로로 밀리는가.

**파비콘 캐시는 강제 새로고침으로 갱신되지 않는다.** 시크릿 창 또는 새 프로필로 본다.
자세한 것은 `brand-assets.md` "검증" 절.

## 사람 눈 점검 — 생성물 티 (v4.1)

검사기가 못 보는 것을 완성 전에 한 번 대조한다. unslop(아래 출처)의 손질 순서에서 이 시스템에 맞는 것만 골라 이 시스템 말로 바꿨다.
뺀 것 — 굵기를 얇게만 쓰기 · 아이콘 선 굵기 바꾸기 · 중립색 물들이기 · 히어로 그림 · 통계 카드 아이콘 금지 · 간격 일괄 반올림 — 은 이 시스템이 이미 달리 정했다(ADR 0009 · 0013, 기관 CI).

| 순서 | 볼 것 | 확인하는 법 |
|---|---|---|
| 간격 | 같은 역할의 행 · 카드는 안쪽 여백이 같다. 표의 숫자 끝선이 합계 행까지 맞는다 | 서비스 CSS 에 여백 리터럴을 새로 쓰지 않았다(간격 · 셀 여백 토큰) |
| 색 | 가장 강조하는 단추는 그 화면에 하나다(less R1). 색은 상태를 뜻할 때만 쓴다 | 그라데이션 · 색 그림자 · 빛 번짐 0 |
| 아이콘 | lucide 한 세트다. 문자 기호(✓ ✕ ⚠ → ↗)나 이모지로 대신하지 않는다 | CSS `content` · 스크립트 `textContent` 에 기호 0 |
| 문구 | 느낌표 · 인사말 제목 · 자랑 형용사가 없다. 증감은 기준과 방향을 글자로 쓴다(「전 회기보다 12건 증가」) | 아이콘과 색을 가려도 뜻이 남는다 |
| 문구 | 예시 자료가 실제와 맞는다 — 날짜와 요일, 합계와 비율 | 달력 · 계산으로 대조한다 |
| 글자 | 크기는 스케일 토큰만 쓴다. 리터럴은 대민 프로필에서 커지지 않는다 | 대민 프로필을 켜고 도움말 · 오류 문구 · 알림 본문 크기를 잰다 |
| 글자 | 숫자는 `tabular-nums`, 한 화면에 한 가지 형식이다 | 금액 · 건수 열을 세로로 훑는다 |
| 세부 | 키보드 포커스가 모든 조작부에서 보이고 「선택됨」과 구별된다 | Tab 으로 끝까지 간다 — 주 버튼 · 현재 단계 · 입력칸 |
| 세부 | Windows 고대비에서도 포커스와 선택이 남는다 | 브라우저의 forced-colors 흉내로 Tab |
| 움직임 | 처리 중임을 알릴 때만 움직이고, 끝나면 멈춘다 | `transition: all` 0 · 무한 반복은 스피너 · 스켈레톤뿐 |
| 마지막 | 서비스 이름을 바꿔 끼워도 어색하지 않은 화면이면 장식을 더하지 않는다 — 제목과 단추에 그 화면의 업무 말(의안 · 회기 · 위원회 · 결재)이 들어갔는지 본다 | 제목만 세로로 읽는다 |

출처: Damir Sokolovsky, [unslop](https://github.com/heydamir/unslop), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). 경기도의회 업무 화면 기준에 맞게 고르고, 옮기고, 고쳤다.

## 실패했을 때 — 복귀 지점

| 증상 | 원인 후보 | 복귀 |
|---|---|---|
| D1 FAIL | 사본이 v1.1 이거나 손으로 고쳤다 | 정본에서 다시 `cp`. **값을 바꿔야 하면 정본을 먼저 고친다** |
| D2 FAIL 이 대량 | ❹ 독자형인데 매핑표 없이 손댔다 | 되돌리고 `reskin.md` 의 역방향 매핑표부터 |
| D2 가 남의 색을 잡는다 | 빌드 산출물·외부 캡처를 스캔했다 | 검사기가 제외하지만, 새 디렉터리면 `SKIP_DIRS` 에 추가 |
| D3 order FAIL | 자기 CSS 가 토큰보다 먼저 로드된다 | `<link>` 순서를 바꾼다. **증상은 "색이 안 먹는다" 로만 나타난다** |
| D4 FAIL | CDN 폰트를 그대로 이식했다 | 자체 호스팅 서브셋으로 교체 (`porting.md` 폰트 절) |
| D5 outline FAIL | 원본의 `outline:none` 을 베꼈다 | 토큰의 `:focus-visible` 규칙을 로드하거나 대체 스타일을 준다 |
| 색이 안 바뀐다 | 로드 순서 역전 · Tailwind 가 값을 복제하고 있다 | D3 확인 → `@theme` 이 `var(--ggc-*)` 를 참조하는지 |
| 파비콘이 안 바뀐다 | **브라우저 파비콘 DB 캐시** | 시크릿 창. 강제 새로고침은 증거가 아니다 |
| 배포했는데 옛 아이콘 | 이미지가 안 올라갔다 | 서빙 해시를 `MANIFEST.sha256` 과 대조 |

| D7 FAIL | 토큰 `@import` 가 빠졌거나 `:root` 에 값을 적었다 | `@import "../styles/ggc-tokens.css"` 를 첫 줄에, 매핑은 `@ggc/ggc-theme` 로 (`registry.md`) |

## 프런트가 없는 서비스

봇·배치는 **해당 없음**이다. 그렇게 `design-decisions.md` 에 기록한다.
검사기가 ❶ 로 판정하고 종료한다 — 통과로 적지 않는다.
