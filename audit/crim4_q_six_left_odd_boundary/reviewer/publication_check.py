#!/usr/bin/env python3
"""Static publication binding only; never imports or executes proof checkers."""
import argparse
import difflib
import hashlib
import json
from pathlib import Path
import subprocess

FIXED = "f03275461ca53370cce7fc7686566c8dbeb6a59d"
AUDIT = "audit/crim4_q_six_left_odd_boundary/"
MANIFEST_SHA = "82c6cee6b3b20c1cb2e9e1aea36ea06793c78fc6d7d76a7a5cd2f27d083b0a25"
HISTORY_SHA = "a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45"
STATUS = (
    "**Status:** independently reviewed proof, relative to the fixed inputs.\n"
    "See the [review record](../audit/CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_REVIEW.md) for the separate Reviewer and\n"
    "fresh-context Verifier evidence. Review requirements in the preserved\n"
    "author text below have been met for this note's stated scope.\n"
    "Frozen input hashes identify the archived author objects, before these\n"
    "publication-only status edits. The combined current conclusion is in\n"
    "[the odd-boundary assembly](CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md).\n"
).encode()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(test, message):
    if not test:
        raise AssertionError(message)


def diff(old, new, old_name, new_name):
    return "".join(difflib.unified_diff(
        old.decode().splitlines(True), new.decode().splitlines(True),
        fromfile=old_name, tofile=new_name)).encode()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--candidate-root", required=True, type=Path)
    ap.add_argument("--repo", required=True, type=Path)
    ap.add_argument("--original-root", required=True, type=Path)
    ap.add_argument("--reviewer-root", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()
    root = args.candidate_root
    manifest_bytes = (root / (AUDIT + "publication_inputs.json")).read_bytes()
    require(sha(manifest_bytes) == MANIFEST_SHA, "manifest hash before decoding")
    manifest = json.loads(manifest_bytes)
    require(manifest["fixed_input_commit"] == FIXED, "fixed source commit")
    cached = {}
    for item in manifest["files"]:
        p = item["path"]
        require(not Path(p).is_absolute() and ".." not in Path(p).parts, "relative input path")
        require(p not in cached, "no duplicate manifest paths")
        b = (root / p).read_bytes()
        require(sha(b) == item["sha256"] and len(b) == item["bytes"], "input " + p)
        cached[p] = b
    require(len(cached) == 110, "110 input files")
    require(sum(map(len, cached.values())) == 1344457, "input byte total")
    get = lambda name: cached[AUDIT + name]
    bindings = json.loads(get("proof_bindings.json"))
    summary = json.loads(get("summary_author_manifest.json"))
    require(bindings["fixed_source_commit"] == summary["fixed_source_commit"] == FIXED, "metadata commit")
    proof_records, proof_diff, originals = [], b"", []
    original_by_hash = {v: k for k, v in summary["new_frozen_author_inputs_sha256"].items()}
    require(len(original_by_hash) == len(bindings["proofs"]) == 10, "ten final originals")
    for p in bindings["proofs"]:
        old, new = cached[p["frozen_path"]], cached[p["published_path"]]
        require(sha(old) == p["frozen_sha256"] and sha(new) == p["published_sha256"], "proof binding")
        source = original_by_hash[p["frozen_sha256"]]
        require((args.original_root / source).read_bytes() == old, "raw original preserved: " + source)
        originals.append({"source": source, "archive": p["frozen_path"], "sha256": sha(old)})
        a, b = old.splitlines(True), new.splitlines(True)
        old_end = 4 if p["label"] in ("g", "parent") else 3
        changes = [op for op in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes() if op[0] != "equal"]
        require(changes == [("replace", 2, old_end, 2, 9)], "status-only diff: " + p["label"])
        require(b"".join(b[2:9]) == STATUS and a[2].startswith(b"**Status:**"), "exact new status")
        require(b"".join(a[:2] + a[old_end:]) == b"".join(b[:2] + b[9:]), "proof body byte equality")
        proof_diff += diff(old, new, p["frozen_path"], p["published_path"])
        proof_records.append({**p, "old_status_lines": old_end - 2, "new_status_lines": 7, "body_identical": True})
    require(proof_diff == get("proof_publication.diff"), "regenerated proof diff")
    rejected = bindings["rejected_original"]
    r1 = cached[rejected["path"]]
    r1source = "odd_k_author/CRIM4_Q_SIX_LEFT_K_SUPPORT.md"
    require(sha(r1) == rejected["sha256"] and (args.original_root / r1source).read_bytes() == r1, "rejected original intact")
    originals.append({"source": r1source, "archive": rejected["path"], "sha256": sha(r1)})
    repair_diff = diff(r1, get("frozen/k_r2_author.md"), "frozen/k_r1_rejected_author.md", "frozen/k_r2_author.md")
    require(repair_diff == get("k_r1_to_r2.diff"), "regenerated pre-review K repair diff")

    packages, own_count = [], 0
    for package in json.loads(get("role_packages.json")):
        data = get(package["manifest"])
        require(sha(data) == package["sha256"], "role manifest")
        lines = data.decode().splitlines()
        require(len(lines) == package["files"], "role member count")
        base = str(Path(package["manifest"]).parent)
        local = args.reviewer_root if package["role"] == "reviewer/b" else args.reviewer_root / package["role"].split("/")[1]
        for line in lines:
            expected, name = line.split("  ", 1)
            require(sha(get(base + "/" + name)) == expected, "role file " + base + "/" + name)
            if package["role"].startswith("reviewer/"):
                require((local / name).read_bytes() == get(base + "/" + name), "own evidence exact copy")
                own_count += 1
        if package["role"].startswith("reviewer/"):
            require((local / Path(package["manifest"]).name).read_bytes() == data, "own manifest exact copy")
            own_count += 1
        packages.append({**package, "all_member_hashes_match": True,
                         "compared_to_own_original": package["role"].startswith("reviewer/")})
    require(own_count == 33 and len(packages) == 10, "own files and all role packages")

    old_sources, summary_diff, summary_records = {}, b"", []
    for candidate, published in summary["candidate_to_publication_path"].items():
        old = subprocess.check_output(["git", "show", FIXED + ":" + published], cwd=args.repo)
        new = get(candidate) if candidate == "HANDOFF.template.md" else cached[candidate]
        require(sha(old) == summary["fixed_source_sha256"][published], "fixed summary source")
        require(sha(new) == summary["candidate_sha256"][candidate], "summary candidate")
        old_sources[published] = old
        summary_diff += diff(old, new, "a/" + published, "b/" + published)
        summary_records.append({"path": published, "fixed_sha256": sha(old), "candidate_sha256": sha(new)})
    require(summary_diff == get("summary_publication.diff"), "regenerated summary diff")
    require(sha(summary_diff) == summary["summary_diff_sha256"], "summary diff metadata")
    qname = "research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md"
    qo, qn = old_sources[qname], cached[qname]
    require(qo[qo.index(b"## 1."):qo.index(b"## 19.")] == qn[qn.index(b"## 1."):qn.index(b"## 19.")], "Q sections 1-18 preserved")
    start19 = b"The selected parent is still"
    require(qo[qo.index(start19):qo.index(b"## 20.")] == qn[qn.index(start19):qn.index(b"## 20.")], "Q19 proof body preserved")
    start20 = b"The [even-row proof]"
    require(qo[qo.index(start20):qo.index(b"## 21.")] == qn[qn.index(start20):qn.index(b"## 21.")], "Q20 proof body preserved")
    require(qo[qo.index(b"## 21. Research hygiene"):].replace(b"## 21.", b"## 22.", 1) == qn[qn.index(b"## 22. Research hygiene"):], "old hygiene renumbering only")
    boundary = "research/CRIM4_Q_SIX_LEFT_BOUNDARY.md"
    bo, bn = old_sources[boundary], cached[boundary]
    require(bo[bo.index(b"**Status:**"):] == bn[bn.index(b"**Status:**"):], "boundary original body unchanged")
    template = get("HANDOFF.template.md")
    require(sha(template) == manifest["handoff_template_sha256"], "HANDOFF template hash")
    counts = {s: template.count(s.encode()) for s in ("__ODD6_SHA__", "__ODD6_SHORT__")}
    require(counts == manifest["handoff_substitution"] == summary["handoff_placeholders"] == {"__ODD6_SHA__": 2, "__ODD6_SHORT__": 1}, "exact allowed substitution counts")
    marker = summary["historical_tail"]["marker"].encode()
    require(template.count(marker) == old_sources["HANDOFF.md"].count(marker) == 1, "unique history marker")
    tail = template[template.index(marker):]
    oldtail = old_sources["HANDOFF.md"][old_sources["HANDOFF.md"].index(marker):]
    require(tail == oldtail and len(tail) == 17004 and sha(tail) == HISTORY_SHA, "exact historical suffix")

    # Evidence below is read as recorded data, never rerun or imported.
    recorded_exits = {}
    for name, expected in (("b", 0), ("lu", 0), ("gw", 0), ("k/r1", 1), ("k/r2", 0)):
        rec = json.loads(get("verifier/" + name + "/execution_record.json"))
        require(rec["observed_exit_code"] == expected, "archived exit metadata")
        recorded_exits[name] = expected
    finalrec = json.loads(get("verifier/final/execution_record.json"))
    require([r["observed_exit_code"] for r in finalrec["attempts"]] == [1, 0], "retained accounting failure and final pass")
    recorded_exits["final"] = [1, 0]
    require(all((root / path).read_bytes() == data for path, data in cached.items()), "all input files unchanged through binding")
    require((root / (AUDIT + "publication_inputs.json")).read_bytes() == manifest_bytes, "manifest unchanged through binding")
    result = {
        "status": "PASS_STATIC_PUBLICATION_BINDING", "scope": "byte and provenance checks only; manual semantic summary review is in publication_binding.md",
        "mathematical_checkers_executed": 0, "mathematical_proof_body_changes": 0,
        "fixed_commit": FIXED, "manifest_sha256": MANIFEST_SHA,
        "input_count": len(cached), "input_bytes": sum(map(len, cached.values())),
        "originals_compared": originals, "proofs": proof_records, "role_packages": packages,
        "own_archived_files_compared": own_count, "summary_sources": summary_records,
        "regenerated_diff_hashes": {"proof_publication.diff": sha(proof_diff), "k_r1_to_r2.diff": sha(repair_diff), "summary_publication.diff": sha(summary_diff)},
        "preserved": ["Q sections 1-18", "Q section 19 proof body", "Q section 20 proof body", "Boundary from original Status onward", "renumbered research hygiene body"],
        "handoff": {"sha256": sha(template), "allowed_placeholder_substitutions": counts, "historical_bytes": len(tail), "historical_sha256": sha(tail)},
        "archived_verifier_exit_metadata_not_rerun": recorded_exits,
        "external_record_sha256": sha(get("external_status.json")),
        "external_observations_authority": "coordinator; not independently accessed during this binding",
        "audit_entry_sha256": sha(cached["audit/CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_REVIEW.md"]),
        "later_archive_assembly": "publication reports and archive_manifest are to be appended by coordinator; unlisted future files are outside this input manifest"
    }
    args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "manifest_sha256": MANIFEST_SHA,
        "files": len(cached), "bytes": result["input_bytes"], "raw_originals": len(originals),
        "own_archive_files": own_count, "role_packages": len(packages), "regenerated_diffs": 3,
        "mathematical_checkers_executed": 0, "mathematical_proof_body_changes": 0,
        "result_sha256": sha(args.out.read_bytes())}, sort_keys=True))


if __name__ == "__main__":
    main()
