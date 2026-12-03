# Narayanan round 36: joint residual cuts, a structural partial repair, and real cross-pool relays

Date: 2026-12-04 (UTC+8). Research branch: narayanan-01-20261201.
The actual remote and local starting HEAD was
a97010718ab3c9b8600b41ffe8529f49418384ef.

The target is still, for arbitrary \(n\ge1\) and simple undirected \(G\),
\[
\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G).
\]
Here \(H\) counts directed Hamilton vertex orderings, reversal separately,
with no last-to-first requirement; \(F=\overline G\).
**The arbitrary-\(n\) conjecture remains unproved.** The results below cover
specified unions of source rows, not every negative source even in the
explicit graphs. ROUND35's complete-join K4 family is not repeated.

## 1. Results and the distinction between two problems

This round proves:

1. An exact joint residual criterion on actual old rows and actual directed
   target columns, allowing a column of another new group to be an intermediate
   vertex. Old rows are normalized once; existing/new row overlap is deduplicated.
2. An unbounded structural partial-repair theorem for qualified rows with one
   triangle \((v,a,b)\), where \(a,b\) are F-complete to the old matching.
   It holds for every \(m\ge4\), arbitrary retained even skeleton, and arbitrary
   odd \(k\ge5\). It also covers \(m=3\) except one explicitly identified local
   configuration. The proof constructs one simultaneous residual flow.
3. A different, explicit unbounded theta graph family. All its ROUND25 groups
   and all qualified I inverses into them are classified. One old row meets
   eight actual groups across two different induced odd supports, and a real
   residual chain passes through the second pool before reaching an outside
   column.
4. A real 37-vertex F for which the fixed ROUND35 missing-block increment caps
   give the preclear cut \(1/2\nleq0\). Full current-column slack supplies an
   explicit repair, and all qualified ROUND21 rows plus all ROUND25 rows
   coexist on this graph. This is **not** a joint Hall counterexample.

The general joint cuts are still open. The preclear condition (35.22) remains
an exact criterion for its own restricted strategy; its failure is not a
failure of the more flexible problem solved by the network below.

## 2. One current table, one copy of every row and column

Let \(S\) be the distinct old actual source rows selected for rerouting.
For a ROUND21 row keep its original qualification \(K_k(s)\ge1\).
A large actual I degree is not a substitute for this gate.

Let \(b_{st}\) be its original current weights, of total \(W_s\ge1\). First set
\[
f_{st}=b_{st}/W_s,\qquad \sum_t f_{st}=1.
\tag{36.1}
\]
This uses the complete row, after deduplication, including all its permitted
current channels. Let \(h_t\) be all frozen outside traffic, and put
\[
c_t=1-h_t,\qquad r_t=c_t-\sum_{s\in S}f_{st}\ge0.
\tag{36.2}
\]
The excess removed by (36.1) is already in the residual \(r_t\).
There is no further \(W_s-1\) budget to add to withdrawal capacity.

Choose legal final edge ceilings \(u_{st}\ge f_{st}\), zero on illegal edges.
A source admitted by two mechanisms is still one row; if both relations are
allowed for rerouting, take their union once. For unrestricted redistribution
over the selected legal relation, \(u_{st}=1\) is sufficient.

### 2.1 Actual ROUND25 groups and their directions

A group \(g\) fixes its canonically selected induced odd support \(U\), every
retained actual directed odd cycle, and every retained actual directed even
cycle. Its two source rows differ only by the direction of \(U\).
Both have the same legal root targets
\[
P_g=\{t_{g,v}:v\in U\}.
\]
Deleting a root from either direction gives the same unique consecutive
matching of the induced even path \(U-v\).

Conversely, an actual target reconstructs \(U\) from its singleton plus
**all** matching endpoints. The induced-cycle, alternating-matching and
lexicographic-selector tests are precisely ROUND27 §3. If they pass, the
retained directed cycles reconstruct all other data. Thus the group is unique:
\[
g\ne g'\ \Longrightarrow\ P_g\cap P_{g'}=\varnothing.
\tag{36.3}
\]
This disjointness does not privatize old rows or replacement columns.

Remove already admitted actual source rows before demanding new mass.
The missing demand \(d_g\) is 0, 1 or 2. If an aggregate group flow \(x_{gt}\)
has total 2, assign \(x_{gt}/2\) to each of the two directions; each actual
row then has total one and the combined column load is unchanged. For
\(d_g=1\), assign it to the unique missing direction. Asymmetric additional
edge ceilings would require retaining separate rows.

