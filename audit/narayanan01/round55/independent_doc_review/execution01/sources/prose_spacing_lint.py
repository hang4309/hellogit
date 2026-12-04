#!/usr/bin/env python3
"""Conservative prose-spacing detection with an explicit review boundary.

All tracked/new Markdown is inventoried. Numeric suffix candidates are generic;
single-letter variable suffixes require a reviewed prose stem. Recognized
identifiers are reported separately, not rewritten. The issue-28 gate is exact
and has one hash-bound frozen exception. This does NOT certify the absence of
all possible typography defects in the repository.
"""
from pathlib import Path
import argparse
from collections import Counter
import hashlib
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent

# A word has >=3 letters, with a possible initial capital. The separately
# reviewed two-letter "If" is needed for an actual issue-28 occurrence.
NUMERIC = re.compile(r"(?<![A-Za-z0-9_\\])(?P<stem>[a-z]{3,}|[A-Z][a-z]{2,}|If|if)(?P<suffix>[0-9]+[A-Za-z0-9_]*)")
VARIABLE_STEMS = ("length", "size", "index", "most", "least", "coefficient", "weight", "degree", "root", "vertex", "even")
VARIABLE = re.compile(r"(?<![A-Za-z0-9_\\])(?P<stem>" + "|".join(VARIABLE_STEMS) + r")(?P<suffix>[A-Zzcmjwrqnhke])(?=$|[^A-Za-z0-9_])")
PROSE_STEMS = frozenset((
    "minus while possibilities conflicting roots triple endpoint deleting use edge vertex borrows retains neighbor between block misses "
    "root actual if most both pair not borrowing replaces whether even coefficient coarse unintended the length size index correct versus "
    "baseline residual loss capacity load deficit weight degree lengths exactly has have contains adds uses about remain entries "
    "exit and with from through exceeds including channel identity bound complete below duration took borrowing positions "
    "respectively adding exits calculates closure closures sends keeping releasing releases neighbors singleton section"
).split())
IDENTIFIER_RULES = [
    (re.compile(r"(?:round|narayanan|Narayanan)[0-9]+[A-Za-z0-9_]*$"), "round/module identifier"),
    (re.compile(r"(?:attempt|execution|case)[0-9]+(?:_[A-Za-z0-9_]+)?$"), "attempt/case identifier"),
    (re.compile(r"(?:sha(?:1|256)(?:sum)?|python[0-9]+|[Ll]ean[0-9]+|utf8)$"), "tool/encoding identifier"),
    (re.compile(r"(?:hang4309|raghavs1729|lefttosolve2)$"), "known account identifier"),
    (re.compile(r"(?:alpha|beta|gamma|delta|rho|eta|theta|ell)[0-9]+$"), "conventional indexed scalar"),
    (re.compile(r"Fin[0-9]+$"), "finite type notation"),
    (re.compile(r"[a-f0-9]{40}$|[a-f0-9]{64}$"), "full hexadecimal object/digest"),
]
LEXEME = re.compile(r"[^\s`<>\[\]{}()|,;\"']+")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def classify(line, match, fenced=False):
    token = match.group()
    for rule, reason in IDENTIFIER_RULES:
        if rule.fullmatch(token):
            return "recognized-identifier", reason
    # A URL/file path is an identifier context. Do not suppress whole lines:
    # another glued prose word next to that path must remain visible.
    for word in LEXEME.finditer(line):
        if word.start() <= match.start() < word.end():
            lex = word.group().rstrip(".:")
            if "/" in lex and (lex.startswith(("http:", "https:", "/", "./", "../")) or re.search(r"\.(?:md|py|json|txt|lean|yml|log|sha256)(?:[?#].*)?$", lex)):
                return "identifier-context", "URL or path token"
            if re.fullmatch(r"[A-Za-z0-9_.-]+\.(?:md|py|json|txt|lean|yml|log)", lex):
                return "identifier-context", "filename token"
            break
    if fenced:
        return "code-context-candidate", "literal code context requires review; not a prose error verdict"
    if match.group("stem").lower() in PROSE_STEMS:
        return "prose-candidate", "reviewed prose stem adjacent to a number/variable"
    return "unclassified-candidate", "generic numeric suffix needs contextual review"


