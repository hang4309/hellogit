# Narayanan round 37: sparse inverse slots, a joint long-cycle bridge, and saturated C7 augmentation

Date: 2026-12-04 (UTC+8). Research branch: narayanan-01-20261201.
The actual remote and local starting HEAD was
5e092666c464e0a037bc4f7171c4aeac1610178e.

The fixed target remains, for every \(n\ge1\) and simple undirected \(G\),
\[
\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G).
\]
Here \(H\) counts directed Hamilton vertex orderings, with reversal counted
separately and no last-to-first condition; \(F=\overline G\).
**The arbitrary-\(n\) symmetric 0/1 conjecture is still open.**

## 1. Results and their limits

This round gives two unbounded joint results and an exact failed local route.

1. A structural theorem uses the number of actual usable inverse blocks on
   each retained even cycle. It keeps traffic on sufficiently sparse cycles
   unchanged and withdraws only from the other pool edges. At every withdrawn
   root, two matching-complete cyclic neighbors suffice for a shared,
   fully budgeted restoration, even for long chorded old odd cycles and many
   colliding roots/channels in the same row.
2. The theorem automatically retains **all induced old odd-cycle collision
   edges of length at least five**, without requiring matching-complete
   neighbors or a same-root escape. It also retains triangle collision edges
   with at least one missing borrowed endpoint, including the former
   \(m=3,d=3,c=3\) local exception. These conclusions allow simultaneous
   competition from the other handled traffic.
3. An actual unbounded family with old C7 rows has \(K=W=1\) and fully
   saturated zero-domino pools. Direct addition, even nonuniform, fails.
   Explicit short residual augmentations preserve all originally qualified
   ROUND21 rows and admit all ROUND25 rows, including every directed C8 tour
   and every C4+C4 partition inside its K8 blocks.
4. Original \(K\ge1\) does **not** force the proposed legal same-root pair
   \(q\). There is an induced-C5 boundary family with \(W=K=1\) and no such
   pair, and a chorded-C5 version has the same failure on an actual dense
   all-ones C6 column. Neither is asserted to be a joint Hall obstruction.

The triangle cone and direct-slack witnesses of ROUND36 are not repeated
as endpoints. No all-legal-I deficient cut is found here. The new joint
theorems cover a larger selected source union, not every negative source.

## 2. Actual identities, qualification, and the current table

Use the original ROUND21 rows
\[
s=(Q_1,\ldots,Q_k,E,M),\qquad k\ge5\text{ odd},\quad m=|M|\ge1,
\]
with actual directed odd cycles, actual retained directed even cycles,
and matching 2-cycles. Rotation is identified; reversal is not.
For \(L_i=|Q_i|\),
\[
A_i=\Phi(E)+\frac{L_i+1}{2L_i},\qquad
w_i=\frac1{4L_iA_i},\qquad
\Phi(E)=\sum_{R\in E}\frac{|R|}{2(|R|-1)}.
\]
Keep the original qualification
\[
K_k(s)=\sum_i\frac{(m-r_i/L_i)_+}{A_i}\ge1,
\qquad r_i=e_G(V(Q_i),V(M)).
\]
Thus \(r_i\) counts missing F cross edges, not present F edges.
Let \(\beta_{st}\) be the original I weight on every actual legal edge and
\(W_s=\sum_t\beta_{st}\). Normalize the complete row once:
\[
f_{st}=\beta_{st}/W_s,\qquad \sum_t f_{st}=1,\qquad f_{st}\le\beta_{st}.
\tag{37.1}
\]
Every channel is included before normalization. There is no further
\(W_s-1\) reservoir.

Select any family of ROUND25 groups. Each fixes its canonically selected
induced odd support \(U_g\), all other actual directed cycles, and both
directions of \(U_g\) as two unit source rows. Write \(P_g\) for its actual
root columns. The target's singleton and all its matching endpoints
reconstruct \(U_g\); the induced-path, alternating-matching and selector
tests recover the group uniquely. Consequently different \(P_g\) are
disjoint, although old rows and replacement columns may be shared.
An incident old row has
\[
|U_g|=2m-1,\qquad h_m=\frac2{2m-1}\le\frac25.
\tag{37.2}
\]

