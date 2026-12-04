# R51 independent candidate review: checkpoint verdict

## Verdict and exact binding

**APPROVED for the stated simultaneous local restoration certificate only.**
No P0 or P1 mathematical defect was found in the frozen checkpoint reviewed
here. This is not approval of a complete new-source table on the modified
graph, a universal replacement mechanism, or the original permanent
inequality. Those claims are expressly absent from the reviewed checkpoint.

The baseline repository HEAD was independently read as
`fdd33b81fcf151e9174118bbe93706e3501a25a8`.
The reviewed manuscript was hash-verified before being read and frozen as
`ROUND51_checkpoint_reviewed.md`, SHA256
`008f33e1543916536f280bda61ccae71617b5244240b992133f1bc60848a764b`.
This verdict binds that snapshot, not an unspecified later manuscript.

The reviewer read HANDOFF 50.7, R21, R25, R27, R36, R49 and R50; reconstructed
the operations from their definitions; and wrote and actually executed an
independent exact-rational program. No interrupted R51 draft or prior control
program was read or imported. No main manuscript, Lean implementation, Git
commit or external service was changed by this reviewer. All reviewer outputs
are confined to this directory.

## 1. Physical operations and the root change

The exact F-core consists of the original 18 R50 edges, with no 04, and the
new edges x0, x5, x10. Ordinary vertices see all twelve core vertices and one
another. The four satellites have only their original bridges to 0.

Fix a complete old direction in C_shift. Its matching is
`{08,79,56}`; its unique nonsatellite odd circle Q contains consecutive 10,x;
and its other four odd circles are the complete satellites. The other neighbor
of each of 10 and x is necessarily ordinary: all other core neighbors of each
root belong to the matching. This also handles the possible Q=C3 case, where
the two outer ordinary neighbors coincide.

At root 10, the neighbor x sees exactly 0 and 5 among matching endpoints.
Consequently borrowing 56 has one legal cross pattern and two directed
outputs, borrowing 08 has one pattern and two outputs, and borrowing 79 has
no legal pattern. The first two output sets reconstruct the complete T10 and
V10 groups, respectively. The original core-first selector applies, since all
retained odd supports are satellite supports; every retained even tour is
included literally. Thus the two nonzero borrow choices are precisely the
opposite active-pool returns, not alternative exits outside the pools.

At root x, its other Q-neighbor is ordinary and the neighbor 10 sees precisely
9 from the pair 79. Borrowing 79 therefore has one legal pattern and two actual
directed outputs. These retain exactly `{08,56}`. Their reconstructed support
is `{x,0,8,5,6}`, whose induced graph contains the triangle 0-6-8-0. It cannot
be any induced C5, including a newly created support using x. A C7 or longer
R25 source has a different matching-size signature. Thus both exits are
outside every original R25 pool, without a new-support enumeration.

The proposed strengthening, communicated after the checkpoint froze, is
also valid analytically: **these are all R25 collisions of every C_shift
row.** After borrowing 56, the remaining endpoints induce exactly the path
0-8-7-9; only core vertex 10 is adjacent to both endpoints and to neither
internal vertex. After borrowing 08, the remaining endpoints induce exactly
6-5-7-9; again only 10 closes this induced path. Ordinary roots see all four
endpoints and fail the induced-C5 condition. After borrowing 79, the endpoint
graph already contains triangle 0-6-8, so no root works. Satellite channels
have zero actual I degree. This proposed addition was not silently inserted
into the frozen manuscript. The fixed-core transcription check is recorded
separately in `constant_and_support_checks.py`.

## 2. One old row and one receiving column

At each physical pool use its own complete old load H and
`rho=max(0,H+h-1)/H` when H>0, otherwise zero. R50's exact inequality
`0<=rho<=h` applies to the current graph. No equal-H assumption is needed.

All four pool edges of one row operate the same Q and have the same normalized
old weight `c=beta_Q/W`. With h_T=1 and h_V=1/2, its one combined loss is

    ell = c sum_(two T pools) rho + c sum_(two V pools) rho <= 3c.

