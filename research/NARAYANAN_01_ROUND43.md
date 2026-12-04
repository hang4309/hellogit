# Narayanan ROUND43: one flow across both selected theta supports

Date: 2026-12-04 (UTC+8). Research branch: narayanan-01-20261201.
Actual remote/local starting HEAD:
fa73944d2d500d151fa66d23f19114366a836f60.

The sole target remains, for every n>=1 and simple undirected G,
\[
\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G),\qquad F=\overline G.
\]
H counts directed Hamilton vertex orderings, reversal separately, with
no last-to-first requirement. **The main conjecture remains OPEN.**

This round closes the specific double-C7 theta obligation left in
ROUND42 §10. It proves ONE simultaneous actual table for ALL original-
qualified R21 rows and ALL R25 rows on the stated graph, including both
selected supports and all residual even covers/tours/directions.

The key changes are an exact four/eight-pool-edge signature theorem,
three exhaustive actual-cycle repair recipes, and a shared per-channel
bound on the directions that those recipes INCREASE. All unchanged
qualified inverses remain in the baseline. An unbounded family has
whole-group direct residual<2 for both supports. Two named columns
distinguish one dual-signature row from genuinely different single-
support rows sharing a repair column. No unrestricted Hall failure
or main-conjecture counterexample is claimed.

## 1. Actual graph, all induced supports and the original selector

Use theta vertices
\[
A=(a_0,a_1,a_2,a_3,a_4)=(0,1,2,3,4),\quad
B=\{b_1,b_2\}=\{5,6\},\quad C=\{c_1,c_2\}=\{7,8\}.
\]
The only theta edges are the common path A and the two closures
a4-b1-b2-a0 and a4-c1-c2-a0. Thus
\[
U_B=(0,1,2,3,4,5,6),\qquad U_C=(0,1,2,3,4,7,8).
\tag{43.1}
\]
The third theta circle is (0,6,5,4,7,8), an induced even C6.

Completely join T=A union B union C to an ordinary clique O of even
size q>=2. Attach four vertex-disjoint induced C5 satellites, each by
exactly one bridge from a0 to one satellite vertex, with no other
satellite cross edges. Then F is connected and n=q+29. Put theta
vertices before all satellite vertices in the fixed vertex order.

No induced core circle of length at least four can contain an ordinary
vertex, because that vertex is adjacent to every other core vertex.
A theta cycle uses two of its three internally disjoint endpoint paths,
of lengths4,3,3. Bridges belong to no cycle. Therefore the complete list
of induced odd supports of length at least five is U_B,U_C and the four
satellites. The two C7 supports overlap, so an R25 source uses exactly
one of them and all four satellites. Its ORIGINAL lexicographic selector
is that C7. Ambient F triangles are allowed.

For either support, the leftover core is O plus the other branch pair,
an actual K_(q+2). Every even cover of that clique by circles of length
at least four, every directed tour, all satellite directions and both
selected-C7 directions are included. Both support families are nonempty
for every even q>=2. No residual Hamilton-cover restriction is imposed.

A group fixes the retained directed data, leaving the two selected-C7
directions distinct. Its seven pool columns have root v and matching
D^sigma_v, the consecutive matching of U_sigma-v. A target reconstructs
its support from its singleton plus ALL matching endpoints. Thus distinct
groups, including groups from different supports, have disjoint actual
pool columns. This does not privatize their old rows or repair columns.

## 2. Complete original K, W and satellite properties

Keep the original R21 qualification, with a separate positive part
for every old odd channel:
\[
K(s)=\sum_i\frac{(L_i m-r_i)_+}{L_iA_i}\ge1,\quad
A_i=\Phi(E_s)+\frac{L_i+1}{2L_i},\quad
r_i=e_G(Q_i,V(M)).
\tag{43.2}
\]
These r_i count missing F edges. Define
\[
\beta_{st}=\frac1{4L_iA_i},\qquad
W_s=\sum_{\text{all actual }t}\beta_{st},\qquad
f_{st}=\frac{\beta_{st}}{W_s}.
\tag{43.3}
\]
Every root, pair, legal pattern, output direction and old odd channel
is included in W_s. Normalize each distinct actual old row once.