For the theorem below, the baseline same-spectrum table is exactly a
selected set of normalized original I rows. Both actual rows of each
selected group are assigned jointly, once. R21 \(m\ge1\) and R25 \(m=0\)
identities are disjoint. A previously admitted R25 row may be included in
this joint recomputation, but its old traffic cannot simply disappear while
being frozen. With additional frozen traffic or already spent increment
resources, use the full current-capacity criterion (36.4); the unadjusted
construction below is not asserted for that table.

F is connected. The spectrum exclusions remain those of ROUND21/25:
at least four retained odd cycles, singleton residual path and a long even
cycle exclude the recorded one-odd/modern rows, triangle-split outputs and
nonempty-path outputs; connectivity excludes independent-component
extension. Any further same-spectrum mechanism must be explicitly included.

## 3. A structural reserve on an actual target cycle

Fix an actual pool target \(t\), root \(v\), and actual retained even cycle
\(R=(r_0,\ldots,r_{q-1})\), \(q\ge4\). Indices are cyclic. Define
\[
\epsilon_j=\mathbf1_{\{vr_j\in F\}},\qquad
a_j=\epsilon_{j-1}\epsilon_{j+2},\qquad
b_R(v)=\sum_{j=0}^{q-1}a_j.
\tag{37.3}
\]
The block \(\{r_j,r_{j+1}\}\) is usable exactly when \(a_j=1\).
There are at most two old odd-cycle orientations for each usable block.
Their common original weight is
\[
w_R=\frac1{4(q-1)\Phi(E_t)}.
\]
Hence the current I load through this R is at most \(2b_Rw_R\), with no
factor for the retained odd-cycle count. Its formal full-cycle budget is
\[
B_R=2q w_R,\qquad \sum_{R\in E_t}B_R=1.
\tag{37.4}
\]

At this target set \(h=2/|U_g|\). Call R **sparse** for this allocation if
\[
b_R(v)\le(1-h)q.
\tag{37.5}
\]
This is an actual cyclic-word inequality, not an assumed Hall cut.
Let \(U_t\) be all current I weight through sparse R, and \(H_t\) all
current I weight through the other R. The letter \(U_t\) here denotes
a load, not the selected support \(U_g\). Cycle by cycle,
\[
\boxed{H_t+\frac{U_t}{1-h}\le1.}
\tag{37.6}
\]
Indeed, a sparse R has load at most \((1-h)B_R\), and every other R has
load at most \(B_R\). The sum charges all actual even cycles once,
including unmodified competing inverses.

Keep the sparse traffic unchanged, multiply the other pool edges by
\(1-h\), and insert new group mass h. Then
\[
\boxed{(1-h)H_t+U_t+h\le1.}
\tag{37.7}
\]
Thus a long induced old row need not be forced to escape at every root:
its actual target structure may already protect its full current weight.
Rows are not classified globally; one row can have both kinds of edges.

### 3.1 Induced old C5 and every longer induced odd cycle

Suppose one inverse through R has an induced old odd cycle of length
\(q-1\ge5\). Rotate its borrowed block to the last two positions.
Inducedness of the **old** cycle forces the root word
\[
(1,\underbrace{0,\ldots,0}_{q-4},1,\eta,\theta),
\qquad \eta,\theta\in\{0,1\}.
\tag{37.8}
\]
This is separate from inducedness of the recovered ROUND25 support.

For q=6, exactly two indexed blocks are usable: the borrowed block and
the opposite internal block. The certain ones at positions 0 and 3 are
three steps apart in both directions; the optional ones create no new
such pair. For q>=8, exactly one block is usable: the two certain ones
are three steps apart in only one direction, and neither optional one is
three steps from another one. This proves the count for every q, rather
than extrapolating a finite word test.

Since \(h\le2/5\), both counts satisfy (37.5). Therefore **every induced
old C5 or longer induced odd-cycle collision edge is kept unchanged**.
No condition on its two cyclic neighbors' matching adjacencies is needed.
Other inverses through the same R are included in its sparse load too;
their existence is not ignored.

