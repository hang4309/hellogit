#!/usr/bin/env python3
"""Publication-only R2 byte, diff and scope binding. No mathematical rerun."""
import argparse
import difflib
import hashlib
import json
from pathlib import Path
import re
import subprocess

FIXED = "223f5a5a4ff4dbba708f4b3ad8f09a4ca261e899"
OLD = "51e8d15167099ac50de40762d6ab717c0592960a"
INPUT_HASH = "de2bbf7ee94db63d38e91da0cbdf80ff447494f77287a323a82662abf37570c5"
FRONT_HASH = "c1c8e27e063f86f11734ddb176a8be15f2e227f036b34978d1a3e90ec7395cf9"
HISTORY_HASH = "a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45"
R1_FILES = {
    "publication_binding.md":"e8bb2f3343d5148d594724eb7d54a6e710a31a1d6f04b86bf16da2a7338c67b1",
    "verify_publication_binding.py":"353452a91a583c4d1762e896407448121536db33ab91276aa30ae8fffc33111c",
    "publication_binding.json":"8a063be373fe7203046d7e222b53e5f93d5463fa3a56e90b1c546790b4465d70",
    "publication_execution.txt":"cb13bac654b23ef8832a09edf4af5d7c2721aef280fecdbfc93f261d1a799b9d",
    "publication_regenerated.diff":"ca9c269142f6dba7bbdc24f7f0930ce91f758029f83fade9274800739c3e9ea7",
    "publication_summary_changes.diff":"e9a9ac8bccb0da4cb6259821f2b140580a857a87db1ecc7d058d2cdd381e8339",
    "PUBLICATION_SHA256SUMS.txt":"48eb4ad36f4e7fcc8e0ab2afb5df03ffa1f69f2facff5b48484c5c972d11b4ea",
}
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

