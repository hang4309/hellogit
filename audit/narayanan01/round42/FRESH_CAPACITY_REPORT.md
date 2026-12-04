# ROUND42 fresh independent capacity review

Role: independent verifier, not author. Scope: actual-column slot capacity,
original qualification, complete normalization, the C7 qualification window,
the two small-C6 certificates, and their integration into the frozen main proof.

## Decision

**No P0, P1, or P2 issue found in the reviewed scope.** The exact identities and
the two sufficient capacity certificates are valid under the stated hypotheses.
The frozen main proof preserves those hypotheses and does not turn failure of
the structural-zero component into a full legal-I Hall obstruction.

This decision combines the analytic review below with independently written
finite exact checks. The finite checks alone are not an all-parameter proof.
It does not certify the main permanent/Hamilton conjecture, every negative
source, or the new theta carrier proposed in the main proof's section 10.

## Frozen inputs and independence

The first file operation for this review was a SHA256 check of
`audit/narayanan01/round42/SLOT_CAPACITY.md`. It returned the expected hash
before that file was read:

`1dc26f030b7116ef181c747185e974b0c9a608b09c87a3ffbad4f91abd3c98bc`.

The final main proof was likewise hashed before reading:

`research/NARAYANAN_01_ROUND42.md`

`b33a84ff63b0e24e5435886edbce99b60e31be06403e00bd2957a504eb819473`.

The later frozen DENSE author note hash was confirmed as
`b1a50b567b472785dc004134e49c20136b6fc26e27bcbffddf2fe4029d7c6d7e`.
An earlier version of that note had supplied initial context; the current
integrated main proof supplied the final integration text. The general
source-spectrum/all-group review is a separate reviewer assignment.

Original mathematical definitions were read directly in ROUND21 sections 2–4,
ROUND25 sections 2–3, ROUND36 sections 2–3 and its direct operation-count
identity, and ROUND40 sections 1–2 and its global marked-direction argument.
ROUND41's pertinent root-class/current-ledger locations were also inspected.

`FRESH_CAPACITY_check.py` was written from those definitions. It imports only
Python standard-library modules. No author diagnostic, other reviewer's code,
or author PASS result was imported or treated as independent verification.
The independent dense-column tours and vertex allocation differ from the
author's q128 witness.

## Analytic review, independent of the finite execution

### 1. Exact structural count and missing-edge partition

Deleting the actual adjacent block beginning at j leaves the actual path
from a_(j+2) through a_(j-1). Closing it with z requires exactly the two
edges encoded by epsilon_(j+2) and epsilon_(j-1). Thus b_R is exactly the
sum of their products. The two old odd-cycle orientations remain different
actual rows, including when the old cycle is a triangle. Different borrowed
blocks have different restored matching pairs; no source duplication is
introduced by this indexing. For C4, the remaining endpoints being adjacent
does not replace the actual inverse path by a different arc.

The missing-cross count is a partition of the old circle against the old
matching into four disjoint classes:

1. z against the retained matching D;
2. z against the borrowed pair p_j;
3. R minus p_j against D;
4. R minus p_j against p_j.

Their cardinalities are exactly a, 2-epsilon_j-epsilon_(j+1),
T-d_j-d_(j+1), and chi_j. No F edge is counted as a G edge, and no
all-one root-word assumption enters this identity.

### 2. The full S0 + SK + SW identity

For each actual circle R, its 2|R| formal direction slots have total weight
B_R. Structural absence removes exactly 2(|R|-b_R) slots. Original
qualification removes exactly the remaining usable slots outside Q_R.
Each retained slot contributes its actual normalized weight w_R/W_s.
Subtracting these contributions from B_R gives the three displayed terms.
Summing over all actual circles gives 1-H_t because sum_R B_R=1.

Each selected source has W_s >= K(s) >= 1, so every occupied-slot deficit
is nonnegative. Complete W means all roots, borrowed pairs, legal patterns,
new directions, and odd channels. All positive parts in original K must be
kept separately. A zero positive-part K term does not imply zero actual
degree; this was independently tested below. The note correctly assumes
both zero K and zero actual degree when it asserts K=W for the relevant
satellites.

The decomposition locates existing column slack. It does not generate a
second W_s-1 row allowance. Spending it on incoming increments still requires
one restoration equation for each actual old row, as imposed in the main
proof's combined-loss construction.

### 3. Qualification window and global marked count

At the stated C7 interface, an inverse through a block with k U vertices
has 3-k old-circle U vertices and 4+k matching U vertices. Each old U
vertex has at most two U-neighbors, so it has at least 2+k missing edges
to the matching U vertices. Summing by distinct old endpoints gives
(3-k)(2+k). This proves the lower bounds 6,6,4 without depending on a
representative source direction or tour.