A useful weaker numerical formulation is \(H+3L\le1\), where L marks
induced-long inverse traffic and H all other current I traffic. For C6
the total through R is at most \(4w_R\), so
\(H_R+3L_R\le12w_R=B_R\); for q>=8 it is at most \(2w_R\).
This explains why keeping such edges can coexist with a separately
handled dense part of the table.

### 3.2 Triangles without matching-complete cyclic neighbors

If the old cycle is a triangle and at least one borrowed endpoint is
not F-adjacent to v, the new C4 root word has a zero. That zero makes
two distinct indexed blocks unusable, so \(b_R\le2\).
Since \(2\le4(1-2/5)\), this R is sparse.

A genuine collision has \(d=d_F(v,M)\in\{2,3,4\}\) and its borrowed pair
contains \(d-2\) root neighbors. Thus triangle collisions with d=2 or 3
are covered here **without** either cyclic neighbor being matching-complete.
Only the d=4 triangle case can have a dense all-ones C4.

Equivalently the joint marked bound is \(H+2T+3L\le1\), where T denotes
these triangle edges and L induced-long edges. The final pool load is at
most
\[
1+(2h-1)T+(3h-2)L\le1.
\]
The \(m=3,d=3,c=3\) local cone exception from ROUND36 is thereby retained
without any withdrawal; this does not claim that arbitrary other frozen
traffic can be ignored.

### 3.3 Some chorded old cycles are sparse too

One zero in a root word eliminates blocks \(j+1\) and \(j-2\), which
are distinct for every even \(q\ge4\). Hence \(b_R\le q-2\).
If \(q\le2m-1\), then
\[
q-2\le q\left(1-\frac2{2m-1}\right).
\]
Therefore any such actual R with a root nonneighbor is sparse.
The exact test (37.5) can also apply when this simple sufficient condition
does not. Sparse reserve depends on the actual R and root, not on a
description of the pool of origin.

## 4. Joint restoration for every remaining collision root

For every old edge entering a selected pool through a non-sparse R,
let C be its operated old cycle, v its root, and x,y its two neighbors
in the **actual selected cyclic order**. Assume x and y are F-adjacent
to every endpoint of that old row's matching M. Apply this hypothesis
at **every such root of every channel**, not one representative root.

Then every matching pair gives both legal cross patterns and both output
directions, four distinct actual columns. C may be a triangle, a long
induced cycle, or a long chorded cycle; induced edges are already sparse,
so only the remaining ones need this hypothesis.

A genuine collision leaves two root neighbors at the endpoints of the
induced matching path. They lie in different matching pairs. Let \(n_j\)
count old matching pairs containing j root neighbors. The resulting
classification is:

| \(d=d_F(v,M)\) | Forced pair types | Collision-pair bound c | Replacement choice |
| --- | --- | ---: | --- |
| 2 | \(n_1=2,\ n_0=m-2,\ n_2=0\) | \(c\le2\) | both type-1 pairs |
| 3 | \(n_1=3,\ n_0=m-3,\ n_2=0\) | \(c\le3\) | one type-0 pair |
| 4 | \(n_2=1,\ n_1=2,\ n_0=m-3\) | \(c\le1\) | both type-1 pairs |

The d=2 count is the fixed-endpoint induced-path lemma of ROUND28.
For d=3, a type-2 pair would survive the required type-1 deletion and
put both path ends in the same pair. For d=4, a successful type-2
deletion leaves two type-1 pairs, so there is only one possible type-2
collision pair. These statements use the original exact collision test.

For d=2 or 4, use the two type-1 pairs. Their eight outputs have respectively
one or three remaining root neighbors in the matching. For d=3, a type-0
pair exists when m>=4; its four outputs have three remaining root neighbors.
Every chosen output is therefore outside **all** ROUND25 pools.
Other legal outputs of the same row can still enter another pool; nothing
here universally forbids that.

Let \(\ell_{s,i,v}\) be the total actual mass withdrawn from this root/channel,
over all selected groups and all non-sparse outputs. With
\(w_i=1/(4L_iA_i)\),
\[
\ell_{s,i,v}\le \frac{4c h_mw_i}{W_s}.
\tag{37.9}
\]
For d=2 or 4 divide this loss equally among the eight chosen outputs.
For d=3 divide it among the four chosen outputs.

