from pathlib import Path
import hashlib,json,shutil,subprocess
W=Path('/workspace/scratch/e844b1884790');R=Path('/workspace/scratch/ed9e1de5dec9/open-math-research');A=R/'audit/crim4_q_d4_o_and_routes';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
p=W/'q30_integration_review';assert sha(p/'REPORT_INTEGRATION_LOGIC.md')=='c9d89fcfa5c393d627e11fa082f5b3e2b517f2b05321df48025acf6c57769fbc';assert sha(p/'SHA256SUMS.txt')=='2320fb2ec1dbadf5efa0e9943960c7c892acc8308ebb4f07e4079a7ed777201d'
for line in (p/'SHA256SUMS.txt').read_text().splitlines():
 h,f=line.split(maxsplit=1);assert sha(p/f.lstrip('*'))==h,f
shutil.copytree(p,A/'integration/reviewer',ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
p=R/'audit/CRIM4_Q_D4_O_AND_ROUTES_REVIEW.md';s=p.read_text()
s+=r'''

## 9. Final current-entry logic and independent publication handoff

The five mathematical judgments were sealed before either independent
role read the current-entry drafts. Both later logic reports accept
the final Q30, HANDOFF_CURRENT and PLAN_CURRENT bytes, with no P0/P1:

| Role | Exact report | SHA-256 |
|---|---|---|
| Reviewer | [REPORT_INTEGRATION_LOGIC](crim4_q_d4_o_and_routes/integration/reviewer/REPORT_INTEGRATION_LOGIC.md) | `c9d89fcfa5c393d627e11fa082f5b3e2b517f2b05321df48025acf6c57769fbc` |
| Fresh Verifier | [INTEGRATION_VERIFIER_REPORT](crim4_q_d4_o_and_routes/integration/verifier/INTEGRATION_VERIFIER_REPORT.md) | `22c735e636b67362ec485530286d56f0052805026ad8259234fa1a0266a45559` |

Their final targets are bound as follows:

| Current-entry fragment | SHA-256 |
|---|---|
| Q30 | `65c57a11a27b091315a07d4a48b14e00fcd591d49b598476c5f72d8fa47f45ad` |
| HANDOFF_CURRENT | `2e0c82f28c52ac8cdb1e1a16b7fe20e0e85d605b148bc10df07d5550e299c9bc` |
| PLAN_CURRENT | `e70d94dcf53de59ca27b2b9100cffa344ba56600df4aa2fdb6127936d9b6f774` |

The fresh Verifier identified one P2 phrase calling odd d>=5 a
larger domain. It was changed to the explicit parameter range;
the Verifier checked the sole byte delta without rerunning any
mathematics. The Reviewer read the final corrected PLAN only.
The earlier draft is preserved as history, not substituted for
the final target. No remaining correction is requested in either
logic verdict's scope.

Both reports explicitly limit their external checks to consistency
with supplied public/status snapshots. They do not claim a fresh
mail search, numerical SG reproduction, or final remote publication.
The root's actual service checks are recorded separately. Its last
read of PR #5's review, inline-comment and ordinary comment channels
returned three empty first pages, preserved in
[PR_FEEDBACK_CHANNELS.json](crim4_q_d4_o_and_routes/PR_FEEDBACK_CHANNELS.json).

The Reviewer also preserved an initial missing-directory rg lookup
in its own navigation record. The three actual byte-check executions
all exited 0. No SG, DFA, option table or old mathematical program
was run for this integration review.

[PUBLICATION_BINDING.json](crim4_q_d4_o_and_routes/PUBLICATION_BINDING.json)
binds the five published mathematical bodies to their exact frozen
objects and binds the three final navigation fragments to their
actual locations. It records the unchanged historical HANDOFF tail.
The independent final publication review is confined to bytes,
paths, copied evidence, old-body preservation and branch scope;
it supplies no additional mathematical acceptance. Its separately
sealed result is copied only after it has completed, under
`publication/final_check/`, and is included in the final publication
manifest rather than its own earlier input manifest.

The new commit and its actual remote tree are established only by
the ensuing expected-parent ref update and remote readback. PR #5
must remain Draft, main must remain at the recorded f82d732 ref,
and no base synchronization or merge is performed. No claim of a
future commit hash is embedded in this self-referential publication.
'''
p.write_text(s)
shutil.copy2(W/'q30_integration/freeze_publication_input.py',A/'assembly/freeze_publication_input.py')
shutil.copy2(W/'q30_publication/stage_and_plan.py',A/'assembly/stage_and_plan.py')
# Source stage plan is archived but has not yet been executed.
allowed={'HANDOFF.md','research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md','research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md','research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md','research/CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md','research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md','research/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md','research/CRIM4_Q_SIX_LEFT_V2_INTERFACE_REDUCTION.md','research/CRIM4_Q_D4_O_TERMINAL_REPLY.md','research/CRIM4_Q_D4_R_ONE_WITNESS_REDUCTION.md','research/CRIM4_Q_D4_SEND_CONDITIONAL_REDUCTION.md','research/CRIM4_Q_D4_O_TWO_REDUCTION.md','research/CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md','audit/CRIM4_Q_D4_O_AND_ROUTES_REVIEW.md'}
files=sorted(set(subprocess.check_output(['git','diff','--name-only','HEAD'],cwd=R,text=True).splitlines())|set(subprocess.check_output(['git','ls-files','--others','--exclude-standard'],cwd=R,text=True).splitlines()))
assert all(p in allowed or p.startswith('audit/crim4_q_d4_o_and_routes/') for p in files)
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()=='629f24039300527772a9952a8ee9517f85623701'
assert subprocess.check_output(['git','branch','--show-current'],cwd=R,text=True).strip()=='crim4-staircase-sg-20261129'
subprocess.run(['git','diff','--check'],cwd=R,check=True)
m=A/'PUBLICATION_INPUT_SHA256SUMS.txt';assert not m.exists();m.write_text(''.join(sha(R/p)+'  '+p+'\n' for p in files))
obj={'phase':'frozen-input-awaiting-independent-publication-byte-verdict','expected_parent':'629f24039300527772a9952a8ee9517f85623701','branch':'crim4-staircase-sg-20261129','manifest_path':str(m),'manifest_sha256':sha(m),'manifest_entries':len(files),'manifest_excludes_itself':True,'all_current_changes_covered_except_this_manifest':True,'remote_ref_update_performed':False}
(W/'q30_publication/PUBLICATION_STATE.json').write_text(json.dumps(obj,indent=2)+'\n');print(json.dumps(obj,indent=2))
