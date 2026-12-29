# Changelog

소비자(11개 서비스)에게 영향이 있는 변경을 적는다.
**토큰 파일 바이트가 바뀌는 변경은 D1 재복사가 필요하다** — 그런 항목은 ⚠ D1 로 표시한다.

## [4.4.2] — 2026-12-29 ⚠ D1(`ggc-tokens.css` · `ggc-components.css` · `ggc-public.css` · `ggc-looks.css`) · 키보드 초점 테두리를 진하게

사용자 결정(12-29) — 초점 테두리를 진하게 한다. 흰 바탕에서 1.34:1 이라 키보드로 옮긴 자리가 잘 보이지 않았다(기준 3:1).

- **토큰 v4.4.2** ⚠ D1 — `--ggc-focus-ring` 의 진하기 .20 → .75(흰 위 3.70:1 · 2차 단추 바탕 위 3.25:1). 두께와 색은 같다. 「대비 높이기」 설정에서는 의회 남색 그대로(6.61:1).
- **컴포넌트 v4.4.2** ⚠ D1 — 위저드의 「지금 단계」 테가 초점 링을 빌려 쓰던 것을 회색 테로 나눴다(보이는 모양은 거의 같다). 검색칸의 초점은 바깥 상자에 하나만 그린다.
- **고른 항목의 초점** ⚠ D1 — 고른 세그먼트와 대민 옆 메뉴의 「지금 쪽」에서 초점 테두리가 아예 그려지지 않던 것을 고쳤다. 2번 유형의 남색 머리 안 검색칸은 흰 선으로 그린다.
- **Tier 2** — 초점 링 `ring-ring/75` · 스텝퍼 · 검색이 같은 규칙을 쓴다.
- **검사** — `check_design.py --canon` 이 초점 링의 대비를 잰다. 3:1 아래면 FAIL 이다.
- **서비스가 할 일** — 그 화면을 다음에 고칠 때 쓰는 CSS 를 다시 복사한다. 크기가 그대로라 배치는 바뀌지 않는다. `--ggc-focus-ring` 을 장식으로 쓴 자리가 있으면 다른 색으로 바꾼다.

## [4.4.1] — 2026-12-29 · 갤러리 첫 화면 — 고른 뒤 할 말 · 도입 순서 · 진짜 검색 (토큰 · 부품 CSS · 동작 무변경)

사용자 지시(12-29) — 첫 화면 검토에서 나온 심각한 것 3건과 틀린 안내 7곳을 고친다. 검색은 "진짜 검색으로 만든다".

- **갤러리 검색** — 개요 · 토큰 · 부품 쪽의 머리 검색이 의안 목록으로 가서 0건을 내던 것을 고쳤다. 화면 · 부품 · 토큰 · 유형의 이름이나 클래스를 치면 그 자리로 간다. 목록 `design/examples/search-index.js` 는 `build-standalone.py` 가 메뉴와 제목에서 만든다. 부품과 토큰 쪽의 절마다 주소가 생겼다(`components.html#s-btn`).
- **3분 도입** — CSS 두 개만 복사하라던 안내를 고쳤다. 그대로 하면 휴대폰 「전체메뉴」와 글꼴이 없었다. 동작 · 아이콘 · 글꼴 · 유형 파일을 더했고, 명령을 그대로 붙여 넣을 수 있다.
- **고른 뒤 할 말** — 유형 그림 아래에 「2번, 목록 화면으로 만들어 주세요.」를 두었다.
- **틀린 안내** — 옛 판 번호 · 머리 높이 · 글꼴이 없다는 말 · 스타일시트가 없다는 말 · 색값이 하나도 없다는 말 · 대시보드와 위저드 설명을 실제에 맞췄다.
- **서비스가 할 일** — 없다. 옛 안내대로 CSS 두 개만 복사한 서비스는 `ggc-behaviors.js` 가 있는지 본다.

## [4.4.0] — 2026-12-27 · 공통 값은 화면에서 고친다 (토큰 · 부품 CSS · 동작 무변경)

사용자 지시(12-27) "공통 값부터 고칠 수 있게 가이드 웹사이트 만들어줘". 결정: [ADR 0021](docs/decisions/0021-tune-shared-values.md).

- **공통 값 고치기** 신설 `design/examples/tune.html` — 견본 화면 16개를 보며 글자 크기 · 높이 · 안쪽 여백 · 모서리 · 회색의 진하기를 고친다. 대비 · 목록 줄 수 · 넘침을 바로 계산한다. 쓰는 법은 [guides/tune.md](docs/guides/tune.md).
- **저장** — 「반영」이 GitHub 글을 만들고 `.github/workflows/tune.yml` 이 받아 검사한다. 통과하면 토큰 · 계약 · 생성물 · CHANGELOG 를 고쳐 main 에 저장하고, 걸리면 저장하지 않고 이유를 답한다. 저장소에 쓸 권한이 있는 계정만 된다.
- **도구** — `design/tunable.json`(고칠 수 있는 값과 범위) · `tools/tune.py` · `tools/tune-save.sh` · `tools/check-tune.cjs`.
- **화면 검증 도구** — `visual-check.cjs` 가 스크롤 칸에 가려진 단추를 「겹침」으로 세던 것을 고쳤다. 눈에 보이는 부분끼리 겹치는 것은 그대로 잡는다.
- **서비스가 할 일** — 없다. 이 화면으로 값을 고친 뒤에는 그때의 항목(⚠ D1)을 따른다.

## [4.3.0] — 2026-12-26 · 4번 나란히형 · 화면은 그려 보고 고친다 (토큰 · 부품 CSS · 동작 무변경)

사용자 지시(12-26) "레포지토리에 다른 유형로 해서 디자인을 만든후 올려줘". 결정: [ADR 0020](docs/decisions/0020-panes-look-and-visual-loop.md).

- **유형 v4.3** — 4번 나란히형 `data-ggc-look="panes"`: 왼쪽 아이콘 메뉴 줄, 옅은 바탕 위에 나란히 놓인 흰 판 둘. 목록을 떠나지 않고 고른 건의 내용을 옆에서 본다. 새 토큰 · 새 색은 없다. 1번 · 2번 · 3번의 모양은 같다.
- **화면 검증 도구** 신설 `tools/visual-check.cjs` — 아무 화면이나 390 · 768 · 1024 · 1440 으로 찍고 넘침 · 숨은 열 · 잘림 · 겹침 · 어긋난 시작선 · 여백 · 작은 단추 · 작은 글자 · 위계 · 콘솔 오류를 잰다. 결함이 있으면 exit 1.
- **스킬** — 읽기 → 만들기 → 그리기 → 보기 → 고치기를 결함 0 까지 되풀이한다. 증거에 태블릿(768×1024)을 더했다. `install-skill.sh` 가 `~/.agents/skills`(Codex 등)에도 링크한다.
- **DESIGN.md** — v3 때의 문장(남색 주 단추 · 그림자 없는 카드 · 문자 기호 배지)을 지금 정본에 맞췄다. 잉크 강조 · 그림자 셋 · 움직임 · 글자 크기 · 폭 경계 · 유형 넷을 더했다. 폭 경계는 정본 CSS 에서 읽는다.
- **서비스가 할 일** — 없다. 4번으로 새로 만드는 서비스는 `ggc-looks.css` 를 함께 복사한다.

## [4.2.1] — 2026-12-25 ⚠ D1(`ggc-components.css` · `ggc-public.css`) · 빈 입력칸의 테두리를 진하게 (토큰 무변경)

사용자 지시(12-25) "테두리를 더 진하게 해줘". 흰 바탕의 흰 칸은 선이 곧 입력 영역 표시인데 1.41:1 로 옅었다.

- **컴포넌트 · 대민 v4.2.1** ⚠ D1 — 글 · 여러 줄 · 셀렉트 · 날짜 · 검색 · 리스트박스 필터의 선을 `--ggc-text-faint`(흰 위 3.05:1, WCAG 1.4.11)로. 체크박스 · 라디오가 이미 쓰는 선이라 새 색 · 새 토큰은 없다. 단추 · 카드 · 표의 선, 비활성 칸, 오류 · 초점 색은 그대로다.
- **대비 높이기**(`prefers-contrast: more`) — 입력칸 선 1.87:1 → 4.64:1.
- **Tier 2** — `input` · `textarea` · `select` · `native-select` · `input-group` · `listbox` 의 필터가 같은 선을 쓴다. 테마의 `--input` 은 그대로다(단추 · 스위치 · 비활성 바탕이 함께 쓴다).
- **서비스가 할 일** — 그 화면을 다음에 고칠 때 두 CSS 를 다시 복사한다. 크기가 그대로라 배치는 바뀌지 않는다.

