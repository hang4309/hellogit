# ROUND45 independent supplement: arbitrary bipartite closures and positive withdrawal

Reviewer: `/root/audit_issues`. Date: 2026-12-04 (UTC+8).
This reviews the two explicit follow-up propositions sent by root: the
arbitrary finite B–C closure extension and the new +5–8 positive-withdrawal
family. It supplements the reviewed three-root draft SHA256
`4e08bb2b0fe0945fb223aef3b434a0ca9559111236011aa481a8fac4135f32ce` and
`r45_common_flow_review.md`. It does not use the fresh N=56 verifier's code,
data or report. No new enumeration, local Lean build or CI run was performed
for this supplement.

**Verdict:** both proposed analytic extensions pass, with the explicit
domain and empty-cover qualifications below. They can be included in the
manuscript. The same-side-edge example is a genuine boundary of the stated
three-root rule, not a Hall counterexample.

## 1. Exact arbitrary finite closure domain

The vertex parts A=(0,1,2,3,4), B, C, O and the four satellite supports must
be mutually disjoint. The only core edges are the four path edges of A,
all 4–B edges, all 0–C edges, and an arbitrary nonempty J contained in B×C.
There are no B–B, C–C or other core edges. O is a completely joined ordinary
clique of even size q>=2. Each satellite is an induced C5 with just one
bridge to 0 and no other outside adjacency. Put s=|B|+|C|, even and at
least two; fix the core-before-satellite selector order.

These hypotheses do not say that ambient F is triangle-free: ordinary
vertices give triangles, and every original-qualified R21 row remains in
the complete baseline.

After deleting 1,2,3 the core is bipartite with parts `{0}∪B` and `{4}∪C`.
An induced 0-to-4 path is necessarily `0-c-b-4` with bc in J. Any longer
alternating path has both an extra 0–C chord and an earlier B–4 chord.
Thus every induced core odd cycle of length at least five is exactly
`A∪{b,c}` for an edge bc in J, an induced C7. Ordinary universality and
the satellite bridges exclude other induced long-odd supports.

Every actual R25 full cover therefore uses one such C7 and all four
satellites, with the original selector. The residual core has s-2 vertices
and the residual graph is its join with O. The theorem must quantify over
actual long-even covers and must not assume that every q produces one.
For example s=2,q=2 leaves only a K2 and gives no R25 source.

The proposed nonempty sufficient range

`even q >= max(4,s-2)`

is correct. If s-2=0, use the ordinary C_q. Otherwise alternate the s-2
remaining core vertices with s-2 distinct ordinary vertices and insert all
remaining ordinary vertices along an edge incident to an ordinary vertex.
The size is even and at least four; every required edge is present. This
is a sufficient construction only, not a restriction of the common-flow
theorem to one selected tour.

## 2. Why the previously reviewed common flow extends without a new constant

For bc in J, the three active deletion matchings remain

`D_1={23,4b,0c}`, `D_2={01,34,bc}`, `D_3={12,4b,0c}`.

The common spine roots 1,2,3 have exactly their two spine neighbors in the
core, both already matched in each active ancestor. Hence their actual Q
neighbors are ordinary. Two active roots cannot coexist in one row. A
second support at root 1 or3 would assign a second matching partner to 0
or4. At root 2, M has two common pairs and room for at most two disjoint
J edges. These facts are independent of the sizes of B,C,J.

The root-1 and root-3 repairs still remove 4 or0 from the matching support,
placing them outside every R25 pool. At root 2 a single-signature extra
pair p cannot be wholly core: it would have to be another edge of J and
would give a second active signature. Thus its matching contains an
ordinary endpoint after borrowing bc, so the target is outside all pools.
Root-2 double rows still use both common pairs, giving eight exits for
eight active pool edges.

At a receiving target the two-common-pair class again consists only of
selected double-zero blocks. The one-common-pair class has its unique
missing common block. All starts from all origins are counted in the same
actual R; the shift injection and four-missing-directions argument are
unchanged. Thus, with h=2/3 and complete original K/W,

`Delta <= (2/3) S0`,

`1-H-Delta >= (1/3) S0+SK+SW >= 0`.

The whole theorem is for all original-qualified R21 rows plus all R25
rows on this explicitly specified graph family. It is not a theorem for
arbitrary added core edges, and it does not certify the old uniform
seven-root allocation.

The generic formal-signature bound must no longer be stated as two. It
can be unbounded, while the active-root bound remains two. This is not a
hidden exclusion of large-overlap old rows. For example take an odd number
t of leaves C={c1,...,ct}, B={b}, and J the full star. With q=t+3 ordinary
vertices, let

`M={01,23,4b,(o_(t+2),o_(t+3))}`,

`Q=(c1,o1,c2,o2,...,ct,ot,o_(t+1))`, with E empty and the four satellites.

This is an actual full old row with t distinct root signatures sharing D.
Its L=2t+1 and missing count 4t give original K=4, so even original
qualification does not restore a global two-signature bound. These roots
are inactive under the three-root allocation, and their complete old row
is retained. No K=W assertion is needed for this check.

