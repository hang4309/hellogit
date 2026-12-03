# Narayanan round 35: zero-surplus qualified rows and simultaneous replacements outside the collision pools

Date: 2026-12-04 (UTC+8). Research branch: narayanan-01-20261201.
Starting remote and local HEAD:
1c8d25b8d7532f6b45b98682cac70b80bb433514.

The target remains, for every \(n\ge1\) and simple undirected \(G\),
\[
\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G).
\]
\(H\) counts directed Hamilton vertex orderings, with reversal distinct and
no last-to-first requirement. Put \(F=\overline G\). **This round does not
prove that inequality in general, or claim to cover every negative source
even on the graph family below.**

## 1. Result and exact scope

For every integer \(B\ge4\), the graph \(F_B\) below has qualified ROUND21
rows with
\[
K_5(s)=W_I(s)=1,\qquad B_s=4w=\frac1{2B}>0.
\tag{35.1}
\]
Here \(B_s\) is the mass of genuine ROUND25 collision edges, not the block
count \(B\). Therefore the universal ROUND27 row-surplus condition is
**false on the original domain**. On every one of this family's
zero-domino groups, the ROUND32 deletion-only cut has left side \(2\)
and right side \(0\).

Nevertheless, two explicit replacements jointly cover **all qualified
ROUND21 I rows and all ROUND25 zero-domino sources in this fixed \(F_B\)**:

1. delete each affected old row's four collision edges and add \(w/M\)
   to each of its \(4M\) specified legal mixed-C4 edges;
2. alternatively, delete the same four edges and add \(2w\) to each of
   two specified legal mixed-C4 edges.

Both preserve each affected old row at exactly one. The first has exact
load \((1+1/M)/(4B)\) in every increased column. The second has load at
most \(3/(4B)\) in its increased columns; a separate proof that does not
use qualification exclusions gives the conservative bound
\(1-1/(4B)\). All unaffected I edges keep their baseline weights.
Every zero-domino source then receives a full row in the emptied pools.

These are two alternative certificates, not two replacement budgets to
add together. Their convex combinations are also certificates. They
establish a concrete need for increases on legal edges outside the
collision pools; they do not establish a universal replacement theorem.

## 2. The graph and every actual zero-domino source

Set
\[
M=2B-5,\qquad N=2M+1=4B-9.
\]
The disjoint supports are:

- \(U\), with \(F[U]=C_N\);
- four-element sets \(V_1,\ldots,V_B\), each inducing a \(K_4\);
- four sets \(S_1,\ldots,S_4\), each inducing a \(C_5\).

Put every edge between \(U\) and each \(V_i\) in \(F\). Put no edges
between distinct \(V_i\). Attach each \(S_h\) to the **same fixed vertex**
\(u_*\in U\) by one edge, using one fixed vertex of \(S_h\). These are all
the edges. In particular, there are no other edges from any satellite
\(S_h\) to the rest. The graph is connected and has \(8B+11\) vertices.
Order the vertices with \(U\) before all \(S_h\), so \(U\) is the
ROUND25 canonical selected support.

An actual directed Hamilton 4-cycle \(R_i\) on \(V_i\) is considered
modulo rotation, with reversal distinct. A \(K_4\) supplies
\((4-1)!=6\) such cycles, not just two directions of one edge set.

The zero-domino sources considered initially have:

- either direction of \(U\);
- any of the two directions of each \(S_h\);
- any of the six actual cycles \(R_i\) on each \(V_i\);
- no 2-cycles and an empty residual path.

In fact, these are **all** ROUND25 sources in \(F_B\). A bridge cannot
belong to a cycle, so a cycle meeting \(S_h\) stays in \(S_h\). In the
core, an induced cycle of length at least five that contains a \(V_i\)
vertex can contain at most two \(U\) vertices, since that vertex is
adjacent to every \(U\) vertex. With no \(U\) vertex it stays in one
clique. With one \(U\) vertex, the remaining path stays in one clique,
which precludes an induced cycle of length at least five. With two
\(U\) vertices, every clique vertex is adjacent to both, and hence must
have precisely those two cycle-neighbors; the cycle then has length
at most four. Thus the only induced odd supports of length at least
five are \(U,S_1,\ldots,S_4\).

