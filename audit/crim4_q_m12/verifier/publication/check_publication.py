#!/usr/bin/env python3
"""Byte and publication-scope checks only. Never runs any mathematical checker."""
import argparse
import difflib
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit


MANIFEST_HASH = "3a06c6f57846041440f21a492625922d78f0e7e401600a0726258704688bc368"
BASE = "bbcba53eadbdbf393d2c3e1cd2e00e1507aeb28d"
MATH = "e3bf7bd655826ed87601ad3cf81e2b456bc33f2b"
TAIL_HASH = "a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45"
ODD_HASH = "888f2966b824ba75629cf66b0891e5b708a7f8407c1066cfff0d95af8ab8c6d7"
EVEN_HASH = "6047b19b2715336034040bc99fff6516266c0dcef9e43e03f6d9119320d025c3"
OWN_REPORT_HASH = "fac021789c1dbc429cdede6e17fbf89482c561ea60dd1c873eeb1090ec5a6ad3"
SUMMARY_PATHS = ["HANDOFF.md", "research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md",
                 "research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md",
                 "research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md",
                 "research/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md"]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def git(repo, *args):
    return subprocess.check_output(["git", *args], cwd=repo)


def require(text, fragments, label):
    for fragment in fragments:
        assert fragment in text, (label, fragment)


def slug(heading):
    heading = re.sub(r"`([^`]+)`", r"\1", heading).lower()
    return re.sub(r"[^\w\- ]", "", heading).replace(" ", "-")