def scan_text(text, path="<string>"):
    found = []
    fence = None
    for n, line in enumerate(text.splitlines(), 1):
        stripped = line.lstrip()
        marker = re.match(r"(`{3,}|~{3,})", stripped)
        if marker:
            char = marker.group()[0]
            fence = None if fence == char else char
            continue
        seen = set()
        inline = [(m.start(), m.end()) for m in re.finditer(r"(`+).*?\1", line)]
        for rule_name, pattern in (("word-number", NUMERIC), ("word-variable", VARIABLE)):
            for m in pattern.finditer(line):
                if (m.start(), m.end()) in seen:
                    continue
                seen.add((m.start(), m.end()))
                code_context = fence is not None or any(a <= m.start() < b for a,b in inline)
                status, reason = classify(line, m, code_context)
                found.append({"path": path, "line": n, "column": m.start()+1,
                              "token": m.group(), "rule": rule_name,
                              "classification": status, "reason": reason})
    return found


def markdown_files():
    data = subprocess.check_output(["git", "ls-files", "--cached", "--others", "--exclude-standard", "--", "*.md"], cwd=ROOT, text=True)
    return sorted(set(data.splitlines()))


def inventory():
    paths = markdown_files()
    hits = []
    hashes = {}
    for path in paths:
        data = (ROOT/path).read_bytes()
        hashes[path] = sha(data)
        hits.extend(scan_text(data.decode(), path))
    return {"scope": "all tracked and nonignored untracked Markdown; no automatic edits",
            "scanned_files": len(paths), "file_sha256": hashes,
            "classification_counts": dict(Counter(r["classification"] for r in hits)),
            "candidate_count": len(hits), "candidates": hits,
            "claims_no_other_defects": False}


def frozen_exception_valid(raw, entry):
    lines = raw.decode().splitlines()
    n = entry["baseline_line"]
    if not (1 <= n <= len(lines)):
        return False
    line = lines[n-1]
    col = entry["baseline_column"]-1
    return (sha(raw) == entry["file_before_sha256"] and
            sha(line.encode()) == entry["before_line_sha256"] and
            line[col:].startswith(entry["before_token"]) and
            entry["read_as_line"] != line)


def check_prose_files(paths):
    """Optional release gate for explicitly selected CURRENT prose files.

    Only recognized prose joins fail automatically; generic candidates remain
    visible for review. The three frozen report occurrences are exempted only
    after the exact file/line/column/token checks below all succeed.
    """
    manifest = json.loads((HERE/"issue28_exact_before_after.json").read_text())
    exceptions = [x for x in manifest["occurrences"] if x["disposition"] == "frozen-erratum"]
    hits, used, broken = [], [], []
    hashes = {}
    for path in paths:
        if not isinstance(path, str) or Path(path).is_absolute() or ".." in Path(path).parts:
            raise ValueError("Expected a repository-relative prose file")
        raw = (ROOT/path).read_bytes()
        hashes[path] = sha(raw)
        lines = raw.decode().splitlines()
        valid_exceptions = {}
        for x in [e for e in exceptions if e["path"] == path]:
            valid_exceptions[x["id"]] = frozen_exception_valid(raw, x)
            if not valid_exceptions[x["id"]]:
                broken.append({"id":x["id"],"reason":"frozen exception content/position changed or removed"})
        for hit in scan_text(raw.decode(), path):
            matches = [x for x in exceptions if (path,hit["line"],hit["column"]) == (x["path"],x["baseline_line"],x["baseline_column"])]
            if matches:
                x = matches[0]
                if valid_exceptions[x["id"]] and x["before_token"].startswith(hit["token"]):
                    used.append({"id":x["id"], "read_as":x["read_as"], "path":path})
                    continue
            hits.append(hit)
    return {"scope":"only the explicitly selected prose files; generic candidates remain for review",
            "file_sha256":hashes, "unresolved_prose":[x for x in hits if x["classification"] == "prose-candidate"],
            "review_candidates":[x for x in hits if x["classification"] in ("unclassified-candidate","code-context-candidate")],
            "bound_frozen_exceptions_used":used,"broken_frozen_exceptions":broken,
            "recognized_identifier_count":sum(x["classification"] in ("recognized-identifier","identifier-context") for x in hits)}