## [4.2.0] — 2026-12-24 ⚠ D1(`ggc-behaviors.js` 만) · 디자인 유형 셋 · README 는 그림으로 고른다 (토큰 · 부품 CSS 무변경)

사용자 지시(12-24) "이거는 한 가지 유형이고 추가로 두 가지 유형을 더 좀 만들어 봐" · "이미지만 딱 딱 딱 보고 선정할 수 있으면 되거든". 결정: [ADR 0019](docs/decisions/0019-three-looks.md).

- **유형 v4.2** 신설 `design/ggc-looks.css`(선택 파일) — 2번 넓은 표형 `data-ggc-look="wide"` · 3번 한 건 집중형 `data-ggc-look="single"`. 새 토큰 · 새 색은 없다. 지금까지의 모양은 1번이다.
- **동작 v4.2** ⚠ D1 — 두 칸 작업대(`.ggc-split`)가 칸을 바꿀 때 초점을 옮기는 조건을 「폭 1100 이하」에서 「다른 칸이 숨었을 때」로 바꿨다. 3번은 넓은 화면에서도 한 칸이라 초점이 사라졌다. 1번 화면의 동작은 같다.
- **갤러리** — 유형 견본 `looks/`(현황 · 목록 · 답변 작성). 같은 마크업을 `?look=` 으로 바꿔 본다. 개요 첫머리에 고르기 그림.
- **README** — 첫머리를 디자인 셋 · 화면 아홉의 그림으로 바꿨다. 설명 · 판 이력 · 말 풀이는 접거나 개발자용으로 옮겼다. 고르기 그림은 `build-shots.py` 가 이름표까지 만든다.
- **검사기** — D6 가 유형 파일의 새 값 · 상태색 · 글꼴 덮어쓰기 · 없는 클래스를 막는다. `check-responsive.cjs` 가 유형 견본의 넘침 · 메뉴 잘림을 본다.
- **서비스가 할 일** — 1번을 쓰는 서비스는 급히 할 일이 없다(다음 재복사 때 `ggc-behaviors.js` 를 함께 맞춘다). 2번 · 3번으로 새로 만드는 서비스는 `ggc-looks.css` 를 함께 복사한다.

## [4.1.0] — 2026-12-23 ⚠ D1 · 업무 화면의 기본값 — 핵심만 화면에, 한 줄로, 한 장에

사용자 지시(12-23) "불필요한 그 정보들을 … 장황하게 쓴 경우들이 많이 있거든 … 표시를 안 했으면 좋겠어" · "중요한 정보들은 툴팁이나 이런 걸로 좀 안내했으면 좋겠고" · "업무 시스템에서 좀 효율적인 UI UX".
10-26 의 지시(보조 정보는 한 번 눌러서 — ADR 0017)와 11-13 점검 수정도 이 판에 함께 담았다. 결정: [ADR 0017](docs/decisions/0017-key-info-on-screen-details-on-demand.md) · [ADR 0018](docs/decisions/0018-work-screen-defaults.md).

- **컴포넌트 v4.1** ⚠ D1 — 신설
  - §51 `.ggc-shell--work`: 상단 한 줄, 경로 줄 · 바닥 글 없음, 한 장 화면 `.ggc-shell-main--fill`, 휴대폰 화면 이름 `.ggc-gnb-now` 와 세 칸 전체메뉴
  - §52 `.ggc-toolbar`(`--pane` · `--foot`) · `.ggc-btn--icon` · `.ggc-table--lead` · §53 `.ggc-lines` · §3 `.ggc-stat-strip`
  - §49 정보 서랍 `.ggc-modal--sheet` · §50 토글팁 `.ggc-toggletip` · §9 왼쪽 메뉴 완전 숨김 `data-ggc-lnb-collapse="hide"`
- **고친 것** ⚠ D1 — 문서 맞춤 `data-fit`(쪽 · 폭 · 두 쪽) · 숨은 칸에서 쪽 번호가 마지막 쪽으로 나오던 것 · 휴대폰 탭(넷까지 한 줄, 다섯부터 격자) · 툴팁 위로 포인터를 옮기면 닫히던 것 · 결과 표의 열 폭은 9열 표에만.
- **토큰 v4.1** ⚠ D1 — 값은 그대로다. 대민 프로필을 화면 일부에만 켰을 때 제목 크기가 업무 크기로 남던 것을 고쳤다. **대민 v4.1** ⚠ D1 — 가득 폭 히어로 바로 밑에 첫 제목이 붙던 것.
- **서명 패드** — 쓰는 동안과 손을 뗀 뒤 0.6초까지 칸 크기를 묶고, 획을 곡선으로 잇고 새 토막만 그린다. 휴대폰에서 칸이 흔들리던 것을 고쳤다.
- **갤러리** — 업무 화면 다섯을 다시 썼다. 화면에는 최종 모습만 있고 설명 · 시연 단추가 없다. `process.html`(발언 영상 추출) 신설. 부품 쪽의 이유 설명은 접었다.
- **검사기** — 업무 화면에 바닥 글을 요구하지 않는다. `check-responsive.cjs` 가 한 장 · 가림 · 제자리 · 첫 결과를 본다.
- **명령줄 도구** — `ggc.py component <id>` 가 나중에 등록한 부품에서 접근성 문서를 가리키던 것. 그 부품의 문서를 연다.
- **기록** — [less.md](docs/guides/less.md) 를 줄이고 판정 질문 셋과 충돌 순서를 넣었다(R 번호는 그대로). toolbar · lines · sheet · toggletip 신설.
- **서비스가 할 일** — 재복사 네 파일(`ggc-tokens.css` · `ggc-components.css` · `ggc-public.css` · `ggc-behaviors.js`). **색 · 크기 값은 하나도 바뀌지 않았다.** `.ggc-shell--work` 를 더하지 않은 화면의 배치는 바뀌지 않는다. 새 화면과 다음에 고칠 화면부터 쓴다.

## [4.0.1] — 2026-11-07 · Tier 2 테마가 Tailwind 그림자 · 전환 이름까지 토큰으로 (토큰 · 정본 CSS 무변경)

사용자 지시(11-07) "github.com/tailwindlabs/tailwindcss 이거 적용할게 있으면 적용해줘". Tailwind 4.3.5 의 기본 테마 이름 가운데 Tier 2 공식 소스가 쓰는데 토큰이 대 주지 않던 것을 메웠다.

- **그림자** — shadcn 공식 소스의 `shadow-sm` · `shadow-md` · `shadow-lg` · `shadow-xl` 이 Tailwind 기본 리터럴로 그려지고 있었다(메뉴 · 팝오버 · 셀렉트 · 시트 · 차트 툴팁). `@theme inline` 에서 일곱 이름을 토큰 셋으로 접는다 — `2xs`~`sm` = low · `md` = med · `lg`~`2xl` = high. Tier 1 의 카드 · 메뉴 · 모달 깊이와 같다.
- **전환 시간** — `--default-transition-duration` = `--ggc-motion-fast`. 공식 소스의 `transition-all` 이 Tier 1 hover · 포커스 속도를 따른다.
- **`ggc-theme` 매핑을 v4.0 으로 바로잡음** — 4.0.0 에서 참고본 `registry/ggc/styles/ggc.css` 만 잉크 계열로 바뀌고, 배포되는 `public/r/ggc-theme.json` 은 `--primary` = 남색 그대로였다. 생성기 `tools/build-registry-json.py` 가 이제 매핑을 참고본에서 읽는다 — 두 곳에 적지 않으니 다시 갈라지지 않는다.
- **확인** — Tailwind 4.3.5 로 공식 소스를 컴파일해 그림자 유틸리티가 토큰을 가리키고 기본 그림자 리터럴이 0 임을, Chromium 계산 스타일로 팝오버 = med · 시트 = high · 전환 125ms 임을 봤다.
- **들여오지 않은 것** — 글자 크기 이름(`text-sm` 등)은 Tailwind 스텝과 토큰 스텝의 이름이 한 칸 어긋나 매핑하면 공식 소스 본문이 줄어든다(기존 방침 그대로). `drop-shadow-*` · `inset-shadow-*` 는 대응 토큰이 없다. 4.2~4.3 의 새 유틸리티(`scrollbar-*` · 논리 속성 · `zoom-*`)는 쓸 자리가 없다.
- **서비스가 할 일** — Tier 1 은 없음(D1 재복사 불필요). Tier 2 는 `npx shadcn add @ggc/ggc-theme -o` 로 테마를 다시 받는다.