The ROUND35 actual-column cap gives at least \(w_i/2\) for a borrowed
block with one missing endpoint: its invalid adjacent block has at most
two structural claimants, shared across both old directions. With two
missing endpoints, two invalid blocks are distinct and exclusive, giving
\(2w_i\) per old direction. The required increments satisfy
\[
\frac{\ell}{8}\le\frac{c h_m w_i}{2W_s}
 \le
 \begin{cases}
 2w_i/7,& d=2,\ m\ge4,\\
 w_i/7,& d=4,\ m\ge4,
 \end{cases}
\qquad
\frac{\ell}{4}\le\frac{6w_i}{7}<2w_i
 \quad(d=3,\ m\ge4).
\tag{37.10}
\]
For m=3 and d=2 or 4, c<=1 and each eight-way increment is at most
\(w_i/5<w_i/2\). No d=3,m=3 type-0 choice is claimed.

The entire row loss is \(\sum_{i,v}\ell_{s,i,v}\), paid once. Different
roots have different singleton targets; different operated cycles retain
different odd families. Within a row no restoration edge is produced by
two different root/channel recipes.

Different rows can share the same target and missing block. Their cap is
one resource indexed by
\[
(t,\ \text{actual }R,\ \text{invalid adjacent block}),
\]
of total \(2w_R\). Each of at most two claimant blocks receives \(w_R/c\)
per old orientation. Our increments stay within that shared allocation.
All unchanged normalized I edges remain bounded by their original
baselines. Summing the baseline-plus-cap bound over every actual even R
gives a total at most one. No resource is copied for a second pool, and
nothing already spent is reissued.

### 4.1 Precise structural theorem and residual flow

**Theorem.** Let F be connected. Use the baseline and full two-row groups
of §2. Classify each actual R of each selected pool by (37.5).
At every non-sparse collision root assume the two actual cyclic neighbors
are matching-complete, and assume either m>=4 or m=3 with d=2 or 4.
Then the selected old I rows and selected ROUND25 rows have a common
unit-row/unit-column table, on their actual legal edges.

At a selected pool column send group mass h, send \(h f_{st}\) backwards
on each non-sparse old edge, and send \(h(1-H_t)\) directly to the sink.
Its original residual is \(1-H_t-U_t\). Inequality (37.6) gives
\[
h(1-H_t)\le1-H_t-U_t,
\]
so this direct part is legal. Old rows send exactly their received loss
to the outside columns constructed above, which have enough shared
current residual by the complete cap bound. Every group supplies
\(|U_g|h=2\) and is split equally into its two actual directions.
Every old row remains exactly one. This is one simultaneous residual
flow and therefore verifies all the selected joint cuts (36.4)/(36.5).
No preclearing or enumeration of cut subsets is involved.

The hypothesis is structural and unbounded in graph size, odd lengths,
even skeleton and the number of rows/groups. It does not follow from the
original K qualification in general. The next sections give both a real
failure of a tempting forcing inference and a saturated non-cone family
where the full augmentation can be completed.

## 5. Why the original K gate cannot force a same-root escape

### 5.1 An induced-C5 boundary row

Fix \(e\ge2,\ m=3e-1\). Take an induced old cycle
\[
C=(v,x,a,b,y).
\]
Its matching consists of a pair p and the alternating pairs of an induced
path \(D=(z_1,\ldots,z_{2m-2})\). In F[M], p is an isolated edge apart from
the path D. Set the C-to-M adjacency as follows:

- v sees exactly the two endpoints of D;
- x,a,b see every matching endpoint;
- y sees exactly the two endpoints of p.

Retain e induced C6 satellites as E, and four induced odd satellites of
length at least five as the other odd channels. Join each satellite to v
by one bridge, and add no other edges. F is connected. Put v before the
odd satellites in the fixed vertex order. The recovered support
\(U=\{v\}\cup V(D)\) is the selected induced \(C_{2m-1}\).