For k=2, the single remaining old U vertex sees exactly two of the six
matching U vertices. Every other relevant cross edge is present, because
the root and p endpoints are ordinary and the ordinary core is a clique.
Hence r=4 exactly. Of the L old roots, the two cyclic neighbors of the U
vertex each have eight actual outputs; the other L-2 roots each have
sixteen. This remains true at L=3. Thus D=16L-16, and zero satellite
degree gives the complete W=(4-4/L)/Phi and f=1/[16(L-1)].

The strict lower bound 4-6/L < Phi excludes every non-U–U block by its
TOTAL original K. The weak upper bound Phi <= 4-4/L includes every U–U
block, with W=1 at equality. The strict lower endpoint is necessary for
the uniform claim: realizable equality cases with r=6 and K=1 appear in
the independent checks.

Three vertices in an induced C7 span at most two edges, so a_* <= 2.
Every increased pool ancestor must recover six U matching vertices from
the current four. This requires a U–U borrowed block in R_*; no other
actual circle can supply it. At a fixed actual column, each such block
reconstructs only two old directions, independently of how many original
pool groups meet those rows. This is a global 2a_* bound, not a count
per pool. The test with a_*=2 explicitly has four distinct marked rows
and sixteen row/group incidences, illustrating why these must not be
counted interchangeably.

Since l>=4 and a_*<=2, the number 2(l-a_*) of ineligible direction slots
is at least the number 2a_* of possible marked directions. One distinct
ineligible slot per marked direction supplies w_R > (2/7)w_R. This proves
the asserted strict reserve inequality, including L=3 and a_*=0.

### 4. The small-C6 certificate

Choosing an ordinary old C5 root not adjacent to its unique U vertex
preserves ordinary neighbors on both sides of that U vertex. The inserted
U pair is therefore the unique actual U–U block of the new C6. All six
root-word entries are one, but exactly two of its twelve directions pass
original K in the window. Consequently S0(t;C6)=0 and SK(t;C6)=10w6.
Both possible marked directions together require at most (4/7)w6.

The displayed Phi is exact. For N=7q-158, q even >=100, N>=542 and
Phi=1167/370+1/[2(N-1)] lies strictly between 14/5 and 16/5.
The integrated main proof's wider q>=28 version is also valid: N>=38
gives the same strict inequalities. These inequalities are immediate
from monotonicity in N and the exact q=28 endpoint.

### 5. The 22 occupied C38 donors

At such a repair column, a C38 inverse has an all-ordinary old C37 and
eight matching endpoints: four U and four ordinary. Every old/matching
cross edge is present, giving r=0. All 37 roots have four pairs, two
patterns, and two output directions, so D=592. Other odd channels have
zero degree. Therefore K=W=4/Phi>5/4 and each actual direction carries
f=1/592. These donor slots are occupied; their current weight is retained.

The exact ratio w38/w6 is 5/37. Thus each genuine deficit satisfies
w38-f=w38(1-Phi/4)>w6/37. Eleven distinct slots supply more than
(11/37)w6, exceeding (2/7)w6 because 11/37-2/7=3/259.
Choosing eleven adjacent blocks and assigning their two old directions
separately produces 22 different identities. This pays both possible
marked edges simultaneously. It uses one existing column reserve and
does not alter the donor rows.

Both the C6 exclusion certificate and this C38 normalization certificate
are independently sufficient. They must not be added as two private
allowances for the same increments. The main proof explicitly treats
them as alternatives. Ordinary p within one block, across blocks, or
at ports satisfies the same cross-edge argument; a marked p does not.

### 6. Frozen main-proof integration

Main equations (42.1)–(42.5) preserve the original gate, every positive
part, complete normalization, actual direction counting, and all unchanged
ancestors in every actual circle. The qualification window is restricted
to the ordinary-clique C7 setting and fixed-U recovery. The general
chordal-core theorem is not used to assert that window on an arbitrary
ordinary graph.

The ordinary-root override is chosen as a property of an actual old row.
It replaces that row's fallback choice. Its repair columns have ordinary
roots, whereas the other two recipes have mark or U roots. Their output
root classes are disjoint. Equations (42.9)–(42.10) withdraw actual current
flow and combine all losses once per row before restoring one quarter on
each of four distinct exits. The resulting cap h*w_R is precisely the cap
paid by the local slot certificates.