ROUND25 requires an odd number at least five of these supports, so all
five must occur. Their removal leaves the disjoint \(K_4\)'s. With no
2-cycles or triangle cycles allowed in the source, each remaining
block is one actual 4-cycle.

Fix all \(R_i\) and all four directed \(S_h\). This determines one
zero-domino group \(g\), containing the two directions of \(U\).
There are \(6^B2^4\) actual groups. For \(v\in U\), let \(D_v\) be the
unique consecutive matching of the even path \(U-v\); it has \(M\)
pairs. The group's target \(t_{g,v}\) contains singleton \(v\), matching
\(D_v\), and the fixed directed \(R_i,S_h\).
Its zero-domino load is
\[
h_0=\frac2N.
\tag{35.2}
\]
The root, all matching endpoints and all retained directed cycles
recover \(g,v\); different groups have disjoint actual columns.

## 3. Original I weights and every original-pool inverse

Use the original ROUND21 qualification and weights:
\[
\Phi(E)=\sum_{R\in E}\frac{|R|}{2(|R|-1)},\quad
A_i=\Phi(E)+\frac{L_i+1}{2L_i},\quad
w_i=\frac1{4L_iA_i},
\]
\[
K_k(s)=\sum_i\frac{\max(0,m-r_i/L_i)}{A_i},\qquad
r_i=e_G(V(Q_i),V(\mathcal M_s)).
\tag{35.3}
\]
The baseline table includes precisely the qualified rows \(K_k\ge1\).
Actual row mass alone does not admit an unqualified inverse.
Every baseline I column has load at most one by ROUND21's sum over
**all actual retained even cycles**.

Fix \(t_{g,v}\). Choose one actual \(R_i\), and one of its four adjacent
two-vertex blocks \(p\). Write \(V_i\setminus p=\{a,b\}\).
The inverse source has:
\[
T=(v,a,b)\ \text{in either direction},\qquad
\mathcal M_s=D_v\cup\{p\},\qquad
E_s=\{R_j:j\ne i\},
\tag{35.4}
\]
and the four fixed directed \(S_h\).
Every inverse is legal because \(V_i\) is a clique and is F-complete
to \(U\). Its matching size is
\[
m=M+1=2B-4,
\]
not \(M\). The triangle-channel normalization and edge weight are
\[
A=\frac{2(B-1)}3+\frac23=\frac{2B}3,\qquad
w=\frac1{8B}.
\tag{35.5}
\]

For this fixed target, each \(R_i\) contributes four blocks times two
triangle directions: exactly eight distinct inverse identities.
Different choices of \(R_i\) give different old even skeletons;
different blocks give different old matching pairs. Both triangle
directions are distinct sources. The qualification check in §4
admits every one. There are no other I inverse types. Thus
\[
H_I(t_{g,v})=8B\,w=1,\qquad C_g=0,\qquad d_g=2.
\tag{35.6}
\]

The same old row is recovered from **four** possible actual \(R_i\)'s:
the four directed 4-cycles containing the edge \(p\) and its opposite
edge \(ab\). Of the six directed cycles on \(V_i\), the other two do
not contain \(p\) as an adjacent block. Equivalently, for fixed
\(i,v,E_s,S_h\), there are six choices of \(p\) and two directions of
\(T\), hence twelve old rows, with \(12\cdot4=6\cdot8\) incidences.
One shared old row is counted once throughout the replacement.

## 4. Exact whole-row count, including every channel

For a row (35.4), the triangle I operation has the following disjoint
outputs. Each legal cross-pairing produces two directions.

| Released root | Borrowed pair | Actual outputs |
|---|---|---:|
| \(v\) | any \(q\in D_v\) | \(4M\) |
| \(a\) or \(b\) | either endpoint pair of \(U-v\) | \(8\) |
| any of \(v,a,b\) | \(p\) | \(12\) |

