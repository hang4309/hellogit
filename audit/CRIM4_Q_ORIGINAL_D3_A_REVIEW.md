# Q / original D3: audit of the exact A residual reduction

## Accepted scope

The new result is a **conditional reduction**, not a value-two theorem for A.
For odd d>=3, let

`A_d=(1,1,0,0,1,1,d,1,1)`.

The frozen [mathematical manuscript](../research/CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md)
proves A>=2 and an exact nine-condition pointwise criterion for A=2. It also
proves the equivalence between A=2 over the whole odd domain and eight
noncentral exclusions over that domain together with the actual fixed C2
exclusion. None of these remaining exclusions is promoted as established.
Original D3 remains open; the parent ledger remains **15/18 for odd d>=5**
and **14/18 at d=3**.

The mathematical file SHA-256 is
`033187404c5da243c7f966877d5ed0c2080d2bc12e65c69a8a60c2a47f3d3876`.
All old source contracts are fixed at the actually published commit
[`ee122279bf7c7bce1fcaefb3719df269100e0562`](https://github.com/hang4309/open-math-research/commit/ee122279bf7c7bce1fcaefb3719df269100e0562).
The old P/N automaton theorem and accepted positive contracts are inputs;
their transitive proof history is not re-proved by this review.

## Complete table and exact uses of prior results

The one new complete table has 16 legal composition operations and 14
distinct children. Exactly M23=M34=M45 coincide. The full affine row-pair
comparisons and EE fixed-point identities cover every odd d>=3, including
the actual central exponent 2 at d=3.

Five rows are already excluded from two:

| A row | Exact reason |
|---|---|
| D1 | `(1,0,0,1,1,d,1,1)` is P by its full-domain DFA identity. |
| drop | `(1,1,0,0,1,1,d,1)` is P by its own full-domain DFA identity. |
| D9 | `(1,1,0,0,1,1,d,1,0)=1` uses the exact old OAE prefix and suffix theorem. |
| D5 | `(1,1,0,0,0,1,d,1,1)` has drop to the old exact value-two target `(1,1,0,0,0,1,d,1)`. |
| M23/M34/M45 | `(1,1,0,1,1,d,1,1)` has local M23 to the old exact value-two target `(1,1,1,1,d,1,1)`. |

The three positive old contracts actually include odd d=3. Rejecting DFA
states supply no positive nimber. The two-step paths from A through its
children are used to exclude those children from two; they are not treated
as direct value-two options of A.

Zero and one occur among A's options, so A>=2. The nine residual row labels
are D2, D6, D7, D8, M12, M56, M67, M78 and M89. At a fixed d, A=2 holds
if and only if all nine children avoid two. If a residual child has value
two, the options contain 0,1,2 and A>=3.

## The actual central boundary

Write `C_c=(1,1,0,0,1,1,c,1,1)` for even c>=2 and let N_d denote the
eight noncentral residual tuples displayed in the manuscript. The exact
global statement is

`[for every odd d>=3, A_d=2]`

`iff [C2!=2] and [for every odd d>=3, every member of N_d avoids two]`,

where `C2=(1,1,0,0,1,1,2,1,1)`.

Necessity follows because these positions are actual options, with C2 an
option of A3. For sufficiency, the base is A3 using the assumed C2
exclusion. At odd d>=5, C_(d-1) has an actual D7 reply to A_(d-2).
The induction rank `(d-3)/2` drops by one. This proves an equivalence
between unproved conditions, not an unconditional A=2 assertion.

The tempting alternative base is checked literally:
`A1=(1,1,0,0,1,1,1,1,1)` is conjugate to
`I3=(1,1,1,1,1,3,1)=X3(5,1)`. The old result only supplies I3>=2 plus
unresolved conditions for equality. It cannot replace the different,
already proved O1 base, whose conjugate is X3(4,2). Although C2 has D7 to
A1, the lower bound A1>=2 does not prove C2!=2.

## Role separation and evidence limits

The author, independent Reviewer and new fresh-context Verifier are separate
agents. The two independent readers checked the frozen proof hash first,
read actual fixed-commit contracts, independently reconstructed the named
one-layer operations, and executed their own narrow symbolic programs.
They did not use author programs or self-test observations. The fresh
Verifier did not receive Reviewer code or decisions. Their exact reports,
execution histories and file hashes are linked in the evidence table below.

The proof accounting is **one complete table, 16 raw operations, 14
within-table rows, 91 affine pair comparisons and 14 EE profiles**. Five
specified edges, one literal OAE prefix and one fixed conjugacy are checked
separately. No new exact positive-value family or complete mex equality is
claimed. The older O-M89 package's seven tables and six mex arguments are
not recounted here, and the previous unreviewed Dsrc full-table exploration
is not an input to this acceptance.

No SG evaluator, recursive game tree, parameter sweep, old checker, CI or
Lean formalization is used. The unchanged final Verifier's publication-path
replay is only an assembly check, not another independent mathematical
review. Execution history and any intermediate implementation corrections
are retained in the individual reports rather than silently discarded.

## Precise next obligation and current remote history

The actual local edge from the original D3 source is

`(1,1,0,1,1,1,d,1,1) --D4--> A_d`.

An eventual A=2 theorem would close original D3. The present reduction
does not. The next selected obligation is exactly

`G(1,0,0,0,1,1,d,1,1)!=2` for all odd d>=3,

the A-D2 child. Its own table has not been expanded here. Original-parent
equality, X5(6,2)=2, general Q=3 and the staircase formula remain open.

The prior O-M89 publication was actually confirmed at commit ee122279:
all 61 changed blobs / 1,004,564 bytes matched, as did the raw HANDOFF,
main proof and audit. Its exact [confirmation](q_original_d3_a/provenance/om89_postpublication_confirmation.json)
is retained. That commit has sole parent O-D2 714b; O-D2 itself was recovered
without repeating its uploaded tree. These are prior observed publications,
not guesses about the commit containing this new audit.

The [external snapshot](q_original_d3_a/provenance/external_snapshot.json)
at 2026-12-01 00:21:12 UTC / 08:21:12 UTC+8 still lists Claude issues
#16 and #17 without new comments. The accessible personal Gmail query
returned only the known, previously read #11 notification, with no new
Q audit message. Current work remains exclusively in Q. Publication must
preserve PR #5 as Open/Draft/unmerged and leave main unchanged at
`f82d7321cad795548e12c22adcfe503092250e91`; the commit uses `[skip ci]`.
This audit records proof acceptance and preparation, not its own future
remote publication success.


## Frozen independent evidence

Both independent reports accept the exact conditional scope above and report no P0/P1 defect. The Reviewer reports no P2 gap. The fresh Verifier labels the explicitly unproved residual conditions, lack of an exact A value and lack of a new parent closure as retained P2 scope limitations; these are not additional defects in the conditional claims and remain open. Their original packages and run records are preserved without modification.

| Evidence | SHA-256 |
|---|---|
| [Reviewer report](q_original_d3_a/reviewer/REVIEW_REPORT.md) | `4f909937080b3f7471f6371bb0d400d23abcc19c5ad72a214521eed113d25586` |
| [Reviewer program](q_original_d3_a/reviewer/verify_a_reduction.py) | `9dd62d1952af7aad7fb60abc76c98e87a856116c9d1b11077421eb66a1fc4fc2` |
| [Reviewer observations](q_original_d3_a/reviewer/run_001/observations.json) | `46c13c18459534c6c5adb4d445293f24956ec2634827b43c5f844f34951efcac` |
| [Reviewer math manifest](q_original_d3_a/reviewer/MATH_SHA256SUMS.txt) | `05361fef9e7738f1d8390dc12f5fbdbe4ea356cdbae22675b636283799219856` |
| [Fresh Verifier report](q_original_d3_a/verifier/VERIFIER_REPORT.md) | `f015ce031c56675c614adcae8720424db3ecb53bfdc50f605f270d5a4d2bf976` |
| [Fresh Verifier program](q_original_d3_a/verifier/verify_a.py) | `bab8b03feee61d7283ee271094111f6746f40522378f4f6af2aefead7ad86ffb` |
| [Fresh actual evidence](q_original_d3_a/verifier/run_001/evidence.json) | `a9bf6f9e9396b7625b849433fd70735c42b657303fbae1c16c2b3387df217dbb` |
| [Fresh frozen manifest](q_original_d3_a/verifier/SHA256SUMS.txt) | `8872edbb2780208d27d3030aafaa9126e83130981abe98248fcbeaa273ddeabc` |
| [Separate navigation/body review](q_original_d3_a/reviewer/NAVIGATION_REVIEW.md) | `4bc3666807ceb3f82adecde78c4f20bf71e290f4f015e0c51ce684b78ccc136d` |
| [Final-path replay receipt](q_original_d3_a/publication_replay/execution.json) | `3930d235f65e68d8c5a8a6ac209cc01b9b068e707b61a623c94b16ff06341cf2` |

The final publication-path replay exited 0 with empty stderr and the same program bytes. All stable mathematical observations, old-source bindings and proof hash match the accepted run. The evidence JSON includes actual paths, argv and start/end times, so its whole-file hash is intentionally different; the [replay receipt](q_original_d3_a/publication_replay/execution.json) records the exact differing metadata fields. No old execution is relabeled as this replay.

See the [acceptance gate](q_original_d3_a/acceptance_gate.json), [reproduction README](q_original_d3_a/README.md) and repository-root [SHA-256 manifest](q_original_d3_a/SHA256SUMS.txt). The manifest excludes itself. The independently inspected aggregate body is retained at [its exact reviewed bytes](q_original_d3_a/provenance/aggregate_body_reviewed.txt); this final section only attaches actual evidence identities and the actual replay receipt.
