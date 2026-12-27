#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tune.py — 「공통 값 고치기」 화면에서 온 요청을 검사하고 정본에 넣는다 (ADR 0021 · docs/guides/tune.md)

  python tools/tune.py run --event <이벤트.json> --out <폴더>   # 검증 → 적용 → 생성물 → 검사 → 보고 (워크플로가 부른다)
  python tools/tune.py apply --event <이벤트.json>               # 검증 · 적용까지만
  python tools/tune.py verify --event <본문 목록.json>           # 이슈 본문 여럿을 검증만 — 화면과 도구가 같은 판정을 하는지 볼 때(check-tune.cjs)
  python tools/tune.py saved                                     # 저장할 때 담는 파일 목록(tune-save.sh)
  python tools/tune.py --sample                                  # 견본 이벤트(JSON) — PR 에서 끝까지 돌려 볼 때
  python tools/tune.py --self-check                              # 검증 · 적용 시험

이벤트는 GitHub 의 issues 이벤트 파일이다. 본문의 ```json 블록 하나만 읽고, design/tunable.json 에 있는 이름과 범위만 통과시킨다.
본문은 누구나 쓸 수 있는 글이다 — 셸에 넘기지 않고, 허용 목록 밖은 이유를 적어 돌려보낸다.
검증 · 적용은 표준 라이브러리만 쓴다. 생성물은 AGENTS.md 「다시 만들 것」 표의 도구(node · Chrome · python-pptx)가 필요하다.
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys
import time
from urllib.parse import urlencode

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(ROOT, "design"))
import check_design as cd  # noqa: E402  — 대비 계산 · 바탕색 상수를 복제하지 않는다

RULES = "design/tunable.json"
TOKENS = "design/ggc-tokens.css"
CONTRACT = "docs/contract.md"
CHANGELOG = "CHANGELOG.md"
PLUGIN = ".claude-plugin/plugin.json"
SCOPES = {"root": ":root", "public": '[data-ggc-profile="public"]'}
# 저장할 때 담는 파일 — 이 밖의 것은 담지도, 저장하는 쪽에서 받지도 않는다(tune-save.sh 가 같은 목록을 읽는다)
SAVED = [TOKENS, "design/examples/examples-standalone.html", "design/examples/preview-*", "design/examples/shots/*", "design/ppt/dist/*",
         "public/r/*", "registry.json", "DESIGN.md", CONTRACT, CHANGELOG, PLUGIN]
# 진하기는 화면이 1 단위로 반올림해 보이고 색은 256 단계로 잘린다 — 둘이 겹치면 1 가까이 어긋난다
SHADE_SLACK = 1
KST = datetime.timezone(datetime.timedelta(hours=9))


class Reject(Exception):
    """요청을 받지 않는 이유. 사람이 읽는 문장 목록."""
    def __init__(self, *reasons):
        super().__init__(" / ".join(reasons))
        self.reasons = list(reasons)


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8", newline="") as f:
        return f.read()


def write(rel, text):
    with open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="") as f:
        f.write(text)


# ------------------------------------------------------------------ 토큰 읽기
def block_span(css, scope):
    """줄 첫머리에 선택자가 있는 최상위 블록의 (시작, 끝). 머리 주석 속 설명은 줄이 ' * ' 로 시작해 걸리지 않는다."""
    m = re.search(r"^" + re.escape(SCOPES[scope]) + r" \{\n(.*?)^\}", css, re.M | re.S)
    if not m:
        raise SystemExit("토큰 파일에서 %s 블록을 찾지 못했다" % SCOPES[scope])
    return m.start(1), m.end(1)


def tokens_of(css):
    out = {}
    for scope in SCOPES:
        a, b = block_span(css, scope)
        out[scope] = {k: v.strip() for k, v in re.findall(r"--ggc-([\w-]+):\s*([^;]+);", re.sub(r"/\*.*?\*/", "", css[a:b], flags=re.S))}
    return out


def darkness(hex_):
    """OKLCH 밝기 L 을 뒤집은 진하기(0 흰색 ~ 100 검정). 화면의 진하기 손잡이와 같은 수."""
    r, g, b = [(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4) for c in (int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5))]
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    return 100 * (1 - (0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s))


def num(value, knob):
    """견줄 수 있는 수 — 치수는 px(두 값짜리는 part 번째), 색은 진하기."""
    if knob.get("kind") == "shade":
        return darkness(value)
    return int(value.split()[knob.get("part", 0)].replace("px", ""))


# ------------------------------------------------------------------ 요청 검증
def parse(body):
    blocks = re.findall(r"```json\n(.*?)\n```", (body or "").replace("\r\n", "\n"), re.S)
    if len(blocks) != 1:
        raise Reject("글 안에서 고칠 값을 찾지 못했습니다. 「공통 값 고치기」 화면에서 「반영」을 눌러 만든 글을 그대로 등록해 주세요")
    try:
        req = json.loads(blocks[0])
        changes = []
        for key, move in req["changes"].items():   # "root.text-base": "14px>15px" — 주소에 담기므로 짧게 적는다
            (scope, token), (old, new) = key.split("."), move.split(">")
            changes.append({"scope": scope, "token": token, "from": old, "to": new})
    except (ValueError, KeyError, TypeError, AttributeError):
        raise Reject("고칠 값의 형식이 깨졌습니다. 글을 고치지 말고 화면에서 다시 「반영」을 눌러 주세요")
    if not changes:
        raise Reject("바뀐 값이 없습니다")
    reason = re.sub(r"[`<>|\[\]\\*_#]|https?://\S+", " ", str(req.get("reason") or ""))
    return changes, re.sub(r"\s+", " ", reason).strip()[:200]


