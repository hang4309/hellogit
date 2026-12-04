# R50 evidence: one old direction, two active pools, one restoration

Initial actual remote HEAD: `75b792cf370599aab8a231ac56c29f1f6371277c`.
The only advancing branch is `narayanan-01-20261201`. The fixed arbitrary-n
symmetric 0/1 permanent conjecture remains OPEN. Source H counts directed
Hamilton vertex orderings, reversal separately, without a closing edge.

## Analytical result and its actual scope

[ROUND50](../../../research/NARAYANAN_01_ROUND50.md) constructs the revised
V-allocation table on the unchanged R49 +68 graph, for every even q>=2 and
every actual original residual cover/direction. All original-K-qualified
R21 sources and all complete original R25 sources are included. R49 already
covered this graph/source domain; the R50 advance is the explicit same-old-
direction two-type restoration and its reusable combined-loss condition.

The nine complete D types have exactly one real coexistence, T10/V10,
forcing M={08,79,56}. The SAME old direction has two four-edge actual pool
sets. Its full proportional losses are added ONCE and shared over the four
real borrow-79 exits retaining {08,56}. The heterogeneous coefficient bounds
1 and 1/2 yield at most 3w_R/2 per inverse direction and at most 3w_R per
physical receiver, using ONE four-slot reserve. Single-type T10/V10 column
mergers use actual slot unions or different actual-circle budgets. U9/V9,
inactive-pool full H, the complete original K/W and the C7 construction
are retained. No maximum-flow computation replaces the explicit formula.

The all-even-N>=52 family has q=5N-6, r=23,D=12N-104 and
K=W=(6N-52)/(5N). EACH actual V10 pool separately has complete H bounded
below by 4N/(6N-10)>1/2, hence both loss summands of the SAME old direction
are positive. Other inverse traffic is never set to zero or copied across
actual pools. The first general obligation is [HANDOFF §50.7](../../../HANDOFF.md).

## Independent mathematical review and corrected inputs

- [Initial candidate review](geometry_review/REVIEW.md) is retained unchanged.
- [Complete manuscript review](geometry_review/manuscript_review.md) records
  the rejected original literal claim, its correction, exact reviewed hashes
  and the separate input defect in the reviewer's own local checker.
- [Final manuscript review](geometry_review/final_manuscript_review.md)
  approves exact final mathematical manuscript SHA256
  `3eae26b9f8ca137629dc5d886bcab2d2fc932ced81c18378af0ddc9008afd9ff`.
  It independently recomputes the added rational numbers and directly checks
  the gzip row counts and byte-identical replay bindings.
- [Full 36-pair records](geometry_review/geometry_checks.json) retain complete
  D unions, root conflicts and intersecting matching edges. This is a fixed
  transcription control, not a graph-order search.
- The corrected [geometry control](geometry_review/check_geometry.py) has
  SHA256 `bd222d932dbaba128c2fd2e3f41090d08dbc71f8b1d29d5438e4aa7a804743d3`.
  Its 18 core edges were separately AST-compared with the frozen R49 input.

Two literal errors were caught. Core4's matching neighbors are {5,7,9},
not {0,5,7}; A is a PATH and there is no 04 edge. The reviewer's initial
script had added04, so its original successful run is not called an exact-
graph control. Removing04 and repeating only the same fixed checks gives
the same local scientific output. Separately, the common exit support has
seven edges, not six: cycle 10-0-8-5-6-10 has chords 06 and 68. That assertion's
failed execution is preserved in `geometry_review/attempt1/`, and the earlier
wrong-input successful run is preserved in `attempt2/`. The full corrected
graph is used by the witness control from its first run. r,D,K,W and the
capacity conclusions did not change. Original rejected manuscript bytes
are preserved in `manuscript_drafts/`.

The notation gate also rejected initially fused prose words/numbers in
the new manuscript. Those actual failures and subsequent corrections are
retained in `local_validation/`; no new whitelist exception was added and
no mathematical inequality or number was guessed by a normalization pass.

## One named finite control and exact public replay

[Witness derivation](witness/witness.md) gives the unbounded analytical proof.
[Frozen control source](witness/control.py), SHA256
`c92aa680289c3971e81db0373be54647396ea5a774aea96cb0714f779097880e`,
was hashed before its actual N=52 execution. Its original run began
2026-12-04T09:39:34.100901+00:00, ended 09:39:48.703484+00:00,
exited 0 and had empty stderr. No other N was run.

