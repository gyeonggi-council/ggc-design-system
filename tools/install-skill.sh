#!/usr/bin/env bash
# install-skill.sh — 이 저장소의 디자인 스킬을 에이전트가 찾는 자리에 **링크**한다 (복사하지 않는다 — 복사는 드리프트다).
#
#   bash tools/install-skill.sh            # 사용자 전역: 아래 두 자리 → 이 저장소의 skills/ggc-design
#   bash tools/install-skill.sh <프로젝트>  # 프로젝트 전용: <프로젝트>/ 밑의 같은 두 자리
#   bash tools/install-skill.sh --unlink [<프로젝트>]
#
#   .claude/skills/ggc-design   Claude Code
#   .agents/skills/ggc-design   Codex 와 그 자리를 함께 읽는 도구
# 다른 도구는 GGC_SKILL_DIRS 로 자리를 준다(빈칸으로 구분, 예: GGC_SKILL_DIRS=".gemini/skills").
#
# 이미 맞게 걸린 자리는 그대로 두고, 다른 것이 있는 자리는 건드리지 않고 알린다(exit 1).
# 링크 뒤 Claude Code 에서 /ggc-design 으로 부른다. 스킬은 GGC_DS_ROOT 환경변수가 있으면 그것을,
# 없으면 링크 대상(이 저장소)을 정본 루트로 쓴다 — 심볼릭 링크라 SKILL.md 의 ../.. 가 저장소를 가리킨다.
# Windows 는 개발자 모드 또는 관리자 권한에서 심볼릭 링크가 만들어진다. 안 되면 정션(junction)으로 대신한다.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/.." && pwd)"
SRC="$ROOT/skills/ggc-design"

mode="link"
if [ "${1:-}" = "--unlink" ]; then mode="unlink"; shift; fi
BASE="${1:-$HOME}"
[ -f "$SRC/SKILL.md" ] || { echo "스킬을 찾을 수 없다: $SRC"; exit 1; }

is_ours() { [ -e "$1/SKILL.md" ] && [ "$(cd "$1" && pwd -P)" = "$(cd "$SRC" && pwd -P)" ]; }

fail=0
for dir in ${GGC_SKILL_DIRS:-.claude/skills .agents/skills}; do
  DEST="$BASE/$dir/ggc-design"
  if [ "$mode" = "unlink" ]; then
    # 링크만 푼다 — 그 자리에 진짜 폴더가 있으면 남의 것일 수 있어 지우지 않는다
    if [ -L "$DEST" ]; then rm "$DEST"; echo "해제: $DEST"
    elif is_ours "$DEST"; then rmdir "$DEST" && echo "해제(정션): $DEST"
    elif [ -e "$DEST" ]; then echo "링크가 아니다 — 직접 확인: $DEST"; fail=1
    else echo "없음: $DEST"; fi
    continue
  fi
  if is_ours "$DEST"; then echo "이미 걸려 있다: $DEST"; continue; fi
  if [ -e "$DEST" ] || [ -L "$DEST" ]; then echo "다른 것이 있다: $DEST (확인하고 옮긴 뒤 다시)"; fail=1; continue; fi
  mkdir -p "$BASE/$dir"
  case "$(uname -s)" in
    MINGW*|MSYS*|CYGWIN*)
      win_src="$(cygpath -w "$SRC")"; win_dest="$(cygpath -w "$DEST")"
      if cmd //c "mklink /D \"$win_dest\" \"$win_src\"" >/dev/null 2>&1; then echo "심볼릭 링크: $DEST → $SRC"
      elif cmd //c "mklink /J \"$win_dest\" \"$win_src\"" >/dev/null 2>&1; then echo "정션: $DEST → $SRC"
      else echo "링크 실패 — 개발자 모드를 켜거나 관리자 셸에서 실행: $DEST"; fail=1; fi ;;
    *)
      ln -s "$SRC" "$DEST"; echo "심볼릭 링크: $DEST → $SRC" ;;
  esac
done

[ "$mode" = "unlink" ] || echo "확인: GGC_DS_ROOT=$ROOT  (환경변수로 두면 어디서 불러도 같은 정본을 본다)"
exit "$fail"
