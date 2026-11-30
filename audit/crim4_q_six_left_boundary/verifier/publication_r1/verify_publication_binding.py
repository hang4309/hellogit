#!/usr/bin/env python3
"""Publication-only byte, diff and scope binding. No mathematical rerun."""
import argparse
import difflib
import hashlib
import json
from pathlib import Path
import re
import subprocess

FIXED = "223f5a5a4ff4dbba708f4b3ad8f09a4ca261e899"
OLD = "51e8d15167099ac50de40762d6ab717c0592960a"
INPUT_HASH = "a31a5807a866dedfee81347875603b57d1447ea00596ab332b3a20d14a570bc0"
FRONT_HASH = "c1c8e27e063f86f11734ddb176a8be15f2e227f036b34978d1a3e90ec7395cf9"
HISTORY_HASH = "a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45"
MATH_FILES = {
    "verify_six_boundary.py":"add07095f1bc0201d96552060f55b32013dd5077dab8c34dad5f77b1b8ca3ba1",
    "observations.json":"a50f67602d0ef32befe39776d0b9cb9039f7f6d60ef813ae2d566242988f7f48",
    "execution.txt":"27f5476eabfda6b0430790b8d562ee6b2a4846591afd5928291e2dee2020f03e",
    "INDEPENDENT_VERIFICATION_REPORT.md":"d46dbb2f30a0498985421987fea3962a57e04cf23ad9b58be3c68527becd0608",
    "source_manifest.json":"4ad70b0374fdc85c8ec84fddf861861302f90a97afc2ae7fce2751be5c6942ae",
    "SHA256SUMS.txt":"18efb31e765f0517b4462d5dabed698ddccf6952184a13bfdfe21472bbf713a1",
}
EXPECTED_ORIGINALS = [
    "a538876ffad4c198883c27aee0e43377f08de8aed859817d99ec65e9f2c89f9c",
    "1c9378efbd829d89c4c76e3cb96419fc1c429839ec6924b211519a95276c867a",
    "977a55fd8d2c1ec51c900c4cb1869ae50a852a6875b4bebada3e42910a0826a3",
    "a758a75a5ba8894ee8f73f0480b902773afec5db73399dfdae6326063d17e058",
    "dacf79f6ff2bd17c7ac4ea6fcb8631119eb7dc7a21e87595ece876fb20efe780",
]
OBS = []

def check(name, condition, observed):
    OBS.append({"check":name,"passed":bool(condition),"observed":observed})
    if not condition:
        raise AssertionError(json.dumps(OBS[-1]))

def digest(data):
    return hashlib.sha256(data).hexdigest()

def read_bound(root, name, expected):
    data = (root/name).read_bytes()
    actual=digest(data)
    check("SHA-256 "+name,actual==expected,actual)
    return data

def git_blob(repo, commit, name):
    return subprocess.check_output(["git","-C",str(repo),"show",commit+":"+name])

def section(text,start,end):
    a=text.index(start)
    return text[a:text.index(end,a+len(start))]

