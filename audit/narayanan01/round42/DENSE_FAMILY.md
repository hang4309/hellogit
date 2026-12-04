# ROUND42 dense ordinary-core family — author derivation

Role: mathematical coauthor, not independent verification.
Date: 2026-12-04 (UTC+8).
Read base: `0d10ff732e4351c090033745587fd3d29cb30382`.
The original ROUND21/25 definitions and ROUND40/41 proofs were read.
No Lean, Lake, CI, graph-order enumeration, issue write, git write or
external contact was performed for this derivation.

The arbitrary-n symmetric 0/1 permanent/Hamilton inequality remains open.
The theorem below concerns only the union of all originally qualified
ROUND21 rows and all ROUND25 rows on a specified family of graphs.

## 1. A positive-density ordinary cross-edge extension

Start with the ROUND41 graph for even q>=28: U=C7; seven original q-cliques
B_i with one mark y_i and seven ordinary ports P_i each; every ordinary
vertex U-complete; y_i adjacent to u_i only on U; all 49 ports complete to
the core; four singly bridged C5 satellites attached to u_0.

Let O_i=B_i minus ({y_i} union P_i), of size q-8. Add every edge between
O_i and O_j for i!=j. Exactly 21(q-8)^2 edges are added. No edge incident
to a mark, U, or a satellite is changed. All unmarked ordinary core
vertices now form a clique. Each ordinary nonport still misses the six
foreign marks, so these vertices have not simply been declared ports.

Each mark remains simplicial: its neighbors are its own ordinary block,
all ports, and u_i, a clique. After excluding marks, every ordinary core
vertex is universal in the core plus U. Consequently an induced circle
of length at least four containing such a vertex is impossible. Satellite
bridges lie on no cycle. The only induced odd supports of length at least
five are still U and the four satellites. The fixed order with U first
therefore preserves the original ROUND25 selector, and all its actual
groups are precisely arbitrary actual even covers of the 7q core vertices
with the four satellite directions fixed and the two U directions separate.

No claim is made that ambient F is triangle-free. It is very far from it.

### 1.1 A broader chordal-core carrier

The parent derived, and this coauthor checked analytically, a stronger
basic carrier theorem. Take ANY odd ell>=5 and U=C_ell. Replace the
ordinary clique by ANY finite nonempty chordal graph H, join every H
vertex to all of U, and add an independent set Y of marks. Each mark has
exactly one U neighbor and a clique neighborhood in H. Keep the four
singly bridged C5 satellites and place U first in the vertex order.
The entire F is connected. No q parameter or foreign-zero stock is
needed in this broader statement.

Marks are simplicial. An induced cycle mixing H and U cannot have length
at least five because every H-U edge is present; on either side, three
vertices give an unwanted third neighbor to a vertex on the other side.
H has no induced long cycle and U has only its C_ell. Thus the selected
supports are still exactly U and the four satellites. The actual core
even cover may be arbitrary. The original selector is U, also when
ell=5 and the satellite lengths equal ell, because supports rather than
lengths decide the fixed lexicographic order.

A pool ancestor has old matching M=D_v union {p}, now of size
m=(ell+1)/2. Its satellite missing count is at least5(ell+1)-1>5m;
each satellite's original positive K term and operation degree are zero.
The actual operated row gate is K=(m-r_C/L)_+/Phi, retaining its original
positive part. Normalize its complete actual row once by W>=K>=1 as
usual. The unique U vertex and unique core pair still allow at most four
pool outputs across all groups. The new aggregate demand is h=2/ell.

For a mark-containing old C, the four-exit recipe of section3.1 applies
because v's two U-neighbors lie in different D_v pairs. A mark-root target
has ell-3 U matching vertices and three U vertices in its created R_*.
Restoring a pool ancestor requires ell-1 U matching vertices, so every
marked inverse must borrow two U vertices. Three vertices of induced
C_ell, ell>=5, span at most two edges: at most four actual directions
are marked globally. The mark sees at most one of those three vertices,
giving at least two zeros and at least four absent slots in R_* itself.
Thus its complete shared margin is at least4(1-h)w_R*>0.

