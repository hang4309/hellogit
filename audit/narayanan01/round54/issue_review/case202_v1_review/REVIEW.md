# Independent review of the (2,0,2) global-block restoration

## Verdict and input

**APPROVE the exact positional-class restoration in the sealed draft. No
P0, P1 or P2 defect was found.** Its compatibility statements are valid for
the named inherited policies and for the stated ordinary-root policies;
this does not approve an unspecified later policy or close the whole
two-/three-core source union.

The input SHA256 was verified before reading:
`a539c4ba879bb014d2a7c0c091bb9d874bcaaf05cf35937045104048f5c8840c`.
The reviewed bytes and receipt are `reviewed_draft.md` and `hash_gate.json`.
The reviewer neither edited that draft nor supplied replacement research
prose. The fixed initial research head is
`0431d35c9c40e7db2587a9b116de8cc653c66a8b`; the parent subsequently
published the separate approved (3,1,2) checkpoint during this review.

## Analytic review

The complete old-row formula is correct. At the core root every matching
pair supplies four outputs. At each ordinary root a pair with j core-root
neighbors supplies 2j outputs. Thus D=4(m+d), original K and complete W
both equal (m+d)/(3A), and each normalized edge is 1/[4(m+d)]. The four
satellites have actual degree zero, as well as zero original positive-part
K contributions. The draft does not admit a row by W in place of K.

A collision leaves exactly two root neighbors in different remaining
pairs. Its borrowed pair therefore has d-2 neighbors. This proves the
listed d=2,3,4 alternatives and the type-2 uniqueness in the d=4 case.
For d=2 the accepted deletion lemma applies to the actual matching
pairs: three hypothetical deleted pairs give a common endpoint of full
degree one, then successive common internal vertices of full degree two,
forcing all three induced paths to coincide outside the three pairs.
That contradicts their different spanning vertex sets.

For m=d=3, three collision pairs would give the triangle B, its three
exclusive neighbors A, an independent A, and a common root missing B.
The exact core has the seven listed triangles. Their exclusive-neighbor
sets are exactly as printed. The two potential common-root constructions
both contain the stated A-chord, while the other five fail an exclusive
neighbor or common-root condition. This proves the new c<=2 result by
the fixed adjacency table, independently of e and the long tour.

The choice of q is made once from the complete (v,M), not separately from
each pool. It is outside every geometrical R25 pool, including pools with
zero allocated root demand. Its four outputs are legal and distinct.
At any receiving column its wholly core adjacent block is unique; hence
only the two old triangle directions can contribute this policy's
increments. A type-1 chosen block gives four absent short directions and
needs at most 4f; a type-0 chosen block gives six absent directions and
needs at most 6f. Since the original gate implies f<=w4, these fit the
one actual S0_short reserve. All unchanged short and long baselines stay
in H. The proof never uses a second W-1 reserve.

The physical receiver has a core singleton and zero ordinary matching
endpoints. This separates it from R52's core-root receivers with two
ordinary matching endpoints, R53 type A with one, and the named
ordinary-root short/long policies. The argument uses actual vertex
membership and target data, rather than assigning labels to coincident
columns. A future different core-root policy would need a fresh union
check.

## Independent fixed-core control

`independent_202_check.py` was written by this reviewer and imports only
the reviewer's newly written R54 literal-operation helper. No drafter or
prior-round checker is imported. It considers every actual core matching
of sizes three through five disjoint from each possible core root:
5,464 (root,matching) objects in all. Of them, 337 have a geometrical pool.
Each passes the stated pair-type classification and its complete global
choice of q is noncollision. All four directed receiver tours have
exactly the claimed two or three invalid adjacent blocks.

The local induced-cycle test is equivalent here to the full alternating
matching condition: the remaining actual F matching covers the even
path obtained by deleting the root from an induced odd cycle, and an
even path has a unique perfect matching. Every core support precedes
the four fixed satellites under the original selector. The named full
graph test additionally applies the literal path, matching and selector
reconstruction to each physical output.

The independent triangle enumeration found exactly the seven listed
triangles, reproduced every exclusive-neighbor set, and found no legal
three-pool claw. This fixed-core enumeration audits the finite adjacency
lemma; it is not graph-order enumeration or an e sweep.

## Named e=28 control with complete receiving columns

The literal family in section 6 gives original K=complete W=27/16,
24 physical outputs and normalized edge 1/24. There are exactly eight
geometrical pools: four T pools have rho=1 and four additional-U pools
have rho=0 after their complete original column loads are calculated.
The combined loss of each actual direction is exactly 1/6.

All four selected q=79 exits were checked. Each complete physical
column retains every short and long inverse under its own original K
and complete W. Its only two arriving changed directions are the two
actual old Q directions; both have the same combined loss 1/6 and each
adds 1/24. At each of the four exits:

| Quantity | Exact value |
| --- | ---: |
| Total arriving increment | 1/12 |
| Actual short missing-slot reserve | 9/32 |
| Complete H plus increment | 38039/117585 |

Every original column satisfies H+S0+SK+SW=1. Every selected exit is
outside all original R25 pools. The e-parameterized formulas and the
fixed-core analytic proof, rather than this one finite member, establish
the unbounded statement.

The command, timestamps and exit zero are recorded in
`execution001/execution.json`; stderr is empty. Checker SHA256:
`20397d0db19ac2da06d555ed2e5093ade052928e8aed24c9530d7320626a3a6c`.
Complete scientific stdout SHA256:
`54e48ae816ee8b53606e69aab381b8a0136bde08d45ab36aa15f96b265df4729`.
The output retains all fixed-core cases, all geometric pool entries,
every inverse in all four complete receiver ledgers, and both arriving
directions with their actual combined losses.