def exact_gate():
    data = json.loads((HERE/"issue28_exact_before_after.json").read_text())
    unresolved, stale, covered = [], [], []
    baseline_files = {"research/NARAYANAN_01_ROUND49.md":"round49.txt",
                      "research/NARAYANAN_01_ROUND50.md":"round50.txt",
                      "audit/narayanan01/round48/lean_implementation/IMPLEMENTER_REPORT.md":"round48_report.txt"}
    before_hits = []
    current_hits = []
    for row in data["files"]:
        path = row["path"]
        before = (HERE/"baseline_sources"/baseline_files[path]).read_bytes()
        current = (ROOT/path).read_bytes()
        if sha(before) != row["before_sha256"]:
            unresolved.append({"path":path, "reason":"baseline snapshot hash mismatch"})
        if sha(current) != row["current_sha256"]:
            unresolved.append({"path":path, "reason":"current scoped file hash mismatch"})
        if not row["byte_preserved"] and before.replace(b" ", b"") != current.replace(b" ", b""):
            unresolved.append({"path":path, "reason":"non-space content changed"})
        before_hits.extend(scan_text(before.decode(), path))
        current_hits.extend(scan_text(current.decode(), path))
    for row in data["occurrences"]:
        hit = [x for x in before_hits if (x["path"],x["line"],x["column"]) == (row["path"],row["baseline_line"],row["baseline_column"])]
        if len(hit) != 1 or not row["before_token"].startswith(hit[0]["token"]):
            unresolved.append({"id":row["id"], "reason":"detector missed baseline occurrence"})
        covered.append({"id":row["id"],"listed_in_issue":row["listed_in_issue"],"detected":len(hit)==1,
                        "baseline_hit":hit, "disposition":row["disposition"]})
        lines = (ROOT/row["path"]).read_text().splitlines()
        now = lines[row["baseline_line"]-1]
        if now != row["current_line"]:
            unresolved.append({"id":row["id"], "reason":"current occurrence line changed"})
        if row["disposition"] == "frozen-erratum":
            if now.count(row["before_token"]) != 1 or sha(now.encode()) != row["before_line_sha256"]:
                stale.append(row["id"])
            if row["read_as_line"] == now:
                unresolved.append({"id":row["id"],"reason":"frozen erratum lacks a correction"})
        elif now != row["read_as_line"] or row["before_token"] in now:
            unresolved.append({"id":row["id"],"reason":"spacing correction absent"})
    return {"scope":"exact 53 issue-28 occurrences plus three independently located by the repair author; not a whole-repository clean claim",
            "baseline_commit":data["baseline_commit"],"listed_baseline_detected":sum(x["listed_in_issue"] and x["detected"] for x in covered),
            "additional_baseline_detected":sum(not x["listed_in_issue"] and x["detected"] for x in covered),
            "frozen_exception_occurrences":3,"unresolved":unresolved,"stale_exceptions":stale,
            "baseline_occurrence_coverage":covered,"baseline_inventory":before_hits,"current_inventory":current_hits}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inventory", action="store_true")
    ap.add_argument("--check-prose", nargs="+", metavar="REPO_PATH")
    ap.add_argument("--output", type=Path)
    args = ap.parse_args()
    if args.inventory and args.check_prose:
        ap.error("Choose inventory or a selected-prose check")
    result = inventory() if args.inventory else (check_prose_files(args.check_prose) if args.check_prose else exact_gate())
    encoded = json.dumps(result, ensure_ascii=False, indent=2)+"\n"
    if args.output:
        args.output.write_text(encoded)
        summary = {k:v for k,v in result.items() if k not in ("candidates","file_sha256","baseline_occurrence_coverage","baseline_inventory","current_inventory")}
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    else:
        print(encoded, end="")
    if not args.inventory:
        if args.check_prose:
            return int(bool(result["unresolved_prose"] or result["broken_frozen_exceptions"]))
        return int(bool(result["unresolved"] or result["stale_exceptions"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