The general fallback's single-zero argument is correct even for C4:
starts j+1 and j-2 cannot coincide modulo an even length >=4. This supports
the ell=5 boundary stated in the main proof, without importing a nonexistent
type-0 matching pair there.

The integration algebra for the requested structural shortage was also
checked analytically. The whole-group lower bound is equivalent to
29j>=2279; H>=4/5 gives lambda>=3/28. Two old directions, each with four
pool edges of weight 1/64, then give the shared lower bound Delta>=3/896
after combining losses and dividing by four exits. With at least three
ordinary vertices between consecutive marks, the six missed marks give
twelve distinct forbidden starts. Thus the exact full-column structural
reserve is 24w_J, with all other root words equal to one. The inequalities
24w_J<2/(j-1)<=2/737<3/896 are correct for the stated q>=128 family.
This validates the use of the local capacity certificates after that
specific structural component fails; it is not a deficient unrestricted cut.

Section 10 expressly says the new theta carrier's all-cover shared-capacity
proof is not supplied. The report makes no claim to complete that route.

## Finite exact execution and its boundaries

The independently written checker was executed once, successfully, using
the exact argument vector and interpreter recorded in
`FRESH_CAPACITY_execution.json`. Exit code was **0**, stderr was empty,
and elapsed time was approximately 12.25 seconds. Raw stdout and stderr
are retained unchanged.

| Check | Independently executed coverage |
| --- | --- |
| Root-word inverse count | All 336 binary root words at lengths 4, 6, 8; 1,248 actual reconstructed old-direction slots; actual target membership checked through legal I operations |
| Missing-cross partition | 432 exact comparisons against direct missing-edge counts, including unusable formal blocks and absent/present chord/cross-edge extremes |
| Qualification windows | 21 actual interface targets at L=3,5,7; a_*=0,1,2 where realizable; exact lower, interior, and upper Phi values realized by actual even-length skeletons |
| Full current ledger | Exact rational S0+SK+SW equality with every actual inverse channel and complete K/W, including models with other positive channels |
| Global marked scope | Actual old directions reconstructed once; original U/root/all-matching/alternating-matching pool test; four group incidences per marked row retained without multiplying the row count |
| Dense complete columns | Three q=100 targets: ordinary p within one block, across blocks, and at ports; each includes all six actual inverse channels |
| Occupied donor identities | All 22 assigned donor identities per dense case reconstructed; complete 592-output rows explicitly constructed for each assigned direction |

The q=100 targets each have 1,400 formal inverse-direction slots and 1,386
structurally usable slots. Their C6 has two qualified directions, each
C38 has all 76, and the chosen giant tour has 1,062 qualified directions.
The giant's positive baseline is included throughout. The C6 baseline is
1/32 and each C38 baseline is 19/148. In all three cases, either certificate
separately pays both increments while retaining the exact six-channel H.
Exact rational loads and slot histograms are in `FRESH_CAPACITY_results.json`.

The checks also deliberately reproduce these failures outside the hypotheses:

- At the strict lower Phi endpoint, a non-U–U inverse with r=6 has original
  K=1 and cannot be declared excluded. For example the L=7 boundary uses
  Phi=22/7. The L=5 equality case is present among the recorded interfaces.
- Adding a positive other odd channel changes an operated-only K=14/15
  into full K=34/15. Dropping other channels would misclassify this row.
- A retained channel can have K contribution zero but degree two. In the
  exact upper-window control the full row has K=1 and W=33/32, so the
  asserted K=W equality would fail without the zero-degree hypothesis.
- A connected original-domain row can have K=0 and complete W=4/3.
  Actual degree is therefore not a replacement for original qualification.
- Replacing an ordinary conflict endpoint by a foreign mark gives 34
  missing old-circle/matching cross edges in the local C38 donor interface.
  This is a local cross-edge negative control, not a separately constructed
  full-cover counterexample or an extension of the certificate to marked p.

These are expected boundary controls, not defects in the author statements.
The tests use specified local interfaces and specified actual columns;
they do not enumerate graphs by size or certify arbitrary n computationally.
The final main-proof review was performed after the existing checks and did
not trigger optional additional tests. Code, raw results, and execution
records were then frozen unchanged.

## Evidence files and limits

The independent code, result JSON, raw stdout/stderr, real execution record,
final integration record, this report, and their SHA256 hashes are all under
the `FRESH_CAPACITY_` prefix. Input and output hashes are recorded separately
from the analytic conclusion. The final hash manifest excludes its own hash.

Only these independent review artifacts were written. No author file or main
proof was edited; no git write, issue action, network contact, protected-file
change, or Lean/Lake/CI execution was performed by this reviewer. No such
execution or formalization claim is implied by this review.