def apply_one_file_diff(original, patch):
    source=original.splitlines(True)
    lines=patch.splitlines(True)
    result=[]
    position=0
    index=2
    while index<len(lines):
        header=re.match(r"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@",lines[index])
        assert header,lines[index]
        start=int(header.group(1))-1
        result.extend(source[position:start])
        position=start
        index+=1
        while index<len(lines) and not lines[index].startswith("@@ "):
            kind,payload=lines[index][0],lines[index][1:]
            if kind in " -":
                assert source[position]==payload
                if kind==" ":result.append(payload)
                position+=1
            elif kind=="+":result.append(payload)
            else:raise AssertionError(lines[index])
            index+=1
    result.extend(source[position:])
    return "".join(result)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo",type=Path,required=True)
    p.add_argument("--candidate-root",type=Path,required=True)
    p.add_argument("--output-dir",type=Path,required=True)
    p.add_argument("--r1-evidence",type=Path,required=True)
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

    r1_files={name:read_bound(a.r1_evidence,name,sha) for name,sha in R1_FILES.items()}
    r1_diff=r1_files["publication_regenerated.diff"].decode()
    d3_frozen="audit/crim4_q_six_left_boundary/frozen/d3_author.md"
    d3_path="research/CRIM4_Q_SIX_LEFT_D3_WITNESS_REDUCTION.md"
    start=r1_diff.index("--- "+d3_frozen+"\n")
    end=r1_diff.index("--- audit/crim4_q_six_left_boundary/frozen/b6_author.md\n",start)
    r1_d3=apply_one_file_diff((root/d3_frozen).read_text(),r1_diff[start:end])
    r2_d3=(root/d3_path).read_text()
    check("reconstruct exact R1 published D3",
          digest(r1_d3.encode())=="cd355e94004ed266009b36e93ba4303263acb713ec879dc8c8ebbb84a7967251",
          digest(r1_d3.encode()))
    r1_paragraph=("The independent checkers in the [audit](../audit/CRIM4_Q_SIX_LEFT_BOUNDARY_REVIEW.md)\n"
                  "follow the finite orbit of $EE$ after\n"
                  "the fixed initial part of that block. This computes its exact set of\n")
    r2_paragraph=("The [audit](../audit/CRIM4_Q_SIX_LEFT_BOUNDARY_REVIEW.md) records two\n"
                  "independent implementations: the fresh Verifier follows the finite orbit of\n"
                  "$EE$ after the fixed initial part of that block, while the Reviewer uses an\n"
                  "equivalent global transition-function identity. Both compute its exact set of\n")
    check("R2 only corrects one implementation-attribution paragraph",
          r1_d3.count(r1_paragraph)==1 and r2_d3==r1_d3.replace(r1_paragraph,r2_paragraph,1),
          {"old_paragraph":r1_paragraph,"new_paragraph":r2_paragraph,
           "published_R2_sha256":digest(r2_d3.encode()),"severity":"nonblocking P2 attribution correction resolved"})
    r2_delta="".join(difflib.unified_diff(r1_d3.splitlines(True),r2_d3.splitlines(True),
                                        fromfile="R1:"+d3_path,tofile="R2:"+d3_path))
    check("R1/R2 D3 mathematical spans unchanged",math_spans(r1_d3)==math_spans(r2_d3),
          {"all_equal":math_spans(r1_d3)==math_spans(r2_d3),"delta_sha256":digest(r2_delta.encode())})
    r1_report=json.loads(r1_files["publication_binding.json"])
    previous={r["published_path"]:r for r in r1_report["proofs"]}
    changed=[r["published_path"] for r in proof_records if r["published_sha256"]!=previous[r["published_path"]]["published_sha256"]]
    check("only D3 publication hash changed",changed==[d3_path],changed)
    reconstructed_bindings=json.loads(json.dumps(bindings))
    for row in reconstructed_bindings["proofs"]:
        if row["published_path"]==d3_path:
            row["published_sha256"]="cd355e94004ed266009b36e93ba4303263acb713ec879dc8c8ebbb84a7967251"
    old_binding_bytes=(json.dumps(reconstructed_bindings,indent=2)+"\n").encode()
    check("proof manifest changes only D3 publication digest",
          digest(old_binding_bytes)=="0ccd1dcfffd9fb32fe34adac6fa17a4e9fa6a6907a036adb5285b71149596e06",
          {"reconstructed_R1_sha256":digest(old_binding_bytes),
           "R2_sha256":digest(inputs["audit/crim4_q_six_left_boundary/proof_bindings.json"])})
    reconstructed_index=dict(index)
    reconstructed_index["audit/crim4_q_six_left_boundary/proof_bindings.json"]="0ccd1dcfffd9fb32fe34adac6fa17a4e9fa6a6907a036adb5285b71149596e06"
    reconstructed_index["audit/crim4_q_six_left_boundary/proof_status_link_changes.diff"]="ca9c269142f6dba7bbdc24f7f0930ce91f758029f83fade9274800739c3e9ea7"
    old_index_bytes=(json.dumps(reconstructed_index,indent=2)+"\n").encode()
    check("input manifest changes only dependent binding digests",
          digest(old_index_bytes)=="a31a5807a866dedfee81347875603b57d1447ea00596ab332b3a20d14a570bc0",
          {"reconstructed_R1_sha256":digest(old_index_bytes),"R2_sha256":INPUT_HASH})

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
    (a.output_dir/"publication_r2_delta.diff").write_text(r2_delta)
    summary=[]
    for name,old,new in [(qname,q_old,q_new),(planname,old_plan,new_plan),("HANDOFF.md",old_handoff.decode(),handoff.decode())]:
        summary.extend(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=FIXED+":"+name,tofile="candidate:"+name))
    (a.output_dir/"publication_summary_changes.diff").write_text("".join(summary))
    report={"status":"publication-only R2 binding passed","publication_revision":"R2",
            "supersedes_R1":"D3 published attribution paragraph and dependent proof/input manifest/diff digests only",
            "resolved_finding":"nonblocking P2 implementation attribution; no mathematical claim changed",
            "fixed_source_commit":FIXED,
            "input_manifest_sha256":INPUT_HASH,"audit_front_sha256":FRONT_HASH,
            "proofs":proof_records,"checks":OBS,"mathematical_checker_rerun":False,
            "sibling_raw_evidence_read":False,"external_account_claims_independently_verified":False,
            "external_account_claims_authority":"coordinator-only; out of this binding scope"}
    (a.output_dir/"publication_binding.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"status":report["status"],"checks":len(OBS),"mathematics_rerun":False,
                      "output":str(a.output_dir/"publication_binding.json"),"handoff_actual_substitution_checked":bool(a.math_commit)},indent=2))

if __name__=="__main__":
    main()
