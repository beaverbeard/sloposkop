"""Recount the two research waves and check the public descriptions offline."""
import csv
import hashlib
import json
from pathlib import Path
import re
import sys
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".claude/skills/sloposkop"
REFS = SKILL / "references"
REVIEW = ROOT / "research/review.json"
ART = ROOT / "assets/brand"


def require(condition, message):
    if not condition:
        raise SystemExit("Research check failed: " + message)


def records(name):
    rows = [json.loads(line) for line in (REFS / (name + ".jsonl")).read_text().splitlines()]
    require(len(rows) == len({row["id"] for row in rows}), name + " IDs")
    return rows


def count():
    with (ROOT / "research/sources.csv").open() as f:
        entries = list(csv.DictReader(f))
    freq = Counter(row["work"] for row in entries)
    cards, notes, mechanisms = map(records, ["cards", "observations", "mechanisms"])
    groups = Counter(row["group"] for row in entries)
    sources = {row["source"] for row in notes if row["addendum"] == "no"}
    require(all(row["source"] in sources for row in notes), "orphan addendum")
    require(not {row["url"] for row in notes} & {row["url"] for row in entries},
            "review overlapping source URLs before counting both waves")
    rules = {code for card in cards for code in card["rules"]}
    require(all(set(row["rules"]) <= rules for row in notes), "unknown rule")
    archive = json.loads((ROOT / "docs/examples/cases.json").read_text())
    extra = json.loads((ROOT / "examples/cases.json").read_text())
    ids = [row["id"] for row in extra]
    require(ids == [str(i) for i in range(len(archive)+1, len(archive)+len(extra)+1)], "example sequence")
    for row in extra:
        require(set(row["rules"]) <= rules, row["id"])
        for lang in ("ru", "en"):
            for suffix in (".png", "-note.png", ".html"):
                f = ROOT / "examples" / lang / (row["id"] + suffix)
                require(f.is_file() and f.stat().st_size > 0, f"missing {f.name}")
    version = re.search(r"^Версия (\S+)", (SKILL / "SKILL.md").read_text(), re.M).group(1)
    return dict(version=version, total=len(freq)+len(sources), first=len(freq), entries=len(entries),
                repeated=sum(n>1 for n in freq.values()), repeats=len(entries)-len(freq),
                topics=len(groups), smallest=min(groups.values()), biggest=max(groups.values()),
                second=len(sources), cards=len(cards), observations=len(notes),
                addenda=sum(row["addendum"] == "yes" for row in notes), mechanisms=len(mechanisms),
                rules=len(rules), examples=len(archive)+len(extra), annotated=len(extra))


def sections(text):
    text = text.replace("\u00a0", " ").replace("\u202f", " ")
    intro = text.split("\n## ", 1)[0]
    sections = text.split("\n## ")
    block = next((s for s in sections if s.startswith(("Сколько работы", "Research"))), "")
    require(block, "missing research section")
    return intro, block


def numeric_signature(text):
    return re.findall(r"\d+(?:[ ,]\d{3})*", " ".join(sections(text)))


def snapshot():
    paths = [ROOT / "research/sources.csv", ROOT / "research/README.md",
             *sorted(REFS.glob("*.jsonl")), *sorted(ART.glob("numbers-*.svg"))]
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}


def verify():
    reviewed = json.loads(REVIEW.read_text())
    actual = count()
    require(reviewed["counts"] == actual, "review the new version and counters in research/review.json")
    require(reviewed["audit"]["candidates"] - reviewed["audit"]["excluded"] == actual["second"], "screening count")
    for path, digest in snapshot().items():
        require(reviewed["sha256"].get(path) == digest,
                f"{path} changed. Review sources, numbers and translations.")
    for lang, file in (("ru", "README.md"), ("en", "README.en.md")):
        text = (ROOT / file).read_text()
        intro, block = sections(text)
        require("**" + actual["version"] + "**" in intro, f"{file}: version")
        require(numeric_signature(text) == reviewed["numbers"][lang],
                f"{file}: research figures changed, review before packaging")
        fmt = lambda n: format(n, ",").replace(",", " " if lang == "ru" else ",")
        for key in ("total", "first", "second", "examples"):
            require(fmt(actual[key]) in intro, f"{file} intro: {key}")
        for key, value in {**actual, **reviewed["audit"]}.items():
            if key != "version":
                require(fmt(value) in block, f"{file} research section: {key}")
        numbers = " / ".join(fmt(actual[k]) for k in ("total","observations","rules","examples"))
        for mode in ("light", "dark"):
            asset = ART / f"numbers-{lang}-{mode}.svg"
            require(numbers + "</title>" in asset.read_text(), asset.name + " counts")
            require(str(asset.relative_to(ROOT)) in text and str(asset.relative_to(ROOT)) in reviewed["sha256"],
                    f"{file}: {asset.name}")
    print(f"Sloposkop {actual['version']}: {actual['first']} + {actual['second']} = {actual['total']} sources. RU + EN OK")


if __name__ == "__main__":
    if sys.argv[1:] == ["--snapshot"]:
        print(json.dumps(dict(counts=count(), sha256=snapshot(),
                              numbers={lang: numeric_signature((ROOT / file).read_text())
                                       for lang, file in (("ru", "README.md"), ("en", "README.en.md"))}),
                         indent=2))
    elif sys.argv[1:] == ["--counts"]:
        print(json.dumps(count(), indent=2))
    else:
        verify()
