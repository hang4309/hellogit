# Narayanan ROUND44: three supports, live signatures and common capacity

Date: 2026-12-04 (UTC+8). Research branch: `narayanan-01-20261201`.
Actual initial remote/local HEAD: `9a88bb9d8c14d08493346e685a6ac658bc4db934`.

The fixed target is, for every n>=1 and simple undirected G,
\[
\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G),\qquad F=\overline G.
\]
H counts directed Hamilton vertex orderings, reversal separately, without
requiring a last-to-first edge. **The main conjecture remains OPEN.**
The first published checkpoint established §§1–4. This continuation adds
the exhaustive A/B/C construction and one common three-support flow in
§§5–7. Independent reviews cover the three-support construction and the stronger
finite-branch extension in §9; §§10–11 add genuine positive-withdrawal witnesses.

## 1. Independent issue review and minimal mathematical erratum

The actual branch head, HANDOFF, ROUND43 §§3–6 and 11, original
ROUND21/25 definitions and ROUND36 common residual network were read.
Issues [20](https://github.com/hang4309/open-math-research/issues/20)
through [27](https://github.com/hang4309/open-math-research/issues/27)
were read directly, including all body appendices and all comment pages.
All eight comment collections are empty. Issues 20–26 have unchanged
bodies relative to R43's publication snapshot; issue 27 is new.

### 1.1 ROUND40 after (40.14): A is not Phi(E_s)

For the actual J inverse, L=q-1, m=4 and six length-q even circles remain.
Consequently
\[
\Phi(E_s)=\frac{3q}{q-1},\qquad
A=\Phi(E_s)+\frac{L+1}{2L}=\frac{7q}{2(q-1)}.
\]
All satellite K terms are zero. The original qualification is therefore
\[
K\ge1\iff r_J\le4L-LA=\frac q2-4.
\tag{44.1}
\]
At q=28 this is 108-98=10. Substituting Phi(E_s) for A instead gives
24, so the former literal equality was false. The corrected threshold
still excludes r_J>=q-10 for q>=28, and agrees with
k_0(q)=(8q-16)/(7q) in (40.12). The numeric bounds and the proved
exclusion conclusion are unchanged. The mutable R40 manuscript is
corrected in place; old frozen evidence and SHA256SUMS are not rewritten.

### 1.2 Other reviewed issues and notation

- At the first checkpoint, issue 20 remained an execution gap: the existing
  default Lake target and workflow did not compile Narayanan01 on this branch.
  The new explicit targets and research-only workflow are recorded in §12.
- Issues 21–25: the existing control-character/escaping corrections,
  local R15 withdrawal, actual-three-edge-arc E-safe definition, C4
  normalization, conditional complete external-load hypotheses and R28
  scope comparison remain in force. No new mathematical change is needed.
- Issue 26: the local no-matching-triangle hypothesis is additional and
  forces every K term to zero; it does not close the original qualified
  domain. The actual five-C5/three-pair old row has
  K=W=73/3, B=1/3 and h_0 B=2/15 < W-1=70/3. It refutes W-K>=B,
  not its own R27 row condition. Its R25 inverse is a different row.
- Issue 27's glued scalars are present in the Git bytes. Mutable
  HANDOFF/STATUS/research text has been restored against the displayed
  equations and actual graph counts, with values unchanged. Frozen
  audit README and author/review snapshots retain their original bytes;
  the round44 notation record supplies the adjacent correction instead.

The exact generation step that lost equals signs/spaces cannot be
reconstructed from the retained evidence. The verified process defect
is that the earlier integrity gates did not test scalar/word gluing.
A dedicated precommit check has been added; no speculative root cause
is presented as established fact.

## 2. The three-support carrier and its actual residual graph

Let A=(0,1,2,3,4), with only its four path edges, and attach closures
\[
4-b_1-b_2-0,\qquad4-c_1-c_2-0,\qquad4-d_1-d_2-0.
\tag{44.2}
\]
There are eleven theta vertices. Join an ordinary clique O of any even
size q>=2 completely to the theta core. Add four disjoint induced C5
satellites, each attached by one bridge to 0, with no other satellite
cross edges. Thus F is connected and has q+31 vertices. Order theta
vertices before satellites for the original R25 selector.

The only induced long odd supports are the three C7s U_B,U_C,U_D and
the four satellites. Indeed an induced core cycle of length at least
four cannot contain an ordinary universal vertex. A theta cycle uses
two internally disjoint endpoint paths, of lengths 4,3,3,3; a short-path
pair gives an even C6, and a long/short pair gives one of the three C7s.
Bridges are in no cycle. Every R25 source therefore uses exactly one C7
and all four satellites, and the C7 is its original selected support.

For any selected support the residual core is O joined to TWO disjoint
branch edges. The endpoints of different branch edges are nonadjacent.
It is not R43's residual clique. Only actual even covers and actual
cyclic tours are admissible. All such covers and both directions must
be kept in any eventual common theorem; no cover enumeration is used.

Every old inverse of a pool has m=4, matching
\[
M=D^\sigma_v\cup\{p\},\qquad v\in Q,
\tag{44.3}
\]
where D is the unique consecutive matching of U_sigma-v and p is an
actual edge disjoint from U_sigma. Its other four odd circles are the
satellites. Their missing counts are at least 39>20, so their original
K terms vanish. Their actual I degrees also vanish independently:
a single bridge cannot supply two required cross edges. Thus, with
L=|Q| and the complete resulting even normalization Phi,
\[
K(s)=\frac{(4-r_Q/L)_+}{\Phi},\quad
W_s=\frac{D(s)}{4L\Phi},\quad f_{st}=\frac{\beta_{st}}{W_s}.
\tag{44.4}
\]
D(s) sums every root, matching pair, legal pattern and output direction.
No substitution of K for complete W is permitted.

## 3. Strict signature lemma: formal containment versus live pool edges

A **formal signature** (sigma,v) means v belongs to the actual Q and
D^sigma_v is contained in the actual matching M. It is **live** if a
legal actual I operation from this row reaches a pool of that support.
These two definitions are different on the three-support carrier.

### 3.1 At most two formal signatures, with an exact double list

A support has at most one root: all its other vertices already lie in
D and cannot lie on Q. For two supports, different roots would have to
be in their respective exclusive branches, since a root in the other
support would lie in the other D. In that case the union of the two D
endpoint sets has seven vertices. It cannot be a compatible union of
matching edges, whose endpoint count is even. The roots must therefore
agree at a vertex v of A.

For a shared root, each support's branch pair must be matched internally:
matching a branch endpoint to A conflicts with the other D on that A
vertex. The remaining path A-v has a matching exactly for v=0,2,4.
For distinct branches sigma,tau the full matching is consequently
\[
\begin{array}{c|c}
v&M\\\hline
0&\{12,34,\sigma_1\sigma_2,\tau_1\tau_2\}\\
2&\{01,34,\sigma_1\sigma_2,\tau_1\tau_2\}\\
4&\{01,23,\sigma_1\sigma_2,\tau_1\tau_2\}.
\end{array}
\tag{44.5}
\]
Here ij denotes the unordered edge {i,j}. Three signatures would require
two common-path pairs and all three branch pairs: five pairs, while
m=4. This proves the exact formal classification without graph sampling.

### 3.2 A formal double row has zero or eight pool edges

For the sigma pool the borrowed pair p is the tau branch pair, and
conversely. Q contains only v, ordinary vertices and possibly vertices
of the third branch. If a cyclic neighbor x of v is nonordinary, x is
on that third branch and misses both endpoints of both candidate p
pairs. Neither pattern at v can be legal for either support.

If both cyclic neighbors of v are ordinary, both see both endpoints
of either p; two patterns and two new directions give four pool outputs
per support. The eight outputs are distinct because the retained D
matchings differ. Thus every formal double row has exactly zero or
eight actual pool edges. A live double row necessarily has two ordinary
root neighbors. Its actual old direction is ONE row, not two copies.

### 3.3 A live weak-neighbor row must borrow an ordinary endpoint

A single formal signature with a nonordinary cyclic neighbor x must
have root v=0 or 4, and x is on another branch. If p had two theta
endpoints, the residual graph forces p to be an entire branch pair.
It cannot be x's own pair since x is on Q and p is in M. The different
branch pair has no F edge to x, so a pool operation would be impossible.
Thus a live weak-neighbor row has at least one ordinary endpoint in p.
There may be only one legal pattern, so a single live row has two or
four actual pool edges. The R43 four-edge count is not imported unchanged.

## 4. Strict completion of the named double-weak-neighbor row

Retain the actual row (43.28), for every odd L>=9:
\[
Q=(0,c_2,c_1,o_1,\ldots,o_{L-5},d_1,d_2),\qquad
M=\{12,34,b_1b_2,p_{\mathrm{OO}}\},\quad E_s=\varnothing.
\tag{44.6}
\]
There are q=L-3 ordinary vertices, the last two forming p. The five
theta vertices have missing counts 4,6,5,5,6, giving r_Q=26.
All ordinary Q vertices see every matching endpoint. The complete
operation count, including both output directions, is:

| Actual released roots | Number of roots | Legal outputs per root |
| --- | ---: | ---: |
| 0,c_2,c_1,d_1,d_2 | 5 | 4 |
| o_1,o_(L-5) | 2 | 6 |
| Interior ordinary vertices | L-7 | 16 |

At each theta root only p supplies a pattern, and both patterns are
legal. An end ordinary root has one weak cyclic neighbor seeing exactly
one D endpoint, giving two outputs there, and four from p. Interior
ordinary roots have ordinary neighbors, giving four outputs for each
of the four matching pairs. Satellite operations are zero. Hence
\[
D=5\cdot4+2\cdot6+(L-7)16=16L-80,
\]
\[
\Phi=\frac{L+1}{2L},\quad
K=\frac{8L-52}{L+1}\ge1,\quad
W=\frac{8L-40}{L+1},\quad W-K=\frac{12}{L+1}>0.
\tag{44.7}
\]
There is one live B signature and four actual pool outputs. A same-root
D borrow is blocked; neither weak root neighbor has an ordinary other
neighbor, so recipe B is unavailable. Recipe C releases c_1 and borrows
p: its old neighbors c_2 and o_1 both see both ordinary p endpoints.
Both patterns and both directions yield four distinct legal exits.
The resulting matching is D^B_0, and its root c_1 plus matching endpoints
misses the common vertex 0. It is no selected C7, so all exits are outside
every pool. The new even circle retains the ACTUAL edge 0-c_2, and its
released root c_1 misses 0. The same statements hold if d_1 is selected
instead; choose one canonically, not both as separate loss accounts.

If a normalized row loses total ell_s across its four actual pool
edges at rates at most h=2/7, restore ell_s/4 on these four exits.
Since all operated edges use the same Q channel and even length multiset,
\[
\ell_s/4\le h\beta_s/W_s.
\tag{44.8}
\]
This is a legal single-row restoration with full W. It is not by itself
a common-column theorem. At the named L=9 instance, the exact values
are r=26, D=64, K=2 and W=16/5; no positive overload is asserted here.

## 5. Exhaustive A/B/C legal exits, including two-edge mixed rows

Choose the least weak cyclic neighbor whenever there are two. This
choice is a function of the actual row and is invariant under reversal.
Keep both actual output directions. Let d_s be the number of actual
pool edges and a_s the number of designated outside exits of that row.
No copy is made for a second support description.

**A: both cyclic neighbors of the pool root v are ordinary.** A single
formal signature borrows the unique type-0 pair of D^sigma_v, namely
the pair containing neither selected-C7 neighbor of v. Both patterns
and directions are legal, giving a_s=d_s=4. A live double row borrows
both common-path pairs in (44.5), giving a_s=d_s=8. At root 2 these
common pairs are type 1; the type-0 branch pairs lead into pools.

For a single row an output in another pool would supply a second
formal signature, while its own pool requires retaining all of D.
For a double row both branch pairs remain in the new matching, which
therefore cannot equal any three-support D. All exits are outside
every pool. Every borrowed pair contains a nonneighbor of v, so the
created actual even circle has a root-word zero.

**B: the selected weak neighbor x has an ordinary other cyclic neighbor.**
Release x and borrow, in turn, the two D pairs containing v's two
selected-C7 neighbors. Each pair has exactly one endpoint adjacent to
v, while x's other old neighbor is ordinary. Thus each gives one pattern
and two directions, a_s=4>=d_s. The original p stays in the target
matching and has an ordinary endpoint by §3.3, excluding every pool.
Both borrowed endpoints are nonneighbors of the new root x. This
argument includes old triangles and their actual C4 outputs.

**C: the selected weak neighbor x continues to its branch partner y.**
The ACTUAL chain is v-x-y. Release y and borrow the original p. The
other old neighbor u of y is ordinary: its opposite common endpoint
lies in D and its only remaining theta neighbor is x. Because y is
on Q, x sees precisely the ordinary endpoints of p.

If p is ordinary-ordinary, the pool and repair each have two patterns
and two directions, so a_s=d_s=4. If p has one ordinary and one theta
endpoint, x sees only the ordinary endpoint. A live pool operation must
then have one pattern; its other root neighbor sees the theta endpoint.
The repair has one pattern too because u is ordinary. Thus a_s=d_s=2.
It would be false to assign four C exits to every such row.

The new matching is D^sigma_v. The new root y plus its endpoints misses
v, a common vertex belonging to every selected C7, so every exit is
outside every pool. The created circle retains the ACTUAL edge v-x;
y misses v, giving a root-word zero. Since y and v are nonadjacent,
this case has old L>=5. For mixed p, the two-pattern count is reduced
on BOTH the pool and repair sides, with no loss of the per-edge bound.

These cases exhaust every live old row. Double rows are A. In a single
row any nonordinary root neighbor is a weak branch vertex x; its other
old neighbor can only be ordinary or its own partner. The different
branches have no cross edges, and every other common vertex lies in M.
Therefore
\[
a_s\ge d_s,\qquad
(d_s,a_s)\in\{(4,4),(8,8),(2,4),(2,2)\}.
\tag{44.9}
\]
All chosen edges operate the same actual Q channel and preserve the
resulting even length multiset. Hence beta_s is identical on every
pool edge and designated repair edge of this row.

## 6. All support origins at ONE actual target: six/eight directions

Fix one actual repair target t: its root z, matching N of three pairs,
all actual directed even circles and the four retained satellite
circles. Fix an actual even circle R. An inverse adjacent block in R
reconstructs at most TWO actual old directions. Different support
labels describing the same old direction do not multiply this count.

For **A**, the old pool root is z. Each support sigma containing z
must have the uniquely determined borrowed pair
\[
D^\sigma_z\setminus N=\{b\}.
\tag{44.10}
\]
The difference cannot be empty because this is an outside target.
There are at most three possible supports for z on the common path,
and one for z on a branch. A therefore gives at most six or two
selected actual directions respectively, across all origins.

For **B**, z is a branch vertex, and the old root v is its unique
adjacent common endpoint. Either of the two other supports can be the
old selected support; each has its one missing D pair as in (44.10).
Thus B contributes at most four selected directions.

For **C**, z=y is a branch leaf, its partner x is fixed, and v is the
common endpoint adjacent to x. The equality N=D^sigma_v identifies at
most one support because these D matchings contain different branch
pairs. Moreover the actual edge v-x must be retained in R. The borrowed
block consists of the next TWO vertices after x AWAY from v in the
actual cycle order. This single block is forced whether p is mixed or
ordinary-ordinary. It contributes at most two actual old directions.

It follows, without assuming the three recipe classes disjoint, that
\[
\#\{\text{selected increased directions through actual }R\}
\le
\begin{cases}
6,&z\in A,\\
8,&z\text{ on a branch}.
\end{cases}
\tag{44.11}
\]
This counts all support origins and recipes together. It does not bound
all qualified ancestors by six/eight: every other actual qualified
inverse stays in the complete normalized baseline H_t. In particular,
other formal ordinary blocks are neither chosen C increments nor
permission to erase their occupied baseline weights.

## 7. One complete ledger and a feasible common flow

For actual R=(a_j), put epsilon_j=1 iff the current root z is adjacent
to a_j in F. The exact usable block count and raw slot weight are
\[
b_R=\sum_j\epsilon_{j-1}\epsilon_{j+2},\qquad
w_R=\frac1{4(|R|-1)\Phi(E_t)}.
\tag{44.12}
\]
Each usable block has two old-direction slots. A zero at j invalidates
starts j+1 and j-2; they are distinct modulo every even |R|>=4, including
C4. Every circle actually receiving an increment has such a zero by
§5, and therefore has at least FOUR absent direction slots in that
SAME circle.

Let Q_R be the complete set of structurally usable, original-K-qualified
actual direction slots at t. The original R21 inverse identity gives
\[
\begin{aligned}
1-H_t&=S_0(t)+S_K(t)+S_W(t),\\
S_0(t)&=\sum_R2(|R|-b_R)w_R,\\
S_K(t)&=\sum_R(2b_R-|Q_R|)w_R,\\
S_W(t)&=\sum_R\sum_{\alpha\in Q_R}w_R(1-1/W_{s_\alpha}).
\end{aligned}
\tag{44.13}
\]
All three terms are nonnegative. Every W is the COMPLETE row weight,
with all roots/pairs/patterns/directions/channels, and every unchanged
qualified ancestor is included. If A(t) is the set of actual circles
receiving a positive increment, this yields
\[
1-H_t\ge\sum_{R\in A(t)}4w_R.
\tag{44.14}
\]

At every actual pool insert h=2/7, split as 1/7 from each of its two
actual R25 directions. Withdraw only its actual overload:
\[
\delta_t=(H_t+h-1)_+,\qquad
\lambda_t=\begin{cases}\delta_t/H_t,&H_t>0,\\0,&H_t=0.\end{cases}
\tag{44.15}
\]
Since the complete old table has H_t<=1, one has 0<=lambda_t<=h.
For each distinct actual old direction combine ALL pool losses once:
\[
\ell_s=\sum_{t\text{ pool}}\lambda_t f_{st}
\le d_sh\,\frac{\beta_s}{W_s}.
\tag{44.16}
\]
Restore ell_s/a_s on each of its a_s distinct designated exits. By
(44.9), original W_s>=K(s)>=1 and equality of the channel weights,
\[
\Delta_{st}\le h\frac{\beta_s}{W_s}\le h w_R.
\tag{44.17}
\]
The actual old row loses and gains exactly ell_s. No second W_s-1
allowance is spent after normalization.

Combining (44.11) with the ONE ledger of each actual target gives
\[
\Delta_t\le\sum_{R\in A(t)}8h w_R
=\sum_{R\in A(t)}\frac{16}{7}w_R,
\]
\[
\boxed{1-H_t-\Delta_t
\ge\sum_{R\in A(t)}\frac{12}{7}w_R\ge0.}
\tag{44.18}
\]
Common-path roots have the sharper margin 16/7 per active w_R. Pool
loads are H_t-delta_t+h<=1, all old row sums remain one, and every new
actual direction has seven outputs of weight 1/7. Every forward edge
is legal. Nonnegative rows summing to one also respect the R36 u=1
edge ceilings.

**Three-support auxiliary-union theorem.** For every even q>=2 on the
graph of §2, ALL original-K-qualified R21 rows and ALL R25 rows admit
one simultaneous legal unit-row, at-most-unit-column table. All three
supports, ALL actual residual even covers, actual tours and directions
are included. This explicitly realizes the R36 residual network and
hence all its common cuts for this source union.

Distinct pools are recovered from root plus ALL matching endpoints
and retained directed data, so actual group pools are disjoint. Shared
old rows and outside columns are not privatized. R21 rows have positive
matching size and R25 rows have zero; previously admitted R25 directions
are replaced by this single table and are counted once. Other original
qualified R21 rows keep their full normalized weights unchanged.
The union is still incomplete for the permanent inequality, even on
these carriers. No main-conjecture solution is claimed.

## 8. The proposed shift injection: a separate exact slot lemma

Fix ONE actual directed R of length n>=4 and its current root word.
Let B be any set of selected adjacent blocks whose TWO endpoints are
nonneighbors of the root. Index each actual block by its starting
position j in the fixed direction of R. Define
\[
\iota(j)=j+1\pmod n.
\tag{44.19}
\]
The left outside endpoint of the block beginning at iota(j) is j,
which is a zero. Thus iota(j) is unusable under the original condition
in (44.12). Translation is injective, so different selected blocks
are assigned different unavailable blocks. Each unavailable block
has two absent old-direction slots. Consequently
\[
2|B|\le 2(n-b_R).
\tag{44.20}
\]
If each selected block has at most two actual increased directions,
each capped by h w_R, its entire increase is at most 2h|B|w_R and
is paid by these distinct missing slots. A slot shared with any other
recipe must still be charged only once; (44.20) alone is not a proof
for arbitrary overlapping supports. The three-support theorem already
follows from the safe six/eight bound and does not need that extension.

The Lean module compiled in this round uses precisely the cyclic
word epsilon:(ZMod n)->Bool, usable condition epsilon(j-1) and epsilon(j+2),
and two directions Fin 2. It formalizes this slot lemma and the four-slot
consequence of one zero. It does not replace graph legality, signature
classification or the full flow theorem by assumed numerical bounds.

## 9. Arbitrarily many short branches: one shared zero-block assignment

The three-support theorem has a further structural extension. Replace the
three short branches by any finite number b>=3 of disjoint branches
4-u_i-v_i-0, with only their own three edges and the common path
0-1-2-3-4. Retain the ordinary complete join and four single-bridge C5s.
For even q>=2 the graph has q+25+2b vertices. An R25 source still uses
exactly one U_i=A union {u_i,v_i}, all four satellites and an actual
residual even cover. If no such cover exists the new source set is empty;
nonempty covers exist, for example, when q>=b-1, by placing an ordinary
vertex between consecutive residual branch pairs in one even tour.

The structural classification and repair arguments of §§2–3 and §5 extend: each pool inverse has m=4;
formal signatures are at most two, live double rows have ordinary
root neighbors, live weak rows have an ordinary endpoint in p, and
A/B/C give a_s>=d_s with the same per-edge cap h w_R, h=2/7.
The number of formal candidate supports at a column is no longer bounded
by three, so (44.11) alone is not the argument for this extension.

Write P_i={u_i,v_i} and abbreviate the two common-path pairs by
C_0={12,34}, C_2={01,34}, C_4={01,23}. Fix an actual target root z and
matching N. The following classification is by actual matching edges,
not originating support labels.

| Target root / recipe | Forced retained matching information | Selected inverse blocks |
| --- | --- | --- |
| z=0, A | Each output retains exactly the other member of {12,34} | The unique missing member of {12,34} |
| z=4, A | Reflected previous case, with {01,23} | The unique missing member of {01,23} |
| z=1, A | N contains 23 and 0v_i | Unique support i, unique block 4u_i |
| z=3, A | N contains 12 and 4u_i | Unique support i, unique block 0v_i |
| z=2, A single | N={01,34,p}, with p having an ordinary endpoint | Possibly many P_i, all with two zero endpoints |
| z=2, A double | N={01,P_i,P_j} or {34,P_i,P_j} | Unique missing common-path pair |
| z=u_i, A | N contains 0v_i and 34 | Unique block 12 |
| z=u_i, B | N contains 01 | Any selected block is 23 or P_j (j!=i), all with two zero endpoints |
| z=u_i, C | N={12,34,P_j}, j!=i | Unique support j and the unique actual chain-restoring block |

The z=v_i branch-root statements follow by reflecting
0<->4, 1<->3 and u_i<->v_i. Every theta root is listed.

Here are the uniqueness and exclusion arguments behind the table.
At z=0, every A borrow is 12 or 34 and the other pair remains in N;
N cannot support both missing choices. The reflected proof applies at 4.
At z=1, a matching cannot contain two distinct edges 0v_i, so the
retained edge fixes i; likewise 4u_i at z=3. For a single-signature A
row at z=2, a wholly theta p would be another whole branch pair and
would create a second live signature, contradiction. Hence p has an
ordinary endpoint. Its N has both common pairs, whereas a double A
output retains only one, proving these two z=2 classes disjoint.

At z=u_i, A retains 0v_i, which conflicts at vertex 0 with B's edge
01. A's matching contains v_i, whereas C's matching for j!=i does not.
B's edge 01 conflicts at vertex 1 with C's edge 12. Thus the A/B/C
classes are pairwise disjoint at this one target; their capacities
are not summed as separate accounts. The B borrowed pairs are exactly
the two D^j_4 pairs containing 4's U_j-neighbors, namely 23 and P_j.
Both endpoints of either pair are nonneighbors of u_i. C remains unique
because N fixes j and the actual retained 0-v_i edge fixes the two
vertices immediately after v_i away from 0. Arbitrarily many unrelated
formal inverses remain in the baseline and are not selected by C.

Consequently every actual target has one of two descriptions:

1. ALL selected inverse blocks have two zero endpoints; or
2. there is at most ONE selected inverse block in the entire target,
   with at most two actual old directions, and its actual even circle
   has a zero.

For the first description apply the injection (44.19) separately in
EACH actual directed circle. Different selected block starts receive
different unavailable starts. Each selected block accounts for at most
two increased directions, even if the recovered actual row has two
support descriptions. Thus
\[
\Delta_t\le h S_0(t).
\tag{44.21}
\]
For the second description, the single block's two increments total at
most 2h w_R, while its circle has at least four missing slots. Therefore
Delta_t<=h S_0(t)/2, which implies (44.21) as well. These descriptions
cannot compete at one target by the matching exclusions just proved.

The complete, unchanged original ledger therefore gives the stronger
common bound
\[
\boxed{1-H_t-\Delta_t
\ge(1-h)S_0(t)+S_K(t)+S_W(t)
=\frac57S_0(t)+S_K(t)+S_W(t)\ge0.}
\tag{44.22}
\]
This is the SAME withdrawal and one-account-per-row restoration as in
§7, using actual legal exits and the full original W. No normalization
surplus is respent and no nonselected occupied inverse is removed.

**Uniform short-branch auxiliary-union theorem.** For every finite
b>=3 and every even q>=2 on this graph, all original-K-qualified R21
rows and all R25 rows admit one simultaneous legal unit-row,
at-most-unit-column table, over every actual cover/tour/direction.
The theorem is nonvacuous for arbitrarily large b and q. The three-
support result is its b=3 case; adding a fourth branch of exactly this
same form is not a remaining obstruction.

This remains a theorem only for the specified auxiliary source union
and the specified induced-support geometry. Extra edges between
different branches, more general support intersections, unqualified
old rows and other negative source layers are not covered by this proof.

## 10. Genuine three-support competition with zero old row surplus

For every even N>=56 put q=7N-4. For each selected C7, use six
all-ordinary C_Ns and one actual C_N containing the other four branch
vertices and N-4 ordinary vertices. Include every legal actual tour
on these stated supports. The full normalization is
\[
\Phi=\frac{7N}{2(N-1)},\qquad w_R=\frac1{14N}.
\tag{44.23}
\]
At every pool root, an inverse using an ordinary channel has r=4,
complete D=16(N-2) and K=W=(8N-16)/(7N)>=1. All 2N direction slots
are actual and qualified, giving N/[8(N-2)] from each such channel.
Therefore, for every group in this family and all its seven roots,
\[
H_t\ge\frac{3N}{4(N-2)}>\frac34,\qquad
\sum_{v\in U_i}(1-H_{t_{g,v}})
\le\frac{7(N-8)}{4(N-2)}<\frac74<2.
\tag{44.24}
\]
These are actual normalized old loads. The complete group's direct
residual is insufficient, and every actual pool withdrawal has
lambda_t>1/21 under (44.15).

Fix a repair target with root 2, matching N_t={01,34,p_OO}, six ordinary
C_Ns, and one actual C_N containing ALL THREE branch pairs as adjacent
blocks. Separate consecutive branch blocks by at least three ordinary
vertices in each cyclic gap. Inversely borrowing each branch pair gives
two actual old directions with a unique signature for that branch.
These are SIX genuinely different rows. All use recipe A to reach this
SAME actual target.

Each marked old Q has root 2, four other-branch vertices and N-6 ordinary
vertices; its length is L=N-1. Its matching has 01,34,the borrowed branch
pair and p_OO. Root 2 misses four matching endpoints; each of the other
four theta vertices misses five. Thus r=24. No pair of nonordinary
vertices is separated by exactly one old cyclic vertex. For every
root at least one cyclic neighbor is ordinary, so expansion of the
two pattern indicators has no double-missing correction. The exact
operation count is
\[
D=4\sum_{u\in Q}\deg_M(u)-4mL
=4(8L-r)-16L=16L-4r=16N-112.
\tag{44.25}
\]
The subtraction 4mL is essential; a draft line omitting it was corrected
before this integrated statement. The executed scripts count the original
patterns directly and never use that incorrect intermediate identity.
All four satellite channels have degree zero. Consequently
\[
K=W=\frac{8N-56}{7N}\ge1.
\tag{44.26}
\]
At N=56 these SIX actual rows satisfy K=W=1. There is no old row surplus
W-1 to spend. Their four pool outputs per row nevertheless all have
positive withdrawal by (44.24), and each one's combined loss is restored
on its four designated exits.

The only selected inverse blocks at this target are the three branch
pairs, hence exactly six actual directions increase. Their true total
satisfies
\[
\frac{6}{21(16N-112)}<\Delta_t\le\frac6{49N}.
\tag{44.27}
\]
The root word has six zeros in three separated adjacent pairs. Each
pair invalidates four starts, and the gap condition makes these twelve
invalid starts distinct. Thus
\[
S_0(t)=24w_R=\frac{12}{7N}>\Delta_t.
\tag{44.28}
\]
All unchanged qualified ancestors remain. On this paired tour, the
actual usable created-channel blocks are whole branch pairs (r=24)
and suitable ordinary-ordinary blocks (r=20). A branch/ordinary mixed
block is unusable because its outside endpoint is the branch partner,
which root 2 misses. Retained ordinary channels have r=2. All these
actual inverses pass original K for N>=56, so S_K=0 and all seven
channel baselines are positive. Their full W values can differ even
at the same K; (44.26) is not assigned to every other ancestor.

### Named N=56 execution and independent reconstruction

The actual graph has q=388 and n=419. The author execution and a fresh
independent implementation used different legal ordinary gap choices,
17/17/16 and 16/17/17, respectively. Both counted every inverse channel,
both actual directions and each ancestor's complete original K and W.
They independently obtained
\[
\begin{aligned}
H_t&=25213059/28627760,\\
S_0&=3/98,\qquad S_K=0,\qquad
S_W=2538341/28627760,\\
\Delta_t&=25743/16299752,\\
H_t+\Delta_t&=150037745367/170052984080<1.
\end{aligned}
\tag{44.29}
\]
Qualified actual direction counts are 88+6*112. The twelve distinct
withdrawal columns each have H=41581/46200 and lambda=8581/41581.
Every marked row has r=24,D=784,K=W=1. For example, the independent
ledger includes twelve other repair directions with K=50/49 but
W=201/196, and eight directions per pool with K=1 but W=99/98.
These weights are kept individually in H; this is not a six-row-only
capacity calculation. The finite executions support the symbolic
all-N proof and do not replace it.

## 11. Double weak neighbors with actual positive withdrawal

The specific (43.28) shape also has an unbounded positive-withdrawal
extension. For any even N>=60 take q=7N-4, retain six all-ordinary C_Ns,
and use
\[
Q=(0,c_2,c_1,o_1,\ldots,o_{N-6},d_1,d_2),\qquad
M=D^B_0\cup\{p_{\mathrm{OO}}\}.
\tag{44.30}
\]
There are exactly enough ordinary vertices for this full cover. The
same literal root counts as in §4 give
\[
r=26,\quad D=16N-96,\quad
K=\frac{8N-60}{7N}\ge1,\quad
W=\frac{8N-48}{7N}.
\tag{44.31}
\]
Every related pool group has the six ordinary-channel contributions
from (44.24). Hence all four actual pool edges of each direction have
lambda>1/21, and each group's complete direct residual is below two.
C releases c_1, borrows p_OO and has four actual outside exits.

At one such repair the actual created circle can be written
\[
R=(0,c_2,p_1,p_2,o_1,\ldots,o_{N-6},d_1,d_2).
\tag{44.32}
\]
Its target matching is D^B_0 and root c_1. The only selected incoming
rows are the two directions of (44.30). C has its unique actual block
p. A's only formal candidate block 0c_2 is unusable: its outside
endpoint d_2 is a nonneighbor of c_1. B requires common pairs 01 and
23 from an old root 4, while this N contains neither; borrowing one
pair cannot repair both omissions. Thus no formal extra origin is
silently counted or discarded.

The root c_1 misses exactly d_1,d_2,0 on R, three cyclically consecutive
positions, and sees every vertex on the six retained ordinary circles.
Exactly six block starts are unavailable. Therefore
\[
\frac{2}{21(16N-96)}<\Delta_t\le\frac2{49N},\qquad
S_0(t)=\frac6{7N},\qquad S_0(t)-\Delta_t\ge\frac{40}{49N}>0.
\tag{44.33}
\]
The created channel has positive old baseline from the marked qualified
row, and every retained ordinary channel has actual qualified traffic.
Other ancestors' qualification and full W remain in the common ledger;
no assertion that every created-channel inverse qualifies is needed.
This is a real positive-withdrawal double-weak family, not merely an
exit in a low-load local control. It is proved symbolically; no separate
graph-order sweep is used or claimed.

## 12. Formalization, evidence and the next actual structural boundary

The first independently reviewed checkpoint was published/read back at
`f485e86035c3e9961f969cdbc63fd956cfc29755`. The three-support proof and
the arbitrary-number-of-short-branches extension have separate independent
analytic reviews. The strict results concern their stated auxiliary union,
not all negative source rows and not the main conjecture.

`Narayanan44RootWord.lean` formalizes twelve cyclic-word/slot lemmas:
the exact usable indicator sum, exact absent-direction count 2(n-b_R),
the j->j+1 injection and two-direction count, and the two distinct
unavailable starts/four directions from one zero for n>=4. These are
the actual definitions used in §§7–9. The graph/support/selector/recipe
classification and the full common-flow theorem are not formalized by
this module. No assumed numerical inequality is substituted for them.

Lean 4.36.0 was installed from its official release; pinned mathlib and
all dependency revisions are unchanged. Actual `lake build Narayanan01
Narayanan44RootWord` returned zero. The original Narayanan01 source hash
remains 7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9.
Both axiom audits returned zero; all eleven original declarations and
twelve new slot declarations use only propext, Classical.choice and
Quot.sound. The original exact conjecture remains a definition, not an
asserted theorem. A new workflow targets ONLY this research branch and
these two Lake targets; CI status is recorded separately when observed.

Existing frozen audit bytes and old SHA256SUMS remain unchanged. The
notation checker scans mutable research/HANDOFF and audit README files;
exact-line exceptions identify genuine indexed vertex names and give
corrected readings for frozen glue defects, with original file hashes.
It fails on new/unreviewed occurrences or altered frozen bytes. The
specific generation step that lost symbols is unknown; the missing
validation coverage was repaired. A first-checkpoint formatting edit
briefly misread historical vertex names $q_0/q_1$ as scalars; this was
caught in integration and restored, with exact identifier exceptions.

### First remaining concrete geometry: one cross-branch edge

Adding another disjoint short branch is covered by §9. Instead add the
single F edge b_1-c_2 (numeric edge 5-8) to the three-branch graph.
This creates the new induced support
\[
U_*=(0,1,2,3,4,5,8).
\]
With q=8 and ordinary vertices 11,...,18, take the actual old row
\[
Q=(6,11,8,12,13),\quad
M=\{01,23,45,(14,15)\},\quad
E=\{(7,16,9,10,17,18)\},
\tag{44.34}
\]
and the same four satellites. This is a full cover of the actual
39-vertex graph. Root 6 for U_B and root 8 for U_* share
D={01,23,45}; each root has two ordinary cyclic neighbors and FOUR
legal pool outputs. Thus two live signatures now have DIFFERENT roots.
The original same-root proof fails because the two D endpoint sets
coincide on six vertices, rather than having a seven-vertex union.

The exact data are
\[
r=8,\quad A=6/5,\quad
D=16+4+16+8+8=52,\quad K=2,\quad W=13/6.
\tag{44.35}
\]
Both weak vertices see matching endpoints 0 and 5 and the ordinary p
endpoints, yielding the stated missing count and literal per-root degree.
This is a genuine originally qualified row with eight actual pool edges
at two roots. It does NOT demonstrate positive overload, absent exits,
a deficient cut or failure of any full legal flow.

FIRST OPEN beyond this round: classify such different-root overlapping
signatures and their actual A/B/C or alternative exits, and pay their
selected inverse blocks in ONE shared column ledger with complete K and
W. General F, original-K<1 sources, k=3 mixed target layers, other negative
sources and unhandled nonempty residual paths remain unresolved.