## [4.0.0] — 2026-11-07 ⚠ D1 · Astryx 식 모양·깊이·중립색 · 주 강조는 잉크 · 부품 셋

사용자 지시(11-07) "디자인 자체도 바꾸고 싶어" — 범위 **모양·깊이·중립색 + 주색 체계 + 부품 추가**, 정본에 바로, 글자 크기·밀도는 그대로. 결정: [ADR 0016](docs/decisions/0016-astryx-look-ink-accent.md).
이전 안내: [docs/migration/v3.2-to-v4.md](docs/migration/v3.2-to-v4.md). 다크 모드 · 회색 바탕 · 주색 폐기는 들여오지 않았다(표는 ADR).

- **토큰 v4.0** ⚠ D1 — 신설 `--ggc-accent` / `-hover` / `-active` / `--ggc-on-accent` / `--ggc-accent-muted` / `-strong`(잉크 강조 · 선택 배경) · `--ggc-radius-full` · `--ggc-shadow-low/-med/-high` · `--ggc-hover-tint` / `-pressed-tint` · `--ggc-motion-fast/-medium/-slow`.
  중립 램프 전부 OKLCH 재생성(의회 남색 색상각 · 차가운 회색 · AA 유지) · 모서리 6/4/12 → **10/6/12** · `--ggc-border` 한 단계 옅게 · `--ggc-shadow` = low 별칭. 남색 · 상태색 · 치수 · 서체 무변경. 이름은 늘기만 했다.
- **컴포넌트 v4.0** ⚠ D1 — 주 버튼 · 체크 · 라디오 · 스위치 · 칩 선택 · 현재 단계 · 탭 밑줄 · 현재 쪽 · 진행 막대 · 스피너 · 선택 배경(LNB · 리스트박스 · 메뉴 · 작업대 전환) · 표 머리선 · 스킵 링크가 **잉크**로. 2차 버튼 회색 채움 · ghost hover 반투명.
  카드 · KPI `--ggc-shadow-low`, 메뉴 · 토스트 `-med`, 모달 `-high`. 알약 999px → `--ggc-radius-full`. **§45~§48 신설**: `.ggc-segmented` · `.ggc-avatar` · `.ggc-agent`(AI 작업 상태 7종) · 고대비 보강.
- **대민 v4.0** ⚠ D1 — 현재 메뉴 · 사이드 내비 현재 항목이 잉크 + 중립 선택 배경. 전체메뉴 `-med`. 히어로 · 사이드 내비 머리 · 로고의 남색은 그대로.
- **Tier 2** — `ggc-theme` 매핑 `--primary` · `--accent` · `--secondary` · `--sidebar-*` → 잉크 계열 · `card` 에 low 그림자 · 블록 8(qr-login · stepper · shell · file-upload · side-nav · listbox · public-header · prose) 선택 색 정리. `toggle-group`(= 세그먼트) · `avatar` 설명 갱신. 레지스트리 재빌드.
- **기록** — 계약 §2 · §3(v4.0 색인 · 잉크 규칙) · 토큰 가이드 · [states.md §11](docs/guides/states.md) · 패밀리 셋 · 부품 기록 3 신설 · button/card · KRDS 정렬(모서리 6·10·12) · 스킬 참조 2 · 갤러리 3쪽(세그먼트 · 아바타 · AI 작업 상태) + 토큰 쪽(깊이 세 단계) · 인벤토리 3행(단계 14).
- **생성물** 전부 재생성 — DESIGN.md · 팔레트 SVG · 합본 · README 미리보기 PNG · PPT · registry.json · public/r.
- **서비스가 할 일** — 재복사 · 서비스 CSS 의 남색 주 버튼 덧칠 제거 · Tier 2 는 `ggc-style` 재설치. 글자 크기 · 밀도는 그대로라 리플로우가 없다.

## [3.3.0] — 2026-11-06 · 사람과 에이전트가 같은 시스템을 쓴다 (문서·도구만, CSS·토큰 무변경)

사용자 지시(11-06) "github.com/meta/astryx 이거 참고해서 전면 개편해줘". Astryx(Meta, 공개 디자인 시스템)의 **구성 방식**을 들여왔다 — 지시면 하나 · CLI · 권위 있는 지식 기록 · 패밀리 · 의도별 PR · 생성 평가.
기술(React/StyleX · npm · 테마 · 다크)은 들여오지 않았다 — 이유는 [ADR 0015](docs/decisions/0015-one-system-for-humans-and-agents.md).

- **`AGENTS.md` 신설** — 사람 · 에이전트 공용 정본 지시면(원칙 넷 · 부트스트랩 다섯 명령 · 두 종류의 일 · 철칙(검사기 ID 와 짝) · 생성물 표 · 흐름 · 지도 · 명령 한 장). `CLAUDE.md` 는 그것을 끌어오고 Claude Code 전용 넉 줄만. 스킬 §0 이 CLI 부트스트랩을 가리킨다.
- **CLI `tools/ggc.py`** — 표준 라이브러리만. `docs <주제> --dense`(토큰 · 프로필은 정본에서 실시간) · `component --list|<id> --markup` · `template --list|<id> --markup` · `icon --list` · `specs --for|--diff` · `check` · `upgrade` · `knowledge` · `vibe`.
- **지식 기록 레지스트리 `docs/records.tsv`** — 기록 139개에 kind · authority(current/draft/archived) · governs(경로 글롭 · `class:.ggc-*`) · owner. 검사기 `tools/check-knowledge.py` K1~K6 (등록 · 값 · 지배 범위 실재 · draft 위치 · 템플릿 분리 · 인벤토리 범위) — `check-all.sh` · CI 에 추가.
- **새 기록** — `docs/architecture/system.md`(세 층 · 두 Tier · 두 프로필 · 경계 · 불변 조건 10) · `docs/families/`(입력 컨트롤 · 뜨는 층 · 상태 보이기 · 셸) · `docs/contributing/`(PR 절차 · 쓰기 기준표 W1~W9 · 부품 한살이) · `docs/specs/`(draft 전용) · `docs/templates/knowledge/`(틀 5종).
- **화면 틀 레지스트리 `design/templates.tsv`** — 갤러리 14쪽을 틀로(프로필 · 패턴 · 처방 문서 · 절).
- **PR 의도 템플릿 5종** `.github/PULL_REQUEST_TEMPLATE/`(canon ⚠ D1 · record · gallery · registry · tooling) + 기본 템플릿.
- **vibe test `tools/vibe-test/`** — 과제 7종(업무 4 · 대민 2 · 작업대 1), 에이전트에게는 AGENTS.md 만. 채점은 `check_design.py --gate` + 기록에 있는 규칙(h1 위치 · 이모지 · 프로필 · 셸 부품). `--self-check` 가 갤러리로 채점기를 검증(CI).
- **README** 개발자용 앞부분 — 원칙 넷 · 세 층 · 같은 명령. `docs/README.md` 에 구조 · 패밀리 · 기여 절. 플러그인 판 3.3.0.
- **D1 재복사 불필요** — `ggc-tokens.css` · `ggc-components.css` · `ggc-public.css` · `ggc-behaviors.js` · `ggc-icons.svg` 바이트 그대로. 생성물도 그대로다.

## [3.2.2] — 2026-10-25 ⚠ D1 · 서명 패드가 좁은 화면에서 넘치던 것

출석 서비스에 v3.2 를 옮기다 잡았다 — 페이지 안에 둔 `.ggc-signature`(문서의 기본 마크업)가 400px 보다 좁은 화면에서 본문 밖으로 나갔다(390 에서 26px · 320 에서 96px).
갤러리는 서명 패드를 전체 화면 창 안에만 둬서(`aspect-ratio: auto`) 드러나지 않았다.

- **컴포넌트 v3.2.2** ⚠ D1 — §41 `.ggc-signature` 열 `minmax(0, 1fr)` · `.ggc-signature-pad` `width: 100%`. 원인: 비율을 가진 격자 칸은 늘어나지 않고 높이 하한(`--ggc-space-11` × 2) × 5/2 = 400px 폭이 됐다.
  좁은 화면에서는 높이 하한이 이겨 비율이 조금 낮아진다. 1440 · 전체 화면 창의 패드 크기는 그대로다.