Every old inverse of a pool has m=4 and
\[
M=D^\sigma_v\cup\{p\},\qquad
Q=v+(R\setminus p),
\tag{43.4}
\]
where p is an actual adjacent block of a residual even circle R.
Its other four odd circles are the satellites. Each satellite has at
most one F edge to the eight matching vertices, even if a0 is in M.
Thus its missing count is at least 39>20, so its original K term is zero.
Its actual I degree is also zero: an I connection needs two different
old-circle endpoints to meet the borrowed pair, and the single bridge
cannot supply both edges. Zero degree is proved separately from zero K.

Accordingly, for a pool-incident row, with L=|Q| and full target Phi,
\[
K(s)=\frac{(4-r_Q/L)_+}{\Phi},\qquad
W_s=\frac{D(s)}{4L\Phi}.
\tag{43.5}
\]
No equality K=W is assumed for general rows. In particular Phi>4 gives
no qualified pool ancestor, so an even skeleton with at least eight
circles has zero qualified pool load. Other old R21 rows stay in the
complete normalized table unchanged.

All repairs below operate the same Q and preserve its resulting even
length multiset. Hence beta_s is identical on its pool and repair edges,
and equals the operated target-channel weight
w_R=1/[4(|R|-1)Phi(E_t)].

## 3. Two matching signatures: exact intersections, not support labels

Here ij denotes the actual unordered edge {i,j}.

| Root v | D^B_v | D^C_v |
| --- | --- | --- |
| 0 | {12,34,56} | {12,34,78} |
| 1 | {23,45,06} | {23,47,08} |
| 2 | {34,56,01} | {34,78,01} |
| 3 | {45,06,12} | {47,08,12} |
| 4 | {56,01,23} | {78,01,23} |
| 5 | {06,12,34} | not in U_C |
| 6 | {01,23,45} | not in U_C |
| 7 | not in U_B | {08,12,34} |
| 8 | not in U_B | {01,23,47} |

A signature (sigma,v) requires BOTH v in the actual old Q and
D^sigma_v subset M. A fixed support has at most one root: a different
root would lie in the first matching and hence outside Q.

Suppose both supports have signatures with different roots v,w.
If either root lies in the other support, it lies in the other's D,
contradicting root-outside-M. Thus v and w must lie respectively in B
and C. The union of the two D endpoint sets then has seven vertices.
It cannot be the endpoints of a compatible union of matching edges.
Therefore both signatures have the SAME root in A.

Their matching covers exactly T-v. Both branch pairs are forced:
pairing a branch vertex to A would conflict with the other support's
matching on that A vertex. The remaining A-v must have an internal
perfect matching along the common path. Both resulting path segments
have even size exactly when v is 0,2 or 4. Hence the complete double list is
\[
\begin{array}{c|c}
v&M\\ \hline
0&\{12,34,56,78\}\\
2&\{01,34,56,78\}\\
4&\{01,23,56,78\}.
\end{array}
\tag{43.6}
\]
For these rows Q=v+ordinary vertices and all retained E are ordinary.
Conversely every such actual row has both signatures; original
qualification is still a separate requirement.

Matching containment alone has four extra syntactic pairs:
(0,7),(4,8),(5,0),(6,4), with the first root for B and the second for C.
One proposed root lies in M, so none is an actual double-signature row.

For each valid signature, the two cyclic neighbors of v and both
endpoints of p belong to the residual clique. Both patterns and both
new directions are legal. Consequently each actual old direction has
\[
\boxed{4\text{ actual pool outputs if single-signature, }
       8\text{ if double-signature}.}
\tag{43.7}
\]
The eight columns in the double case are different, distinguished in
particular by D^B_v versus D^C_v. The old row has ONE budget. Its reverse
direction is a different old row, while the two descriptions of either
fixed direction are not different rows.

For a double row, write d=deg_T(v), equal to 3 at 0,4 and 2 at 2. Directly
counting all roots gives
\[
r=8-d,\quad
D=16(L-2)+4d,\quad
K=W=\frac{4-(8-d)/L}{\Phi}.
\tag{43.8}
\]
The L-2 roots with ordinary cyclic neighbors have 16 operations each;
the two neighbors of v have 2d each. Satellite degree is zero.