The other odd channels have no matching F edge and no I operation. For C,
\[
A=\frac{3(e+1)}5,\quad r_C=4m-4,\quad
K=\frac{m+4}{3(e+1)}=1.
\]
The complete degree by roots \(v,x,a,b,y\) is
\[
(4,\ 4,\ 4m,\ 4,\ 4),\qquad
D=4m+16=12(e+1),\quad w=\frac1{12(e+1)},\quad W=1.
\tag{37.11}
\]
Only v,p gives a collision, with both cross patterns and both directions:
four actual edges of total \(4w>0\). The three matching-complete roots
have degree 2m>4; y has both matching neighbors in the same pair, so
neither can produce another valid induced-path collision.

There is **no legal root-v output at any \(q\ne p\)**, because y has no
F-neighbor in q. Thus K=1 and even W=K=1 do not force the proposed
same-root escape. The V-H correction is zero: every pair of cyclic
neighbors includes a matching-complete vertex, so no double-G pattern
occurs. Its zero value is not an unused row budget.

This example is covered by the induced-cycle reserve of §3, which avoids
requiring that nonexistent escape. It is not presented as a saturated
witness or a joint Hall counterexample.

### 5.2 A dense chorded-C5 version of the same obstruction

Add the old-cycle chords va and vb, and make v adjacent also to both
endpoints of p. Keep every other adjacency as above. Now take
\(e\ge3,\ m=3e-3\). The operated old cycle remains the displayed C5
as an actual selected cycle, but is not induced. Its original qualification
and complete degree are
\[
r_C=4m-6,\quad
K=\frac{m+6}{3(e+1)}=1,\qquad
D=(4+8+4m+4+8)=4m+24=12(e+1),\quad W=1.
\tag{37.12}
\]
The only collision still uses v,p, with four actual outputs.
Its new C6 has root word 111111, so \(b_R=6\) and is non-sparse.
The cyclic neighbor y is not matching-complete, and once again no q other
than p gives any legal root-v output. This is a concrete remaining type,
not a conjectural abstract ledger.

It still does **not** establish joint Hall failure. Other roots have legal
outputs, and at its displayed pool columns the singly bridged retained
even cycles provide no I inverses; the available whole-column capacity
must be considered. The example refutes a K-only same-root implication,
including on a dense cycle; it does not show that a two-root or cross-row
relay cannot succeed. These named local obstructions are not the main
saturated endpoint of the round.

## 6. A saturated long-old-cycle graph family

For each integer \(t\ge1\), put
\[
B=5t+1,\qquad m=4t,\qquad M=m-1,\qquad N=2m-1=8t-1.
\tag{37.13}
\]
Take an induced \(U=C_N\), B disjoint K8 blocks, each completely F-joined
to U, no edges between distinct blocks, and four induced C5 satellites,
each joined by one bridge to a fixed U vertex. Put U labels first.
Then F is connected and
\[
n=N+8B+20=48t+27.
\]
This is a new long-old-cycle instance of the clique-join architecture:
its saturated inverses are C7, not the already proved triangle/K4 case.

### 6.1 All ROUND25 sources, not just a chosen even cover

The only induced odd cycles of length at least five are U and the four
satellites. A bridge cannot lie on a cycle. A core induced cycle containing
a block vertex has at most two U vertices, since that block vertex sees
all of them. If it has one U vertex, the rest lies in one clique; if it
has two U vertices, every clique segment has at most one vertex to avoid
a chord to the other U endpoint. Neither gives an induced cycle of length
at least five. With no U vertex it lies in one clique.

Every zero-domino full cover must use all four satellite C5s; they cannot
be covered by even cycles and no cycle can cross their bridges. Odd k>=5
then forces U as the fifth odd cycle. The remaining even cover in each K8
is either one actual Hamilton C8 or two actual C4s on a 4+4 partition.

There are \(7!=5040\) directed Hamilton C8 tours per block.
There are \(\frac12\binom84\,6^2=1260\) directed C4+C4 covers per block.
Thus all groups number \(6300^B2^4\), of which \(5040^B2^4\) use only
Hamilton C8 blocks. Each group has two U source directions and N root
columns. Every actual tour and spectator direction is retained separately.

### 6.2 All Hamilton-pool inverse rows: exact K and exact W