For a mark-free old C, keep v and borrow a canonical ANY pair of D_v;
both old cyclic neighbors are ordinary, so both patterns and directions
are legal. Every D_v pair has at most one endpoint adjacent to v. Hence
the new circle, with exactly two U vertices, has at least one root-word
zero. That one zero at index j forbids the two starts j+1 and j-2.
They are distinct modulo any even output length at least four, since
that length cannot divide three. This gives at least four absent slots.
Only the unique U-U block can restore a pool ancestor, giving at most
two marked directions globally. The complete shared margin is at least
(4-2h)w_R*>0. A type-0 pair is NOT required; in particular ell=5 works.

The mark-root and U-root classes are disjoint. The common withdrawal
construction of section4, with h=2/ell and one new source direction's
weight1/ell at each of ell roots, gives one table for ALL R21-qualified
and ALL R25 rows on this broader carrier. The dense graph in section1
is a nonvacuous positive-cross-density member of the ell=7 subfamily.

The optional C5 qualification-window override and occupied-slot identities
below use the extra ordinary-clique hypothesis. They are not imported
into the arbitrary chordal-H theorem.

## 2. The unchanged original qualification and full normalized baseline

Every actual ancestor of any R25 pool has

    C = v + (R minus adjacent borrowed pair p),
    M = D_v union {p},  m=4,  L=|R|-1.

Its other odd circles are exactly the four satellites. Each satellite has
at most one F edge to the eight matching vertices, so its original positive
K term and actual operation degree are zero. Thus

    K(s) = (4-r_C/L)_+ / Phi,
    Phi = Phi(E_t),
    beta = 1/(4 L Phi).

For e>=8, Phi>4 and no old ancestor qualifies. A changed qualified row has
Phi<4 since its U vertex misses four endpoints of D_v. Its unique U vertex
v and unique non-U pair p determine every possible pool output: at most
four actual outputs across all groups, from the two patterns and directions.

Normalize the COMPLETE old row once by W_s=sum beta_st>=K(s)>=1, giving
f_st=beta_st/W_s. At any actual target and actual even R, put

    w_R = 1/[4(|R|-1)Phi],
    B_R = 2|R| w_R,
    L_R = FULL qualified normalized inverse load,

so sum B_R=1 and the exact current deficit includes missing, original-K-
excluded, and normalized occupied slots. No W_s-1 is used as a second row
budget. Every other inverse channel stays in the baseline.

## 3. Three disjoint classes of repair roots

Use the following deterministic recipe for each actual pool-incident old
row. It is a property of the actual row, not of a chosen group label.

### 3.1 Mark-containing old circles

If C contains a mark, release its least mark. Distinct marks are nonadjacent,
so its two old neighbors are ordinary except possibly v. If neither neighbor
is v, a fixed D_v pair gives two patterns and both directions. If one is v,
use the two distinct D_v pairs containing v's two U-neighbors, one pattern
and two directions per pair. There are four actual exits.

Only the created circle R_* contains three U vertices, and they span at
most two U-U blocks in C7. Thus all possible increased actual directions
at one actual column number at most four, globally across all origins.

Crucially the chosen mark sees at most one of these three U vertices.
Therefore R_* itself has at least two actual root-word zeros. A zero at
index j forbids the adjacent block (a_(j+1),a_(j+2)); distinct indices give
distinct blocks, including for C4. At least two actual blocks and their
four old-direction slots are absent in THIS created channel. Hence

    sum_R(B_R-L_R) >=4w_R*,
    sum_s Delta_st <=4h w_R* =8w_R*/7,
    complete margin >=20w_R*/7 >0.

This is stronger than reusing the ROUND41 foreign-nonport stock. Every
other actual inverse channel keeps its complete baseline. No assumption
about nonneighbors in those channels is required, so the same proof
applies to the arbitrary chordal-H carrier of section1.1.

### 3.2 A qualification-window override for mark-free C5 rows

Apply this branch before the remaining mark-free fallback if all hold:

- the consumed old circle C has length five and contains no mark;
- the non-U matching pair p has two ordinary endpoints;
- 14/5 < Phi <= 16/5.

Choose the least ordinary vertex z of C which is not a cyclic neighbor of
v. There are two candidates in C5. Borrow a fixed D_v pair a, and use both
patterns and directions. All cyclic neighbors of z are ordinary and
U-complete, so the four outputs are distinct actual legal I outputs.

The new root z is ordinary (a port is allowed in the general recipe).
The created C6 R_* has three U vertices, and its only adjacent U-U block
is a: v keeps its ordinary neighbors because z was not adjacent to v.
The output matching contains four U vertices and p. Every other actual
even circle contains no U vertex. Any source increased at this column
must recover six U matching endpoints, and therefore must borrow the
unique U-U block a. There are at most TWO increased actual directions
globally, including all old roots, rows and originating groups.

These are outside every R25 pool. For example, their root plus matching
support contains ordinary p endpoints rather than being U; the original
induced-support reconstruction cannot identify it with U or a satellite.

All six vertices of R_* are F-neighbors of ordinary root z, so its exact
structural usable-block count is six: none of its 12 formal directions
is structurally absent. Nevertheless ten are excluded by ORIGINAL K.

For an inverse adjacent block b in R_*, let k=|b intersect U|. The inverse
old C5 has 3-k U vertices, and its matching has 4+k U vertices. Each U
vertex has at most two U-neighbors. Therefore

    r_C >= (3-k)(2+k).

For k=0 or1 the lower bound is six, and

    K <= (4-6/5)/Phi = (14/5)/Phi < 1.

The other four satellite terms are zero as established above. Thus every
non-U-U block fails the ORIGINAL qualification, even though structurally
reversible. The unique U-U block recovers the original old row, with
r_C=4 and

    D=64,
    K=W=(16/5)/Phi >=1.

The value D=64 follows directly: three old roots have two ordinary cyclic
neighbors and 16 operations each; the two old ordinary neighbors of v have
eight operations each, since v has four matching neighbors. Satellites
have zero operations. Both old directions are kept as actual separate
rows, each with incoming edge f=1/64.

Consequently the created C6 has exactly two qualified actual directions
and ten K-excluded directions. Its exclusive zero-flow slots provide

    10 w_R* > 2h w_R*,  h=2/7.

One may assign one distinct K-excluded slot to each of the at most two
increased actual directions; each slot's deficit w_R* exceeds the cap
h w_R*. This is an injective actual-column certificate, not a private
allowance for each original group. All other channel baselines remain.

The algebra is a useful general qualification window: for old length L,
the same three-U target structure gives r>=6 at every non-U-U block,
whereas an original ordinary-clique pool predecessor has r=4. Thus

    4-6/L < Phi <= 4-4/L

separates these original qualifications, provided the retained odd
channels really have zero K contribution. Additional positive odd-channel
terms in general F cannot be dropped from this lemma.

### 3.3 Remaining mark-free circles

If C contains no mark and is not treated by the override, keep root v
and borrow the unique type-0 D_v pair, whose two endpoints miss v. Both
old cyclic neighbors are ordinary and U-complete, so both patterns and
directions give four exits. This includes old triangles and ordinary
nonports; it does not require the vertices to be ports.

Only the created circle contains two U vertices, as one adjacent block.
There are at most two globally increased directions at an actual target.
Its root word has two adjacent zeros and ones at every ordinary vertex:
three invalid blocks for C4 and four for larger even lengths. Its exact
structural reserve is at least6w, while total increase is at most2hw.

The three repair root classes are respectively marks, ordinary vertices,
and U. They are pairwise disjoint. Thus no two branch certificates spend
the same actual repair column.

## 4. One table for ALL R25 groups and every originally qualified R21 row

For each actual R25 pool column, insert h=2/7, split as1/7 for each of
the two actual new directions. Starting from its full normalized old H_t,
withdraw only delta_t=(H_t+h-1)_+, with lambda_t=delta_t/H_t (zero if H_t=0).
Then lambda_t<=h.

