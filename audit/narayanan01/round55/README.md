# R55 evidence index — two actual C4s and one unbounded even circle

The main Narayanan conjecture remains OPEN. The new independently
reviewed auxiliary theorem on exact R50+x covers ALL actual {4,4,e}
profiles for every even e>=28, including both ordinary C4s and arbitrary
core intersections. All original-qualified R21 directions keep their
complete original W. Production Lean and independent fresh compilation
of all eight contract/dependency modules have also actually passed.
The complete compatible revision is
`91ca0f4862ae32de2b759689fcfb43e82996e61e`: all twelve workflows and
their complete jobs succeeded at that exact SHA. R55 run `47397304941`
and R54 run `47397304892` have independently verified downloaded
artifacts, exact source attribution and full execution receipts.

## Proof and original gates

- [Joint proof](JOINT_PROOF_DRAFT_V1.md) and
  [independent complete review](independent_math_review/ALL_TWO_C4_JOINT_REVIEW.md).
- [Complete short classification](short_math/ALL_TWO_SHORT_RESTORATION_DRAFT_V1.md):
  new original-K exclusion, all actual matchings and one shared physical
  missing-slot sum across both real C4 channels.
- [Complete long ledger](long_math/ALL_TWO_C4_LONG_DRAFT_V1.md):
  shared allocation loss bound, all three actual core-count regimes,
  original K/W, both short baselines and all arriving directions.
- [Two strictly positive channels](short_math/DOUBLE_CHANNEL_WITNESS_DRAFT_V1.md):
  full T10/V10 pool occupation and a real shared column for every even e>=28.
- [First remaining profile](FIRST_REMAINING_PROFILE.md): three ordinary
  C4s with an actual old loss at least 5/72, not yet restored.

The original drafts preserve the authors' pre-review status text. Their
subsequent approvals are in the independent review and its exact hash
manifest; no draft was silently rewritten to match a reviewer result.

## Independent computation and preserved weak route

- `independent_math_review/` contains independently authored fixed-core
  attacks, complete named e=28 reconstruction and exact symbolic checks.
  They are diagnostics, not graph-order enumeration or unbounded proof.
- `root_review/` preserves the separately authored first short review
  and its full literal per-inverse ledgers. Every named receiving column
  includes all 72 formal inverse identities at e=28.
- `control_replay/attempt01/` is a real fresh-fixture execution of all
  four independent controls, with exact input hashes, commands, stdout,
  output comparisons and a receipt. The [driver](reproduce_controls.py)
  has separate independent review.
- `short_math/check_double_short_witness.py` and its JSON are explicitly
  the drafter's self-control. They are distinguished from the fresh
  independent checker.
- The double-ordinary long draft retains the earlier weaker e>=34
  sufficient bound. It was not a true overload or a deficient full-I cut.

## Issue 28 and earlier audit refresh

[Repair report](issue_review/README.md),
[all 53 before/after items](issue_review/issue28_exact_before_after.json),
and [independent verification](independent_doc_review/VERIFICATION_REPORT.md).
The current R49/R50 edits only insert spaces. The frozen R48 report is
unchanged and has three exact hash-bound errata. The new lint is a scoped
regression/prose check, not a claim of zero defects in every historical
file. #20--28 bodies and all comment arrays are preserved; no reply or
closure was made.
The [postpublication refresh](postpublication_issue_refresh/README.md)
found no new issue, update or comment and confirmed unchanged main,
CRIM and Draft PR #5 state.

## Exact formal boundary

[PUBLIC_SPEC.md](PUBLIC_SPEC.md) has twelve definitions and nine complete
theorem contracts, independently approved before implementation. The
fresh verifier froze nineteen exact definition-body checks, nine full
typed wrappers, seventy-five type/axiom prints and thirty-eight body
prints. `formal_contract/freeze_receipt.json` binds the original absence
of production code, all hashes and the precise approved specification.
The implementation author does not receive those independent checks.

The independent execution under `formal_contract/verification_runs/`
compiled all eight sources into a new empty project-object directory.
All nine dependency pins, nineteen rfl checks, nine complete wrappers,
seventy-five standard-axiom closures and thirty-eight body prints passed.
Production SHA256 is
7efc67d22f82310f6c034a7470dd64293f5bb16a31abc6bc7e153a8c0568bbbe.
The source-hash attribution is explicit: the first local verification
ran at the earlier checkpoint HEAD with these new files uncommitted.
The implementation author's successful and failed self-tests remain in
`lean_implementation/` and are not described as independent verification.

The [independent remote review](remote_ci_review/REMOTE_CI_REVIEW.md) repeats these checks
against downloaded CI bytes, including source-to-HEAD equality and
command output hashes. R55 has 109 successful artifact-review assertions;
the original R54 contracts have 81 on the corrected SHA. The first full
proof's R55 success and inherited R54 Lake-integrity failure are both
retained. The [minimal compatibility correction](integration_review/COMPATIBILITY_REPAIR.md)
and [independent V2 review](integration_review/COMPATIBILITY_REVIEW_V2.md)
restore exact old configuration bytes while keeping the complete new
eight-source verification. Neither production nor frozen checks changed.

The formal contracts concern finite-weight accounting, original gates
and inequalities for unbounded real parameters. The actual graph,
support classification, legal operation/source identities and whole
graph-level source-union theorem remain analytic. No original-conjecture
Lean proof is claimed. The [execution record](EXECUTION_AND_PUBLICATION.md)
distinguishes every real execution from draft or pending work.

## Reproduction

From the repository root, with SymPy 1.14.0 installed, use NEW output
directories for each attempt:

```sh
lake build Narayanan54SharedCoreC4
python3 audit/narayanan01/round55/formal_contract/run_verification.py --output /tmp/narayanan-r55-fresh --lean "$(elan which lean)" --dependency-root .lake/packages --expected-implementation-sha256 7efc67d22f82310f6c034a7470dd64293f5bb16a31abc6bc7e153a8c0568bbbe
python3 audit/narayanan01/round55/reproduce_controls.py --output /tmp/narayanan-r55-controls
python3 audit/narayanan01/round44/notation_lint.py
python3 audit/narayanan01/round55/issue_review/prose_spacing_lint.py
python3 audit/narayanan01/round55/issue_review/test_prose_spacing_lint.py
python3 audit/narayanan01/round55/issue_review/prose_spacing_lint.py --check-prose research/NARAYANAN_01_ROUND49.md research/NARAYANAN_01_ROUND50.md audit/narayanan01/round48/lean_implementation/IMPLEMENTER_REPORT.md
```

Use the repository's pinned Lean 4.36.0 toolchain and the nine packages
at their exact lake-manifest revisions. Fresh verification refuses
existing output directories. Compiled objects and bytecode caches are
reproducible intermediates and are excluded from publication.
The existing R54 target prepares dependencies; the next command directly
compiles and verifies the complete R55 module and independent harness.