- §41 「다시 쓰기」 단추 `flex-shrink: 0` — 상태 문구(「서명을 입력했습니다 — 아직 제출되지 않았습니다」)가 길면 단추 글자가 두 줄로 눌렸다(390 · 360 · 320).
- 문서 `components/signature.md` 프로필 절에 한 줄. 새 값 · 새 선택자 없음(기존 선택자에 속성만).
- 이 결함을 서비스 CSS 로 막아 둔 곳(`ggc-member-attendance` 의 `globals.css` 두 줄)은 재복사 뒤 그 줄을 지운다.

## [3.2.1] — 2026-10-25 ⚠ D1 · 상단 통합서비스 띠 기본 숨김 · 1인 링크 화면 셸 예외 승인

사용자 결정(2026-10-25) "상단 띠는 숨기고, 1인 링크 예외는 그대로 승인해".

- **토큰 v3.2.1** ⚠ D1 — `.ggc-utility-bar` 기본 `display: none`. v1.2 플랫폼 판의 2026-08-25 결정과 같다 — 서비스 간 이동은 GNB 와 SSO 가 맡는다.
  마크업은 지우지 않는다(검사기 D3 가 존재를 본다). 띠가 필요한 문서 허브만 서비스 CSS 에서 `display` 를 되돌린다. 값 · 다른 선택자는 그대로다.
- **계약** §2 에 띠 기본 숨김 · §9 휴대폰 1인 링크 화면(`.ggc-solo`)의 대민 셸 생략을 **사용자 승인**으로 적었다(문구는 그대로).
- **문서** `components/shell.md` · `guides/layout-shell.md` · 스킬 `SKILL.md` · 이전 안내 `migration/v3.1-to-v3.2.md`(v1.2 사본을 옮겨도 띠가 다시 나타나지 않는다 · v3.0/v3.1 사본은 재복사하면 띠가 사라진다) · 갤러리 첫 쪽 안내 문구.

## [3.2.0] — 2026-10-24~25 ⚠ D1 · GitHub 식 정돈 · 서비스 부품 다섯 · 판 갈라짐 바로잡기 · 휴대폰 메뉴 오른쪽 · 같은 부품 규칙

사용자 지시 "모든 서비스 목록을 참고해서 UI/UX 개선 · GitHub UI·claude.ai 도 고려". 서비스 18개 실측(정본 v3 6 · **v1.2 사본 12**) ·
세션 기록 속 화면 발언 1,076건 · Primer/claude.ai 공식 문서 조사 · Codex(gpt-6-astra, ultra) 교차 검토 2회. 결정: [ADR 0013](docs/decisions/0013-github-tidy-and-shared-parts.md).
이전 안내: [docs/migration/v3.1-to-v3.2.md](docs/migration/v3.1-to-v3.2.md).

- **토큰 v3.2** ⚠ D1 — 면은 흰 바탕 + 테두리: `--ggc-bg` #eef1f5 → #ffffff · `--ggc-border` #e6ebf1 → #d5dce5 · `--ggc-shell-border` #e2e7ee → #d5dce5 ·
  `--ggc-radius/-sm/-lg` 10/6/14 → 6/4/12 · `--ggc-shadow-primary` → none · 고대비(prefers-contrast) 테두리 #b9c6da. **새 색 없음**(전부 이미 있던 값).
  유틸리티 바 「통합서비스」 라벨 #9cb0cd(4.02:1) → #c9d6ea(6.04:1).
- **컴포넌트 v3.2** ⚠ D1 — 제목 굵기 600(카드 머리 · 행 제목 · 페이지 제목 · 알림 · 모달 · 토스트 · 빈 상태 · `.ggc-h1~3`) · ≤900px 액션바가 저장 상태를 숨기지 않는다 ·
  체크·라디오 상자 테두리 → `--ggc-text-faint`(3.07:1, WCAG 1.4.11). **파일 끝 §38~§44 신설**(기존 선택자 무변경): `.ggc-progress` · `.ggc-job`(긴 작업 진행, 상태 8종) ·
  `.ggc-solo`(휴대폰 1인 링크 화면, 100svh · 글자 크게) + `.ggc-modal--full` · `.ggc-signature`(서명 패드) · `.ggc-viewer`(문서 미리보기 틀) · `.ggc-split`(좌우 두 칸) · 고대비 보강.
- **동작 v3.2** ⚠ D1 — `ggc-behaviors.js` ⑪ 경과 시간·오래 걸림 ⑫ 글자 크게·iOS 키보드 ⑬ 서명(획 보존·비율 유지) ⑭ 문서 보기(배율·쪽) ⑮ 두 칸(끌기·키보드·좁게/넓게·폭 기억) ·
  ② 모달 `--full` 이 열린 동안 뒤 문서 고정.
- **가이드** 신설 [docs/guides/states.md](docs/guides/states.md) — 기다림 시간 기준 · 저장과 제출 · 폼 오류 · 못 쓰는 이유 · 빈 화면 넷 · 기능 저하 · 알림 위치 · 상태 사전 · 상자 하나에 행 목록.
  `components/toast.md`: 토스트는 기본 알림 수단이 아니다. 부품 문서 6 신설. 계약 §2 · §3 · §9(1인 링크 화면은 대민 셸 생략) · §12 신설.
- **갤러리** `workbench.html`(두 칸 + 문서 보기 + 긴 작업 — 상태 바꾸기) · `public/solo.html`(휴대폰 1인 링크 + 서명 전체 화면 창) 신설 · 대시보드 행마다 반복되던 같은 아이콘 받침 제거 · 전 쪽 LNB 두 항목.
- **검사기** D1 이 사본의 판을 적는다(「사본 v1.2 · 정본 v3.2 — 옛 판이다」) · `.claude`(worktree 사본) 건너뜀 · Next `app/favicon.ico` · Docusaurus `favicon:` 를 선언으로 인정.
- **도구** 신설 `tools/sync-canon.py` — 사본을 최신 / 공식 옛 판 / 현지 수정본으로 가르고, `--apply` 는 공식 옛 판만 바꾼다(기본은 미리보기).
- **정정** ADR 0012 · less.md 근거의 "화면마다 핵심 버튼 하나만 강조하고"(10-06)는 사용자 본인 말이 아니라 붙여넣은 검토문 속 문장이었다.
- **저장소 밖(플랫폼 폴더)** 새 서비스 틀 `_template` 의 사본을 v1.2 → v3.2 로(옛 사본 보관) · 배포 게이트 스윕이 v3 정본의 검사기를 부른다(v3 서비스 넷의 거짓 MISMATCH 해소, v1.2 서비스는 MISMATCH 로 드러남).
- **기존 서비스는 일괄로 옮기지 않는다** — 그 화면을 다음에 고칠 때 `sync-canon.py` 로 재복사하고 화면을 확인한다.

**10-25 추가 — 모든 쪽이 같은 부품 규칙**(사용자 지시 "모든 디자인 페이지에 동일하게 · CI 왼쪽이면 햄버거 오른쪽? 바닥 메뉴?"). 갤러리 18쪽 + 목업 41장을 Codex(ultra, 하위 에이전트 다섯)가 감사. 결정: [ADR 0014](docs/decisions/0014-mobile-menu-right-and-shared-rules.md).

- **셸** ⚠ D1 — ≤900 GNB 는 CI 왼쪽 · 「전체메뉴」 오른쪽, LNB 는 **오른쪽 서랍**(대민 셸과 같은 자리·폭·머리 「전체메뉴」+닫기). PC 접기는 `[data-ggc-lnb-toggle]`(GNB 맨 앞)로 나눔 —
  behaviors 가 두 단추를 만들고 옛 마크업의 서랍 단추는 맨 끝으로 옮긴다(서비스 마크업 변경 불필요). ≤600 GNB 검색은 아이콘으로 접혔다가 누르면 펼쳐진다. **바닥 탭바는 두지 않는다.**
- **같은 부품 한 모양** ⚠ D1 — 모서리 리터럴 → 토큰(카드·KPI·위저드 `--ggc-radius-lg` · 입력·작은 단추·아이콘 상자 `--ggc-radius` · 태그 `--ggc-radius-sm`, 태그 글자 `--ggc-text-xs`) ·
  카드 머리·바닥 여백 = `--ggc-row-pad` · `.ggc-work` 에만 있던 카드·KPI·행·페이지 머리·휴대폰 보정을 기본 부품으로(`.ggc-work` 는 배치만).