## 4. Three exhaustive actual-cycle repair recipes

All choices depend on the actual row and are invariant under reversal.
All actual output directions are retained. A row has only the signatures
proved above; no per-support copy of the repair is created.

### A. Both old cyclic neighbors of a pool root v are ordinary

For a single-signature row keep v and borrow the unique type-0 pair
of D^sigma_v. In an induced C7 the two neighbors of v lie in two
different D pairs, leaving one pair with two nonneighbors. Both
patterns and both new directions give FOUR exits.

For a double row, keep v and borrow BOTH common-path matching pairs
in (43.6), giving EIGHT exits. Every such pair has at least one endpoint
nonadjacent to v. In particular at v=2 both common pairs are type 1:
the two type 0 branch pairs lead into the two pools and are NOT exits.

The single-row exits cannot be a pool for its own support because
they borrow from D rather than p. If one were the other support's
pool, that operation would give a second actual signature, contrary
to the case. The double-row exits retain BOTH branch pairs in the
target matching, so neither recovered support is a theta C7.

Each created R contains a borrowed theta nonneighbor of the released
root. Its actual root word has at least one zero.

### B. v has an other-branch neighbor x, whose other old neighbor is ordinary

The only such v is 0 or 4, and x is the unique vertex of the other branch
adjacent to v. Release x. The two neighbors of v in the selected C7
lie in different D^sigma_v pairs. Borrow those two pairs in turn.
Each gives one legal pattern and two new directions: FOUR exits.

The conflict pair p avoids both U_sigma and x, so it has at least
one ordinary endpoint. It remains in the target matching. Therefore
root plus matching endpoints cannot be either all-theta C7 support:
all four exits are outside both pools.

The root x sees only v in U_sigma. Neither endpoint of either borrowed
D pair is v, so both are root-word zeros. This includes old triangles,
whose created actual circle is C4.

### C. The actual cyclic chain v-x-y is consecutive on Q

Here v is 0 or 4 and x,y are the other branch's two vertices. Release
the leaf y and borrow the ORIGINAL conflict pair p. Since all three
theta vertices are on Q, p is ordinary-ordinary. Both old neighbors of
y see both p endpoints, yielding both patterns and both new directions:
FOUR exits.

The target matching is N=D^sigma_v. Root y plus its endpoints is
neither U_sigma (v is missing) nor the other C7 (the selected branch
remains). All exits are outside both pools.

The created circle contains exactly theta vertices v,x and retains
their ACTUAL edge v-x. Its root y sees x and misses v, giving a zero.
Other retained even circles are ordinary. Old triangles are impossible
here because v and y are nonadjacent; old L>=5.

These cases exhaust every actual pool-incident Q: it contains v and at
most the two other-branch vertices. The root v has at most one neighbor
among those two. If none is its cyclic neighbor, A applies; otherwise
x's other cyclic neighbor is ordinary (B) or its branch partner (C).
Every double row lies in A.

## 5. The shared inverse count is for selected increments, not all ancestors

Fix ONE actual target t, with root z, three-pair matching N, actual
even circles and four retained satellite directions. For an actual R,
an inverse block determines at most two actual old directions.
Different support descriptions do not multiply this identity.

For A arrivals the old pool root is z. For each support containing z,
the missing matching edge satisfies
\[
D^\sigma_z\setminus N=\{b\}.
\tag{43.9}
\]
It is unique; N cannot already equal D^\sigma_z because the prescribed
output is outside every pool. A thus has at most four increased actual
directions if z is in A, or two if z is on a branch. Each candidate
pair belongs to only one actual R, if it is adjacent there at all.

For B arrivals, z is a branch vertex; the original support is the other
C7 and the old pool root v is the unique common endpoint adjacent to z.
Those data are determined. Again D^\sigma_v minus N must be the unique
borrowed pair. B adds at most TWO actual directions.

