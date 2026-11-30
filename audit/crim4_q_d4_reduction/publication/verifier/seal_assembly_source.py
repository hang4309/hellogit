from pathlib import Path
import hashlib,json,os,shutil
ROOT=Path('/workspace/scratch/ed9e1de5dec9/q_d4_fresh_verification');WORK=ROOT/'publication_work'
REPO=ROOT.parent/'open-math-research';DEST=ROOT/'sealed_publication'
assert not DEST.exists(),'Never replace a publication seal.'
DEST.mkdir()
evidence=json.loads((WORK/'runs/run-008/publication_evidence.json').read_text())
assert len(evidence['checks'])==3937 and all(x['passed'] for x in evidence['checks'])
core=(REPO/'audit/crim4_q_d4_reduction/publication_core_manifest.json').read_bytes()
assert hashlib.sha256(core).hexdigest()=='cd5debae91965ee486f6aef571bb33fc978e60192731b48f262246f7701a979b'
(DEST/'BOUND_CORE_MANIFEST.json').write_bytes(core)
(DEST/'PUBLICATION_EVIDENCE.json').write_text(json.dumps(evidence,indent=2,ensure_ascii=False)+'\n')
index=[]
for i in range(1,9):
 name=f'run-{i:03d}';src=WORK/'runs'/name;shutil.copytree(src,DEST/'runs'/name)
 status=json.loads((src/'status.json').read_text())
 assert hashlib.sha256((src/'executed_source.py').read_bytes()).hexdigest()==status['source_sha256']
 index.append({'run':name,'exit_status':status['exit_status'],'source_sha256':status['source_sha256'],
  'stdout_bytes':(src/'stdout.txt').stat().st_size,'stderr_bytes':(src/'stderr.txt').stat().st_size,
  'source_original':status['source_original']})
assert [(x['run'],x['exit_status']) for x in index if x['exit_status']] == [('run-004',1),('run-006',1)]
(DEST/'EXECUTION_INDEX.json').write_text(json.dumps(index,indent=2)+'\n')
binding={'phase':'publication only, after mathematical seal','fixed_head':evidence['core']['fixed_head'],
 'core_manifest_sha256':evidence['core']['sha256'],'core_files':466,'core_bytes':5707813,
 'math_manifest_sha256':'36968f351040c15a33526564519744046a3154b0a395b14fe3151df3ece74665',
 'math_report_sha256':'2a10bc331c5e712703bc01b83f0e202501bd8d3deebfdf389a9cc651ea8fdd54',
 'accepted_scope':'Frozen core bytes and accurately scoped current summaries; no mathematics rerun.',
 'permitted_post_core_paths':json.loads(core)['declared_post_core_supplement_paths'],
 'future_supplement_rule':'Core manifest and every listed core file must remain byte-identical; future supplements are not attested until their own final readback.',
 'repository_modified':False,'publication_performed':False}