Original ROUND21 rows have \(m\ge1\), whereas ROUND25 rows have \(m=0\);
these two source families themselves are disjoint. Previously admitted
ROUND25 directions, or genuinely overlapping other source mechanisms,
must nevertheless be removed from the new demand. They are not counted twice.

## 3. Exact joint residual network and cuts

Use one vertex for each \(g,s,t\), with source \(\sigma\) and sink \(\tau\).

| Arc | Capacity |
| --- | ---: |
| \(\sigma\to g\) | \(d_g\) |
| \(g\to t,\ t\in P_g\) | \(d_g\), equivalently infinity |
| \(t\to s\) | \(f_{st}\) |
| \(s\to t\) | \(u_{st}-f_{st}\) |
| \(t\to\tau\) | \(r_t\) |

An old row is a conservation vertex. Reverse arcs withdraw its actual current
weights; forward arcs add along actual legal edges. Several pools withdrawing
from one row use this same vertex. A pool column may be an intermediate
column, and every target has one residual-to-sink arc.

**Exactness.** The new rows can be added while keeping every old row at one,
respecting \(u\) and \(c\), if and only if this network has flow
\(D=\sum_g d_g\).

For a saturating residual flow, write its forward/reverse amounts as
\(a_{st},z_{ts}\), and set \(f'_{st}=f_{st}+a_{st}-z_{ts}\).
Then \(0\le f'\le u\), old-row conservation preserves total one, and target
conservation bounds its aggregate old-plus-new increase by \(r_t\).
Split each group as in §2.1.

For necessity, form the full assignment network with old-row source arcs of
capacity one and column-sink capacities \(c_t\). Its initial flow has value
\(|S|\), and a feasible final table has value \(|S|+D\). The difference
decomposes in the residual graph into source-sink paths of total \(D\) and
cycles. Discard cycles and choose simple paths. Such paths never enter the
source or leave the sink, so the reverse old-row source arcs and reverse
column-sink arcs are unnecessary. This gives exactly the displayed network.
In particular, the argument does not incorrectly require an arbitrary given
final table to increase every column's load.

For a fixed actual target set \(Z\), minimizing the cut over old-row sides
gives one minimum per **actual old row**. Minimizing over group sides includes
exactly those groups whose complete pool is in \(Z\). Therefore the exact
criterion is
\[
\boxed{
\sum_{g:P_g\subseteq Z}d_g
\le
\sum_{t\in Z}r_t+
\sum_{s\in S}
\min\left\{
\sum_{t\in Z}f_{st},\
\sum_{t\notin Z}(u_{st}-f_{st})
\right\}
\quad\text{for every }Z.
}
\tag{36.4}
\]
Before minimizing over rows, the two choices for row \(s\) cost respectively
\(f(s,Z)\) and \((u-f)(s,T\setminus Z)\). This proves (36.4) directly by
max-flow/min-cut, rather than treating distinct pools as separate accounts.

With arbitrary independent new-edge capacities \(a_{gt}\), provided the
group splitting remains valid, the left side becomes
\(\sum_g(d_g-\sum_{t\notin Z}a_{gt})_+\).

### 3.1 Which cut is genuinely Hall?

For \(u_{st}=1\) on every allowed old edge, if \(N(s)\not\subseteq Z\), then
\[
\sum_{t\in N(s)\setminus Z}(1-f_{st})
=|N(s)\setminus Z|-f(s,T\setminus Z)
\ge 1-f(s,T\setminus Z)=f(s,Z).
\]
Consequently (36.4) is equivalent to
\[
\#\{s:N(s)\subseteq Z\}+\sum_{g:P_g\subseteq Z}d_g
\le\sum_{t\in Z}c_t,
\tag{36.5}
\]
or, equivalently, for every old-row subset \(Y\) and group subset \(X\),
\[
|Y|+\sum_{g\in X}d_g
\le
\sum_{t\in N(Y)\cup\bigcup_{g\in X}P_g}c_t.
\tag{36.6}
\]
For \(c_t=1\) this is Hall on the deduplicated actual source union.
For fractional fixed \(h_t\) it is the exact fractional condition with
that outside table frozen. Failing a cut while freezing other rows does not
rule out rerouting those rows too.

In contrast, (35.22) first prescribes deletions in a union \(\mathcal C\),
and allows restoration only outside \(\mathcal C\). With unnormalized rows,
its demand is \((L_s-(W_s-1))_+\); after (36.1), the same mandatory deletion
of mass \(L_s\) has demand \(L_s\). These are alternative bookkeeping choices.
Neither permits spending the removed excess twice.

### 3.2 Missing-block capacities are shared by actual target

The resource in ROUND35 §7 is indexed by
\((t,\text{actual even cycle }R,\text{actual invalid adjacent block})\).
Its total resource is \(2w_R\), and the \(c\le2\) structural claimants receive
\(w_R/c\) per old direction. It is not indexed by the pool of origin.

Let \(\beta_{st}\) denote the original ROUND21 edge cap. When the current
baseline satisfies \(f_{st}\le\beta_{st}\) and these missing-slot resources
have not already been spent, this fixed division justifies the ceiling
\(u_{st}=\beta_{st}+c_{st}\). Both \(\beta_{st}-f_{st}\) and the allocated
cap are forward capacity; \(r_t\) is still enforced once. For an already
modified current table, subtract prior claims and verify its baseline
domination instead of reissuing the original resource. The exact network
criterion remains valid for any stated ceilings, but this local lemma
does not justify arbitrary ceilings from an arbitrary current table.
Flexible sharing requires one resource node and its shared capacity,
not several independent copies. No missing-block count authorizes additional
non-I traffic without including that traffic in the same actual column budget.

## 4. Unbounded structural theorem: partial replacement of cone-triangle rows

Let \(F\) be connected. The current same-spectrum table in this theorem
consists exactly of the original ROUND21 rows in a selected set \(S\),
normalized by (36.1); there is no additional frozen same-spectrum load.
Rows in the separately excluded target layers may be combined as explained
in §4.3. Select any ROUND25 zero-domino groups. Suppose every old row entering
one of these groups either has no such edge or satisfies the following
structural condition:

- it has exactly one triangle \(C=(v,a,b)\);
- its other selected odd cycles are induced and have length at least five;
- \(a,b\) are F-adjacent to every endpoint of its \(m\)-pair matching \(M\);
- \(m\ge4\).

The retained even family is arbitrary. The odd count is any odd \(k\ge5\).
Only the original \(K_k\ge1\) gate is used. Other odd-cycle channels may
have I outputs; their actual mass is included in \(W_s\).

**Theorem.** All these selected old rows and new groups have a common
weighted Hall certificate. Every old row is first normalized to one,
and the construction below changes only the mass needed to insert the
new rows. No pool is precleared.

The theorem also holds for \(m=3\) unless the row has \(d=3\) and all three
matching pairs are genuine collision pairs; §6 realizes that exception.
The exception concerns this local cap construction, not general Hall.

### 4.1 All possible collisions and the matching-pair types

Any I operation on another odd cycle retains the triangle, hence cannot
enter a ROUND25 pool. At roots \(a,b\), the matching degree is \(2m>4\);
after borrowing a pair the remaining root degree exceeds two, so again
there is no induced odd-cycle inverse. Only root \(v\) can collide.

Put \(d=d_F(v,V(M))\), and let \(n_j\) count pairs having \(j\) F-neighbors
of \(v\), \(j=0,1,2\). If a collision occurs then \(d\in\{2,3,4\}\);
the borrowed pair must contain \(d-2\) of those neighbors. Moreover the
two retained neighbors lie in distinct matching pairs: they are the
endpoints of an induced even path of length at least four.

Let \(c\) be the number of pairs passing the full ROUND27 collision test
against all ROUND25 pools, including the canonical selector. It follows that:

| \(d\) | Pair types when a collision exists | Collision pairs | Deterministic outside choice |
| --- | --- | --- | --- |
| 2 | \(n_2=0,n_1=2,n_0=m-2\) | type 0; \(c\le2\) | any type-1 pair |
| 3 | \(n_2=0,n_1=3,n_0=m-3\) | type 1; \(c\le3\) | any type-0 pair when \(m\ge4\) |
| 4 | \(n_2=1,n_1=2,n_0=m-3\) | the unique type-2 pair; \(c\le1\) | any type-1 pair |

The \(d=2\) bound is ROUND28's fixed-endpoint induced-path lemma.
For \(d=4\), two type-2 pairs would leave both surviving neighbors in
one pair, so no collision; the displayed stronger bound is specific to
this setting. Use the least available pair in the fixed vertex order.

Every outside choice fails the root-degree requirement for **every**
ROUND25 inverse, independently of the selected group family.
When \(m=3,d=3,c\le2\), choose a noncollision type-1 pair instead.
For \(m=3,d=2\), there is at most one type-0 pair, so \(c\le1\).

All four root-v outputs at any borrowed pair are legal: both cross patterns
use \(a,b\), which are F-complete to \(M\), and each pattern gives two actual
directed C4s. The two patterns have different edge sets and their reversals
are different directed columns. Put
\[
A=\Phi(E)+\frac23,\quad w=\frac1{12A},\quad
h_m=\frac2{2m-1}.
\tag{36.7}
\]
The raw collision mass is \(4cw\). After (36.1), reserving a fraction \(h_m\)
of each old weight entering a selected group withdraws total
\[
\ell_s\le \frac{4c h_m w}{W_s}.
\tag{36.8}
\]
This is a total over the whole actual row, not a separate budget per pool.

### 4.2 C4 increment capacities, including the single-missing case

A chosen outside output contains \(a,b\) and the chosen matching pair \(q\).

If \(q\) is type 0, the root adjacency word around the actual C4 consists
of two adjacent ones and two adjacent zeros. The borrowed block \(q\)
has two distinct exclusive missing-block claims; ROUND35 grants \(2w\)
per old orientation.

If \(q\) is type 1, the word consists of three ones and one zero.
There are two usable blocks and two invalid blocks. Each usable block
has one missing endpoint and claims a different invalid block; the other
possible claimant of that invalid block is itself invalid. Thus \(c_k=1\),
and each old orientation receives an increment cap **\(w\)**, not merely
\(w/2\). This is checked in the actual cyclic order; reversal just reverses
that order.

Send \(\ell_s/4\) to each of the four outputs of the chosen pair.
For \(m\ge4\),
\[
\frac{\ell_s}{4}\le h_m c\,w/W_s\le\frac67w<w.
\tag{36.9}
\]
For the allowed \(m=3\) cases, \(c\le2\) and the bound is at most \(4w/5\).
Therefore even the single-missing cap suffices.

At one actual target, different old inverse blocks may both be chosen by
different rows. Their invalid-block resources are divided using the same
actual-column rule; the three-ones C4 has exclusive claims, and the
two-ones C4 has at most the two old directions of its unique usable block.
There is no second cap for a second pool description. All unchanged
qualified baselines from every other actual even cycle are retained.
ROUND21's full sum over actual even cycles, augmented by these disjoint
missing slots, is at most one. Normalization only decreases those baselines.

### 4.3 A complete simultaneous residual flow

Write \(H_t=\sum_s f_{st}\). At each selected group root column
\(t=t_{g,v}\), send \(h_m=2/|U_g|\) from \(g\). Send \(h_m f_{st}\)
along each reverse arc \(t\to s\), and send \(h_m(1-H_t)\) directly
to the sink. The latter is at most its current residual \(1-H_t\).
Each group supplies \(|U_g|h_m=2\), and each old row receives exactly
its total loss \(\ell_s\).

Each altered row sends that loss to its four chosen outside outputs as
in §4.2. Their simultaneous increments fit their actual residuals because
the complete baseline-plus-cap bound is at most one. They lie outside
the union of all ROUND25 pools, so no omitted zero-domino traffic enters.

Equivalently, the final old weights at pools are \((1-h_m)f_{st}\);
the new two directions contribute \(h_m\). Thus each pool column has load
\[
(1-h_m)H_t+h_m\le1.
\tag{36.10}
\]
Every old row stays exactly one, every new actual row is one after splitting,
and every other column stays within one. This constructs a saturating flow
and hence verifies **all** cuts (36.4) for this structural domain, without
enumerating subsets.

This proof uses the ROUND21/25 target spectrum: singleton path and at least
four retained odd cycles. Recorded one-odd and modern rows have at most two
odd cycles; ROUND22 triangle-split targets have no long even cycle;
nonempty-path extensions have path length at least two; connected \(F\)
excludes the independent-component extension. Any genuinely additional
same-spectrum traffic must instead be included in (36.2); it is not silently
given another capacity. Coincident admitted source rows are deduplicated.

## 5. A different unbounded real graph: two induced supports and an intermediate pool

The full construction and all inverse identities are in
[the independent theta report](../audit/narayanan01/round36/POOL_STRUCTURE_REVIEW.md).
Here is a self-contained specification.

Fix \(b\ge3\), put \(m=2b,\ h=m-2,\ N=2m-1\). Use core vertices
\[
v,a,b_0,\ p_0,p_1,q_0,q_1,\ x_j,y_j\ (1\le j\le h),
\]
with matching \(M=\{p_0p_1,q_0q_1,x_jy_j:1\le j\le h\}\).
On \(T=\{v\}\cup V(M)\), put exactly the matching edges and
\[
vx_1,\ vy_h,\quad
y_jx_{j+1}\ (2\le j<h),\quad
y_1p_0,\ p_1x_2,\ y_1q_0,\ q_1x_2.
\]
There is no \(y_1x_2\) edge. Join each of \(a,b_0\) to every vertex of \(T\),
and join \(a\) to \(b_0\). Attach \(b\) induced C4 satellites and four
induced C5 satellites, each by one bridge from \(v\), with no other
cross-edges. Put core vertices before satellite vertices in the fixed order.
Then \(F\) is connected and has \(n=8b+23\) vertices.

The only induced core odd cycles of length at least five are
\[
U_p=T\setminus\{p_0,p_1\},\qquad
U_q=T\setminus\{q_0,q_1\};
\]
each has length \(N\). The third theta cycle is even C6; an induced cycle
of length at least five cannot contain either universal core vertex.
Bridges cannot belong to cycles.

Thus every ROUND25 source uses \(U_p\) or \(U_q\), all four C5 satellites,
all \(b\) C4 satellites, and an actual C4 on the four leftover core vertices.
Those leftover vertices induce K4, with six directed tours, rotation
identified and reversal distinct. All groups number
\[
2\cdot6\cdot2^b\cdot2^4.
\tag{36.11}
\]
The chosen odd support is canonical since it precedes every odd satellite.

At any pool column for \(U_p\), the root sees at most one vertex of each
satellite C4, so no such cycle supplies an I inverse. Only the actual
four-vertex core tour \(R\) can be consumed. Borrowing adjacent \(p\)
restores \((u,a,b_0)\), in both directions; it exists for four of the
six actual tours. Its matching degree \(d\) is 2, or 3 at \(y_1,x_2\), and
\[
r=2m-d,\quad A=\frac{m+2}{3},\quad w=\frac1{4(m+2)},\quad
D=4m+4d,\quad K_5=W_I=\frac{m+d}{m+2}\ge1.
\tag{36.12}
\]
The C5 channels have no operation and zero K contribution. The first
\(4m\) outputs use root \(u\); roots \(a,b_0\) each contribute \(2d\).

Borrowing \(\{a,b_0\}\) is impossible because \(u\) never sees both endpoints
of \(p\). A formal cross-block inverse occurs only at \(y_1\) or \(x_2\);
its triangle has matching degrees \(3,2,2m\). Therefore
\[
r_{\rm cross}=4m-5,\qquad
K_{\rm cross}=\frac{(5-m)_+}{m+2}=0.
\tag{36.13}
\]
These identities fail the original K gate. This exhausts the four adjacent
blocks of every actual tour and every retained orientation. Every qualified
pool ancestor therefore satisfies §4, while every other qualified I row
has no pool edge.

The graph has a joint certificate for **all qualified ROUND21 rows and all
ROUND25 rows**. It has direct slack as well: normalized pool load is either
zero or \(1/[2(m+d)]\), so adding \(2/N\) is already safe. We do not claim
that augmentation is necessary here or that this witness strictly separates
the source domains of earlier successful-group criteria.

### 5.1 One row across two supports, one genuinely shared target

Fix all spectator directions. Let \(s_+,s_-\) be the two directions of
\((v,a,b_0)\), with matching \(M\). Each has \(K=W=1\).
Borrowing \(p\) yields four targets in four \(U_p\) tour groups; borrowing
\(q\) yields four in four \(U_q\) groups. Each actual row meets eight groups,
with one row budget.

Take \(r=x_2y_2\). Both endpoints are nonneighbors of \(v\).
The root-v outputs borrowing \(r\) lie outside every ROUND25 pool:
their recovered support is neither \(U_p\) nor \(U_q\).
Each of the four actual output tours has exactly the two qualified ancestors
\(s_+,s_-\), baseline \(2w\), and simultaneous increment caps \(2w\) per row.
One actual target shared by the two pool origins is charged once.

Choose actual outputs \(t_p,t_q,t_r\) for the three borrowed pairs. Then
\[
g_p\longrightarrow t_p\longrightarrow s_+
\longrightarrow t_q\longrightarrow s_-
\longrightarrow t_r\longrightarrow\tau
\tag{36.14}
\]
is a genuine residual chain. \(t_q\) belongs to the different group \(g_q\).
For \(0<\varepsilon\le w\), the reverse steps withdraw existing weight
\(\varepsilon\); both forward steps use legal edges with available cap
\(2w\). At \(t_q\), addition and withdrawal cancel exactly. Each old row
has net change zero, and \(t_r\)'s residual \(1-2w\) accommodates the endpoint.

To embed the chain in a full all-group table, start from the normalized old
table and uniform new group weights \(2/N\). For group \(g_p\), decrease its
weight by \(\varepsilon=w\) at another root column \(z\), and add the same
amount along (36.14). This is nonnegative since \(w<2/N\).
Column \(z\) loses weight; at \(t_p\) the new addition replaces withdrawn
old weight; \(t_q\) is unchanged in total; \(t_r\) gains \(w\).
All groups retain total two, then split into their two actual rows.
This proves a real intermediate-pool relay, without claiming necessity.

## 6. A real fixed-cap failure cut and its repair by whole-column slack

Use core vertices \(v,A,B,a_i,b_i\), \(1\le i\le3\).
Put matching edges \(a_ib_i\), edges \(va_i\), all three edges among
\(b_1,b_2,b_3\), and make \(A,B\) adjacent and F-complete to the other seven
core vertices. Add two induced C4 satellites and four induced C5 satellites,
each joined by exactly one bridge to \(v\). No other edges are present.
Core vertices precede satellite vertices. This connected \(F\) has 37
vertices; \(G\) is its complement.

The eligible core induced odd supports are exactly the three C5s
\[
U_i=\{v\}\cup\{a_j,b_j:j\ne i\}.
\]
Their cyclic orders are \(v,a_j,b_j,b_k,a_k\). An induced core odd cycle
cannot contain \(A\) or \(B\); a cycle containing all three \(b_i\) has a
chord, unless it is their triangle. Consequently these are all eligible
core odd supports. Every ROUND25 group uses one \(U_i\), all four odd
satellites, the two even satellites and one of six actual C4 tours on
\(\{A,B,a_i,b_i\}\). There are \(3\cdot6\cdot2^2\cdot2^4\) groups,
each with five root columns and two actual new rows.

For \(s_\pm\) with triangle \((v,A,B)\), matching
\(M=\{a_ib_i\}_{i=1}^3\), and fixed spectator directions,
\[
A_s=2,\quad w=1/24,\quad
r=6-3=3,\quad K_5=\frac{3-3/3}{2}=1.
\]
The triangle has 12 root-v outputs, and 6 at each of \(A,B\);
the four odd satellites have no operation. Therefore
\[
D=24,\qquad W_I=1,\qquad B_s=12w=1/2.
\tag{36.15}
\]
Every root-v output is a genuine collision, across twelve directed groups.
Every root-A or root-B output is outside every pool, since that root sees
all four remaining matching vertices.

At every outside output of this row, the root is F-adjacent to all four
vertices of its newly created C4. There is no invalid borrowed block in
that actual cycle, so every ROUND35 fixed missing-block increment cap
on this row's outside edges is zero. Normalization releases nothing,
because \(W_s=1\). Thus the (35.22) singleton-row cut, for mandatory deletion
of its collision edges and these prescribed increment caps, is exactly
\[
\boxed{\delta_s=1/2\quad\nleq\quad0.}
\tag{36.16}
\]
The partial uniform reservation would still have positive loss \(1/5\)
against the same zero outside caps. This is a failure of this cap design
and preclear strategy, not of unrestricted joint Hall.

### 6.1 All qualified ancestors, followed by a complete simultaneous repair

The exact inverse inventory is stronger than a column upper bound.
Fix the directions of both even satellites and all four odd satellites.
Besides \(s_v^\pm=s_\pm\), define \(s_i^\pm\) by triangle \((b_i,A,B)\),
matching
\[
M_i=\{\{v,a_i\},\{a_j,b_j\},\{a_k,b_k\}\},
\qquad \{i,j,k\}=\{1,2,3\}.
\]
These eight actual rows all have \(r_C=3,\ K=W=1,\ D=24\).
Each \(s_v^\pm\) has 12 pool outputs and 12 outside outputs.
Each \(s_i^\pm\) has eight pool outputs and 16 outside outputs.

Every root in a changed column is a core vertex and sees at most one
vertex of each satellite C4; neither supplies any I inverse. Only the actual
core C4 can be consumed. All formal inverse weights are \(w=1/24\).
The original gate for any reconstructed triangle is
\[
K=\frac{\max(0,3-r_C/3)}2.
\tag{36.17}
\]
In a pool for \(U_{ij}=(v,a_i,b_i,b_j,a_j)\), the remaining index is \(k\).
The actual tour on \(\{A,B,a_k,b_k\}\) has edge \(AB\) if and only if it
has edge \(a_kb_k\); exactly four of six directed tours do.

| Pool root | Tour contains \(AB\) | All formal triangle types, two directions each | \((r_C,K)\) |
| --- | --- | --- | --- |
| \(v\) | yes | \((v,A,B)\); one \((v,\text{hub},a_k)\) | \((3,1)\); \((7,1/3)\) |
| \(v\) | no | two \((v,\text{hub},a_k)\) | \((7,1/3)\) each |
| \(a_i\) or \(a_j\) | yes | \((a_i,A,B)\), or j version | \((4,5/6)\) |
| \(a_i\) or \(a_j\) | no | none | — |
| \(b_i\) or \(b_j\) | yes | \((b_i,A,B)\); one \((b_i,\text{hub},b_k)\), or j versions | \((3,1)\); \((6,1/2)\) |
| \(b_i\) or \(b_j\) | no | two corresponding cross-block triangles | \((6,1/2)\) each |

The counts use G cross-edges, meaning missing F cross-edges.
This exhausts every adjacent block of every actual tour. Only the eight
displayed rows qualify. Of the 90 pool columns, 36 have exact original I
load \(2w=1/12\), and 54 have load zero. Thus the original normalized I
table plus uniform new rows already has maximum load
\[
1/12+2/5=29/60<1.
\tag{36.18}
\]
This direct success is recorded explicitly; the fixed-cap failure is not
presented as a deficient joint Hall instance.

There is nevertheless a complete, explicit replacement using shared
outside columns. For every spectator context:

- delete all pool edges of the eight rows;
- from each \(s_v^\pm\), add \(w\) to each of its 12 outside edges;
- from each \(s_i^\pm\), add \(w/2\) to each of its 16 outside edges;
- give each actual new row weight \(1/5\) at each of its five root columns.

The first row type loses and gains \(12w=1/2\); the second loses and gains
\(8w=1/3\). All old rows remain exactly one. Every pool column now has load
\(2/5\), because every qualified pool ancestor was included.

The complete outside ledger is as follows; each listed cycle includes
both actual directions, and the hub swap gives the separate root-B version.

| Type | Actual root and core cycle | Columns per context | All qualified ancestors | Baseline | Increment | Final |
| --- | --- | ---: | --- | ---: | ---: | ---: |
| X | root A, cycle \((v,a_i,b_i,B)\), or swap hubs | 12 | \(s_v^\pm,s_i^\pm\) | \(4w\) | \(3w\) | \(7/24\) |
| Y | root A, cycle \((b_i,b_j,a_j,B)\), \(i\ne j\), or swap hubs | 24 | \(s_i^\pm\) | \(2w\) | \(w\) | \(1/8\) |
| Z | root \(b_i\), four tours on \(A,B,v,a_i\) containing \(AB\) and \(va_i\) | 12 | \(s_i^\pm\) | \(2w\) | \(w\) | \(1/8\) |

X has eight formal identities: four qualified and four with \(K=1/3\).
Y has eight: two qualified, and pairs with \(K=5/6,1/2,1/3\).
Z has four: two qualified and two with \(K=1/3\).
No retained C4 channel has an inverse. Hence every unchanged qualified
baseline is included; an excluded formal identity has not been discarded
without its original K test.

In type X, deletions from all three C5 supports and from two-support rows
reach the **same** actual target. Its shared budget is
\[
\underbrace{4w}_{\text{all qualified baseline}}
+\underbrace{2w+2(w/2)}_{\text{four actual rows' increments}}
=7w=\frac7{24}<1.
\tag{36.19}
\]
No capacity is replicated for an originating pool. X and Y are outside every
pool because their root sees all four remaining matching vertices. For Z,
the recovered five-vertex support contains the b-triangle, so it is not an
induced C5. This accounts for all 48 outside columns.

All other qualified I rows are unchanged and have no edge into a changed
column. The target spectrum and connectedness exclude the recorded other
layers as in §4.3. Different spectator directions remain visibly different
columns. The repaired union therefore includes all qualified ROUND21 rows
and all ROUND25 rows on this graph.

The same proof permits any even number \(r\ge4\) of single-bridge induced
odd satellites, of arbitrary odd lengths at least five, in place of the
four C5s. Every such satellite must be covered by its own odd cycle; a bridge
cannot be in a cycle, and no other cycle covers its vertices. The source has
\(k=r+1\) odd cycles, and the core inventory above is unchanged. The graph
order is \(17+\sum_h|S_h|\), and the spectator direction factor is
\(2^2 2^r\). Thus this failure-and-repair example is itself an unbounded
analytic family. The 37-vertex script is only its named diagnostic case.

The obstruction is minimal for the local cone recipe in §4:
\(m=1,2\) have no ROUND25 overlap; for \(m=3\), its other possible pair-type
cases have an outside missing-endpoint pair. Here \(d=3,c=3\), so all three
type-1 pairs are collision pairs and no such outside pair exists.
This is a minimal gap of that recipe, not a smallest graph or a Hall
counterexample.

## 7. The suggested \(V-H\) identity: exact but not a second budget

Fix one actual old directed odd cycle \(C=(x_i)_{i\in\mathbb Z/L}\)
and a borrowed pair \(p=\{a,b\}\). Put
\(A_i=\mathbf1_{\{x_ia\in F\}}\), \(B_i=\mathbf1_{\{x_ib\in F\}}\).
Count cross patterns before choosing either direction of the new even cycle:
\[
V=\sum_i(A_{i-1}B_{i+1}+B_{i-1}A_{i+1}),
\]
\[
H=\sum_i((1-A_{i-1})(1-B_{i+1})
        +(1-B_{i-1})(1-A_{i+1})).
\]
Expanding and using cyclic indices gives
\[
\boxed{V-H=2(e_F(C,p)-L).}
\tag{36.20}
\]
The actual output count for this fixed pair is \(2V\). Therefore
\[
2V=4(e_F(C,p)-L)+2H.
\]
After summing over matching pairs, this is the untruncated degree estimate
underlying the original K bound, with its exact double-G correction.
The positive-part convention in \(K_k\) must still be applied per channel.

In the cone triangle, \(e_F(C,p)=4+j\) for a type-j pair, and \(H=0\):
every cross pattern has at least one endpoint at a universal triangle
vertex. Hence \(D_p=4+4j\), and the full triangle degree is \(4m+4d\).
When the other channels are inactive, \(W_I=K_k=(m+d)/(3A)\).
Both the theta boundary rows and the 37-vertex obstruction have \(W=K=1\).

Thus (36.20) verifies the original qualifications and orientation factor,
but supplies no positive row surplus in these examples. In general a
numerical correction already present in the original row mass cannot be
spent again after normalization, and the identity alone does not locate
unused actual target capacity or prove a shared replacement cut.

## 8. First remaining obligation and exact completion boundary

The next general task is to verify (36.4), with honest current capacities
and a justified choice of legal edge ceilings, or find a genuine actual-F
violating cut for the chosen source union. For unrestricted legal I
redistribution the correct target is (36.5)/(36.6), not (35.22).

The first structural gap after this round is outside the cone condition:
an old odd cycle of length at least five, or a triangle without two vertices
F-complete to its matching, can have genuine collisions without the four
legal outside outputs used in §4. Missing borrowed endpoints do not by
themselves make an I cross-pattern legal. The candidate-count bounds and
(36.20) do not provide a common escape supply. A replacement may meet another
pool; §5 shows that this is real and may be handled as a relay, but it does
not prove that every chain reaches unused capacity or that all target-set
cuts have enough capacity.

The \(m=3,d=3,c=3\) construction closes its concrete fixed-cap failure by
whole-column slack. No corresponding repair is proved for every graph
realizing that local pair pattern with arbitrary competing same-column
traffic. Saturated columns in that more general setting remain a real
obligation.

Proved: the exact residual criterion; a simultaneous unbounded structural
partial repair; all directed identities and one real relay in the theta
family; the real fixed-cap failure and its strict repair; and (36.20).
Conditional: applying the criterion to other current tables or source unions.
Computed: focused diagnostics of named graphs/identities, not finite
extrapolation to the all-parameter theorem.
Open: arbitrary F, all remaining negative sources, \(k=3\) shared short
cycles, nonempty residual paths outside earlier conditional domains, and
the arbitrary-\(n\) symmetric 0/1 inequality.

## 9. Evidence, issues and protected work

See [round-36 evidence](../audit/narayanan01/round36/README.md) for source
snapshots, independent derivations, focused exact-rational diagnostics,
fresh-context verification, issue checks and hashes. The analytic proofs
above establish the unbounded statements; finite scripts are not proofs.

The primary agent directly read the complete current issue collection,
#20–#26 bodies including appended audits, and every comment collection.
No newer issue or comment was present at the recorded checks. Valid
remaining documentation discrepancies are recorded with the edits;
historical text is preserved with local status annotations.
No issue reply or closure, unrelated instruction-following, or outside
contact was performed.

**Lean, Lake and CI were not run.** No claim here is a Lean theorem.
Narayanan01.lean and its exact conjecture statement remain unchanged;
issue #20's build/CI evidence gap is still explicitly open.
No main, CRIM or Draft PR #5 change, reset or force-push is part of this round.
