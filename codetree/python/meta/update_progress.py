#!/usr/bin/env python3
"""Trail 체크리스트의 [x] 개수로 체크리스트·루트 README의 Python 진행률을 갱신한다."""
import json
import re
from pathlib import Path

base = Path(__file__).resolve().parent
repo = base.parents[2]  # coding_test/
readme_path = repo / "README.md"

TRAILS = [
    {
        "key": "trail1",
        "curriculum": base.parents[1] / "java/meta/trail1_curriculum.json",
        "checklist": base / "Python_Trail1_체크리스트.md",
        "link": "codetree/python/meta/Python_Trail1_체크리스트.md",
    },
    {
        "key": "trail2",
        "curriculum": base / "trail2_curriculum.json",
        "checklist": base / "Python_Trail2_체크리스트.md",
        "link": "codetree/python/meta/Python_Trail2_체크리스트.md",
    },
]


def bar(pct, width):
    filled = round(pct / (100 / width)) if width else 0
    filled = max(0, min(width, filled))
    return "█" * filled + "░" * (width - filled)


def note_for(stats, done, total):
    if total and done >= total:
        return "전체 완료"
    active = [s for s in stats if s[3] > 0 and s[2] > 0]
    if not active:
        return "시작 전"
    partial = [s for s in stats if s[3] > 0 and 0 < s[2] < s[3]]
    pending = [s for s in stats if s[3] > 0 and s[2] == 0]
    frontier = partial[0][0] if partial else (pending[0][0] if pending else None)
    before = [s for s in stats if frontier and s[3] > 0 and s[0] < frontier]
    sequential = frontier is not None and all(s[2] == s[3] for s in before) and len(partial) <= 1
    if sequential and before and partial:
        last = before[-1][0]
        done_label = f"Ch{last}" if last == 1 else f"Ch1~Ch{last}"
        return f"{done_label} 완료 · Ch{partial[0][0]} 진행"
    if sequential and before and pending:
        last = before[-1][0]
        done_label = f"Ch{last}" if last == 1 else f"Ch1~Ch{last}"
        return f"{done_label} 완료 · Ch{pending[0][0]} 진행"
    if len(active) == 1:
        return f"Ch{active[0][0]} 진행"
    return " · ".join(f"Ch{s[0]}" for s in active) + " 진행"


def refresh_checklist(checklist_path, data):
    text = checklist_path.read_text(encoding="utf-8")
    done = len(re.findall(r"^- \[x\] \[", text, re.M))
    total = sum(len(ls.get("cards") or []) for ch in data for ls in ch["lessons"])
    pct = round(done / total * 100) if total else 0
    overall = bar(pct, 20)

    ch_stats = []
    for ch in data:
        ch_total = sum(len(ls.get("cards") or []) for ls in ch["lessons"])
        if ch_total == 0:
            ch_stats.append((ch["order"], ch["name"], 0, 0, 0, "··········"))
            continue
        pat = rf"## Ch{ch['order']}\. .*?(?=## Ch|\Z)"
        m = re.search(pat, text, re.S)
        sec = m.group(0) if m else ""
        ch_done = len(re.findall(r"^- \[x\] \[", sec, re.M))
        p = round(ch_done / ch_total * 100)
        ch_stats.append((ch["order"], ch["name"], ch_done, ch_total, p, bar(p, 10)))

    label = note_for(ch_stats, done, total)
    block = [
        "## 진행률",
        "",
        f"**전체** `{overall}` **{done}/{total}** ({pct}%)",
        "",
        f'<progress value="{done}" max="{total}"></progress>',
        "",
        "| Chapter | 진행 | 바 |",
        "|---|---:|:---|",
    ]
    for order, name, d, t, p, b in ch_stats:
        if t == 0:
            block.append(f"| Ch{order}. {name} | — | `{b}` 문제명 미확보 |")
        else:
            block.append(f"| Ch{order}. {name} | {d}/{t} ({p}%) | `{b}` |")
    block += [
        "",
        "> 체크박스를 `[x]`로 바꾼 뒤 이 스크립트를 다시 실행하면 진행률이 갱신됩니다.",
        "",
    ]

    if "## 진행률" not in text:
        raise SystemExit(f"{checklist_path.name}: 진행률 섹션이 없습니다.")
    text, n = re.subn(
        r"## 진행률\n.*?(?=\n## Ch1\.|\n- \[ \] Trail |\n## )",
        "\n".join(block),
        text,
        count=1,
        flags=re.S,
    )
    if not n:
        raise SystemExit(f"{checklist_path.name}: 진행률 패턴을 찾지 못했습니다.")
    checklist_path.write_text(text, encoding="utf-8")
    print(f"{checklist_path.name}: {done}/{total} ({pct}%) · {label}")
    return {
        "done": done,
        "total": total,
        "pct": pct,
        "bar": overall,
        "note": label,
    }


