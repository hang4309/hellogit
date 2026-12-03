# ROUND37 independent exploratory derivation: long-odd saturated clique-block family

Status: analytic derivation by the long-saturated exploration agent; it is a
candidate for the primary author's independent verification, not a self-issued
verification verdict. Starting repository HEAD:
`5e092666c464e0a037bc4f7171c4aeac1610178e`.
No GitHub write, Lean/Lake/CI run, or graph-order enumeration was made here.

## 1. Main new family, and why it answers a different gap from ROUND36

For every integer `t >= 1`, put

\[
B=5t+1,\qquad m=4t,\qquad M=m-1,\qquad N=2m-1=8t-1.
\tag{LS.1}
\]

Take an induced cycle `U=C_N`, `B` disjoint complete graphs `V_i=K_8`,
and four induced `C_5` satellites `S_1,...,S_4`. Join every U vertex to
every block vertex, add no edges between distinct blocks, and join each
satellite by one bridge to one fixed U vertex. There are no other edges.
Place all U labels before all other labels. The order is
`N+8B+20 = 48t+27`, with smallest displayed instance 75.

The theorem established below is a common unit-row / unit-column table for
**all originally qualified ROUND21 I rows** and **all ROUND25 zero-domino
rows** on this F. It is not the main conjecture: other negative source
classes remain outside this selected union. The original I gate is `K>=1`;
actual degree is never substituted for it.

The genuinely colliding boundary rows have a consumed **7-cycle**, not a
triangle, and `W=K=1`. Every all-Hamilton-block zero-domino pool is fully
occupied by qualified old I traffic, so inserting the new rows directly
is impossible even with arbitrary nonuniform group placement. A row has
four old collision edges across four different actual groups, and its two
orientations share the replacement columns. The simultaneous replacement
below pays each row loss once and protects those actual shared columns.
This is outside ROUND36's cone-triangle theorem.

This construction has the same broad clique-join motif as ROUND35, but no
K4 block and no old triangle is used in its saturated part. The new issues
are the length-seven I degree, all 5040 actual directed C8 tours per block,
the extra non-Hamilton `C4+C4` partitions, and their original K qualification.
The old 7-cycles have chords in F; no assertion that these are induced C5
rows is made.

## 2. Classification of all zero-domino sources

Every induced odd F cycle of length at least five is either U or a satellite.
A bridge cannot occur in any cycle. An induced long cycle in the core that
contains a block vertex has at most two U vertices, since that block vertex
sees all U vertices on the cycle. With at most two U vertices, its intervening
pieces lie in cliques; a piece of two or more block vertices gives a chord
from an endpoint U vertex, and a piece containing three block vertices has
a clique chord. Such an induced cycle has length at most four. Without U
vertices it lies in one clique and again is not induced of length at least
five. Thus there are no additional induced long odd supports.

In a zero-domino full cover, each singly bridged C5 satellite must be its
whole odd cycle. There are four such cycles. An odd number of at least five
induced odd cycles therefore requires U as the fifth. The canonical selector
chooses U, because of the fixed labels. Every remaining cycle lies wholly
inside one K8 block. A block is covered either by one actual Hamilton C8,
or by two actual C4s on a 4+4 partition. This accounts for all ROUND25 sources;
no unrecorded even-cycle cover using U vertices remains, since U is already
one of the five odd cycles.

For a group, all directed even cycles and all four satellite directions are
fixed, while U has its two actual orientations. Its pool has N actual root
columns. The matching at root v is the unique consecutive matching D_v of
U-v. Different groups have disjoint columns by ROUND25/27 recovery.

## 3. All-Hamilton pools: every old inverse is qualified, with W=K=1

First suppose every block carries one actual directed C8. Then

\[
\Phi_H=B\frac{8}{2\cdot7}=\frac{4B}{7},\qquad
w=\frac1{4\cdot7\Phi_H}=\frac1{16B}.
\tag{LS.2}
\]

Fix any actual pool column, root v, chosen actual block tour R_i, and any
of its eight adjacent blocks p. Closing the remaining six-vertex path with
v gives two actual old C7 orientations. All edges exist because V_i is K8
and v sees V_i. The old matching is D_v together with p, of size m, and the
other B-1 block tours and four satellite cycles are retained.

Every one of the six non-v vertices of the old C7 is F-complete to all
2m matching endpoints. Vertex v has exactly four F-neighbors in that
matching: the two U-cycle neighbors in D_v and the two endpoints of p.
Consequently the **G-edge** count is

\[
r_C=2m-4.
\]

The original qualification is