- **목록 행** ⚠ D1 — 제목 16 · 자르지 않고 줄바꿈 · `.end` 에 단추가 있으면 상태 위 · 단추 아래 · 오른쪽 끝(사용자 확정) · 휴대폰은 늘 세로. 의안 목록 카드도 같은 구조.
- **한글 줄바꿈** ⚠ D1 — 셸 뿌리 `word-break: keep-all` · 넓어진 표는 `.ggc-table-wrap` 안에서 가로로.
- **휴대폰 보정 공통** ⚠ D1 — 페이지 머리 세로 · 단추·페이지 이동 40 · 입력 16 이상 · KPI 두 칸(≤380 한 칸) · 액션바 안전 영역.
- **대민** ⚠ D1 `ggc-public.css` v3.2 — ≤900 사이드 메뉴 숨김(전체메뉴로 — 2단계 항목은 전체메뉴에도) · 전체메뉴 머리 굵기 600 · 메인 검색칸 높이 유지.
- **갤러리** 서랍 단추 마크업 · 대민 전체메뉴 「의안 처리 절차 안내」 · 낡은 설명(버튼 42 · 모서리 10/14 · 카드 radius 14) · 바닥글·쪽 머리 판 표기 v3.2 로.

## [3.1.0] — 2026-10-18 · 덜어내기 — 필요한 정보부터 보이게 한다 (문서·갤러리만, CSS·토큰 무변경)

다섯 서비스(주간업무보고 · 지식창고 · 의원 설문 · 조례 · 실시간 자막)의 세션 기록에서 화면에 대한 사용자 말을 모두 모아 대조했다.
되풀이된 지적은 "칸이 크다"가 아니라 **"보이는 종류가 많다"**("불필요한 고정된 글자들이 많아서 확인하기 어렵네요", "현재 뭘 해야 되는지 상태만").
가이드의 몇 문장(설명 한 줄 + 주 액션, KPI 정확히 4, 인사말, 표 필수 열, "아니오가 셋을 넘으면")이 오히려 정보를 더 넣게 했다. 결정: [ADR 0012](docs/decisions/0012-show-what-is-needed.md).
Codex(gpt-6-astra) 교차 검토 반영 — "없앤다"가 아니라 **"언제 보여 주나"** 로 썼다.

- **신설** [docs/guides/less.md](docs/guides/less.md) — 규칙 10개(각각 판정법) · 사용자가 실제로 빼라고 한 군더더기 열 가지 · 제목 기본형/간결형 · 기존 서비스 적용 원칙 · 근거(사용자 말 15건).
- **계약** §2(설명 줄 기본 없음 · 제목 기본형/간결형) · §11 신설 · 완료 정의 ⑫. ADR 0010 은 0012 가 일부 대체(제목 구조는 그대로).
- **스킬** 결정 트리에 「누가·무엇을 하러 오나」와 덜어내기 단계 · Phase 4 규칙 0 · 완료 목록 2줄.
- **archetypes** Monitor(KPI 0~4 · 다음 행동을 바꾸는 숫자만 · 인사말 없음) · Explore(건수는 결과 요약 한 곳) · Configure(스텝퍼는 단계를 오가는 입력에만) ·
  **Operate 정본** — 「실시간 시청」 · 「반복 처리 작업대」(첫 구현 = 회의 실시간 자막이 사용자와 확정한 배치). v3.0 의 파생 설계(상태 스트립 + 로그 + 권한 배지)는 버렸다.
- **domain-language** 첫 화면은 가장 자주 시작하는 일 · 밀도와 정보 종류 구분 · 판정 목록은 적용/미적용/해당 없음(개수로 합격 정하지 않음) ·
  아이콘 문장을 v3.0 lucide 규칙에 맞춤(유니코드 상태 기호·"아이콘 자산 없음"은 v3.0 과 어긋나 있었다).
- **갤러리** `less.html`(덜어내기 전/후 — 같은 자료·같은 일) · `operate.html`(실시간 시청 · 작업대) 신설, 전 쪽 LNB 에 두 항목.
  `dashboard.html` 인사말 · `explore.html`·`components-nav.html` 의 중복 건수 제거. `docs/components/page-head.md` 규칙 개정.
- **생성기** `build-standalone.py` 가 두 쪽과 **쪽 전용 `<style>`·인라인 스크립트**를 합본에 싣는다(그 전에는 `login.html` 의 상태 격자 스타일이 합본에서 빠져 있었다).
  `build-shots.py` 에 미리보기 3장(덜어내기 전·후 · Operate) — 쪽 주소에 `?state=` 를 쓸 수 있게 입력 해시는 파일 이름만 본다.
- **README** 앞부분을 디자인을 모르는 사람도 읽게 다시 썼다(전/후 그림 · 다섯 가지 · 담당자 확인법 · 말 풀이). 개발자용 내용은 그대로 아래로, 의안 B안 참고 시안은 "공통 기준 아님"을 밝히고 캡처를 접었다.
- **D1 재복사 불필요** — `ggc-tokens.css` · `ggc-components.css` · `ggc-behaviors.js` 바이트 그대로. 기존 서비스는 그 화면을 다음에 고칠 때 적용한다.
- **검사기** `check_design.py` D2 — HTML 숫자 문자 참조(`&#039;` · `&#10003;`)를 색으로 세던 오탐을 고쳤다(색 hex 는 3·4·6·8 자리만, `&` 바로 뒤는 제외 · 자기 점검 assert). 자막 서비스 v3 수렴에서 발견 — 기준을 낮춘 것이 아니라 색이 아닌 것을 빼는 수정이다.

## [Unreleased] — 2026-10-03 · 로그인 화면 플랫폼 개정(v1.3~v1.5)을 정본으로 ⚠ D1

경기도의회 업무플랫폼이 8월 말~9월에 로그인 화면에서 운영하던 개정을 정본 §11 로 올렸다. 그동안 v3 를 쓰는 서비스는 이 규칙을
자기 덧붙임 파일로 따로 붙여야 했다. **색·토큰은 바뀌지 않았다** — `ggc-components.css` 바이트만 바뀐다(⚠ D1 재복사).

- **두 래퍼(v1.3)** — `.ggc-qr-main`(찍는 것) · `.ggc-qr-aside`(읽는 것). 900px 이상에서 2단, 좁은 컨테이너에서는 `flex-wrap` 으로 스스로 한 줄로 접힌다.
  래퍼는 선택이라(`:has()` 가드) 안 옮긴 마크업은 한 줄 배치 그대로다. 2단이면 `.ggc-login` 카드가 820px 로 넓어진다.
- **앱 설치 안내** `.ggc-qr-install`(`<details>` 로 접힘 · 설치 QR · 주소 · 스토어 링크). 미등록·오류 상태에서는 저절로 접힌다.
- **좁은·낮은 화면 조임** — 옛 `max-width:420px` 블록을 `480px` 블록으로 대체(무대 216 · QR 184 · 안내 글자), `480×700` 이하 휴대폰과 `720` 이하 노트북에서 여백부터 줄인다.
  `.ggc-login` 바깥 여백도 줄였다(`space-7 … 64px` → `space-5 … space-6`, 카드 `space-7` → `space-6`) — 목표는 로그인 화면에서 스크롤을 없애는 것.
- **아이디 로그인(Login v1.5)** `.ggc-login-credentials` — 지원하는 서비스는 QR 과 같은 카드에, 숨기지 않고 둔다. PC 는 아이디 · 비밀번호 · 버튼 한 행.
- **앱 이름 정정** — "경기도의정포털 앱" → 스토어 등록명 **"모바일 의정지원서비스 앱"**(CSS 주석 · 갤러리 · 문서 · Tier 2 `ggc-qr-login` 문구).
- 갤러리 `login.html` — 실물을 2단 + 설치 안내로, "화면 전체 · 아이디 로그인 함께" 절 신설. `docs/components/qr-login.md` 개정.
- Tier 2 `ggc-qr-login` 은 문구만 고쳤다 — 두 래퍼 · 설치 안내 · 아이디 로그인은 아직 Tier 1 에만 있다.
- 검증: 덧붙임 파일을 뒤에 붙인 기존 v3(실제 운영 화면)와 새 정본만 쓴 화면을 9개 폭 × 상태 4종에서 계산 스타일 · 위치까지 비교해 차이 0.

