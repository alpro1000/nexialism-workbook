#!/usr/bin/env python3
"""Check the repository or rebuild its two generated files. Standard library only.

python3 -I tools/check.py           compare CONTENTS.md and SHA256SUMS.txt with the files, check links, anchors, leftover Russian
python3 -I tools/check.py --write   rebuild CONTENTS.md and SHA256SUMS.txt, then run the same checks
"""
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from html import unescape
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
SUMS, LIST = ROOT / "SHA256SUMS.txt", ROOT / "CONTENTS.md"
RUSSIAN = {"svidetelstva/chetyre_gruppy/answers.csv"}  # raw answers, kept in the language in which they were scored
SECTIONS = [
    ("Core, worksheet and general files", r"tetrad/[^/]+"),
    ("Branches", r"tetrad/vetve/[^/]+"),
    ("The “Opponent” branch", r"tetrad/vetve/sopernik/.+"),
    ("Forms", r"tetrad/formy/.+"),
    ("Diagrams", r"tetrad/schemy/.+"),
    ("Appendices and blanks", r"tetrad/prilohy/.+"),
    ("Lean library", r"lean/.+"),
    ("Evidence: records of the tests", r"svidetelstva/(?!mars/).+"),
    ("Evidence: calculation of a flight to Mars", r"svidetelstva/mars/.+"),
    ("Repository files", r".+"),
]

TITLES = {  # files that carry no title of their own, or an unclear one
    "tetrad/schemy/shema_obshchaya.svg": "General diagram: steps A0 to D2 with worksheet questions and branches",
    "tetrad/schemy/diagram265.svg": "C2. The countermove before implementation",
    "tetrad/schemy/diagram-principy.svg": "C2. If the way to a solution is open: comparison of principles",
    "tetrad/schemy/diagram-split264.svg": "B1. Marking out the boundaries on one's own",
    "lean/Check.lean": "Comparison of every theorem with the stated claim",
    "lean/Examples.lean": "Examples of use, including a limit equal to the target",
    "lean/Nexialismus/Bounds.lean": "The two rules about upper bounds",
    "lean/lean-toolchain": "Lean version",
    "svidetelstva/b1/Mars_B1_protocol.txt": "Trial of question B1 on a flight to Mars: protocol",
    "svidetelstva/b1/Proba_B1_perehod.txt": "Trial of question B1 on a pedestrian crossing: protocol",
    "svidetelstva/chetyre_gruppy/answers.csv": "All 80 answers with scores, Russian original",
    "svidetelstva/chetyre_gruppy/answers_en.csv": "All 80 answers with scores, English translation",
    "svidetelstva/chetyre_gruppy/key.txt": "Key: criteria for every task",
    "svidetelstva/chetyre_gruppy/tasks.txt": "The ten tasks",
    "svidetelstva/d6/listy/zadanie.txt": "Assignment for the three worksheets",
    "svidetelstva/pilot_v2.6.9/scores.csv": "Scores of the pilot",
    "svidetelstva/plan_ispytaniya_s_lyudmi.md": "Plan of a trial with people",
    "svidetelstva/mars/polet/data/vstupy.json": "Inputs and assumptions, with source numbers",
    "svidetelstva/mars/polet/vystup/raschet.json": "Results of the calculation, all values",
    "LICENSE.txt": "Creative Commons Attribution-ShareAlike 4.0 International",
    "CITATION.cff": "How to cite",
}


def files():
    return sorted(p for p in ROOT.rglob("*") if p.is_file()
                  and not {".git", "__pycache__"} & set(p.relative_to(ROOT).parts))


def rel(p):
    return p.relative_to(ROOT).as_posix()


def plain(s):
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", re.sub(r"<[^>]+>", "", s))
    return " ".join(unescape(s).replace("*", "").replace("`", "").replace("|", "/").split())


def title(p):
    if rel(p) in TITLES:
        return TITLES[rel(p)]
    t = p.read_text(encoding="utf-8")
    if p.suffix == ".md":
        m = re.search(r"(?m)^# (.+)$", t)
    elif p.suffix in (".html", ".svg"):
        m = re.search(r"<title[^>]*>(.+?)</title>", t, re.S)
        m = m if m and len(plain(m[1])) > 1 else re.search(r"(?m)<text[^>]*>(.+?)</text>", t)
    elif p.suffix == ".py":
        m = re.search(r'(?m)"""(.+?)(?:"""|$)', t)
    elif p.suffix == ".json":
        note = json.loads(t).get("popis")
        return note if isinstance(note, str) else ""
    else:
        m = None
    return plain(m[1]) if m else ""


