# ROUND39: seven simplicial fault vertices, a genuine group deficit, and other-root repair

Research branch: `narayanan-01-20261201`.
Starting task HEAD: `1f1b3e2072350f69f9d57633bca91e120fc52372`.

This note proves an unbounded actual-graph result for the full normalized
original-qualified ROUND21 I table together with every ROUND25 row on the
specified graphs. It uses the original positive-part K gate. It does not
prove the arbitrary-n symmetric 0/1 permanent/Hamilton inequality, which
remains open. It makes no unrestricted Hall-failure claim and no claim that
every possible final allocation must move the particular obstructed rows.

The new point is a dense collision root with **no legal same-root output
outside the entire ROUND25 pool union**, inside an actual whole-group
direct-capacity deficit. The chosen minimal-overload withdrawal is positive
on that row. A different root of that same actual row supplies four legal
outside outputs; a full-column inverse inventory proves simultaneous repair.
The deleted joins use all seven positions of U, with seven distinct retained
centers, rather than a common missing-join vertex.

## 1. Inputs read and hashed

The live ROUND38 HANDOFF and ROUND38 §§2–3,8–10, ROUND37, ROUND36, ROUND21
and ROUND25 supply the source identities, original K gate, complete-row
normalization, exact selector and full residual ledger used here.

| Input | SHA-256 |
| --- | --- |
| `HANDOFF.md` | `f820a4170582d16939e292073dff7ac0ddb82d565e1608802c03cb716ea0d30e` |
| `research/NARAYANAN_01_ROUND38.md` | `dede86db0d5f15989fc23dac95566025185509a25a7927220243e087b52838a8` |
| `research/NARAYANAN_01_ROUND37.md` | `b959cf1e39643eb8d3c81a19d8dcc75b6e82f5b120c7d77fd0769a9c87c84e86` |
| `research/NARAYANAN_01_ROUND36.md` | `fee706fcdc15583e79548846d4e54c6d4222935cace7e763a93a5e86b698196a` |
| `research/NARAYANAN_01_ROUND21.md` | `32d36e812c8459f394f013cad0dae6d17d09833884f46c6b4e6d1185b226d25c` |
| `research/NARAYANAN_01_ROUND25.md` | `fe4d83b02653843b5836b34bbf829b78f066acd35deefc0bab1f28e274cf703d` |

## 2. The actual graph family

Let q be any even integer with q≥28. Fix m=4 and

\[
U=(u_0,u_1,\ldots,u_6)=C_7.
\]

Take seven disjoint blocks B_i inducing K_q, indexed by i modulo seven.
In B_i mark one vertex y_i. Every ordinary vertex of B_i is F-adjacent to
every vertex of U. The marked y_i sees exactly u_i in U: delete y_i u_j for
all j≠i. There are no F edges between distinct blocks. Attach four disjoint
induced C5 satellites, each by one bridge to u_0 and with no other external
edges. All U vertices precede all satellite vertices in the fixed order.

F is connected, G is its simple undirected complement, and

\[
n=7q+27.
\]

There are 42 deleted joins, at all seven U positions. The unbounded
parameter is the actual even block size q; no finite graph-order census is
used.

### 2.1 All induced odd supports and the actual selector

Each y_i is simplicial: its entire F-neighborhood is

\[
(B_i\setminus\{y_i\})\cup\{u_i\},
\]

which is a clique. Therefore no induced cycle of length at least four can
contain y_i.

After deleting the y_i, the core is C7 fully joined to seven mutually
disconnected cliques. An induced cycle containing a block vertex has at
most two U vertices, since that block vertex sees all selected U vertices.
With no U vertex it lies in one clique. With one U vertex all other cycle
vertices lie in one clique, creating a chord once the cycle is long. With
two U vertices, each intervening block segment has at most one vertex:
two vertices in such a segment would both see both U endpoints and create
a chord. Thus its length is at most four. Bridges never belong to cycles.

The complete list of induced odd supports of length at least five is
therefore U and the four satellite C5s.

Every ROUND25 full cover must use the four satellite cycles. Its required
odd number k≥5 of induced odd cycles then forces U as its fifth odd cycle.
The original lexicographic selector chooses U. The remaining cover splits
each B_i into actual directed even cycles of lengths at least four. The
cycles are unlabelled, rotations are identified, and reversal is distinct.

For completeness, if

\[
E_q=q!\,[z^q]\exp\!\left(\sum_{\substack{r\ge4\\r\ {\rm even}}}\frac{z^r}{r}\right),
\]

then all groups number E_q^7 2^4. The Hamilton groups number
((q−1)!)^7 2^4. Each group has precisely two actual U directions and
seven actual root columns. These counts are descriptive; no enumeration
of these enormous families is needed in the proof.