def check_links(repo, path, text):
    checked = []
    for label, target in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", text):
        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc:
            continue
        destination = ((repo/path).parent / unquote(parsed.path)).resolve() if parsed.path else (repo/path).resolve()
        assert destination.is_relative_to(repo.resolve()), (path, target)
        assert destination.is_file(), ("missing relative link", path, target)
        if parsed.fragment:
            headings = re.findall(r"^#{1,6}\s+(.+)$", destination.read_text(), flags=re.M)
            anchors = {slug(h.strip()) for h in headings}
            assert unquote(parsed.fragment) in anchors, ("missing anchor", path, target)
        checked.append({"source":path,"label":label,"target":target})
    return checked


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True, type=Path)
    parser.add_argument("--own-evidence", required=True, type=Path)
    parser.add_argument("--odd-original", required=True, type=Path)
    parser.add_argument("--even-original", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    repo = args.repo.resolve()
    manifest_path = "audit/crim4_q_m12/publication_core_manifest.json"
    raw_manifest = (repo/manifest_path).read_bytes()
    assert digest(raw_manifest) == MANIFEST_HASH
    # Only decode/read the manifest after its exact supplied hash matched.
    manifest = json.loads(raw_manifest)
    assert manifest["base_commit"] == BASE and manifest["fixed_mathematical_input"] == MATH
    assert manifest["scope"] == "Publication identity and summary consistency only; no mathematical rerun"
    assert len(manifest["files"]) == 50
    assert git(repo,"rev-parse","HEAD").decode().strip() == BASE

    bound = {}
    for item in manifest["files"]:
        path = item["path"]
        assert path not in bound and not Path(path).is_absolute() and ".." not in Path(path).parts
        data = (repo/path).read_bytes()
        assert len(data) == item["bytes"] and digest(data) == item["sha256"], path
        bound[path] = item
    print("CORE_MANIFEST", json.dumps({"sha256":MANIFEST_HASH,"base":BASE,"bound_files":len(bound)}))
    for item in manifest["files"]:
        print("BOUND_FILE",json.dumps(item))

    # Opaque bytes only: compare all own archived evidence to the sealed local originals.
    own_prefix = "audit/crim4_q_m12/verifier/"
    own_files = []
    for path in bound:
        if path.startswith(own_prefix):
            name = path[len(own_prefix):]
            original = args.own_evidence/name
            assert original.is_file() and (repo/path).read_bytes() == original.read_bytes(), path
            own_files.append(name)
    assert len(own_files) == 10
    assert digest((repo/(own_prefix+"INDEPENDENT_VERIFICATION_REPORT.md")).read_bytes()) == OWN_REPORT_HASH
    for line in (repo/(own_prefix+"SHA256SUMS.txt")).read_text().splitlines():
        expected, name = line.split("  ",1)
        assert digest((repo/own_prefix/name).read_bytes()) == expected
    print("OWN_ARCHIVE_IDENTICAL",json.dumps(own_files))

    proof_bindings = json.loads((repo/"audit/crim4_q_m12/proof_bindings.json").read_bytes())
    assert len(proof_bindings) == 2
    expected_proofs = {
        "CRIM4_Q_SIX_LEFT_M12_ODD_SUPPORT.md": (ODD_HASH,args.odd_original,
            "**Status:** author candidate, requiring independent mathematical review.\n"),
        "CRIM4_Q_M12_EVEN_TERMINAL_SUPPORT.md": (EVEN_HASH,args.even_original,
            "**Status:** author candidate, requiring independent review before use.\n"),
    }
    new_status = ("**Status:** independently reviewed for the stated domains. See the\n"
                  "[M12 review record](../audit/CRIM4_Q_M12_REVIEW.md) for the separate\n"
                  "Reviewer and fresh-context Verifier evidence. Review requirements\n"
                  "in the preserved author body below have been met for this scope.\n")
    actual_diff = ""
    proofs = []
    for binding in proof_bindings:
        frozen = (repo/binding["frozen_path"]).read_bytes()
        published = (repo/binding["published_path"]).read_bytes()
        name = Path(binding["published_path"]).name
        expected, original, old_status = expected_proofs[name]
        assert digest(frozen) == binding["frozen_sha256"] == expected
        assert frozen == original.read_bytes()
        assert digest(published) == binding["published_sha256"]
        text = frozen.decode()
        assert text.count(old_status) == 1
        assert text.replace(old_status,new_status,1).encode() == published
        actual_diff += "".join(difflib.unified_diff(text.splitlines(True),published.decode().splitlines(True),
                         fromfile="frozen/"+name,tofile="research/"+name))
        proofs.append({"name":name,"frozen_sha256":digest(frozen),"published_sha256":digest(published),
                       "only_difference":"exact four-line status and review-navigation replacement"})
    assert actual_diff.encode() == (repo/"audit/crim4_q_m12/proof_publication.diff").read_bytes()
    print("FROZEN_AND_PUBLISHED_PROOFS",json.dumps(proofs))

    # Historical tail and preceding correction commit are bound as bytes.
    handoff = (repo/"HANDOFF.md").read_bytes()
    base_handoff = git(repo,"show",BASE+":HANDOFF.md")
    frozen_correction = (repo/"audit/crim4_q_m12/handoff_correction_frozen.md").read_bytes()
    assert base_handoff == frozen_correction
    assert digest(handoff[-17004:]) == TAIL_HASH
    assert handoff[-17004:] == base_handoff[-17004:] == frozen_correction[-17004:]
    assert manifest["historical_tail"] == {"bytes":17004,"sha256":TAIL_HASH}
    assert handoff[-17004:].startswith("## 以下完整保留原有总交接（历史快照）".encode())
    assert git(repo,"diff","--name-only",MATH,BASE).decode().splitlines() == ["HANDOFF.md"]
    print("HISTORICAL_TAIL",json.dumps({"bytes":17004,"sha256":TAIL_HASH,"same_as_base":True,
                                        "base_equals_correction_snapshot":True}))

    qpath = "research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md"
    q = (repo/qpath).read_text()
    old_q = git(repo,"show",BASE+":"+qpath).decode()
    old_start = old_q.index("## 1. Single-spike notation and partition form")
    new_start = q.index("## 1. Single-spike notation and partition form")
    old_hygiene = old_q.index("## 24. Research hygiene")
    new_section = q.index("## 24. Odd terminal support closes original M12 (30 November 2026)")
    new_hygiene = q.index("## 25. Research hygiene")
    assert old_q[old_start:old_hygiene] == q[new_start:new_section]
    assert old_q[old_hygiene:].replace("## 24. Research hygiene","## 25. Research hygiene",1) == q[new_hygiene:]
    plan_path = "research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md"
    plan = (repo/plan_path).read_text()
    old_plan = git(repo,"show",BASE+":"+plan_path).decode()
    assert plan.split("### Current Q checkpoint:",1)[0] == old_plan.split("### Current Q checkpoint:",1)[0]
    current_plan = plan[plan.index("### Current Q checkpoint:"):]
    current_root = handoff[:-17004].decode()
    current_q = q[new_section:new_hygiene]
    current_q_header = q[:new_start]
    current_nav = {}
    for path in SUMMARY_PATHS[-2:]:
        old = git(repo,"show",BASE+":"+path).decode()
        new = (repo/path).read_text()
        assert new.split("**Status:**",1)[1] == old.split("**Status:**",1)[1]
        assert new.splitlines()[0] == old.splitlines()[0]
        header = new.split("**Status:**",1)[0]
        assert "**Current update:**" in header
        current_nav[path] = header
    raw_diff = git(repo,"diff",BASE,"--",*SUMMARY_PATHS)
    assert raw_diff == (repo/"audit/crim4_q_m12/summary_publication.diff").read_bytes()
    assert set(git(repo,"diff","--name-only",BASE).decode().splitlines()) == set(SUMMARY_PATHS)
    print("HISTORICAL_BODY_PRESERVATION",json.dumps({"Q_sections_1_to_23":True,"Q_hygiene_body":True,
          "plan_before_current_checkpoint":True,"two_older_proof_bodies":True,"summary_diff_exact":True}))

    # Compare current summaries to the already sealed verdict; no theorem is recalculated.
    require(current_root,["G(2,1^4,d)=1", "所有奇 d>=3", "域均为偶 c>=0", "M12=1",
        "D1、D2、D7、D9、M12、M56、M67、M78、M89", "D3、D4、D5、D6、D8、M23、M34、M45",
        "d=3 有九项闭合、九项待证", "超出旧 c>=4 域", "未指定 T_d 的精确值",
        "父局面的 SG=2、一般 Q 排二、精确 Q=3 和阶梯结论仍未证明", "17 操作、16 个不同后继账"],"root HANDOFF")
    require(current_q,["for every odd d>=3",r"G(A_c)=G(M_c)=G(C_c)=1",r"(c\ge0\text{ even})",
        "No exact value of T_d", "D1,D2,D7,D9,M12,M56,M67,M78,M89",
        "D3,D4,D5,D6,D8,M23,M34,M45", "At d=3 the new M12 closure still applies",
        "does not: it requires even c=d-1>=4", "nine closed\nand nine open rows",
        "X5(6,2)=2 is still unproved", "No central c=2 extension is claimed"],"Q Section 24")
    require(current_q_header,["Section 24", "ten closed exclusions of 2 and eight still open",
        "D7 still requires odd d>=5", "Sections 7–23 retain earlier checkpoint descriptions"],"Q current header")
    require(current_plan,["all even c>=0", "every odd d>=3", "G(T_d)!=1",
        "D1,D2,D7,D9,M12,M56,M67,M78,M89", "D3,D4,D5,D6,D8,M23,M34,M45",
        "At d=3 retain D7", "even c>=4", "parent equality, general Q!=2, exact Q=3 and the staircase\nconclusion remain open"],"current plan")
    ledger_nav = current_nav["research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md"]
    require(ledger_nav,["historical eight-closed-row ledger", "D7 for odd d>=5 and M12 for odd d>=3",
        "ten closed exclusions and eight open; at d=3 D7"],"original ledger navigation")
    merge_nav = current_nav["research/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md"]
    require(merge_nav,["G(2,1^4,d)=1 for odd d>=3", "G(L_d)=1", "historical checkpoint",
        "I_d=1 has independently been refuted"],"first-merge navigation")
    print("CURRENT_SCOPE_MATCHES_SEALED_VERDICT",json.dumps({"even_helpers":"c >= 0, even",
          "W_T_L_M12":"d >= 3, odd","D7":"d >= 5, odd", "d_ge5_open":["D3","D4","D5","D6","D8","M23","M34","M45"],
          "d3_additional_open":"D7", "exact_parent_Q_staircase":"unproved"}))

    # Read only role verdict/binding/receipt metadata, not other checker logic.
    accept = json.loads((repo/"audit/crim4_q_m12/accepted_reports.json").read_bytes())
    assert accept["fixed_mathematical_input"] == MATH
    assert accept["reviewer_accepts"] is True and accept["fresh_verifier_accepts"] is True
    for record in accept["reports"]:
        assert digest((repo/record["archived_path"]).read_bytes()) == record["sha256"]
    reviewer_header = "\n".join((repo/"audit/crim4_q_m12/reviewer/INDEPENDENT_MATHEMATICAL_REVIEW.md").read_text().splitlines()[:12])
    assert "**ACCEPT** both frozen manuscripts" in reviewer_header
    require(reviewer_header,[MATH,ODD_HASH,EVEN_HASH],"reviewer verdict metadata")
    reviewer_dir = repo/"audit/crim4_q_m12/reviewer"
    receipt = json.loads((reviewer_dir/"mathematical_review_v1.execution.json").read_bytes())
    assert receipt["returncode"] == 0
    assert (reviewer_dir/"mathematical_review_v1.exit.txt").read_text().strip() == "0"
    assert receipt["script_sha256"] == digest((reviewer_dir/"review_m12_symbolic.py").read_bytes())
    assert receipt["stdout_sha256"] == digest((reviewer_dir/"mathematical_review_v1.jsonl").read_bytes())
    assert receipt["stderr_sha256"] == digest(b"")
    assert (reviewer_dir/"mathematical_review_v1.stderr.txt").read_bytes() == b""
    own_receipt = json.loads((repo/(own_prefix+"run_01.receipt.json")).read_bytes())
    assert own_receipt["exit_code"] == 0
    assert own_receipt["script_sha256"] == digest((repo/(own_prefix+"verify_m12.py")).read_bytes())
    assert own_receipt["stdout_sha256"] == digest((repo/(own_prefix+"run_01.stdout.txt")).read_bytes())
    assert own_receipt["stderr_sha256"] == digest(b"")
    print("ROLE_ACCEPTANCE_METADATA",json.dumps({"both_accept":True,"both_exit":0,"both_stderr_empty":True,
                                              "other_checker_read_as":"opaque hash bytes only"}))

    audit_path = "audit/CRIM4_Q_M12_REVIEW.md"
    audit = (repo/audit_path).read_text()
    require(audit,["not a Lean formalization or human peer-review endorsement", "At d=3, D7",
        "No exact value of T_d", "two mathematical executions finished with process exit\n0 and empty stderr"],"audit scope")
    external = json.loads((repo/"audit/crim4_q_m12/external_status.json").read_bytes())
    assert external["pr"]["state"] == "open" and external["pr"]["draft"] is True and external["pr"]["merged"] is False
    assert external["main"] == "f82d7321cad795548e12c22adcfe503092250e91"
    assert external["latest_branch_workflow"]["id"] == 46291772192
    assert external["latest_branch_workflow"]["head"].startswith("6316eec")
    assert external["mail_scope"]["work_mailbox_accessed"] is False
    assert external["mail_scope"]["outgoing_messages_sent"] is False
    assert external["pr_comments_count"] == 0
    print("EXTERNAL_SCOPE",json.dumps({"checked":"publication descriptions consistent with supplied dated snapshot",
          "snapshot_utc":external["checked_at_utc"],"live_services_rechecked":False}))

    # All current relative navigation, including Section 24 anchors.
    link_sections = {"HANDOFF.md":current_root, qpath:current_q_header+current_q,
                     plan_path:current_plan, audit_path:audit, **current_nav}
    for binding in proof_bindings:
        link_sections[binding["published_path"]] = (repo/binding["published_path"]).read_text()
    links = []
    for path, text in link_sections.items():
        links.extend(check_links(repo,path,text))
    print("RELATIVE_LINKS",json.dumps({"checked_count":len(links),"links":links},ensure_ascii=False))

    result = {"manifest_sha256":MANIFEST_HASH,"bound_files":len(bound),"proof_bindings":proofs,
              "own_archive_files":own_files,"historical_tail":{"bytes":17004,"sha256":TAIL_HASH},
              "historical_mathematical_bodies_preserved":True,"summaries_match_sealed_scope":True,
              "relative_links_checked":links,"external_snapshot_only":external["checked_at_utc"],
              "mathematical_checkers_executed":0,"verdict":"accept publication core; no detected byte/scope defect"}
    args.output.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    print("VERDICT: publication byte/scope checks passed; mathematical checkers executed = 0.")


if __name__ == "__main__":
    main()