For C arrivals, the root z is a branch leaf, its partner x is fixed,
and the old pool root v is the opposite endpoint, adjacent to x. The
selected support is the other C7 and N=D^\sigma_v. To use recipe C,
the restored old circle must contain the ACTUAL consecutive chain
v-x-z. Thus R must retain edge v-x. The inverse borrowed OO block must
be the two vertices immediately after x AWAY from v in the actual
cyclic order. The side through v would remove v and destroy the chain.
Only ONE block works, hence at most TWO actual directions.

Many other formally usable or originally qualified OO inverse blocks
may exist. Their full current weights stay in H_t. They are not all
increased by C; qualifying pool rows without this consecutive chain
use the other applicable recipe.

Combining the classes at the same actual column, for each actual R:
\[
\#\{\text{increased actual directions through }R\}
\le
\begin{cases}
4,&z\in A,\\
6,&z\in B\cup C.
\end{cases}
\tag{43.10}
\]
This sums all support origins and recipes. Coincident identities are
deduplicated. The upper bounds do not claim that every candidate is
qualified or that six is attained.

Let A(t) be the set of actual even circles receiving an increment.
Each such R is created by one recipe and has a root-word zero.
A zero at j forbids borrowed-block starts j+1 and j-2. These are
different modulo every even |R|>=4. Hence at least FOUR actual
direction slots are absent in this SAME R, including C4.

Use the complete R42 ledger
\[
\begin{aligned}
b_R&=\sum_j\epsilon_{j-1}\epsilon_{j+2},\\
S_0&=\sum_R2(|R|-b_R)w_R,\\
S_K&=\sum_R(2b_R-|Q_R|)w_R,\\
S_W&=\sum_R\sum_{\alpha\in Q_R}w_R(1-1/W_{s_\alpha}).
\end{aligned}
\]
Here Q_R contains every structurally usable, original-qualified actual
direction, including every unchanged ancestor. Then
\[
\boxed{1-H_t=S_0+S_K+S_W
       \ge\sum_{R\in A(t)}4w_R.}
\tag{43.11}
\]
Each actual channel's missing slots are spent once. This carrier does
not need additional K or normalization deficits; they remain available
in the exact ledger, rather than being deleted or counted again.

## 6. One simultaneous residual flow over both supports

Insert h=2/7 at each actual pool, split as1/7 from each actual new
direction. Withdraw only its actual overload:
\[
\delta_t=(H_t+h-1)_+,\qquad
\lambda_t=
\begin{cases}\delta_t/H_t,&H_t>0,\\0,&H_t=0.\end{cases}
\quad 0\le\lambda_t\le h.
\tag{43.12}
\]
The last inequality follows from H_t<=1 in the complete normalized
old R21 table.

For each distinct actual old row combine all pool losses ONCE:
\[
\ell_s=\sum_{\text{pool }t}\lambda_t f_{st}.
\tag{43.13}
\]
A single row has ell_s<=4h beta_s/W_s and restores ell_s/4 on its
four designated exits. A double row has ell_s<=8h beta_s/W_s and
restores ell_s/8 on its eight designated exits. Both yield the SAME
per-edge cap
\[
\Delta_{st}\le h\beta_s/W_s\le h\,w_R.
\tag{43.14}
\]
Every outside column therefore obeys
\[
\Delta_t\le\sum_{R\in A(t)}6h\,w_R
=\sum_{R\in A(t)}\frac{12}{7}w_R,
\]
and, retaining its entire old baseline,
\[
\boxed{1-H_t-\Delta_t
\ge\sum_{R\in A(t)}\frac{16}{7}w_R\ge0.}
\tag{43.15}
\]
The margin is positive when restoration is positive. Common-path roots
have the sharper four-direction bound. No support-private column
capacity, repeated W-1 row allowance or precleared pool is used.

Every old row ends at one; every new actual direction has seven
outputs of weight 1/7 and ends at one. Pool loads are H_t-delta_t+h<=1;
all outside loads satisfy (43.15). All forward operations are legal I
edges. This explicitly realizes (36.4)/(42.25) with unrestricted legal
u=1 and proves the corresponding Hall inequalities for this source union.

**Double-theta auxiliary-union theorem.** For every even q>=2, on the
graph of §1, ALL original-K-qualified R21 rows and ALL R25 rows have one
common unit-row, at-most-unit-column table. Both support families, ALL
residual even covers, tours and directions are simultaneous.