## 3. The complete pool inverse inventory and original qualification

At a Hamilton pool column rooted at v∈U, let D_v be the unique consecutive
matching of the induced path U−v. A formal inverse chooses one of the seven
actual C_q tours, an adjacent block p of that tour, and one of the two
directions of the old cycle C=(v, path on B_i−p). The source matching is
D_v∪{p}, of size four. Every old inverse is counted in this inventory;
there is no assumption that only a selected ancestor enters a column.

The common original edge weight and the channel normalizer are

\[
\Phi_H=\frac{7q}{2(q-1)},\qquad
w=\frac1{4(q-1)\Phi_H}=\frac1{14q}.
\tag{MC.1}
\]

Each retained satellite has at most one F edge to the matching. Its
positive-part K contribution and its full actual I degree are both zero.
For the consumed old C_{q−1}, the root contributes four missing edges to
the six U matching vertices, and possibly one more when p contains y_i
and v≠u_i. If y_i is in the old cycle, it contributes six missing edges
when v=u_i, and five when v≠u_i. All ordinary block vertices are
matching-complete. Consequently

\[
r_C\in\{4,5,9,10\},\qquad r_C\le10=4m-6,
\]

and the exact original gate is

\[
K(s)=\frac{[4-r_C/(q-1)]_+}{\Phi_H}
\ge\frac{8q-28}{7q}\ge1.
\tag{MC.2}
\]

Thus every structurally usable Hamilton-pool inverse is originally
qualified. This uses the original positive part per channel; a large
actual degree is not substituted for qualification.

### 3.1 Every split pool has zero qualified I load

If some block is split, the total even cover has at least eight cycles.
Each actual even cycle contributes strictly more than 1/2 to Phi, so
Phi>4=m. An inverse through an actual cycle of any allowed length a has
only its consumed odd channel active, hence

\[
K(s)=\frac{[4-r_C/(a-1)]_+}{\Phi}<1.
\tag{MC.3}
\]

All four satellite channels remain inactive. Thus **every** inverse of
**every** split pool is excluded by the original gate. This covers all
even partitions, all actual tours and both directions, without assuming
that a split consists of two particular cycle lengths.

## 4. Exact complete-row normalization, including the double-G term

Let D_s be the complete actual I degree of a Hamilton-pool ancestor. The
satellite degrees are zero, so

\[
W_s=D_s w,\qquad f_{st}=w/W_s=1/D_s.
\tag{MC.4}
\]

Here D_s counts all old-cycle roots, all four matching pairs, both cross
patterns whenever legal, and both output directions. It is not replaced
by K. The exact possibilities are as follows. Counts in the last column
are adjacent borrowed blocks on the selected C_q, before the two old
directions are included.

| Relation of v to u_i | Borrowed pair / old-cycle position of y_i | r_C | D_s | Number of blocks |
| --- | --- | ---: | ---: | ---: |
| v=u_i | p contains y_i | 4 | 16q−32 | 2 |
| v=u_i | p excludes y_i; y_i two old cyclic steps from v | 10 | 16q−48 | 2 |
| v=u_i | p excludes y_i; all other positions | 10 | 16q−56 | q−4 |
| v≠u_i | p contains y_i | 5 | 16q−36 | 2 |
| v=u_i±2 | p excludes y_i; y_i two old cyclic steps from v | 9 | 16q−44 | 2 |
| v≠u_i,u_i±2 | p excludes y_i; y_i two old cyclic steps from v | 9 | 16q−46 | 2 |
| v≠u_i | p excludes y_i; other usable positions | 9 | 16q−52 | q−6 |

To derive the table, use the exact identity

\[
D_s=4((q-1)m-r_C)+2H_{GG}.
\tag{MC.5}
\]

Only v and y_i can be non-complete matching vertices of the old cycle.
Thus H_GG vanishes unless those two vertices are two actual cyclic steps
apart. In the center case H_GG=4. In the other case it equals 4−eta,
where eta indicates that v misses the D_v-partner of u_i. The C7 matching
gives eta=0 exactly for v=u_i±2, and eta=1 otherwise. This proves the
extra 8 or 6 in the table. In particular several rows have W>K.

At v=u_i every adjacent block is usable. At v≠u_i the root word has one
zero, at y_i, so precisely two blocks are unusable. The counts in the
table follow from whether p contains y_i, places it two steps from v,
or leaves it at an ordinary internal position. They are independent of
the arbitrary actual tour of B_i and its direction.

An alternative useful bound, with no detailed table needed, is

\[
D_s\le16q-32.
\tag{MC.6}
\]

It follows either from the table or by restoring all deleted joins:
this only increases actual legal I outputs, and the full-join complete
degree is 16q−32. The source cycle and matching remain fixed.

