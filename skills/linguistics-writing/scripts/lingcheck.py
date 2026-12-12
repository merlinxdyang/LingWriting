#!/usr/bin/env python3
"""Read-only checks for numbered linguistic examples and revision drift. Python 3.9+."""

import argparse
import collections
import json
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


# Recognise a narrow, documented convention. Never infer acceptability from a mark.
IDENT = r"[1-9][0-9]{0,2}[a-z]?"
NUMBER = rf"[（(](?P<id>{IDENT})[)）]"
ENTRY = re.compile(
    rf"^\s*(?:(?:[Ee]xample|例句?)\s*)?{NUMBER}"
    r"(?:\s*(?P<sub>[a-z])[.)、）]\s*)?(?P<body>.*)$"
)
SUB = re.compile(r"^\s*([a-z])[.)、）]\s+(.+)$")
REFERENCE = re.compile(rf"[（(]({IDENT})(?:\s*[-–—]\s*({IDENT}|[a-z]))?[)）]")
PROSE_START = re.compile(
    r"^(?:(?:and|or|is|are|shows?|illustrates?|demonstrates?|contrasts?|"
    r"contains?|provides?|suggests?|above|below|through|in)\b|"
    r"[–—,，、]|(?:中|和|与|到|表明|说明|显示|可以|所示|的))"
)
LABEL = re.compile(r"\\label\s*\{([^{}]+)\}")
REF = re.compile(r"\\(?:ref|eqref|autoref|[cC]ref|pageref|exref|subref|vref)\*?\s*\{([^{}]+)\}")
TEX_DATA = re.compile(r"^\s*\\(?:ex|ea|exi|exa|exg|a|b|z|gll+|gla|glb|glc|glt|glft|begingl|endgl|pex|xe)(?![A-Za-z])")
HEADING = re.compile(r"^\s*(?:#{1,6}\s+|\\(?:chapter|(?:sub)*section)\*?\{|第[一二三四五六七八九十\d]+[章节])")
PHRASE = re.compile(
    r"\b(?:unfortunately|regrettably|admittedly|(?:we|this (?:study|paper)) "
    r"(?:(?:can|could) only|merely)|it (?:should be noted|is worth noting) that)\b"
    r"|遗憾的是|令人遗憾|受(?:条件|篇幅|能力)所限|(?:本文|我们)(?:只能|仅仅|无意)|抛砖引玉", re.I
)
QUERY = re.compile(r"\[(?:citation needed|verify|source needed|待核(?:实)?|待补(?:引文|文献)?)\]|\b(?:TBD|TODO)\b", re.I)
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
NUMERIC = re.compile(r"(?<![A-Za-z0-9_])(?:[+−-])?(?:(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.[0-9]+)?|\.[0-9]+)(?:[eE][-+]?[0-9]+)?(?:[%％])?(?![A-Za-z0-9_])")
MAX_SIZE = 32 * 1024 * 1024


def word_text(node):
    """Read stored, visible Word text in order, including table cells."""
    if node.tag in (W + "del", W + "moveFrom", W + "txbxContent"):
        return ""
    if node.tag == W + "t":
        return node.text or ""
    if node.tag in (W + "br", W + "cr"):
        return "\n"
    if node.tag == W + "tab":
        return "\t"
    return "".join(word_text(child) for child in node)


def word_lines(path):
    with zipfile.ZipFile(path) as doc:
        for part in ("document", "footnotes", "endnotes"):
            name = f"word/{part}.xml"
            if part != "document" and name not in doc.namelist():
                continue
            if doc.getinfo(name).file_size > MAX_SIZE:
                raise ValueError(f"{name} exceeds 32 MiB")
            data = doc.read(name)
            if b"<!DOCTYPE" in data or b"<!ENTITY" in data:
                raise ValueError("Unexpected XML declarations")
            root = ET.fromstring(data)
            for n, para in enumerate(root.iter(W + "p"), 1):
                for k, line in enumerate(word_text(para).split("\n"), 1):
                    yield f"{part}:p{n}" + (f".{k}" if k > 1 else ""), line


