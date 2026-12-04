# ROUND45 evidence: one cross edge, common allocation and exact row restoration

Date: 2026-12-04 (UTC+8). Research branch only: `narayanan-01-20261201`.
The main arbitrary-n symmetric 0/1 conjecture remains OPEN.
Mathematical statement/proofs: [ROUND45](../../../research/NARAYANAN_01_ROUND45.md).
Initial actual HEAD: `eace4a2ad1882f496ea6b1943094408e17736841`.
The first strict result and issue refresh were committed/read back at
`1d889ba3b104056c60fa9eabfc6c97c95531df0c`, before the common proof continued.
Its existing research CI actually succeeded: run `47273629900`; that run
predates the new R45 Lean target.

## 1. Results and exact limits

The only-added-5-8 graph has exactly four induced core C7 supports. Formal
signatures are separated from actual legal pool edges: the named qualified
q=8 twins have 4+4 and 4+2 actual pool columns, respectively. The original
seven-root uniform rule is not certified by the common theorem.

A different LEGAL R36 allocation gives each new actual direction 1/3 on
roots 1,2,3. A-only legal exits restore each affected old row's combined
loss once. All selected inverse blocks are budgeted in the same actual
receiving circle, with full original K, complete W and every unchanged
ancestor retained. For every even q>=2, all actual residual covers/tours/
directions on the specified graph obey

    Delta <= (2/3) S_0,
    1-H-Delta >= (1/3) S_0+S_K+S_W >= 0.

The analytic proof extends to arbitrary finite bipartite closure incidence
J subset B×C under ROUND45 §8's exact hypotheses. Total different-root
formal overlap is unbounded, including actual K=4 old rows. The auxiliary
R21/R25 source union does not exhaust the main problem.

A symbolic all-even-N>=56 family on the new graph has positive necessary
withdrawal, six selected actual old directions at one repair, and
S_0-Delta>=10/(7N)>0. The finite N=56 control below is evidence only.
The next actual source outside the theorem is a selected C5 after adding
the same-side edge 7-9. Its absence of roots 1,2,3 is a rule boundary, not
a full-I deficient cut or a main-conjecture counterexample.

## 2. Role-separated analytic review and issue refresh

- `r45_issue_review.md` and `r45_issue_refresh_inventory.json`: direct complete
  issues 20–27 refresh, including appendices and all comment pages. Bodies
  match frozen R44 hashes; comments are empty; no newer issue was found.
  No new substantive erratum was confirmed. No issue was modified.
- `r45_common_flow_review.md`: independent review of the cross-edge common
  allocation and exact geometry. P2 formal 45/47 candidate wording is
  corrected in the final manuscript; it was never used as two actual blocks.
- `r45_extension_positive_review.md`: independent analytic review of arbitrary
  bipartite closures, the all-N positive-withdrawal family, and the C5 boundary.
  This reviewer did not use the fresh N=56 code or outputs.
- `r45_final_integration_review.md`: final manuscript hash, integrated mathematical
  scope, formalization mapping, and exact fraction checks without repeating
  the fresh inverse calculation.
- `r45_independent_review_control.py` and `r45_independent_control_retained_rerun/`:
  one fixed-core necessary-signature control and one named actual q=8 old
  row. The 284 necessary active matching structures are NOT 284 qualified
  full old rows. The originally observed successful run had no separately
  saved stdout file; this later real rerun captures its own actual stdout,
  stderr and process status and does not impersonate that earlier run.
  `r45_control_portability_provenance.json` records the final two-line
  optional-draft-hash change. `r45_independent_control_portable_run/` records
  the actual exit-0 execution with those superseded drafts absent; their
  metadata is null and every mathematical output equals the retained run.
  This keeps the final script usable without duplicating old long drafts.

Long intermediate drafts are not duplicated here. The final integrated
manuscript and identified corrections are the reviewable proof artifact.
Old audit evidence and historical seals remain byte-for-byte unchanged.

## 3. Fresh independent complete-column reconstruction

The independent verifier was started without the author/reviewer histories.
It read original R21/R25/R36 definitions, R44's inverse normalization, and
the first R45 checkpoint; it did not read author scripts or prior outputs.

- `r45_fresh_verify.py`: portable standalone exact-rational implementation.
- `r45_fresh_report.md`: exact scope, profiles, formulas and conclusions.
- `r45_fresh_results.json`: complete repair/pool summaries, source templates,
  selected actual-row losses, and the two literal q=8 controls.
- `r45_fresh_summary.json`: smaller named-column histogram presentation.
- `r45_fresh_block_ledger.jsonl.gz`: ONE losslessly compressed full ledger.
  Its 4,988 block records represent 9,976 direction incidences across one
  repair and twelve actual pool columns; they are not distinct graph cases.
  Uncompressed SHA256 is
  `ca79cd4c76e3d44c923d209dd16e5ace67f806a1f473bbce4388c73016942842`.
- `r45_fresh_manifest.json`, `r45_fresh_portability_provenance.json`, and
  `r45_fresh_run3.{stdout.txt,stderr.txt,status.json}`: actual provenance and
  final direct process output. The first two executions succeeded in tool
  responses without separately retained stdout files. The third changed only
  output-directory plumbing, returned 0, and reproduced all three exact raw
  result files byte-for-byte. No old output is reconstructed or backdated.