## 5. A genuine whole-group deficit in the full normalized table

Define

\[
\begin{aligned}
A_q&=\frac4{16q-32}+\frac{2(q-4)}{16q-56}+\frac4{16q-48},\\
B_q&=\frac4{16q-36}+\frac{2(q-6)}{16q-52}+\frac4{16q-44},\\
C_q&=\frac4{16q-36}+\frac{2(q-6)}{16q-52}+\frac4{16q-46}.
\end{aligned}
\]

At each root, one block has that root as center, two block centers are at
cyclic distance two, and the other four are in the generic case. The
**complete normalized old column load** at every Hamilton pool column is

\[
H(q)=A_q+2B_q+4C_q.
\tag{MC.7}
\]

This sums all seven actual even cycles, every adjacent inverse block,
both old directions and the complete W of each source. It is the same
for all actual tours and spectator directions.

There are 2q usable old directions in the center block and 2(q−2) in
each of the six others. By (MC.6),

\[
H(q)\ge\frac{14q-24}{16q-32}>\frac78.
\tag{MC.8}
\]

The original inverse-column bound gives H(q)≤1; strict inequality also
follows because some formal blocks are absent and some W>1. Therefore a
whole Hamilton group has total direct residual

\[
\mathcal R(q)=7(1-H(q))<\frac78<2.
\tag{MC.9}
\]

No uniform or nonuniform direct addition can satisfy the group's demand
two. This deficit is computed after complete original-row normalization,
so it is not an unnormalized saturation artifact.

For the named q=28 graph, n=223 and

\[
H=\frac{246836864497}{266393782200},\qquad
\mathcal R=\frac{19556917703}{38056254600}\approx0.513895.
\tag{MC.10}
\]

## 6. A remaining dense root with no same-root exit

Fix block i and root v=u_i. Choose an actual pool inverse with y_i as
one of the two old cyclic neighbors of v; the borrowed pair p excludes
y_i. There are two such adjacent p blocks, and both old directions,
for every actual Hamilton tour. The target root word is all ones, so
b_R=q; this collision is not sparse.

The row's root matching degree is d=4. Pair p is its sole type-2 pair;
the three U pairs have types 1,1,0. Since y_i sees no vertex of U−v,
both cross patterns fail at **every** U pair. All legal outputs at this
same old root use p, and they are exactly the four genuine pool outputs.
Thus its same-root outside capacity is genuinely zero, even if all legal
same-root edges rather than prescribed missing-block caps are allowed.

For these rows,

\[
r_C=10=4m-6,\quad D_s=16q-56,\quad
K=W=\frac{8q-28}{7q}.
\tag{MC.11}
\]

At q=28 these are actual K=W=1 rows. This realizes the sharp missing-edge
threshold for blocking all q'≠p patterns, inside a genuine whole-group
normalized direct deficit. It is not another fixed-cap-failure example.

## 7. Independently certified other-root exits

Every pool-incident actual source has one U vertex v in its old cycle C,
q−2 vertices from a unique block B_i, matching D_v plus its complementary
block pair p, and six pure Hamilton tours from the other blocks. Every
ROUND25 source selects U. Consequently the only possible pool operation
releases v and borrows p; the four cross-pattern/direction outputs are
all valid and distinct. No satellite channel is active. Thus **exactly
four** pool edges of the actual row can be withdrawn, although they
belong to four different directed-tour groups.

Choose the least ordinary block vertex z in C whose two actual cyclic
neighbors are ordinary block vertices too. Such a z exists: at worst
there are q−3 ordinary vertices in C, and at most four of them neighbor
v or y_i, leaving at least q−7 choices. Choose the least pair a in D_v.
At root z, borrow a, use both cross patterns and both output directions.

The two actual cyclic neighbors of z are complete to U, so all four
outputs are legal. The root z sees all eight old matching vertices.
After borrowing a it sees all six remaining matching vertices. Hence
these columns are outside **every** ROUND25 pool, whose recovered induced
odd cycle would require root degree two. This conclusion does not depend
on the name of any originating group.

Each replacement column has singleton z, one mixed C_q containing three
U vertices and q−3 vertices from B_i, six pure C_q tours from the other
blocks, and the retained matching p plus two U pairs. The choices depend
on actual unoriented support and adjacency data; reversing an old cycle
produces the same four replacement columns, while retaining two distinct
old rows.

### 7.1 Full competing-column budget, including unchanged ancestors

The singleton z has no F-neighbor in any other block. Therefore **none**
of the six pure retained C_q cycles can be consumed by any I inverse at
this column. Only the unique mixed cycle can supply an inverse.

Its at most 2q actual old directions each have original edge weight
w=1/(14q). All selected rows have W≥K≥1. Thus the full normalized
baseline, including every originally qualified ancestor whether changed
or unchanged, is bounded by