The theorem replaces the allocation of already included pure/new rows
by one table, counting them once. R21 and R25 rows are disjoint by
positive versus zero matching count. It concerns this auxiliary union;
it does not cover all negative sources, even on this graph.

## 7. Real weak-chain boundary and why a formal-block bound fails

On q=4 take ordinary vertices 9,10,11,12 and the actual old row
\[
Q=(0,8,7,9,10),\quad
M=\{12,34,56,(11,12)\},\quad E=\varnothing,
\tag{43.16}
\]
where12,34,56 abbreviate theta edges. Retain the four satellites.
Its exact values are r=15,D=26,K=5/3,W=13/6.

Keeping0 and borrowing any D^B_0 pair fails, since its neighbor8 has
no neighbor in that matching. Releasing8 also gives no D-borrow:
its neighbors0,7 cannot connect to opposite ends of any D pair.
Releasing7 fails because its neighbor8 has no D neighbor. This is
an original-qualified row, and K is not its full W.

Recipe C instead releases7 and borrows(11,12), reaching
\[
z=7,\quad N=\{12,34,56\},\quad R=(0,8,11,12,9,10).
\tag{43.17}
\]
Its selected chain-restoring OO inverse is unique. The different
actual inverse through block 08 has
Q'=(7,11,12,9,10), matching N+08 and a U_C signature at 7,
with r=6,D=56,K=W=14/3. Both actual directions of both rows exist.

This is a real shared-column qualification/control example, not a
claim of positive withdrawals or whole-group direct failure at q=4.
Those stronger properties are proved in the unbounded families below.
All formal/current OO inverses remain in the baseline; counting them
all as increments would confuse the baseline with the selected recipe.

## 8. Unbounded competition: one row with both support losses

For every even N>=40 put q=7N-2. For either selected support, cover
the residual clique by seven actual length-N circles: one on the other
branch pair plus N-2 ordinary vertices, and six entirely ordinary.
All actual tours, roots and directions on these supports are included.
The full normalization and raw per-channel weight are
\[
\Phi=\frac{7N}{2(N-1)},\qquad w_R=\frac1{14N}.
\tag{43.18}
\]

Every ordinary pool inverse has r=4,D=16(N-2) and
K=W=(8N-16)/(7N)>=1. Each such channel has 2N actual directions and
contributes exactly N/[8(N-2)]. Thus for BOTH supports,
\[
H_t\ge\frac{3N}{4(N-2)}>\frac34,\qquad
\sum_{v\in U_\sigma}(1-H_{t_{g,v}})
\le\frac{7(N-8)}{4(N-2)}<\frac74<2.
\tag{43.19}
\]
The entire group's direct residual is insufficient, uniformly over tours.

The other-branch channel has r<=16 for every structurally usable inverse.
If the borrow contains 0,1,2 branch vertices, upper bounds are respectively
16,11,6; ordinary vertices miss no matching endpoint. Hence its original
K>=(8N-40)/(7N)>=1. There are at least 2N-8 usable directions. All seven
channels therefore have actual positive old flow.

Choose adjacent-branch tours and the shared old row
\[
Q=(0,x_1,\ldots,x_{N-2}),\quad
M=\{12,34,56,78\},
\tag{43.20}
\]
with the six ordinary C_Ns retained. For each old direction,
\[
r=5,\quad D=16N-36,\quad
K=W=\frac{8N-18}{7N}>1,\quad f=1/D.
\tag{43.21}
\]
Its eight pool columns have positive withdrawals, four from each support.
By (43.19), every lambda_t>1/21. Restore the one combined loss on the
eight actual outside exits obtained by borrowing 12 or 34.

At a fixed repair via 34, N_t={12,56,78}; only the actual 34 block can
restore a pool-incident inverse. Both supports contain the current
singleton0, forcing the old pool root to be0. The two actual old
directions are the ONLY marked incoming rows; each has both support
origins. They are not four separate rows. The true increment satisfies
\[
0<\frac{2}{21(16N-36)}<\Delta_t
\le\frac2{49N}<S_0(t)=\frac4{7N}.
\tag{43.22}
\]
The two adjacent zero positions 3,4 forbid exactly four blocks. All
retained words are all-one. Every usable repair inverse qualifies:
r<=12 in the created channel and r=3 in retained ordinary channels.
Thus S_K=0 here, all seven baselines are positive, and H_t+Delta_t<1.