def math_spans(text):
    return re.findall(r"\$\$[\s\S]*?\$\$|\$(?!\$)[^$]*?\$",text)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo",type=Path,required=True)
    p.add_argument("--candidate-root",type=Path,required=True)
    p.add_argument("--output-dir",type=Path,required=True)
    p.add_argument("--math-commit")
    p.add_argument("--handoff-file",type=Path)
    a=p.parse_args()
    root=a.candidate_root
    index=json.loads(read_bound(root,"publication_input_hashes.json",INPUT_HASH))
    inputs={name:read_bound(root,name,sha) for name,sha in index.items()}
    front_path="audit/CRIM4_Q_SIX_LEFT_BOUNDARY_REVIEW.md"
    front=read_bound(root,front_path,FRONT_HASH).decode()
    bindings=json.loads(inputs["audit/crim4_q_six_left_boundary/proof_bindings.json"])
    check("frozen input checkpoint",bindings["fixed_input_commit"]==FIXED,bindings["fixed_input_commit"])
    check("five exact original identities",[r["frozen_sha256"] for r in bindings["proofs"]]==EXPECTED_ORIGINALS,
          [r["frozen_sha256"] for r in bindings["proofs"]])
    regenerated=[]
    proof_records=[]
    for row in bindings["proofs"]:
        old=read_bound(root,row["frozen_path"],row["frozen_sha256"]).decode()
        new=read_bound(root,row["published_path"],row["published_sha256"]).decode()
        delta="".join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),
                                         fromfile=row["frozen_path"],tofile=row["published_path"]))
        regenerated.append(delta)
        check("unchanged mathematical spans "+row["published_path"],math_spans(old)==math_spans(new),
              {"span_count":len(math_spans(old)),"all_equal":math_spans(old)==math_spans(new)})
        proof_records.append({"frozen_path":row["frozen_path"],"frozen_sha256":row["frozen_sha256"],
                              "published_path":row["published_path"],"published_sha256":row["published_sha256"],
                              "independent_diff_sha256":digest(delta.encode())})
    exact_diff="".join(regenerated).encode()
    supplied=inputs["audit/crim4_q_six_left_boundary/proof_status_link_changes.diff"]
    check("exact independent promotion diff",exact_diff==supplied,
          {"sha256":digest(exact_diff),"byte_length":len(exact_diff),"byte_identical":exact_diff==supplied})

    qname="research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md"
    planname="research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md"
    q_old=git_blob(a.repo,FIXED,qname).decode()
    q_new=inputs[qname].decode()
    q_historic=git_blob(a.repo,OLD,qname).decode()
    check("Q existing sections 1 through 17 unchanged",
          section(q_old,"## 1.","## 18.")==section(q_new,"## 1.","## 18."),True)
    promotion="**Completed checkpoint:** this strip remains proved; the selected zero-right-side continuation is recorded in Section 19.\n\n"
    check("Q Section 18 unchanged except completed-status sentence",
          section(q_new,"## 18.","## 19.").replace(promotion,"")==section(q_old,"## 18.","## 19."),
          {"permitted_sentence":promotion.strip()})
    old_hygiene=q_old[q_old.index("## 19. Research hygiene"):]
    new_hygiene=q_new[q_new.index("## 20. Research hygiene"):]
    check("Q research hygiene only renumbered",new_hygiene.replace("## 20.","## 19.",1)==old_hygiene,True)
    historical_sentence="**Historical checkpoint:** this section records the completed v=4 stage; the current full-strip result and next boundary are in Section 18.\n\n"
    check("old/current Section 17 provenance distinction",
          section(q_old,"## 17.","## 18.").replace(historical_sentence,"")==section(q_historic,"## 17.","## 18."),
          {"old_whole_Q_sha256":digest(q_historic.encode()),"current_whole_Q_sha256":digest(q_old.encode()),
           "only_section_17_addition":historical_sentence.strip()})
    old_plan=git_blob(a.repo,FIXED,planname).decode()
    new_plan=inputs[planname].decode()
    check("plan pre-checkpoint content unchanged",old_plan.split("### Current Q checkpoint:")[0]==new_plan.split("### Current Q checkpoint:")[0],True)

    old_handoff=git_blob(a.repo,FIXED,"HANDOFF.md")
    handoff=inputs["HANDOFF.template.md"]
    history=handoff[-17004:]
    check("HANDOFF protected historical suffix",history==old_handoff[-17004:] and digest(history)==HISTORY_HASH,
          {"bytes":len(history),"sha256":digest(history),"equals_fixed_HEAD_suffix":history==old_handoff[-17004:]})
    check("HANDOFF exact placeholder counts",handoff.count(b"__SIX_MATH_SHA__")==2 and handoff.count(b"__SIX_MATH_SHORT__")==1,
          {"full_SHA":handoff.count(b"__SIX_MATH_SHA__"),"short_SHA":handoff.count(b"__SIX_MATH_SHORT__")})
    if a.math_commit or a.handoff_file:
        assert a.math_commit and a.handoff_file
        assert re.fullmatch(r"[0-9a-f]{40}",a.math_commit)
        resolved=subprocess.check_output(["git","-C",str(a.repo),"rev-parse","--verify",a.math_commit+"^{commit}"],text=True).strip()
        actual=a.handoff_file.read_bytes()
        expected=handoff.replace(b"__SIX_MATH_SHA__",a.math_commit.encode()).replace(b"__SIX_MATH_SHORT__",a.math_commit[:7].encode())
        check("actual HANDOFF controlled substitution",resolved==a.math_commit and actual==expected,
              {"actual_commit":resolved,"actual_handoff_sha256":digest(actual),"expected_handoff_sha256":digest(expected)})
    else:
        OBS.append({"check":"actual HANDOFF commit substitution","passed":None,
                    "observed":"not performed yet; only the pinned template and exact 2+1 replacement contract are bound"})

    for name,sha in MATH_FILES.items():
        read_bound(root,"audit/crim4_q_six_left_boundary/verifier/"+name,sha)
    scope_markers=["do **not** prove an SG-1 child", "seven remaining no-two obligations",
                   "only for zero/nonzero information", "These external checks belong to the coordinator",
                   "not a formal proof-assistant certificate", "V=1 would close only", "V!=1 would instead"]
    check("audit front preserves scope markers",all(s in front for s in scope_markers),scope_markers)
    check("audit link names exact frozen report", "verifier/INDEPENDENT_VERIFICATION_REPORT.md" in front,True)
    a.output_dir.mkdir(parents=True,exist_ok=True)
    (a.output_dir/"publication_regenerated.diff").write_bytes(exact_diff)
    summary=[]
    for name,old,new in [(qname,q_old,q_new),(planname,old_plan,new_plan),("HANDOFF.md",old_handoff.decode(),handoff.decode())]:
        summary.extend(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=FIXED+":"+name,tofile="candidate:"+name))
    (a.output_dir/"publication_summary_changes.diff").write_text("".join(summary))
    report={"status":"publication-only binding passed","fixed_source_commit":FIXED,
            "input_manifest_sha256":INPUT_HASH,"audit_front_sha256":FRONT_HASH,
            "proofs":proof_records,"checks":OBS,"mathematical_checker_rerun":False,
            "sibling_raw_evidence_read":False,"external_account_claims_independently_verified":False,
            "external_account_claims_authority":"coordinator-only; out of this binding scope"}
    (a.output_dir/"publication_binding.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"status":report["status"],"checks":len(OBS),"mathematics_rerun":False,
                      "output":str(a.output_dir/"publication_binding.json"),"handoff_actual_substitution_checked":bool(a.math_commit)},indent=2))

if __name__=="__main__":
    main()