def uncomment(line):
    """Stop at the first unescaped TeX comment character."""
    for m in re.finditer(r"(\\*)%", line):
        if len(m[1]) % 2 == 0:
            return line[:m.end() - 1]
    return line


def load(path):
    ext = path.suffix.lower()
    notes = ["Literal example numbers 1–999 with optional lowercase suffix. "
             "Check line-initial prose, ranges, quotations, sublabels and implicit numbering by hand."]
    if ext == ".docx":
        notes.append("Word XML paragraphs in body, tables and notes. No rendering, field evaluation, "
                     "automatic list labels, font information or reliable tracked-change view.")
        lines = list(word_lines(path))
    elif ext in {".md", ".txt", ".tex", ".markdown"}:
        if path.stat().st_size > MAX_SIZE:
            raise ValueError("Input exceeds 32 MiB")
        raw = path.read_text(encoding="utf-8-sig").splitlines()
        if ext == ".tex":
            notes.append("Single TeX source. No compilation, macro expansion, bibliography or included "
                         "files. Check external labels, verbatim blocks and multiline commands manually.")
            raw = [uncomment(line) for line in raw]
        lines = [(f"L{i}", line) for i, line in enumerate(raw, 1)]
    else:
        raise ValueError("Use a UTF-8 .md, .txt, .markdown, .tex or a .docx file")
    return lines, notes


def base(label):
    return label.rstrip("abcdefghijklmnopqrstuvwxyz")


def scan(path, terms=(), keeps=(), numbers=False):
    lines, notes = load(path)
    is_tex = path.suffix.lower() == ".tex"
    definitions = {"example": {}, "label": {}}
    references = {"example": [], "label": []}
    data = []
    findings = []
    headings = []
    active = None
    last_part = None
    numeric = collections.defaultdict(list)

    def flag(kind, loc, detail):
        findings.append({"kind": kind, "at": loc, "detail": detail})

    def register(kind, key, loc):
        if key in definitions[kind]:
            first = definitions[kind][key]
            flag(f"duplicate-{kind}", loc, f"{key} also at {first}")
        else:
            definitions[kind][key] = loc

    for loc, line in lines:
        part = loc.split(":")[0] if ":" in loc else ""
        if not line.strip() or part != last_part:
            active = None
        last_part = part
        if HEADING.match(line):
            headings.append({"at": loc, "text": line.strip()[:120]})
            active = None
        if numbers:
            for tok in NUMERIC.finditer(line):
                numeric[tok[0]].append(loc)
        for mark in QUERY.finditer(line):
            flag("editorial-query", loc, mark[0])
        if is_tex:
            for item in LABEL.finditer(line):
                register("label", item[1].strip(), loc)
            for item in REF.finditer(line):
                for key in item[1].split(","):
                    references["label"].append((key.strip(), loc))
        match = ENTRY.match(line)
        sub = SUB.match(line) if active else None
        if match and (match["sub"] or not PROSE_START.match(match["body"].strip())):
            key = match["id"]
            active = base(key)
            if match["sub"]:
                key = active + match["sub"]
        elif sub:
            key = active + sub[1]
        elif is_tex and TEX_DATA.match(line):
            key = None
        else:
            for item in REFERENCE.finditer(line):
                references["example"].append((item[1], loc))
                if item[2]:
                    end = item[2]
                    references["example"].append((base(item[1]) + end if end.isalpha() else end, loc))
            for hit in PHRASE.finditer(line):
                flag("review-wording", loc, hit[0])
            if line and not line[0].isspace():
                active = None
            continue
        if key:
            register("example", key, loc)
        data.append({"id": key, "at": loc, "text": line})

    for kind, targets in references.items():
        known = set(definitions[kind])
        if kind == "example":
            known |= {base(k) for k in known}
        for key, loc in targets:
            if key not in known:
                flag(f"unresolved-{kind}", loc, key)

    def occurrences(term, fold):
        pat = re.compile(re.escape(term), re.I if fold else 0)
        hits = [(loc, n) for loc, line in lines if (n := len(pat.findall(line)))]
        return {"count": sum(n for _, n in hits), "at": [loc for loc, _ in hits]}

    return {
        "file": str(path), "coverage": notes, "lines": len(lines), "headings": headings,
        "data_lines": len(data), "definitions": definitions, "numbers": dict(numeric),
        "terms": {term: occurrences(term, True) for term in terms},
        "keep": {s: occurrences(s, False) for s in keeps}, "findings": findings,
    }, data