Restoring ell/2 on each of its two x-root exits preserves that complete old
row's unit mass and nonnegativity. No pool name receives a separate row
balance. The original K gate supplies W>=K>=1; its effect is used exactly once.

At any receiving column the root is x and its full matching is `{08,56}`.
The borrowed pair 79 identifies one actual adjacent block in one actual even
circle R. The inverse reconstructs at most two old Q directions. These are
the only selected C_shift inverses at that physical column, independently of
the number of origin-pool descriptions. R21 gives `beta_Q=w_R`, so their
combined increment is at most `3w_R`.

Root x misses 7. If 7 occupies cyclic index j, the starts j+1 and j-2 are
different for every even |R|>=4 and both give structurally illegal inverse
blocks. They provide one reserve of four missing direction slots, of mass
`4w_R`. Hence `Delta<=3w_R<4w_R<=S0_R`. The complete old table remains in

    1-H = S0+SK+SW.

All unchanged inverse directions and every other physical circle are retained
in this identity. Therefore H+Delta<=1 for all C_shift receiving columns
simultaneously. This does not grant capacity to another repair policy at the
same x-root columns: any such traffic must be added to the same column budget.

## 3. General root-change sufficient condition

The reviewed argument is an instance of the following reusable **conditional**
criterion, not a claim that arbitrary graphs satisfy its hypotheses.

Suppose all lost edges of an old row use one actual old Q and have common raw
weight beta. Let its disjoint physical pool classes have cardinalities d_i
and bounds rho<=h_i. Choose a positive number a of actual legal exits obtained
by releasing any allowed root on the same Q, using the complete original
matching and retained cycles. Require that these exits avoid all columns with
positive new demand, and restore the single loss uniformly. Then

    ell/a <= [(sum_i d_i h_i)/a] beta/W
           <= [(sum_i d_i h_i)/a] beta.

At each receiving column, sum the bounds of **all** selected actual inverse
directions of each actual borrowed block. The resulting block caps must fit
the union of actual missing direction slots, with disjoint unions between
separately charged clusters, or fit the remaining complete S0+SK+SW directly.
The graph must separately establish exit legality, pool exclusion, actual
inverse multiplicity and missing-slot witnesses. Changing the released root
does not itself prove any of those facts.

For the candidate, `(d_T,d_V)=(2,2)`, `(h_T,h_V)=(1,1/2)`, a=2, and the cap
is 3/2 per inverse. One actual block has at most two directions, giving cap
3 against a single four-slot witness. If losses arise in different Q channels,
their different raw coefficients must remain in the numerator; the same-Q
formula cannot be copied unchanged.

## 4. Unbounded witness: analytic calculations checked independently

For every even N>=60, q=5N-7 is odd. Four pure C_Ns use 4N ordinary vertices;
Q uses the six core vertices 10,x,1,2,3,4 and N-7 remaining ordinary vertices.
Its length is N-1 and the complete graph order is n=5N+25. The stated cyclic
word has only the core adjacency 10,x; every other successive core occurrence
has at least two ordinary vertices between it.

The six exact matching-cross nonneighbor counts are 3,4,5,6,6,3, so r_Q=27.
Each satellite has r=29 and both its original positive-part K term and its
literal I degree are zero. At every release of Q, at least one cyclic neighbor
is ordinary. Therefore the double-absent correction in R36's identity is zero,
even beside the adjacent core pair 10,x. This gives

    D=12N-120, beta_Q=1/(10N),
    original K=complete W=(6N-60)/(5N)>=1,
    c=1/(12N-120).

The equality W=K belongs to this witness and is not an assertion about all
old inverses into its target columns.

For each individual actual T10 or V10 pool, each of its four pure C_Ns
provides 2N actual inverse directions with r=2, D=12N-20, and
K=W=(6N-10)/(5N)>=1. These distinct inverse sources alone imply

    H_pool >= 4N/(6N-10)>1/2.

