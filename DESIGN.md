<!-- 생성물 — 손으로 고치지 말 것. python tools/build-design-md.py -->
<!-- 원천: design/ggc-tokens.css (6e8fc0f8) · design/components.tsv (8160344a) · 폭 경계는 design/*.css 의 @media -->

# 경기도의회 공통 디자인 시스템 — DESIGN.md

경기도의회 의정정보시스템 전 서비스가 공유하는 디자인 언어다. **업무용**(의원·사무처 직원이 쓰는
고밀도 업무 화면)과 **대민용**(도민이 보는 공개 화면) 두 프로필이 **같은 토큰 하나** 위에 있다.
값의 유일한 원천은 `design/ggc-tokens.css` 이며 이 문서는 그 파일에서 생성됐다.

- 정본 저장소: https://github.com/gyeonggi-council/ggc-design-system
- 실물 갤러리: `design/examples/index.html` (빌드 없이 열린다)
- 규칙 계약: `docs/contract.md` · 스킬: `skills/ggc-design/SKILL.md`

## 1. Visual Theme & Atmosphere (시각 테마)

- **가장 강한 것은 잉크**(`--ggc-accent`)다 — 주 단추 · 선택 · 표 머리선. **기관 CI 남색**(`--ggc-primary`)은
  브랜드 자리(기관 이름 · 링크 · 초점 표시 · 유틸리티 바)에만 쓴다(ADR 0016). KRDS 기본 파랑(`#246BEB`·`#256EF4`)은 폐기값이다.
- 업무 프로필: **고밀도 · 표 중심 · 평서형 문장**. 한 화면에 15~20행이 들어온다. 도구는 한 줄, 작업대는 한 장(ADR 0018).
  히어로 · 환영 문구 · 화면 설명 줄로 시작하지 않는다(ADR 0012).
- 대민 프로필: **KRDS 패턴 충실**(마스트헤드 · 아이덴티파이어 · 공개 헤더/푸터 · 스킵 링크) +
  KRDS 치수(컨트롤 48px, 본문 17px). 색은 업무와 같은 네이비다.
- 바탕은 흰색(`--ggc-bg`)이다. 카드는 흰 면 + 1px 테두리 + `--ggc-radius-lg` + 낮은 그림자(`--ggc-shadow-low`).
- 다크 모드는 없다. 고대비는 별도 팔레트가 아니라 `forced-colors`·`prefers-contrast` 대응이다.
- 서체는 **Pretendard GOV** 자체 호스팅 단일. 외부 CDN 을 링크하지 않는다(망분리).

## 2. Color Palette & Roles (색과 역할)

전부 WCAG AA(4.5:1) 를 통과한다. 대비비는 생성 시 계산한 값이다.

### 강조 — 잉크

| 토큰 | Hex | 역할 | 흰 위 |
|---|---|---|---|
| `--ggc-accent` | #181B20 | 주 단추 · 표 머리선 · 현재 단계 — **한 화면에 진한 단추는 하나** | 17.26:1 |
| `--ggc-accent-hover` | #2A2E34 | hover | 13.65:1 |
| `--ggc-accent-active` | #090B0F | pressed | 19.69:1 |
| `--ggc-on-accent` | #FFFFFF | 잉크 위의 글자 | — |
| `--ggc-accent-muted` | #E4E6EB | 보조 단추 · 고른 행 · 고른 칸의 바탕 | — |
| `--ggc-accent-muted-strong` | #D8DBE0 | 그 바탕의 hover · 지금 메뉴 | — |

### 브랜드 — 기관 CI 남색

| 토큰 | Hex | 역할 | 흰 위 |
|---|---|---|---|
| `--ggc-primary` | #3C5D93 | 기관 이름 · 초점 표시 · 글 속 링크 · 대민 히어로 | 6.61:1 |
| `--ggc-primary-dark` | #345080 | hover | 8.06:1 |
| `--ggc-primary-deep` | #2E4A78 | 목록의 링크 · 유틸리티 바 · 유형 2번의 상단 줄 | 8.87:1 |
| `--ggc-primary-light` | #EEF3FA | 옅은 브랜드 배경 (배경 전용) | 1.11:1 |
| `--ggc-primary-light-strong` | #DBE6F5 | 강조 배경 (배경 전용) | 1.26:1 |

### 상태 (자기 틴트 위 · 흰 위 양쪽 AA)

| 토큰 | Hex | 틴트 | 역할 | 틴트 위 | 흰 위 |
|---|---|---|---|---|---|
| `--ggc-success` | #0A7B4E | `--ggc-success-tint` #E6F4EE | 승인 · 확정 · 완료 · 회의일 | 4.69:1 | 5.31:1 |
| `--ggc-warning` | #9D5E00 | `--ggc-warning-tint` #FBEED2 | 대기 · 주의 · 검토 필요 | 4.53:1 | 5.20:1 |
| `--ggc-danger` | #CD2D2D | `--ggc-danger-tint` #FDEAEA | 반려 · 오류 · 기한 초과 | 4.52:1 | 5.24:1 |
| `--ggc-info` | #1F6A97 | `--ggc-info-tint` #E2F0F8 | 정보 · 회기 중 · 진행 | 5.06:1 | 5.89:1 |

상태색은 KRDS 값으로 수렴하지 않았다 — 디자인 원본 색상각을 유지한 채 AA 를 넘긴 값이다
(`docs/krds-alignment.md §2`). **색 단독으로 의미를 전달하지 않는다** — 배지에는 글자와 lucide 아이콘을 함께 둔다.

### 중립 텍스트 램프

| 토큰 | Hex | 역할 | 흰 위 | 옅은 면 위 |
|---|---|---|---|---|
| `--ggc-text-strong` | #111419 | 제목 · 강조 수치 | 18.45:1 | 17.18:1 |
| `--ggc-text` | #1C1F25 | 본문 | 16.51:1 | 15.37:1 |
| `--ggc-text-body` | #3C4047 | 카드 안 긴 본문 단락 · 표 td | 10.41:1 | 9.70:1 |
| `--ggc-text-muted` | #535860 | 보조 · 라벨 · 표 헤더 | 7.16:1 | 6.67:1 |
| `--ggc-text-subtle` | #646971 | 메타 · 시각 · 힌트 | 5.52:1 | 5.14:1 |
| `--ggc-text-faint` | #8F949C | **텍스트 금지** — 아이콘 stroke · 구분 · 장식 · 입력칸 선 (3:1 대상) | 3.05:1 | — |

### 면 · 선

| 토큰 | Hex | 역할 |
|---|---|---|
| `--ggc-bg` | #FFFFFF | 페이지 배경 |
| `--ggc-surface` | #FFFFFF | 카드 · 패널 · GNB · LNB |
| `--ggc-surface-inset` | #F5F7F9 | 들어간 면 · 표 머리 · 유형 3 · 4번의 판 바깥 |
| `--ggc-control-bg` | #F2F3F7 | 검색창 · 입력 컨트롤 · 아이콘 박스 |
| `--ggc-row-hover` | #F9FAFC | 목록 행 hover |
| `--ggc-border` | #DDE0E5 | 카드 테두리 |
| `--ggc-border-strong` | #D6D9DF | 버튼 · 비활성 입력 테두리 |
| `--ggc-shell-border` | #DDE0E5 | GNB 하단선 · LNB 우측선 |
| `--ggc-hairline` | #EEF0F4 | 표 행 구분선 |

### 역할 색쌍 (신원 — 상태와 다른 축)

| 토큰 | Hex | 틴트 | 누구 |
|---|---|---|---|
| `--ggc-role-member` | #2E4A78 | #E6EDF7 | 의원 |
| `--ggc-role-staff` | #1F6A97 | #E2F0F8 | 사무처 |
| `--ggc-role-policy` | #7A5F1F | #F7EDD6 | 정책지원관 |
| `--ggc-role-other` | #5A6577 | #F0F3F7 | 기타 |

금/앰버(정책지원관 쌍)를 역할 배지 밖으로 확산시키지 않는다 — 확산하면 주 색상이 하나 더 는다.

## 3. Typography Rules (타이포그래피)

- 서체: `--ggc-font` = `"Pretendard GOV", Pretendard, "Noto Sans KR", "Malgun Gothic", system-ui, -apple-system, sans-serif`
- 등폭: `--ggc-font-mono` = `ui-monospace, "Cascadia Mono", Consolas, "D2Coding", Menlo, monospace`
- 가변 woff2 한 벌(45~930)을 자체 호스팅한다. 굵기는 본문 400 · 라벨과 제목 600 · 표 머리 700 · 숫자 타일 800.
- 숫자는 `font-variant-numeric: tabular-nums` + 천단위 콤마 + 오른쪽 정렬. 날짜는 `YYYY-MM-DD`.

| 역할 | 업무 프로필 | 대민 프로필 |
|---|---|---|
| 숫자 타일의 수치 `--ggc-text-3xl` | 30px | 40px |
| 화면 제목(h1) `--ggc-text-2xl` | 24px | 32px |
| 작업 셸의 제목 `--ggc-text-xl` | 20px | 24px |
| 구역 제목(h2) `--ggc-text-lg` | 18px | 20px |
| 카드 제목(h3) `--ggc-text-md` | 16px | 19px |
| 본문 `--ggc-text-base` | 14px | 17px |
| 보조 · 메타 `--ggc-text-sm` | 13px | 15px |
| 배지 · 메뉴 이름 — **이보다 작게 쓰지 않는다** `--ggc-text-xs` | 12px | 12px |
| 버튼 · 입력 글자 `--ggc-control-font` | 14px | 17px |
| 버튼 sm `--ggc-control-font-sm` | 13px | 15px |
| 버튼 lg `--ggc-control-font-lg` | 14px | 19px |
| 폼 라벨 `--ggc-label-font` | 14px | 17px |
| 표 `--ggc-table-font` | 14px | 17px |

줄 높이는 `--ggc-leading-tight` 1.25(제목) · `--ggc-leading-normal` 1.5(본문). 위계는 크기와 굵기로 만든다 — 색으로 만들지 않는다.

## 4. Component Stylings (컴포넌트)

Tier 1 = CSS 클래스(`design/ggc-components.css`, 전 스택 공용) · Tier 2 = shadcn 레지스트리 항목(React).
마크업은 갤러리 `design/examples/components.html` 이 렌더된 DOM 그대로 보여 준다 — 짐작해 짜지 말고 거기서 가져온다.

| 컴포넌트 | Tier 1 클래스 | Tier 2 | 프로필 | 우선순위 | 상태 |
|---|---|---|---|---|---|
| 업무 셸 (GNB 제목부 + LNB + 본문) | `.ggc-shell .ggc-gnb .ggc-gnb-page .ggc-gnb-page-title .ggc-lnb .ggc-shell-main(--wide/--split) .ggc-scroll` | `ggc-shell` | work | P0 | 있음 |
| 유틸리티 바 | `.ggc-utility-bar` | `ggc-utility-bar` | both | P0 | 있음 |
| 푸터 (업무) | `.ggc-footer` | `ggc-footer` | work | P0 | 있음 |
| 스킵 링크 | `.ggc-skip-link` | `(ggc-shell 포함)` | both | P0 | 있음 |
| 버튼 | `.ggc-btn (--primary --secondary --ghost --dashed --sm --lg --block)` | `button` | both | P0 | 있음 |
| 아이콘 버튼 | `.ggc-icon-btn` | `button (icon)` | both | P1 | 있음 |
| 배지 (상태 · 역할) | `.ggc-badge (--session --meeting --recess --approved --pending --rejected --paid · --role-member/-staff/-policy/-other)` | `badge` | both | P0 | 있음 |
| 태그 | `.ggc-tag (--primary --info --success --warning --danger)` | `badge (tag)` | both | P1 | 있음 |
| 카드 | `.ggc-card .ggc-card--pad .ggc-card-head(--band) .ggc-card-foot(--center --inset)` | `card` | both | P0 | 있음 |
| 통계 타일 (KPI) | `.ggc-stat-grid .ggc-stat` | `ggc-stat` | work | P0 | 있음 |
| 행 리스트 | `.ggc-list-row (.sev-bar)` | `ggc-list-row` | work | P1 | 있음 |
| 표 | `.ggc-table-wrap .ggc-table (--flat --kv .num tr.total)` | `table` | both | P0 | 있음 |
| 폼 필드 (라벨 · 입력 · 힌트 · 오류) | `.ggc-field (.hint .error .is-error)` | `input label textarea form-field` | both | P0 | 있음 |
| 검색창 | `.ggc-search` | `ggc-search` | work | P1 | 있음 |
| 스텝퍼 / 위저드 | `.ggc-wizard (--vertical) .ggc-wizard-mini` | `ggc-stepper` | both | P0 | 있음 |
| QR 로그인 블록 | `.ggc-qr .ggc-qr-install .ggc-login .ggc-login-credentials` | `ggc-qr-login` | work | P1 | 있음 |
| 본문 조판 | `.ggc-prose` | `ggc-prose` | both | P1 | 있음 |
| 하단 스티키 액션바 | `.ggc-actionbar` | `ggc-actionbar` | work | P0 | 있음 |
| 모달 / 다이얼로그 | `.ggc-modal (<dialog>, --sm --lg --alert --full --sheet)` | `dialog alert-dialog` | both | P0 | 있음 |
| 탭 | `.ggc-tabs .ggc-tablist .ggc-tab .ggc-tabpanel` | `tabs` | both | P0 | 있음 |
| 셀렉트 (네이티브) | `.ggc-select` | `select` | both | P0 | 있음 |
| 체크박스 · 라디오 · 칩 | `.ggc-check .ggc-radio .ggc-check-group(--column) .ggc-chip` | `checkbox radio-group` | both | P0 | 있음 |
| 알림 / 콜아웃 | `.ggc-alert (--info --success --warning --danger)` | `alert` | both | P0 | 있음 |
| 페이지네이션 | `.ggc-pagination` | `pagination` | both | P0 | 있음 |
| 브레드크럼 | `.ggc-breadcrumb` | `breadcrumb` | both | P0 | 있음 |
| 페이지 헤더 (메타 · 주 액션) | `.ggc-page-head` | `ggc-page-head` | work | P1 | 있음 |
| 스피너 | `.ggc-spinner .ggc-spinner-block` | `spinner` | both | P1 | 있음 |
| 스켈레톤 | `.ggc-skeleton` | `skeleton` | both | P1 | 있음 |
| 대민 페이지 컨테이너 · 페이지 타이틀 | `.ggc-public .ggc-public-main(--side) .ggc-page-title .ggc-h2` | `ggc-public-layout` | public | P0 | 있음 |
| 대민 메인 히어로 (안내 · 통합검색 · 바로가기) | `.ggc-hero` | `ggc-hero` | public | P1 | 있음 |
| 마스트헤드 (정부 공식 사이트 띠) | `.ggc-masthead` | `ggc-masthead` | public | P0 | 있음 |
| 아이덴티파이어 (기관 식별 띠) | `.ggc-identifier` | `ggc-identifier` | public | P0 | 있음 |
| 대민 헤더 + 주 메뉴 + 통합검색 | `.ggc-header .ggc-main-menu` | `ggc-public-header` | public | P0 | 있음 |
| 대민 푸터 | `.ggc-footer--public` | `ggc-public-footer` | public | P0 | 있음 |
| 사이드 내비게이션 (대민) | `.ggc-side-nav` | `ggc-side-nav` | public | P1 | 있음 |
| 구조화 목록 | `.ggc-structured-list` | `ggc-structured-list` | public | P1 | 있음 |
| 토글 스위치 | `.ggc-switch (--row)` | `switch` | both | P1 | 있음 |
| 토스트 | `.ggc-toast-region .ggc-toast (--success --warning --danger --info)` | `sonner` | both | P1 | 있음 |
| 아코디언 / 디스클로저 | `.ggc-accordion .ggc-accordion-group (<details>, --flush)` | `accordion` | both | P1 | 있음 |
| 날짜 입력 (네이티브) | `.ggc-date .ggc-date-range (--inline)` | `input (date)` | both | P1 | 있음 |
| 파일 업로드 | `.ggc-file .ggc-file-list (--compact)` | `ggc-file-upload` | both | P1 | 있음 |
| 드롭다운 메뉴 | `.ggc-menu (<details>, --end --up)` | `dropdown-menu` | both | P1 | 있음 |
| 링크 | `.ggc-link (--external --download --quiet --strong)` | `—` | both | P1 | 있음 |
| 빈 상태 | `.ggc-empty (--error --compact)` | `ggc-empty` | both | P1 | 있음 |
| 커스텀 리스트박스 (항상 보이는 목록 · 필터 · 다중) | `.ggc-listbox` | `listbox` | both | P2 | 있음 |
| 툴팁 | `.ggc-tooltip-wrap .ggc-tooltip (--bottom --start --end)` | `tooltip` | both | P2 | 있음 |
| 페이지 내 내비게이션 | `.ggc-in-page-nav` | `—` | both | P2 | 있음 |
| 텍스트 목록 | `.ggc-text-list (--dash --check --none --tight)` | `—` | both | P2 | 있음 |
| 콤보박스 (입력 + 팝업 목록) | `.ggc-combobox` | `command popover` | both | P2 | 예정 |
| 커스텀 달력 (범위 · 회기 표시) | `.ggc-calendar` | `calendar` | both | P2 | 예정 |
| 페이지 제목 · 제목 스케일 | `.ggc-page-title .ggc-h1 .ggc-h2 .ggc-h3 .ggc-text-sm .ggc-text-xs` | `ggc-page-head` | both | P0 | 있음 |
| 아이콘 (lucide 스프라이트) | `.ggc-icon (--lg --sm) .ggc-icon-sprite` | `—` | both | P0 | 있음 |
| 접힌 사이드바 | `.ggc-lnb--icon` | `sidebar` | work | P1 | 있음 |
| 데이터 표 (정렬 · 검색 · 열 · 쪽) | `—` | `ggc-data-table` | work | P0 | 있음 |
| 필터 스트립 | `—` | `ggc-filter-bar` | work | P1 | 있음 |
| 상세 배치 (본문 + 결재 레일) | `—` | `ggc-detail-layout` | work | P1 | 있음 |
| 위저드 배치 | `—` | `ggc-wizard-layout` | work | P1 | 있음 |
| 반응형 업무 배치 | `.ggc-work .ggc-work-grid .ggc-work-switch .ggc-work-filter .ggc-work-results .ggc-work-actions` | `—` | work | P0 | 있음 |
| 업무 전체메뉴 서랍(오른쪽 · 메뉴 전용 — 정보는 sheet) | `.ggc-drawer-backdrop .ggc-drawer-head .ggc-gnb-menu` | `—` | work | P0 | 있음 |
| 진행 막대 | `.ggc-progress (네이티브 <progress>)` | `progress` | both | P1 | 있음 |
| 긴 작업 진행 | `.ggc-job (--compact · data-state queued/running/stopping/unknown/done/failed/partial/stopped)` | `—` | both | P1 | 있음 |
| 휴대폰 1인 링크 화면 | `.ggc-solo .ggc-solo-head .ggc-solo-main .ggc-solo-bar` | `—` | public | P1 | 있음 |
| 서명 패드 | `.ggc-signature .ggc-signature-pad` | `—` | both | P1 | 있음 |
| 문서 미리보기 틀 (렌더러는 서비스) | `.ggc-viewer .ggc-viewer-tools .ggc-viewer-body .ggc-viewer-pages .ggc-viewer-page .ggc-viewer-state .ggc-viewer-note (--frame)` | `—` | both | P1 | 있음 |
| 좌우 두 칸 작업대 | `.ggc-split .ggc-split-list .ggc-split-handle .ggc-split-view .ggc-split-back` | `—` | work | P1 | 있음 |
| 세그먼트 컨트롤 (같은 판의 표현 바꾸기) | `.ggc-segmented (--block --sm · <button aria-pressed> 또는 radio label)` | `toggle-group` | both | P1 | 있음 |
| 아바타 (사람 · 기관 · AI) | `.ggc-avatar (--sm --lg --square --ai --member/--staff/--policy/--other) .ggc-avatar-row .ggc-avatar-group` | `avatar` | both | P1 | 있음 |
| AI 작업 상태 (생각 중 · 자료 찾는 중 · 쓰는 중 · 확인 필요 · 완료 · 오류) | `.ggc-agent (data-state thinking/tool/streaming/waiting/done/error/stopped · --inline) .ggc-agent-head .ggc-agent-steps .ggc-agent-body .ggc-agent-sources .ggc-agent-actions` | `—` | work | P1 | 있음 |
| 오른쪽 정보 서랍 (한 건의 부가 정보) | `.ggc-modal--sheet` | `sheet` | both | P1 | 있음 |
| 토글팁 (누르면 열리는 짧은 설명) | `.ggc-toggletip .ggc-toggletip-body (--end)` | `popover` | both | P1 | 있음 |
| 업무 작업 셸 (머리 48 · 한 장 화면 · 휴대폰 3칸 메뉴) | `.ggc-shell--work .ggc-gnb-now .ggc-shell-main--fill .ggc-fill` | `—` | work | P0 | 있음 |
| 한 줄 도구 줄 | `.ggc-toolbar (--pane --foot) .ggc-btn--icon .ggc-table--lead` | `—` | work | P0 | 있음 |
| 높이를 묶은 갱신 칸 (자막) | `.ggc-lines` | `—` | work | P1 | 있음 |
| 요약 숫자 띠 | `.ggc-stat-strip` | `—` | work | P1 | 있음 |

핵심 규칙:

- 버튼: 기본 높이 `--ggc-control-h` 36px · 모서리 `--ggc-radius` · 주 단추는 잉크, 그림자 없음.
  작게 32px / 크게 40px. 대민은 40px/48px/56px.
- 입력: 높이 `--ggc-input-h` 36px · 1px `--ggc-text-faint` · 모서리 `--ggc-radius` · 포커스는 공통 링.
  placeholder 를 유일한 라벨로 쓰지 않는다. 오류는 색 + 문구 + 아이콘.
- 배지: 알약형, 글자 + lucide 아이콘. 이모지와 문자 기호(체크 · 가위표 · 동그라미)를 아이콘으로 쓰지 않는다(ADR 0009).
- 카드: 흰 면 · 1px `--ggc-border` · `--ggc-radius-lg` · `--ggc-shadow-low`. 헤더는 제목 + 우측 액션 슬롯.
- 표: 얇은 보더, thead 상단 2px `--ggc-accent`, 셀 패딩 `--ggc-cell-pad` 8px 12px, 합계행 인셋 배경.
- 셸(업무): 새 화면은 `.ggc-shell--work` — 상단 한 줄(`--ggc-space-9`) + 메뉴(`--ggc-lnb-w`), 경로 줄 · 바닥 글 없음. 900 이하는 오른쪽 「전체메뉴」 서랍.
- 셸(대민): KRDS masthead → header/주 메뉴 → 본문(최대 1248px) → footer → identifier.
- 상태 3종(빈 상태 · 오류 · 로딩)을 화면마다 함께 만든다. 빈 상태 문구는 다음 행동을 말한다.

## 5. Layout Principles (레이아웃)

### 디자인 유형 — 업무 화면의 뼈대 넷

부품 · 색 · 글꼴은 같고 메뉴 자리 · 폭 · 촘촘함만 다르다. 서비스 하나에 하나, 말이 없으면 1번(`docs/guides/looks.md`).

| 번호 | 이름 | `<html>` | 뼈대 | 맞는 일 |
|---|---|---|---|---|
| 1 | 기본형 | (없음) | 왼쪽 메뉴 + 흰 바탕 | 메뉴 여럿을 오가는 업무 · 실시간 |
| 2 | 넓은 표형 | `data-ggc-look="wide"` | 남색 상단 줄 안의 메뉴 + 끝까지 이어지는 표 | 여러 건을 열로 견주기 |
| 3 | 한 건 집중형 | `data-ggc-look="single"` | 가운데 종이 한 장 | 한 건을 읽고 답하고 끝내기 |
| 4 | 나란히형 | `data-ggc-look="panes"` | 왼쪽 아이콘 메뉴 + 옅은 바탕 위의 흰 판 둘 | 목록을 훑으며 내용을 바로 보기 |

### 간격 · 폭

| 토큰 | 값 | 무엇 |
|---|---|---|
| `--ggc-space-1` | 4px | 간격 스케일 (KRDS gap 부분집합) |
| `--ggc-space-2` | 8px | 간격 스케일 (KRDS gap 부분집합) |
| `--ggc-space-3` | 12px | 간격 스케일 (KRDS gap 부분집합) |
| `--ggc-space-4` | 16px | 간격 스케일 (KRDS gap 부분집합) |
| `--ggc-space-5` | 20px | 간격 스케일 (KRDS gap 부분집합) |
| `--ggc-space-6` | 24px | 간격 스케일 (KRDS gap 부분집합) |
| `--ggc-space-7` | 32px | 간격 스케일 (KRDS gap 부분집합) |
| `--ggc-space-8` | 40px | 간격 스케일 (KRDS gap 부분집합) |
| `--ggc-space-9` | 48px | 간격 스케일 (KRDS gap 부분집합) |
| `--ggc-space-10` | 64px | 간격 스케일 (KRDS gap 부분집합) |
| `--ggc-space-11` | 80px | 간격 스케일 (KRDS gap 부분집합) |
| `--ggc-gnb-h` | 64px | GNB 높이 |
| `--ggc-lnb-w` | 256px | LNB 폭 |
| `--ggc-main-max` | 1320px | 대시보드 본문 최대폭 |
| `--ggc-main-max-wide` | 1360px | 기타 업무 화면 최대폭 |
| `--ggc-container-max` | 1280px | 유틸리티 바 · 푸터 inner 폭 (대민 1248px) |

- 간격은 4의 배수인 위 단계만 쓴다. 가까운 것은 같은 묶음, 먼 것은 다른 묶음으로 읽힌다 — 묶음 안보다 묶음 사이를 넓게 둔다.
- 위아래로 쌓인 것은 왼쪽 시작선이 같다. 1~5px 어긋남은 일부러 한 것으로 보이지 않는다(`tools/visual-check.cjs` 가 잡는다).
- 2단 배치는 고정 격자 대신 `flex-wrap` + `flex-basis`(예: `flex: 1 1 560px`)로 짠다 — 미디어 쿼리 없이 접힌다.
- 넓은 표·코드는 자기 컨테이너 안에서 스크롤(`.ggc-table-wrap`). 본문이 가로 스크롤되게 두지 않는다.
- 밀도: 행 리스트 `--ggc-row-pad` 12px 16px · 카드 `--ggc-card-pad` 16px 20px. 대민은 20px 24px · 24px 24px.
- Surface Archetype(업무 화면 6종): Monitor(KPI 4열 + 큐) · Explore(필터 + 표) · Learn/Decide(상세 + 결재)
  · Configure(스텝퍼 + 스티키 액션바) · Converse(대화 + 출처) · Operate(실시간 상태 + 로그).

## 6. Depth & Elevation (깊이)

- `--ggc-shadow-low` = `0 2px 4px rgba(20, 30, 50, 0.05), 0 4px 8px rgba(20, 30, 50, 0.10)` — 카드 · 머리 줄.
- `--ggc-shadow-med` = `0 2px 4px rgba(20, 30, 50, 0.05), 0 4px 12px rgba(20, 30, 50, 0.10)` — 뜨는 층 — 메뉴 · 툴팁 · 토글팁.
- `--ggc-shadow-high` = `0 4px 6px rgba(20, 30, 50, 0.10), 0 12px 24px rgba(20, 30, 50, 0.15)` — 모달 · 서랍.
- 그림자는 이 셋뿐이다. 선과 그림자를 둘 다 세게 쓰지 않는다. 단추에는 그림자가 없다.
- radius: `--ggc-radius-sm` 6px (작은 칸) · `--ggc-radius` 10px (버튼·입력) · `--ggc-radius-lg` 12px (카드·판) · `--ggc-radius-full` (배지·아바타).
- 움직임: `--ggc-motion-fast` 125ms (hover · 누름) · `--ggc-motion-medium` 300ms (서랍 · 모달) · `--ggc-motion-slow` 700ms (진행). 처리 중임을 알릴 때만 움직인다.
- 포커스 링: `--ggc-focus-ring` = `0 0 0 3px rgba(60, 93, 147, 0.20)`. `forced-colors` 에서는 `outline: 3px solid Highlight` 로 복원된다.

## 7. Do's and Don'ts (규칙)

**Do**

- 토큰 이름(`var(--ggc-*)`)만 쓴다. 값은 `ggc-tokens.css` 한 곳에만 산다.
- 상태 라벨은 결재·문서 흐름 어휘(접수 · 검토 · 결재 · 시행 · 완료 · 반려). 영문 UI 라벨을 남기지 않는다.
- 사용자 표기는 실명·역할·부서. UUID 를 보여주지 않는다. 공개 화면의 이름은 `이○○` 마스킹.
- 법령은 「낫표」+ 공포 명칭 그대로. 오류 문구는 사유와 근거를 함께 준다. AI 산출물에는 출처를 병기한다.
- 링크에 밑줄, `:focus-visible` 가시 링, 색 단독 의미 전달 금지, 키보드로 전 동선 도달.

**Don't**

- 새 색을 만들지 않는다(주 색상이 9종이 됐던 기제). 필요하면 정본에 먼저 넣는다.
- `#246BEB` · `#256EF4`(KRDS 기본 파랑) · 다크 팔레트 · 외부 폰트 CDN · `outline:none` 단독.
- `--ggc-text-faint` 를 텍스트에 쓰지 않는다(AA 미달). 금/앰버를 역할 배지 밖으로 확산시키지 않는다.
- 업무 화면에 히어로·마케팅 카피·이모지 상태 표시·상대시간("3시간 전")을 쓰지 않는다.
- 업무 프로필과 대민 프로필을 한 화면에 섞지 않는다. 대민에 업무 GNB/LNB 셸을 쓰지 않는다.

## 8. Responsive Behavior (반응형)

정본 CSS 가 실제로 쓰는 경계다(생성할 때 `@media` 에서 읽는다). 새 경계를 만들지 말고 여기서 고른다 — 큰 갈림은 900 과 1100 둘이다.

| 폭(px) | 거기서 바뀌는 것 |
|---|---|
| 380 | 숫자 타일이 한 칸(작은 휴대폰) |
| 480 | 모달이 화면 전체로 · 토스트와 바닥 띠가 폭을 다 쓴다 |
| 560 | 옆으로 눕힌 휴대폰의 서명 칸(높이 430 이하일 때만) |
| 600 | 휴대폰 — 표가 두 줄 목록으로, 도구 단추가 아이콘으로 |
| 768 | 단폭 화면(`.ggc-page-main`)의 여백 |
| 900 | **메뉴가 「전체메뉴」 서랍으로**(업무 · 대민 공통) |
| 1024 | 숫자 타일 네 칸 → 두 칸 |
| 1100 | **두 칸 → 한 칸** — 목록과 문서, 본문과 옆 판 |
| 1200 | 유형 2 · 4번의 제목 · 거르기 · 실행이 한 줄로 |
| 1680 | 넓은 모니터의 본문 최대폭 |

- 확인하는 폭: 390(휴대폰) · 768(태블릿 세로) · 1024(태블릿 가로) · 1440(데스크톱), 넓게 쓰면 1920. 모든 폭에서 페이지 가로 넘침은 0 이다.
- 표는 제 칸 안에서만 가로로 밀린다. 밀려서 **안 보이는 열**이 생기면 열을 줄이거나 이름 열(`.ggc-table--lead`)이 남는 폭을 갖게 한다.
- 터치 대상은 대민 프로필에서 44px 이상(컨트롤 48px). `prefers-reduced-motion` 을 존중한다.

## 9. Agent Prompt Guide (에이전트 프롬프트 지침)

화면을 만들거나 고칠 때마다 이 순서를 지킨다. 그리지 않은 화면은 끝난 화면이 아니다.

1. **읽는다** — 이 문서와 `skills/ggc-design/SKILL.md`. 가장 가까운 갤러리 화면 하나를 고른다.
2. **만든다** — 그 화면의 마크업에서 시작하고 값은 토큰으로만 쓴다.
3. **그린다** — `node tools/visual-check.cjs <화면>` 이 네 폭을 찍고 넘침 · 숨은 열 · 잘림 · 겹침 · 어긋남 · 여백 · 위계를 잰다.
4. **본다** — 찍은 그림을 열어 정렬 · 여백 · 무엇이 먼저 보이는가를 확인한다. 도구는 「보기 좋은가」를 모른다.
5. **고치고 3번으로** — 결함 0 이고 그림도 괜찮을 때까지 되풀이한다.

Claude Design · Claude Code 에서 화면을 요청할 때 아래를 첫 메시지에 붙인다.

```
경기도의회 공통 디자인 시스템(DESIGN.md)을 그대로 따른다.
- 프로필: [업무 | 대민] — 업무면 .ggc-shell--work, 고밀도 표 중심. 대민이면 KRDS masthead/identifier 셸, 컨트롤 48px.
- 유형(업무만): [1 기본형 | 2 넓은 표형 | 3 한 건 집중형 | 4 나란히형]. 말이 없으면 1번.
- 색은 --ggc-* 토큰만. 새 색 금지. 진한 단추는 하나. 상태 배지는 글자 + lucide 아이콘.
- 화면 유형: [Monitor | Explore | Learn/Decide | Configure | Converse | Operate] 의 슬롯 구성을 따른다.
- 빈 상태·오류·로딩 3종을 함께 만든다. 문장은 평서형(–다), 빈 상태·오류 문구만 존댓말.
- 사용자 표기는 실명·역할·부서, 날짜는 YYYY-MM-DD, 숫자는 단위·천단위 콤마·오른쪽 정렬.
- 외부 CDN·outline:none·다크 팔레트를 쓰지 않는다. :focus-visible 링을 유지한다.
- 다 만들면 390·768·1024·1440 폭으로 그려 보고, 어긋난 곳을 고친 뒤 다시 그려 확인한다.
```

시안을 코드로 옮길 때는 인라인 `style=` 을 `.ggc-*` 클래스로 흡수하고, `style-hover` 같은
Claude Design 런타임 속성은 `:hover` 규칙으로 손으로 옮긴다(`skills/ggc-design/references/porting.md`).
검증은 `python design/check_design.py --gate <서비스경로>`.