At the executed N=40,q=278,n=307 instance:
\[
\begin{aligned}
K=W&=151/140,\quad D=604,\\
\text{each sibling group residual}
 &=2349049959498239/4102090030158120,\\
H_t&=21730589/23903904,\\
\Delta_t&=6149930009/8190150018043,\\
H_t+\Delta_t&=1179627756470045513/1296533508456279072<1.
\end{aligned}
\tag{43.23}
\]
The created channel has 72 usable/qualified directions, each other
channel 80. Their baselines are 58479/468704 and six copies of 20/153.
The exact deficits are S_0=1/70,S_K=0,S_W=64114073/836636640.

## 9. A different real sharing mechanism: four distinct single-support rows

On the SAME unbounded graph, take a target rooted at 2 with
\[
N_t=\{01,34,p_{\mathrm{OO}}\}.
\]
Let one actual C_N contain BOTH adjacent blocks56 and 78 and N-4
ordinary vertices. Separate these theta blocks by at least three ordinary
vertices in each cyclic gap. Retain six all-ordinary C_Ns.

Inversely borrowing 56 gives a single-U_B row; borrowing 78 gives a
single-U_C row. Each has two old directions. These are FOUR different
actual rows, not one double row with two labels. Their pool root 2 has
ordinary cyclic neighbors. Its unique type 0 pair is respectively 56 or 78,
so recipe A returns all four rows to this SAME actual target.

For each marked row, r=14. Its theta vertices are not separated by
exactly one cyclic vertex: the remaining branch pair is adjacent and
the inserted root 2 is separated from it by ordinary vertices. Expanding
the two cross-pattern indicators in the operation count therefore
has zero double-missing correction, and
\[
D=16(N-1)-4(14)=16N-72,\quad
K=W=\frac{8N-36}{7N}\ge1.
\tag{43.24}
\]
All their four pool outputs lie in the full-group family of §8.
Each loss is positive, combined once per row, and divided among four
exits. The actual shared increment obeys
\[
\Delta_t>\frac4{21(16N-72)}>0,\qquad
\Delta_t\le4h w_R=\frac4{49N}.
\tag{43.25}
\]
The target has exactly four zeros in two separated adjacent pairs,
giving eight invalid blocks, so S_0=16w_R=8/(7N)>Delta_t.

Every usable created-channel inverse has r=14: borrowing 0,1 or 2 branch
vertices gives the same missing total. Retained ordinary inverses have
r=2. They all qualify for N>=40. All seven old baselines stay positive;
S_K=0. This proves real competition between distinct support-origin rows,
in addition to §8's dual-description/one-row competition.

The separate named N=40 execution gives FOUR distinct marked rows with
K=W=71/70,D=568. All eight distinct actual withdrawal columns have
H=4448213/4856400>5/7. The complete shared-column ledger is
\[
H_t=\frac{18253735}{20468448},\quad
\Delta_t=\frac{6855491}{4421523722},\quad
H_t+\Delta_t=\frac{7394333599657}{8277092407584}<1.
\tag{43.26}
\]
The channel counts are 64+6*80, all qualified; S_0=1/35,S_K=0 and
S_W=8149501/102342240. Separate CROSS_SHARED_* artifacts preserve this
additional same-graph execution; frozen WITNESS_* bytes were not changed.

## 10. Evidence, failed shortcuts and execution status

The main author proof is COMMON_FLOW.md; the fixed signatures and
weak-chain boundary are in SIGNATURES.md. WITNESS_ANALYSIS.md and
CROSS_SHARED_ANALYSIS.md separately prove the two unbounded sharing
mechanisms. Their actual code/commands/results/stdout/stderr/hashes and
fresh independent review gates are indexed in
[the round43 evidence directory](../audit/narayanan01/round43/README.md).