\[
K_5(s)=\frac{m-(2m-4)/7}{4B/7}
       =\frac{5m+4}{4B}=1.
\tag{LS.3}
\]

Each satellite has at most one F edge into the matching, so its K term is
zero and it has no I output. This conclusion includes the case that its
bridge endpoint in U belongs to the matching.

For exact row degree, give a matching pair type j equal to its number of
F-neighbors of v. In the C7, five roots have two matching-complete cycle
neighbors, so they give `5*4=20` actual outputs for that pair. The two roots
adjacent to v each give `2j` outputs. Thus

\[
D_p=20+4j,\qquad \sum_pj=4,\qquad
D=20m+16=16B.
\tag{LS.4}
\]

The output factor two for each cross-pattern is included. Distinct patterns
have distinct edge sets, and reversal is a separate directed column.
Hence `W=Dw=1`. There is no removed row excess to spend a second time.

A fixed actual pool column has `B*8*2=16B` old inverse identities, all
qualified and all of weight w. Its old load is exactly one. This proof
uses arbitrary actual cycle orders; it does not pick a representative tour.
With 7! actual directed tours in each K8 and 2^4 satellite-direction choices,
there are `(7!)^B * 2^4` such two-row groups.

## 4. Non-Hamilton block partitions: every formal pool inverse fails K

Let a pool's actual even family E_t contain at least one split K8 block.
Its `Phi=Phi(E_t)` strictly exceeds `Phi_H`, since replacing C8 by two C4s
changes the contribution from 4/7 to 4/3.

Any old inverse through an actual even cycle of length e (e is 4 or 8)
has consumed odd length e-1, matching size m, and again only the root lacks
matching neighbors, with `r=2m-4`. The full degree is
`4[(e-3)m+4]`; all satellite channels remain inactive. Therefore

\[
K=W=\frac{(e-3)m+4}{(e-1)\Phi}
=\frac{m-(2m-4)/(e-1)}{\Phi}.
\tag{LS.5}
\]

For `m>2`, the numerator on the right increases strictly with e. It is at
most its e=8 value, `Phi_H`. Since `Phi>Phi_H`, **every** such inverse has
`K<1`. There is no qualified old I traffic in any split-block pool.
This original-gate exclusion is required: treating all the formal slots as
qualified would misstate the actual competition.

## 5. Exactly four collision outputs per affected old row

Call a row affected if it enters an all-Hamilton pool. Its data uniquely
recover its U root v, its block V_i, the complementary borrowed K8 pair p,
its actual old C7, all retained block tours, and all satellite directions.

All ROUND25 pools on this graph select U. An affected old source has only
one U vertex on its operated C7, namely v; all its other odd cycles are the
satellites. Thus only release of v can enter a pool. At v, recovering exactly
U from the singleton and matching endpoints forces the borrowed pair to be
p. This also follows from the exact induced-support test: borrowing any
U pair leaves p, and v remains adjacent to at least three matching endpoints.
There are exactly two legal cross-patterns at p, each with two actual output
directions, hence exactly four pool edges. They belong to four distinct
actual groups, and together have mass `4w`. The other roots and all other
channels do not supply additional hidden collision losses.

## 6. A simultaneous actual replacement

First normalize every complete selected qualified old I row to one, using
`f=beta/W`. Thus `f<=beta` everywhere. Affected rows have W=1, so their weights
remain w. The old row is counted once even though its four pool columns
belong to four groups. No additional frozen same-spectrum table is assumed.

In D_v choose a pair q that contains neither U neighbor of v. There are
`M-2=m-3>=1` such pairs. Use the least one in the fixed ordering. Choose one
of the two legal cross-patterns between q and the endpoints of the C7-v
path, and use both orientations of the resulting C8. Both cross-patterns
are legal because the path endpoints lie in V_i and see all U vertices.
The choice can be made on the undirected old C7 so both old directions
choose the same two targets, explicitly exposing their shared columns.

For every affected row, delete its four pool weights w and add `2w` to
each of these two chosen mixed-column edges. It loses and gains exactly
`4w`, so its total remains one. No per-pool copy of that budget is used.

The new mixed C8 consists of six V_i vertices and the two consecutive
vertices of q. Its remaining matching is `(D_v minus q) union {p}`. Vertex v
has exactly four F-neighbors in those matching endpoints, the two preserved
U neighbors and both p endpoints. Thus this target is outside **every**
ROUND25 pool, not only its source pool. No new zero-domino traffic enters it.

### 6.1 Complete column protection without relying on qualification