def knobs_for(rules, scope, token):
    """이 자리(root = 업무 · 함께, public = 도민)에서 이 토큰을 움직이는 손잡이와 범위."""
    for g in rules["groups"]:
        for k in g["knobs"]:
            lim = k.get("public") if scope == "public" else k.get("work") or k.get("both")
            if token in k["tokens"] and lim:
                yield k, lim


def validate(changes, rules, now):
    bad = []
    for c in changes:
        scope, token, old, new = c["scope"], c["token"], c["from"], c["to"]
        found = list(knobs_for(rules, scope, token)) if scope in SCOPES else []
        if not found or token not in now[scope]:
            bad.append("이 화면에서 고칠 수 없는 값이 들어 있습니다")
            continue
        name = found[0][0]["name"]
        shape = r"#[0-9a-f]{6}" if found[0][0].get("kind") == "shade" else r"[0-9]{1,2}px [0-9]{1,2}px" if "part" in found[0][0] else r"[0-9]{1,2}px"
        if not re.fullmatch(shape, new):
            bad.append("「%s」의 새 값 형식이 맞지 않습니다" % name)
            continue
        if old != now[scope][token]:
            bad.append("「%s」 값이 그 사이 바뀌었습니다. 몇 분 뒤 화면을 새로 고치고 다시 맞춰 주세요" % name)
            continue
        if new == old:
            bad.append("「%s」는 바뀐 것이 없습니다" % name)
        if "part" in found[0][0] and any(a != b and i not in [k["part"] for k, _ in found] for i, (a, b) in enumerate(zip(old.split(), new.split()))):
            bad.append("이 화면에서 고칠 수 없는 값이 들어 있습니다")
        for k, (lo, hi) in found:
            first = next((x for x in changes if x["scope"] == scope and x["token"] == k["tokens"][0]), None)
            moved = num(first["to"], k) - num(first["from"], k) if first and re.fullmatch(shape, first["to"]) and first["from"] == now[scope].get(first["token"]) else 0
            if abs(num(new, k) - num(old, k) - moved) > (SHADE_SLACK if k.get("kind") == "shade" else 0):
                bad.append("「%s」는 함께 움직이는 값입니다. 하나만 따로 고칠 수 없습니다" % k["name"])
            # 함께 움직이는 값은 첫 값과의 차이를 지킨다 — 범위도 그만큼 옮긴다
            off = num(old, k) - num(now[scope].get(k["tokens"][0], now["root"][k["tokens"][0]]), k)
            slack = SHADE_SLACK if k.get("kind") == "shade" else 0
            if not lo + off - slack <= num(new, k) <= hi + off + slack:
                bad.append("「%s」가 정한 범위를 벗어났습니다" % k["name"])
        if found[0][0].get("kind") == "shade":
            rgb = [int(new[i:i + 2], 16) for i in (1, 3, 5)]
            if max(rgb) - min(rgb) > 20:
                bad.append("「%s」는 회색 안에서만 고칩니다. 새 색은 넣지 않습니다" % name)
    if bad:
        raise Reject(*dict.fromkeys(bad))

    after = {s: dict(v) for s, v in now.items()}
    for c in changes:
        after[c["scope"]][c["token"]] = c["to"]
    for view in (after["root"], {**after["root"], **after["public"]}):
        for rule in rules["order"]:
            sizes = [int(view[t].replace("px", "")) for t in rule["tokens"]]
            if sizes != sorted(sizes):
                bad.append(rule["say"])
        dark = [darkness(view[t]) for t in rules["darker"]["tokens"]]
        if dark != sorted(dark, reverse=True):
            bad.append(rules["darker"]["say"])
        for t in rules["contrast"]["tokens"]:
            if min(cd.contrast(view[t], bg) for bg in (cd.WHITE, rules["contrast"]["on"], *(view[x] for x in rules["contrast"]["onTokens"]))) < rules["contrast"]["min"]:
                bad.append(rules["contrast"]["say"])
    if bad:
        raise Reject(*dict.fromkeys(bad))