For an actual old row combine all its losses once:

    ell_s = sum_{all pool t} lambda_t f_st
          <= 4h beta_s/W_s <= 4h beta_s.

Restore ell_s/4 on each of its four prescribed exits. Their same length
multiset makes beta_s the corresponding w_R* at every used exit. The
per-column caps and branch disjointness above prove simultaneous capacity.

Every old row remains one; every new actual direction sums to one; pool
columns end at H_t-delta_t+h<=1; every outside column retains all its old
competitors and all shared increases fit. Previous pure R25 groups are
included once in this new table, not frozen as extra increments. R21/R25
source rows themselves are disjoint by positive versus zero matching count.

**Analytic theorem.** For every even q>=28, the dense ordinary-core graph
of section1 admits one common legal unit-row, at-most-unit-column table
for ALL original-K-qualified ROUND21 rows and ALL ROUND25 rows, all actual
covers, tours, retained directions and source directions. It includes every
pure, mixed and split group at once. No generic-F or full-negative-source
claim follows from this auxiliary union theorem.

The same statement holds on the entire chordal-H carrier class of
section1.1 for every odd ell>=5, with the two-branch mark/U recipe,
h=2/ell, and without the C5 override. In that theorem only the old cyclic
neighbors' U-completeness, the marks' single U neighbor, the original
selector, and the actual global inverse counts are used. There is no
separate theorem for pure and mixed groups. In particular this includes
some m=3 carriers with U=C5, not arbitrary m=3 or arbitrary F.

## 5. An independent occupied-slot certificate in a concrete subdomain

Consider actual covers with one C6 consisting of ordinary nonports,
four C38s consisting of ordinary vertices, and one giant circle J carrying
all seven marks and the remaining ordinary vertices. Its length is

    j = 7q-158,
    Phi = 1167/370 + 1/[2(j-1)].

For even q>=28, j>=38 and

    14/5 < Phi <16/5.

The C5 inverse rows of the small C6 all satisfy the override. At an actual
ordinary-root repair column choose a canonical retained ordinary C38.
Every one of its 76 actual inverse slots is structurally valid. For each,
the inverse old C37 consists wholly of ordinary vertices and its matching
contains four U vertices and four ordinary vertices. Every old circle/
matching cross edge is in F. Satellites still have no operation. Hence

    r=0, D=16*37=592, K=W=4/Phi>5/4.

All76 are originally qualified and actually positively occupied. Each
genuine occupied-slot deficit is

    w_38(1-Phi/4) > w_38/5 = w_6/37.

Assign11 distinct donor directions to each of the at most two marked
actual directions. The chosen 22 slots are distinct actual slots of that
same actual C38, and

    11/37 >2/7=h.

They alone pay the shared maximal increments. This is an ALTERNATIVE to
the ten K-excluded C6 slots, not an additional use of the same budget.
Either certificate keeps every baseline of every other channel intact.

The ordinary C38 circles can all be chosen with vertices from two or more
original blocks; the argument does not depend on a pure original-block
donor. At q>=128, for example, each of four such circles can take19
ordinary nonports from B_i and19 from B_(i+1), for i=1,2,3,4, while the
C6 uses six ordinary nonports from B_0.

## 6. Real whole-group competition and exact zero-slot shortfall

The following analytic endpoint holds for every even q>=128. Use the
cover lengths from section5, and put all seven marks on J. Choose the
small C6 inside the ordinary nonports of B_0. The four C38s may all be
genuinely mixed as described above.

Every actual C6 pool inverse is an old C5 with r=4,D64,K=W=(16/5)/Phi>1.
Every actual C38 inverse has old length37, r4,D576 and qualifies. These
five complete actual channels contribute at EVERY U pool root

    H_small = 12/64 +4*(76/576) =103/144.

This equality holds for every actual tour on their ordinary supports.