def main():
    stats = {}
    for trail in TRAILS:
        data = json.loads(trail["curriculum"].read_text(encoding="utf-8"))
        stats[trail["key"]] = refresh_checklist(trail["checklist"], data)
        stats[trail["key"]]["link"] = trail["link"]

    if not readme_path.exists():
        print(f"readme: 파일 없음 ({readme_path})")
        return

    t1, t2 = stats["trail1"], stats["trail2"]
    readme = readme_path.read_text(encoding="utf-8")
    section = (
        f"**Trail 1** `{t1['bar']}` **{t1['done']}/{t1['total']}** ({t1['pct']}%)  \n"
        f"[체크리스트]({t1['link']}) 기준 · {t1['note']}\n"
        f"\n"
        f"<progress value=\"{t1['done']}\" max=\"{t1['total']}\"></progress>\n"
        f"\n"
        f"**Trail 2** `{t2['bar']}` **{t2['done']}/{t2['total']}** ({t2['pct']}%)  \n"
        f"[체크리스트]({t2['link']}) 기준 · {t2['note']}\n"
        f"\n"
        f"<progress value=\"{t2['done']}\" max=\"{t2['total']}\"></progress>"
    )
    readme, n1 = re.subn(
        r"\*\*Trail 1\*\* `[^`]+` \*\*\d+/\d+\*\* \(\d+%\)  \n"
        r"\[체크리스트\]\(codetree/python/meta/Python_Trail1_체크리스트\.md\) 기준 · [^\n]+\n"
        r"\n"
        r"<progress value=\"\d+\" max=\"\d+\"></progress>\n"
        r"\n"
        r"\*\*Trail 2\*\* `[^`]+` \*\*\d+/\d+\*\* \(\d+%\)  \n"
        r"\[체크리스트\]\(codetree/python/meta/Python_Trail2_체크리스트\.md\) 기준 · [^\n]+\n"
        r"\n"
        r"<progress value=\"\d+\" max=\"\d+\"></progress>",
        section,
        readme,
        count=1,
    )
    readme, n2 = re.subn(
        r"\| Python Trail 1 \| \d+/\d+ \(\d+%\) \| [^|]+\|",
        f"| Python Trail 1 | {t1['done']}/{t1['total']} ({t1['pct']}%) | {t1['note']} |",
        readme,
        count=1,
    )
    readme, n3 = re.subn(
        r"\| Python Trail 2 \| \d+/\d+ \(\d+%\) \| [^|]+\|",
        f"| Python Trail 2 | {t2['done']}/{t2['total']} ({t2['pct']}%) | {t2['note']} |",
        readme,
        count=1,
    )
    if n1 or n2 or n3:
        readme_path.write_text(readme, encoding="utf-8")
        print(f"readme: Python Trail1 {t1['done']}/{t1['total']} · Trail2 {t2['done']}/{t2['total']} · section={n1} table={n2},{n3}")
    else:
        print("readme: Python 진행률 패턴을 찾지 못함 (수동 확인 필요)")


if __name__ == "__main__":
    main()