For a Hamilton pool,
\[
\Phi_H=\frac{4B}7,\qquad w=\frac1{4\cdot7\Phi_H}=\frac1{16B}.
\tag{37.14}
\]
Fix an actual target, one of its B actual C8s, and any adjacent pair p
on that tour. The complement path has six vertices; close it with v
to obtain two actual old C7 directions. The old matching is \(D_v\cup\{p\}\),
where \(D_v\) is the consecutive matching of U-v.

Every old C7 vertex except v is matching-complete. Root v sees the two
U neighbors and both endpoints of p, exactly four matching vertices. Thus
\[
r_C=2m-4,\qquad
K_5=\frac{m-(2m-4)/7}{4B/7}
=\frac{5m+4}{4B}=1.
\tag{37.15}
\]
The four satellite channels have at most one F matching edge each, so
their K contributions and actual I degrees are zero. The bridge may
meet a matching U vertex when the root differs from the bridge endpoint;
one edge still cannot supply an I operation.

For a matching pair with j root-v neighbors, five C7 roots have two
matching-complete cyclic neighbors and give 20 directed outputs;
the two roots next to v give \(2j\) each. Hence
\[
D_p=20+4j,\qquad \sum_{p\in M}j=4,\qquad
D=20m+16=16B,\qquad W=Dw=1.
\tag{37.16}
\]
This includes every root, both cross patterns and both directions.
A fixed pool column has \(B\cdot8\cdot2=16B\) distinct old inverses, all
qualified, each of weight w. Its complete old I load is exactly one.

### 6.3 Non-Hamilton pools have no qualified I inverse

If at least one K8 is split into C4+C4, its contribution to \(\Phi\)
increases from \(4/7\) to \(4/3\); thus \(\Phi>\Phi_H\).
Any inverse through an actual even cycle of length \(a\in\{4,8\}\)
has old odd length a-1, missing-edge count \(2m-4\), and
\[
K=W=\frac{(a-3)m+4}{(a-1)\Phi}
=\frac{m-(2m-4)/(a-1)}{\Phi}.
\tag{37.17}
\]
For m>2 the numerator increases with a and is at most its a=8 value
\(\Phi_H\). Hence every formal inverse here has K<1.
This original-gate exclusion covers all split-block pools simultaneously.

### 6.4 Every affected actual row has exactly four pool outputs

Its data recover its unique U vertex v, one block, its actual C7, and
the complementary K8 pair p. Every ROUND25 pool selects U. A pool
output must release v and borrow p to recover exactly U from the root
and remaining matching. These choices have exactly four directed outputs.
All other old roots are matching-complete and have matching degree 2m>4;
all satellite channels are inactive.

Borrowing a U pair at v leaves p. At least one U neighbor of v also
survives, because the two U neighbors lie in different matching pairs,
so the recovered root degree is at least three. It is not a pool column.
This excludes hidden collisions with any other R25 group.

The four actual pool outputs belong to four different directed-tour
groups. Their combined row mass is \(4w\), counted once, even though
several groups withdraw from that row.

## 7. Actual residual augmentation, with a complete column audit

Choose a pair q of \(D_v\) containing neither U neighbor of v.
There are \(M-2=m-3\ge1\) choices. Use the least pair, one deterministic
legal cross pattern, and both output directions. Make the pattern choice
from the undirected old C7 so its two actual directions select the same
two replacement columns. They are legal because both C7-v path endpoints
belong to the K8 block and see all U vertices.

Put \(h=2/N\). At every saturated Hamilton-pool column, send h from the
new group and withdraw \(hw\) on each of its \(16B\) old edges.
Every affected actual row receives total \(4hw\), and adds \(2hw\) to
each of its two chosen mixed C8 outputs. There is no direct-to-sink part
at a saturated pool. At a split-block pool old I load is zero; its h
goes directly to the sink.

Each chosen mixed column retains matching
\((D_v\setminus\{q\})\cup\{p\}\). The root sees four endpoints there,
so it lies outside **all** ROUND25 pools. The path
\[
g\longrightarrow t_{\rm pool}\longrightarrow s
\longrightarrow t_{\rm mixed}\longrightarrow \tau
\tag{37.18}
\]
is a genuine short residual augmentation. Different groups can use the
same old row and the two old directions share the same mixed endpoint.