def audit(path, before=None, terms=(), keeps=(), numbers=False):
    report, current = scan(path, terms, keeps, numbers)
    findings = report["findings"]

    def flag(kind, loc, detail):
        findings.append({"kind": kind, "at": loc, "detail": detail})

    if before:
        old, previous = scan(before, terms, keeps, numbers)
        report["baseline"] = {k: old[k] for k in ("file", "coverage", "data_lines", "keep", "terms", "numbers")}
        for token in sorted(old["numbers"].keys() | report["numbers"].keys()):
            a, b = (d["numbers"].get(token, []) for d in (old, report))
            if len(a) != len(b):
                where = "before " + ", ".join(a[:5]) if a else "after " + ", ".join(b[:5])
                flag("number-count", where, f"{token} ({len(a)} -> {len(b)})")
        # Use a multiset to preserve repeated examples and ignore unrelated paragraph shifts.
        for rows, other, name in ((previous, current, "before"), (current, previous, "after")):
            available = collections.Counter(r["text"] for r in other)
            for row in rows:
                if available[row["text"]]:
                    available[row["text"]] -= 1
                else:
                    flag("data-line-" + name, row["at"], row["id"] or "TeX")
        if len(previous) == len(current) and [x["text"] for x in previous] != [x["text"] for x in current]:
            if collections.Counter(x["text"] for x in previous) == collections.Counter(x["text"] for x in current):
                flag("data-order", "document", "Recognised example lines changed order")
    for token, item in report["keep"].items():
        orig = old["keep"][token]["count"] if before else None
        if before and orig != item["count"]:
            flag("literal-count", "document", f"{token!r} {orig} -> {item['count']}")
        if before and not orig:
            flag("literal-absent", "before", repr(token))
        if not item["count"] and (not before or not orig):
            flag("literal-absent", "after", repr(token))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--before", type=Path, help="Earlier version to compare with the file")
    parser.add_argument("--term", action="append", default=[], help="Locate a case-insensitive literal")
    parser.add_argument("--keep", action="append", default=[], help="Check an exact, case-sensitive string")
    parser.add_argument("--numbers", action="store_true", help="Index numeric strings, including years and labels")
    parser.add_argument("--json", action="store_true", help="Emit the complete JSON report")
    parser.add_argument("--strict", action="store_true", help="Return 1 when candidates are found")
    args = parser.parse_args(argv)
    if any(not value.strip() for value in args.term + args.keep):
        parser.error("Search strings must contain text")
    try:
        report = audit(args.file, args.before, args.term, args.keep, args.numbers)
    except (OSError, ValueError, KeyError, ET.ParseError, zipfile.BadZipFile, RuntimeError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"{report['file']} | {report['lines']} lines | {report['data_lines']} candidate data lines")
        for item in report["headings"]:
            print(item["at"], item["text"])
        for group in ("terms", "keep"):
            for token, info in report[group].items():
                print(group, repr(token), info["count"], ", ".join(info["at"]))
        if args.numbers and not args.before:
            for token, locations in report["numbers"].items():
                print("number", token, ", ".join(locations))
        for item in report["findings"]:
            print(item["kind"], item["at"], item["detail"], sep="\t")
        print(len(report["findings"]), "candidates for human review")
        for note in report["coverage"]:
            print("Coverage:", note)
    return int(args.strict and bool(report["findings"]))


if __name__ == "__main__":
    sys.exit(main())
