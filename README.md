# 경기도의회 공통 디자인 가이드

그림을 보고 고른 뒤, 고른 이름만 말하면 된다. 그림을 누르면 실제 화면이 열린다.

## ① 디자인 고르기

<p>
<a href="https://gyeonggi-council.github.io/ggc-design-system/design/examples/looks/list.html"><img src="design/examples/shots/pick-1.png" width="264" alt="1번 기본형 — 왼쪽 메뉴, 흰 바탕, 상자로 나눈 화면"></a>
<a href="https://gyeonggi-council.github.io/ggc-design-system/design/examples/looks/list.html?look=wide"><img src="design/examples/shots/pick-2.png" width="264" alt="2번 넓은 표형 — 남색 상단 줄 안에 메뉴, 화면 끝까지 이어지는 표"></a>
<a href="https://gyeonggi-council.github.io/ggc-design-system/design/examples/looks/list.html?look=single"><img src="design/examples/shots/pick-3.png" width="264" alt="3번 한 건 집중형 — 가운데 흰 종이 한 장, 큰 글자와 단추"></a>
<a href="https://gyeonggi-council.github.io/ggc-design-system/design/examples/looks/list.html?look=panes"><img src="design/examples/shots/pick-4.png" width="264" alt="4번 나란히형 — 왼쪽 아이콘 메뉴, 옅은 바탕 위에 나란히 놓인 흰 판 둘"></a>
</p>

## ② 화면 고르기

<p>
<a href="https://gyeonggi-council.github.io/ggc-design-system/design/examples/dashboard.html"><img src="design/examples/shots/pick-dashboard.png" width="264" alt="현황 화면 — 숫자 한 줄과 내 할 일"></a>
<a href="https://gyeonggi-council.github.io/ggc-design-system/design/examples/explore.html"><img src="design/examples/shots/pick-explore.png" width="264" alt="목록 화면 — 거르기 · 찾기 · 정렬 한 줄과 표"></a>
<a href="https://gyeonggi-council.github.io/ggc-design-system/design/examples/workbench.html"><img src="design/examples/shots/pick-workbench.png" width="264" alt="목록과 문서 화면 — 왼쪽 목록, 오른쪽 문서"></a>
<a href="https://gyeonggi-council.github.io/ggc-design-system/design/examples/process.html"><img src="design/examples/shots/pick-process.png" width="264" alt="반복 처리 화면 — 고르고 확인하고 실행"></a>
<a href="https://gyeonggi-council.github.io/ggc-design-system/design/examples/wizard.html"><img src="design/examples/shots/pick-wizard.png" width="264" alt="단계 입력 화면 — 지금 단계만"></a>
<a href="https://gyeonggi-council.github.io/ggc-design-system/design/examples/operate.html"><img src="design/examples/shots/pick-operate.png" width="264" alt="실시간 화면 — 영상과 지금 발언, 지난 자막"></a>
<a href="https://gyeonggi-council.github.io/ggc-design-system/design/examples/login.html"><img src="design/examples/shots/pick-login.png" width="264" alt="로그인 화면 — QR 과 아이디"></a>
<a href="https://gyeonggi-council.github.io/ggc-design-system/design/examples/public/solo.html"><img src="design/examples/shots/pick-solo.png" width="264" alt="휴대폰 링크 화면 — 서명 한 가지만"></a>
<a href="https://gyeonggi-council.github.io/ggc-design-system/design/examples/public/index.html"><img src="design/examples/shots/pick-public.png" width="264" alt="도민 화면 — 공개 누리집"></a>
</p>

## ③ 이렇게 말하기

> **「2번, 목록 화면으로 만들어 주세요.」**

번호를 말하지 않으면 1번이다. 로그인 · 휴대폰 링크 · 도민 화면은 번호와 관계없이 모양이 하나다.

## ④ 직접 고치기

글자 크기 · 여백 · 모서리처럼 **모든 화면이 함께 쓰는 값**은 직접 고친다. 손잡이를 움직이면 화면이 바로 바뀌고, 「반영」을 누르면 검사한 뒤 저장된다.