The first count uses both cross-pairings, because \(a,b\) meet all
vertices of \(U\). In the second count, each root has exactly one
legal cross-pairing on each endpoint pair: \(v\) meets exactly one
endpoint of each of those two pairs. These two pairs are distinct
because \(N\ge7\). No interior pair works for root \(a\) or \(b\).
For the last count both cross-pairings work at every triangle root,
because all four vertices of \(V_i\) form a clique and \(v\) meets
the entire clique.

Each \(S_h\) has at most one F-edge to the matching support. An I
move on \(S_h\) requires two distinct reconnection edges, so none
exists. In (35.3), its missing cross-edge count is at least
\(10m-1\), which makes its contribution to \(K_5\) zero as well.

For the triangle, only the \(v\)-to-\(U-v\) cross pairs can be G-edges:
\[
r_T=2M-2,\qquad
K_T=\frac{M+1-(2M-2)/3}{2B/3}
     =\frac{M+5}{2B}=1.
\]
Consequently,
\[
\boxed{
D=4M+8+12=8B,\qquad K_5=1,\qquad W_I=Dw=1.
}
\tag{35.7}
\]
There is no additional odd-channel mass hidden behind this equality.
Different roots give different singletons, different borrowed pairs
give different remaining matchings, and the two legal cross-patterns
give different cycle edge sets. Thus these are distinct actual outputs,
not operation labels counted with multiplicity.

## 5. Exactly four genuine collisions; deletion alone is impossible

Root \(v\), borrowing \(p\), gives four directed outputs in the original
pools. The reconstructed zero-domino support is exactly \(U\), with
the required alternating matching and canonical selector.

No other output is a genuine ROUND25 collision:

- Root \(v\), borrowing \(q\in D_v\), leaves \(p\) in the matching.
  In the reconstructed root-plus-matching support, \(v\) meets both
  endpoints of \(p\) and at least one of its two \(U\)-neighbors.
  (Those neighbors lie in different pairs of \(D_v\).)
  Its induced degree is at least three.
- Root \(a\) or \(b\), borrowing any pair, meets all the remaining
  \(U\) matching vertices. There are at least \(2M-2\ge4\) of these,
  so its induced degree cannot be two.

This excludes collisions with **every** zero-domino group, not merely
the originally chosen tour. The unique root \(v\) and pair \(p\)
therefore recover the original pool from this row. In particular,
\[
B_s=4w=\frac1{2B},\qquad
h_0B_s=\frac1{BN}>0=W_I(s)-1.
\tag{35.8}
\]
ROUND27's exact row test fails for every such old row.
This refutes a proposed universal sufficiency condition, not the
valid conditional theorem in ROUND27 and not Narayanan's inequality.

In the ROUND32 network, every row entering a fixed group has
\(a_s=W_I(s)-1=0\). Rows with positive surplus have no edge into that
group. Hence its singleton cut is
\[
2=d_g\ \nleq\ \sum_s\min(a_s,B_{sg})=0.
\tag{35.9}
\]
The network correctly reports failure: it permits only decreases
from the original table. No alternative selection of reductions
can remove positive mass from a unit-mass row without a replacement.

## 6. First replacement: distribute the lost mass over all mixed edges

Let \(\mathcal P\) be the union of all original-pool columns for every
actual \(R_i,S_h\) assignment. Modify every distinct old row (35.4)
once:

1. set its four edges into \(\mathcal P\) to zero;
2. for root \(v\) borrowing \(q\in D_v\), increase each of the four
   legal directed outputs by \(w/M\);
3. leave its sixteen other outputs unchanged.

The increased targets have one actual mixed C4 \(C\) on
\(\{a,b\}\cup q\), the other \(B-1\) actual \(R_j\)'s, singleton \(v\),
and matching
\[
(D_v\setminus\{q\})\cup\{p\}.
\tag{35.10}
\]
They are outside every zero-domino pool by §5. Their edges already
exist in the original I relation.
The modified row mass is exactly
\[
(4M+20)w-4w+(4M)\frac wM=1.
\tag{35.11}
\]

