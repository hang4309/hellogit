# Narayanan ROUND41: one simultaneous flow for every global-port mixed cover

Date: 2026-12-04 (UTC+8). Research branch: narayanan-01-20261201.
The actual remote and local starting HEAD was
3cbca09c21ce742ef0540a15e6acd5af7a3f8cb2.

The sole target remains, for every n>=1 and simple undirected G,
\[
\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G),\qquad F=\overline G.
\]
H counts directed Hamilton vertex orderings, with reversal separate and
without a last-to-first condition. **The main conjecture remains open.**

This round closes the concrete ALL-mixed-cover obligation in ROUND40 §10:
on the SAME seven-global-port-per-block graph, every original-qualified
ROUND21 row and every ROUND25 row have one simultaneous legal fractional
table. This includes all mixed/split even covers, all actual tours and
both source directions; the earlier pure groups are included once.

The proof selects nonport roots whenever available. Their missing
neighbors force a large shared deficit across the actual inverse
channels. If the consumed old circle contains only ports besides its U
vertex, a same-root type-0 operation supplies a different, disjoint
class of exits. No pure donor circle is required, and the old
two-marked-direction bound is replaced by a newly proved bound of four
where necessary.

The analogous all-group interface graphs with six and seven joined
blocks are also covered below. These are auxiliary source-union
theorems, not proofs of the permanent inequality even on these graphs:
the union still does not exhaust all negative sources.

## 1. Read gate, unchanged qualification, and one current table

The real branch HEAD matched the supplied ROUND40 SHA. The read gate
included HANDOFF, ROUND40 §§2–6,8–10, ROUND39/36 and the original
ROUND21/25 rules. The primary agent directly read issue bodies,
appendices and comment collections #20–#26 and the new-issue inventory.

Retain the original qualification and each channel's positive part:
\[
A_i=\Phi(E_s)+\frac{L_i+1}{2L_i},\qquad
K(s)=\sum_i\frac{(L_i m-r_i)_+}{L_iA_i}\ge1,\qquad
r_i=e_G(C_i,V(M)).
\tag{41.1}
\]
The r counts missing F cross edges. Actual legal I edges in channel i
have original weight beta_st=1/(4 L_i A_i). Normalize the COMPLETE
actual row exactly once:
\[
W_s=\sum_t\beta_{st}\ge K(s),\qquad
f_{st}=\frac{\beta_{st}}{W_s},\qquad \sum_t f_{st}=1.
\tag{41.2}
\]
Every root, matching pair, legal pattern, output direction and old odd
channel occurs in W_s. Its removed excess is already in current column
slack; no extra W_s-1 allowance is added.

Start from this full original-qualified R21 table and construct one
joint table for the entire R21/R25 union. Previously covered pure R25
directions are members of that union, not a second demand. Their prior
R40 allocation is allowed to change; its increments are not frozen on
top of the new baseline. Additional unspecified frozen same-spectrum
traffic is not part of this statement.

For an actual column t and actual even circle R in E_t, put
\[
w_R=\frac1{4(|R|-1)\Phi(E_t)},\qquad
B_R=2|R|w_R,\qquad \sum_R B_R=1.
\tag{41.3}
\]
An inverse slot is an adjacent block of the actual directed R together
with one old odd-circle direction. Let Q_R be the structurally usable,
original-qualified slots, and L_R their FULL normalized current load.
The ROUND40 identity remains
\[
B_R-L_R
=(2|R|-|Q_R|)w_R+
\sum_{\alpha\in Q_R}w_R\left(1-\frac1{W_{s_\alpha}}\right).
\tag{41.4}
\]
All unchanged competitors are included. Below, missing-slot deficits
are counted once in this actual-column sum, rather than assigned as a
private budget to each source.

## 2. The same global-port graph and all actual groups

