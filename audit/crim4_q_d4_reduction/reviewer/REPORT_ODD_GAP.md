# Independent review: odd J/W supports and the final two-condition B test

## Verdict and severity

**APPROVE** G(J_d)=G(W_d)=1 for all odd d>=3, the actual M45
exclusion U3!=1, and the resulting exact two-condition equivalence for
B_d=(1,0,0,1,1,d,1). The word "two" counts unresolved conditions;
it does not assign SG value 2 to B. No B, A, H, parent, general-Q,
or staircase equality is established.

- **P0: none found.** Both positive proofs have complete legal option
  tables, a zero option, and a valid exclusion of one for every option.
- **P1: none found.** The affine collisions, d=3 endpoint, source domains,
  and eight local reply identities have no unresolved defect.
- **P2: scope limitation only.** Author execution/provenance claims were
  deliberately not inspected. The earlier five-condition and
  three-condition equivalences remain true frozen stages; the present
  two-condition equivalence is the latest reviewed refinement.

The preceding three reports and manifests were sealed before this final
mathematical input was opened. No publication draft or current author
archive/code/output was accessed during the mathematical review.

## Frozen input and accepted contracts

The expected SHA-256 was checked before reading:

    c59dc979f2eacfa1289d9c85786c37f0844f07bf2729b9bf4cb72930f754f51b
    CRIM4_Q_D4_ODD_GAP_REPLIES.md

The accepted commit is `b7084d4cd0c3bdc12126109f3278a7b51a7d896c`.
All five source hashes in the supplement match the fixed accepted source
snapshots already read in the preceding reviews. The exact old contracts
are:

| Contract | Source / domain check |
|---|---|
| (2,t)=(1,0,t)=3 at positive odd t | S2 Section 2.2; t=d>=3 or d+2>=5 |
| (1,0,1,d)=2 at positive odd d | Four II.2; d>=3 |
| (1,2,t)=2 at positive odd t, 1 at even t>=0 | Four III.3 (3.1); t=d or even d-1>=2 |
| (1,0,0,1,t)=1 at positive odd t | Four II.2 (2.2); t=d or d+2 |
| (1,0,0,t,0)=3 at positive odd t | Four III.2 (2.3); t=d+2>=5 |
| (1,1,1,d,1)=1 at positive odd d | Three-left interface (1); d>=3 |

The separate even-S input is exactly the previously reviewed frozen
gap manuscript, SHA-256
`d07d2a06fa4c053b164677d5bb51c3ca5d9579a18d6ac504b446891f5f8b063c`.
Its S_c=(1,0,0,2,c)=1 theorem is used only at even c=d-1>=2.
Its proof and actual S_0 were already reviewed independently and sealed;
they contain no J or W dependency. The main manuscript is not needed
to prove J or W in this supplement.

## Complete one-step tables and infinite-domain collisions

The reviewer reconstructed operations from the two defining tuples,
not from the author's implementation. All positive decrements, adjacent
merges, and final deletion are present. The independently generated
children and grouping match the mathematical text exactly.

| Parent | Raw operations | Different children | P rows | Non-P rows |
|---|---:|---:|---:|---:|
| J_d=(1,0,2,d) | 7 | 6 | 1 | 5 |
| W_d=(1,0,0,2,d,0) | 9 | 6 | 1 | 5 |

For J, M12=M23 is the sole group. For W the groups are
M12=M23=M34 and M56=drop. The leading-zero cases are exact:
J D1 trims two leading zeros to (2,d), while W D1 trims three
leading zeros to (2,d,0). No internal or terminal zero is discarded.

Each table has 15 different-row comparisons. For each, 11 pairs have
different tuple lengths, three pairs have a contradictory fixed
coordinate, and one pair has the unique possible root d=0, outside
the domain. The latter pairs are J M34=drop and W M45=M56/drop.
All 30 affine systems are preserved in `odd_gap_derived.json` and
stdout. There is no additional collision at d=3 or anywhere in the
infinite odd domain.

## Literal DFA proofs, with no sampled inference

The old DFA source is parsed only for its literal transition tuple and
accepting set. Each variable row is independently converted to
u E^(d+b) v and checked at the finite seed exponent 3+b. The resulting
state r satisfies delta(r,EE)=r. Writing d=3+2k proves the final state
for every k>=0. Every prefix, seed, fixed-point identity, tail, and
final state in the supplement matches this independent computation.

The final states of J's six rows are 5,5,5,12,5,2. The final drop is
the fixed word ENNEEN, read directly to state 2. The final states of
W's six rows are 2,5,12,5,12,12. Thus J drop and W D1 are P and
supply zero. Rejecting states alone are never interpreted as exact
positive nimbers.

The smallest variable exponent is 2 at a d-1 coordinate. At d=3,
the J reply uses old even Y_2 and the W replies use the already proved
S_2. Both positive theorems include that exact parameter. No positive
theorem restricted to c>=4 is invoked at c=2.