# ------------------------------------------------------------------ 적용
def comment_for(old_comment, c, version):
    """값 옆 주석에서 옛 값의 근거(진하기 · 대비 · shadcn 단계)를 지우고 무엇이 언제 바뀌었는지 적는다."""
    text = old_comment[2:-2].strip() if old_comment else ""
    text = re.sub(r"\s*\(v[\d.]+: [^()→]*→[^()]*\)|\s*\(shadcn [^)]*\)|\s*\(L \.\d+\)", "", text)
    text = re.sub(r"L \.\d+(?: · | — )?", "", text)
    if c["token"].startswith("text-") and c["to"].startswith("#"):
        text = "흰 %.2f · bg %.2f" % (cd.contrast(c["to"], cd.WHITE), cd.contrast(c["to"], cd.PAGE_BG))
    return "/* %s */" % " ".join(x for x in (text, "(v%s: %s → %s)" % (version, c["from"], c["to"])) if x)


def apply_tokens(css, changes, version, today):
    for c in changes:
        a, b = block_span(css, c["scope"])
        pat = re.compile(r"(--ggc-%s: *)%s;([ \t]*)(/\*.*?\*/)?" % (re.escape(c["token"]), re.escape(c["from"])), re.S)
        body, n = pat.subn(lambda m: "%s%s;%s%s" % (m.group(1), c["to"], m.group(2) or "  ", comment_for(m.group(3), c, version)), css[a:b])
        if n != 1:
            raise SystemExit("--ggc-%s 를 한 번만 고쳐야 하는데 %d번 맞았다" % (c["token"], n))
        css = css[:a] + body + css[b:]
    t = tokens_of(css)["root"]
    ramp = lambda bg: " > ".join("%.2f" % cd.contrast(t[k], bg) for k in ("text-strong", "text", "text-muted", "text-subtle"))
    css = re.sub(r"(단조성 유지: )[\d. >]+(?= \(흰 기준\))", lambda m: m.group(1) + ramp(cd.WHITE), css)
    css = re.sub(r"(위에서도 )[\d. >]+(?= 로 AA)", lambda m: m.group(1) + ramp(cd.PAGE_BG), css)
    return re.sub(r"(공통 디자인 토큰 )v[\d.]+ \([\d-]+\)", r"\g<1>v%s (%s)" % (version, today), css, count=1)


