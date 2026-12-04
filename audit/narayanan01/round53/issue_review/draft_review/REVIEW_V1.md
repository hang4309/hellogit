# Independent review of the one-core-C4 R53 draft V1

## Verdict and hash binding

**APPROVE as an auxiliary source-union theorem on exactly the stated
one-core-C4 domain. No P0 or P1 defect was found.** The reviewed draft is
`audit/narayanan01/round53/core_geometry/DRAFT_ONE_CORE_C4_V1.md`, SHA256
`f845586be56d291ad2cac23621e23b099a8f7876f6261348676747dfd98f78ca`.
That hash was verified before the first content read. A byte-identical
review snapshot is `draft_v1_reviewed.md`; the preread receipt is
`draft_v1_hash_gate.json`.

This verdict covers an actual C4 containing **exactly one core vertex**
and one actual even circle of arbitrary even length e>=28 on the exact
R50+x graph. It includes every legal original induced core support, every
actual residual partition/tour/direction, the prescribed allocations and
all original-K-qualified R21 directions with their complete original W.
It does not cover arbitrary C4 core patterns, prove the main conjecture,
or certify a Lean implementation. No production text was drafted or edited
by this reviewer.

## 1. The source and inverse classification is complete

Every selected R25 support lies wholly in the core: an ordinary vertex is
adjacent to all other main-block vertices and cannot occur in an induced
odd main-block circle of length at least five. The single satellite bridges
cannot belong to a cycle spanning blocks. The retained four satellite C5s
are therefore the actual retained odd circles. Their complete original K
terms and their actual I degrees are zero, since each satellite has at
most one F edge to the matching and a legal pattern requires two distinct
cross connections. Their zero contribution is part of W, not an omitted
extra channel.

For an actual one-core C4 there are exactly two mixed adjacent blocks and
two wholly ordinary blocks. At a core-root pool those give precisely A
and B. All other core vertices of its induced-path deletion matching are
fixed physical endpoints. The classification does not reinterpret the
C4 as a long circle.

For A, the one core triangle vertex v sees the two path endpoints, the
ordinary borrowed endpoint, and possibly the borrowed core endpoint.
Thus d_M(v)=4−delta and the displayed r, D, K=W and c_s follow. Both
ordinary triangle vertices see every matching endpoint. A legal pattern
cannot have two missing cross edges, so J=0. The original gate is always
strict: its worst displayed numerator is m+3>=6 and 3A<=32/9.

Only v borrowing the unique mixed pair can leave a reconstructed support
entirely in the core. Every other borrow leaves an ordinary matching
endpoint; every ordinary root is adjacent to all at least four remaining
matching endpoints. Such a target cannot reconstruct any R25 induced odd
support. This proves the four-pool list and its complete loss bound,
without assuming the four H or rho values agree.

For B, the core vertices v,c are adjacent because Q is an actual triangle.
Their matching degrees are 4 and d+2, and the common-pattern count is
t+2. Counting the two patterns at each root gives
D=2(d+t+8), r=4m−6−d and J=2m−4−d+t. In particular the degree-surplus term
2J is retained; actual W is not silently set equal to K. Since 3A lies
strictly between 7/2 and 4 and the gate numerator is integral, original
qualification is exactly d>=m−2.

Only the two core roots borrowing the unique ordinary pair can leave a
core-only candidate support. The second root closes it precisely when it
sees the same two path endpoints and no internal vertex. That entails
d=2,t=0. The paired endpoint partners are internal because m>=3. This
case may supply a second support, but it supplies no second old source
identity or loss account. The complete loss is at most eight c_s, and the
single ordinary-root repair policy works without choosing which support
is the anchor.

## 2. A receivers use one shared missing-slot reserve

The selected endpoint pair is an actual edge of the induced deletion path.
Root v sees exactly one of its endpoints. The chosen exits have core root
v, a C4 with an adjacent core pair, and exactly one ordinary endpoint in
the remaining matching.

An incoming A direction must reconstruct its main triangle with two
ordinary vertices, so its removed block must be wholly core. That block
is unique on this actual C4. Thus there are at most two arriving original
directions, each carrying its own entire combined loss, not two copies per
pool. Their total increment is at most 2c_s<=2w4.

The root is adjacent to three of the four receiving C4 vertices and
misses the other one. Exactly two adjacent blocks leave that missed vertex
as an endpoint of the inverse path. They are four missing old directions
with total resource 4w4. Summing these actual slots once gives
H+Delta<=1−2w4. All other short and long directions remain in the same H,
with their original gate and complete W. No B or long repair has this
physical receiver signature.