On the actual mixed C8, v's adjacency word consists of six consecutive ones
and two consecutive zeros. Four of its eight adjacent inverse blocks are
invalid, because their path-end tests touch one of the zeros. So at most
eight old orientations are structural inverse identities for this mixed
cycle. Each other actual C8 supplies at most sixteen. Retaining all those
formal baselines conservatively gives

\[
H_{\rm base}\le[16(B-1)+8]w=1-8w.
\tag{LS.6}
\]

To be increased by the replacement rule, a reconstructed old row must be
an affected source whose operated old C7 has one U vertex and six vertices
from a single block, with every retained even cycle a pure Hamilton block
tour. In a fixed mixed target this forces the newly created cycle to be the
mixed cycle and its borrowed adjacent block to be q, the unique two U
vertices on that cycle. The old cycle is then recovered up to its two
orientations. Hence at most two actual rows are increased there, each by
2w. The full post-replacement column is at most

\[
H'\le1-8w+4w=1-4w<1.
\tag{LS.7}
\]

This is also precisely safe under the double-missing block allocation of
ROUND35: the two old orientations together claim 4w from two exclusive
invalid blocks, not 4w for each originating pool. The other two invalid
blocks retain unused room. Every unchanged baseline from every actual
retained even tour was included in (LS.6); no free new resource is assumed.

### 6.2 Exact qualification audit of the increased mixed column

There are actually only two qualified I predecessors, the original old C7
directions. The following count supplies an independent check that F
adjacencies were not accidentally counted as G missing edges.

* Inverse through an unchanged pure K8 tour R_j, j != i: its old root sees
  six matching vertices (the two remaining U neighbors, the old p pair in
  V_i, and its newly borrowed pair in V_j), hence contributes `2m-6` G edges.
  Its six other C7 vertices each miss both matching endpoints of p in the
  different block, contributing 12. Therefore `r'=2m+6`, and
  \[
  K'=\frac{5m-6}{4B}<1.
  \]
* Inverse through the mixed C8: exactly four adjacent blocks are usable.
  The U pair q gives the original two directions, K=1. The other three
  usable blocks are internal K8 pairs. Their reconstructed C7 has v, the
  two U vertices of q, and four K8 vertices. Vertex v has six matching
  neighbors and contributes `2m-6` G edges. Each q endpoint sees four
  matching K8 vertices and exactly one other remaining U neighbor, hence
  contributes `2m-5` G edges. The four K8 vertices miss none. Thus
  `r''=6m-16` and
  \[
  K''=\frac{m+16}{4B}<1,
  \]
  since `4B-(m+16)=4m-12>0`.

The satellite terms are zero in both cases. Thus all other structurally
possible I identities fail the original K gate. With the two affected
orientations choosing the same mixed columns, their complete final load is

\[
H'_{\rm mixed}=2(w+2w)=6w=\frac3{8B}.
\tag{LS.8}
\]

The conservative proof (LS.6)–(LS.7) remains valid independently of these
qualification exclusions. The exact audit must not be used to forget the
unchanged baseline obligations; it explicitly resolves them.

### 6.3 Explicit joint residual augmentation without preclearing

The full replacement above is a convenient endpoint certificate. For the
preferred current-table residual flow, put `h=2/N` and perform only fraction
h of its old-row changes. At each all-Hamilton pool column send h from its
new group and `h*w` backwards on every one of its 16B existing old edges.
Their total is h. Each affected old row receives `4*h*w` across its four
actual pool columns, and forwards `2*h*w` to each of its two chosen mixed
columns. Each actual mixed column receives at most `4*h*w`; all unchanged
baselines are still protected by (LS.6). Its exact final old load is

\[
H_{\rm mixed}^{\rm partial}=(2+4h)w.
\tag{LS.8a}
\]

At a split-block pool the old load is zero, so its h units go straight to
the sink. Each group has N columns and supplies exactly `Nh=2`. The residual
arcs at each saturated pool carry no direct-to-sink mass; their new traffic
is exactly balanced by actual withdrawals. Each mixed endpoint has enough
current column residual. The final saturated pool load is
`(1-h)*1+h=1`. Every old row conserves one, both new U directions get one
after splitting, and every edge is legal. This constructs short genuine
augmenting paths and verifies the exact (36.4)/(36.5) joint cuts on the
selected union; it does not merely invoke the full-repair existence theorem.
No pool is precleared, no missing-slot resource is issued twice, and no
old excess is separately claimed after normalization.

## 7. Complete joint table and genuine failure of direct addition