## Complete mex proofs and eight actual replies

J's five non-P children are excluded from value 1 as follows:

| J operation(s) | Exact child | Complete reason |
|---|---|---|
| D1 | (2,d) | Accepted SG 3 |
| D3 | (1,0,1,d) | Accepted SG 2 |
| D4 | (1,0,2,d-1) | Actual M12 to (1,2,d-1)=1 |
| M12/M23 | (1,2,d) | Accepted SG 2 |
| M34 | (1,0,d+2) | Accepted SG 3 |

Together with its P drop this proves mex 1. It needs neither induction
on J nor an assumed value at J_1.

W's one P row is D1. Its M45 child has accepted SG 3 at positive
odd parameter d+2. Every other non-P row has an actual SG-1 reply.
All eight reply identities used by the supplement were reconstructed:

| Source | One operation | Exact target |
|---|---|---|
| J D4 child (1,0,2,d-1) | M12 | Old (1,2,d-1)=1 |
| W D4 child (1,0,0,1,d,0) | Drop | Old (1,0,0,1,d)=1 |
| W D5 child (1,0,0,2,d-1,0) | Drop | Companion S_(d-1)=1 |
| W zero-merge child (1,0,2,d,0) | Drop | Newly proved J_d=1 |
| W common M56/drop child (1,0,0,2,d) | D5 | Companion S_(d-1)=1 |
| U3=(1,0,0,1,1,d,0) | M45 | Newly proved W_d=1 |
| U4=(1,0,1,1,d,1) | M12 | Accepted (1,1,1,d,1)=1 |
| U5=(1,0,0,1,d+1,1) | M56 | Accepted (1,0,0,1,d+2)=1 |

W D5's drop removes its final zero and leaves the full S_(d-1)
tuple. W's common M56/drop child is S at an odd parameter, but no
exact value for that odd S is assumed: decrementing its positive fifth
coordinate reaches an even S with known value 1. This proves only that
the child is not 1, which is exactly what W's mex requires.

Thus W has a zero option and no one option. Its SG value is 1.
The dependency order is accepted old inputs -> J, independently
proved even S together with J -> W, and W -> U3!=1. There is no
backward use of a B, A, H, or original-parent value.

## Exact latest B condition

The earlier complete B table has two P rows, D1 and drop, and three
other already excluded rows, D4/M45/M67. Its five previously unresolved
rows correspond to D5,D6,D7,M12/M23/M34,M56.

The three actual SG-1 replies just checked exclude D7 (U3), the
zero-merge group (U4), and M56 (U5) from one. The only unclassified
no-one conditions left are the literal children

    U1=(1,0,0,1,0,d,1),
    U2=(1,0,0,1,1,d-1,1).

The reviewer checked that the two zero rows, six completed no-one rows,
and these two remaining rows form a disjoint partition of all ten
different B options. Since zero already occurs, the complete mex gives

    G(B_d)=1 iff G(U1)!=1 and G(U2)!=1.

Negating this gives B_d!=1 iff U1 or U2 has value 1. Neither side is
proved unconditionally. No exact SG value for U1 or U2 is supplied by
their non-P status. The new U3 certificate excludes one only; it has
not been turned into an exclusion of two or three.

The frozen five-condition and three-condition versions remain logically
true. The present two-condition version is the final reviewed refinement
of this package. No original D4 closure follows from it.

## Evidence and final mathematical boundary

The narrow new checker is `odd_gap_review.py`, using the already sealed
reviewer-owned `symbolic_core.py`. Full generated tables, 30 affine
solutions, eight legal edges, and the exact B partition are preserved in
`odd_gap_derived.json` and `runs/odd-gap-symbolic-review-r1/`.
The actual run's command, exact source, source hash, stdout, stderr,
and exit code are retained. It exited 0 with empty stderr. No failed
mathematical checker execution occurred in this pass.

Across the four reviewed mathematical objects, the named parameterized
inventories total 14 tables, 155 raw operations, 130 successor rows,
and 613 distinct-row pair comparisons. The separate actual fixed S_0
base (seven operations, four children) is additional and is not mixed
into those denominators. These are finite symbolic proof obligations,
not SG samples or an exploration of a game tree.

No SG evaluator/recursion, game-tree expansion, parameter sweep/sample,
old executable/test/certificate/CI run, or current author executable
was used. All mathematical input exposure followed the four hash-first,
review-then-seal stages. The main note's original-parent scope remains
13 closed/5 open exclusions on odd d>=5, and 12 closed/6 open at d=3;
original D4 remains open in both domains.

This report and evidence are sealed by `ODD_GAP_SHA256SUMS.txt` and
`ODD_GAP_SHA256SUMS.sha256.txt`. Mathematical review ends at this
seal. Subsequent work is limited to byte binding and publication-scope
checking; no further research or mathematical expansion is authorized
as part of this reviewer pass.