## 3. B receivers require the whole short baseline

The B policy produces an ordinary singleton, an actual C4 with adjacent
core and ordinary pairs, and an all-core remaining matching D. The wholly
ordinary removed block is unique. It reconstructs the only two changed B
directions at the column. The draft correctly sums their increments to
Delta_B<=4c_s=2/(d+t+8).

The other six short directions are retained. The four removed-block
classes have the following complete normalized contributions, each
already including its two old directions:

| Removed actual block | Old triangle | Complete contribution |
| --- | --- | ---: |
| Ordinary pair | Two core, one ordinary | 1/(d+t+8) |
| Core pair | Three ordinary | 1/(6m) |
| First mixed pair | Core c and two ordinary | 1/[2(m+2+d)] |
| Second mixed pair | Core v and two ordinary | 1/[2(m+4)] |

The changed B gate supplies qualification for the first class. The other
three classes also pass their original gates; this is not inferred merely
from their actual W. Consequently the sum C is exact, not an upper bound
that discards unchanged directions.

Using m>=3,d>=1,t>=0 gives C<=9/28 and Delta_B<=2/9. The *whole* raw short
budget is at least 9/16, leaving
9/16−9/28−2/9=19/1008. Every unchanged long direction contributes at most
its own raw weight because its admitted complete W is at least one.
Thus the stated complete-column bound follows from the one short SW
saving plus the unchanged full long baseline. There is no per-type copy
of this saving and no additional W−1 allowance.

## 4. Long receivers include every short direction

An affected long source retains the actual one-core C4. Its matching
already contains at least 2m−2 core vertices, leaving at most 13−2m<=7
core vertices on Q. The union of each core position and its two cyclic
neighbors excludes at most 21 positions, so the all-ordinary-neighbor root
set has g>=e−22>0. At every such root all m borrowed pairs, both patterns
and both output directions are legal. The produced targets are outside
all R25 pools, and their physical identities are distinct.

There are at most 4mb possible pool outputs, where b<=7 is the actual core
count of Q. The complete loss is therefore restored with per-exit
increment at most 7/(e−22) times that edge's original normalized weight.
This is a bound on the one combined loss, not a separate repair for each
pool support.

At an ordinary-root long receiver every formal block inverse is legal.
The retained one-core C4 places its core vertex outside both main Q and M
of every long inverse. The other eleven core vertices split between Q
and M, so all missing cross edges are among at most floor(11²/4)=30
core pairs. This proves the stated lower bound on the **original** K for
every actual long inverse, not just the changed rows. It is greater than
one for every e>=28. Complete W is at least this K, yielding
L<=e/[6(e−11)].

The eight short directions are also all legal and originally qualified.
The two mixed removed blocks supply four all-ordinary old triangles; the
two ordinary removed blocks supply four one-core triangles. Their exact
total is C=1/(3m)+1/(3m−r_c), with r_c<=2m−2, and hence C<=14/45.
The pure-ordinary value 2/(3m) would be wrong here and is not used.

Summing every changed long direction and every unchanged old direction
gives the draft's complete bound. Its gap numerator is exactly

    47e²−1821e+15004 = (e−28)(47e−505)+864,

which is strictly positive for e>=28. At e=28 the upper bound is 77/85.
The proof spends the total short-plus-long SW once; it makes no unsupported
claim that each long increment fits its own raw beta saving at the lower
threshold.

## 5. Compatibility with the existing admitted union

The physical receiver signatures in the draft separate its A, B and long
repair columns from the two R52 ordinary-C4 policies. In particular,
ordinary endpoint counts one versus two distinguish the two possible
core-root short-repair signatures. Root type distinguishes B. Retained
C4 core count distinguishes the long receivers. Matching size and the
actual even-length multiset separate the older all-long and five-circle
profiles.

The corresponding positive-loss rows are also distinct: new A has one
ordinary matching endpoint, new B has one wholly ordinary pair and two
core triangle vertices, and R52's ordinary-C4 short row has one wholly
ordinary pair and one core triangle vertex. A long row retains its actual
C4, so its core count separates the old and new profiles. The unique main
odd channel and the zero-degree satellites prevent a different channel
description from bypassing these distinctions.

An old short row at a new long receiver may be changed *elsewhere* by a
prior policy. That does not remove its baseline at this receiver: the
receiver is outside every pool and none of the short policies adds there.
The proof correctly retains its complete original f at this actual column.
Likewise the complete old baseline at A and B receivers includes unrelated
qualified rows. The proof does not sum independently certified capacities
from separate source labels.