The complete named N=56 repair has H=4966826563/5639668720, S_0=3/98,
S_K=0 and S_W=500199237/5639668720. Actual W>K rows are present. The six
selected directions are restored once each, giving

    Delta=69747472872240832833/14527474034949042156584,
    1-H-Delta=121482237703045448675086647/1060941428772328548695329520>0.

The script enumerates literal operations/inverses of THESE named columns,
not graph orders or the all-cover theorem. The unbounded claims have
separate analytic proofs in the manuscript and independent review.

Reproduce to a separate output directory from the repository root:

```sh
python3 audit/narayanan01/round45/r45_fresh_verify.py /tmp/r45-exact-reproduction
```

The default output directory is the caller's current directory. The archived
raw ledger hash can be checked after lossless decompression; the original
manifest names its uncompressed file, intentionally.

## 4. Exact Lean statement and real local execution

`Narayanan45RowRestoration.lean` SHA256:
`685751d564150a2a6ec107f55acacf58e20164bbbd8cc98a0fcf0a72dd65ec19`.

Its one new theorem derives the increment cap, equality of actual removed
and restored mass, edgewise update formulas, nonnegativity and COMPLETE row
sum conservation from disjoint equal-size pool/repair finite sets and the
actual finite loss sum. Conclusions are not assumptions. The application
substitution c=beta/W, graph legality, selector classification, pool/exit
completeness and the common-column theorem remain mathematical arguments.
It does not assert the separate uniform-twin a>d lemma.

`lean_implementation_execution/` preserves the implementer's actual source
snapshots and execution records. Attempt 1 exited 0 with a deprecated-import
warning; attempt 2 changed only that import and exited 0. The actual axiom
check also exited 0. These are not fabricated failed compilation attempts.

`local_validation/` records the integrator's real Lean 4.36.0 execution:
`lake build Narayanan01 Narayanan44RootWord Narayanan45RowRestoration`,
notation lint, all three actual axiom audits and both declaration/hash gates.
All seven process exits are 0. Build module-import warnings are retained.
The original 11 plus R44 12 plus R45 1 declarations were checked; only
propext, Classical.choice and Quot.sound occur. Original source bytes:

- Narayanan01 SHA256 `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`.
- Narayanan44RootWord SHA256 `8add3c2e212541d4a206eacb403c00dee5d9bd16ee964d9f08f989fcc7df7de8`.

`r45_fresh_lean_semantic_report.md`, `r45_fresh_lean_manifest.json` and
`r45_fresh_lean.{stdout.txt,stderr.txt,status.json}` record a separate
independent source-hash/contract check and actual compiler invocation,
exit 0. The verifier did not read implementation-attempt outputs or other
reviewers, made no repository edits, and made no CI claim.

To run the local sequence with Lean/Lake on PATH, choose a NEW output folder:

```sh
python3 audit/narayanan01/round45/run_local_validation.py /tmp/r45-lean-reproduction
```

## 5. Research-only CI and publication record

The existing `narayanan-research.yml` remains unchanged and verifies the
original/R44 targets and notation. The new `narayanan-round45.yml` is
restricted to the research branch and explicitly builds and checks the new
exact row theorem. Default Main, original dependencies and protected branches
are unchanged. No main/CRIM/PR5 edit, merge, promotion, reset, force-push,
issue reply or closure was performed.

The proof commit was published and directly read back as
`6710974a319d6606f63b3e5bafa0462afed24661`, parent
`1d889ba3b104056c60fa9eabfc6c97c95531df0c`. Its tree
`acc8c340ab14e3b9b5e6b594f8da2501081b33d5` exactly matched the local staged
reviewed tree. The immutable manuscript SHA256 is
`98c56ad101b30776840240538871fa130f4864d23e8f1d4d39b831c134900bab`.

Both actual remote runs completed successfully on that proof head:

| Workflow | Run | Job | Observed scope |
| --- | --- | --- | --- |
| Narayanan research verification | 47276689842 | 144852044286 | Original/R44 explicit builds, notation, 23 exact axiom declarations |
| Narayanan round 45 row restoration | 47276689932 | 144852044433 | New explicit build, exact theorem type, one axiom declaration and pinned source hashes |

`publication_verification.json` records actual ref/tree/parent/source
readback, all run/job steps, issue-list refresh and protected branch state.
`remote_ci/job_144852044286.json` and `remote_ci/job_144852044433.json` each
retain ONE complete decoded log as an exact JSON string. Their real build
successes and 23+1 gate outputs were inspected. No remote success is inferred
from local builds or from an earlier R44 run. The local build was before
publication, on the R44 local HEAD plus the explicitly hashed new working
sources; the retained metadata accurately states that local HEAD.

The following evidence-only continuation adds these logs, the final index,
HANDOFF/status and `SHA256SUMS.txt`. The reviewed mathematical manuscript,
all tested Lean sources, workflows and dependency files remain byte-identical
to the successful proof head. Historical R44 audit bytes/seals are untouched.
`protected_inputs_check.json` verifies all 905 pre-existing audit blobs and
all other protected original files; only the authorized current HANDOFF,
STATUS and additive lakefile registration changed among 1,001 old blobs.

Verify this publication's bytes from the repository root:

```sh
python3 audit/narayanan01/round45/verify_seal.py
```

The seal pins current source/proof/evidence/index bytes; it must be checked
at this round's immutable commit if later rounds update HANDOFF or STATUS.
The checker also confirms the archived ledger decompresses to its original
hash and 4,988 records/9,976 direction incidences. Hash verification is not
a new mathematical computation or an extension of the proof scope.