def apply_contract(md, changes):
    """계약 문서가 값을 함께 적어 둔 자리만 따라 고친다 — 「이름 `#값`」 · 「값(`--ggc-이름`)」."""
    for c in changes:
        if c["scope"] == "root":
            t, old, new = re.escape(c["token"]), re.escape(c["from"]), c["to"].upper() if c["to"].startswith("#") else c["to"]
            md = re.sub(r"(?i)((?<![\w-])%s `)%s(`)" % (t, old), lambda m: m.group(1) + new + m.group(2), md)
            md = re.sub(r"(?i)(?<![\w#])(`?)%s(`?\(`--ggc-%s`)" % (old, t), lambda m: m.group(1) + new + m.group(2), md)
    return md


def full(group, knob):
    return " ".join(x for x in (knob["name"], group.get("noun")) if x)


def human(changes, rules):
    """사람이 읽는 줄 — 손잡이 하나에 한 줄: (이름, 어디에, 전, 후)."""
    rows = []
    for g in rules["groups"]:
        for k in g["knobs"]:
            for scope in SCOPES:
                c = next((c for c in changes if c["scope"] == scope and c["token"] == k["tokens"][0]), None)
                if not c or not any(x is k for x, _ in knobs_for(rules, scope, c["token"])):
                    continue
                a, b = num(c["from"], k), num(c["to"], k)
                if k.get("kind") == "shade":
                    a, b = ["%.0f" % x for x in (a, b)]
                if a != b:
                    rows.append((full(g, k), "모두" if k.get("both") else "도민 화면" if scope == "public" else "업무 화면", a, b))
    return rows


def table(rows):
    return "\n".join(["| 값 | 어디에 | 전 | 후 |", "|---|---|---|---|"] + ["| %s | %s | %s | %s |" % r for r in rows])


def next_version(changelog):
    major, minor, patch = re.search(r"^## \[(\d+)\.(\d+)\.(\d+)\]", changelog, re.M).groups()
    return "%s.%s.%d" % (major, minor, int(patch) + 1)


def apply(changes, reason, rules, issue):
    log = read(CHANGELOG)
    version, today = next_version(log), datetime.datetime.now(KST).strftime("%Y-%m-%d")
    rows = human(changes, rules)
    names = " · ".join(dict.fromkeys(r[0] for r in rows)) or "공통 값"
    write(TOKENS, apply_tokens(read(TOKENS), changes, version, today))
    write(CONTRACT, apply_contract(read(CONTRACT), changes))
    write(PLUGIN, re.sub(r'("version": ")[^"]+', r"\g<1>" + version, read(PLUGIN), count=1))
    source = " ([#%d](https://github.com/%s/issues/%d))" % (issue, rules["repo"], issue) if issue else ""
    entry = "\n".join([
        "## [%s] — %s ⚠ D1(`ggc-tokens.css`) · 공통 값 — %s" % (version, today, names), "",
        "「공통 값 고치기」 화면에서 반영했다%s.%s" % (source, " 이유: %s" % reason if reason else ""), "",
        table(rows), "",
        "- **바뀐 토큰** — " + " · ".join("`--ggc-%s`%s %s → %s" % (c["token"], "(대민)" if c["scope"] == "public" else "", c["from"], c["to"]) for c in changes),
        "- **서비스가 할 일** — 그 화면을 다음에 고칠 때 토큰 파일을 다시 복사한다(`python tools/ggc.py upgrade <서비스>`).", "", ""])
    at = log.index("## [")
    write(CHANGELOG, log[:at] + entry + log[at:])
    return version, names, rows


