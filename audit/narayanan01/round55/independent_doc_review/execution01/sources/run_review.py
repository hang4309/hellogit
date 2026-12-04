#!/usr/bin/env python3
"""Independent, read-only issue-28 verification; no repair source is rewritten."""
from pathlib import Path
import collections
import datetime
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
DELIVERY = HERE.parent / "issue_review"
BASE = "805145cf9ff3cce775c50da097c60a4ea063ccda"
R49 = "research/NARAYANAN_01_ROUND49.md"
R50 = "research/NARAYANAN_01_ROUND50.md"
R48 = "audit/narayanan01/round48/lean_implementation/IMPLEMENTER_REPORT.md"
# Independently transcribed from the issue body, not imported from its builder.
LISTED = {
    R49: [(99,"minus67"),(175,"while8"),(179,"possibilities12,23,34"),(250,"conflicting10-partner"),
          (313,"Roots7,6,8"),(321,"triple4-5-7"),(332,"endpoint5"),(333,"indexj"),(372,"deleting45"),
          (373,"deleting57"),(762,"use20"),(813,"edge68"),(909,"Vertex0"),(926,"borrows45"),
          (926,"retains6-10"),(926,"neighbor7"),(931,"borrows57"),(931,"retains6-10"),
          (931,"neighbor4"),(933,"between4"),(961,"block45"),(961,"block57"),(975,"lengthN"),(980,"misses5")],
    R50: [(113,"edge04"),(123,"minus67"),(183,"Root10"),(226,"Root10"),(362,"Root10"),(411,"Root10"),
          (224,"actual79"),(226,"If7"),(226,"indexz"),(226,"most3w_R"),(236,"mostc"),(240,"both4"),
          (296,"pair68"),(313,"sizeN"),(314,"sizeN"),(337,"not30"),(362,"Borrowing56"),
          (364,"replaces10"),(376,"lengthN"),(379,"lengthN"),(381,"whether0"),(402,"evenN"),
          (487,"coefficient1"),(489,"coefficient1"),(487,"coarse2c"),(496,"unintended04")],
    R48: [(40,"versus57"),(40,"versus79"),(40,"versus0-10")],
}
EXTRA = {R49:[(332,"Root9")],R50:[(488,"The3c/2"),(500,"correct18-edge")],R48:[]}
PREFIX = {"indexj":"index","indexz":"index","mostc":"most","sizeN":"size","lengthN":"length","evenN":"even"}

def sha(b): return hashlib.sha256(b).hexdigest()
def write(p,value): p.open("x").write(json.dumps(value,ensure_ascii=False,indent=2)+"\n")

