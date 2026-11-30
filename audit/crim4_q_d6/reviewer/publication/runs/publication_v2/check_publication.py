"""Publication-only byte, archive, link and scope inspection.

No mathematical checker is imported or executed. No DFA or game operations
are evaluated. All subprocess calls are read-only Git metadata/object reads.
"""

from pathlib import Path
import difflib
import hashlib
import json
import re
import subprocess
from urllib.parse import unquote, urlsplit


HERE = Path(__file__).resolve().parent
WORK = HERE.parent.parent
REVIEW = HERE.parent
REPO = WORK / "open-math-research"
FIXED = "6eacee8f915d56d170e84354bb65e81f395f6e90"
CORE_PATH = "audit/crim4_q_d6/publication_core_manifest.json"
CORE_SHA = "82125ec17cc6a268c732569aa83eea06ddd54b42511c7386057fea3252323c44"
R0_SHA = "591127147cf9ac3640266c68068225d920b5d5bedc4b4bc7a42bca0bfa4217d0"
OWN_MANIFEST_SHA = "ffef2b9448e6f3123ec1a961bfeacae46080be91d7f4ba170f1810196a01ee21"
OWN_SEAL_SHA = "4d89f78d0adc474a9cd8005f1f43828c95b1dcf9641b1d14665e60d6d7561447"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def verify(path, expected, size=None):
    data = path.read_bytes()
    assert digest(data) == expected, (str(path), digest(data), expected)
    assert size is None or len(data) == size, (str(path), len(data), size)
    return data


def old_file(path):
    return subprocess.check_output(["git", "show", FIXED + ":" + path], cwd=REPO)


def replace_once(text, before, after):
    assert text.count(before) == 1, ("replacement occurrence count", before, text.count(before))
    return text.replace(before, after, 1)


STATUS = """**Status:** independently reviewed for the stated scope. See the
[D6 review record](../audit/CRIM4_Q_D6_REVIEW.md) for separate
Reviewer and fresh-context Verifier judgments. Frozen author
statements below are retained as historical provenance; the
current result and remaining obligations are in
[Q Section 26](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#26-complete-zero-gap-replies-close-original-d6-30-november-2026).
"""

OLD_EXPOSURE = """Both frozen manuscripts contain author-output assertions inside
their evidence appendices. The independent reports disclose that
those assertions were seen in the permitted text and were not used
as evidence. There is no claim that the roles were unexposed to
all author assertions. Separate author checker/ledger/output files
and the other independent role's report were not read before sealing.
"""
NEW_EXPOSURE = """Both frozen manuscripts contain author-output assertions inside
their evidence appendices. The Reviewer saw the auxiliary embedded
assertions; for the main manuscript it read the mathematics and
accepted-source hash rows while withholding the author-run material.
The Verifier encountered embedded assertions while reading the frozen
proofs. Neither role used those assertions as evidence. These exact
exposure distinctions are retained in their sealed reports. Neither
role read separate author checker/ledger/output files or the other
independent role's report before sealing its mathematical judgment.
"""


def allowed_main(frozen):
    result = replace_once(frozen,
        "**Status:** frozen author manuscript, awaiting separate independent review\nand fresh-context verification. Author transcription checks are provenance,\nnot an independent acceptance decision.\n", STATUS)
    result = replace_once(result,
        "does not assume the value of the older shared D5/D6 candidate. The other",
        "does not assume the value of the literal common D5/D6 child defined in Section 6. The other")
    result = replace_once(result,
        "## 6. The exact OAE reply and the older shared candidate",
        "## 6. The exact OAE reply and the literal common child")
    result = replace_once(result,
        "The old shared D5/D6 candidate\n",
        "The literal common child of original D5 and original D6\n")
    result = replace_once(result,
        "can decrement its final 1 to T5_d. Thus its value is different from\n",
        "is given this local label only; no historical candidate attribution is\nasserted. It can decrement its final 1 to T5_d, so its value is different from\n")
    return result


def allowed_aux(frozen):
    return replace_once(frozen,
        "**Status:** frozen auxiliary author draft, awaiting independent review.\nThe author execution records are provenance, not an independent verdict.\n", STATUS)


def heading_ids(text):
    result, counts = set(), {}
    for line in text.splitlines():
        m = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
        if not m:
            continue
        title = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", m[1]).lower()
        slug = re.sub(r"[^\w\- ]", "", title).replace(" ", "-")
        n = counts.get(slug, 0)
        counts[slug] = n + 1
        result.add(slug if n == 0 else slug + "-" + str(n))
    return result


