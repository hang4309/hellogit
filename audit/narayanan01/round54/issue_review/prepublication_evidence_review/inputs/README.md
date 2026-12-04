# Narayanan round 54 evidence — shared core C4 columns

Initial actual HEAD: `0431d35c9c40e7db2587a9b116de8cc653c66a8b`.
Research branch: `narayanan-01-20261201`. **Main conjecture OPEN.**

The independently reviewed auxiliary theorem adds every actual two-/three-
core C4 plus one actual even circle of length e>=28, on the exact R50+x
graph with the original allocations, to the full prior source union. It
retains every original-K-qualified R21 direction and its complete W.
The optional wholly-core long-channel corollary and prior R52/R53 results
together cover all actual {4,e} profiles at e>=30. The arbitrary-graph
conjecture, smaller interfaces and multiple-short profiles remain open.

[ROUND54](../../../research/NARAYANAN_01_ROUND54.md) contains the complete
mathematical result. [HANDOFF section 54.7](../../../HANDOFF.md) identifies
the next actual unbounded obligation. This index distinguishes the analytic
proofs, finite controls and exact formal contracts.

## 1. Analytic proofs and separate independent approvals

Draft files are frozen at the versions submitted to independent review;
their original status wording is historical. The adjacent approval files
record the later review decision and exact input hashes.

| Claim | Frozen draft | Independent review |
| --- | --- | --- |
| (3,1,2): complete occupied pool has zero withdrawal for every even e>=6 | [all-core matching draft](mixed_geometry/DRAFT_ALLCORE_MATCHING_ZERO_LOSS_V1.md) | [allcore review](issue_review/allcore_v1_review/REVIEW.md) |
| (2,0,2): all losses restored through one global core-root borrow; genuine loss 1/6 for every even e>=28 | [core-root draft](two_core_geometry/DRAFT_202_CORE_ROOT_V1.md) | [202 review](issue_review/case202_v1_review/REVIEW.md) |
| (2,1,1): both possible roots combined once; full short bound 2/3 and common-column bound 121/122 | [mixed V2](mixed_geometry/DRAFT_MIXED_SHORT_COLUMN_V2.md) | [211 V2 review](issue_review/case211_v2_review/REVIEW.md) |
| All actual long directions, original gates and complete W; retained core counts two through four | [long-channel draft](LONG_CHANNEL_DRAFT_V1.md) | [long review](issue_review/long_v1_review/REVIEW.md) |
| Simultaneous union, including the old R53 B / new long shared column | [joint draft](JOINT_UNION_DRAFT_V1.md) | [joint review](issue_review/joint_v1_review/REVIEW.md) |
| Actual next {4,4,e} prospective family, with K=W>1 and loss 1/7; no claimed restoration theorem | [remaining profile](FIRST_REMAINING_PROFILE.md) | [remaining-profile review](issue_review/remaining_profile_review/REVIEW.md) |

The proofs keep one full ledger `1-H=S0+SK+SW` per physical column and one
combined loss per actual old direction. They do not use private reserves
for separate source descriptions. The positive mixed receiver has short
baseline plus increment 47/72, exceeding its short raw budget, so the full
long reserve is essential. Its named graph has zero actual long increment;
other controls explicitly realize positive long increments.

## 2. Finite scientific controls and reproducible replay

The independent scripts in `issue_review/` reconstruct the fixed core,
the original allocation, actual directions, original K, full W and complete
H/S0/SK/SW. Their exact output and failed first attempts are preserved.
These are diagnostic finite controls, not finite-e proofs of the unbounded
claims.

`reproduce_controls.py` pins five independently authored source files,
copies only those files to a new fixture, executes four controls, and
compares complete stdout bytes with sealed reviewer outputs. It rejects an
existing output directory. The local actual replay is in
`control_replay_local/attempt02/`; its first hash-typo failure stopped
before scientific execution and remains in `attempt01/`. The replay
driver has its own [independent approval](issue_review/control_replayer_review/REVIEW.md).

Run from repository root:

```sh
python3 audit/narayanan01/round54/reproduce_controls.py --output /tmp/r54-new-controls
```