**[공통 값 고치기 열기](https://gyeonggi-council.github.io/ggc-design-system/design/examples/tune.html)** · 저장할 때 GitHub 로그인이 필요하다 · [자세한 순서](docs/guides/tune.md)

<details>
<summary>인터넷이 안 되는 PC 에서 보기</summary>

1. **파일 하나로** — [`examples-standalone.html`](design/examples/examples-standalone.html) 을 **Download raw file** 단추로 받아 브라우저로 연다. 1번 디자인의 업무 화면이 모두 들어 있다.
2. **세 디자인을 모두** — 초록색 **Code → Download ZIP** 으로 받아 압축을 풀고 [`design/examples/index.html`](design/examples/index.html) 을 연다.

GitHub 에서 HTML 파일을 그냥 누르면 화면이 아니라 글자로 보인다. 화면의 이름 · 숫자 · 의안은 모두 가상이다.

</details>

<details>
<summary>고칠 곳을 말하는 법</summary>

1. 맡은 화면에서 **가장 자주 하는 일**을 한 문장으로 적는다. 예: "이번 주 보고를 올리고 제출한다".
2. 첫 화면에서 그 일에 필요한 **목록·문서·단추**를 찾아본다. 어디서 시작할지 바로 찾기 어렵다면, 찾으려던 일과 헷갈린 위치가 곧 의견이다.
3. 헷갈리는 곳은 화면을 캡처해 번호를 매기고 "**어디에서 무엇을 하려 했는지**"와 함께 보낸다. 실제 개선은 대부분 이런 캡처에서 나왔다.

색 이름이나 개발 용어를 몰라도 된다. "이건 뭐 하는 기능이야?", "이 줄은 필요 없어", "한 줄로"면 충분하다.

</details>

<details>
<summary>화면을 만들 때 지키는 다섯 가지</summary>

1. **이 화면을 누가, 무엇을 하러 여는지 한 줄로 정한다.** 누를 일이 있으면 가장 중요한 단추 하나만 강조한다(읽기·시청 화면에는 없어도 된다).
2. **같은 정보는 한 번만.** 날짜·건수·상태를 제목, 띠, 목록, 오른쪽 칸에 되풀이하지 않는다. 단, 고른 문서가 무엇인지·무엇을 실행하는지 확인하는 표시는 남긴다.
3. **설명 문장과 단계 그림은 꼭 필요할 때만.** "여기서 …을 확인합니다" 같은 문장은 빼고, 처음 쓰는 사람용 안내는 [사용 안내] 단추 뒤에 둔다.
4. **화면 틀은 흔들리지 않는다.** 검색하거나 조건을 바꿔도 메뉴·검색창·단추 자리가 그대로다.
5. **판단에 필요한 것은 덜어내지 않는다.** 오류가 난 이유와 해결 방법, 저장됐는지, 밖으로 보내기 전 미리보기, AI 답의 출처, 낯선 말의 한 줄 풀이는 남긴다.

자세한 규칙 10개와 화면을 보고 판정하는 방법: [docs/guides/less.md](docs/guides/less.md) · 왜 이렇게 정했나: [ADR 0012](docs/decisions/0012-show-what-is-needed.md)

</details>

<details>
<summary>덜어내기 전과 후</summary>

같은 자료로 같은 일(이번 주 보고 제출)을 하는 화면이다. 왼쪽 그림의 빨간 번호가 사용자들이 실제로 "빼 달라"고 한 것들이다.
오른쪽 그림에서 단추와 동작은 그대로 두고 **필요한 때, 한 곳으로 옮겼다**(옮긴 곳은 표에 있다).

| 덜어내기 전 | 덜어내기 후 |
|---|---|
| ![덜어내기 전 — 설명 문장, 마감 띠, 단계 막대, 반복되는 날짜, 흩어진 단추](design/examples/shots/screen-less-before.png) | ![덜어내기 후 — 탭과 단추 한 줄, 목록은 제목과 상태만, 문서가 넓다](design/examples/shots/screen-less-after.png) |

「전」은 여러 서비스의 개선 사례를 한 화면에 모아 **다시 만든 예시**다(실제 운영 화면의 캡처가 아니다). 자료는 전부 가상이다.
그림의 번호는 [`less.html`](design/examples/less.html) 아래 「무엇을 어디로 옮겼나」 표와 짝이고, 공통 규칙은 [덜어내기 가이드](docs/guides/less.md)의 R번호로 이어진다.
브라우저로 직접 바꿔 보려면 [이 주소](https://gyeonggi-council.github.io/ggc-design-system/design/examples/less.html)를 누른다(인터넷이 되는 PC·휴대폰).

</details>

---

## 여기부터 개발자용

화면을 직접 만드는 사람을 위한 내용이다. 용어는 아래 「말 풀이」를 본다.
**사람이든 에이전트든 시작점은 [`AGENTS.md`](AGENTS.md) 하나다** — 원칙 · 철칙 · 부트스트랩 · 흐름이 거기 있고, 이 README 는 그것을 되풀이하지 않는다.

### 말 풀이

| 말 | 뜻 |
|---|---|
| 정본 | 원본. 값이 다르면 여기 있는 것이 맞다 |
| 토큰 | 색·글자 크기 같은 값에 붙인 이름(예: `--ggc-primary` = 의회 남색). 값은 파일 하나에만 적는다 |
| 컴포넌트 | 버튼·표·탭처럼 화면을 만드는 부품 |
| 갤러리 | 부품과 예제 화면을 모아 둔 곳(`design/examples/`) |
| 업무 / 대민 | 직원이 쓰는 화면 / 도민이 보는 공개 화면. 글자 크기와 화면 상단 구성이 다르다 |
| 검사기 | 서비스가 원본 파일을 그대로 복사했는지, 정해진 색만 쓰는지 기계로 보는 도구(`check_design.py`) |
| ADR | 결정 기록. "왜 그렇게 정했나"를 한 장씩 남긴 것(`docs/decisions/`) |

### 원칙 넷

1. **안내가 강제보다 먼저, 값은 검사기가 지킨다.** 부품은 쓰임을 막지 않는다. 두 달 뒤에 갈라지는 것(값의 복제 · 낡은 생성물 · 지배 기록 누락)만 검사기가 막는다.
2. **강하고 문서화된 규약.** 토큰 · 선택자 이름은 한 번 정하면 바꾸지 않는다. 마크업 · 슬롯 순서는 기록에 있고, 기록은 갤러리 실물과 같다.
3. **사람과 AI 가 한 시스템.** 같은 CLI · 같은 지식 기록 · 같은 검사. 에이전트가 틀리면 고칠 것은 지시면이다(`tools/vibe-test/`).
4. **측정으로 번다.** 규칙은 사용자 말 · 서비스 실측 · 캡처에서 나왔고, 느슨하게 쥐고 다시 본다(결정 기록 [ADR](docs/decisions/README.md)).

### 세 층

| 층 | 무엇 | 정본 |
|---|---|---|
| **기반** | 색 · 서체 · 타이포 스케일 · 간격 · 형태 · 포커스 · 셸 치수 · 두 프로필 | `design/ggc-tokens.css` · `ggc-fonts.css` · `ggc-icons.svg` |
| **부품** | 인벤토리 `design/components.tsv` 의 행 하나가 부품 하나 — Tier 1 클래스 / Tier 2 shadcn 항목. 형제끼리의 계약은 [패밀리](docs/families/README.md) | `ggc-components.css` · `ggc-public.css` · `ggc-behaviors.js` / `registry/ggc/` |
| **패턴** | 화면 틀 15종(업무 Archetype 6 · 대민 6 · 작업대 · 1인 링크) · 덜어내기 · 상태 보이기 | `design/templates.tsv` → 갤러리 + 처방 문서 |

구조 · 경계 · 불변 조건 10: [docs/architecture/system.md](docs/architecture/system.md).

### 사람과 에이전트가 같은 명령으로 (v3.3)

```bash
python tools/ggc.py docs principles --dense   # 원칙 · 철칙          python tools/ggc.py component --list      # 부품 → 문서
python tools/ggc.py docs tokens --dense       # 토큰 = 값 (실시간)   python tools/ggc.py component button --markup
python tools/ggc.py docs profile --dense      # 대민이 덮어쓰는 치수  python tools/ggc.py template --list       # 화면 틀 15종
python tools/ggc.py specs --for <경로>        # 이 경로를 지배하는 기록 (또는 --diff origin/main)
python tools/ggc.py check [<서비스>]           # 검사 — 없으면 저장소 전수
```

표준 라이브러리만 쓴다 — 망분리 PC 에서도 돈다. 전체 목록은 `python tools/ggc.py help`.

**v4.2 (2026-12-24)** — **디자인 유형 셋**. 신설 `design/ggc-looks.css`(선택) · `<html data-ggc-look="wide">`(2번 넓은 표형) · `"single"`(3번 한 건 집중형). 색 · 부품 파일은 **무변경**. `ggc-behaviors.js` 만 한 곳 고쳤다(⚠ D1 — 3번을 쓸 때 필요). 고르는 법 [docs/guides/looks.md](docs/guides/looks.md).

**v4.1 (2026-12-23)** ⚠ D1 — **업무 화면의 기본값**. 신설 `.ggc-shell--work`(상단 한 줄 · 한 장 화면 `--fill` · 휴대폰 세 칸 메뉴) · `.ggc-toolbar` · `.ggc-lines` · `.ggc-stat-strip` · 정보 서랍 `.ggc-modal--sheet` · 토글팁 `.ggc-toggletip` · 문서 맞춤 `data-fit` · 서명 패드 안정화. 토큰 값은 그대로(파일 바이트는 바뀜). 결정 [0017](docs/decisions/0017-key-info-on-screen-details-on-demand.md) · [0018](docs/decisions/0018-work-screen-defaults.md).

**v4.0 (2026-11-07)** ⚠ D1 — **Astryx 식 모양 · 깊이 · 중립색 · 잉크 강조 · 부품 셋**. 신설 `--ggc-accent` 계열(주 강조는 잉크, 남색은 브랜드 자리에만) · 중립 램프 OKLCH 재생성 · 모서리 10/6/12 · 그림자 low/med/high · `.ggc-segmented` · `.ggc-avatar` · `.ggc-agent`(AI 작업 상태). 치수 · 상태색 · 서체 무변경. 이전 안내 [v3.2→v4.0](docs/migration/v3.2-to-v4.md) · [ADR 0016](docs/decisions/0016-astryx-look-ink-accent.md).
**v3.3 (2026-11-06)** — 문서 · 도구만. CSS · 토큰 **무변경**(D1 재복사 불필요). `AGENTS.md` 정본 지시면 · CLI `tools/ggc.py` · 지식 기록 레지스트리 [`docs/records.tsv`](docs/records.tsv)(권위 current/draft/archived · 지배 범위 · 검사 K1~K6) · [패밀리 4종](docs/families/README.md) · [기여 절차 3종](docs/contributing/pull-requests.md) · PR 의도 템플릿 5종 · [vibe test](tools/vibe-test/README.md). 결정: [ADR 0015](docs/decisions/0015-one-system-for-humans-and-agents.md).
**v3.2 (2026-10-24)** ⚠ D1 — 면은 흰 바탕 + 테두리(GitHub 식) · 제목 굵기 600 · 상태 보이기 가이드([docs/guides/states.md](docs/guides/states.md)) · 서비스 부품 다섯(`.ggc-job` · `.ggc-solo` · `.ggc-signature` · `.ggc-viewer` · `.ggc-split`) · 검사기 판 표시 · 재복사 도구 `tools/sync-canon.py`. 이전 안내 [v3.1→v3.2](docs/migration/v3.1-to-v3.2.md) · ADR 0013.
**v3.1 (2026-10-18)** — 덜어내기 규칙([docs/guides/less.md](docs/guides/less.md))과 Operate(실시간 화면) 정본을 더했다. **CSS·토큰 파일은 바뀌지 않았다** — 서비스는 다시 복사할 필요가 없고, 그 화면을 다음에 고칠 때 규칙을 적용한다.
**v3.0.0 (2026-09-05)** — 업무 프로필이 **shadcn 기본 밀도**로, 제목은 본문으로, 아이콘은 lucide 로(ADR 0009 · 0010 · 0011).
타이포 스케일 토큰 신설, Tier 2 는 **shadcn 공식 소스 + 토큰** 74항목(sidebar · data-table · command · calendar · chart · sonner · form …),
대외 발표용 PPT 템플릿(`design/ppt/`). 11개 프런트엔드(Next 14/15/16 · React 18/19 · Vite · JSP/Tiles · Jinja2 · FastAPI · 정적 HTML)가 이 한 벌을 소비한다.
v2 소비자는 [docs/migration/v2-to-v3.md](docs/migration/v2-to-v3.md) 대로 정본 6파일을 재복사한다(⚠ D1). 진단은 [docs/audit/2026-09-05-shadcn-krds-audit.md](docs/audit/2026-09-05-shadcn-krds-audit.md).

## 갤러리 자세히 — `design/examples/`

**저장소를 내려받아 [`design/examples/index.html`](design/examples/index.html) 을
브라우저로 열면 된다.** 서버도 빌드도 패키지 설치도 필요 없다.
(GitHub 웹에서는 HTML 이 렌더되지 않고 소스로만 보인다.)

| 페이지 | 무엇을 보나 |
|---|---|
| [`index.html`](design/examples/index.html) | 개요 · 3분 도입 · 관통 원칙 · 접근성 |
| [`tokens.html`](design/examples/tokens.html) | 색 · 타이포 · 간격 · 형태 · 포커스 **전수**, 대비비 실측, 대민 프로필 토글 |
| [`tune.html`](design/examples/tune.html) | **공통 값 고치기** — 견본을 보며 값을 고치고 저장한다. 누리집 주소에서만 돈다(v4.4) |
| [`components.html`](design/examples/components.html) | 버튼 · 배지 · 카드 · 통계 · 행리스트 · 표 · 폼 · 위저드 · 상태 3종 |
| [`components-forms.html`](design/examples/components-forms.html) | 셀렉트 · 체크/라디오/칩 · 스위치 · 날짜 · 파일 업로드 · 리스트박스 |
| [`components-nav.html`](design/examples/components-nav.html) | GNB 제목부 · 페이지 헤더 · 브레드크럼 · 탭 · 페이지네이션 · 아코디언 · 메뉴 · 링크 · 목차 |
| [`components-overlay.html`](design/examples/components-overlay.html) | 알림 · 토스트 · 모달 · 툴팁 · 스피너 · 스켈레톤 · 빈 상태 · 액션바 |
| [`dashboard.html`](design/examples/dashboard.html) · [`explore.html`](design/examples/explore.html) · [`wizard.html`](design/examples/wizard.html) · [`login.html`](design/examples/login.html) | 실물 업무 화면 — Monitor · Explore(v3 신설) · Configure · QR 로그인 |
| [`operate.html`](design/examples/operate.html) · [`process.html`](design/examples/process.html) | 실시간 시청(영상 · 지금 발언 · 지난 자막) · 반복 처리(고르고 · 확인하고 · 실행) |
| [`looks/list.html`](design/examples/looks/list.html) · [`status.html`](design/examples/looks/status.html) · [`task.html`](design/examples/looks/task.html) | 디자인 유형 견본 — 같은 세 쪽을 `?look=wide` · `?look=single` · `?look=panes` 로 |
| [`less.html`](design/examples/less.html) | 같은 화면의 덜어내기 전/후 |
| [`workbench.html`](design/examples/workbench.html) · [`public/solo.html`](design/examples/public/solo.html) | 두 칸 작업대(목록 + 문서, 한 장) · 휴대폰 1인 링크 화면(서명) |
| [`public/index.html`](design/examples/public/index.html) 외 4쪽 | **대민 셸** — 마스트헤드 · 헤더 · 주 메뉴 · 공개 푸터 · 아이덴티파이어 (KRDS 패턴 + 기관 CI) |

**파일 하나로 열고 싶으면** `design/examples/examples-standalone.html` 을 쓴다 —
생성기에 등록된 업무 예제 전부와 정본 CSS·JS·의회 마크·글꼴을 한 파일에 인라인한 **생성물**(약 1.4MB)이고
**외부 요청이 0** 이라 망분리 환경과 오프라인에서도 그대로 뜬다. 링크로 공유할 때 쓴다.
손으로 고치지 말 것 — `build-standalone.py` 가 정본에서 다시 만든다.

갤러리는 **정본을 상대경로로 직접 링크한다.** 사본을 두지 않으므로 정본의
스모크 테스트이기도 하다 — 실제로 이걸 만들면서 정본 결함 두 개를 찾았다
(`.ggc-gnb-brand` 가 링크일 때의 밑줄, `.ggc-wizard-mini` 의 가로 오버플로).
자세한 규칙은 [`design/examples/README.md`](design/examples/README.md).

## 관통 원칙 — 이름은 복제해도 되고, 값은 복제하면 안 된다

이 조직에서 값 복제는 **이미 실패한 실험**이다. 계약 문서가 선언한 `success` 값이
실물 CSS 와 두 달간 어긋난 채 아무도 그 갭을 보지 않았다.

- **토큰 이름**(`--ggc-primary`)은 소비자와의 인터페이스 → 문서가 색인해도 안전
- **값**(`#3c5d93`)은 구현 → **`design/ggc-tokens.css` 한 곳에만** 산다

값이 필요하면 그 파일을 연다. 문서에 값을 적는 순간 그 줄은 낡기 시작한다.

## 빠른 시작

```bash
# 1. 정본 파일을 복사한다. 손으로 옮겨 적지 않는다 — 바이트 동일이어야 검사가 성립한다
#    (토큰은 필수, 나머지는 쓰는 만큼. 대민 화면이면 ggc-public.css 까지)
cp design/ggc-tokens.css design/ggc-components.css design/ggc-behaviors.js design/ggc-icons.svg <서비스>/<정적루트>/

# 2. 자기 스타일보다 먼저 로드한다. 순서가 곧 우선순위다
#    <link rel="stylesheet" href="ggc-tokens.css">
#    <link rel="stylesheet" href="ggc-components.css">
#    <link rel="stylesheet" href="app.css">   +   <script src="ggc-behaviors.js" defer>

# 3. 브랜드 자산을 복사한다 (대상 경로는 design/brand/ASSET-MAP.tsv 가 고정)
cp design/brand/dist/favicon-32.png <서비스>/<정적루트>/

# 4. 검사한다
python design/check_design.py --report <서비스경로>
```

대민(공개) 화면은 `<html data-ggc-profile="public">` 한 줄로 KRDS 치수가 켜진다 — 마크업은 같다.

**패키지가 아니라 복사다.** 프런트가 7종이라 CSS 커스텀 프로퍼티가 최소공배수이고,
npm 워크스페이스·사설 레지스트리가 0건이다.

React · Next · Vite + Tailwind v4 프로젝트는 **Tier 2 — shadcn 레지스트리**로 같은 것을 복사 설치한다
(v2.0). npm 배포가 아니라 `public/r/*.json` 정적 파일이며, 색은 전부 `var(--ggc-*)` 라 값의 원천은 그대로 토큰 파일 하나다.

```bash
# components.json 의 registries 에 "@ggc": "<서빙주소>/public/r/{name}.json" 을 넣고
npx shadcn add @ggc/ggc-style -y      # 토큰 파일 + 테마 매핑 + P0 UI 35종 (shadcn 공식 소스 + 토큰, v3)
npx shadcn add @ggc/ggc-shell @ggc/ggc-page-head @ggc/ggc-data-table   # 사이드바 셸 · 제목 · TanStack 표
```

절차와 손으로 하는 셋(토큰 @import + `shadcn/tailwind.css` · 폰트 복사 · .dark 삭제)은 [docs/quickstart/react-tier2.md](docs/quickstart/react-tier2.md).

## 무엇이 들어 있나

| 경로 | 무엇 |
|---|---|
| `design/ggc-tokens.css` | **토큰 정본 v4.0** — 색(브랜드 남색 · **강조 잉크** · 상태 · OKLCH 중립 램프)·서체·간격·형태(10/6/12 · 알약)·깊이(low/med/high)·포커스·셸·컨트롤 치수(shadcn 기본 밀도)·타이포 스케일·아이콘 치수 + 대민 프로필 블록(KRDS) |
| `design/ggc-components.css` | 컴포넌트 v4.1 — 셸(경로부 · 아이콘 사이드바 · 접힘)·페이지 헤더(h1 본문)·카드·버튼·표·폼·위저드 … §45 세그먼트 · §46 아바타 · §47 AI 작업 상태 |
| `design/ggc-looks.css` | 디자인 유형 2번 · 3번 · 4번(선택 파일). 1번이면 복사하지 않는다 |
| `design/ggc-icons.svg` + `design/icons/lucide/` | **아이콘 정본 v3.0** — lucide 부분집합 90종 스프라이트(생성물, `build-icons.py`). 이모지 금지 |
| `design/ppt/` | **대외 발표용 PPT 템플릿**(생성물 — 토큰에서 `build-ppt.py`) · 레이아웃 10종 · 샘플 12장 · [docs/guides/ppt.md](docs/guides/ppt.md) |
| `design/ggc-fonts.css` + `design/fonts/` | **폰트 정본 v1.0** — @font-face 하나와 가변 woff2 하나. 두 파일을 같은 폴더에 나란히 두고 토큰보다 먼저 링크한다 |
| `design/check_design.py` | **검사기** — `diff -q` 를 대체하는 6종 검사 |
| `design/tunable.json` · `tools/tune.py` | **공통 값 고치기** — 고칠 수 있는 값과 범위 · 받은 요청을 검사하고 정본에 넣는 도구 (v4.4) |
| `design/brand/` | 파비콘 세트 · 의회 마크 · stdlib 전용 생성기 · 배포 매핑표 |
| **`design/examples/`** | **예제 갤러리 20쪽**(업무 15 + 대민 5) — 빌드 없이 열리는 실물. 여기부터 보면 된다 |
| `design/ggc-public.css` + `design/ggc-behaviors.js` | **대민 셸 v3.2**(마스트헤드·헤더·주 메뉴·공개 푸터·아이덴티파이어) · 공통 동작(탭·모달·drawer·대민 메뉴·토스트·드롭다운·파일·툴팁·리스트박스·목차) |
| `design/components.tsv` · `design/templates.tsv` | **컴포넌트 인벤토리 정본** — 문서·DESIGN.md·레지스트리 lint 가 이 표를 읽는다 · **화면 틀 레지스트리**(v3.3) — `ggc template` 이 읽는다 |
| `AGENTS.md` · `tools/ggc.py` | **정본 지시면**(사람 · 에이전트 공용) · **CLI** — 문서 · 토큰 · 부품 · 틀 · 검사 · 지배 기록 찾기 (v3.3) |
| `docs/records.tsv` · `docs/architecture/` · `docs/families/` · `docs/contributing/` | **지식 기록 레지스트리**(권위 · 지배 범위, 검사 K1~K6) · 세 층과 불변 조건 · 패밀리 계약 4종 · PR/기록/부품 한살이 절차 (v3.3) |
| `tools/vibe-test/` | **에이전트 생성 평가** — AGENTS.md 만 주고 화면 7종을 만들게 해 같은 검사기로 채점 (v3.3) |
| `registry.json` · `registry/ggc/` · `public/r/` | **Tier 2 shadcn 레지스트리 74항목** — shadcn 공식 소스 + 토큰(UI 45 · 블록 27 · 훅). `registry.json` 은 생성물(`tools/build-registry-json.py`). 검사는 `tools/check-registry.py` |
| `DESIGN.md` | **생성물** — Claude Design 「디자인 시스템 가져오기」가 읽는 루트 문서 (`tools/build-design-md.py`) |
| `skills/ggc-design/` | **디자인 가이드 본문** — 화면 처방·스택별 착지점·리스킨·검증 |
| `docs/contract.md` | 단일 디자인 계약 (AUTHORITATIVE) |
| `docs/guides/less.md` | **덜어내기** — 화면에 무엇을 언제 보이나(v3.1, ADR 0012) |
| `docs/krds-alignment.md` | **KRDS 정렬** — 무엇을 따르고 무엇을 오버라이드하는가 |

## 가이드 읽는 순서

0. **[AGENTS.md](AGENTS.md)** — 원칙 · 철칙 · 부트스트랩 다섯 명령. 그리고 **[design/examples/index.html](design/examples/index.html)** 을 눈으로 본다.
   글로 읽기 전에 무엇이 나오는지 알면 나머지가 훨씬 빨리 읽힌다
1. **[docs/README.md](docs/README.md)** — 사람용 문서 진입: 내 스택의 5단계 quickstart · 업무/대민 판정 · 컴포넌트 찾기 · 구조 · 패밀리 · 기여
2. **[skills/ggc-design/SKILL.md](skills/ggc-design/SKILL.md)** — Claude Code 스킬 (전체 절차 · 결정 트리 · 완료 체크리스트).
   설치는 `bash tools/install-skill.sh` — Claude Code 와 `.agents/skills` 를 읽는 도구(Codex 등) 두 곳에 링크한다. 복사본이 생기지 않는다
3. [docs/guides/less.md](docs/guides/less.md) — **덜어내기**(v3.1). 화면을 다 짠 뒤 「군더더기 열 가지」부터 대 본다
4. [docs/contract.md](docs/contract.md) — AUTHORITATIVE 계약
5. [skills/ggc-design/references/](skills/ggc-design/references/) — contract · profiles · archetypes · public-patterns · components · porting · registry · verify

## 검사기

```bash
python design/check_design.py --canon                 # 정본 자체 (문서↔파일 갭)
python design/check_design.py --report <서비스경로>    # 판정만
python design/check_design.py --gate   <서비스경로>    # FAIL 이면 exit 1
python design/check_design.py --all    <서비스루트>    # 전수 요약
bash tools/check-all.sh                                # 이 저장소 자체 전수 (CI 가 도는 것과 같다) = python tools/ggc.py check
```

| ID | 검사 | 왜 필요했나 |
|---|---|---|
| D1 | 정본 6파일 사본 바이트 동일 (tokens · components · public · fonts · behaviors · icons) | |
| **D2** | 색 리터럴이 허용집합 안인가 | `diff -q` 는 **값을 인라인 이식한 서비스를 원리상 판정 못 한다** |
| D3 | 로드 순서 · 공통 셸 · 파비콘 | 순서 역전은 "왜 색이 안 먹지" 로만 나타난다 |
| D4 | 외부 폰트 CDN 0 | 망분리에서 깨진다 |
| D5 | `:focus-visible` · 대체 없는 `outline:none` · 대비 | |
| D6 | **정본 자체** — 계약 문서 ↔ 토큰 ↔ 컴포넌트 ↔ 인벤토리 ↔ 생성물 · 프로필 블록 | 갭이 두 달간 안 보였다 |
| D7 | Tier 2 소비 프로젝트 — 토큰 `@import` · `:root` 매핑이 전부 `var(--ggc-*)` · 다크 팔레트 없음 | 값을 두 번 적는 순간 갈라진다 |
| **K1~K6** | **지식 기록** — 전부 등록 · 권위 값 · 지배 범위(글롭 · 정본 선택자)가 실재 · draft 는 specs 에만 · 템플릿 분리 · 인벤토리 전수가 기록에 잡힘 (`tools/check-knowledge.py`, v3.3) | 114개 문서 중 어느 것이 지배하는지 아무 데도 없었다 |
| vibe | 채점기 자체 검증 — 갤러리 7쪽을 과제 출력처럼 채점 (`tools/vibe-test/grade.py --self-check`) | 채점기가 틀리면 지시면을 엉뚱하게 고친다 |

검사기는 **설명을 위반으로 세지 않는다.** 주석과 HTML `<code>`/`<pre>` 본문은 스캔에서
제외한다 — 그러지 않으면 “`#256ef4` 는 폐기값” 이라고 적는 순간 그 문장이 FAIL 이 되어
**규칙을 문서화할수록 FAIL 이 늘어난다.** D5 의 포커스 검사는 `<link>` 로 부르는
로컬 CSS 까지 따라간다(사본 무결성은 D1 이 따로 본다).

허용집합은 **매 실행 시 정본 CSS 에서 파생**한다. 락파일을 만들지 않는다 —
락파일은 "정본과 같아야 하는 파일" 을 하나 더 만드는 것이고, 그게 지금 문제의 형태다.

예외는 코드 옆에서 사유와 함께 등록한다:

```css
/* ggc-design-allow: #13778e — 표창관리 이관 브랜드. 리스킨 대기 */
```

## 접근성

토큰 v1.2 는 **WCAG AA(4.5:1)** 를 통과한다. v1.1 은 자기 자신이 미달이었고
(상태색 4종이 자기 틴트 위에서 3.65~3.83:1, 배지 7종 전부), 경기도의회는 공공기관이라
KWCAG 2.2 가 법적 준수 대상이다.

값과 무관하게 지키는 것 — **색 단독 의존 금지**(배지에 텍스트·아이콘 병기) ·
`--ggc-text-faint` 를 텍스트에 쓰지 않기 · 링크에 밑줄 · `:focus-visible` 가시 링 필수 ·
placeholder 를 유일한 라벨로 쓰지 않기.

**고대비**는 토큰이 처리한다 — 서비스가 따로 만들 것이 없다.

- `forced-colors: active` (**Windows 고대비 테마**) — OS 가 색을 갈아끼우므로 팔레트를
  정의하는 게 아니라 **깨지지 않게** 한다. ⚠ 이 모드에서 `box-shadow` 는 렌더되지 않아
  **포커스 링이 통째로 사라지고 있었다**(WCAG 2.4.7). `outline` 으로 복원했고,
  배경색만으로 구분되던 배지·활성 내비·합계행에 테두리를 보장했다.
- `prefers-contrast: more` — 색 반전 없이 중립을 한 단계 진하게, 링을 두껍게.

**새 토큰 이름도 두 번째 팔레트도 만들지 않았다.** KRDS 의 `mode-high-contrast` 는
밝은 글자를 쓰는 사실상 다크 테마라 따르지 않았다 — 계약이 비범위로 둔 다크모드를
우회 도입하게 되고 토큰 표면이 2배가 된다. 근거는
[docs/krds-alignment.md §7](docs/krds-alignment.md).

## 정부 표준(KRDS)과의 관계

**기반이지만 그대로 채택하지는 않는다.** 브랜드 색은 기관 CI 로 오버라이드하고
(KRDS 가 전제하는 사용법이다), 간격 스케일은 KRDS 부분집합으로 일치하며,
상태색·중립 램프·컨트롤 높이는 갈린다.

**업무 프로필에서 KRDS 는 접근성 바닥만**(v3.0, ADR 0009) — 치수(48/17)·셸(마스트헤드·아이덴티파이어)·컴포넌트 마크업 참조는 대민 프로필에만.
KWCAG 2.2 AA · `:focus-visible` · forced-colors · ARIA 는 「장애인차별금지법」상 내부 시스템에도 적용되므로 유지한다. 표는 [docs/krds-alignment.md §9](docs/krds-alignment.md).

상태색은 **KRDS 로 수렴하지 않기로 결정했다**(2026-08-22). CIELAB 색차로 확인하니
v1.2 가 AA 를 통과하는 값 중 **디자인 원본에 가장 가까운 집합**이고(ΔE 5.7~10.1,
색상각 Δ0~2°), KRDS 값은 대비가 0.5~0.7 좋아지는 대신 경기도의회 CI 톤에서 멀어진다.
**기관 CI 유지가 우선**이다.

전부 실측 대조해 [docs/krds-alignment.md](docs/krds-alignment.md) 에 적었다.
**정부 표준 완전 준수를 주장하지 않는다.**

## Claude Design 에서 쓰기

시안은 Claude Design(claude.ai/design)에서, 반영은 이 저장소의 토큰·컴포넌트로 한다.
시안이 처음부터 의회 디자인으로 나오게 하려면 **디자인 시스템을 먼저 가져온다** —
둘 중 하나면 된다.

1. Claude Design 의 「디자인 시스템 가져오기」에 이 저장소 URL 을 붙인다. 루트의
   [`DESIGN.md`](DESIGN.md) 를 읽는다.
2. 또는 `DESIGN.md` 파일을 「Create new design system → Add assets」에 올린다.

`DESIGN.md` 는 **생성물**이다 — 값은 `design/ggc-tokens.css` 에서, 컴포넌트 목록은
`design/components.tsv` 에서 온다. 손으로 고치지 않는다. 토큰이나 인벤토리가 바뀌면
`python tools/build-design-md.py` 로 다시 만들고, 낡으면 `check_design.py --canon` 이 잡는다.

> Claude Design 산출물을 그대로 배포하지 않는다. 시안 코드에는 외부 CDN 참조나 규약 밖
> 색이 섞일 수 있다 — `skills/ggc-design/references/porting.md` 의 역변환 규칙대로 옮긴다.

## 이 저장소의 지위

**이 저장소가 정본이다** (2026-08-29 승격). 값의 유일한 원천은 `design/ggc-tokens.css` 이고,
모든 서비스 사본·문서·생성물이 여기서 파생한다. 과거에는 상위 플랫폼 저장소
(`ggc_ai_platform`)가 정본이고 여기가 공유용 배포판이었다 — 그 시기의 동기화 도구와
구판 문서는 [`archive/`](archive/) 에 보존돼 있다.

**브랜드 아이덴티티는 여기가 아니다.** CI 원본 색 · 로고 파생 · 열람용 가이드 사이트는
별도 저장소 `ggc-design-guide` 가 정본이다(2026-08-30 결정). 대외 발표용 PPT 템플릿은 **토큰의 생성물**이라 여기 `design/ppt/` 에 있다(2026-09-05). 이 저장소는 그 색을 **구현 토큰**
(`design/ggc-tokens.css`)으로 갖고, 두 저장소의 값이 갈리면 그쪽의 `tools/check_drift.py` 가 잡는다.
브랜드 색을 바꾸는 결정은 그쪽에서 나고 여기로 내려온다.

**Claude Design 의 「경기도의회 공통 디자인 시스템」 프로젝트는 정본이 아니다.**
그쪽은 시안·프로토타입을 만들기 위한 **파생판**이고, 값이 갈리면 이 저장소가 이긴다.
그쪽에서 새로 만들어진 것이 생기면 **이 저장소에 먼저 반영한 뒤** 쓴다 —
반대 방향으로 흐르지 않는다. 검사기가 이 저장소의 파일만 정본으로 보고,
망분리된 서버는 claude.ai 에 접근하지 못하기 때문이다.

## 참고 시안 — 의안 스튜디오 2.0 B안

> **공통 기준이 아니다.** 한 서비스(의안)의 개편을 검토하려고 등록한 참고 자료다. 이 시안의 단계 안내·대시보드 구성을
> 다른 서비스의 기본형으로 옮기지 않는다 — 공통 기준은 위 「화면을 만들 때 지키는 다섯 가지」와 [덜어내기](docs/guides/less.md)다.

의안 작성부터 심의·의결·이송·공포까지의 업무 흐름과 도민용 화면을 검토하는
**독립 실행형 디자인 참고 시안**이다. 네이비 사이드바, 문서 중심 작업 영역, 단계별 진행 안내를
기준으로 실제 UI 개편을 요청한다. 기존 디자인 시스템의 정본이나 운영 서비스를 대체하는 코드는 아니다.

| 자료 | 용도 |
|---|---|
| [B안 참고 HTML](docs/design-evidence/ggc-legislative-studio-v2.html) | 업무·도민 화면과 주요 처리 흐름을 브라우저에서 확인 |
| [상세 적용 요청서](docs/design-evidence/legislative-studio-v2-implementation.md) | 메뉴 매핑, 구현 범위, 보존 조건, 검증·마이그레이션 기준 |
| [디자인 구현 이슈 #5](https://github.com/gyeonggi-council/ggc-design-system/issues/5) | 실제 UI 개편 작업과 완료 조건 추적 |
| [참고자료 PR #6](https://github.com/gyeonggi-council/ggc-design-system/pull/6) | 참고 시안·적용 명세·README 안내의 변경 내역 |

### 시안 확인 방법

1. 위 **B안 참고 HTML** 파일을 내려받아 브라우저로 연다. 서버·빌드·패키지 설치는 필요 없다.
2. GitHub 파일 보기에서는 HTML이 실행되지 않고 소스로 표시된다. 파일 화면의 **Download raw file**을 이용한다.
3. 가상 데이터로 화면과 흐름을 확인한다. 입력 내용은 브라우저의 `localStorage`에 저장될 수 있으므로
   개인정보·민감정보·운영 데이터는 입력하지 않는다.

### 실제 서비스 적용 시 구분할 사항

- **참고자료 등록과 실제 디자인 구현은 별개다.** 이 자료나 README의 추가만으로 운영 UI 적용이 완료되는 것은 아니다.
- HTML을 통째로 덮어쓰지 않고 기존 토큰·공통 컴포넌트로 재구성한다. 기존 업무 로직·데이터·경로·API·인증·권한은 보존한다.
- 가상 데이터와 `localStorage`, 모의 서명·AI·접수·알림·외부 연계는 시연용이다. 운영 기능은 별도로 구현·연결·검증한다.
- 데스크톱·390px 모바일·키보드 접근성과 기존 테스트를 검증하고, 별도 구현 브랜치와 PR로 제출한다. `main` 직접 변경·자동 병합·운영 자동 배포는 하지 않는다.
- ISP PPT 원본·내부 자료·자격증명은 공개 저장소에 포함하지 않는다.

### B안 실제 화면 캡처

<details>
<summary>B안 캡처 펼쳐보기 (PC 4장 · 모바일 3장)</summary>


아래는 [의안 스튜디오 2.0 B안 원본](docs/design-evidence/ggc-legislative-studio-v2.html)을
**가상 데이터 초기 상태에서 실행하여 새로 캡처한 화면**이다. 운영 서비스 적용 완료 화면이 아니다.
업무용 화면과 도민용 화면을 구분했으며, 기존 정본 컴포넌트 이미지는 아래의 접힌 참고 영역에 남겼다.
[캡처 기준·화면 경로](docs/design-evidence/screenshots/README.md)

### PC 화면 · 1440 × 900

**오늘의 의정: 대시보드와 이어서 작업하기**

![B안 PC 대시보드: 오늘의 의정](docs/design-evidence/screenshots/desktop-dashboard.png)

**의안 현황·조회: 검색·상태 필터와 의안 목록**

![B안 PC 의안 현황·조회](docs/design-evidence/screenshots/desktop-bills.png)

**문서 작업대: 초안 편집·처리 단계·다음 절차 안내**

![B안 PC 문서 작업대: 가상 비공개 초안](docs/design-evidence/screenshots/desktop-editor.png)

**도민 브리핑: 공개 예시 의안과 생활 중심 설명**

![B안 PC 도민 브리핑: 공개 예시 데이터](docs/design-evidence/screenshots/desktop-public.png)

### 모바일 화면 · 390 × 844

| 오늘의 의정 | 의안 현황·조회 | 문서 작업대 |
|---|---|---|
| ![B안 모바일 대시보드](docs/design-evidence/screenshots/mobile-dashboard.png) | ![B안 모바일 의안 목록](docs/design-evidence/screenshots/mobile-bills.png) | ![B안 모바일 문서 작업대](docs/design-evidence/screenshots/mobile-editor.png) |

모바일은 실제 390px 뷰포트의 첫 화면이다. 긴 목록·문서는 세로로, 넓은 표·처리 단계는 가로로 스크롤하여 확인한다.
전체 화면과 동작은 참고 HTML을 내려받아 확인한다.

</details>

## 기존 정본 컴포넌트 (별도 참고)

아래 이미지는 현재 정본 디자인 시스템의 컴포넌트 자료이며, 위 B안 화면과는 구분된다.
참고 시안의 추가만으로 토큰·컴포넌트·기존 예제가 변경된 것은 아니다.

<details>
<summary>기존 정본 팔레트와 컴포넌트 펼쳐보기</summary>

![경기도의회 공통 디자인 시스템 팔레트](design/examples/preview-palette.svg)

> 위 그림은 **정본에서 생성된 것**이다(`design/examples/build-preview.py`).
> 값을 옮겨 적지 않았고, 토큰이 바뀌면 다시 생성해야 하며,
> 낡으면 `check_design.py --canon` 이 잡는다.

컴포넌트 이미지는 `design/examples/` 갤러리를 `design/examples/build-shots.py`로 캡처한 생성물이다.
정본 CSS·갤러리가 바뀌면 기존 빌드 도구로 다시 생성하며, `check_design.py --canon`으로 검사한다.
[기존 갤러리](design/examples/index.html) · [기존 반응형 개선 기록](docs/audit/2026-09-15-responsive-ux-review.md) · [업무 배치 적용](docs/components/work-layout.md)

### 컴포넌트

| 페이지 헤더 `.ggc-page-head` — 제목은 본문에(ADR 0010) · 기본형/간결형, 설명과 주 단추는 필요할 때만(v3.1) |
|---|
| ![페이지 헤더](design/examples/shots/page-head.png) |

| GNB 경로부 `.ggc-gnb-page` — 브레드크럼만 |
|---|
| ![GNB 경로부](design/examples/shots/gnb-page.png) |

| 버튼 `.ggc-btn` | 배지 · 태그 `.ggc-badge` `.ggc-tag` |
|---|---|
| ![버튼](design/examples/shots/buttons.png) | ![배지](design/examples/shots/badges.png) |
| **카드 `.ggc-card`** | **통계 타일 `.ggc-stat`** |
| ![카드](design/examples/shots/cards.png) | ![통계](design/examples/shots/stats.png) |
| **표 `.ggc-table`** | **위저드 `.ggc-wizard`** |
| ![표](design/examples/shots/table.png) | ![위저드](design/examples/shots/wizard.png) |
| **Explore 필터 스트립 (조립)** | **체크박스 · 라디오 `.ggc-check` `.ggc-radio`** |
| ![필터 스트립](design/examples/shots/filter.png) | ![체크·라디오](design/examples/shots/checks.png) |
| **탭 `.ggc-tabs`** | **페이지네이션 `.ggc-pagination`** |
| ![탭](design/examples/shots/tabs.png) | ![페이지네이션](design/examples/shots/pagination.png) |
| **알림 · 콜아웃 `.ggc-alert`** | **빈 상태 · 오류 · 로딩** |
| ![알림](design/examples/shots/alerts.png) | ![상태 3종](design/examples/shots/states.png) |

</details>

## 공개 이력과 남은 주의점

2026-08-26 에 이력을 **orphan 커밋 하나로 재생성**해 public 으로 전환했다(「공개판」).
서비스 소스·k8s 매니페스트·DB 스키마는 애초에 들어 있지 않고, 예제 갤러리의
의안명·숫자·이름·날짜는 전부 가상이다(위원회 이름만 공개 정보, 사람 이름은 `이○○` 마스킹).
인프라 주소는 마스킹돼 있고, `.gitignore` 가
`.env`·`*.pem`·`*.key`·`*-jwk.json`·`.mcp.json`·kubeconfig 를 막는다.

2026-08-30 에 과거 blob 에 남아 있던 원문 IP 를 `git filter-repo` 로 **전체 이력에서 치환**하고
전 브랜치를 다시 밀었다(커밋 해시가 그때 전부 바뀌었다). 그 이전 해시를 참조하는 외부 기록은 낡은 것이다.

공개 상태에서 계속 지킬 것 —
- **마스킹을 되돌리는 커밋을 만들지 않는다.** `python tools/check-links.py` 가
  절대경로(`D:\`·`/d/…`)와 원문 IP 패턴을 문서·코드 전반에서 잡는다.
- **의회 마크 외의 CI 자산은 넣지 않는다.** 가로조합 로고 3판·축약 로고·슬로건은
  기관의 대외 배포 판단이 나기 전까지 보류한다(슬로건은 신영복 선생 캘리그래피 기반이라
  마크와 별개의 판단이 필요하다).

## 라이선스·자산

의회 마크(`design/brand/assembly-mark.png`)는 경기도의회 공식 홈페이지가 OG 이미지로
쓰는 파일이다. 출처와 파생 근거는 [design/brand/SOURCE.md](design/brand/SOURCE.md).

Pretendard GOV 1.3.9 가변은 **SIL Open Font License 1.1** 이며 원문을
[design/fonts/OFL.txt](design/fonts/OFL.txt) 에 함께 배포한다 — 재배포 시 이 파일을 유지한다.
예약 서체명("Pretendard")은 수정본에 쓸 수 없다.

자체 호스팅한다. **외부 CDN 을 링크하지 않는다** — 망분리 환경에서
요청이 나가지 않아 글꼴이 폴백으로 떨어진다.