For every even q>=28, let U=(u_0,...,u_6)=C7. There are seven original
clique supports B_i=K_q, each with a marked vertex y_i and seven ordinary
ports P_i. All ordinary block vertices are F-complete to U, whereas
y_i sees only u_i in U. Set
\[
P=\bigcup_iP_i,\quad |P|=49,\qquad
N_i=B_i\setminus P_i,\quad |N_i|=q-7.
\tag{41.5}
\]
Every port is F-adjacent to every other core vertex. Distinct N_i are
anticomplete. Four C5 satellites each have a single bridge to u_0 and
no other external edge. This is exactly ROUND40's global-port graph,
with n=7q+27; it is connected.

### 2.1 All induced odd supports and the original selector

Each y_i is simplicial: its neighbors form a clique. An induced circle
of length at least four cannot contain it. After excluding marks, a
port is universal on the remaining core and U, so it also cannot lie
on an induced circle of length at least four.

The remaining core is a union of cliques complete to U. If an induced
circle contains a core vertex and at least three U vertices, that core
vertex forces a chord. With no U it is inside a clique; with one U its
remaining path is in one clique. With two U vertices, each intervening
clique segment has at most one vertex, giving length at most four.
Satellite bridges belong to no circle.

Thus the only induced odd supports of length at least five are U and
the four satellites. Every R25 source must use all five. Ordering U
before the satellites makes the original lexicographic selector U.
Ambient triangles are allowed throughout.

The remaining 7q core vertices have an ARBITRARY actual even cover E,
all circle lengths at least four. This includes circles crossing any
number of original blocks, short port circles, split covers and every
actual direction. No pure-support or fixed port-quota hypothesis is
imposed on E.

A group fixes E and all four satellite directions, leaving the two U
source directions separate. Its seven targets have root v in U and
the unique alternating matching D_v of U minus v. The original induced
support/alternating matching/selector reconstruction makes different
group pools disjoint. It does not privatize old rows or repair columns.

### 2.2 Every pool-incident old row and the original K gate

An actual pool inverse selects R in E, an adjacent core pair p on R,
and one old circle direction. It has
\[
C=v+(R\setminus p),\qquad
M=D_v\cup\{p\},\qquad m=4,\qquad L=|R|-1.
\tag{41.6}
\]
The notation means closing the actual remaining path with v. The four
retained odd circles are the satellites.

Each satellite has at most one F edge to the eight matching vertices.
Its missing-cross-edge count is at least 39, so its positive K term is
zero since L_i m=20. It has no actual I operation, which would require
two distinct cross edges. Consequently
\[
K(s)=\frac{(4-r_C/L)_+}{\Phi(E_t)}.
\tag{41.7}
\]
If e=|E_t|>=8, then Phi(E_t)>e/2>=4, and every inverse fails K>=1.
Such pools have zero qualified old load. All changes therefore arise
from e<=7; a qualified pool ancestor also has Phi<4 since r_C>=4.

For a fixed actual old row incident to any pool, its unique U vertex v
and its unique non-U matching pair p are determined. Every pool output
must release v and borrow p. There are AT MOST four such outputs,
over all groups, from two patterns and two actual directions. A mixed
circle can make one pattern illegal; equality is not assumed.

Every pool output and every repair below has the same even-length
multiset as that row's pool outputs. Thus its weight beta is the same
1/(4 L Phi) at every edge used in the transfer.

## 3. Every old circle containing a nonport has four nonport-root exits

Choose a root z from the actual C deterministically:

- If C contains a mark, choose its least mark. Distinct marks are
  nonadjacent, so its two cyclic neighbors are ordinary core vertices,
  except possibly the unique U vertex v.
- Otherwise choose its least ordinary nonport. There are no marks
  anywhere in C, so its neighbors again are ordinary, except possibly v.

If neither cyclic neighbor is v, borrow a fixed pair from D_v. Both
neighbors are U-complete, so both connection patterns and both actual
output directions are legal: four distinct exits.

If one neighbor is v, the other is ordinary. The two U-neighbors of v
lie in two DIFFERENT pairs of D_v. Use each such pair in the unique
pattern connecting v to its U-neighbor, and take both directions.
This gives four distinct outputs. Different borrowed pairs leave
different actual matchings. This also covers old triangles.