def inspect_links(path, content):
    records, errors = [], []
    for m in re.finditer(r"(?<!!)\[[^\]]+\]\(([^\s)]+)\)", content):
        target = m[1]
        split = urlsplit(target)
        if split.scheme or split.netloc:
            continue
        filename = unquote(split.path)
        resolved = ((REPO / path).parent / filename).resolve() if filename else (REPO / path).resolve()
        assert resolved.is_relative_to(REPO.resolve()), (path, target)
        rel = str(resolved.relative_to(REPO.resolve()))
        row = {"source": path, "target": target, "resolved_path": rel}
        if not resolved.exists():
            row["status"] = "missing"
            errors.append(row)
        elif split.fragment and resolved.suffix == ".md" and unquote(split.fragment) not in heading_ids(resolved.read_text()):
            row["status"] = "missing fragment"
            errors.append(row)
        else:
            row["status"] = "ok"
        records.append(row)
    return records, errors


def main():
    data = verify(REPO / CORE_PATH, CORE_SHA)
    assert data == verify(HERE / "frozen_core_manifest.json", CORE_SHA)
    manifest = json.loads(data)
    assert manifest["fixed_input"] == FIXED and len(manifest["files"]) == 136
    paths = [item["path"] for item in manifest["files"]]
    assert len(set(paths)) == len(paths)
    for item in manifest["files"]:
        relative = Path(item["path"])
        assert not relative.is_absolute() and ".." not in relative.parts
        verify(REPO / relative, item["sha256"], item["bytes"])
    print("CORE_FILES_BOUND", len(paths), CORE_SHA)

    r0_data = verify(HERE / "frozen_core_manifest.r0.json", R0_SHA)
    assert r0_data == verify(REPO / "audit/crim4_q_d6/integration/revisions/publication_core_r0.json", R0_SHA)
    r0 = json.loads(r0_data)
    before_map = {v["path"]: v for v in r0["files"]}
    after_map = {v["path"]: v for v in manifest["files"]}
    added = set(after_map) - set(before_map)
    assert added == {"audit/crim4_q_d6/integration/revisions/publication_core_r0.json", "audit/crim4_q_d6/integration/revisions/audit_exposure_revision.diff"}
    assert not set(before_map) - set(after_map)
    changed = [p for p in before_map if before_map[p] != after_map[p]]
    assert changed == ["audit/CRIM4_Q_D6_REVIEW.md"], changed
    assert r0["proof_bindings"] == manifest["proof_bindings"] and r0["historical_tail"] == manifest["historical_tail"]
    audit = (REPO / "audit/CRIM4_Q_D6_REVIEW.md").read_text()
    reconstructed_old_audit = replace_once(audit, NEW_EXPOSURE, OLD_EXPOSURE)
    assert digest(reconstructed_old_audit.encode()) == before_map["audit/CRIM4_Q_D6_REVIEW.md"]["sha256"]
    exposure_diff = "".join(difflib.unified_diff(reconstructed_old_audit.splitlines(True), audit.splitlines(True), fromfile="audit/CRIM4_Q_D6_REVIEW.md.before", tofile="audit/CRIM4_Q_D6_REVIEW.md.after"))
    assert exposure_diff == (REPO / "audit/crim4_q_d6/integration/revisions/audit_exposure_revision.diff").read_text()
    print("CORE_REVISION", "only role-specific audit exposure paragraph; previous core and exact diff retained")

    proof_diffs = []
    proof_records = []
    for item, transform in zip(manifest["proof_bindings"], [allowed_main, allowed_aux]):
        frozen = verify(REPO / item["frozen_path"], item["frozen_sha256"]).decode()
        published = verify(REPO / item["published_path"], item["published_sha256"]).decode()
        assert transform(frozen) == published, ("unapproved proof difference", item["published_path"])
        proof_diffs.extend(difflib.unified_diff(frozen.splitlines(True), published.splitlines(True), fromfile="frozen/" + Path(item["frozen_path"]).name, tofile=item["published_path"]))
        proof_records.append({"path": item["published_path"], "frozen_sha256": item["frozen_sha256"], "published_sha256": item["published_sha256"], "allowed_transform_matched": True})
    proof_diff = "".join(proof_diffs)
    assert proof_diff == (REPO / "audit/crim4_q_d6/proof_publication.diff").read_text()
    (HERE / "proof_publication.independent.diff").write_text(proof_diff)
    print("PROOF_BYTES", json.dumps(proof_records, sort_keys=True))

    # Copy bindings inspect bytes only; no report's mathematical code is run.
    own_manifest = json.loads(verify(REVIEW / "MATHEMATICAL_REVIEW_MANIFEST.json", OWN_MANIFEST_SHA))
    verify(REVIEW / "MATHEMATICAL_REVIEW_SEAL.json", OWN_SEAL_SHA)
    for rel, item in own_manifest["files"].items():
        original = verify(REVIEW / rel, item["sha256"], item["bytes"])
        assert original == verify(REPO / "audit/crim4_q_d6/reviewer" / rel, item["sha256"], item["bytes"])
    for name, expected in [("MATHEMATICAL_REVIEW_MANIFEST.json", OWN_MANIFEST_SHA), ("MATHEMATICAL_REVIEW_SEAL.json", OWN_SEAL_SHA)]:
        assert verify(REVIEW / name, expected) == verify(REPO / "audit/crim4_q_d6/reviewer" / name, expected)
    verifier_base = REPO / "audit/crim4_q_d6/verifier"
    verifier_seal = json.loads((verifier_base / "MATHEMATICAL_EVIDENCE_SEAL.json").read_text())
    for rel, expected in verifier_seal["files"].items():
        assert verify(verifier_base / rel, expected) == verify(WORK / "d6_verify" / rel, expected)
    author_base = REPO / "audit/crim4_q_d6/author/main"
    author_manifest = json.loads((author_base / "FROZEN_D6_MANIFEST.json").read_text())
    for rel, item in author_manifest["files"].items():
        assert verify(author_base / "frozen" / rel, item["sha256"], item["bytes"]) == verify(WORK / "d6_author/frozen" / rel, item["sha256"], item["bytes"])
    terminal_base = REPO / "audit/crim4_q_d6/author/terminal"
    terminal_manifest = json.loads((terminal_base / "FROZEN_SUPPORT_MANIFEST.json").read_text())
    for rel, expected in terminal_manifest["files_sha256"].items():
        assert verify(terminal_base / rel, expected) == verify(WORK / "d6_support_author" / rel, expected)
    accepted_reports = json.loads((REPO / "audit/crim4_q_d6/accepted_reports.json").read_text())
    for item in accepted_reports["reports"]:
        assert verify(WORK / item["path"], item["sha256"]) == verify(REPO / item["published_path"], item["sha256"])
    archive_counts = {"reviewer_manifest_entries": len(own_manifest["files"]), "reviewer_manifest_and_seal": 2, "verifier_seal_entries": len(verifier_seal["files"]), "main_author_frozen_entries": len(author_manifest["files"]), "terminal_author_frozen_entries": len(terminal_manifest["files_sha256"]), "acceptance_report_bindings": len(accepted_reports["reports"])}
    print("SEALED_COPIES_MATCH", json.dumps(archive_counts, sort_keys=True))

    handoff = verify(REPO / "HANDOFF.md", "d4e621d2ce99ae962f5827e560b74c97a27d4f3fbff10684f03849461c57706d")
    tail_size, tail_sha = manifest["historical_tail"]["bytes"], manifest["historical_tail"]["sha256"]
    assert tail_size == 17004 and digest(handoff[-tail_size:]) == tail_sha
    assert handoff[-tail_size:] == old_file("HANDOFF.md")[-tail_size:]
    handoff_text = handoff.decode()
    current_handoff = handoff_text.split("## 以下完整保留原有总交接", 1)[0]
    q_path = "research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md"
    q, old_q = (REPO / q_path).read_text(), old_file(q_path).decode()
    q_start, old_q_start = q.index("## 1. Single-spike"), old_q.index("## 1. Single-spike")
    q26 = q.index("## 26. Complete zero-gap replies")
    assert q[q_start:q26] == old_q[old_q_start:old_q.index("## 26. Research hygiene")]
    assert q[q.index("## 27. Research hygiene"):].replace("## 27. Research hygiene", "## 26. Research hygiene", 1) == old_q[old_q.index("## 26. Research hygiene"):]
    q_current = q[:q_start] + q[q26:q.index("## 27. Research hygiene")]
    parent_path = "research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md"
    parent, old_parent = (REPO / parent_path).read_text(), old_file(parent_path).decode()
    assert parent[parent.index("**Status:**"):] == old_parent[old_parent.index("**Status:**"):]
    parent_current = parent[:parent.index("**Status:**")]
    plan_path = "research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md"
    plan, old_plan = (REPO / plan_path).read_text(), old_file(plan_path).decode()
    assert plan.split("### Current Q checkpoint:", 1)[0] == old_plan.split("### Current Q checkpoint:", 1)[0]
    plan_current = "### Current Q checkpoint:" + plan.split("### Current Q checkpoint:", 1)[1]
    print("HISTORICAL_BYTES", json.dumps({"handoff_tail_bytes": tail_size, "handoff_tail_sha256": tail_sha, "Q_sections_1_to_25": "unchanged", "Q_hygiene": "heading renumber only", "original_parent_body": "unchanged", "plan_pre_checkpoint": "unchanged"}, sort_keys=True))

    # Scope comparisons use the sealed review's already accepted bookkeeping.
    expected_open = "D3,D4,D5,M23,M34,M45"
    expected_closed = "D1,D2,D6,D7,D8,D9,M12,M56,M67,M78,M89"
    flat_plan = " ".join(plan_current.split())
    flat_audit = " ".join(audit.split())
    assert expected_open in q_current and expected_closed in q_current
    assert expected_open in plan_current and expected_closed in plan_current
    assert expected_open in parent_current and expected_open in audit
    assert "D3、D4、D5、M23、M34、M45" in current_handoff
    assert "D1、D2、D6、D7、D8、D9、M12、M56、M67、M78、M89" in current_handoff
    assert "twelve" in q_current and "six still open" in q_current and "eleven" in q_current and "seven remain" in q_current
    assert "eleven closed and seven" in flat_plan and "original D7" in flat_plan
    assert "十二项" in current_handoff and "十一项闭合、七项待证" in current_handoff
    assert "remain unproved" in q_current and "exact Q=3" in q_current and "staircase" in q_current
    assert "仍未证明" in current_handoff and "父 SG=2 尚未证明" in current_handoff
    assert "parent equality" in audit and "remain open" in audit
    assert "no historical candidate attribution" in (REPO / "research/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md").read_text()
    assert "from original D5 by its local D6" in flat_audit and "D6 by its local D5" in flat_audit
    assert NEW_EXPOSURE in audit
    print("CURRENT_SCOPE", "D6 only; odd d>=5: 12 closed / 6 open; d=3: 11 closed / 7 open; D7 at d=3 remains open")

    scopes = {
        "HANDOFF.md": current_handoff,
        q_path: q_current,
        plan_path: plan_current,
        parent_path: parent_current,
        "research/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md": (REPO / "research/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md").read_text(),
        "research/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md": (REPO / "research/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md").read_text(),
        "audit/CRIM4_Q_D6_REVIEW.md": audit,
    }
    links, errors = [], []
    for path, content in scopes.items():
        found, bad = inspect_links(path, content)
        links.extend(found)
        errors.extend(bad)
    allowed_deferred = {"audit/crim4_q_d6/publication_acceptance.json"}
    assert all(x["status"] == "missing" and x["resolved_path"] in allowed_deferred for x in errors), errors
    historical_links, historical_errors = inspect_links("HANDOFF.md", handoff[-tail_size:].decode())
    print("CURRENT_LINKS", json.dumps({"checked": len(links), "deferred": errors, "historical_missing_navigation": historical_errors}, sort_keys=True))

    branch = subprocess.check_output(["git", "branch", "--show-current"], cwd=REPO, text=True).strip()
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip()
    assert branch == "crim4-staircase-sg-20261129" and head == FIXED
    changed_tracked = subprocess.check_output(["git", "diff", "--name-only"], cwd=REPO, text=True).splitlines()
    assert set(changed_tracked) == {"HANDOFF.md", q_path, parent_path, plan_path}
    observations = {"core_sha256": CORE_SHA, "bound_files": len(paths), "core_revision": {"previous_sha256": R0_SHA, "added_archive_files": sorted(added), "changed_common_files": changed}, "proof_bindings": proof_records, "copy_counts": archive_counts, "handoff_tail": manifest["historical_tail"], "current_scope": {"d_odd_ge_5": {"closed": 12, "open": expected_open.split(",")}, "d_3": {"closed": 11, "open": expected_open.split(",") + ["D7"]}, "parent_or_Q_or_staircase_escalation": False}, "current_links": links, "intentionally_deferred_links": errors, "historical_handoff_link_findings": historical_errors, "branch": branch, "head_before_publication": head, "changed_tracked_files": changed_tracked, "mathematical_programs_executed": [], "mathematical_seals_unchanged": True, "P2_common_child_label_resolved": True, "role_exposure_statement_accurate": True}
    out = HERE / "publication.observations.json"
    out.write_text(json.dumps(observations, indent=2, sort_keys=True) + "\n")
    print("OBSERVATIONS_SHA256", digest(out.read_bytes()))
    print("PUBLICATION_CORE_ACCEPTED: exact bytes, permitted diffs, sealed archive copies, current scope, and current links match.")
    print("Final publication_acceptance.json is intentionally deferred to incorporate the sealed role publication reports. No mathematics was rerun.")


if __name__ == "__main__":
    main()