All all-Hamilton pool old I traffic has been cleared, because all its
qualified predecessors are affected. Every split-block pool has no qualified
old I traffic by §4. Add `1/N` from each actual new row to each of its N root
columns; both U directions together give `2/N<1`. All R25 groups are included,
not merely the all-Hamilton ones. Split their demand two into the two actual
unit rows, and deduplicate any already admitted actual source identity.

Increased columns lie outside all R25 pools and obey §6. All other columns
have only unchanged or decreased old weights. Therefore all normalized old
rows and every new row have mass one, and every actual target has mass at
most one. Weighted Hall yields the asserted common injection for this
selected source union. Equivalently all exact residual cuts (36.4)/(36.5)
are satisfied by a genuine legal-I completion.

Before redistribution, every column of each all-Hamilton group has old load
one. Its total available direct capacity is zero, less than demand two.
Thus **no** direct addition rule, uniform or nonuniform, can add that group.
The complete I graph with legal ceilings u=1 succeeds by the displayed
replacement. This is neither a fixed missing-cap failure nor a preclear-cut
counterexample being mistaken for unrestricted Hall failure.

This proof covers all actual directed tours and all satellite directions:
the identities use supports and actual cyclic orders, never a representative
orientation. Every directed Hamilton C8 tour has eight actual adjacent blocks;
every local cross-pattern supplies two separately counted directions.
Additional unrelated same-spectrum frozen traffic would require the general
current-capacity criterion and is not included without checking its load.
The usual one-odd, modern, triangle-split, component, and nonempty-path
exclusions are those of ROUND21/25/36: four retained odd cycles, nonempty long
even skeleton, connected F, and singleton residual path.

## 8. Optional general even-block parameter and a failed C6 specialization

The same calculation works for an even clique size `q=2r>=8`, provided

\[
m\ge4,\quad B=\frac{m(q-3)+4}{q/2}\ \text{is a positive integer}.
\tag{LS.9}
\]

Then `L=q-1`, `N=2m-1`, `Phi_H=Bq/[2(q-1)]`, and
`w=1/(2Bq)`. The original row has

\[
r=2m-4,\quad D=4[m(q-3)+4]=2Bq,\quad K=W=1.
\]

Non-Hamilton partitions strictly raise Phi, and the numerator
`m-(2m-4)/(e-1)` increases with every allowed cycle length e<=q, so no
non-Hamilton pool inverse qualifies. The mixed cycle has q-2 consecutive
ones and two zeros, hence four invalid blocks. It admits q-4 usable blocks:
one U block and q-5 interior K blocks. Exact other inverse qualifications are

\[
K' = \frac{[m(q-3)-2q+10]_+}{m(q-3)+4},\qquad
K''=\frac{[m(q-7)+16]_+}{m(q-3)+4},
\]

both less than one; the same conservative baseline `1-8w`, increment `4w`,
and exact final load `6w` follow. The integer condition is `3m=4 (mod r)`;
there are infinitely many m iff r is not divisible by three. Thus q8 is the
smallest nontriangle exact-saturation member of this particular uniform
clique-block construction, and old lengths 7,9,13,15,... are covered.

Trying q6 (old C5) in this exact uniform construction gives
`3m+4=3B`, impossible modulo three. This is an arithmetic obstruction to
this proposed parameterization, not to C5 augmentation in general. Moreover
all its old long cycles would have chords through the U root anyway. The
induced-C5/weak-neighbor problem remains a separate first gap: the present
proof neither derives universal legal escapes from K>=1 nor handles arbitrary
shared competitors outside the explicit graph family.

## 9. Focused actual-F diagnostic (finite evidence only)

`LONG_focused_diagnostic.py` builds the actual 75-vertex F for t=1 and
reconstructs all I ancestors of six named targets using actual cyclic
orders, K qualification, and complete actual I output sets. It checks
three Hamilton pools (including a nontrivial C8 order and a root for which
the satellite bridge endpoint lies in the matching), a split-block pool,
and both directed mixed columns. Its output is
`LONG_focused_diagnostic.json`, which includes the full F edge list.

Observed: each named Hamilton pool has 96 qualified predecessors, each
K=W=1, D=96 and exactly four true R25 collision outputs; its direct uniform
load would be 9/7, and its group's total direct residual is zero. The split
pool has 16 formal inverses with K=7/11 and 80 with K=9/11, hence none
qualified. Each mixed direction has K counts {1:2, 5/6:6, 7/12:80}; its old
load is 1/48, full-replacement final load 1/16, and partial-augmentation
final load 11/336. Both actual old C7 directions have the same I outputs.
The complete old row stays exactly one under both replacement schedules.

These are focused rational checks of the displayed identities, not an
infinite proof and not a survey over graph orders. Lean/Lake/CI were not run.