## [Unreleased] — 2026-09-15 · PC·모바일 업무 UX 개선 ⚠ D1

- 공통 CSS·동작 개정: 모바일 메뉴 누락, 닫힌 메뉴 포커스 진입, 작은 화면 가로 넘침을 수정했다. PC 메뉴 접기와 모바일 메뉴 닫기·포커스 복귀를 제공한다.
- `.ggc-work` 배치: 설명을 접고 통계를 두 열로 유지한다. 모바일 업무/참고 전환, 표/카드 보기와 전체 정보 접근, 하단 작업 버튼을 지원한다.
- 의안 예제: 검색·필터·정렬·페이지 이동·전체 상세·CSV 다운로드를 구현했다. PC 기본은 15행, 모바일 기본은 5건이다. 실제 제출·회부 API는 호출하지 않는다.
- 초안 예제: 네 단계 이동, 입력 보존, 추가 조문, 브라우저 임시저장·복원, 필수 입력 확인, 텍스트 다운로드를 구현했다.
- 로컬 Pretendard GOV를 갤러리와 오프라인 합본에 연결했다. 새 브랜드색과 토큰 값 변경은 없다.
- 검증: 여섯 폭의 전체 갤러리·합본과 PC/모바일 주요 동선을 검사하는 `tools/check-responsive.cjs`를 추가했다.
- 소비 서비스는 수정된 `ggc-components.css`·`ggc-behaviors.js`·`ggc-public.css`를 재복사해야 한다. `.ggc-work`는 선택적으로 적용한다.

## [3.0.0] — 2026-09-05 ⚠ D1 — 업무 프로필을 shadcn 기본에, 제목은 본문에, 아이콘은 lucide 로

사용자 지적("내부 업무지원용으로는 아쉽다 · 디자인이 한눈에 안 들어온다")을 실측 진단([docs/audit/2026-09-05-shadcn-krds-audit.md](docs/audit/2026-09-05-shadcn-krds-audit.md))한 결과
색이 아니라 **위계 · 밀도 · 아이콘**이 원인이었다. **색은 하나도 바뀌지 않았다.** 결정: ADR [0009](docs/decisions/0009-work-profile-shadcn-density.md) · [0010](docs/decisions/0010-page-title-in-content.md) · [0011](docs/decisions/0011-tier2-primary-for-react.md).

- **토큰 v3.0** ⚠ D1 — 업무 치수 → shadcn 기본(버튼 32/36/40 · 입력 36 · 14px · 셀 8×12 · 행 12×16 · 카드 16×20). 신설 타이포 스케일
  `--ggc-text-xs~3xl` · `--ggc-leading-*` · `--ggc-h1/h2/h3-size` · `--ggc-kpi-size`, 아이콘 `--ggc-icon(-lg/-stroke)`, `--ggc-lnb-w-icon`. 대민 블록은 KRDS 그대로 + 타이포 스텝.
  검사기 `PROFILE_VARS` 에 타이포·아이콘 치수 추가.
- **컴포넌트 v3.0** ⚠ D1 — §9 `.ggc-gnb-page` 는 브레드크럼만(`.ggc-gnb-page-title` 폐기 예정) · LNB 항목 32px + 아이콘 슬롯 + `.ggc-lnb--icon` 접힘 ·
  §12 `.ggc-page-head` 가 `<h1 class="ggc-page-title">` 24px + `.desc` · §2·§3·§5·§6 리터럴 → 타이포 토큰 · §37 신설(`.ggc-h1/h2/h3` · `.ggc-icon`).
- **아이콘 정본 신설** — `design/icons/lucide/`(lucide-static 1.41.0 부분집합 90종, ISC) → `design/build-icons.py` → `design/ggc-icons.svg`(정본 6번째 파일, D1) + 갤러리 인라인 스프라이트.
  갤러리의 이모지·유니코드 기호(📋 ◷ ✕ ● ◆ ○ ▲ ＋ ← →) 전량 교체.
- **갤러리** — 업무 8쪽 h1 을 본문으로 이동, LNB 아이콘 + 현재 항목, **`explore.html` 신설**(의안 목록 — 필터 스트립 · 표 20행 · 페이지네이션, 첫 화면 15행 이상),
  `components-nav` GNB 절 개정. 합본은 쪽별 h1 id 분리 + 스프라이트 인라인. 스크린샷 18장(+ screen-explore · page-head).
- **Tier 2 레지스트리 v3** — **shadcn 공식 소스(4.19 · nova) + 토큰**으로 재작성. UI 45종(신설 22: sidebar · sheet · popover · command · calendar · chart · sonner · field ·
  separator · avatar · scroll-area · progress · collapsible · toggle · toggle-group · hover-card · kbd · empty · item · input-group · button-group · alert-dialog · native-select),
  `select` = Radix · `toast` → `sonner`. 블록: `ggc-shell` 재작성(sidebar 기반 · `AppSidebar` · `ShellHeader` · `ShellMain`) · `ggc-page-head`(h1) · 신설 `ggc-data-table`(TanStack v8) ·
  `ggc-filter-bar` · `ggc-detail-layout` · `ggc-wizard-layout` · 훅 `use-mobile`. 대민 블록 8종 무변경. `registry.json` 은 생성물(`tools/build-registry-json.py`). 항목 74 · R1~R5 PASS ·
  `tsc` 통과. 테마에 `font-heading` · radius 스텝 매핑, 소비자 css 에 `@import "shadcn/tailwind.css"` · `tw-animate-css` 추가.
- **PPT 가이드 신설** — `design/ppt/build-ppt.py`(python-pptx)가 토큰에서 16:9 발표용 템플릿(레이아웃 10종)과 샘플 덱 12장을 생성. `docs/guides/ppt.md`.
- **문서** — 계약 §2·§3·§9·§10 · `krds-alignment.md §9`(업무 프로필의 KRDS 범위) · `guides/typography.md` · `icons.md` · `ppt.md` · `components/shell.md` · `page-head.md` · `breadcrumb.md` ·
  신설 `data-table.md` · `sidebar.md` · `filter-bar.md` · `detail-layout.md` · `wizard-layout.md` · `quickstart/react-tier2.md` v3 · `migration/v2-to-v3.md` · 스킬 참조 · README · CLAUDE.md.
- **검사기** — D1 정본 6파일 · D6 gen 에 `build-icons.py` · `build-registry-json.py` · `build-ppt.py` · check-registry R3 에 chart 의 Recharts 속성 선택자 예외 · CI branches `v3-*`.

## [Unreleased] — v2 재구성

### README 컴포넌트 미리보기 (2026-09-04)

- `design/examples/build-shots.py` 신설 — 갤러리 실물 화면 3장 + 컴포넌트 13장을 헤드리스 Chrome 으로 찍어
  `design/examples/shots/*.png` 를 만든다. README 상단 "컴포넌트 미리보기" 절이 이걸로 보인다(GitHub 웹은 HTML 을
  렌더하지 않는다). 생성물이며 `manifest.json` 의 **입력 해시**로 신선도를 판정한다(픽셀은 환경마다 달라 바이트 비교 안 함).
  `check_design.py --canon` D6 `gen` 에 편입 — `--check` 는 표준 라이브러리만 써 CI 에서 그대로 돈다
- `.ggc-gnb-page` 브레드크럼 마지막 항목의 구분자 오른쪽 간격 보정(block 전환으로 빠진 gap) — ⚠ D1 `ggc-components.css`

### GNB 제목부 — 브레드크럼·페이지 제목을 GNB 로 (2026-09-04)

- `ggc-components.css` §9 `.ggc-gnb-page` + `.ggc-gnb-page-title` 신설 — 브레드크럼 + `<h1>` 이 본문 첫 줄이 아니라
  **GNB 안**(브랜드 슬롯과 검색 사이)에 산다. 업무 셸 기본 규칙([ADR 0008](docs/decisions/0008-page-title-in-gnb.md)).
  화면당 h1 은 GNB 에 하나, `<main aria-labelledby="page-title">`. 64px 고정이라 줄바꿈 없이 말줄임 —
  잘릴 수 있는 의안명은 본문에 전문. §10: ≤900 브레드크럼 숨김 · ≤480 제목 시각 숨김(접근성 트리 유지).
- `.ggc-page-head` 는 **메타 + 주 액션**으로 좁아졌다(선택자 불변 · `.meta:first-child` 마진 보정). Monitor 인사말은
  `<p class="title">`. 셸 ⓐ(GNB 없음)만 예전처럼 h1 을 여기 둔다.