The R21 same-spectrum inventory remains complete; the existing R51
four-retained-odd-cycle and connectivity exclusions remove old one-odd,
modern, MAIN and component-extension traffic. R25 demand cannot enter the
receivers: ordinary roots have too many remaining matching neighbors, and
the A receiver's reconstructed support contains an ordinary endpoint.

All pool demand uses the prescribed unit source allocations, aggregate
h<=1, the actual original H and its own rho. No old direction is admitted
using W alone. No part of the argument forces an R36 relay or establishes
a deficient unrestricted cut.

## 6. The positive-loss family is unbounded and literal

The displayed source uses q=e−3 ordinary vertices, the induced support
T, all four satellites, C4=(x,o0,o1,o2), and the stated e-circle. The latter
contains exactly the six remaining core vertices and e−6 remaining
ordinary vertices. Its consecutive edges and its closing edge are actual
F edges for every even e>=28. This proves the construction for arbitrary
e, independently of the finite control.

The mixed-block inverse has r=2,J=0,D=28,K=W=7/(3A), hence c=1/28. The
ordinary-block inverse has r=5,J=1,D=18, original K=4/(3A) and complete
W=3/(2A)>K, hence c=1/18. Each has four actual T10 pools. The prescribed
aggregate demand is one at each; each has positive old occupation from
the source itself, so rho=1. The exact combined losses are 1/7 and 2/9.
They demonstrate actual originally qualified short loss, not empty pools
or qualification based only on a high output count.

This profile has two actual circles and a nonordinary C4, excluding the
previous all-long, five-circle and ordinary-C4 domains. The indicated
strict empty-pool test also fails. No scope substitution is needed.

## 7. Independent executable control

The reviewer wrote and ran `check_v1_named_graph.py`, importing no author
or earlier geometry checker. It constructs the literal e=28 graph on
57 vertices, using x=11 and o_i=12+i, and checks three complete physical
receivers. It computes all original K terms and all actual I degrees for
the main circle **and all four satellite channels**, then sums complete W.
It generates actual I outputs, deduplicates identities, reconstructs all
R25 pool candidates with the path/matching/selector test, computes each
pool's full original H and rho, combines each direction's loss once, and
checks all legal inverse directions for arrival at each receiver.

Each receiving column has 64 formal directions: eight through its actual
C4 and 56 through its actual C28. The observed complete ledgers are:

| Receiver | Legal / qualified directions | Arriving changed directions | Complete H | Total increment | Final load |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 40 / 40 | 2 | 501428177/1703241540 | 1/14 | 623088287/1703241540 |
| B | 64 / 64 | 2 | 18512191/35203140 | 1/9 | 22423651/35203140 |
| Long | 64 / 64 | 26 | 40248179/82105920 | 5023/1752192 | 3157717027/6404261760 |

For A the complete S0 is 7/16; for B and long, S0=SK=0. Every column
satisfies the exact rational identity H+S0+SK+SW=1. The B receiver's
eight-direction short baseline is exactly 9/28, including all four removed
block classes. The long receiver's eight-direction short baseline is
exactly 5/18. All observed final loads are strictly below one.

The positive A witness has K=W=63/32, D=28, ell=1/7 and four exits gaining
1/28 each. The B witness has K=9/8, W=81/64, D=18, J=1, ell=2/9 and four
exits gaining 1/18 each. A named long witness has K=31/16, W=135/64,
D=270, r=19, J=11, ell=2/135 and 132 actual exits. These exact values were
derived from the graph, not supplied as an author-generated column table.

Execution exited zero on its first attempt with empty stderr. The checker
SHA256 is `e4e50a6029823d1abc71eed0e8efed656ba9b651368d9c697b85fa2ecf7d080c`.
Scientific stdout SHA256 is
`2ecc2c58b7b9ac7a2456c348f13afb0b411125d4c34f565f4b178b1bd8633ce5`.
The exact command, timestamps and hashes are in `execution001/execution.json`;
the literal graph, complete receiver slot records, source channels and
actual arrival/loss records are in `execution001/stdout.json`.

This is one named graph and three complete receiving columns, not an
expanded graph-order search or evidence by extrapolation. The unbounded
approval rests on the structural arguments reviewed in sections 1–6.
Any integrated manuscript must preserve the exact one-core domain,
complete old traffic and the distinction from a proof of the main
conjecture. Any changed mathematical draft requires a fresh hash review.
