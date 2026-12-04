# Narayanan 0/1 checkpoint: verification record

Date: 2026-12-01 (UTC+8). The unrestricted conjecture remains **unproved**.
This record separates mathematical partial proofs, finite diagnostic tests,
exact Lean statement checks, and originality limits.

## Accepted scope

| Artifact | Review result | Explicit limit |
|---|---|---|
| [Complement cancellation](../../research/NARAYANAN_01_COMPLEMENT_CANCELLATION.md) | Fresh-context mathematical review found no P0/P1 defect in the signed identity, odd-cycle-disjoint-complement injection/recovery, co-bipartite strictness, or path-edge-only no-go | Arbitrary graphs with overlapping complement odd cycles are not proved |
| [Join closure and spectral criterion](../../research/NARAYANAN_01_JOIN_CLOSURE.md) | Fresh-context review accepted the join/union identities, hereditary closure, cograph equality cases, and spectral sufficient condition; one P2 notation ambiguity was clarified by a single added definition | Join requires every cross edge; spectral condition is sufficient only |
| [Lean statement](../../Narayanan01.lean) | Fresh source compilation and expanded target correspondence passed; all declarations and boundary probes use only standard axioms | `Conjecture` is a `Prop` definition, not a proved theorem; partial graph-class theorems are not formalized |
| Prior art | Exact source and bounded paper/GitHub searches recorded | No proof located is not proof of absence; originality is unconfirmed |

The reviewers had fresh conversational contexts and were separate from the
respective mathematical/Lean drafters. They are the same model family; this is
**not** human or external peer review, and is not represented as meeting a
separate-model independent-evidence requirement. No general-conjecture release
or formalized-solution claim is made.

## Frozen inputs and publication binding

| Input | SHA256 |
|---|---|
| Complement proof, unchanged published bytes | `53a47da75d1e5ae57964682542df0e5c8c9d6d72e1ad00a4a95c52adca5790e7` |
| Original join proof, retained in `frozen/NARAYANAN_01_JOIN_CLOSURE.author.md` | `b075d67342089e5994b1aa19cc6c472c53516a7e9be497000a664eb5aef23cf8` |
| Published join proof with one-line notation clarification | `b8cca445e4a4f7aeeb2a2853840a42a66b2f06ab44455ac5fa1ee0bce5afda24` |
| `Narayanan01.lean`, unchanged after compilation | `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9` |

The only post-review mathematical-draft edit is recorded in
[join_notation_clarification.diff](join_notation_clarification.diff): it defines
scalar `D(G)=C(G)-H(G)` separately from the subset series `D_G`.
The original reviewed draft is retained. The reviewer rebound the accepted
scope to the clarified file in the [publication addendum](review_join/publication_addendum.md).
The complement proof and Lean source were copied without byte changes.

## Mathematical review evidence

### Complement cancellation

- [Full report](review_complement/review_report.md), SHA256
  `b5159b361edf943f30eb8f9990639efb4677f5f8dca579812fa0accc29a02722`.
- [Independent implementation](review_complement/independent_checks.py),
  [observed results](review_complement/results.json), and
  [execution log](review_complement/execution.log).
- 20 purposely selected examples, including 18 within the partial theorem's
  domain; all 1,034 negative configurations in those domain cases were checked
  for legal image, nonempty positive sign, collisions, and exact recovery.
- Includes three disjoint odd cycles with empty residual path and all direction
  combinations. These checks target convention/recovery errors and are not the
  reason the arbitrary-size theorem holds.
- Out-of-domain controls expose zero/one available prefix vertices and an actual
  collision for two triangles sharing a vertex. The latter is now part of the
  main research note's first open condition.
- An initial timer-path invocation failed before mathematics ran; the failure
  is preserved and is not counted as a successful check.

### Join / union and spectral criterion

- [Full report](review_join/review.md), SHA256
  `b2c3e48d80ca18b5074ceb30e586552dd5f15fa9c94fee659adaf6aeef096ea8`.
- [Independent implementation](review_join/independent_verification.py),
  [observed results](review_join/verification_results.json), and
  [execution log](review_join/execution.log).