This proves positivity of both loss terms in the same old direction:

    ell_T=2c>0,
    (N+5)c/(2N)<=ell_V<=c,
    5(N+1)c/(2N)<=ell<=3c.

The lower bound is applied to every physical pool separately. It does not
replace the other old inverse traffic by zero or identify different columns.

## 5. Actual independent N=60 execution

`independent_control.py` was frozen before execution with SHA256
`f5aa3ae504c27bc60547d0e974fe73b5bf1ef27f8d1da67b9e23188cfef64f62`.
The before/after script hashes agree. The actual run started
2026-12-04T11:42:25.596915+00:00 and ended
2026-12-04T11:42:27.786904+00:00, returned exit 0, and had empty stderr.
The exact receipt, stdout and stderr are retained. There was no earlier
failed execution of this independent control.

The program independently constructs the entire graph, literal directed
cycles and the selected row. It enumerates every selected-row release,
matching-pair choice, legal attachment pattern and actual output direction.
For each of the six actual columns it then enumerates every adjacent-block
direction slot in every actual even circle, reconstructs each complete old
source, applies the original K gate, and sums the full W over all five odd
channels using literal adjacency tests. Rational numbers use Python Fraction.

| Measured object | Exact observed value |
| --- | ---: |
| q, n | 293, 325 |
| Selected r_Q, D, K, W | 27, 600, 1, 1 |
| Actual T10, V10, x-root exit edges | 2, 2, 2 |
| Root-10 borrow-79 edges | 0 |
| All actual selected-row outputs | 600 |
| All actual selected-row R25 outputs | Exactly the four named T10/V10 pools |
| Actual receiving/pool columns | 6 |
| All inverse direction slots | 3,600 |
| Literal legal inverse slots | 3,512 |
| Original-K-qualified inverse slots | 3,512 |
| Distinct complete old inverse sources | 3,192 |
| Original-K-qualified distinct old sources | 3,192 |

All six full ledgers satisfy `H+S0+SK+SW=1` exactly, with SK=0. Reversal-paired
columns have equal numerical loads, leaving three numerical classes:

| Column class | Complete H | S0 | SK |
| --- | --- | --- | --- |
| Each T10 pool | 4643956917659615461/5425193270620673550 | 7/300 | 0 |
| Each V10 pool | 7613960118470137/8889119315062350 | 7/300 | 0 |
| Each x-root exit | 7576745934357827/8864503504995600 | 2/75 | 0 |

The two loss terms and their single sum are

    ell_T = 1/300,
    ell_V = 1584700230469481/1142094017770520550,
    ell   = 10783360579409099/2284188035541041100.

Each old direction restores ell/2 at each exit. Thus both selected old
directions together add ell, approximately 0.004720872542726069, to each
physical x-root column. The final full load is approximately
0.8594496151156117, leaving approximately 0.1405503848843883. The proof uses
only the one four-slot missing-7 reserve; this larger complete residual is
not reissued as another independent resource.

`columns.json`, `inverse_slots.json.gz` and `complete_sources.json.gz` contain
the full exact ledgers, not only summary PASS labels. `summary.json` includes
the observed source K/W/degree distribution. It exhibits several unchanged
sources with W>K; the witness equality W=K was not copied to them.

## 6. Scope and remaining obligations

The local checkpoint is mathematically reviewable and approved. Its complete
old H includes all original-K-qualified R21 inverses on the modified graph.
Its newly restored traffic comprises all C_shift rows and only that stated
policy. New supports, other affected old rows, U10/single-active T10 behavior,
or other arrivals at x are not certified by this local proof. A prospective
long-cover common table is a separate claim and requires a separately bound
review. The N=60 finite control is corroboration of the local analytic result;
it is not evidence of an unrestricted all-graph statement.

No proof or counterexample of the arbitrary-n symmetric-0/1 permanent
inequality, no unrestricted deficient R36 cut, and no claim of failure for
all root/borrow policies is made here.