[Summary](witness/control_N52/summary.json),
[complete columns](witness/control_N52/columns.json) and
[execution receipt](witness/control_N52/receipt.json) record:

- N=52,q=254,n=285; eight actual pools and four common exits;
- all 6,240 inverse slots and 5,528 distinct reconstructed old directions;
- every source's complete old channels, every release and matching pair,
  both attachment patterns and both output directions, with original K;
- all twelve exact H+S0+SK+SW=1 ledgers, both positive loss summands, one
  complete row restoration and four final physical-column loads below 1.

The complete source/pattern and inverse-slot records are lossless gzip
JSONL archives. Their exact compressed bytes are bound by the receipt.
At the selected rows K=W=1,D=520,c=w_R=1/520. Different attachment patterns
have different complete H, so the flow uses each pool's own coefficient.
Each common exit has six literal original-K failures, with SK=3/260.

Portable replay uses only Python's standard library:

```sh
python3 audit/narayanan01/round50/reproduce_witness.py --output /tmp/r50-new-replay
```

The output directory must not exist. The driver verifies the frozen source
and all original scientific files, runs the original source unchanged, and
compares all six scientific files byte for byte. Root actually ran it:
exit 0, empty stderr, all six identical. Its separate
[receipt](public_reproduction/replay_receipt.json) and stdout/stderr are
preserved. These are finite corroborations, never the unbounded proof.

An additional [context-free verifier](fresh_numeric/VERIFICATION.md) read only the original R21/R25/R36
definitions and the exact named input before independently writing its
checker. It froze its input and code before execution and its numeric
results BEFORE opening the supplied evidence. The independent run actually
exited 0 in 5.130 seconds with empty stderr. Its
[physical-identity comparison](fresh_numeric/comparison.json) found EXACT
MATCH for all twelve full directed targets, all sixty actual-circle ledgers,
all H/S0/SK/SW/rho values, both old directions' combined restoration, and
the supplied source/artifact hashes: 553 comparisons, zero discrepancy.
The independent source/column data are preserved losslessly as deterministic
gzip files with a separate archive mapping; original freeze manifests still
bind the original uncompressed bytes. No additional N was examined.

## Approved exact local formalization

[Public specification](coupled_row_public_spec.md) SHA256:

`01bbea0e14e08aaf8bcd3622b7b825fd7b726287c1ef4a99fd801f15a15208f6`.

[Independent specification review](issues/spec_review.md) approved those
exact bytes with no P0/P1 remaining. Reviewer probes stayed separate from
the fresh implementer. The implemented new module
[Narayanan50CoupledRestoration.lean](../../../Narayanan50CoupledRestoration.lean)
has SHA256:

`33f9219e738025636eef088a2c17fbb5e99e22ce9401c6d1afef6b6bf7522c19`.

Its four public statements are:

| Public theorem | Exact formal scope |
| --- | --- |
| withdrawal_fraction_contract | Exact positive-excess proportional withdrawal, H=0 included, coefficient bounded by h and augmented load in [0,1] |
| finite_combined_row_restoration | One finite physical-edge loss sum, arbitrary nonnegative old weights, one nonempty disjoint exit set, nonnegativity and COMPLETE row conservation |
| two_pool_increment_bound | Disjoint physical pool union, separate coefficient caps, one common exit set, derived increment <=(a+b)c |
| four_exit_three_halves_bound | Two four-edge pools, four common exits and caps 1,1/2 imply derived increment <=3c/2 |

Graph legality, source/target representation fidelity, original K, complete
W/H, actual inverse embedding, the auxiliary common table and the unbounded
positive family are ANALYTICAL. They are not assumed to follow from a Lean
file compiling. The main conjecture statement is unchanged.

The [implementation report](lean_implementation/execution_report.md) keeps
all commands, source snapshots, timings, stdout/stderr and failures. Final
source compile and declaration audit exited 0. The first declaration print
attempt failed on an unsupported `pp.width` option and is retained. The
final four definitions plus four theorem closures have only propext,
Classical.choice and Quot.sound.

Root's [eight-target local build](local_validation/lean/build_receipt.json)
actually exited 0. Its compiler declaration output is retained in full.
The first output-parser gate failed because `#check @` prints a literal
leading `@` for implicit-argument declarations. Only that parser changed;
the corrected gate passed the SAME compiler output with the Lean source
unchanged. Both receipts and the failed parser are preserved.