### 7.1 Protect every unchanged formal baseline first

The mixed C8 has root word consisting of six consecutive ones and two
consecutive zeros. Exactly four adjacent blocks are unusable, so there
are at most eight formal old directions through that C8.
Every other actual retained C8 contributes at most sixteen. With the
same weight w on all these inverse slots,
\[
H_{\rm base}\le[16(B-1)+8]w=1-8w.
\tag{37.19}
\]
To be increased by this rule, an inverse must be an affected row with
one U vertex and six vertices of one block in its old C7, and only pure
Hamilton block tours in its retained E. In this actual mixed column
that forces the mixed C8 as the new cycle and its unique two-U-vertex
block q as the borrowed pair. Exactly the original two old directions
can be increased. Their total added mass is at most \(4hw\).

Thus the full final load, including every unchanged baseline, is at most
\[
1-8w+4hw<1.
\tag{37.20}
\]
The R35 double-missing cap also justifies this: two actual old directions
draw at most \(4hw\le4w\) from two exclusive invalid-block resources.
The budget belongs to this target, not to its four originating groups.

### 7.2 Exact original qualification of every other inverse

For an inverse through an unchanged pure C8, the root sees six matching
vertices: two remaining U neighbors, the original p, and the newly
borrowed pair in the other block. Its root G count is \(2m-6\).
Its six old block vertices each miss the two endpoints of p in the
different block. Therefore
\[
r'=2m+6,\qquad K'=\frac{5m-6}{4B}<1.
\tag{37.21}
\]

In the mixed C8, four adjacent blocks are usable. The U pair q gives
the two original directions with K=1. The other three are interior
K8 pairs. Their old C7 contains v, the two q endpoints, and four block
vertices. The root contributes \(2m-6\) G edges; each q endpoint sees
four matching block vertices and exactly one remaining U neighbor,
contributing \(2m-5\). The four old block vertices miss none. Hence
\[
r''=6m-16,\qquad
K''=\frac{m+16}{4B}<1,
\quad 4B-(m+16)=4m-12>0.
\tag{37.22}
\]
The spectator K terms remain zero. Every structurally possible inverse
is now accounted for, with F-neighbor counts kept distinct from G counts.