### 6.1 Every inverse through an unchanged \(R_j\)

Fix any actual increased target, including its mixed tour and every
spectator direction. An inverse that consumes \(R_j\), \(j\ne i\),
has triangle \(T'=(v,c,d)\) on two vertices of \(V_j\), matching
(35.10) plus its borrowed pair in \(V_j\), and \(B-1\) retained C4's,
including the mixed one. Its normalization is still \(2B/3\).

Define
\[
d'=\bigl|N_F(v)\cap(U\setminus(\{v\}\cup q))\bigr|.
\]
This counts **F neighbors**, not missing G edges:
\(d'=1\) for an endpoint pair \(q\), and \(d'=2\) for an interior pair.
The exact G cross-edge count is
\[
r'=4+2(M-1)-d'.
\tag{35.12}
\]
The four are the cross pairs from \(c,d\in V_j\) to the two endpoints
of \(p\subset V_i\), since different clique blocks have no F-edges.
The remaining term is the number of \(v\)-to-remaining-\(U\) G-edges.
All other cross pairs in this triangle channel are F-edges.

Every satellite channel still contributes zero. Thus
\[
K_5(s')=\frac{M+1+d'}{2B}
\le\frac{M+3}{2B}=1-\frac1B<1.
\tag{35.13}
\]
All eight structural inverse slots of every such \(R_j\) are
unqualified. None contributes baseline weight. This exclusion uses
the original ROUND21 \(K\) gate, not its actual I degree.

### 6.2 Every inverse through the mixed C4

The mixed cycle has an edge \(ab\), the edge \(q=xy\), and two cross
edges. Exhaust its four adjacent blocks:

| Borrowed block | Structural legality | Qualification and baseline |
|---|---|---|
| \(q=\{x,y\}\) | Always legal | The original two directions of \(T=(v,a,b)\); \(K=1\), weight \(w\) each |
| \(\{a,b\}\) | Would require \(vx,vy\in F\) | Impossible: a pair of \(D_v\) contains at most one neighbor of \(v\) |
| either cross block | Requires its remaining \(U\) vertex to meet \(v\) | None for interior \(q\); exactly one block, with two old directions, for endpoint \(q\) |

For the latter endpoint case, write the remaining \(U\) vertex as
\(z\), a cycle-neighbor of \(v\). The reconstructed triangle has the
form \((v,z,a)\). Its exact G cross-edge count is
\[
r''=(2M-2)+(2M-2)=4M-4.
\]
The terms are the missing matching adjacencies of \(v\) and \(z\);
the \(V_i\) vertex contributes none. Therefore
\[
K_5(s'')=\frac{\max(0,7-M)}{2B}<1
\qquad(B\ge4).
\tag{35.14}
\]
The satellite terms are again zero. Hence an increased mixed column
has **exactly two qualified I ancestors**, precisely the two old
triangle directions whose edges are being increased. All unchanged
baseline contributions have now been counted.

It follows that its complete I load after replacement is
\[
\boxed{
H_{\mathrm{mixed}}'=2w\left(1+\frac1M\right)
=\frac{M+1}{4BM}<1.
}
\tag{35.15}
\]
The weaker bound \(8w(1+1/M)=(1+1/M)/B\) proposed earlier is valid
but unnecessary; retaining all eight slots would hide the sharper
qualification calculation.

### 6.3 All remaining columns and all groups

Every original-pool I ancestor is a modified row, so old I load in
\(\mathcal P\) becomes zero. Each of the two \(U\)-orientation rows
sends \(1/N\) to all \(N\) targets of its group, giving column load
\(2/N<1\) and source-row mass one.

An increased mixed column cannot be an unmodified output of a third
qualified I row: §§6.1–6.2 exhaust all its inverse slots. All other
columns retain their original I weights or have only decreases, so
their I load stays at most one.

The existing ROUND22 triangle-split layer requires \(E=\varnothing\);
its targets have no long even cycles. A formal triangle-split inverse
using \(v\) and \(p\) in (35.10) does exist, but has nonempty \(E\)
and is **not an admitted ROUND22 row**. It cannot be charged as
existing traffic. The present targets have \(B\) long even cycles.
The nonempty-path extensions have path length at least two, not a
singleton. Old one-odd S/C/P and modern A/P/B outputs have at most
two odd cycles; these targets retain four. Connectivity excludes
independent-component extension. No other previously admitted
traffic enters the changed columns.

All these proofs use actual cycle orders. An unchanged \(R_j\)'s
choice among six tours affects neither (35.12) nor its normalization,
and every possible mixed tour is exhausted in §6.2. Changing any
retained \(S_h\) direction preserves the identical inverse argument
and gives a different actual object. Thus the certificate holds
simultaneously for all \(6^B2^4\) groups, not one representative.
The row data identify \(v,i,p,E_s,S_h\) uniquely; the row's four-pool
loss is paid once, never once per group.

Every old qualified row has mass at least one, every new row has
mass one, and every actual column has mass at most one. Weighted
Hall therefore gives a common injection for the stated union.

## 7. Borrowed-block missing-edge caps, with cyclic indices

This local lemma is independent of the special graph. Fix one actual
I target with singleton \(v\), one actual even cycle
\(R=(r_0,\ldots,r_{q-1})\), \(q\ge4\), and all its other data.
Indices below are modulo \(q\). Write
\[
\epsilon_j=\mathbf1_{\{vr_j\in F\}},\qquad
b_j=\{r_j,r_{j+1}\},\qquad
a_j=\epsilon_{j-1}\epsilon_{j+2}.
\tag{35.16}
\]
The block \(b_j\) is structurally usable exactly when \(a_j=1\).
It supplies at most two old odd-cycle directions; each baseline
edge has the common weight
\[
w_R=\frac1{4(q-1)\Phi(E_t)}.
\tag{35.17}
\]
Qualification can remove these identities, never add any.

For a usable \(b_j\):

- if \(\epsilon_j=0\), then \(a_{j+1}=\epsilon_j\epsilon_{j+3}=0\);
  allow \(b_j\) to claim the unused block \(b_{j+1}\);
- if \(\epsilon_{j+1}=0\), then
  \(a_{j-1}=\epsilon_{j-2}\epsilon_{j+1}=0\);
  allow \(b_j\) to claim the unused block \(b_{j-1}\).

An unusable block \(b_k\) can be claimed only by \(b_{k-1}\) and
\(b_{k+1}\), so the number \(c_k\) of structural claimants is at most
two. If \(c_k>0\), give each claimant's **each old orientation** an
increment cap \(w_R/c_k\) from this block. Its at-most-two old
orientations use at most \(2w_R/c_k\), and all claimants together
use at most the missing block's \(2w_R\) baseline budget.

If both \(\epsilon_j=\epsilon_{j+1}=0\), the two claimed blocks are
distinct and each is exclusive:
\[
a_{j+2}=\epsilon_{j+1}\epsilon_{j+4}=0,\qquad
a_{j-2}=\epsilon_{j-3}\epsilon_j=0.
\]
Thus each old orientation at usable \(b_j\) may be increased by
\(2w_R\), drawing \(w_R\) from each of two different invalid blocks.
The two old orientations together draw \(4w_R\), not \(8w_R\).

This argument remains valid on C4 and C6 with indices modulo \(q\).
For C4 the two alternative potential claimants can coincide, but
are structurally unusable in the double-missing case; the two
claimed blocks remain distinct. No shortest-distance replacement
for actual cyclic order is made.

For each actual \(R\), baseline plus permitted increases is at most
\(2q\,w_R\). Summing over actual retained even cycles gives
\[
\sum_{R\in E_t}2|R|w_R=1.
\tag{35.18}
\]
The accounting retains every unchanged qualified baseline edge.
If additional non-I traffic can enter a column, it must also be
charged against the actual column residual; (35.18) alone does not
grant a second reservation. Claim counts and resources belong to
the **actual target**, not to the pool from which a row came.

The division by \(c_k\) is necessary. On a directed C6, take root
adjacency word \(110110\). The unusable block \(b_0\) has two
claimants, \(b_1,b_5\). Giving each claimant's two orientations a
full \(w_R\) would charge \(4w_R\) to a \(2w_R\) resource.
This is a concrete failure of the unshared-cap rule.

## 8. Second replacement: two outputs per row suffice across all pools

For every affected old row, choose deterministically an interior
pair \(q\in D_v\) containing neither neighbor of \(v\) in \(U\).
There are \(M-2\ge1\) such pairs. Use the least such pair in the
fixed vertex order. Choose one legal cross-pairing deterministically
and its two resulting directions.

Delete the four original-pool edges as before. Increase those two
chosen mixed edges by \(2w\) each; all other edges keep their original
weights. The row loses and gains exactly \(4w\).
In each chosen mixed tour, \(v\) meets its two \(V_i\) vertices and
neither endpoint of \(q\). Thus \(q\) is a usable inverse block with
both endpoints missing from \(N_F(v)\), and §7 grants precisely
the required \(2w\) increment per old orientation.

At each such actual mixed column, the only structurally usable block
of its mixed C4 is \(q\). Its two old orientations contribute
baseline \(2w\) and increases at most \(4w\), giving \(6w\).
Even if all eight inverse identities from every unchanged \(R_j\)
are conservatively retained, the complete column load is at most
\[
6w+8(B-1)w=(8B-2)w=1-\frac1{4B}<1.
\tag{35.19}
\]
With the already proved qualification exclusions, its exact load is
at most
\[
6w=\frac3{4B}<1.
\tag{35.20}
\]
This explicitly protects all baseline weights without needing to
discard an unchanged \(R_j\) channel in the conservative proof.

These replacement columns are outside the union of **all** cleared
pools by the induced-degree test in §5. Both old orientations and
every possible originating pool use the same actual-column cap.
The procedure therefore supplies a simultaneous cross-pool
replacement, not several incompatible single-pool allocations.
As in §6, fill each zero-domino row uniformly over its original
group. The unchanged-column and other-traffic arguments are the
same. This proves the second joint certificate.

## 9. What the local caps do not prove: the next global obligation

The cap lemma proves column safety, not the availability of enough
replacement mass for arbitrary source rows. A precise general
continuation is as follows.

Fix one current table, a union \(\mathcal C\) of columns to be
cleared, and the actual old rows being modified. Let
\[
L_s=\sum_{t\in\mathcal C}f(s,t),\qquad
\delta_s=\max\{0,L_s-(W_s-1)\}.
\tag{35.21}
\]
An edge into several described pools is still an edge into one
actual column and is deleted once. Let \(T_{\rm out}\) consist of
actual legal replacement targets outside \(\mathcal C\).
Let \(r_t\) be their **full current residual capacity**, including
all other admitted traffic. Assign explicit safe increment caps
\(c_{st}\), for example using §7 with each invalid block shared
once across all claimants.

The replacement network has row demands \(\delta_s\), edges
\(s\to t\) of capacity \(c_{st}\), and target capacities \(r_t\).
Its necessary and sufficient cut condition is
\[
\boxed{
\sum_{s\in Y}\delta_s
\le
\sum_{t\in T_{\rm out}}
\min\left\{r_t,\sum_{s\in Y}c_{st}\right\}
\quad\text{for every old-row subset }Y.
}
\tag{35.22}
\]
This follows by minimizing each target's side of the corresponding
cut. A saturating flow restores every old row; the new rows must
separately fit the capacities created in \(\mathcal C\).

In the K4 construction, §§6 and 8 give explicit simultaneous flows
and thus verify every required cut without enumerating subsets.
Outside this construction, it remains unproved that every needed
row has enough safe claims **outside the entire cleared union**,
or that all subsets satisfy (35.22). Double-missing endpoints need
not occur; available targets may lie in another pool being cleared;
several rows can share the same invalid-block resource.
Those are the first actual unresolved obligations. Checking a
separate replacement for each pool would not resolve them.

## 10. Earlier examples and source-domain terminology

The source-domain correction itself was ROUND34's result and is not
claimed again as this round's mathematical endpoint. The five-C5,
three-domino source in Issue #26 is a **ROUND21 old I row**.
It is not a ROUND25 source: it has three 2-cycles. Each cited
collision target reconstructs a **different** ROUND25 source, with
one recovered induced C5, four retained C5's, the newly created
even cycle retained in \(E\), and no 2-cycles.

The ROUND33 local triangle argument can be retained under the
additional assumption that no triangle \(x-a-b-x\) exists with
\(x\in Q_i\) and \(ab\in\mathcal M_s\). But under that assumption
every \(x\) meets at most one endpoint of every matching pair:
\(r_i\ge L_i m\), and hence \(K_k=0\).
Its claimed qualified-row closure is therefore vacuous under the
original \(K_k\ge1\) gate. It supplies no missing coverage here.

ROUND32's older **induced-C4**, rather than K4, family has also
been rechecked. With \(b\ge4,\ m=2b-2,\ N=2m-1\), its actual
triangle count and missing-edge count are
\[
D=4(m-1)+8+6=4m+10,\qquad
r=(2m-4)+2=2m-2.
\]
The last two G-edges are the C4's missing diagonals across the
borrowed pair. Thus \(K=1,\ W=1+1/(4b)\).
Exactly two outputs collide, with total mass
\(B_s=2/(8b)=W-1\). All tour groups are accounted for by two
directions per induced C4, and every group cut is
\[
\sum_s\min(W_s-1,B_s(X))=N|X|\ge2|X|.
\]
The explicit flow \((2/N)B_{sg}\) is valid. That older family
exceeds ROUND31's uniform truncation rule but already satisfies
ROUND27. It is restored as a proved example, not presented as
this round's new separation.

ROUND29's near-complete C5/C4 example and ROUND31's 45-C4 example
were also independently rechecked. In ROUND29, the special root
has eight qualified inverses with \(K=3/2\); each of the four other
roots has four qualified inverses with \(K=1\), and exact I load
\(1/2\). Their actual rows have \(W_I\ge3/2\), despite the smaller
qualification bound. In ROUND31, \(D=390,\ K=97/90,\ W_I=13/12\),
and the existing all-group scaling is valid.
Both examples remain within ROUND27's row-condition domain.
The general ROUND30-versus-ROUND27 source-domain comparison on
successful groups remains unresolved.

## 11. Evidence, preserved refs, and completion boundary

The analytic arguments above, including all cycle identities and
spectator directions, establish the unbounded source-family results.
The diagnostic programs under
[round-35 evidence](../audit/narayanan01/round35/README.md)
only check local identity bookkeeping and cyclic cap cases; they
do not prove the all-\(B\) statements by finite extrapolation.
No graph-order sweep for the main conjecture was performed.

The issue audit includes the full current bodies and appended
material of #20–#26, all comment collections, and a repository issue
collection check for new items. The source snapshot, independent
review records, exact program outputs and hashes are retained in
that audit directory. No issue comment or closure was made.

Lean/Lake/CI were **not run** in this round. The unchanged
Narayanan01.lean statement module is not a proof of the conjecture;
the #20 build/CI evidence gap remains explicitly open. No main,
CRIM or Draft PR #5 change is part of this round; there is no reset
or force-push.

Proved here: a genuine ROUND27-failing qualified-row family; the
failure of deletion-only cuts on that family; two explicit joint
replacements preserving the original qualification; the local
missing-block increment-cap lemma; and a simultaneous application
of that lemma across all the actual K4 tour groups.

Still open: general feasibility of (35.22), arbitrary unqualified
negative rows, k=3 shared short-cycle traffic, nonempty residual
paths outside prior conditional domains, and the original
arbitrary-\(n\) inequality.