def numbers():
    """The composition of the workbook, counted from its text."""
    def read(name):
        return (ROOT / "tetrad" / name).read_text(encoding="utf-8")
    steps = re.findall(r"(?m)^\| \[?([ABCD]\d)\b", read("JADRO.md").split("## Steps")[1].split("\n### ")[0])
    questions = re.findall(r"<td>(?:<span[^>]*></span>)?(\d+a?|D2)(\*?)</td>", read("LIST.md"))
    branches = [p for p in (ROOT / "tetrad/vetve").glob("*.md") if p.name != "00_marshrut.md"]
    extra = [int(n) for n in re.findall(r"(?m)^## E(\d+)\. ", read("DOPLNKY.md"))]
    cards = re.findall(r"(?m)^\| (M\d\d) ", read("NASTROJE.md"))
    forms = list((ROOT / "tetrad/formy").glob("[1-8]_*.md"))
    return [
        (f"Steps in the core ({', '.join(steps)}), and the question about model dependence between A2 and B1", len(steps)),
        (f"Worksheet questions ({', '.join(a for a, _ in questions)})", len(questions)),
        (f"of them mandatory ({', '.join(a for a, s in questions if s)})", sum(bool(s) for _, s in questions)),
        ("Branches, opened only when needed, including the “Opponent” branch", len(branches) + 1),
        ("Forms of display", len(forms)),
        (f"Instrument cards ({cards[0]} to {cards[-1]})", len(cards)),
        (f"Additional questions (E{min(extra)} to E{max(extra)})", len(extra)),
        ("Diagrams", len(list((ROOT / "tetrad/schemy").glob("*.svg")))),
        ("Blank forms to print", len(list((ROOT / "tetrad/prilohy/blanki").glob("*.svg")))),
        ("Files in `tetrad/`, `lean/` and `svidetelstva/`", sum(rel(p).split("/")[0] in ("tetrad", "lean", "svidetelstva") for p in files())),
    ]


def contents():
    out = ["# Contents", "", "Every file of the repository with its title. This file is built by `tools/check.py --write`, not edited by hand.", ""]
    out += ["| What | How many |", "|---|---|"] + [f"| {k} | {v} |" for k, v in numbers()] + [""]
    left = [p for p in files() if p not in (SUMS, LIST)]
    for name, pattern in SECTIONS:
        here = [p for p in left if re.fullmatch(pattern, rel(p))]
        left = [p for p in left if p not in here]
        out += [f"## {name} ({len(here)})", "", "| File | Title |", "|---|---|"]
        out += [f"| [{rel(p)}]({rel(p)}) | {title(p)} |" for p in here] + [""]
    return "\n".join(out)


def sums():
    return "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {rel(p)}\n" for p in files() if p != SUMS)


def anchors(p, cache={}):
    if p not in cache:
        t = re.sub(r"(?ms)^```.*?^```", "", p.read_text(encoding="utf-8"))
        ids = set(re.findall(r'(?:id|name)="([^"]+)"', t))
        for h in re.findall(r"(?m)^#+ (.+)$", t) if p.suffix == ".md" else []:
            slug = re.sub(r"[^\w\- ]", "", plain(h).lower()).replace(" ", "-")
            k = 0
            while (slug if not k else f"{slug}-{k}") in ids:
                k += 1
            ids.add(slug if not k else f"{slug}-{k}")
        cache[p] = ids
    return cache[p]


def problems():
    bad, links = [], 0
    for p in files():
        t = p.read_text(encoding="utf-8")
        if rel(p) not in RUSSIAN and re.search("[\u0400-\u04ff]", t):
            bad.append(f"{rel(p)}: Cyrillic text")
        if p.suffix == ".svg":
            ET.fromstring(t)
        if p.suffix == ".json":
            json.loads(t)
        if p.suffix not in (".md", ".html"):
            continue
        body = re.sub(r"(?ms)^```.*?^```|<script.*?</script>|`[^`\n]*`(?!\])", "", t)
        found = re.findall(r'(?:href|src)="([^"]+)"', body)
        found += re.findall(r"\]\(<?([^)\s>]+)>?\)", body) if p.suffix == ".md" else []
        for link in found:
            if re.match(r"[a-z][a-z+.-]*:", link):
                continue
            links += 1
            path, _, anchor = unquote(unescape(link)).partition("#")
            target = (p.parent / path).resolve() if path else p
            if not target.exists() or ROOT not in [target, *target.parents]:
                bad.append(f"{rel(p)}: no file for {link}")
            elif anchor and target.is_file() and anchor not in anchors(target):
                bad.append(f"{rel(p)}: no anchor for {link}")
    return bad, links


if __name__ == "__main__":
    if "--write" in sys.argv[1:]:
        LIST.write_text(contents(), encoding="utf-8")
        SUMS.write_text(sums(), encoding="utf-8")
    bad, links = problems()
    for p, now in ((LIST, contents()), (SUMS, sums())):
        if not p.exists() or p.read_text(encoding="utf-8") != now:
            bad.append(f"{rel(p)}: out of date, run python3 -I tools/check.py --write")
    print("\n".join(bad) or f"Check passed: {len(files())} files, {links} internal links")
    sys.exit(bool(bad))
