#!/usr/bin/env python3
"""Publication byte/diff/navigation binding only. Never execute math checkers.

Reads frozen files, checksum lists and fixed Git blobs. It writes only its own
JSON result. All mathematical conclusions were verified in earlier sealed
packages; no mathematical operation, DFA transition, mex or SG evaluation occurs.
"""
import argparse
import difflib
import hashlib
import json
import posixpath
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

FIXED = "f03275461ca53370cce7fc7686566c8dbeb6a59d"
MANIFEST_SHA = "82c6cee6b3b20c1cb2e9e1aea36ea06793c78fc6d7d76a7a5cd2f27d083b0a25"
TEMPLATE_SHA = "05b9c9c9a4d4f199480728113f4acf3deebb529a6f1d6bac198cf8f567e3fb7c"
TAIL_SHA = "a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45"
AUDIT = "audit/crim4_q_six_left_odd_boundary"
ORIGINALS = {
    "b": "odd_b_author/CRIM4_Q_SIX_LEFT_D4_ODD_B.md",
    "l": "d5_d6_author/CRIM4_Q_THREE_TWO_ZERO_ROW.md",
    "u": "odd_u_author/CRIM4_Q_SIX_LEFT_ODD_U_SUPPORT.md",
    "g": "merge_trio_author/CRIM4_Q_SIX_LEFT_G_RESPONSE.md",
    "w": "d5_d6_author/CRIM4_Q_SIX_LEFT_D5_M23_REPLY.md",
    "k_r2": "odd_k_author/CRIM4_Q_SIX_LEFT_K_SUPPORT_R2.md",
    "y": "odd_y_author/CRIM4_Q_SIX_LEFT_MIDDLE_ONE_SUPPORT.md",
    "h_star": "merge_trio_author/CRIM4_Q_SIX_LEFT_H_STAR_SUPPORT.md",
    "z": "merge_trio_author/CRIM4_Q_SIX_LEFT_M34_Z_RESPONSE.md",
    "parent": "odd_parent_author/CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md",
}
STATUS = """**Status:** independently reviewed proof, relative to the fixed inputs.
See the [review record](../audit/CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_REVIEW.md) for the separate Reviewer and
fresh-context Verifier evidence. Review requirements in the preserved
author text below have been met for this note's stated scope.
Frozen input hashes identify the archived author objects, before these
publication-only status edits. The combined current conclusion is in
[the odd-boundary assembly](CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md).
"""