- Seven selected join/union checks independently count paths, cycle covers,
  crossing directed cycles, and cycle collections. Seven deliberately wrong
  or out-of-domain controls are rejected, including errors in `1/k`, reversal,
  the exponential factorial, missing cross edges, and the complement diagonal.
- Six spectral examples use exact rational inertia, including a zero eigenvalue
  boundary and the `C_5` obstruction to a universal principal-minor bound.
- The review found one P2 notation issue, now clarified. It found no P0/P1 flaw.

Both reviewers reran the authors' public scripts separately from their own
implementations. Those author-script runs are evidence only for the stated
finite outputs, not an independent infinite proof.

## Lean verification evidence

The first actual compilation and its precise environment are retained in
[lean_compile.log](lean_compile.log) and [lean_environment.md](lean_environment.md).
A new-context verifier then regenerated the module in a separate directory
and put that fresh module first on `LEAN_PATH` for the audit.

- [Independent statement/compilation report](verify_lean_scope/INDEPENDENT_LEAN_SCOPE_REPORT.md),
  SHA256 `7155445c472de2191954a0b161c7c3ecf0e90d70d19466aeaf7ed9beec24bab1`.
- [Final actual successful log](verify_lean_scope/actual_compile_20261201T042717265573Z.log),
  SHA256 `e906a58ee742650f6d68e2b657a183d5b7d9f29b1812bd933e1d7eed6c9292b0`.
- Lean 4.36.0; Mathlib commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
- Original source compile: exit 0, no stdout/stderr.
- Author axiom audit: exit 0.
- Expanded axiom check: 14 definitions and 13 theorems, all standard axioms only.
- [Independent scope checks](verify_lean_scope/ScopeChecks.lean): 15 theorems
  compile, including explicit target expansion, n=0/1/2, legal swaps and fixed
  points, and distinct forward/reverse orderings of a 3-vertex path with no
  wrap-around edge.
- Three verifier-development failures are retained in their logs; they concern
  the verifier's declaration extraction or auxiliary proofs, not a failure of
  the unchanged author source. Only the final successful run is acceptance
  evidence for all independent probes.

No `sorryAx`, custom target axiom, or `native_decide` trust escape is used in the
accepted source or final accepted checks. This verifies the encoded statements
and named lemmas under Lean's usual kernel/dependency trust boundary, not the
unproved full conjecture.

## Reproduce and inspect

After obtaining the repository's pinned toolchain and dependencies, run from
its root:

```sh
lake exe cache get Mathlib/Combinatorics/SimpleGraph/AdjMatrix.lean Mathlib/LinearAlgebra/Matrix/Permanent.lean
bash audit/narayanan01/lean_check.sh
```

The finite author checks are:

```sh
python3 audit/narayanan01/complement_cycles.py
python3 audit/narayanan01/check_join_identities.py
```

The archived independent review scripts and original manifests preserve their
actual execution paths; the portable manifest for this publication is
`PUBLICATION_SHA256SUMS.txt`, interpreted from the repository root. Compiled
binary modules and downloaded dependencies are not committed.

No existing `Main` proof, old research branch, or CI workflow was changed.
There is no new GitHub Actions success claim for this checkpoint; Lean checks
were actually executed locally and preserved as above.

## Later CI follow-up — 4 December 2026

The original local-only checkpoint above is preserved as historical evidence.
The subsequent research workflow was checked directly at commit
`fdd33b81fcf151e9174118bbe93706e3501a25a8`:

[successful run 47313344339](https://github.com/hang4309/open-math-research/actions/runs/47313344339),
job `144974024243`, on `narayanan-01-20261201`.

Its log records the exact commit and the unchanged `Narayanan01.lean` SHA256
`7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`.
The Lake target completed successfully with the output `Replayed Narayanan01`;
this particular run used a cached module and is not claimed as a fresh source
compilation. The subsequent statement and axiom audit actually ran and printed
all eleven original declarations, each using only `propext`,
`Classical.choice`, and `Quot.sound`.

This verifies the stated foundational contracts at that revision, not a proof
of `Narayanan01.Conjecture`. The fresh issue retrieval, complete job log,
independent source/axiom checks, and exact evidence classification are retained
in [the R51 resumed issue audit](round51_resumed/issues/ISSUE_AUDIT.md).