## 3. Same-side-edge boundary checked as an actual R25 source

In the specific eleven-vertex +5–8 core, add the single B–B edge 7–9.
The cycle

`T=(0,8,7,9,10)`

has all five required edges and none of its five possible chords. With
q=2, O={11,12}, the residual directed even cycle

`(1,2,3,4,5,6,11,12)`

is legal and covers every remaining core/ordinary vertex. Together with
the four satellites this is a true full R25 source, and T is its original
lexicographic selected support. Its legal root set contains none of 1,2,3.
Therefore the unchanged three-internal-root rule cannot be applied to this
source at all. This verifies the claimed applicability boundary. It gives
neither a failed common-flow cut nor a counterexample to the main inequality.

## 4. New +5–8 positive-withdrawal family: exact original K and complete W

This part concerns the specific eleven-vertex graph with the extra 5–8
edge, rather than the old graph without that edge. Let N>=56 be even,
q=7N-4, and fix the repair target with root 2, matching `{01,34,p_OO}`,
six ordinary C_Ns and one mixed C_N. The mixed circle contains blocks
56,78,9–10, with at least three ordinary vertices in each intervening gap.
Its N-6 ordinary vertices, the six ordinary circles and p use exactly q
ordinary vertices.

Borrowing each actual displayed branch block reconstructs two old
directions with operated length L=N-1. They are single active-signature
rows and each has four actual active pool outputs and four selected exits.

For B, the remaining weak vertex 8 gains the matching neighbor 5 from
the new edge; for C, remaining vertex 5 gains matching neighbor 8. Thus
their missing count is 23. For D, both 5 and8 remain on Q, so the extra
edge is an unused chord and does not reduce the Q-to-matching missing
count, which stays 24. In detail root 2 misses four matching endpoints;
B/C have three other weak vertices missing five and one missing four,
whereas D has four other weak vertices each missing five.

The ordinary gaps ensure that every old operation center has at most one
weak cyclic neighbor. Therefore the literal I count is

`D = 4mL-4r = 16L-4r`.

This identity is justified by that actual-neighbor condition, not asserted
for arbitrary tours. Each weak vertex's missing incidences reduce the
counts at its two neighbors by twice that number. The satellite channels
have no actual I output and zero original K contribution.

The six retained C_Ns give

`A=7N/[2(N-1)]`, `beta=1/(14N)`.

Consequently the complete values are:

| Marked support | Actual directions | r | D | Original K and complete W |
| --- | ---: | ---: | --- | --- |
| B or C | 4 together | 23 | 16N-108 | (8N-54)/(7N) |
| D | 2 | 24 | 16N-112 | (8N-56)/(7N) |

All qualify for even N>=56. At N=56 the first four rows have K=W=197/196,
and the other two have K=W=1. Other inverse rows are not assumed to have
K=W; their complete weights remain in the column baseline.

## 5. Genuine overload, one-row restoration and shared margin

At every root of every corresponding actual R25 group, each retained
ordinary channel has 2N actual inverse directions with missing count 4,
degree `16(N-2)`, and complete K=W=`8(N-2)/(7N)>=1`. Its normalized load
is therefore `N/[8(N-2)]`. The six such channels alone give

`H >= 3N/[4(N-2)] > 3/4`.

This holds at all seven group roots, not only the active ones. Hence the
whole group's direct residual is below 7/4<2: some old mass must be moved
to admit the two new directions even if their allocation is changed.
For the three-root rule, h=2/3 and every relevant active pool has

`lambda=1-1/(3H)>5/9`.

Each marked old direction has four such pool edges, of weight 1/D, and
four exits. Combining its losses once and dividing by four gives an
increment greater than `5/(9D)` on its edge to the fixed repair.

The only selected borrowed blocks at that repair are 56,78,9–10: the extra
58 edge is not consecutive in the actual mixed tour. The other circles
are ordinary and contain no J block. The common-pair target class cannot
coincide with this matching. Thus exactly the six marked actual directions
can increase there, across all support origins. Their total satisfies

`Delta > (5/9) [4/(16N-108)+2/(16N-112)] > 0`,

`Delta <= 6*(2/3)/(14N) = 2/(7N)`.

The six zero positions form three separated adjacent pairs in the root-2
word. Each pair creates four unavailable starts; the gaps make these
twelve starts distinct. There are 24 absent directions in the same mixed
circle, whose raw weight is 1/(14N). The retained ordinary circles have no
structurally absent slots. Hence

`S0=12/(7N)`, `S0-Delta>=10/(7N)>0`.

The exact full ledger adds the nonnegative SK and SW to this margin. Every
unchanged qualified ancestor, including actual W>K rows, is still present.
The estimates prove strictly positive withdrawal and restoration on the
new graph and do not infer an actual amount from a formal inverse count.

No fresh-verifier output, positive finite control or claimed CI result is
used for these symbolic conclusions. The separate verifier may test a
chosen N=56 tour, but those numerical observations are not the basis of
the all-N statements reviewed here.
