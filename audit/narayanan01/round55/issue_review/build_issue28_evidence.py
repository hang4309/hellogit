#!/usr/bin/env python3
"""Reproduce the exact issue-28 spacing patch from its stated Git baseline.

This is the repair author's evidence builder, not an independent review.
All edits insert one ASCII space. No number, operator, index or identifier
is altered. The frozen R48 report is never written.
"""
from pathlib import Path
import argparse
import hashlib
import json
import subprocess

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
BASE = "805145cf9ff3cce775c50da097c60a4ea063ccda"
R49 = "research/NARAYANAN_01_ROUND49.md"
R50 = "research/NARAYANAN_01_ROUND50.md"
R48 = "audit/narayanan01/round48/lean_implementation/IMPLEMENTER_REPORT.md"

# (one-based original line, literal occurrence, prose prefix, intended object)
CLAIMS = {
    R49: [
        (99, "minus67", "minus", "edge 67 removed from K4"),
        (175, "while8", "while", "core vertex 8"),
        (179, "possibilities12,23,34", "possibilities", "three core pairs 12, 23, 34"),
        (250, "conflicting10-partner", "conflicting", "the matching partner of vertex 10"),
        (313, "Roots7,6,8", "Roots", "core roots 7, 6, 8"),
        (321, "triple4-5-7", "triple", "consecutive core vertices 4, 5, 7"),
        (332, "endpoint5", "endpoint", "common endpoint vertex 5"),
        (333, "indexj", "index", "cyclic index variable j"),
        (372, "deleting45", "deleting", "deletion of block 45"),
        (373, "deleting57", "deleting", "deletion of block 57"),
        (762, "use20", "use", "20 satellite vertices"),
        (813, "edge68", "edge", "the added core edge 68"),
        (909, "Vertex0", "Vertex", "core vertex 0"),
        (926, "borrows45", "borrows", "borrowed block 45"),
        (926, "retains6-10", "retains", "retained matching edge 6-10"),
        (926, "neighbor7", "neighbor", "weak neighbor vertex 7"),
        (931, "borrows57", "borrows", "borrowed block 57"),
        (931, "retains6-10", "retains", "retained matching edge 6-10"),
        (931, "neighbor4", "neighbor", "weak neighbor vertex 4"),
        (933, "between4", "between", "insertion next to vertex 4 and z_0"),
        (961, "block45", "block", "actual inverse block 45"),
        (961, "block57", "block", "actual inverse block 57"),
        (975, "lengthN", "length", "common actual even-circle length N"),
        (980, "misses5", "misses", "missing F adjacency to vertex 5"),
    ],
    R48: [
        (40, "versus57", "versus", "pair 45 conflicts with pair 57"),
        (40, "versus79", "versus", "pair 9-10 conflicts with pair 79"),
        (40, "versus0-10", "versus", "pair 6-10 conflicts with pair 0-10"),
    ],
    R50: [
        (113, "edge04", "edge", "absent core edge 04"),
        (123, "minus67", "minus", "edge 67 removed from K4"),
        (183, "Root10", "Root", "core root 10"),
        (226, "Root10", "Root", "core root 10"),
        (362, "Root10", "Root", "core root 10"),
        (411, "Root10", "Root", "core root 10"),
        (224, "actual79", "actual", "the actual borrowed block 79"),
        (226, "If7", "If", "vertex 7 at a cyclic index"),
        (226, "indexz", "index", "cyclic index variable z"),
        (226, "most3w_R", "most", "upper bound 3w_R"),
        (236, "mostc", "most", "upper bound c"),
        (240, "both4", "both", "the two degrees both equal 4"),
        (296, "pair68", "pair", "extra core matching pair 68"),
        (313, "sizeN", "size", "set cardinality N"),
        (314, "sizeN", "size", "set cardinality N-6"),
        (337, "not30", "not", "comparison to the incorrect value 30"),
        (362, "Borrowing56", "Borrowing", "borrowing core block 56"),
        (364, "replaces10", "replaces", "replacement of root vertex 10"),
        (376, "lengthN", "length", "inverse circle length N-1"),
        (379, "lengthN", "length", "retained circle length N"),
        (381, "whether0", "whether", "whether vertex 0 is matched"),
        (402, "evenN", "even", "even parameter N satisfying N>=52"),
        (487, "coefficient1", "coefficient", "uniform coefficient 1"),
        (489, "coefficient1", "coefficient", "the derived second coefficient 1/2"),
        (487, "coarse2c", "coarse", "coarse upper bound 2c"),
        (496, "unintended04", "unintended", "the incorrect extra edge 04 in a historical control"),
    ],
}
EXTRAS = {
    R49: [(332, "Root9", "Root", "core root 9 in the same checked sentence")],
    R50: [(488, "The3c/2", "The", "the derived common-exit bound 3c/2"),
          (500, "correct18-edge", "correct", "the correct 18-edge core used by the witness")],
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    records = []
    file_records = []
    before_dir = HERE / "baseline_sources"
    before_dir.mkdir(exist_ok=True)
    for path, claims in CLAIMS.items():
        before = subprocess.check_output(["git", "show", f"{BASE}:{path}"], cwd=ROOT)
        lines = before.decode().splitlines(keepends=True)
        out = list(lines)
        changes = [(True, x) for x in claims] + [(False, x) for x in EXTRAS.get(path, [])]
        for listed, (n, token, prefix, meaning) in changes:
            line = lines[n - 1]
            assert line.count(token) == 1, (path, n, token, line)
            assert token.startswith(prefix)
            replacement = prefix + " " + token[len(prefix):]
            assert replacement.replace(" ", "") == token
            out[n - 1] = out[n - 1].replace(token, replacement, 1)
            records.append({
                "id": f"issue28-{len(records)+1:02d}",
                "listed_in_issue": listed,
                "path": path,
                "baseline_line": n,
                "baseline_column": line.index(token) + 1,
                "before_token": token,
                "read_as": replacement,
                "mathematical_intent": meaning,
                "before_line": line.rstrip("\n"),
                "before_line_sha256": sha(line.rstrip("\n").encode()),
                "disposition": "frozen-erratum" if path == R48 else "space-inserted",
            })
        after = "".join(out).encode()
        assert before.replace(b" ", b"") == after.replace(b" ", b"")
        assert len(after) - len(before) == len(changes)
        target = ROOT / path
        if args.apply and path != R48:
            current_lines = target.read_text().splitlines(keepends=True)
            assert len(current_lines) == len(lines)
            assert all(now in (old, new) for now, old, new in zip(current_lines, lines, out)), ("unexpected changes", path)
            target.write_bytes(after)
        expected = before if path == R48 else after
        assert target.read_bytes() == expected, ("patch not applied or changed", path)
        (before_dir / ("round48_report.txt" if path == R48 else f"round{49 if path == R49 else 50}.txt")).write_bytes(before)
        for record in records:
            if record["path"] == path:
                record["read_as_line"] = out[record["baseline_line"] - 1].rstrip("\n")
                record["current_line"] = target.read_text().splitlines()[record["baseline_line"] - 1]
                record["file_before_sha256"] = sha(before)
                record["file_current_sha256"] = sha(expected)
        file_records.append({"path": path, "before_sha256": sha(before), "current_sha256": sha(expected),
                             "byte_preserved": path == R48, "inserted_spaces": 0 if path == R48 else len(changes),
                             "errata": len(claims) if path == R48 else 0})
    assert sum(r["listed_in_issue"] for r in records) == 53
    assert len(records) == 56
    result = {"baseline_commit": BASE, "role": "repair-author; not independent verification",
              "issue_listed_occurrences": 53, "additional_confirmed_occurrences": 3,
              "edited_occurrences": 53, "frozen_errata_occurrences": 3,
              "files": file_records, "occurrences": records}
    (HERE / "issue28_exact_before_after.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k:v for k,v in result.items() if k != "occurrences"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
