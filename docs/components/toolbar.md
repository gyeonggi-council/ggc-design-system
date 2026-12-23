# 한 줄 도구 줄 — `.ggc-toolbar`

목록 머리 · 문서 칸 머리 · 맨 아래 실행 막대에 쓰는 한 줄이다. [덜어내기 R7](../guides/less.md)의 구현이다.
왼쪽은 **무엇을 볼지**(이름 · 보기 · 찾기 · 거르기), 오른쪽 `.end` 는 **무엇을 할지**(실행).
실물: 갤러리 [의안 목록](../../design/examples/explore.html) · [주간 보고](../../design/examples/workbench.html) · [발언 영상 추출](../../design/examples/process.html).

## 마크업

```html
<div class="ggc-toolbar">
  <div class="ggc-segmented ggc-segmented--sm" role="radiogroup" aria-label="상태">…</div>
  <div class="ggc-search">…</div>
  <button class="ggc-btn ggc-btn--ghost ggc-btn--sm" type="button" aria-expanded="false" aria-controls="more">
    <svg class="ggc-icon" aria-hidden="true"><use href="#i-funnel"/></svg><span class="label">조건</span></button>
  <div class="end">
    <button class="ggc-btn ggc-btn--ghost ggc-btn--sm ggc-btn--icon" type="button">
      <svg class="ggc-icon" aria-hidden="true"><use href="#i-download"/></svg><span class="label">내려받기</span></button>
    <button class="ggc-btn ggc-btn--primary ggc-btn--sm" type="button">검토 완료</button>
  </div>
</div>
```

## 변형

| 클래스 | 언제 |
|---|---|
| (없음) | 카드 · 표 바로 위 |
| `--pane` | 칸 머리. 아래 선과 좌우 여백이 있다. 이름은 `.title` 하나 |
| `--foot` | [한 장 화면](shell.md)의 맨 아래 실행 막대. 떠 있지 않고 자기 칸을 차지해 내용을 덮지 않는다 |

함께 쓰는 것:

- `.ggc-btn--icon` — 아이콘만 있는 단추. 이름은 `.label`(눈에서만 숨는다) 또는 `aria-label` 이 갖는다. 뜻이 하나로 굳은 아이콘(내려받기 · 정보 · 이전 · 다음 · 더보기)에만 쓴다.
- `.ggc-table--lead` — 이름 열(`.lead`)이 남는 폭을 갖고 나머지 열은 글자만큼만 차지하는 표.

## 좁은 화면

- 600 이하에서 보조 단추(`svg` + `.label`)는 아이콘만 남는다. **주 단추는 글을 지킨다.**
- `--pane` · `--foot` 은 줄을 바꾸지 않는다. 넘치면 드문 동작을 ⋯ 메뉴([menu.md](menu.md))로 옮긴다.
- 혼자 한 줄을 차지하는 단추를 만들지 않는다.

## 규칙

- 한 화면에 진한 단추는 하나다. 판정: `.ggc-btn--primary` 를 센다.
- 자주 쓰는 동작을 ⋯ 에 넣지 않는다. 판정: 하루에 여러 번 누르는가.
- 자료를 치는 대로 거르면 [검색] 단추를 따로 두지 않는다.
- 실행할 수 없으면 단추를 지우지 않고 끄고, 이유를 같은 줄 왼쪽에 쓴다.

## 키보드 · ARIA

도구 줄은 화살표 이동을 하지 않는 보통 묶음이다. `role="toolbar"` 를 붙이지 않는다 — 붙이면 화살표 이동을 만들어야 한다.
이름이 필요하면 `role="group"` + `aria-label`.

## 프로필 · Tier 2

업무 전용이다. Tier 2 는 `flex` 줄에 shadcn `button`(size `icon`) · `toggle-group` 을 놓아 같은 순서로 만든다.