- 갤러리 8쪽 GNB 에 제목부 적용(login 제외), dashboard·wizard 본문 헤더를 정본 `.ggc-page-head` 로 교체,
  components-nav 에 "GNB 제목부" 절 신설. 합본은 쪽 전환 시 제목부를 `<template>` 로 갈아 끼운다.
- Tier 2: `ggc-shell` 에 `GnbPage breadcrumb title titleId` · `ShellMain titleId`; `ggc-page-head` 는 `title` 선택,
  `greeting` 이면 `<p>`.
- 문서: 계약 §2 · layout-shell · shell · breadcrumb · page-head · archetypes · 스킬 components.md · ADR 0008
- 합본 결함 수정: `ggc-behaviors.js` 주석의 `</script>` 가 인라인 스크립트를 조기 종료시켜 합본에서 동작 스크립트 전체가
  SyntaxError 로 죽어 있었다(drawer · 탭 · 토스트 무반응). 생성기가 인라인 시에만 `<\/script` 로 이스케이프한다 — 정본 불변
- ⚠ D1 — `ggc-components.css` 바이트가 바뀌었다. 사본 재복사 필요(토큰 파일은 불변)

### Phase 9b — Tier 2 레지스트리 22항목 신설 (총 47) (2026-08-30)

- UI 6종: `switch` · `accordion` · `dropdown-menu` · `tooltip`(Radix + 토큰) · `toast`(GGC.toast 와 같은 규칙의
  React store — 3개 상한 · hover/focus 정지) · `listbox`(behaviors ⑨ 이식 — `aria-activedescendant` · 필터 · 다중)
- 블록 16종: `ggc-empty` · `ggc-file-upload`(`input.files` 역동기화) · `ggc-prose` · `ggc-list-row` · `ggc-search` ·
  `ggc-utility-bar` · `ggc-footer` · `ggc-qr-login` · **대민 셸 8종**(`ggc-masthead` · `ggc-identifier` ·
  `ggc-public-header`(PC 드롭다운 · 모바일 패널 · 통합검색) · `ggc-public-footer` · `ggc-public-layout` ·
  `ggc-hero` · `ggc-side-nav` · `ggc-structured-list`)
- `ggc-style` 이 UI 23종을 한 번에 설치. 색 리터럴 0(hex 대신 토큰·별칭) — R3 통과,
  **R5 WARN 0** — 인벤토리 '있음' 행 전부에 Tier 2 항목이 생겼다. check-registry 항목 47 · FAIL 0 · WARN 0
- 실증: Vite + Tailwind v4 소비자에 22항목 `shadcn add` → `tsc -b` · `vite build` 통과, 헤드리스 Chrome 26/26 —
  스위치 토글(40×22 · primary) · 토스트(polite · success 띠) · 메뉴 Esc · 툴팁 · 리스트박스 키보드/필터 ·
  파일 목록/삭제 · 대민 셸 렌더 · 대민 프로필 48px · 콘솔 오류 0
- 문서: 스킬 색인 · registry.md · react-tier2 의 "(Phase 9)" 예고를 실제 항목명으로 교체

### Phase 9a — Tier 1 P1·P2 컴포넌트 12종 (2026-08-30)

- `ggc-components.css` §24~§35 신설: `.ggc-switch`(`role="switch"`) · `.ggc-toast(-region)` · `.ggc-accordion`(`<details>`,
  `name` 배타) · `.ggc-date(-range)`(네이티브) · `.ggc-file` + `.ggc-file-list` · `.ggc-menu`(`<details>` + `role="menu"`) ·
  `.ggc-link` · `.ggc-empty`(ADR 0006 — 레이아웃만) · `.ggc-listbox`(`aria-activedescendant`) · `.ggc-tooltip` ·
  `.ggc-in-page-nav` · `.ggc-text-list`. §36 고대비 보강. **새 색 0 · 이미지 0** — 전부 토큰
- `ggc-behaviors.js` ⑤~⑩: `GGC.toast()`(3개 상한 · hover/focus 중 정지 · `[data-ggc-toast]` 선언형) · 메뉴 키보드
  (↑↓ Home End · ESC 복귀) · 파일 목록(삭제를 DataTransfer 로 `input.files` 에 되돌림) · 툴팁 ESC(WCAG 1.4.13) ·
  리스트박스(단일 선택은 포커스 따라감 · 앞글자 · 필터) · 페이지 내 내비(스크롤 기준선 25% + 바닥 규칙 —
  IntersectionObserver 띠 방식은 갱신을 건너뛰어 실측 후 폐기)
- 갤러리 3쪽(forms · nav · overlay)에 12절 추가, components.html "세 상태" 를 `.ggc-empty` · `.ggc-skeleton` 실물로 교체
- `docs/components/` 12쪽 신설(총 40종) · behaviors-js 가이드 · 스킬 `components.md` 색인 갱신 ·
  TSV 있음 48종(예정: combobox · calendar)
- 실증: 헤드리스 Chrome 48/48 PASS — 키보드(스위치 · 메뉴 · 리스트박스) · 토스트 상한/닫기/실행 취소 · 툴팁 ESC ·
  파일 `input.files` 동기화 · 스크롤스파이 중간/바닥 · 3쪽 × 3폭 오버플로 0 · 콘솔 오류 0 · 대민 프로필 치수
- ⚠ D1 — `ggc-components.css` · `ggc-behaviors.js` 바이트가 바뀌었다. 사본 재복사 필요(토큰 파일은 불변)

### Phase 8 — CI (2026-08-30)

- `tools/check-all.sh` — 정본(D6) · 갤러리 업무/대민(D1~D5) · 문서 링크 · Tier 2 레지스트리(R1~R5) 전수. Python 만 필요
- `.github/workflows/check.yml` — push · PR 마다 check-all + `npx shadcn build` 재빌드 diff(산출물 신선도)
- 실증: DESIGN.md 를 의도적으로 낡게 만들면 check-all 이 실패한다

### Phase 6 — 사람용 문서 (2026-08-30)

- `docs/README.md` 독자별 진입, `docs/quickstart/` 스택별 5단계 7종(정적 HTML · Jinja2 · FastAPI · JSP/Tiles · Vite React · Next · React Tier 2)
- `docs/guides/` tokens · accessibility · fonts · brand-assets · layout-shell · behaviors-js (+ profiles · public-shell)
- `docs/components/` 기존 컴포넌트 10종 문서(button · badge · card · stat · list-row · table · field · stepper · shell · qr-login) — 총 28종
- `docs/decisions/` ADR 7건(상태색 CI 유지 · 고대비 · 프로필 단일 파일 · 복사 배포/Tier 2 · Radix+Tailwind v4 · 빈 상태 조립 · 브랜드 별도 저장소)
- README 읽는 순서 갱신, 검사기 표에 D7

### Phase 5 — 스킬 v2 (2026-08-29)

- `skills/ggc-design/SKILL.md` 재작성 — 독립 실행(`$ROOT` 탐색 규칙), 결정 트리(프로필 → Tier → 셸 → 화면 → 컴포넌트 → 검증),
  7문항 결정 대화, 기록은 `<서비스>/docs/design-decisions.md` · 증거는 `docs/design-evidence/`.
  `/1ggc-deploy` · `state.json` · `G-DESIGN` 결합 제거
- 참조 신설 `components.md`(과업 → 클래스 색인) · `profiles.md` · `public-patterns.md` · `registry.md`, 개정 `contract.md`
  (정본 위치·토큰 색인 v2.0) · `verify.md`(검사 7종·증거 파일) · `porting.md`(폰트 정본·Tier 2) · `domain-language.md` · `archetypes.md`
- `tools/install-skill.sh`(링크 설치) · `.claude-plugin/plugin.json`(플러그인 매니페스트)

### Phase 7 — Tier 2 shadcn 레지스트리 (2026-08-29)

- `registry.json` + `registry/ggc/` 25항목: `ggc-tokens`(정본 사본, registry:file) · `ggc-theme`(shadcn 변수 → `var(--ggc-*)`,
  hex 0 · dark 없음) · `ggc-style`(한 번에 착지) · UI 17종(button · badge/tag · card · input/field · label · textarea ·
  select · checkbox · radio-group · dialog · tabs · alert · breadcrumb · pagination · table · skeleton · spinner) ·
  블록 5종(ggc-shell · ggc-stat · ggc-stepper · ggc-actionbar · ggc-page-head). shadcn v4 관례(`radix-ui` · `data-slot` ·
  함수 컴포넌트), 치수는 `--ggc-control-h*` 등 토큰이라 대민 프로필을 따른다