(DEST/'PUBLICATION_BINDING.json').write_text(json.dumps(binding,indent=2)+'\n')
shutil.copy2(Path(__file__),DEST/'seal_assembly_source.py')
report=r'''# Independent publication byte and scope verification

## Verdict

**ACCEPT the frozen publication core for its stated scope. P0: 0. P1: 0.**
This is a publication-only decision made after the mathematical judgment was
sealed. No mathematical checker was rerun, no theorem was reproved, and no
repository file was modified. Nothing was committed, pushed or published by
this verifier.

The fixed original repository HEAD is
`b7084d4cd0c3bdc12126109f3278a7b51a7d896c`.
The bound core manifest is
`audit/crim4_q_d4_reduction/publication_core_manifest.json`, SHA-256
`cd5debae91965ee486f6aef571bb33fc978e60192731b48f262246f7701a979b`.
All **466 listed core files / 5,707,813 bytes** match that manifest exactly.
The manifest file itself is additional to those totals.

The prior mathematical report remains SHA-256
`2a10bc331c5e712703bc01b83f0e202501bd8d3deebfdf389a9cc651ea8fdd54`,
with mathematical manifest SHA-256
`36968f351040c15a33526564519744046a3154b0a395b14fe3151df3ece74665`.
The mathematical archive was not changed. Author and Reviewer archives were
opened only in this later publication phase, for byte/provenance checks, and
were not retroactively used as evidence for the mathematical judgment.

## Complete changed-file scope and preserved regions

The actual existing-file change set is exactly:

- HANDOFF.md;
- research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md;
- research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md;
- research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md.

The 462 declared new paths really are absent from the fixed baseline. The
complete current changed/untracked set was checked against those new paths,
the four existing files, and the core manifest. Any post-core additions must
be confined to the four explicitly declared supplement locations below.
There were no undeclared old-file changes, removals or renames.

Every byte from **Fixed accepted input:** onward in each of the four
published mathematical manuscripts is identical to the corresponding frozen
object in this verifier's already sealed mathematical archive. The published
titles are unchanged; the changed prefix contains scoped review/navigation
status and points to the latest two-condition result. Frozen mathematical
hashes, published whole-file hashes, body hashes and exact body lengths all
agree with both publication binding records.

The following preservation checks were independent byte comparisons with
the fixed accepted git blobs:

- HANDOFF's historical tail, including its marker: **17,004 bytes**, SHA-256
  `a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.
- Q Sections 1-27: unchanged in full. The new current section is Section 28.
- The research-hygiene body: unchanged; only its section number moved to 29.
- The proof-plan prefix before its current checkpoint block: unchanged.
- The original-parent proof body from its preserved Status paragraph onward:
  unchanged. Only its current navigation/update paragraph changed.

All declared region hashes and the sidecar publication-body binding agree.

## Current scope and links

Current HANDOFF, Q, plan, parent navigation and audit text consistently retain
the latest Bgap iff with exactly the two children
(1,0,0,1,0,d,1) and (1,0,0,1,1,d-1,1).
The direction needed by A is correctly stated: **Bgap!=1 requires at least one
of these two children to equal one**. Proving both avoid one gives Bgap=1
instead. The earlier five- and three-condition frozen stages are explicitly
identified as earlier valid equivalences, not the latest breakpoint.

The current summaries retain H's three no-one gaps, A's Bgap/Cgap conditions,
the separate R no-two and one-witness obligations, and A/the drop child as
possible one-witnesses despite their SG-2 replies. L remains restricted to
even c>=4. D4 is not declared closed, and no H/A/Bgap/R exact value, parent
value, general Q conclusion or staircase result is promoted.

The parent count remains **13 closed / 5 open** at odd d>=5, with open set
D3,D4,D5,M23,M45. At d=3 it remains **12 closed / 6 open**, additionally D7.
The table inventory is correctly described as **14 parameter tables, 155 raw
operations, 130 table rows, 613 pair comparisons**. It does not claim global
distinctness across families; the actual S0 base is separate from the totals.

All **56 current relative-link occurrences** were checked in their actual
published locations, including local anchors. Fifty-five resolve now. The
remaining occurrence is the explicitly declared future file
`audit/crim4_q_d4_reduction/publication_acceptance.json`; it is allowed by the
frozen core manifest. Preserved historical HANDOFF/Q/archive links were not
misclassified as newly introduced links or silently repaired.

## Archive and failure-history integrity

Both independent role archives and all six author/source-audit archives were
checked against their complete manifests and original sealed sources. Every
manifest entry, length where provided, digest, copied-file set and report
binding matched. The Reviewer archive's historical per-object checksum lists
and checksum-of-checksum files also remain valid. The role counts in the core
are checksum-covered entry counts; archive totals also include checksum files
where they are not themselves entries. Detailed counts are recorded in
PUBLICATION_EVIDENCE.json.

This phase verified preserved receipt bytes and source hashes only. It did not
execute any archived author or Reviewer checker. In particular:

- The earlier fresh-Verifier mathematical/read failures remain **math
  run-002 = exit 1** (frozenset AST literal extraction) and **math run-004 =
  exit 1** (prose-bearing operation-cell parsing). Full sources, stdout,
  stderr, status and successful later versions remain unchanged.
- The even-gap author's actual `run.json` receipts give exits **0,0,1,0**.
  Run03 retains the failed even-B c=2 EE assertion, exact source hash,
  nonempty traceback and empty stdout. The author provenance also discloses
  its later unwrapped JSON-display failure as a textual error excerpt; that
  excerpt is not represented as a separate recorded mathematical execution.
- Root publication assembly **assembly_run_001 = exit 1** is preserved with
  its exact source/streams/status. Its copied source resolved HERE from
  `__file__` and failed reading accepted_reports.json from the receipt folder.
  The failing gate read occurs before the repository-write function is even
  defined, consistent with failure before repository writes.
- Root **assembly_run_002 = exit 0** uses the explicit preparation directory,
  has empty stderr, and retains its source hash, command and both streams.
  The two receipts are bound in this evidence for copying into the declared
  root publication supplement; no receipt source was rerun here.

## This publication verifier's actual execution history

There are eight publication read/check runs before this seal. Their exits are
**0,0,0,1,0,1,0,0**. Every run's exact source, recorder source, stdout, stderr
and numeric payload status is retained. The two failures are distinct from
the two earlier mathematical failures:

1. **Publication run-004, exit 1:** the first metadata-discovery filter looked
   for status/receipt/ledger JSON filenames and omitted the gap archive's
   actual `run.json`. The checker therefore stopped instead of claiming that
   the failure was absent. After reading that archived schema, the parser
   included run.json and verified all four actual exits and source hashes.
2. **Publication run-006, exit 1:** the scope checker unnecessarily expected
   aliases U1/U2 in the plan. The plan correctly gives the two complete tuple
   formulas instead. The corrected check matches those exact formulas. No
   publication text, scope or expected mathematical conclusion was changed.

**Publication run-008 succeeded**, with 3,937 recorded byte/archive/scope/link
assertions and empty stderr. Its exact executed source has SHA-256
`ff882c5d051c553d41ce1bbb53d9dfe9dc22348fac9e57189a065aa7afe3e8a8`.
These are bookkeeping assertions, not new mathematical tests or an assurance
percentage. The seal assembly is packaging only; its later execution receipt
remains outside this immutable publication archive.

## Nonblocking boundaries and permitted final additions

**P0: 0. P1: 0.** The following P2/documentation boundaries remain explicit:
the inherited historical missing links are preserved as disclosed history;
the single future acceptance link is authorized but not yet a readback of a
finished file; and provenance excerpts are not upgraded into receipts that
were never recorded. No unknown historical execution is certified merely
because an author manifest exists.

The only permitted post-core paths are:

- audit/crim4_q_d4_reduction/publication/reviewer/;
- audit/crim4_q_d4_reduction/publication/verifier/;
- audit/crim4_q_d4_reduction/publication/root/;
- audit/crim4_q_d4_reduction/publication_acceptance.json.

All existing core bytes and the core-manifest digest must remain unchanged.
This decision accepts the frozen core and its current scope. It does not
attest future supplement bytes, a future commit/push, remote PR/main state,
or successful final publication. Those require the later actual readback.
No further mathematics is authorized or implied by this publication seal.
'''
(DEST/'INDEPENDENT_PUBLICATION_VERDICT.md').write_text(report)
files=sorted(p for p in DEST.rglob('*') if p.is_file())
hashes={str(p.relative_to(DEST)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
(DEST/'SHA256SUMS.txt').write_text(''.join(digest+'  '+rel+'\n' for rel,digest in hashes.items()))
for rel,digest in hashes.items():assert hashlib.sha256((DEST/rel).read_bytes()).hexdigest()==digest
for p in DEST.rglob('*'):os.chmod(p,0o555 if p.is_dir() else 0o444)
os.chmod(DEST,0o555)
print('SEALED_PUBLICATION_PATH',str(DEST))
print('SEALED_FILES_EXCLUDING_MANIFEST',len(hashes))
for name in ('INDEPENDENT_PUBLICATION_VERDICT.md','SHA256SUMS.txt','PUBLICATION_BINDING.json','PUBLICATION_EVIDENCE.json'):
 print(name,hashlib.sha256((DEST/name).read_bytes()).hexdigest())
print('PUBLICATION_RUN_EXITS',[x['exit_status'] for x in index])