# ------------------------------------------------------------------ 생성물 · 검사
def together(jobs):
    """서로 기대지 않는 명령을 함께 돌린다. (이름, 종료코드, 출력) 목록."""
    procs = [(name, subprocess.Popen(cmd, cwd=ROOT, env={**os.environ, "PYTHON": sys.executable}, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8")) for name, cmd in jobs]
    out = []
    for name, p in procs:
        text = p.communicate()[0]
        print("--- %s → %d\n%s" % (name, p.returncode, text[-3000:]), flush=True)
        out.append((name, p.returncode, text))
    return out


def regenerate():
    py = sys.executable
    return (together([("DESIGN.md", [py, "tools/build-design-md.py"]), ("registry.json", [py, "tools/build-registry-json.py"])])
            + together([("public/r", ["npx", "--yes", "shadcn@4.19.0", "build", "registry.json", "-o", "public/r"]),
                        ("팔레트 그림", [py, "design/examples/build-preview.py"]), ("PPT", [py, "design/ppt/build-ppt.py"]),
                        ("한 파일 갤러리", [py, "design/examples/build-standalone.py"]), ("README 그림", [py, "design/examples/build-shots.py"])]))


def checks():
    looks = ["design/examples/looks/%s.html?look=panes" % p for p in ("list", "task", "status")]
    return together([("규칙 검사", ["bash", "tools/check-all.sh"]), ("화면 검사", ["node", "tools/check-responsive.cjs"]),
                     ("폭 넷 검사", ["node", "tools/visual-check.cjs", *looks, "--wide", "--out", "docs/design-evidence/after/visual"])])


def why(name, text):
    """검사 출력에서 사람이 알아들을 이유를 고른다. 모르면 끝부분을 그대로 붙인다."""
    if "15 complete rows" in text:
        return "목록 화면에 15줄이 다 들어오지 않습니다. 「단추 · 입력칸」 높이나 글자를 줄여 주세요"
    if "Page overflow" in text:
        return "옆으로 넘치는 화면이 있습니다: " + " · ".join(overflowing(text))
    if name == "폭 넷 검사":
        kinds = dict.fromkeys(re.findall(r"^        (\S+)  ", text, re.M))
        return "화면 모양이 틀어지는 곳이 생깁니다: %s. 마지막에 바꾼 값을 조금 되돌려 주세요" % " · ".join(kinds)
    if name == "규칙 검사":   # 끝줄은 늘 마지막 검사의 통과 목록이다 — 걸린 줄만 고른다
        text = "\n".join(l for l in text.splitlines() if re.search(r"FAIL(?!\s+0)|✘", l)) or text
    tail = "\n".join(text.strip().splitlines()[-12:])
    return "%s에서 걸렸습니다\n\n```\n%s\n```" % (name, tail.replace("```", "'''"))


def overflowing(text):
    m = re.search(r'"overflow": (\[.*?\n  \]),', text, re.S)
    try:
        return list(dict.fromkeys("%s(폭 %s)" % (r["page"], r["width"]) for r in json.loads(m.group(1))))[:6]
    except (AttributeError, ValueError, KeyError):
        return ["화면 이름은 검사 기록에 있습니다"]


# ------------------------------------------------------------------ 보고
def link_to(rules, changes, key):
    return rules["site"] + "#" + urlencode({"v": ",".join("%s.%s:%s" % (c["scope"], c["token"], c[key]) for c in changes)})


def load_event(path):
    with open(path, encoding="utf-8") as f:
        issue = json.load(f).get("issue") or {}
    return issue.get("body") or "", int(issue.get("number") or 0)


def run(event, out):
    os.makedirs(out, exist_ok=True)
    put = lambda name, text: open(os.path.join(out, name), "w", encoding="utf-8").write(text)
    rules, changes = json.loads(read(RULES)), []
    try:
        body, issue = load_event(event)
        changes, reason = parse(body)
        validate(changes, rules, tokens_of(read(TOKENS)))
        version, names, rows = apply(changes, reason, rules, issue)
        print("적용 v%s — %s" % (version, names), flush=True)
        broken = [r for r in regenerate() if r[1]]
        if broken:
            raise Reject(*["%s을(를) 다시 만들지 못했습니다\n\n```\n%s\n```" % (n, "\n".join(t.strip().splitlines()[-12:])) for n, _, t in broken])
        failed = [r for r in checks() if r[1]]
        if failed:
            raise Reject(*[why(n, t) for n, _, t in failed])
    except Reject as e:
        again = "\n\n고치던 값 그대로 다시 열기: [공통 값 고치기](%s)" % link_to(rules, changes, "to") if changes else ""
        put("report.md", "**저장하지 않았습니다.** 저장소는 그대로입니다.\n\n" + "\n".join("- " + r for r in e.reasons) + again + "\n")
        print("거절:", e, flush=True)
        return 1
    diff = subprocess.run(["git", "diff", "--binary", "--", *[":(glob)" + p for p in SAVED]], cwd=ROOT, capture_output=True, check=True).stdout
    with open(os.path.join(out, "change.patch"), "wb") as f:
        f.write(diff)
    put("commit.txt", "tune(design): v%s — %s ⚠ D1%s\n\n%s\n" % (version, names, " (#%d)" % issue if issue else "",
        "\n".join("%s %s: %s → %s" % (c["scope"], c["token"], c["from"], c["to"]) for c in changes)))
    put("report.md", "**저장했습니다** — v%s\n\n%s\n\n- 견본 누리집은 몇 분 뒤에 바뀝니다.\n- 이미 운영 중인 서비스 화면은 바뀌지 않습니다. 서비스마다 토큰 파일을 다시 복사하고 배포해야 합니다.\n- 되돌리려면 [고치기 전 값으로 열어](%s) 「반영」을 누릅니다.\n" % (version, table(rows), link_to(rules, changes, "from")))
    print("통과 — 저장할 변경 %d KB" % (len(diff) // 1024), flush=True)
    return 0


# ------------------------------------------------------------------ 시험
def event_of(changes, reason="견본"):
    body = "견본\n\n```json\n%s\n```\n" % json.dumps({"changes": {"%s.%s" % (c["scope"], c["token"]): c["from"] + ">" + c["to"] for c in changes}, "reason": reason}, ensure_ascii=False)
    return {"issue": {"number": 0, "title": "[공통 값] 견본", "body": body}}


def sample(rules, now):
    """지금 값이 무엇이든 통과하는 견본 — 치수 · 대민 치수 · 색을 하나씩, 되는 쪽으로 한 칸 옮긴다."""
    out = []
    for scope, token, tries in (("root", "table-font", (-1, 1)), ("root", "radius-lg", (2, -2)), ("public", "cell-pad", (2, -2)), ("root", "text-muted", (-3, 3))):
        old = now[scope][token]
        for t in tries:
            to = "#" + "".join("%02x" % (int(old[i:i + 2], 16) + t) for i in (1, 3, 5)) if old[0] == "#" else re.sub(r"^\d+", lambda m: str(int(m.group()) + t), old)
            try:
                validate(out + [{"scope": scope, "token": token, "from": old, "to": to}], rules, now)
                out.append({"scope": scope, "token": token, "from": old, "to": to})
                break
            except Reject:
                continue
    return out


def self_check():
    rules, css = json.loads(read(RULES)), read(TOKENS)
    now, ok = tokens_of(css), []
    # 거절 시험은 정해 둔 값에서 한다 — 정본 값이 바뀌어도 시험의 뜻이 그대로다
    fixed = {"root": {**now["root"], "text-xs": "12px", "text-sm": "13px", "control-font-sm": "13px", "text-base": "14px", "text-md": "16px", "text-lg": "18px", "text-xl": "20px",
                      "text-2xl": "24px", "radius": "10px", "control-h": "36px", "cell-pad": "8px 12px", "row-pad": "12px 16px", "control-font-lg": "14px", "control-font": "14px", "hairline": "#eef0f4", "text-muted": "#535860", "text-subtle": "#646971"}, "public": now["public"]}

    def expect(name, got):
        ok.append(bool(got))
        print("  %s %s" % ("✔" if got else "✘ FAIL", name))

    def refused(name, changes, word, reason=""):
        try:
            validate(parse(event_of(changes, reason)["issue"]["body"])[0], rules, fixed)
            expect(name + " — 통과해 버렸다", False)
        except Reject as e:
            expect(name, word in str(e))

    root = lambda t, to, frm=None: {"scope": "root", "token": t, "from": frm or fixed["root"][t], "to": to}
    live = lambda t, to: {"scope": "root", "token": t, "from": now["root"][t], "to": to}
    # 규칙 파일과 정본이 맞는가
    knobs = [k for g in rules["groups"] for k in g["knobs"]]
    expect("손잡이의 토큰이 정본에 있다", all(t in now["root"] for k in knobs for t in k["tokens"]))
    expect("업무 · 도민 따로인 값은 도민 블록에도 있다", all(t in now["public"] for k in knobs if k.get("public") for t in k["tokens"]))
    expect("모두 함께인 값은 도민 블록에 없다", not any(t in now["public"] for k in knobs if k.get("both") for t in k["tokens"]))
    expect("지금 값이 모두 범위 안이다", all(lim[0] - SHADE_SLACK <= num({**now["root"], **(now["public"] if side == "public" else {})}[k["tokens"][0]], k) <= lim[1] + SHADE_SLACK
                                    for k in knobs for side in ("work", "public", "both") for lim in [k.get(side)] if lim))
    expect("대비를 재는 옛 바탕색이 검사기와 같다", rules["contrast"]["on"] == cd.PAGE_BG)
    more = dict(re.findall(r"--ggc-([\w-]+):\s*(#[0-9a-f]{6});", re.search(r"^@media \(prefers-contrast: more\) \{.*?^\}", css, re.M | re.S).group()))
    expect("가장 진하게 고쳐도 「고대비」 설정의 값보다 옅다", all(k["both"][1] + num(now["root"][t], k) - num(now["root"][k["tokens"][0]], k) <= num(more[t], k) + .6 for k in knobs if k.get("kind") == "shade" for t in k["tokens"] if t in more))
    ids = {s["id"] for s in rules["screens"]}
    expect("보이는 화면 · 견본 파일이 실제로 있다", all(v in ids for k in knobs for v in k["show"].values()) and all(os.path.exists(os.path.join(ROOT, "design/examples", s["file"].split("?")[0])) for s in rules["screens"]))
    # 받지 않아야 하는 것
    refused("허용 목록 밖의 이름(주색)", [root("primary", "#123456")], "고칠 수 없는 값")
    refused("모르는 자리", [{**root("radius", "8px"), "scope": "body"}], "고칠 수 없는 값")
    refused("값에 섞인 CSS", [root("radius", "8px;} body{display:none")], "형식")
    refused("그 사이 바뀐 값", [root("radius", "8px", "11px")], "그 사이")
    refused("바뀐 것 없음", [root("radius", "10px")], "바뀐 것이 없")
    refused("범위 밖", [root("control-h", "60px")], "범위")
    refused("두 값짜리의 한쪽만 범위 밖", [root("cell-pad", "8px 40px")], "범위")
    refused("고칠 수 없는 쪽(업무 목록 줄의 양옆)", [root("row-pad", "12px 99px")], "고칠 수 없는 값")
    refused("전각 숫자", [root("radius", "１２px")], "형식")
    refused("묶음에서 하나만", [root("control-font-lg", "15px")], "함께 움직이는")
    refused("표 줄 선이 진해 배지 글자가 흐림", [root("hairline", "#d8dbe0")], "흐려")
    refused("글자 크기 순서가 뒤집힘", [root("text-sm", "15px")], "순서")
    refused("흐려서 안 읽히는 글자", [root("text-subtle", "#6a6f77")], "흐려")
    refused("새 색", [root("text-muted", "#7a2020")], "회색")
    refused("보조 글자가 더 흐림", [root("text-muted", "#646971"), root("text-subtle", "#535860")], "진해야")
    for name, body in (("빈 글", ""), ("블록 둘", "```json\n{}\n```\n```json\n{}\n```"), ("깨진 JSON", "```json\n{\n```"), ("엉뚱한 모양", '```json\n{"changes": 3}\n```'), ("화살표가 둘", '```json\n{"changes": {"root.radius": "10px>8px>9px"}}\n```')):
        try:
            parse(body); expect(name, False)
        except Reject:
            expect(name, True)
    expect("이유 글의 표시 문자를 지운다", parse(event_of([root("radius", "8px")], "a|b `c` <img> [x](http://y.z)\n줄")["issue"]["body"].replace("\n", "\r\n"))[1] == "a b c img x ( 줄" )
    # 적용
    changes = sample(rules, now)
    expect("견본 요청이 셋 이상이다", len(changes) >= 3)   # 색은 양 끝에 몰려 있으면 옮길 곳이 없다
    validate(changes, rules, now)
    done = apply_tokens(css, changes, "9.9.9", "2099-01-01")
    want = {s: dict(v) for s, v in now.items()}
    for c in changes:
        want[c["scope"]][c["token"]] = c["to"]
    expect("요청한 값만 바뀐다", tokens_of(done) == want)
    touched = [a for a, b in zip(css.splitlines(), done.splitlines()) if a != b]
    expect("다른 줄은 그대로다(값 %d · 판 1 · 대비 설명 2)" % len(changes), len(css.splitlines()) == len(done.splitlines()) and len(touched) <= len(changes) + 3)
    back = apply_tokens(done, [{**c, "from": c["to"], "to": c["from"]} for c in changes], "9.9.10", "2099-01-02")
    expect("되돌리면 처음 값이다", tokens_of(back) == now)
    expect("값 옆 주석은 마지막 변경 하나만 적는다", "v9.9.9" not in back and back.count("(v9.9.10:") == len(changes))
    md = apply_contract(read(CONTRACT), [live("text-muted", "#4b5058"), live("border", "#d0d3d8"), live("radius-lg", "14px")])
    expect("계약 문서의 값이 따라온다", all(x in md for x in ("text-muted `#4B5058`", "- border `#D0D3D8`", "`#D0D3D8`(`--ggc-border`)", "14px(`--ggc-radius-lg`)")))
    print("tune self-check: %d/%d" % (sum(ok), len(ok)))
    return 0 if all(ok) else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    ap.add_argument("cmd", nargs="?", choices=["run", "apply", "verify", "saved"])
    ap.add_argument("--event"); ap.add_argument("--out", default="tune-out")
    ap.add_argument("--sample", action="store_true"); ap.add_argument("--self-check", action="store_true")
    a = ap.parse_args()
    if a.self_check:
        return self_check()
    if a.sample:
        print(json.dumps(event_of(sample(json.loads(read(RULES)), tokens_of(read(TOKENS)))), ensure_ascii=False))
        return 0
    if a.cmd == "run":
        t = time.time(); code = run(a.event, os.path.abspath(a.out)); print("%.0f초" % (time.time() - t)); return code
    if a.cmd == "apply":
        rules = json.loads(read(RULES)); body, issue = load_event(a.event)
        try:
            changes, reason = parse(body); validate(changes, rules, tokens_of(read(TOKENS)))
        except Reject as e:
            print("\n".join(e.reasons)); return 1
        print("v%s — %s" % apply(changes, reason, rules, issue)[:2]); return 0
    if a.cmd == "saved":
        print("\n".join(SAVED)); return 0
    if a.cmd == "verify":
        rules, now, out = json.loads(read(RULES)), tokens_of(read(TOKENS)), []
        with open(a.event, encoding="utf-8") as f:
            for body in json.load(f):
                try:
                    validate(parse(body)[0], rules, now); out.append("")
                except Reject as e:
                    out.append(str(e))
        print(json.dumps(out, ensure_ascii=False)); return 0
    ap.print_help(); return 2


if __name__ == "__main__":
    sys.exit(main())
