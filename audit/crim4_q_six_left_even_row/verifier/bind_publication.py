#!/usr/bin/env python3
"""Byte/diff binding only. Never imports or executes a mathematical checker."""
from __future__ import annotations
import argparse
import difflib
import hashlib
import json
import subprocess
from pathlib import Path

ENTRY_SHA="139729b69c37e2807f790ddba791dfe006c13b4cc216fd948f8211a1d7608df5"
COMMIT="9061df7a0679e423c644145caa33c061f113dff5"
ARCHIVE="audit/crim4_q_six_left_even_row/"
HISTORY_SHA="a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45"
BASE_SHA="37ebf4e32869455f82d638b4f23b77bcfad1f6b6da03e464f503fce7e89b6725"
MAIN_SHA="0f549e2229910f22a00287298286cddcde1d0e46dd41ff108fd0f2aa2f6505ba"

def sha(data):
    return hashlib.sha256(data).hexdigest()

def replace_once(text,old,new):
    assert text.count(old)==1,repr(old)
    return text.replace(old,new)

def allowed_proof_edits(base,main):
    base=replace_once(base,
        "**Status:** frozen author proof; independent review required.\n",
        "**Status:** independently reviewed short-base proof. See the\n[audit](../audit/CRIM4_Q_SIX_LEFT_EVEN_ROW_REVIEW.md) for the\nseparate Reviewer and fresh-context Verifier evidence.\n")
    base=replace_once(base,
        "| Legal moves and conjugation | `CRIM4_COMPOSITION_GAME.md`, Sections 1–2: positive-coordinate decrement, adjacent merge, final deletion, with leading-zero normalization |\n",
        "| Legal moves | `CRIM4_COMPOSITION_GAME.md`, Sections 1–2: positive-coordinate decrement, adjacent merge, final deletion, with leading-zero normalization |\n| Conjugation | Old Section 3.2 and Endpoint Section 1: reverse the canonical boundary word and exchange E/N; SG is invariant |\n")
    base=replace_once(base,
        "The companion new author checker validates only these named immediate\nmove tables, protected-end cases, explicit replies, conjugation and source\nbindings. It does not evaluate SG, recurse through game positions, sweep\nparameters, inspect a finite SG certificate, import/run the old automaton\nprogram, or invoke CI. It is author transcription evidence; independent\nreview and a fresh-context verification remain separate requirements.\n",
        "The independent Reviewer and fresh-context Verifier checked the\nnamed immediate move tables, protected-end cases, explicit replies,\nconjugations, source domains and absence of circular dependencies.\nTheir separate programs, actual results and execution records are\npreserved in the [audit](../audit/CRIM4_Q_SIX_LEFT_EVEN_ROW_REVIEW.md).\nNo SG evaluator, recursion, game-tree search, parameter sweep, old\ntest/certificate execution or CI run is used. Publication changes\nonly status, source locators and audit navigation; the frozen\nmathematical argument is preserved there without alteration.\n")
    main=replace_once(main,
        "**Status:** frozen author proof, to be reviewed together with the separately\nfrozen short base. No independent approval is claimed here.\n",
        "**Status:** independently reviewed theorem, together with the separate\nshort base. The [audit](../audit/CRIM4_Q_SIX_LEFT_EVEN_ROW_REVIEW.md)\npreserves the distinct Reviewer and fresh-context Verifier evidence.\n")
    assert main.count("Theorem 3.3")==2
    main=main.replace("Theorem 3.3","Section 3.3, Theorem 3")
    main=replace_once(main,
        "New Base is a separate frozen author object with SHA-256\n"+BASE_SHA+".\nIts proof uses only fixed old inputs and does not assume (1) or any\n",
        "The reviewed New Base input was frozen with SHA-256\n"+BASE_SHA+".\nThe audit archives that original and binds its publication-only\nstatus and source-locator edits to the current note. Its proof uses\nonly fixed old inputs and does not assume (1) or any\n")
    main=replace_once(main,
        "Complete one-step symbolic lists, affine collision equations, named\nreply identities, and conjugations are checked by the accompanying\nnew author transcription program. This program is not independent\napproval. Independent review must check the actual positive source\ndomains, the four c=0 helper bases, the separate K base, complete\nmex arguments and the acyclic dependency order. No SG evaluator,\nrecursion, game-tree search, finite parameter sweep, old test or\ncertificate execution, or CI run is used.\n",
        "The independent Reviewer and fresh-context Verifier checked complete\none-step symbolic lists, affine collisions, finite-state identities,\nnamed reply identities and conjugations. Their mathematical readings\nalso checked the actual positive source domains, four c=0 helper\nbases, separate K base, complete mex arguments and acyclic dependency\norder. The [audit](../audit/CRIM4_Q_SIX_LEFT_EVEN_ROW_REVIEW.md) records\neach role's own program, actual execution and publication binding.\nNo SG evaluator, recursion, game-tree search, finite parameter sweep,\nold test or certificate execution, or CI run is used.\n")
    return base,main

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--candidates",required=True,type=Path)
    p.add_argument("--repo",required=True,type=Path)
    p.add_argument("--math-evidence",required=True,type=Path)
    p.add_argument("--out",required=True,type=Path)
    a=p.parse_args()
    entry=a.candidates/(ARCHIVE+"publication_inputs.json")
    entry_data=entry.read_bytes()
    assert sha(entry_data)==ENTRY_SHA
    inputs=json.loads(entry_data)
    assert inputs["fixed_input_commit"]==COMMIT
    files={}
    checked=[]
    for item in inputs["files"]:
        data=(a.candidates/item["path"]).read_bytes()
        assert len(data)==item["bytes"] and sha(data)==item["sha256"],item["path"]
        files[item["path"]]=data
        checked.append({"path":item["path"],"sha256":sha(data),"bytes":len(data)})
    # Sibling evidence is hashed above and never decoded, imported or executed.
    own=[]
    for name in ["verify_even6.py","result.json","source_manifest.json","execution.txt","INDEPENDENT_VERIFICATION_REPORT.md","SHA256SUMS.txt"]:
        data=files[ARCHIVE+"verifier/"+name]
        assert data==(a.math_evidence/name).read_bytes()
        own.append(name)
    proofs=json.loads(files[ARCHIVE+"proof_bindings.json"])
    assert proofs["fixed_source_commit"]==COMMIT
    proof_diff=[]
    for item in proofs["proofs"]:
        old=files[item["frozen_path"]]
        new=files[item["published_path"]]
        assert sha(old)==item["frozen_sha256"]
        assert sha(new)==item["published_sha256"]
        proof_diff.extend(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True),fromfile=item["frozen_path"],tofile=item["published_path"]))
    proof_diff="".join(proof_diff).encode()
    assert proof_diff==files[ARCHIVE+"proof_publication.diff"]
    base=files[ARCHIVE+"frozen/base_author.md"]
    row=files[ARCHIVE+"frozen/row_author.md"]
    assert sha(base)==BASE_SHA and sha(row)==MAIN_SHA
    permitted_base,permitted_row=allowed_proof_edits(base.decode(),row.decode())
    assert permitted_base.encode()==files["research/CRIM4_Q_SIX_LEFT_EVEN_BASE.md"]
    assert permitted_row.encode()==files["research/CRIM4_Q_SIX_LEFT_EVEN_ROW.md"]
    bindings=json.loads(files[ARCHIVE+"summary_bindings.json"])
    summary_diff=[]; originals={}; notices=[]
    for item in bindings:
        path=item["path"]
        old=subprocess.check_output(["git","-C",str(a.repo),"show",COMMIT+":"+path])
        new=files[path]
        assert sha(old)==item["old_sha256"] and sha(new)==item["new_sha256"]
        originals[path]=old
        summary_diff.extend(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True),fromfile="9061df7/"+path,tofile="published/"+path))
        if path.endswith(("SIX_LEFT_BOUNDARY.md","SIX_LEFT_CENTRAL_OBSTRUCTION.md","SIX_LEFT_D3_WITNESS_REDUCTION.md","SIX_LEFT_B6_REDUCTION.md")):
            edits=[x for x in difflib.SequenceMatcher(None,old.splitlines(True),new.splitlines(True),autojunk=False).get_opcodes() if x[0]!="equal"]
            assert len(edits)==1 and edits[0][0]=="insert" and edits[0][1:3]==(1,1),(path,edits)
            notices.append({"path":path,"change":"single notice inserted immediately after unchanged title; all original bytes retained in order"})
    summary_diff="".join(summary_diff).encode()
    assert summary_diff==files[ARCHIVE+"summary_publication.diff"]
    qpath="research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md"
    oldq=originals[qpath].decode(); newq=files[qpath].decode()
    first="## 1. Single-spike notation and partition form"
    nineteen="## 19. The six-left zero-right boundary remains open (30 November 2026)"
    assert oldq[oldq.index(first):oldq.index(nineteen)]==newq[newq.index(first):newq.index(nineteen)]
    old19=oldq[oldq.index(nineteen):oldq.index("## 20. Research hygiene")]
    new19=newq[newq.index(nineteen):newq.index("## 20. The six-left even row supplies the one-witness")]
    notice="**Historical checkpoint:** Section 20 now proves X4(6,0)=1. The one-witness\nand D7's no-two condition recorded open below are closed; six other no-two\nrows remain. The earlier direct-D3/V route is retained as history.\n\n"
    assert replace_once(new19,notice,"")==old19
    assert oldq.split("## 20. Research hygiene",1)[1]==newq.split("## 21. Research hygiene",1)[1]
    planpath="research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md"
    oldplan=originals[planpath].decode(); newplan=files[planpath].decode()
    assert oldplan.split("### Current Q checkpoint:",1)[0]==newplan.split("### Current Q checkpoint:",1)[0]
    new20=newq[newq.index("## 20. The six-left even row supplies the one-witness"):newq.index("## 21. Research hygiene")]
    assert "D4,D5,D6,M12,M23,M34" in new20
    assert "None of these six exclusions follows merely from the\nnew one-witness" in new20
    assert "G(X_d(6,0))\\ge2" in new20 and "General\nQ exclusion, exact Q=3 and the staircase conclusion remain open." in new20
    assert "X5(6,0)=2 is not proved." in newplan
    audit=files["audit/CRIM4_Q_SIX_LEFT_EVEN_ROW_REVIEW.md"].decode()
    assert "None of the six exclusions is proved\nby this work." in audit
    assert "the coordinator's evidence, not part of the\nindependent mathematical reviewers' scope" in audit
    handoff=files[ARCHIVE+"HANDOFF.template.md"]
    marker="## 以下完整保留原有总交接（历史快照）".encode()
    assert handoff.count(marker)==1
    historical=handoff[handoff.index(marker):]
    oldhandoff=subprocess.check_output(["git","-C",str(a.repo),"show",COMMIT+":HANDOFF.md"])
    assert oldhandoff.count(marker)==1
    assert historical==oldhandoff[oldhandoff.index(marker):]
    assert len(historical)==17004 and sha(historical)==HISTORY_SHA
    assert handoff.count(b"__EVEN6_SHA__")==2
    assert handoff.count(b"__EVEN6_SHORT__")==1
    assert b"__EVEN6" not in historical
    hd=handoff.decode()
    assert "父局面还有六项排二未证，因此尚未证明 X5(6,0)=2" in hd
    assert "D4,D5,D6,M12,M23,M34 六项排二" in hd
    pending=[ARCHIVE+"reviewer/publication_binding.md",ARCHIVE+"verifier/publication_binding.md",ARCHIVE+"archive_manifest.json"]
    record={"status":"PASS for the frozen publication candidates; final binding/archive files still to be inserted","publication_inputs_sha256":ENTRY_SHA,"fixed_commit":COMMIT,"verified_file_count":len(checked),"files":checked,"proof_diff":{"reconstructed_equal":True,"sha256":sha(proof_diff),"bytes":len(proof_diff),"explicit_allowed_transformations_only":True},"summary_diff":{"reconstructed_equal":True,"sha256":sha(summary_diff),"bytes":len(summary_diff)},"own_mathematical_evidence_byte_identical":own,"sibling_mathematical_records":"hash only; no content decoded or consulted","historical_notes":notices,"Q_preservation":"Sections 1-18 byte-identical; Section 19 only historical notice; hygiene text unchanged after heading renumber","proof_plan_preservation":"text preceding current checkpoint byte-identical","conclusion_scope":{"new_even_row":"G(X_c(6,0))=1 for even c>=2","selected_parent":"one witness and D7 no-two closed; exact SG 2 not proved","remaining_no_two":["D4","D5","D6","M12","M23","M34"],"odd_row":"only >=2 for odd d>=3","direct_D3":"V6=1 and B6>=3 close U6 only; other five remain open","external_state":"coordinator-owned assertions, not independently fetched here"},"handoff":{"sha256":sha(handoff),"history_bytes":len(historical),"history_sha256":sha(historical),"fixed_checkpoint_history_identical":True,"allowed_future_replacements":{"__EVEN6_SHA__":2,"__EVEN6_SHORT__":1},"history_has_no_placeholder":True},"final_additions_pending":pending,"mathematical_checker_rerun":False,"candidate_or_repository_mutations":False}
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/"publication_binding.json").write_text(json.dumps(record,indent=2)+"\n")
    print(json.dumps({key:record[key] for key in ["status","publication_inputs_sha256","verified_file_count","proof_diff","summary_diff","own_mathematical_evidence_byte_identical","conclusion_scope","handoff","final_additions_pending","mathematical_checker_rerun","candidate_or_repository_mutations"]},indent=2))

if __name__=="__main__":
    main()
