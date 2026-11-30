import json,pathlib,hashlib,shutil,datetime
p=pathlib.Path('/workspace/scratch/ed9e1de5dec9/q_d4_author')
main=p/'CRIM4_Q_ORIGINAL_D4_REDUCTION.md'
record=json.loads((p/'replies_v1.json').read_text())
with main.open('a') as f:
 f.write('\n## Appendix. Fixed accepted-source byte bindings\n\n| Source | SHA-256 |\n|---|---|\n')
 for s in record['sources']:f.write(f"| `{s['path']}` | `{s['sha256']}` |\n")
s=main.read_text().replace('The only additional positive reply identities needed by this note are the two displayed edges to B.','The only additional positive reply identities needed by the R reduction in Sections 1-5 are the two displayed edges to B.')
main.write_text(s)
frozen=p/'frozen';frozen.mkdir(exist_ok=True)
shutil.copyfile(main,frozen/main.name)
proofhash=hashlib.sha256(main.read_bytes()).hexdigest()
provenance='''# D4 main-author execution and correction provenance

Fixed input: b7084d4cd0c3bdc12126109f3278a7b51a7d896c. Author only; no independent grade is claimed.

## Actual executions

Six mathematical executions occurred: inventory_v1 through inventory_v5, then replies_v1. All six returned exit 0. Each retains its executed Python source, full stdout/stderr, numeric exit-status file and produced JSON ledger. The inventory scripts import only the author's newly written inventory_v1 helper. The old DFA source is AST-read as literal constants; it is never imported or executed. No old proof/test/certificate was run.

- inventory_v1 reconstructed H and A.
- inventory_v2 reconstructed X,Y and Bgap (label A_D2), with no positive SG assignments.
- inventory_v3 reconstructed EX,EY,Ezero and Z. Ezero's non-P first child invalidated the proposed all-P route; no assertion failure occurred because the exploratory program reported actual states instead of asserting conjectural ones.
- inventory_v4 reconstructed R, the final-deletion interface.
- inventory_v5 reconstructed K_even=(2,c,1) and L_even=(2,0,0,c,1) on the even c>=2 P/N domain. Only L receives a new positive theorem, restricted to c>=4. K is archived exploration, not a proof dependency.
- replies_v1 checked 27 specifically listed affine one-step identities, including the unproved O-to-T5 candidate as an identity only, one exact fixed OAE prefix, and byte identity of 18 accepted sources against the fixed git commit. It did not rerun any complete table, DFA classification or prior certificate.

append_proof.py and freeze_author.py are document-assembly/byte-recording programs, not new mathematics. The initial R-only text was assembled into the final manuscript before any proof was frozen. Source files retain actual current file modification metadata; individual inventory execution start timestamps were not separately recorded, and no fabricated start times are supplied.

## Prefreeze corrections and rejected hypotheses

1. An informal proposed R witness set wrongly removed A and R's drop child merely because they have SG-2 replies. This was caught while writing the first proof text and immediately corrected in a message to the parent. A move to value two excludes two, not one. The frozen Section 3 retains A and the drop child in the one-witness disjunction.
2. The initial idea to use X=(2,0,0,1,d,1) as an SG-1 target fails. Its M45 reaches L_(d+1), whose complete mex proves value one for even parameter >=4. Thus X!=1. An attempted terminal support Ezero=(2,0,0,c,0) also cannot be one: D1 reaches the old value-one (1,0,0,c,0).
3. An informal expectation that L's central predecessor was P was rejected by inventory_v5's actual state 5. The final proof uses the exact accepted odd predecessor value two, restricting L to c>=4. No false P assertion was frozen.
4. The draft citation for old (2,2,d)=1 was initially mistyped as M34 Section 4.1; source reading corrected it to Section 5.1 before freeze.
5. No Bgap value was ever accepted. Its author's five-condition frozen residual was read only after a hash match. The main manuscript supplies two additional old-value replies, reducing that residual to three. The companion bytes remain unchanged.
6. Main-author candidates EX, K_even, Z and the full X option inventory remain archived exploration. There is no general OAE positive-value preservation, no SG evaluator, recursion, game-tree expansion or parameter sweep, and no hidden positive nimber lookup.

## Incoming mathematical handoffs

Only frozen proof text was read for the companion terminal support and gap support. No author checker, transcript or success claim from those authors was used as independent certification. Frozen SHA-256 values were verified before read:

- Terminal support: 77f95920555b5e28e3b6d96ff79df5062a8610664595d820c680720df5aca7df.
- Gap support: d07d2a06fa4c053b164677d5bb51c3ca5d9579a18d6ac504b446891f5f8b063c.

The main proof and both companions still require separate Reviewer and fresh-context Verifier review before promotion.
'''
(p/'AUTHOR_PROVENANCE.md').write_text(provenance)
files=[]
for f in sorted(p.rglob('*')):
 if not f.is_file() or '__pycache__' in f.parts or f.name in ('AUTHOR_MANIFEST.json','AUTHOR_SEAL.json'):continue
 data=f.read_bytes();files.append({'path':f.relative_to(p).as_posix(),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'file_mtime_utc':datetime.datetime.fromtimestamp(f.stat().st_mtime,datetime.timezone.utc).isoformat()})
manifest={'fixed_head':'b7084d4cd0c3bdc12126109f3278a7b51a7d896c','frozen_proof':{'path':'frozen/'+main.name,'sha256':proofhash},'actual_math_execution_count':6,'all_exit_codes':[0]*6,'files':files}
(p/'AUTHOR_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
seal={'frozen_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'main_sha256':proofhash,'manifest_sha256':hashlib.sha256((p/'AUTHOR_MANIFEST.json').read_bytes()).hexdigest(),'file_count':len(files),'no_more_author_math':True}
(p/'AUTHOR_SEAL.json').write_text(json.dumps(seal,indent=2)+'\n')
print(json.dumps(seal,indent=2))
