#!/usr/bin/env bash
# tune-save.sh — 검사를 통과한 변경을 main 에 저장하고 글에 답한다. .github/workflows/tune.yml 의 save 가 부른다 (ADR 0021)
#
#   OK=yes NUMBER=<글 번호> bash tools/tune-save.sh <tune.py run 의 결과 폴더>
#
# 검사하는 동안 main 이 바뀌었으면 push 가 거절된다 — 덮어쓰지 않고 다시 반영하라고 답한다.
set -eu
OUT="$1"; REPORT="$OUT/report.md"; STATE="not planned"
RUN="${GITHUB_SERVER_URL:-https://github.com}/$GITHUB_REPOSITORY/actions/runs/${GITHUB_RUN_ID:-0}"
mkdir -p "$OUT"
[ -s "$REPORT" ] || printf '**저장하지 않았습니다.** 검사를 끝까지 돌리지 못했습니다. 저장소는 그대로입니다. 잠시 뒤 다시 반영해 주세요.\n' > "$REPORT"

if [ "${OK:-}" = yes ]; then
  git config user.name "github-actions[bot]"
  git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
  # 검사하는 쪽은 밖에서 받은 도구를 돌린다. 여기서는 토큰과 생성물 · 문서만 받는다
  only=(); while IFS= read -r p; do only+=("--include=$p"); done < <(python3 tools/tune.py saved)
  if ! { git apply --index --binary "${only[@]}" "$OUT/change.patch" && git commit --quiet --file "$OUT/commit.txt"; }; then
    printf '**저장하지 않았습니다.** 검사 결과를 옮기지 못했습니다. 저장소는 그대로입니다. 잠시 뒤 다시 반영해 주세요.\n' > "$REPORT"
  elif git push --quiet origin HEAD:main; then
    STATE="completed"
    # 이 토큰의 push 는 누리집 빌드를 깨우지 않는다 — 따로 요청한다
    gh api --silent -X POST "repos/$GITHUB_REPOSITORY/pages/builds" || printf '\n견본 누리집을 새로 만들라는 요청은 실패했습니다. 다음 저장 때 함께 바뀝니다.\n' >> "$REPORT"
  else
    printf '**저장하지 않았습니다.** 검사하는 동안 저장소가 바뀌었습니다. 몇 분 뒤 화면을 새로 고치고 다시 반영해 주세요.\n' > "$REPORT"
  fi
fi
printf '\n[검사 기록](%s)\n' "$RUN" >> "$REPORT"
gh issue comment "$NUMBER" --repo "$GITHUB_REPOSITORY" --body-file "$REPORT"
gh issue close "$NUMBER" --repo "$GITHUB_REPOSITORY" --reason "$STATE"