The drafter controls under `mixed_geometry/` and `two_core_geometry/` remain
separate evidence, with their own manifests. `FAILED_POLICY_BOUND.md`,
the superseded mixed V1 and the conditional short estimate in the long
draft are preserved with their limited status. No failed sufficient route
is promoted to a full-I deficient cut. No R36 relay is needed by the new
proved domain.

## 3. Exact formal contract and current execution boundary

The canonical [PUBLIC_SPEC.md](PUBLIC_SPEC.md) has SHA256
`04079432c7b69931775d8b09b208ee100428120128a0d3e09cbea59ba134dd84`.
It is byte-identical to the approved proposal; the separate
[public-spec review](issue_review/public_spec_v1_review/REVIEW.md) approves
fourteen exact definition bodies and nine full theorem signatures.
Neither 2/3 nor 121/122 is assumed as a premise.

Before the production module existed, a fresh verifier froze fourteen
independent definitions, fourteen definition-body equalities, nine complete
typed wrappers, sixty type and axiom-closure declarations, and twenty-eight
definition-body prints. Its receipt is
`formal_contract/freeze_receipt.json`, SHA256
`896244ff31cc4294160d2b6b44da3e275b8e582afa0905ff8e9b11596d23be57`.
The implementer was not given those independent checks.

`formal_contract/run_ci_diagnostic_v2.py` checks all dependency pins, discards inherited
Lean paths, and compiles R50--R54 plus both independent check modules in
an empty object directory. It accepts only the three standard axioms
`propext`, `Classical.choice`, and `Quot.sound`. Actual implementation
attempts are retained under `lean_implementation/`.

The original fresh verification attempt failed because the frozen printer
section used unsupported `pp.width`. It is retained as a FAILURE, together
with the original runner and frozen file. The versioned diagnostic copy
deletes only that one line after all mathematical declarations; independent
review confirms all mathematical checks and all 148 print commands are
byte-identical. The new runner pins both files and enforces their exact
one-line relationship. This printer correction occurred after implementation
and is not represented as part of the original freeze.

The independent actual attempt02 now PASSED: seven fresh source compiles,
fourteen original rfl checks, nine complete wrappers, sixty types/closures,
and twenty-eight definition bodies. The successful receipt SHA256 is
`350adcef94beb942fb6ba0d3dc06bbef469ec9861b5cfb400ea9ec92671e23f3`.
Read the [independent execution report](formal_contract/VERIFICATION_REPORT.md)
and [publication record](EXECUTION_AND_PUBLICATION.md). Exact new remote
CI remains pending publication; it is separate from local compilation and
the earlier checkpoint's inherited workflows. The approved mathematical
manuscript stays byte-identical; its stage-specific execution wording is
superseded by this separately dated evidence record.

Fixed-core graph geometry, legality/completeness of actual inverse lists,
the selector and original allocation, source identity and the graph union
interpretation remain analytic. These Lean contracts do not prove
`Narayanan01.Conjecture`.

## 4. Direct issue audit, integration and publication

[ISSUE_REVIEW.md](issue_review/ISSUE_REVIEW.md) classifies every allegation
in directly read issues #20--27, including full bodies, embedded additions,
all comments and the repository issue inventory. Raw responses and exact
hashes are retained. No issue reply or closure was made. The scoped latent
R53 C7-helper branch is documented without editing frozen evidence; its
published named columns are unchanged under the correct allocation.
New metadata spacing defects were repaired without lint exceptions, and
both failed and successful receipts remain under the review directories.

`initial_remote_read.json` records actual initial API and independent Git
reads. The first strict result was published early at
`04dfdcdc6283b5ccee2616df3ed40877045807b5`; actual parent/tree/ref readbacks
are in `checkpoint_publication.json`. `checkpoint_ci_summary.json` records
all ten successful inherited workflows. They are not new R54 proof runs.

`CHECKPOINT_SHA256.json` is a historical manifest for that checkpoint,
not the hash manifest for this later expanded manuscript or HANDOFF.
No main/CRIM/PR5 write, merge, promotion, reset or force-push is authorized.