def digest(data):
    return hashlib.sha256(data).hexdigest()


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--candidates", type=Path, required=True)
    ap.add_argument("--repo", type=Path, required=True)
    ap.add_argument("--originals-root", type=Path, required=True)
    ap.add_argument("--verifier-root", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    root = args.candidates.resolve()
    audit = root / AUDIT
    # Verify the manifest bytes before JSON parsing or trusting any entries.
    manifest_bytes = (audit / "publication_inputs.json").read_bytes()
    require(digest(manifest_bytes) == MANIFEST_SHA, "manifest pin")
    manifest = json.loads(manifest_bytes)
    require(manifest["fixed_input_commit"] == FIXED, "fixed source commit")
    entries = manifest["files"]
    require(len(entries) == 110, "manifest file count")
    require(sum(x["bytes"] for x in entries) == 1344457, "manifest byte total")
    paths = [x["path"] for x in entries]
    require(len(set(paths)) == len(paths), "unique manifest paths")
    for entry in entries:
        path = root / entry["path"]
        require(path.resolve().is_relative_to(root), "manifest path containment")
        blob = path.read_bytes()
        require(len(blob) == entry["bytes"], "size: " + entry["path"])
        require(digest(blob) == entry["sha256"], "hash: " + entry["path"])
    excluded = {str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()} - set(paths)
    require(excluded == {"HANDOFF.template.md", AUDIT + "/publication_inputs.json"}, "candidate extras")

    fixed_cache = {}

    def fixed_blob(path):
        if path not in fixed_cache:
            fixed_cache[path] = subprocess.check_output(
                ["git", "show", FIXED + ":" + path], cwd=args.repo)
        return fixed_cache[path]

    template = (root / "HANDOFF.template.md").read_bytes()
    require(digest(template) == TEMPLATE_SHA == manifest["handoff_template_sha256"], "template pin")
    require(manifest["handoff_substitution"] == {"__ODD6_SHA__": 2, "__ODD6_SHORT__": 1}, "substitution manifest")
    require(template.count(b"__ODD6_SHA__") == 2, "two full SHA tokens")
    require(template.count(b"__ODD6_SHORT__") == 1, "one short SHA token")
    tail = template[-17004:]
    require(tail == fixed_blob("HANDOFF.md")[-17004:], "historical suffix byte identity")
    require(digest(tail) == TAIL_SHA, "historical suffix hash")
    require(b"__ODD6_" not in tail, "no placeholders inside history")

    bindings = json.loads((audit / "proof_bindings.json").read_bytes())
    require(bindings["fixed_source_commit"] == FIXED, "proof fixed source")
    require(len(bindings["proofs"]) == len(ORIGINALS) == 10, "ten final proof bindings")
    publication_diff = []
    proof_results = []
    navigation_sections = []
    for item in bindings["proofs"]:
        before = (root / item["frozen_path"]).read_bytes()
        after = (root / item["published_path"]).read_bytes()
        require(before == (args.originals_root / ORIGINALS[item["label"]]).read_bytes(), "original bytes: " + item["label"])
        require(digest(before) == item["frozen_sha256"], "frozen proof hash")
        require(digest(after) == item["published_sha256"], "published proof hash")
        a, b = before.decode().splitlines(True), after.decode().splitlines(True)
        edits = [x for x in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if x[0] != "equal"]
        require(len(edits) == 1 and edits[0][0] == "replace", "single status replacement: " + item["label"])
        _, i, j, k, l = edits[0]
        require(a[i].startswith("**Status:**") and j - i in (1, 2), "old status extent")
        require("".join(b[k:l]) == STATUS, "exact publication status")
        require(a[:i] == b[:k] and a[j:] == b[l:], "unchanged full body")
        publication_diff.extend(difflib.unified_diff(a, b, fromfile=item["frozen_path"], tofile=item["published_path"]))
        proof_results.append({"label": item["label"], "frozen_sha256": item["frozen_sha256"], "published_sha256": item["published_sha256"], "status_only": True, "original_byte_identical": True})
        navigation_sections.append((item["published_path"], STATUS))
    require("".join(publication_diff).encode() == (audit / "proof_publication.diff").read_bytes(), "proof diff exact reconstruction")
    rejected = bindings["rejected_original"]
    rejected_bytes = (root / rejected["path"]).read_bytes()
    require(digest(rejected_bytes) == rejected["sha256"], "rejected K original hash")
    require(rejected_bytes == (args.originals_root / "odd_k_author/CRIM4_Q_SIX_LEFT_K_SUPPORT.md").read_bytes(), "rejected K original bytes")
    repaired_bytes = (audit / "frozen/k_r2_author.md").read_bytes()
    repair_diff = "".join(difflib.unified_diff(rejected_bytes.decode().splitlines(True), repaired_bytes.decode().splitlines(True), fromfile="frozen/k_r1_rejected_author.md", tofile="frozen/k_r2_author.md"))
    require(repair_diff.encode() == (audit / "k_r1_to_r2.diff").read_bytes(), "K repair diff exact reconstruction")

    roles = json.loads((audit / "role_packages.json").read_bytes())
    require(len(roles) == 10, "ten sealed role packages")
    role_results = []
    own_count = 0
    role_payload_count = 0
    for role in roles:
        sums_file = audit / role["manifest"]
        sums = sums_file.read_bytes()
        require(digest(sums) == role["sha256"], "role checksum-list hash: " + role["role"])
        records = []
        for line in sums.decode().splitlines():
            m = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
            require(m is not None, "checksum line format")
            records.append((m.group(1), m.group(2)))
        require(len(records) == role["files"], "role payload count")
        role_payload_count += len(records)
        for expected, rel in records:
            require(digest((sums_file.parent / rel).read_bytes()) == expected, "role payload hash: " + role["role"] + "/" + rel)
        if role["role"].startswith("verifier/"):
            suffix = role["role"].split("/", 1)[1]
            original = args.verifier_root if suffix == "b" else args.verifier_root / suffix
            for rel in [sums_file.name] + [rel for _, rel in records]:
                require((sums_file.parent / rel).read_bytes() == (original / rel).read_bytes(), "own sealed byte identity: " + suffix + "/" + rel)
                own_count += 1
        role_results.append({"role": role["role"], "manifest_sha256": role["sha256"], "payload_files": len(records), "all_hashes_match": True, "own_originals_compared": role["role"].startswith("verifier/")})

    # Read only already sealed execution metadata; execute none of its programs.
    final_record = json.loads((audit / "verifier/final/execution_record.json").read_bytes())
    require([x["observed_exit_code"] for x in final_record["attempts"]] == [1, 0], "retained verifier failure and success")
    require(final_record["checker_correction"]["from"] == 445 and final_record["checker_correction"]["to"] == 345, "retained accounting correction")
    for version, exit_code in (("r1", 1), ("r2", 0)):
        record = json.loads((audit / "verifier/k" / version / "execution_record.json").read_bytes())
        require(record["observed_exit_code"] == exit_code, "K two-round execution record")

    summary_paths = ["research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md", "research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md", "research/CRIM4_Q_SIX_LEFT_BOUNDARY.md", "HANDOFF.md"]
    summary_diff = []
    summary_results = []
    for path in summary_paths:
        before = fixed_blob(path).decode()
        after = template.decode() if path == "HANDOFF.md" else (root / path).read_text()
        lines = list(difflib.unified_diff(before.splitlines(True), after.splitlines(True), fromfile="a/" + path, tofile="b/" + path))
        summary_diff.extend(lines)
        navigation_sections.append((path, "".join(x[1:] for x in lines if x.startswith("+") and not x.startswith("+++"))))
        summary_results.append({"path": path, "fixed_sha256": digest(before.encode()), "candidate_sha256": digest(after.encode())})
    require("".join(summary_diff).encode() == (audit / "summary_publication.diff").read_bytes(), "summary diff exact reconstruction")
    boundary_path = "research/CRIM4_Q_SIX_LEFT_BOUNDARY.md"
    boundary = (root / boundary_path).read_text()
    boundary_old = fixed_blob(boundary_path).decode()
    marker = "**Status:** independently reviewed partial ledger"
    require(boundary[boundary.index(marker):] == boundary_old[boundary_old.index(marker):], "old boundary body unchanged")
    audit_path = "audit/CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_REVIEW.md"
    audit_text = (root / audit_path).read_text()
    navigation_sections.append((audit_path, audit_text))

    # Only navigation newly introduced by this publication and the new audit.
    # Unchanged historical/author references stay byte-bound, not rewritten.
    old_paths = set(subprocess.check_output(["git", "ls-tree", "-r", "--name-only", FIXED], cwd=args.repo).decode().splitlines())
    deferred = {AUDIT + "/reviewer/publication_binding.md", AUDIT + "/verifier/publication_binding.md", AUDIT + "/archive_manifest.json"}
    seen_deferred = set()
    navigation = []

    def slugs(text):
        seen = {}
        result = set()
        for line in text.splitlines():
            m = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
            if not m:
                continue
            base = re.sub(r"[^\w\- ]", "", m.group(1).lower()).replace(" ", "-")
            count = seen.get(base, 0)
            seen[base] = count + 1
            result.add(base if count == 0 else base + "-" + str(count))
        return result

    for source, text in navigation_sections:
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
            url = urlsplit(target)
            if url.scheme or url.netloc:
                continue
            relative = unquote(url.path)
            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(source), relative)) if relative else source
            require(not resolved.startswith("../"), "navigation containment")
            if resolved in deferred:
                seen_deferred.add(resolved)
                navigation.append({"source": source, "target": target, "status": "deferred final assembly"})
                continue
            physical = root / ("HANDOFF.template.md" if resolved == "HANDOFF.md" else resolved)
            require(physical.is_file() or resolved in old_paths, "missing navigation: " + source + " -> " + target)
            if url.fragment:
                content = physical.read_text() if physical.is_file() else fixed_blob(resolved).decode()
                require(unquote(url.fragment) in slugs(content), "missing heading anchor: " + target)
            navigation.append({"source": source, "target": target, "status": "resolved"})
    require(seen_deferred == deferred, "exact planned deferred navigation set")

    external_text = (audit / "external_status.json").read_text()
    external = json.loads(external_text)
    require(external["fixed_input_head"] == FIXED, "external observation input")
    require(external["pull_request"]["draft"] is True and external["pull_request"]["merged"] is False, "recorded Draft status")
    require(external["personal_mail"]["account_identifiers_and_mail_bodies_archived"] is False, "mail content not archived")
    require(external["personal_mail"]["prepublication_count"] == 2 and external["personal_mail"]["new_notification_matches_public_issue_11_comment"] is True, "two recorded notices and public match")
    require(external["work_mail_accessed"] is False and external["outgoing_messages_or_comments_sent"] is False, "recorded access/output boundary")
    require(not re.search(r"[A-Za-z0-9_.+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", external_text), "no archived email address")
    require("coordinator checks" in external["authority_boundary"], "external authority distinct from math review")
    require("no CI change or execution" in external["public_audit_refresh"]["new_issue_11_comment"]["action"], "recorded CI boundary")

    result = {
        "status": "ACCEPTED_PUBLICATION_BINDING_WITH_THREE_EXPECTED_FINAL_ASSEMBLY_LINKS",
        "scope": "static bytes, exact diffs, recorded provenance and navigation only; no mathematical checker executed",
        "fixed_input_commit": FIXED,
        "publication_inputs_sha256": MANIFEST_SHA,
        "manifest_files": len(entries),
        "manifest_payload_bytes": sum(x["bytes"] for x in entries),
        "template_sha256": TEMPLATE_SHA,
        "template_bytes": len(template),
        "historical_suffix_bytes": len(tail),
        "historical_suffix_sha256": TAIL_SHA,
        "allowed_later_template_substitutions": {"__ODD6_SHA__": 2, "__ODD6_SHORT__": 1},
        "proofs": proof_results,
        "rejected_K_original_byte_identical": True,
        "role_packages": role_results,
        "role_payload_files": role_payload_count,
        "own_original_files_including_checksum_lists_byte_compared": own_count,
        "preserved_failed_executions": {"K_R1": 1, "K_R2": 0, "verifier_accounting_R1": 1, "verifier_final": 0},
        "diffs_reconstructed_exactly": ["proof_publication.diff", "summary_publication.diff", "k_r1_to_r2.diff"],
        "summary_bindings": summary_results,
        "navigation": navigation,
        "deferred_final_assembly_targets": sorted(deferred),
        "external_record": "bound sanitized coordinator observation only; no external service accessed by this check",
        "manual_scope_mapping": "See publication_binding.md; no new math or exact next-parent claim",
    }
    args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"status": result["status"], "manifest_files": len(entries), "manifest_bytes": result["manifest_payload_bytes"], "proofs_status_only": len(proof_results), "role_payload_files": role_payload_count, "own_files_byte_identical": own_count, "new_local_navigation_links": len(navigation), "deferred_targets": sorted(deferred), "math_checkers_executed": 0}, indent=2))


if __name__ == "__main__":
    main()