def main():
    out = HERE / "execution01"
    out.mkdir(exist_ok=False)
    snapshots = out / "sources"
    snapshots.mkdir()
    for name in ["prose_spacing_lint.py","test_prose_spacing_lint.py","issue28_exact_before_after.json","README.md","raw/issue_28.json"]:
        dest=snapshots/name
        dest.parent.mkdir(exist_ok=True,parents=True)
        dest.write_bytes((DELIVERY/name).read_bytes())
    shutil.copyfile(__file__,snapshots/"run_review.py")
    assertions=[]
    commands=[]
    result={"role":"independent verifier; implementation sources not changed", "started_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"assertions":assertions,"commands":commands}
    def check(name,condition,observed):
        assertions.append({"name":name,"passed":bool(condition),"observed":observed})
        print(json.dumps(assertions[-1],ensure_ascii=False),flush=True)
        if not condition: raise AssertionError(name)
    def run(name,argv):
        r=subprocess.run(argv,cwd=ROOT,capture_output=True,env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1"))
        (out/(name+".stdout.txt")).write_bytes(r.stdout)
        (out/(name+".stderr.txt")).write_bytes(r.stderr)
        record={"argv":argv,"cwd":str(ROOT),"returncode":r.returncode,"stdout_sha256":sha(r.stdout),"stderr_sha256":sha(r.stderr)}
        write(out/(name+".command.json"),record)
        commands.append(record)
        return r
    try:
        check("seal_digest",sha((DELIVERY/"SHA256SUMS.txt").read_bytes())=="e8057c21886a63bf8d9f0701cd20c8bff6f93754108ef19c59356a2c57feeff2",sha((DELIVERY/"SHA256SUMS.txt").read_bytes()))
        seal=run("00_seal",["sha256sum","-c",str((DELIVERY/"SHA256SUMS.txt").relative_to(ROOT))])
        check("all_34_sealed_files",seal.returncode==0 and len(seal.stdout.splitlines())==34,{"exit":seal.returncode,"files":len(seal.stdout.splitlines())})
        manifest=json.loads((DELIVERY/"issue28_exact_before_after.json").read_text())
        observed=collections.Counter((r["path"],r["baseline_line"],r["before_token"]) for r in manifest["occurrences"] if r["listed_in_issue"])
        wanted=collections.Counter((p,n,t) for p,rows in LISTED.items() for n,t in rows)
        check("exact_53_independently_transcribed_issue_locations",observed==wanted and sum(wanted.values())==53,{"count":sum(wanted.values()),"per_file":{p:len(rows) for p,rows in LISTED.items()}})
        extras=collections.Counter((r["path"],r["baseline_line"],r["before_token"]) for r in manifest["occurrences"] if not r["listed_in_issue"])
        extra_wanted=collections.Counter((p,n,t) for p,rows in EXTRA.items() for n,t in rows)
        check("exact_three_additional_locations",extras==extra_wanted,list(extras.elements()))
        check("baseline_commit_exact",manifest["baseline_commit"]==BASE,manifest["baseline_commit"])
        source_summary=[]
        for i,path in enumerate(LISTED):
            proc=run(f"01_baseline_{i}",["git","show",BASE+":"+path])
            check("baseline_blob_"+path,proc.returncode==0,{"sha256":sha(proc.stdout)})
            before=proc.stdout
            snapshot_name={R49:"round49.txt",R50:"round50.txt",R48:"round48_report.txt"}[path]
            check("baseline_snapshot_"+path,(DELIVERY/"baseline_sources"/snapshot_name).read_bytes()==before,sha(before))
            original=before.decode().splitlines(keepends=True)
            expected=original.copy()
            for n,token in LISTED[path]+EXTRA[path]:
                line=original[n-1]
                rec=next(r for r in manifest["occurrences"] if (r["path"],r["baseline_line"],r["before_token"])==(path,n,token))
                prefix=PREFIX.get(token)
                if prefix is None:
                    prefix=token[:next(i for i,c in enumerate(token) if c.isdigit())]
                fixed=prefix+" "+token[len(prefix):]
                location_ok=line.count(token)==1 and rec["baseline_column"]==line.index(token)+1 and rec["before_line"]==line.rstrip("\n") and rec["read_as"]==fixed
                check("baseline_location_"+rec["id"],location_ok,{"path":path,"line":n,"column":rec["baseline_column"],"token":token,"replacement":fixed})
                expected[n-1]=expected[n-1].replace(token,fixed,1)
            expected_bytes=before if path==R48 else "".join(expected).encode()
            current=(ROOT/path).read_bytes()
            check("exact_space_insertions_"+path,current==expected_bytes,{"before_sha256":sha(before),"current_sha256":sha(current),"inserted_byte_count":len(current)-len(before),"spaces_removed_equal":current.replace(b" ",b"")==before.replace(b" ",b"")})
            if path==R48:
                check("frozen_R48_original_bytes",current==before and sha(current)=="a27350d4100e6ee9b63c1251cb37e216b23819ed4e3835d618cf664667bf3d49",sha(current))
            source_summary.append({"path":path,"before_sha256":sha(before),"current_sha256":sha(current),"delta_bytes":len(current)-len(before)})
        result["source_summary"]=source_summary
        tests=run("02_public_tests",[sys.executable,str(DELIVERY/"test_prose_spacing_lint.py")])
        check("thirteen_public_tests_executed",tests.returncode==0 and b"Ran 13 tests" in tests.stderr,{"returncode":tests.returncode,"stderr":tests.stderr.decode()})
        exact=run("03_exact_gate",[sys.executable,str(DELIVERY/"prose_spacing_lint.py")])
        data=json.loads(exact.stdout)
        check("exact_gate_observations",exact.returncode==0 and data["listed_baseline_detected"]==53 and data["additional_baseline_detected"]==3 and not data["unresolved"] and not data["stale_exceptions"],{k:data[k] for k in ["listed_baseline_detected","additional_baseline_detected","unresolved","stale_exceptions"]})
        selected=run("04_selected_prose",[sys.executable,str(DELIVERY/"prose_spacing_lint.py"),"--check-prose",R49,R50,R48])
        data=json.loads(selected.stdout)
        check("selected_prose_observations",selected.returncode==0 and not data["unresolved_prose"] and not data["review_candidates"] and not data["broken_frozen_exceptions"] and len(data["bound_frozen_exceptions_used"])==3,data)
        sys.dont_write_bytecode=True
        module_spec=importlib.util.spec_from_file_location("r55_independent_lint",DELIVERY/"prose_spacing_lint.py")
        lint=importlib.util.module_from_spec(module_spec)
        module_spec.loader.exec_module(lint)
        controls=[
            ("generic_word_numeric","backtracking271",["unclassified-candidate"]),
            ("reviewed_word_numeric","degree14",["prose-candidate"]),
            ("reviewed_word_variable","weightw",["prose-candidate"]),
            ("valid_identifiers","round55 beta37 Fin27",["recognized-identifier"]*3),
            ("normal_words","index length coefficient evening",[]),
            ("graph_and_indices",r"C6 K8 x_71 Q2 alpha_4",[]),
            ("inline_code_and_live_prose","`degree14` degree14",["code-context-candidate","prose-candidate"]),
            ("path_does_not_mask_following_word","./data/degree14.md degree14",["identifier-context","prose-candidate"]),
            ("fenced_code","~~~\ndegree14\n~~~\ndegree14",["code-context-candidate","prose-candidate"]),
            ("unreviewed_variable_suffix_documented_limit","valuationq",[]),
        ]
        for name,text,expected in controls:
            hits=lint.scan_text(text)
            actual=[h["classification"] for h in hits]
            check("independent_control_"+name,actual==expected,{"input":text,"expected":expected,"actual":actual,"tokens":[h["token"] for h in hits]})
        frozen=next(r for r in manifest["occurrences"] if r["path"]==R48)
        raw=(ROOT/R48).read_bytes()
        for name,mutant,wanted in [("original_frozen_accepted",raw,True),("unrelated_frozen_byte_change_rejected",raw.replace(b"#",b"##",1),False),("single_join_repaired_frozen_rejected",raw.replace(b"versus79",b"versus 79"),False),("frozen_last_byte_removed_rejected",raw[:-1],False)]:
            accepted=lint.frozen_exception_valid(mutant,frozen)
            check("independent_control_"+name,accepted==wanted,{"sha256":sha(mutant),"accepted":accepted,"expected":wanted})
        with tempfile.TemporaryDirectory(prefix="r55-independent-copy-") as tmp:
            copied=Path(tmp)
            lint.ROOT=copied
            (copied/"probe.md").write_text("backtracking271\n")
            data=lint.check_prose_files(["probe.md"])
            check("generic_candidate_is_review_not_error",len(data["review_candidates"])==1 and not data["unresolved_prose"],data)
            (copied/"probe.md").write_text("degree14\n")
            data=lint.check_prose_files(["probe.md"])
            check("reviewed_candidate_is_selected_prose_error",len(data["unresolved_prose"])==1 and not data["review_candidates"],data)
            p=copied/R48
            p.parent.mkdir(parents=True)
            p.write_bytes(raw.replace(b"versus57",b"versus 57"))
            data=lint.check_prose_files([R48])
            check("selected_gate_rejects_three_stale_frozen_bindings",len(data["broken_frozen_exceptions"])==3,data)
        compact=json.loads((DELIVERY/"repository_candidates_compact.json").read_text())
        check("inventory_scope_is_honest",compact["claims_no_other_defects"] is False and compact["classification_counts"]["unclassified-candidate"]>0 and compact["classification_counts"]["prose-candidate"]>0,{"scope":compact["scope"],"classification_counts":compact["classification_counts"],"candidate_count":compact["candidate_count"],"claims_no_other_defects":compact["claims_no_other_defects"]})
        seal_after=run("05_seal_after",["sha256sum","-c",str((DELIVERY/"SHA256SUMS.txt").relative_to(ROOT))])
        check("delivery_unchanged_after_tests",seal_after.returncode==0,{"returncode":seal_after.returncode,"verified_files":len(seal_after.stdout.splitlines())})
        result["passed"]=True
    except Exception as exc:
        result["passed"]=False
        result["exception"]=repr(exc)
        raise
    finally:
        result["completed_utc"]=datetime.datetime.now(datetime.timezone.utc).isoformat()
        result["assertion_count"]=len(assertions)
        write(out/"receipt.json",result)
    return 0

if __name__=="__main__":
    raise SystemExit(main())