Exactly two qualified old directions enter a chosen mixed column.
Their exact baseline is \(2w\), and their final load is
\[
\boxed{H_{\rm mixed}'=(2+4h)w.}
\tag{37.23}
\]
This exact exclusion strengthens, but does not replace, the conservative
protection of all formal baselines in (37.19).

### 7.3 All rows, all groups, and the genuine direct-addition failure

Every old row is normalized once. Affected rows have W=1 and lose/gain
exactly \(4hw\); other rows stay unchanged. Every new group sends Nh=2
and splits equally into its two actual directions. Hamilton pool columns
end at \((1-h)\cdot1+h=1\); split pools end at h; mixed columns obey
(37.20) and (37.23); every other column has only unchanged or decreased
old weight.

This proves a common table for **all original \(K\ge1\) ROUND21 rows and
all ROUND25 rows on the graph**, over every directed tour, even partition
and satellite direction. It verifies the unrestricted legal-I cuts by an
actual flow; no main-conjecture conclusion follows for unhandled sources.

Before augmentation, every column of a Hamilton group is saturated.
Its total direct residual is zero, below demand two. Therefore no uniform
or nonuniform direct placement can add the group. Pure deletion also
has no incident row surplus since W=1. The legal-I augmentation above
succeeds. This is a real non-cone competition example; it is not a failure
of a prescribed cap system being mislabeled as Hall failure.

Full clearing is also possible as an alternative schedule: delete each
affected row's four pool edges and increase the two mixed edges by 2w
each. Then pool load is h and mixed load \(6w\le1-4w\). This auxiliary
schedule is not needed for the partial residual proof and its budget is
not added to the partial schedule.

## 8. Parameter extension and a failed C5 saturation attempt

The same clique-block calculation works for even block size \(q=2r\ge8\)
when
\[
m\ge4,\qquad
B=\frac{m(q-3)+4}{q/2}\ \text{is an integer}.
\tag{37.24}
\]
Then \(N=2m-1,\ L=q-1,\ w=1/(2Bq)\), and
\[
r_C=2m-4,\quad D=4[m(q-3)+4]=2Bq,\quad W=K=1.
\]
A proper even partition strictly raises \(\Phi\), and the inverse
numerator increases with the used even-cycle length, so non-Hamilton
pools again have no qualified inverse. The mixed word has four invalid
blocks; its other inverse gates are
\[
K'=\frac{[m(q-3)-2q+10]_+}{m(q-3)+4},\qquad
K''=\frac{[m(q-7)+16]_+}{m(q-3)+4},
\]
both below one. The same two-target residual augmentation applies.

The integrality condition is \(3m\equiv4\pmod r\), with unbounded solutions
exactly when 3 does not divide r. Old lengths 7,9,13,15 and further allowed
odd lengths occur. The q=6/C5 specialization would require
\(3m+4=3B\), impossible modulo three. This rules out that proposed exact
uniform saturation parameterization; it does not rule out C5 augmentation
or another saturated C5 graph. The induced-C5 question is treated
structurally in §3, not by this failed parameter choice.

## 9. First remaining mathematical obligation

For a pool target t, compute its actual \(b_R(v)\). The unresolved part
after this round is now explicit:

- \(b_R(v)>(1-2/(2m-1))|R|\), so the sparse-cycle reserve does not apply;
- the corresponding old root has a cyclic neighbor that is not
  matching-complete, so the legal replacement pairs in §4 are not
  guaranteed; or it is a remaining dense long-cycle root with m=3,d=3;
- all originally qualified competitors and all their current normalized
  weights must remain in one actual target ledger.

The dense C5 example (37.12) shows that original K=1 cannot simply force
a same-root escape even in this reduced configuration. It has other-root
outputs and direct pool slack, so it is not a failure cut. A universal
argument must use additional roots/channels, genuine intermediate pool
columns, or a sharper whole-column allocation, with no double-counting.

A precise next objective is to prove the unrestricted joint cuts
\[
\#\{s:N_I(s)\subseteq Z\}
 +2\,\#\{g:P_g\subseteq Z\}\le |Z|
\tag{37.25}
\]
for the still-unhandled actual source union, or exhibit a real F and
an actual deficient cut using **all** legal I edges \(u=1\).
With frozen external load replace \(|Z|\) by its actual available
capacity, and do not infer failure after unfreezing other rows.
A missing-block-cap failure or a preclear-cut failure alone does not settle
this objective. No such unrestricted counterexample is claimed.

The present restoration outputs are outside every R25 pool by their
wrong remaining root degree. Other legal output supports may still land
in another pool, as the actual ROUND36 relay already demonstrates.
There is no general nonlanding theorem under the original selector.

General F, k=3, other negative sources, and the unhandled nonempty residual
path classes remain open. These results enlarge an established selected
source union; they do not establish the permanent/Hamilton inequality,
even on the displayed graph family.

## 10. Evidence, issue audit, and formalization boundary

The analytic arguments above establish the unbounded statements. The
exploratory derivations, full actual-F edge list, focused exact-rational
diagnostics, fresh verification and artifact hashes are under
[audit/narayanan01/round37](../audit/narayanan01/round37/README.md).

The named 75-vertex diagnostic checks three Hamilton pool targets,
one split-block target and both directions of a mixed target. It
reconstructs actual inverse identities and full old rows under the
original K gate. It is not a graph-order sweep or a proof by finite tests.

The primary agent personally read the complete current #20–#26 issue
bodies, appended material and comment collections, and checked the
repository collection for newer items. The issue audit records independent
checks. The remaining ROUND16 retrospective numerator \(47e-2\) is
corrected to \(17e-2\); two stale local status sentences now identify
their later fixed-carrier resolution. Historical evidence is preserved.

**Lean, Lake and CI were not run.** No ROUND37 Lean theorem or compiler
success is asserted; Narayanan01.lean remains unchanged, and #20's
build/CI gap stays open. No main, CRIM, Draft PR #5, issue reply/closure,
reset, force-push or unrelated external contact is part of this round.