- `public/r/*.json` 빌드 산출물 커밋(서빙 대상). `npx shadcn build registry.json -o public/r`
- `tools/check-registry.py` 신설(R1 산출물 · R2 신선도 · R3 색 리터럴 · R4 테마 매핑 · R5 인벤토리), D6 gen 에 등록
- `check_design.py` **D7 REGISTRY** 신설 — `components.json` 이 있는 프로젝트에서 @ggc 등록 · 토큰 import · `:root` 매핑이
  전부 `var(--ggc-*)` 인지 · `.dark` 팔레트 유무
- 문서: `docs/quickstart/react-tier2.md`, 스킬 참조 `registry.md`, README
- 실증: Vite + Tailwind v4 + shadcn 4.19 소비자 프로젝트에서 `init -t vite -b radix -p nova` → `add @ggc/ggc-style` → 빌드 →
  계산 스타일 27/27 일치(버튼 42/#3C5D93/10px · 입력 44 · 표 13 · 대민 토글 48/17), `check_design --gate` D1·D7 PASS

### Phase 4 — 대민 프로필 + 공개 셸 (2026-08-29)

- `design/ggc-public.css` 신설 — 마스트헤드 · 헤더(유틸리티·브랜딩·통합검색) · 주 메뉴(PC 드롭다운/모바일 패널) ·
  본문 컨테이너·페이지 타이틀·히어로 · 사이드 내비(`<details>`) · 구조화 목록 · 공개 푸터 + 아이덴티파이어 ·
  반응형 · 고대비 · 인쇄. KRDS 마크업·ARIA, 색은 기관 CI. 이미지 자산 0(국가 상징은 서비스 슬롯)
- `ggc-behaviors.js` ④ 대민 메뉴 패널 · 2단 아코디언 · 통합검색 토글
- `ggc-components.css` §0 **box-sizing 잠금** — 정본이 서비스 리셋에 기대던 결함 수정(대민 갤러리에서 실측)
- `check_design.py`: D1 이 정본 5파일(tokens · components · public · fonts · behaviors) 사본을 LF 정규화 md5 로 대조,
  D3 프로필 분기(마크업 자동 판정 · `--profile`), 대민 화면의 업무 GNB/LNB 는 FAIL, 허용집합에 public css 포함
- 갤러리 `examples/public/` 4쪽(메인 · 의안 검색 · 의안 상세 · 의견 제출), 업무 갤러리 LNB 에 링크
- 문서: `docs/guides/profiles.md` · `public-shell.md`, `docs/components/` 대민 6종, 스킬 참조 `profiles.md` ·
  `public-patterns.md`, `domain-language.md` 대민 어휘 절
- 검증: 4쪽 접근성 린트(h1·alt·라벨·랜드마크·스킵·버튼 이름·id 중복) · 5폭 오버플로 0 · 모바일 메뉴/검색 동작 · 콘솔 오류 0

### Phase 3 — Tier 1 P0 컴포넌트 (2026-08-29)

- `ggc-components.css` §12~§24 신설: `.ggc-page-head` `.ggc-breadcrumb` `.ggc-tabs` `.ggc-pagination`
  `.ggc-select` `.ggc-check/.ggc-radio/.ggc-chip` `.ggc-alert` `.ggc-modal(<dialog>)` `.ggc-actionbar`
  `.ggc-spinner` `.ggc-skeleton` `.ggc-prose` `.ggc-sr` + 고대비 보강. 마크업·ARIA 는 KRDS 컴포넌트 HTML,
  CSS 는 토큰으로 재구현. 이미지 자산 0, 새 색 0
- `design/ggc-behaviors.js` 신설 — 탭(roving tabindex·화살표) · 모달(showModal·포커스 복귀·배경 클릭) ·
  LNB drawer. 외부 파일 1개, 인라인 0, 의존성 0
- 갤러리 3쪽 신설(`components-forms` · `components-nav` · `components-overlay`), 전 쪽 LNB 갱신,
  합본 생성기가 9쪽 + behaviors.js 를 담음
- `check_design.py` D6 inventory: `components.tsv` ↔ CSS 양방향 대조(있음 행 미정의 FAIL, 표 누락 계열 WARN)
- `components.tsv`: 12종 예정 → 있음

### Phase 2 — DESIGN.md 생성기 (2026-08-29)

- `design/components.tsv` 신설 — 컴포넌트 인벤토리 정본(현행 17 + 예정 30). 문서·DESIGN.md·
  레지스트리 lint 의 단일 원천
- `tools/build-design-md.py` 신설 — 루트 `DESIGN.md`(Claude Design 가져오기용 9절 구조)를
  토큰 CSS·인벤토리에서 생성. 대비비는 `check_design.contrast()` 재사용. `--check` 지원
- `check_design.py` D6 gen: `DESIGN.md` 신선도 검사 등록(경로 해석을 design/ 기준 상대로 일반화)
- README: 「Claude Design 에서 쓰기」 절

### Phase 1 — 토큰 v2.0 + 프로필 (2026-08-29) ⚠ D1

- `ggc-tokens.css` v2.0: 신설 `--ggc-space-8~11`, `--ggc-text-body` 승격, 컨트롤 치수·밀도·폭 토큰
  14종(`--ggc-control-h*` `--ggc-input-h` `--ggc-search-h` `--ggc-*-font` `--ggc-cell-pad`
  `--ggc-row-pad` `--ggc-card-pad` `--ggc-container-max`), **`[data-ggc-profile="public"]` 대민 블록**
  (값은 KRDS 토큰에서 기계적으로 옮김). **색은 하나도 바뀌지 않았다**
- `ggc-components.css` v2.0: 리터럴 → 토큰 값-불변 리팩터. 갤러리 6쪽 × 2폭 계산 스타일 해시
  리팩터 전후 12/12 일치 실측. `--ggc-text-body` 정의는 토큰으로 이동
- `check_design.py` D6: 프로필 블록 검사 — 허용 목록(치수 14종) 밖 토큰·색 값이 있으면 FAIL
- `docs/contract.md` §9 프로필 조항 신설, §3 에 `text-body` 색인 추가
- `.gitattributes` 로 줄끝 LF 고정 (OS 무관 D1)
- `docs/migration/v1.2-to-v2.md` 신설
- 갤러리 `tokens.html`: 신설 토큰 절 + 대민 프로필 미리보기 토글

### Phase 0 — 정본화 (2026-08-29)

- **이 저장소를 정본으로 승격.** 상위 플랫폼 저장소(`ggc_ai_platform`) 경로 의존을 전부 제거
- `skills/2ggc-design/` → `skills/ggc-design/` 개명 (파이프라인 번호 접두 제거)
- `docs/23-…-단일디자인-계약.md` → `docs/contract.md` 개명
- `tools/sync-from-platform.sh` · `redaction.local.sed.example` · `docs/03-공통디자인가이드.md`(구판)
  → `archive/` 로 이동
- `check_design.py`: 서비스 루트 하드코딩 기본값 제거 — `GGC_SERVICES` 환경변수 또는
  `--all <경로>` 로 지정한다. 미지정이면 자산 배포 검사는 "해당 없음" 으로 표기(SKIP ≠ PASS)
- `design/fonts/build-font.py`: 커버리지 기준 경로를 `GGC_FONT_BASELINE` 환경변수로 지정
- `tools/check-links.py` 신설 — 문서 상대링크 존재·절대경로(`D:\`·`/d/…`)·원문 IP 패턴 검사
- README: 「이 저장소의 지위」를 정본 선언으로 재작성, 「공개 전환 전 확인할 것」을
  「공개 이력과 남은 주의점」으로 정리. **검증 명령 예시에 정규식 이스케이프 형태로 남아
  있던 원문 IP 를 제거**

## [1.2.0] — 2026-08-22 (v2 이전 마지막 정본)

- 토큰 v1.2: WCAG AA 보정(상태색 4종·중립 램프 2단), `--ggc-text-faint` 를 비텍스트 전용으로 강등 ⚠ D1
- 컴포넌트 v1.2: `.ggc-qr` QR 로그인 블록 신설, `forced-colors`·`prefers-contrast` 미디어 블록
- 폰트 정본 v1.0: 가변 woff2 단일 파일 + `ggc-fonts.css`