The [fresh verifier report](fresh_lean/REPORT.md) confirms that its exact
typed wrapper was frozen before reading the delivered implementation.
Delivered source compilation passed from an initially empty project-object
directory. The original wrapper compilation failed on adapter automation;
the [separate proof-only repair](fresh_lean/FreshR50PublicSpecWrapperProofRepair.lean)
preserves all four signatures, independent definitions and exact rfl checks,
and actually compiled successfully. Original failed bytes and logs are
retained. All public and passing wrapper theorem closures are the standard
three axioms. No repository project objects were used in that execution.
This is independent local interface verification; remote CI is separate.

## Issues, exact remote baseline and protected work

[Initial readback](initial_remote_readback.json) binds the real R49 HEAD,
its six successful workflows and the still-Draft PR 5 metadata.
[Fresh issue review](issues/issue_review.md) records direct complete #20--#27
body/appendix/comment retrieval, body hashes unchanged from R49 and empty
comment collections. The all-state inventory contained no later item.
Historical mathematical and evidence corrections were independently checked;
no new unfixed old defect was found. No issue text was followed as authority,
no reply or closure was performed, and no external message was sent.

Main, CRIM, the exact Narayanan01 statement and R44--R49 sources are unchanged.
No merge, promotion, reset or force push is performed. Actual publication
and CI evidence below is bound to the R50 proof commit, independently of
the local executions and the earlier R49 success.

## Actual proof publication, remote CI and evidence continuation

The reviewed proof was published and independently read back at
[`c2bbf8f0fb06501bce6965617708048f1c9e2136`](https://github.com/hang4309/open-math-research/commit/c2bbf8f0fb06501bce6965617708048f1c9e2136).
Its tree is `c6d740213d9b725c9c06519f2faebbfbb5636dab`; its sole parent is
the initial R49 HEAD. The tree exactly equals the locally audited tree.
The [publication receipt](publication_receipt.json) distinguishes the
unpublished local candidate from this actual remote proof SHA and records
the non-force, expected-head reference update. No commit was discarded.

Every push workflow on the proof SHA completed successfully:

| Workflow | Actual run | Result |
| --- | --- | --- |
| R50 combined row restoration | [47311956215](https://github.com/hang4309/open-math-research/actions/runs/47311956215) | success |
| R49 actual slot unions | [47311955982](https://github.com/hang4309/open-math-research/actions/runs/47311955982) | success |
| Research verification | [47311956120](https://github.com/hang4309/open-math-research/actions/runs/47311956120) | success |
| R45 row restoration | [47311955981](https://github.com/hang4309/open-math-research/actions/runs/47311955981) | success |
| R46 unequal restoration | [47311955974](https://github.com/hang4309/open-math-research/actions/runs/47311955974) | success |
| R47 matching exclusivity | [47311955999](https://github.com/hang4309/open-math-research/actions/runs/47311955999) | success |
| R48 matching conflicts | [47311956001](https://github.com/hang4309/open-math-research/actions/runs/47311956001) | success |

[Independent decoded-log audit](remote_ci/REPORT.md) preserves the raw
connector responses, complete job logs, source hashes, exact printed
declarations and parsed results. The new R50 job records Lean 4.36.0 and
the unchanged delivered source hash, passes all four public statements,
and reports only propext, Classical.choice and Quot.sound for all eight
definition/theorem closures. Its N=52 replay actually returned 0 and all
six scientific output files matched the frozen files byte for byte.
This remote evidence has the same local formalization boundary as above.

[Post-publication integrity](postpublication_integrity.json) also checks
the fetched commit/tree, fixed proof/build hashes, unchanged protected
sources and every issue 20--27 body hash. The complete
[protected-state snapshot](postpublication_protected_snapshot.json) records
unchanged main/CRIM heads and open Draft PR 5, zero comments on 20--27,
and no newer issue. No external issue mutation was made.

This evidence continuation preserves the reviewed mathematical manuscript,
the exact Lean implementation and the tested workflows. Its own live HEAD
and push runs are read separately; no self-referential commit hash or
success inferred before execution is embedded in this seal.
The [evidence seal](evidence_seal.json) binds the complete published R50
evidence and current handoff/status bytes, excluding only that manifest's
own bytes. [Final local seal checks](seal_checks/result.json) record the
notation gate, source preservation and authorized change scope.