\[
H_{\rm outside}\le2qw=\frac17.
\tag{MC.12}
\]

The bound protects even unqualified formal inverse slots; it does not
discard a competing row without its gate. There are no omitted inverses
through other even cycles. All existing ROUND25 traffic is zero here by
the independent outside-pool proof.

Give **every actual eligible inverse edge at this actual column** an
increment allowance h w, where h=2/7. At most 2q edges can use it, so
their combined increase is at most h/7. This preallocation uses the
actual column once, not one copy per originating pool, old direction,
or restoration choice. Its final load is at most

\[
\boxed{\frac{1+h}{7}=\frac9{49}<1.}
\tag{MC.13}
\]

This is an independently proved whole-column reserve. The new root word
on the mixed cycle is all ones; a missing-block cap would supply zero.
The successful reserve comes from the absence of every other even-cycle
inverse channel at this actual singleton, with every remaining baseline
explicitly protected.

## 8. Minimal actual-overload withdrawal and simultaneous restoration

Use the full normalized original-qualified I table. Jointly add all
ROUND25 groups once, each with h=2/7 at its seven pool columns and h/2
from each of its two actual directions. Different group pools are disjoint
under the original exact induced-support/matching/selector inverse test.

At every Hamilton pool column use

\[
\delta=H+h-1>0,\qquad
\lambda=\delta/H\in(0,h].
\tag{MC.14}
\]

The strict positivity follows from H>7/8>5/7=1−h. Withdraw only the actual
overload: from every old edge withdraw lambda f_st. The column then
has old-plus-new load H−delta+h=1. The direct contribution is exactly
1−H, used once. No W−1 reserve is added after normalization.

For a distinct affected old row s, its four pool outputs have the same
root v and hence the same H. Sum their loss before restoring:

\[
\ell_s=\frac{4\lambda}{D_s}=\frac{4\lambda w}{W_s}
\le\frac{4hw}{W_s}.
\tag{MC.15}
\]

Add ell_s/4=lambda/D_s to each of the four independently certified
other-root outputs. Each increment is at most h w since W_s≥1, fitting
the preallocated actual-column budget (MC.13). Every actual old row
therefore remains exactly one. Its four originating groups never obtain
four separate row reserves.

In particular, every obstructed row of §6 loses positive mass under the
minimal-overload withdrawal, but has no same-root pool-external edge on
which to restore it. The other-root outputs resolve that concrete
zero-capacity root.

Every split pool has old qualified I load zero by (MC.3), and receives h
directly. Every other column is unchanged or is one of the audited mixed
columns. Each actual new row has seven entries h/2=1/7. The full assignment
therefore proves:

**Theorem.** For every even q≥28, all original-K-qualified ROUND21 rows and
all ROUND25 rows of the seven-center graph F have a simultaneous unit-row,
at-most-unit-column table on actual legal edges. It includes all even
partitions, all actual directed tours and all spectator directions.

The explicit residual path is group → Hamilton pool → actual old row →
the same row's different-root mixed column → sink. Conservation and all
full column budgets have been verified analytically, so the unrestricted
u=1 Hall cuts hold for this selected source union.

The result does **not** say that every possible redistribution must move
the obstructed rows, or that all selective-freezing strategies fail.
It establishes a genuine group deficit and an explicit positive minimal
withdrawal at a dense zero-same-root-exit row, together with complete
other-root repair. No unrestricted deficient cut is asserted.

## 9. Focused diagnostic and its limits

`MULTICENTER_diagnostic.py` constructs the named q=28, n=223 graph from its
actual F edge set. It computes original positive-part K and complete W
from every legal root/pair/pattern of every examined source. The two tour
contexts use a genuinely different tour in one block and reverse all four
satellite directions. They are on the same graph, not a graph-order sweep.

The exact recorded observations in `MULTICENTER_diagnostic.json` are:

- 5,152 distinct actual pool-source directions, with all seven roots in
  both contexts and 368 qualified actual inverses per pool column;
- seven exact (r_C,D,K,W) signatures, including K=W=1 and W>K cases;
- 28 dense no-same-root-exit old directions per context;
- 2,576 actual split-pool inverse directions, all excluded by original K;
- 160 selected actual replacement columns audited against **every**
  structurally legal inverse, then its full qualification and normalization;
- exactly two increased actual directions at each of those diagnostic
  columns; the symbolic proof conservatively permits all 2q directions;
- whole-group direct residual (MC.10), positive minimal delta and lambda,
  and full final column loads below 9/49.

The diagnostics check the symbolic construction; the unbounded conclusion
comes from §§2–8. No Lean, Lake or CI run is claimed. Only this review and
the associated `MULTICENTER_*` diagnostics are written by this subtask.