For the giant J, at most24 actual directions fail structural closure
because v misses six marks (two adjacent-block endpoints per mark, and
two directions). At most28 more actual directions borrow a block meeting
one of the seven marks (two adjacent blocks per mark, two directions).
Thus at least2j-52 actual directions remain with ordinary borrowed pair.
Their missing-cross count is at most

    r <=4 +36 +14 =54:

v misses four matching U vertices; the seven retained marks together miss
36 of the six U matching vertices; their two ordinary borrowed endpoints
contribute at most14 more. Every other old vertex is ordinary and misses
none. This retains the original positive-part gate.

For j>=79, 4-54/(j-1)>16/5>Phi, so these directions qualify. Their complete
degree is at most16(j-1), hence

    H_t >=103/144 +(2j-52)/[16(j-1)] >=4/5.

The last inequality is equivalent to29j>=2279. In particular ALL actual
groups in this cover subdomain have total direct residual <=7/5<2. This
is a whole-group obstruction to direct insertion, not a single-column
overload. It is uniform over all their tours and both directions.

For the selected C5 row, all four pool outputs stay in this subdomain.
At all four, lambda_t=1-(5/7)/H_t>=3/28. Each normalized old edge has f=1/64.
The shared repair column receives both actual old directions, each with
ell_s/4, so its TRUE simultaneous increment satisfies

    Delta_t >=2*(3/28)*(1/64) =3/896.

Now arrange the seven marks on J with at least three ordinary vertices
between consecutive marks, including the cyclic end gap. Each mark can
be flanked by distinct ordinary vertices from its own original block;
ordinary clique edges join these segments. q>=128 leaves ample unused
ordinary vertices, so this is a genuine actual tour.

The selected root z lies in B_0. It sees y_0 and misses exactly the other
six marks. Every other vertex of every actual even circle is a neighbor
of z. With the six zero positions separated by at least four, the two
sets of forbidden block starts Z+1 and Z-2 are disjoint, giving exactly
12 invalid actual blocks in J. All other actual circles have no invalid
block. Thus the EXACT structural zero-slot reserve is

    S_zero =24w_J =6/[(j-1)Phi]
           <2/(j-1) <=2/737 <3/896 <=Delta_t.

This proves the required real shortfall against the current actual
increase; it is not merely failure of ROUND41's coarse zero-count bound.
The original-K-excluded C6 slots or the distinct occupied C38 slots from
section5 independently cover it while preserving all other baselines.

Both actual directions reach the same actual column because the root and
borrow-pair choices are invariant under old-cycle reversal, and the output
rule explicitly uses both patterns and both directions. The unique-U-U
inverse count proves there are no additional marked rows to omit.

The old C5 also has other legal repairs, including the same-root type-0
route. This example is an actual failure of the structural-zero component
of the prescribed ordinary-root repair, not a claim that every possible
flow must use normalization, not a full-I Hall failure, and not a main-
conjecture counterexample.

## 7. Limited routes and remaining obligation

Making all ordinary nonports into a clique immediately permits a simpler
all-group mark/no-mark fallback theorem. That alone would not exhibit a
real zero-slot shortfall. The qualification-window override above retains
the natural ordinary-root repair and gives a true shortfall, together with
two disjoint ways to certify its current shared capacity.

A preliminary giant-channel lower count excluded only borrowed blocks
meeting marks. That is insufficient because the two outer closure
endpoints also matter. The proved count is2j-52 directions, combining
the24 structural failures and28 borrowed-mark failures. No claim relies
on the superseded2j-28 count.

For arbitrary F, the original-K window can fail when other old odd
channels contribute positively. The all-ordinary donor identity can fail
when either borrowed endpoints or other matching endpoints have missing
edges into that donor circle. Additional induced supports can change the
selector and marked inverse count. An ordinary cyclic neighbor need not
be U-complete, and a weak core root may have too many U neighbors for the
local mark-root missing-slot bound. Those effects still require a common
actual-column certificate or genuine shared residual paths; the present
graph theorem does not settle them. Original K<1 sources, k3 shared
layers, other negative sources and nonempty residual paths remain open.

This document contains analytic author arguments only. The separately
recorded q128 diagnostic is finite evidence, not the all-q proof.
