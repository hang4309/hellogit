# R52 final integration review

## Verdict and exact binding

**APPROVE the integrated analytical manuscript and research workflow
wiring. No P0 or P1 integration defect was found.** This review is bound
to `research/NARAYANAN_01_ROUND52.md`, SHA256
`a01effa2ec751f102b199681a687dde046df2a7569f0c6938194c67df56bc453`.
A byte-identical snapshot is retained as `manuscript_reviewed.md` in this
directory. All seven initial integration-input hashes were rechecked
unchanged at the end of inspection.

This is an integration review. It does not certify the implementation's
Lean execution or an R52 remote-CI result. The implementation is handed
off separately to the context-separated verifier, and the manuscript
correctly leaves those execution claims to exact receipts. Any subsequent
execution-status addition requires a separate diff/hash binding.

All writes from this follow-up review are under `final_integration/`.
The previous 33 sealed review files and their original delivery manifest
were mechanically reverified unchanged.

## Analytical integration

### Previously approved first theorem

The entire text from `## 1.` through the end of section 7 is byte-for-byte
identical to the original approved draft. The shared section hash is
`3b605b7f07fe726f730a37fce7ffb41bc6347bbdfe08e989913d8a18e0193de5`.
Only the introduction and subsequent status/integration material changed.

Theorem 52.1 still requires selected core support length five, one actual
C4 and four actual even circles of length at least 190. Its C4 remains
arbitrary, including nonordinary C4s. The original K gate, complete W,
retained short baseline, one combined loss, all-direction slot ledger,
and strict analytical margin are unchanged.

### Integrated second theorem

Sections 10–14 faithfully integrate the separately approved V2 argument:

- Theorem 52.2 still requires a C4 **wholly inside the ordinary clique**
  and exactly one other actual even circle of length e>=30. It does not
  extend that result to nonordinary C4s.
- All actual supports, tours and directions are included, but the list
  of possible support lengths is explicitly not an existence claim for
  every length.
- Short old directions have the original K and complete W from their
  literal cone-triangle geometry. Their four possible pool edges are
  combined once, without assuming equal pool H or rho.
- The canonical endpoint pair produces exactly one all-core inverse
  block per physical short receiver, hence at most two affected old
  directions. They share one set of four missing slots. Unchanged long
  traffic remains in the complete old column.
- Long repairs go to ordinary roots and preserve the pure ordinary C4.
  All eight short inverse directions there have their exact complete
  original baseline `2/(3m)`. No unchanged short direction is discarded.
- The e>=30 full-column comparison uses the actual short and long SW
  once. It correctly disclaims a per-long-beta bound on 30<=e<38 and does
  not reissue W−1 as a second budget.
- The two repair receiver sets are separated by core versus ordinary
  root. One row cannot have both main odd lengths three and e−1. The
  matching size and produced even-length multiset separate this profile
  from the other affected profiles. The union is therefore one common
  table, not independently added capacity certificates.

No competitor disappears in the integration. All original R21 traffic is
the complete H; unchanged inverse directions remain included. The
previously checked physical spectrum exclusions are invoked in section 13
through section 6, with the same four retained satellites, singleton
path, connected F, and actual long circles. No additional unlisted
mechanism receives free capacity.

The integrated section 13 explicitly extends the short-positive-loss
witness to every even e>=30. Its residual partition has order e+29,
contains the actual pure ordinary C4 and the seven remaining core
vertices separated by ordinary vertices on S_e, and its short inverse
has degree 28, K=W=14(e−1)/(7e−4), and one actual loss 1/7. This is the
same symbolic family underlying the approved V2 geometry, not a finite
e=38 extrapolation.

### Current open scope and status

Section 16 states the certified union exactly: R51 section 14.3,
Theorem 52.1, and Theorem 52.2. It leaves a C4 meeting the core, one long
circle, original qualification and genuine short pool loss as the next
mixed-profile obligation. It also leaves other short/multiple-short
profiles open and does not claim a deficient full-I cut or necessary
relay. The arbitrary-n main conjecture remains OPEN.

Section 9 is visibly labeled the historical first-checkpoint obligation;
the active frontier is section 16. The proof remains analytical at the
graph/source/column level. The eleven-definition/twelve-theorem formal
boundary is the approved one and is not inflated into an encoded graph
theorem or a proof of `Narayanan01.Conjecture`.

## Portable replay: statically inspected and actually run

Reviewed `reproduce_controls.py` SHA256:
`0c4ff4380748307fbd281187f9c8d42be2d593b003c45dc6107b39be47f3a22f`.

The driver freezes the two independent scripts, their two exact outputs,
and both reviewed mathematical snapshots before constructing an isolated
fixture. It does not alter production files or either checking script.
It creates a new output directory without overwriting old evidence and
requires both zero process exit and byte-identical scientific output.
The second checker imports only the frozen earlier reviewer helper.