The new root z is a nonport, the matching has four U vertices plus p,
and the created circle R_* has exactly three U vertices. All other
even circles have no U vertex. The recovered seven-vertex R25 support
is neither U nor a satellite. Hence every exit is outside EVERY R25
pool.

### 3.1 Four marked directions is a global bound at one actual column

Fix one actual repair column t from this recipe. Any old row increased
there must also have a pool output. Its old matching contains six U
vertices, whereas t's matching contains four. Its inverse borrowed
block must therefore consist of two U vertices.

Only R_* has U vertices. Its three U vertices induce at most two edges
in C7, so at most two actual adjacent U-U blocks can be borrowed back.
Each reconstructs at most two actual old directions. Therefore
\[
\boxed{\#\{\text{actual increased incoming edges at }t\}\le4.}
\tag{41.8}
\]
Every possible originating pool and old root is already included in
this count. An unchanged inverse through any other actual circle remains
in the full L_R. No R40 two-direction assertion is imported.

### 3.2 Every root-word zero pays a distinct actual missing block

For root z in N_i, all vertices of the other six N_j are nonneighbors.
The actual even circles of t contain 7q vertices in total: 7q-3 core
vertices plus three U vertices. Among foreign nonports, only the two
vertices of p can be absent from these circles. Thus their root words
have at least
\[
Z\ge6(q-7)-2=6q-44
\tag{41.9}
\]
zeros altogether.

On an actual directed circle R=(a_j) of length l, write
x_j=1 if za_j is an F edge and zero otherwise. The adjacent borrow
block (a_(j+1),a_(j+2)) can be inverted only if x_j=x_(j+3)=1.
A zero x_j therefore forbids this block. Different zero positions give
different actual blocks, including for C4. If z_R is the number of
zeros, at least z_R blocks, hence 2z_R old-direction slots, are absent.

Using (41.4), retaining every other actual baseline, and l<=7q gives
\[
\boxed{
\sum_R(B_R-L_R)
\ge\sum_R 2z_Rw_R
\ge\frac{6q-44}{2(7q-1)\Phi}.
}
\tag{41.10}
\]
This is a combined deficit over the actual circles. No particular
mixed channel is assumed to have a missing block, and no other channel
is assumed empty.

Let h=2/7. If each increased actual edge receives at most h w_R*,
the four-direction bound gives
\[
\sum_s\Delta_{st}\le4h w_{R_*}
=\frac{h}{(|R_*|-1)\Phi}\le\frac2{21\Phi}.
\tag{41.11}
\]
The full actual column therefore retains the strict margin
\[
\boxed{
1-H_t-\sum_s\Delta_{st}
\ge\frac{49q-460}{21(7q-1)\Phi}>0.
}
\tag{41.12}
\]
At q>=28 the coefficient is at least 304/1365. A genuinely changed
column has Phi<4, so its complete final load is strictly below
1289/1365. The stronger column-dependent expression (41.12), rather
than that optional uniform bound, is the certificate used.

## 4. The few-port residual case: stay at the U root

If C has no nonport, it consists of v and ports only. This includes a
triangle with just two ports; the proof requires no seven-port stock.

In the three-pair matching D_v of C7 minus v, exactly one pair a has
BOTH endpoints nonadjacent to v. The other two pairs each contain one
of v's U-neighbors. Keep root v and borrow this type-0 pair a.
The two old cyclic neighbors of v are ports, so both patterns and both
output directions are legal: four actual distinct exits.

Their matching is (D_v minus a) union {p}. The reconstructed support
contains p and omits a, so it is neither U nor a satellite. These are
outside all R25 pools. Their roots belong to U, disjoint from the
nonport roots in §3.

At such an actual target, only R_* contains U vertices, namely the two
adjacent vertices of a. A pool-incident row increased here must borrow
that very U-U block to recover six U matching endpoints. Consequently
there are at most TWO actual increased old directions in the entire
column, irrespective of the number of originating groups.

The root word on R_* has two adjacent zeros and ones at every port.
Those zero positions forbid exactly three adjacent blocks when
|R_*|=4, and four when |R_*|>=6. In particular the real same-column
slot deficit is at least 6 w_R*. All other baseline channels remain:
\[
\boxed{
\sum_R(B_R-L_R)\ge6w_{R_*}
>2h w_{R_*}\ge\sum_s\Delta_{st}.
}
\tag{41.13}
\]
The spare margin is at least (38/7)w_R*. This is a shared target
calculation, not a separate allowance for each old direction.

## 5. One joint flow, including all previously covered pure groups

At every actual R25 pool column compute the COMPLETE normalized old
load H_t. Give aggregate new flow h=2/7 there, split as 1/7 for each
actual new direction. Withdraw only the necessary overload:
\[
\delta_t=(H_t+h-1)_+,\qquad
\lambda_t=
\begin{cases}
\delta_t/H_t,&H_t>0,\\
0,&H_t=0.
\end{cases}
\qquad 0\le\lambda_t\le h.
\tag{41.14}
\]
The withdrawal from old edge st is lambda_t f_st. Pools of different
actual groups are disjoint.

For each actual old row combine its losses over ALL pools once:
\[
\ell_s=\sum_{\text{pool }t}\lambda_t f_{st}
\le\frac{4h\beta_s}{W_s}\le4h\beta_s.
\tag{41.15}
\]
Choose the four exits of §3 or §4 according to its actual C, and add
ell_s/4 to each. A row with ell_s=0 stays unchanged. Each increment is
at most h beta_s, exactly the cap proved in (41.11) or (41.13).

The two output classes have disjoint root sets. Within each class the
per-column inverse count includes all sources and origins. Thus all
restorations fit simultaneously. Every old row keeps total one, every
new actual direction has total seven times 1/7=1, and every pool ends
at H_t-delta_t+h<=1. Every outside column retains its full baseline
and obeys its proved deficit bound.

**Global-port all-cover theorem.** For every even q>=28, ALL original
K-qualified ROUND21 rows and ALL ROUND25 rows on the graph in §2
admit a common unit-row, at-most-unit-column table on their actual
legal edges. All mixed/split covers, all port allocations, all tours,
all retained directions and both old/new source directions are included.

This is one new joint table, not two tables for pure and mixed groups
placed side by side. Previously admitted pure rows are deduplicated
and their allocation may change. R21 and R25 source rows themselves
are disjoint by positive versus zero matching count.

The explicit residual paths are group -> its pool column -> actual old
row -> one of that row's legal outside columns -> sink. Accordingly all
cuts (36.4)/(36.5) hold for this source union with u=1. No finite
enumeration or unrestricted Hall counterexample is asserted.

## 6. Genuine all-mixed competition, with no pure donor circle

The theorem covers much more than rearranging interchangeable port
labels. To exhibit actual nonport mixing, choose one ordinary nonport
a_i in every N_i and use seven supports
\[
S_i=(N_i\setminus\{a_i\})\cup\{a_{i+1}\}\cup P_i
\quad(i\pmod7).
\tag{41.16}
\]
Each has q vertices, its own mark, seven ports, and a foreign ordinary
nonport. Each supports actual Hamilton tours; in every legal tour the
foreign vertex is flanked by ports. No S_i is an original B_j. Every
retained circle at a repair of one of these groups is genuinely mixed.

For every such actual tour, each pool root has at most 24 structurally
unusable directed slots, from the six marks it misses. Exclude at most
28 further directed slots whose borrowed block meets a foreign vertex:
two adjacent blocks times two directions in each of seven circles.
Each remaining actual inverse has r_C<=12. If its mark is retained,
v contributes four missing edges, the mark at most six, and the foreign
vertex at most two. If the mark is borrowed, its contribution disappears.
Hence
\[
K(s)\ge\frac{8q-32}{7q}\ge1\qquad(q\ge36).
\tag{41.17}
\]
There are at least 14q-52 qualified actual directions. Satellites have
zero degree and the full operated degree is at most 16(q-1), so
f_st=1/D_s>=1/[16(q-1)]. At every root,
\[
H_t\ge\frac{14q-52}{16(q-1)}>\frac57,\qquad
\sum_{v\in U}(1-H_{t_{g,v}})<2.
\tag{41.18}
\]
Thus whole-group direct insertion genuinely fails, uniformly over all
the stated tours, for every even q>=36.

When v=u_i is adjacent to the retained y_i in the old circle and p has
two ports, the four original pool outputs are still the only same-root
outputs. The exact values remain r_C=10, D_C=16q-56 and
K=W=(8q-28)/(7q); the foreign ordinary vertex is U-complete and p is
universal. The full theorem repairs these rows at nonport roots while
handling all other groups simultaneously.

Focused actual-graph diagnostics and independent execution results are
reported in the audit, with every unchanged inverse channel included.
They are finite checks of named instances; (41.16)–(41.18) and §§2–5
provide the unbounded proofs.

### 6.1 Two recorded actual columns on one q=36 graph

The author diagnostic uses q=36, n=279. In the all-mixed cover (41.16),
each of the seven pool roots has 480 structurally usable directions and
452 original-qualified directions. For its recorded symmetric tours,
\[
H_t=\frac{1508996890746589073}{1728930710436209280},\qquad
\sum_{v\in U}(1-H_{t_{g,v}})
=\frac{219933819689620207}{246990101490887040}<2.
\]
The equal seven loads are a property of these named tours; the proof
of (41.18) does not assume equality.

The named old no-same-root-exit row has r_C=10, D_C=520 and K=W=65/63.
The nonport rule releases y_0=7. Its recorded repair column has SEVEN
actual positive-flow inverse channels and no retained original-block
pure circle. The full unchanged baseline is
12590327003/160171482380; the simultaneous increment, obtained by
summing each marked row's actual withdrawals once, is
274046383292153873/392339191594113158980. Their sum is below one.
The two recorded marked directions are included in the global bound
of four; no equality with four is assumed.

On the SAME graph another cover consists of a C12 on ports, a mixed
C60 on the remaining B_0/B_1 vertices, and five C36s. Inverting the
port circle yields an actual ports-only old C11 with
\[
\Phi=\frac{16470}{4543},\quad r_C=4,\quad D_C=160,\quad
K=W=\frac{1652}{1647}>1.
\]
It therefore passes the original gate. The type-0 same-root repair has
two marked directions and four invalid blocks in its modified C12.
The complete baseline is 58742619107/91341330480 and the simultaneous
increment is 41362463/31803069040; their sum is below one. Its retained
C60 has 116 structurally usable directions but ZERO qualified ones,
whereas each retained C36 has 68 qualified directions. No formal
inverse is promoted to actual occupation without its K test.

The diagnostic checks 7102 complete actual old-row profiles arising
from these named columns and their pool withdrawals, not a graph-size
sweep. Its operation helpers are adapted from the earlier author code,
so it is explicitly an author transcription check. Fresh independent
reviewers use their own code and record their separate actual fixtures,
counts and identities in the audit. Distinct tours are not claimed to
be identical objects merely because a summary count agrees.

## 7. The six- and seven-block interface cases

These are the distinct two-interface-per-block graphs of ROUND40 §6,
not changes to the global-port graph just proved.

For six joined blocks, one other core component retains at least one
actual even circle invisible to any released core root in the joined
region; for a root in the separate component, at least one actual
circle in the joined region is invisible. The four-exit recipe in
ROUND40 §6.1 applies to all mixed
old circles. The new global marked count (41.8) improves its column
bound to
\[
H_t^{\rm final}
\le1-\frac1{2\Phi}+\frac{h}{L\Phi}
\le1-\frac{17}{42\Phi}
<\frac{151}{168}.
\tag{41.19}
\]
L>=3 and Phi<4 for a changed column. This replaces the previously
inconclusive coarse 8/7 bound and gives the same complete all-group
flow, including the pure groups.

For seven joined blocks, the 14 interface vertices are global ports.
Now |N_i|=q-2, and a nonport-root column misses at least 6q-14 foreign
nonports. The proof of §3 gives
\[
\sum_R(B_R-L_R)-\sum_s\Delta_{st}
\ge\frac{49q-145}{21(7q-1)\Phi}.
\tag{41.20}
\]
For q>=28 the coefficient is at least 409/1365, so the complete
nonport-root final load is below 5051/5460. The ports-only branch is
exactly §4 and has its separate missing-block certificate.

Thus all original-qualified R21 and all R25 rows also have a common
table on the r=6 and r=7 interface graphs for every even q>=28.
The old failed 8/7 and 9/7 upper bounds were never deficient Hall cuts.

## 8. Failed approaches, verification scope, and issues

The first attempted mixed extension merely reassigned the 49 twin
ports among seven monochromatic nonport supports. It is valid but
too close to the previous pure-circle argument to resolve the stated
mixed obligation. Another candidate retained a small amount of genuine
nonport mixing and sought five occupied donor slots in another circle.
Its separate author derivation is retained as a partial route, but
the main all-cover theorem requires neither a pure donor nor any port
quota per consumed circle.

Trying to choose a port root in every old circle fails as a universal
recipe when that circle has few or no ports. A private per-row copy of
outside slack is also invalid. The proof instead exhausts the two
actual cases and counts their simultaneous inverse images at each
column before any flow is withdrawn.

The primary agent read the current issue bodies, appended audits and
all comment collections #20–#26, plus new items. Initial inventory:
latest issue #26, no comments in those seven collections. The earlier
valid repairs remain: R25 restricts the selected source cover, not
ambient F triangles; the issue-26 five-C5/three-domino object is an OLD
R21 row and its zero-domino R25 inverse is a DIFFERENT row. The named
example was executed again. Detailed dispositions and execution
records are in the [ROUND41 audit](../audit/narayanan01/round41/README.md).

The analytic author notes are frozen separately from independent
verification. Finite scripts are not proofs of all parameters or tours.
The final audit records their actual scopes, hashes, commands, stdout,
stderr and exit codes, including any corrections.

**Lean, Lake and CI were not run.** Neither lean nor lake is on PATH.
No new compiled Lean declaration is claimed. Protected Lean, build and
workflow files, main, CRIM and Draft PR #5 remain unchanged. No issue
reply/closure, reset, force push or unrelated external contact occurs.

## 9. What is closed and the first remaining obligation

Closed here: ROUND40 §10's specific joint ALL-mixed/split R25 task on
its original global-port graph, with all its pure groups and the full
original-qualified R21 table. The r=6/7 interface extensions are also
closed for this same auxiliary source union on their respective graphs.

The proof depends on two explicit structural facts: the unique selected
support U=C7 and the large actual nonneighbor stock of a chosen nonport
root. It does not generalize automatically to arbitrary F.

For a nonport-style repair with at most four marked actual directions
and created circle R_*, the concrete capacity inequality proved here is
\[
\sum_{R\in E_t}\frac{z_R}{2(|R|-1)\Phi(E_t)}
\ \ge\ \sum_s\Delta_{st},
\qquad
\sum_s\Delta_{st}\le
\frac{h}{(|R_*|-1)\Phi(E_t)}.
\tag{41.21}
\]
If ordinary cross-clique edges remove the required root-word zeros,
or additional induced odd supports change the selector and increase
the number of marked inverse blocks, neither side is controlled by
the present proof. The first unclosed extension is to supply the
missing shared capacity in such actual columns, using their complete
normalization deficits, original-K exclusions, or real joint
withdrawal/relay. Failure of the sufficient zero-slot bound (41.21)
does not itself disprove the full network.

The unrestricted obligations remain the actual-row conservation and
actual-column conditions
\[
Y_t-X_t+h_t\le1-H_t,\qquad
\sum_tY_{st}=\sum_tX_{st},\qquad
0\le X_{st}\le f_{st},
\tag{41.22}
\]
with every source/column counted once and legal forward capacities,
or equivalently the full actual-target-set criterion (36.4)/(36.5).
No deficient real u=1 cut is produced.

Even on the proved carriers, the auxiliary union does not include
originally unqualified K<1 rows or every other negative source.
General F, k=3 shared layers, remaining m=3 situations outside the
stated graph theorem, unhandled nonempty residual paths and the
arbitrary-n symmetric 0/1 permanent/Hamilton inequality remain open.