The author diagnostics use focused actual interfaces and named columns.
Reused operation helpers are explicitly marked as author transcriptions.
Finite checks do not prove the all-q/all-cover theorem. Fresh reviewers
use separate code and hash-gated inputs; their actual executed versions
and analytic integration reviews are recorded separately.

Failed shortcuts retained as evidence:

- matching containment alone admits spurious roots inside M;
- a universal four-pool-edge bound misses real double-signature rows;
- the double row at 2 has type 0 moves INTO the other pool;
- the actual weak chain defeats every suggested D-borrow at its theta roots;
- counting every formal OO inverse as a new increment overcounts C's
  selected chain-restoring block, while deleting those inverses from H_t
  would omit real baseline traffic.

None of these failures is called an unrestricted I Hall failure.
The full carrier theorem has an explicit feasible flow, so no deficient
full-I u=1 cut is produced for this source union.

The primary agent personally read current issue bodies/appendices,
all comments for #20–#26 and the new-item inventory. Initial inventory
ends at 26, with all seven comment collections empty. Existing valid
historical corrections were rechecked. The five-C5/three-domino Issue 26
object is an OLD R21 row; its zero-domino R25 inverse is a DIFFERENT row.
The named control was executed again; no new historical-source repair
was needed. Refresh evidence is retained before publication.

**Lean, Lake and CI were not run.** Neither lean nor lake is on PATH.
No new compiled declaration is claimed. Main.lean, Narayanan01.lean,
build/workflow files, main, CRIM and Draft PR5 are unchanged. No reset,
force push, issue reply/closure or unrelated external contact is used.

## 11. First remaining obligation after the double-theta closure

Closed: the precise double-C7 theta-plus-clique carrier of §1, with all
original-qualified R21 and all R25 rows simultaneously. This strictly
goes beyond the unique-support chordal-core theorem of ROUND42 and
the direct-slack/special-cover theta example of ROUND36.

General overlapping-support F still needs a shared actual inverse
certificate when the signature intersection or the exhaustive A/B/C
neighbor classification fails. Original K, complete W and unchanged
column baselines cannot be replaced by a formal degree count. The
required common accounting remains
\[
Y_t-X_t+h_t\le S_0(t)+S_K(t)+S_W(t),\quad
\sum_tY_{st}=\sum_tX_{st},\quad0\le X_{st}\le f_{st},
\tag{43.27}
\]
with legal forward capacities.

A concrete independent next route is to add a THIRD length-three
closure a4-d1-d2-a0, still joining an ordinary clique completely to the
core and retaining the four single-bridge satellites. There are now
three overlapping induced C7 supports; two short branches still form
only an even C6. An old pool root can have TWO other-branch cyclic
neighbors, so §4's exhaustiveness proof no longer applies.

This is a real qualified configuration, not a fabricated occupation.
For any odd L>=9 take an ordinary clique of size L-3 and the old row
\[
Q=(a_0,c_2,c_1,o_1,\ldots,o_{L-5},d_1,d_2),\qquad
M=D^B_{a_0}\cup\{p_{\mathrm{OO}}\},\quad E=\varnothing,
\tag{43.28}
\]
where p uses the other two ordinary vertices, and retain four satellites.
There are 26 missing Q--M edges: 4 from a0,6 from each c2,d2,
and 5 from each c1,d1. Thus
\[
\Phi=(L+1)/(2L),\qquad K=(8L-52)/(L+1)\ge1.
\]
Its pool operation at a0 borrowing p is legal, but both old neighbors
c2,d2 are nonordinary. The original three recipes are not proved
exhaustive on this larger carrier. No lack of legal exits, positive
overload, deficient cut or impossibility of extending them is asserted.

FIRST OPEN there: classify the actual multiple signatures and new
selected repair inverse blocks, prove a single shared capacity bound
for all support groups, or supply real short alternating residual
routes with the conservation in (43.27). That three-support common
table is NOT proved in this round.

Original K<1 sources, k=3 shared layers, other negative source classes,
general m=3 outside earlier carriers, unhandled nonempty residual paths
and the arbitrary-n symmetric 0/1 permanent/Hamilton inequality remain open.