The reviewer actually executed:

    python3 audit/narayanan01/round52/reproduce_controls.py --output audit/narayanan01/round52/issue_review/final_integration/replay_execution_001

It exited zero and reproduced both outputs exactly:

| Control | Observed output SHA256 |
| --- | --- |
| One N=190 complete receiver | `7bf4338b5e6eea9eb638571772ee74b04d24b5a6aacba9ac466cd3bbf0fdca95` |
| Two e=38 complete receivers | `cd1dd4b62521c36611593666057c3cd75458010913038a880538e56e6c94208b` |

The receipt, frozen-input checks, fixture and actual outputs are retained
under `replay_execution_001/`. This replays two named graphs and three
physical columns; it does not widen graph-order enumeration or claim an
unbounded proof from the finite controls.

## Static fresh-build driver and frozen contract wiring

Reviewed `run_ci.py` SHA256:
`bd69302b3c14534acf15fbcdc3c8ae7c163cd240e396b2f9640165ef7eac8b55`.

The reviewer inspected the driver and its frozen axiom gate, but did not
execute the Lean build or grade the implementation proof bodies. The
following static properties were checked against the actual code:

1. The output directory and project-object directory are newly created;
   existing output evidence is not overwritten.
2. The independently sealed freeze receipt is pinned by hash. It pins
   the approved V2 specification, separate definitions, typed wrappers,
   axiom checker, declaration manifest, unchanged R50/R51 sources,
   Lake manifest and toolchain. All nine frozen/baseline file hashes were
   recomputed successfully in this integration review.
3. The driver checks the actual Lean version, reads the actual compiler
   library prefix, and validates every package source HEAD against the
   pinned manifest revision before accepting external dependency caches.
4. Inherited LEAN_PATH is discarded. The new project-object directory is
   first; retained paths are external package builds and the compiler
   library. The normal project build cache is not included. The checked
   import chain is R52→R51→R50→Mathlib, and all three project modules
   appear in the fresh compile list.
5. Source files are copied to a new snapshot, rebound to the recorded
   hashes, and compiled explicitly in order: R50, R51, R52, independent
   definitions, full frozen contract. Any nonzero compile stops the
   accepted path. The source-token guard excludes the named trust
   escapes outside comments and strings; the subsequent axiom gate
   checks actual transitive closures.
6. The axiom gate is given the actual final compiler stdout and its
   command receipt. It checks exit zero, stdout hash, the exact 57-name
   manifest, no missing/duplicate/unexpected closure, allowed axioms,
   complete type prints and definition-body prints. The verifier's
   frozen typed wrappers supply the exact theorem/signature comparison.
7. Each command and output is preserved with its exit code and hash.
   Input-source hashes are checked again after compilation. Git-head
   stability is recorded explicitly. A successful driver receipt is
   still to be interpreted at its exact source hashes and execution
   context; this static review is not substituted for it.

The freeze receipt records 11 independent definitions, 11 definitional
equality wrappers, 12 complete theorem wrappers and 57 axiom closures,
and records that no implementation file existed at freezing. This
matches the manuscript's stated formal boundary.

## Workflow and Lake integration

Reviewed workflow SHA256:
`1e777d850adcc07e9517be57d66914d5e2fba7f10757ef2dc08c0982ffb92579`.
Reviewed Lake file SHA256:
`b1d1149659446239775ef48a8c318a2c67310da7df377855f49d6f55842c5e8e`.

The workflow is triggered and guarded only for the research branch. It
records revision/source/contract hashes, builds the R52 target, then runs
the fresh driver, the exact replay and the existing notation lint as
separate required steps. Receipt artifacts are uploaded even on failure;
the transient object directory is excluded from the upload.

The Lake delta is exactly one added line, `lean_lib Narayanan52MixedProfiles`.
Main remains the default target. `Main.lean` is byte-identical to the
initial fccb4745 head, with SHA256
`97c41d8e7796901625fdc3861a4ef481d466f51ad61a018db3839b51938bc6f7`.

The saved direct checkpoint-CI response was independently parsed: exactly
eight inherited workflows completed successfully at
2992c94715d74d5e49a5c6c27bec47fa45407da3, and none is the new R52 workflow.
The manuscript correctly does not call these successes an R52 contract
run. See `checkpoint_ci_check.json` for their exact run identifiers.

## Evidence index

- `INPUT_SHA256SUMS.txt` and `ADDITIONAL_INPUT_SHA256SUMS.txt`: reviewed inputs.
- `integration_checks.json`: first-theorem byte equality, sealed-33-file
  integrity and unchanged Main.
- `frozen_driver_inputs_check.json`: actual frozen/baseline hashes.
- `workflow_checks.json`: exact Lake delta and workflow wiring.
- `checkpoint_ci_check.json`: inherited-only successful checkpoint runs.
- `replay_execution_001/receipt.json`: actual two-control replay.

No new source modification, issue action, protected-branch action or Lean
execution verdict was performed by this integration reviewer.
