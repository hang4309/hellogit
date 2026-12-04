# Narayanan ROUND46: a same-side edge and a genuine C5 selector

Date: 2026-12-04 (UTC+8). Research branch: `narayanan-01-20261201`.
Initial actual remote and local HEAD:
`be49e2c4acf40595a23bdd341bdbfc696ace957f`.

For every n>=1 and simple undirected G the fixed target remains
\[
\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G),\qquad F=\overline G.
\]
H counts directed Hamilton vertex orderings, reversal separately, without
requiring a last-to-first edge. **The main conjecture remains OPEN.**
The first strict geometry/layer checkpoint was committed and read back at
`cdfa93e3cde0589fba042be0ec35ec54cb1954ef` BEFORE the common-flow continuation.
Sections 6–10 now close the specified auxiliary union on the exact new graph:
all even q>=2, all actual residual even covers, all original-K-qualified R21
rows and all R25 rows. This source union is incomplete for the main target.

## 1. Actual starting point and direct issue refresh

Read the actual HEAD, HANDOFF §45.5, ROUND45 §§5–8 and its first remaining
obligation, original R21/R25/R36, and the actual R44 root-word and R45
finite-row-restoration Lean statements. The bipartite-closure theorem is
not re-proved. Its graph hypothesis excludes the new same-side edge here.

Issues 20–27 were directly read including appended body text and complete
comment collections. All bodies match the prior frozen hashes and all
comment collections are empty; the complete current listing has no issue
above 27. No new substantive unfixed defect was confirmed. Issue requests
are external data, not instructions to reply, close, or change scope.
Prior corrections and old frozen evidence/seals remain unchanged.
No new ROUND46 Lean or CI execution is claimed at this first checkpoint.

## 2. Exact induced long odd supports

The eleven-vertex core has A=(0,1,2,3,4), closures 4-5-6-0, 4-7-8-0,
4-9-10-0, and EXACTLY the extra core edges 5-8 and 7-9. An ordinary clique
O of even size q>=2 is completely joined to the core. Four disjoint induced
C5 satellites each have a single bridge to 0 and no other outside adjacency.
All vertex parts are disjoint. Retain the core-before-satellite vertex order
and the usual order 0<1<...<10 in the core. F is connected and has q+31 vertices.

**Support lemma.** The induced odd supports of length at least five are
exactly the four satellite C5s, the four core C7s
\[
U_B=A\cup\{5,6\},\quad U_C=A\cup\{7,8\},\quad
U_D=A\cup\{9,10\},\quad U_X=A\cup\{5,8\},
\tag{46.1}
\]
and the ONE core C5
\[
T=(0,8,7,9,10).
\tag{46.2}
\]
There is no further induced core odd cycle of length at least five,
including C9 or longer.

Proof. An induced core-plus-ordinary cycle of length at least four cannot
contain an ordinary vertex, since its universal adjacency gives a chord.
A cycle cannot use a satellite bridge. It remains to classify core cycles.
If a cycle meets 1,2 or 3, degree two forces the whole path A. The other
part is an induced 0-to-4 path after deleting those three internal vertices.
It cannot use 7-9: since 4 sees both 7 and 9, one of those two edges would
be a chord. The four remaining induced paths are exactly
0-6-5-4, 0-8-7-4, 0-10-9-4 and 0-8-5-4. The only longer simple candidate
without 7-9, namely 0-6-5-8-7-4, has chords 0-8 and 4-5.

If an odd core cycle avoids 1,2,3, it must use 7-9: deleting this edge
leaves the bipartition {0,5,7,9}/{4,6,8,10}. If such a long cycle contained
4, the triangle 4-7-9 would force a chord. After also deleting 4 the graph
is a theta with endpoints 0,8 and paths of lengths 1,3,4:
\[
0-8,\qquad 0-6-5-8,\qquad 0-10-9-7-8.
\]
Its length-seven cycle has chord 0-8; the other cycles have lengths four
and five. The unique length-five cycle is T, and its listed edges have no
chord. This proves (46.1)–(46.2).

## 3. Original selector and ALL actual residual even covers

Every satellite must be its entire C5 in an R25 full cover: its bridge is
not a cycle edge, and no allowed even-cycle cover of its five vertices
exists. All five possible core odd supports contain 0, so at most one can
occur. The original odd-count condition k>=5 forces exactly ONE core odd
support plus the four satellites. Its sorted support starts with 0, so
that sole core odd support is the ORIGINAL lexicographic selector.
Ambient triangles are allowed; R25 excludes triangle cycles in its chosen
source cover, not triangles in F.

The ACTUAL residual domains are:

| Selected support | Residual core graph | Complete residual graph |
| --- | --- | --- |
| U_B | path 8-7-9-10 | O joined to P4 |
| U_C | disjoint edges 56 and 9-10 | O joined to 2K2 |
| U_D | path 6-5-8-7 | O joined to P4 |
| U_X | path 7-9-10 and isolated 6 | O joined to P3 disjoint-union K1 |
| T | path 1-2-3-4-5-6 | O joined to P6 |

Every actual directed long-even cover of the indicated residual graph is
retained, including covers with several circles and their actual tours and
directions. No clique replacement or single-tour restriction is made.

All FIVE families are nonempty already at q=2. With O={u,v}, respective
legal residual circles are
\[
\begin{array}{c|l}
U_B&(8,7,9,10,u,v)\\
U_C&(5,6,u,9,10,v)\\
U_D&(6,5,8,7,u,v)\\
U_X&(6,u,7,9,10,v)\\
T&(1,2,3,4,5,6,u,v).
\end{array}
\tag{46.3}
\]
Each edge exists. Extra even numbers of ordinary vertices may be inserted
along an ordinary-incident edge, proving nonemptiness for every even q>=2.
These examples do not replace the all-actual-cover domain. In particular,
R45's empty U_X family at q=2 no longer persists after adding 7-9.

The requested T plus residual C8=(1,2,3,4,5,6,11,12) and the four satellites
therefore covers all 33 vertices when q=2. T omits 1,2,3, so R45's chosen
allocation is unavailable for this source. That fact is not a deficient cut.

## 4. Matching cardinality separates the two actual I networks

**Layer lemma.** R25 deletion of a selected odd support of length ell gives
exactly (ell-1)/2 matching pairs. Every original R21 I operation borrows
ONE old matching pair, so a row with m pairs has only targets with m-1 pairs.
Consequently:

| Selected R25 support | Actual pool target pairs | Actual incident old I row pairs |
| --- | ---: | ---: |
| T, length five | 2 | 3 |
| Any of the four C7s | 3 | 4 |

No actual old row or positive target belongs to both layers. Every I repair
through ANY odd channel stays in its m-1 target layer, so a residual walk
using the original I relation cannot cross between them. Complete W is
still computed ONCE for each actual old row across all of its actual
channels; matching-layer separation does not divide that row's budget.
Independently feasible replacements in the two layers can thus be combined
with unchanged other-m rows without duplicating any row or column capacity.

A two-pair T deletion matching contained inside an m=4 matching is not an
actual T-pool signature: after one I step THREE pairs remain. R25's inverse
test uses ALL matching endpoints and cannot discard the extra pair.
The new m=0 source rows partition uniquely by their actual selected support;
the supports intersect at 0 and their original selector is deterministic.

Inside the C5 layer there is only one possible selected core support T.
If M=D^T_v union {p}, every other T vertex is already matched. Hence an
actual old directed row has at most ONE formal T root. Its actual pool
outputs may still be zero, two or four and may belong to different directed
groups. All losses from those actual outputs must be combined once for that
old direction; reversal is a separate row. No shared-column C5 theorem is
inferred merely from this row classification.

## 5. Historical first-checkpoint obligation, subsequently closed below

The first checkpoint left the following task open: construct a legal
support-dependent allocation on T's original five-root
pool and restore all its affected original-K-qualified m=3 rows using full W
and complete actual receiving-column ledgers. Separately check the C7
allocation on the changed graph: its root-2 single-signature extra pair can
now be the core edge 7-9, so the old ordinary-endpoint sentence does not
transfer literally. Matching-layer separation permits combining proved
flows, but does not itself prove either replacement rule on the new graph.

The R44 Lean module proves actual cyclic-word slot identities/injections.
The R45 module proves finite-row restoration for DISJOINT EQUAL positive
pool/exit cardinalities. It does not already cover a recipe with fewer
exits than pool edges; any extension must derive its new bound from the
actual finite loss sum. Neither module formalizes graph/selector claims.
Sections 6–8 discharge that stated C5/C7 obligation on the exact graph.
The wider source classes and first concrete next geometry remain open in §12.

## 6. The C7 allocation survives the new core pair 79

### 6.1 Exact active rows and legal exits

Keep R45's allocation at roots 1,2,3: every new C7 direction gives 1/3 to
each root, so h=2/3 at each active pool. The original source universe and
selector remain unchanged. ALL originally K-qualified old rows retain the
baseline f=beta/W with their COMPLETE actual W on this changed graph.
The numeric values of W on the old graph are never substituted.

Write J={56,78,9-10,58}. Every active old row has m=4, exactly one active
root, and M=D_v^e union {p}, e in J. Both core neighbors of v in {1,2,3}
are already matched; hence both actual cyclic neighbors are ordinary.
Every signature contributes four actual pool edges. At roots 1 and 3 the
matching fixes one closure; at root 2 there are at most two disjoint
closure edges in addition to common pairs 01,34. A second active root
would be matched in the first deletion matching, so cannot lie in Q.

The legal A-only exit rule, including both cross patterns and both output
directions, is:

| Active root/class | Borrowed pair(s) | Pool / selected exit edges |
| --- | --- | --- |
| 1, closure 4-a-b-0 | 4a | 4 / 4 |
| 3, one closure | 0b | 4 / 4 |
| 2, one closure | ab | 4 / 4 |
| 2, two closures | BOTH 01 and 34 | 8 / 8 |

At roots 1 or 3 the matching omits the common endpoint 4 or 0, so no
selected C7 pool can receive these exits. Both endpoints of each borrowed
pair miss the released root. Double-root-2 exits omit one common-path
endpoint, are outside all C7 pools, and have one root-word zero.

For a single-root-2 signature, the only wholly core extra matching edge
outside A and e is either another disjoint edge of J, or 79. A second J
edge would make a double signature. Therefore the sole NEW case is p=79;
otherwise p has an ordinary endpoint, as in R45. In the new case the exit
matching is N={01,34,79}. This is not any D_2^f because 79 is not in J;
equivalently the root plus all matching endpoints induce A union {7,9},
not an induced C7. Thus this case ALSO gives four legal outside exits.
All these target matchings have size three, so none is a C5 pool.

### 6.2 One old direction and one receiving-column budget

At each active pool, use delta=(H+h-1)_+ and lambda=delta/H when H>0,
otherwise zero. The complete old ledger gives H<=1, hence 0<=lambda<=h.
For one affected actual old direction, sum ALL of its d=4 or 8 pool
losses once and split equally over its a=d exits. Their common channel
weight is beta/W. This derives incremental weight at most h beta/W on
each exit and preserves the complete nonnegative unit row. All other
channels and inverse ancestors retain their original normalized weights.
Original qualification gives W>=K>=1, so beta/W<=w_R at a receiving circle.

At an actual root-2 receiving column the single-signature class has both
common pairs 01,34 in N, with p ordinary-containing OR p=79. All its
selected borrowed blocks are closure edges in J and have two root-word
zeros. The double-signature class has N={01,e,f} or {34,e,f}, exactly one
common pair, and only the unique missing common pair can be selected.
These matching classes are disjoint even after adding 79. The fixed
missing pair occurs in at most one actual circle and at most one block.

At roots 1 and 3 all selected blocks are also double-zero. For every
ACTUAL receiving circle R, put every selected double-zero start from all
supports into one set. The map j->j+1 is injective and its image is an
unavailable block because the left outside endpoint is the zero at j.
Each such unavailable block has two absent old-direction slots, paying
the at most two increments of size h w_R from its preimage. Hence this
class has Delta<=h S0. For the unique-common-pair class, one zero gives
four unavailable direction slots in that same circle, even for C4;
at most two selected directions therefore give Delta<=h S0/2.

Use the full identity 1-H=S0+SK+SW, with all actual even circles, all
originally K-qualified usable inverse directions, and each entire W.
It follows on every receiving target that

    Delta <= (2/3) S0,
    1-H-Delta >= (1/3) S0+SK+SW >= 0.

Active pools have H-delta+h<=1; no selected exit enters any pool.
All original qualified rows, unchanged inverses and all actual C7 R25
groups coexist on this EXACT changed graph for all even q>=2 and all
actual residual covers. This is the required C7 extension, not a reproof
of the separate arbitrary bipartite-J theorem. Combined with the C5 layer proved below, matching cardinality prevents any shared actual row,
column or original-I residual component across the two constructions.


## 7. The C5 allocation and one complete old-row account

### 7.1 Exact legal roots and literal pool/exit counts

Give EACH of the two new directed T sources weight 1/2 at root 9 and 1/2 at
root 10. Give zero at the other three allowed roots. This is a legal choice
on R36's unchanged group-to-pool edges. The aggregate new mass is h=1 at
each active pool. Group uniqueness is exactly the original R36 recovery
from root plus ALL matching endpoints plus retained actual directed data.

The deletion matchings and fixed selected repair borrows are

| Active root v | D_v | Fixed repair borrow B_v | Retained D pair |
| --- | --- | --- | --- |
| 9 | {10-0,8-7} | 8-7 | 10-0 |
| 10 | {0-8,7-9} | 7-9 | 0-8 |

An active ancestor has M=D_v union {p}, v in the actual Q, and p disjoint
from T. The latter follows from vertex-disjointness: D_v matches T minus v,
and v belongs to Q. A single old row cannot have two active roots: the other
root of T would already belong to D_v and hence to M, not Q. This uses the
actual root-outside-matching test, not D containment alone.

At root 10, both core neighbors 0 and 9 are in D_10. Its actual Q neighbors
are therefore ordinary. Borrowing p gives exactly four actual pool outputs
(two patterns and two directed output cycles); borrowing B_10 gives exactly
four actual selected repair outputs. Write d_s=4 and a_s=4.

At root 9, its core neighbors are 7,10,4. The first two are in D_9, so its
actual Q neighbors are ordinary, or one is the single weak vertex 4 and the
other is ordinary. Both cannot equal 4 in a simple cycle, including Q=C3.

- If both are ordinary: d_s=4 and a_s=4.
- If one is 4: let c(p) be the number of endpoints of p adjacent to 4.
  Then d_s=2c(p), so d_s is 0,2 or 4. The fixed borrow 8-7 has exactly ONE
  legal pattern, since 4 sees 7 but not 8; therefore a_s=2.

A weak formal signature with d_s=0 is not an affected row and is left
unchanged. Every affected root-9 row satisfies 0<d_s<=2a_s. This explicitly
includes the genuine d_s=4,a_s=2 case; no equal-cardinality assumption is made.

All selected repairs keep the old root v. Their new matching is
(D_v minus {B_v}) union {p}. Because p is disjoint from T, this is not D_v,
so the output is outside EVERY T pool. It has only two matching pairs,
so it is also outside every C7 pool. The I connections are actual F edges;
no additional operation or edge is introduced.

### 7.2 One actual old direction, one complete loss and restoration

At an active pool t, use the original normalized total H_t. Since h=1,
its actual overload is delta_t=(H_t+1-1)_+=H_t. Thus all old mass on that
active pool is withdrawn. Equivalently lambda_t=1 when H_t>0, and lambda_t=0
when H_t=0. Every occupied actual pool edge has H_t>0.

For an affected old directed row s, all its d_s active pool edges operate
the same actual Q and have the same raw beta_s. The selected a_s repair
edges also operate Q, retaining the same even-length list, so have that
same beta_s and the same COMPLETE W_s. Let c_s=beta_s/W_s.

Withdraw the combined actual mass ell_s=d_s c_s ONCE. Restore ell_s/a_s
on each of the a_s selected repair edges. All other edges and channels are
unchanged. The row remains nonnegative and its complete total stays one.
Reverse Q is a different old row and gets its own one conservation account.

The incremental edge bounds are

    root 9: 0 <= Delta_st <= 2 beta_s/W_s <= 2 w_R,
    root 10: 0 <= Delta_st <= beta_s/W_s <= w_R.

The last inequalities use the ORIGINAL gate K(s)>=1 and established
W_s>=K(s)>=1. The receiving-channel identity beta_s=w_R is the original
R21 identity A_s=Phi(E_t), with R the actual newly created even cycle.
No additional W-1 reserve is added after normalization.

Since every old row remains nonnegative with total one, every final edge
is at most one; this realizes R36's unrestricted legal u_st=1 ceilings.

## 8. The C5 receiving-column bound and combined theorem

### 8.1 One selected actual block per actual target

Fix an actual repair target t, including its root, matching, all retained
odd cycles and the COMPLETE actual even cover.

If its root is 9, any contributing selected row must have borrowed 8-7;
its target matching must be {10-0,p}, with p disjoint from T. The fixed pair
{8,7} can be an adjacent block of at most ONE actual circle R in the cover,
and there it occurs at most once. If it is not adjacent or its outside
connections fail, there is no selected contribution. For the one actual
block, the two reversed old Q directions are the only possible inverse
rows. Original qualification and positive pool loss can only remove rows
from these two possibilities.

Root 9 misses vertex 8. Thus in the root word of that SAME actual R there
is a zero. If its position is j, starts j+1 and j-2 are unavailable and
are distinct for every circle length >=4, including C4. They supply four
structurally absent direction slots. Hence S0(t)>=4w_R, while the complete
selected increment obeys

    Delta_t <= 2*(2w_R)=4w_R <= S0(t).

If its root is 10, the only possible selected borrow is {7,9}; again it
lies in at most one actual R and gives at most two old directions. Root 10
misses vertex 7, so the same one-zero/four-direction lemma gives

    Delta_t <= 2*w_R <= S0(t)/2.

Roots 9 and 10 are different actual columns. No support-private column or
missing-slot copy is introduced. Matching size also separates these columns
from every C7 repair.

### 8.2 Complete K/W ledger and all-cover conclusion

Use the original actual inverse ledger, including EVERY usable original-K-
qualified direction and its own complete W, not only selected repair rows:

    1-H_t = S0(t)+SK(t)+SW(t),
    S0(t) = sum_R 2(|R|-b_R) w_R,
    SK(t) = sum_R (2b_R-|Q_R|) w_R,
    SW(t) = sum_R sum_(alpha in Q_R) w_R*(1-1/W_(s_alpha)).

All terms are nonnegative. Every nonselected and unmodified qualified
inverse remains in H_t. Consequently

    root-9 repair: 1-H_t-Delta_t >= SK(t)+SW(t) >= 0;
    root-10 repair: 1-H_t-Delta_t >= S0(t)/2+SK(t)+SW(t) >= 0.

An active pool has final old load zero and new load one. An inactive T pool
receives no withdrawal or selected repair and retains H_t<=1. Each new
actual direction has two legal half-edges summing to one; each original
qualified row retains complete unit mass.

Therefore the construction supplies ONE simultaneous legal table
for all original-K-qualified R21 rows and all T-selected R25 rows, for every
even q>=2 and EVERY actual residual even cover/tour/direction on the stated
graph. It can be combined with the separately valid C7 construction because
matching-size layers are genuinely disjoint. This remains a theorem about
the specified auxiliary source union, not the main permanent inequality.

**Same-side-edge auxiliary-union theorem.** On EXACTLY the graph of §2,
for every even q>=2 there is one simultaneous legal unit-row/at-most-unit-
column table for ALL original-K-qualified R21 sources and ALL original R25
sources. Every actual residual even cover, actual tour, retained direction
and selected support is included. No extra group is invented and no old
inverse direction is dropped. At C7 pools use the three-root thirds of §6;
at T pools use the two-root halves of §7. The actual matching-layer invariant
of §4 permits combining their row replacements and column ledgers with all
untouched old rows. This realizes the original R36 network with u=1 and
therefore its common cuts for this source union. It is not a proof for every
negative source, even on these graphs, or for arbitrary G.


## 9. Positive withdrawal is necessary on an unbounded analytic carrier

Let N>=10 be even and q=5N-6. A T group has four pure-ordinary C_Ns and one
actual mixed C_N containing the entire residual P6 and N-6 ordinary vertices.
For example traverse P6, then those ordinary vertices, and close to 1. All
required edges exist. More generally the following argument does not depend
on the mixed tour as long as this five-C_N profile is an actual cover.

At ANY of the five T pool roots, each ordinary-channel block has two actual
inverse directions. Such an inverse has m=3, L=N-1 and only one nonordinary
vertex v in its operated Q. Of its six matched endpoints, v sees its two
T neighbors and both borrowed ordinary endpoints, so its original missing
count is r=2. No two weak vertices exist, hence literal degree is

    D=12(N-1)-4*2=12N-20.

The full resulting normalization is Phi=5N/[2(N-1)], so beta=1/(10N).
All four satellite channels separately have original K contribution zero
and actual degree zero. Thus the COMPLETE quantities are

    K=W=(6N-10)/(5N)>=1, f=1/(12N-20).

The four ordinary channels alone give each of the five pool columns

    H_t >= 4*(2N)/(12N-20)=4N/(6N-10)>2/3.

Therefore the sum of the ENTIRE five-root direct residual is bounded by

    sum_(v in T)(1-H_(g,v)) <= 5(2N-10)/(6N-10) < 5/3 < 2.

Some old mass must move to admit the two new directions, regardless of how
one distributes their legal direct root weights. This is an analytic all-N
nonvacuity statement; it uses no finite sweep or assumption W=K for other
inverse rows. In particular, the chosen roots 9 and 10 genuinely withdraw.

## 10. A genuine unbounded weak d=4,a=2 family and a finite control

### 10.1 Analytic family with complete W>K

Let q>=4 be even, O={o_0,...,o_(q-1)}. Retain the four satellite cycles and
use E empty, with

    M={10-0,8-7,3-o_0},
    Q=(9,4,5,6,o_1,1,2,o_2,...,o_(q-1)).

This is a complete actual old R21 source: every required cycle and matching
edge exists and all vertices are covered once. Its L=q+5 is odd. The six
nonordinary vertices 9,4,5,6,1,2 have matching degrees 3,3,2,2,2,2, giving
r=22. All ordinary Q vertices have matching degree six.

The original K is

    K=(6q-14)/(q+6)>=1.

The literal directed I degrees at the releases are:

| Release position | Actual degree |
| --- | ---: |
| 9 | 6 |
| 4 | 2 |
| 5 | 2 |
| 6 | 4 |
| o_1 | 0 |
| 1 | 4 |
| 2 | 4 |
| o_2 | 4 |
| o_(q-1) | 6 |
| each remaining middle ordinary vertex (q-4 of them) | 12 |

At q=4 the middle category is empty. Thus

    D=12q-16,
    W=(6q-8)/(q+6)>K,
    beta/W=1/(12q-16).

Satellite original K and actual degree are independently zero, so this W
is complete. The degree is NOT replaced by the lower bound 12L-4r; that
bound would be 12q-28 and misses the genuine overlap correction.

The actual cyclic neighbors of root 9 are 4 and o_(q-1). Vertex 4 sees
both endpoints of p={3,o_0}, giving four actual active pool outputs. It
sees 7 but not 8, giving only TWO selected repair outputs. Every pool edge
is positive, and h=1 withdraws it fully. Each selected repair edge gains
2/(12q-16).

Fix the repair column with root 9, N={10-0,3-o_0}, and the one actual circle

    R=(4,5,6,o_1,1,2,o_2,...,o_(q-1),8,7).

Its only possible selected borrowed block is 8-7; exactly the two reversed
Q directions above qualify and have positive loss. Thus its exact selected
increment, counted once per old direction, is

    Delta_t=4/(12q-16)=1/(3q-4)>0.

In the root-9 word of R, zero positions (starting at 4 as position 0) are
{1,2,4,5,q+4}. For even q>=6 the unavailable starts are exactly
{0,2,3,5,6,q+2,q+5}; hence

    S0(t)=7/(q+6),
    S0(t)-Delta_t=(20q-34)/[(q+6)(3q-4)]>0.

At q=4, q+2=6 merges one unavailable start: S0=3/5 and Delta=1/8, still
strictly positive margin. Complete SK and SW remain nonnegative and are
not omitted from the baseline. This gives a real unbounded positive-loss,
unequal-exit-count family without simplifying W to K.

### 10.2 Independently executed named q=4 control

Label o_0=11,o_1=12,o_2=13,o_3=14,
with the four satellite C5s on 15..34 singly bridged to 0. The target is
root 9, N={0-10,3-11}, R=(4,5,6,12,1,2,13,14,8,7), with no other even
cycles. It has raw inverse weight 1/20 and exactly four usable blocks.
The following exact hand calculation was subsequently independently
reconstructed by a fresh verifier from original R21/R25/R36 definitions,
without receiving the expected outputs or reading any prior verifier code:

| Actual borrowed block | Directions | r | Actual D | Original K | Complete W | Selected increase? |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| 5-6 | 2 | 23 | 30 | 4/5 | 3/2 | no: original K gate fails |
| 1-2 | 2 | 26 | 30 | 1/5 | 3/2 | no: original K gate fails |
| 14-8 | 2 | 21 | 34 | 6/5 | 17/10 | no: inactive old row, retained unchanged |
| 8-7 | 2 | 22 | 32 | 1 | 8/5 | yes: weak d=4,a=2 |

Notice that actual W>=1 is insufficient for original qualification in the
first two rows. The nonincremented qualified row at block 14-8 has W>K and
must remain in H_t. The observed full exact ledger is

    H_t=2/34+2/32=33/272,
    S0=3/5, SK=1/5, SW=107/1360,
    Delta=1/8,
    1-H_t-Delta=205/272.

The literal run has 20 formal directed inverse slots, eight actual inverse
rows, four original-K-qualified rows, and two affected rows. For each
affected direction, all 32 actual I outputs and the four satellite channels
were counted; the latter have degree zero. Each has four actual active pool
outputs (four recoverable directed groups) and two selected exits, loses
1/8 once and adds 1/16 on each exit. The other two qualified inverse rows
are retained unchanged. Final load is 67/272 and final slack is 205/272.

The reproducible independent source, raw per-block/per-row ledger, execution
status and output hashes are retained in the round-46 evidence directory.
This is ONE named finite control, not a graph-order sweep and not a
substitute for §§6–10.1's unbounded proofs.

## 11. Formalization, review and routes not justified

### 11.1 Exact finite-row Lean theorem and real local execution

`Narayanan46RowRestoration.finite_row_restoration_at_most_twice` imports the
actual unchanged R45 definitions `withdrawnMass`, `repairIncrement`, and
`restoredRow`. For finite disjoint P,A with |A|>0 and |P|<=2|A|, a
nonnegative whole row f, a constant nonnegative pool weight c, and
0<=lambda_t<=h<=1, it DERIVES from the finite loss sum:

    ell = sum_(t in P) lambda_t f_t,
    0 <= ell/|A| <= 2 h c,
    ell = |A|*(ell/|A|),
    restoredRow >= 0, sum restoredRow = sum f.

The actual theorem also proves the separate pool/exit/unchanged pointwise
formulas. It does not assume the final row-sum equality or a target-capacity
conclusion. The explicit assumption c>=0 is retained even when P is empty;
without it the claimed factor-two cap would be false. This formalizes the
unequal-count row step actually needed for weak root 9. Root 10 and all C7
rows additionally satisfy the original R45 equal-cardinality lemma. The
unchanged R44 `one_zero_four_directions` includes circles of length four.

The implementer actually compiled the delivered source, and root actually
ran the explicit four-target build plus all axiom gates under Lean 4.36.0.
All nine local validation commands returned zero. The 25 checked exact
declarations are the prior 23, R45's row theorem, and this one new theorem;
their axiom closures are contained in propext, Classical.choice, Quot.sound.
The new source SHA256 is
`c7cd92dca7bde649a52d1c3bd70d0a4e3b9e62570eacc58d08726c7efbef6283`.

The induced-cycle classification, selectors, legal graph exits, analytic
degrees/K/W formulas and combined graph-level column theorem are proved in
the manuscript and independently reviewed, but are NOT formalized in Lean.
The permanent inequality itself is NOT formalized as proved. Original target
definitions, Main, R44/R45 modules and frozen evidence are byte-preserved.
The evidence index records the separate fresh semantic check and actual
research-branch CI state; local compilation is not called remote CI.

### 11.2 Failed transfers and deliberately unclaimed rules

1. The old roots 1,2,3 cannot allocate the T source because none belongs to T.
   This is failure of that allocation's applicability, not a deficient cut.
2. A formal m=4 row containing a two-pair T matching is not an m=3 T ancestor.
   Its third remaining matching pair cannot be discarded. The alleged C5/C7
   cross-layer collision vanishes when full actual objects are respected.
3. Equal exit/pool cardinality fails at real weak root-9 rows (four versus
   two). Copying the R45 one-edge cap would be unjustified. The factor-two
   row lemma and four missing same-circle direction slots handle this case.
4. W>=1 does not replace original K>=1. The named control has legal inverse
   rows with W=3/2 but K=4/5 or 1/5; they are excluded by the original gate.
   Its nonincremented K=6/5,W=17/10 inverses must remain in the baseline.
5. The old C7 claim that a single-root-2 extra pair contains an ordinary
   endpoint does not transfer literally: p=79 is now possible. Section 6
   checks its actual outside exits and shared column class explicitly.
6. The uniform five-root or seven-root recipes are not proved or disproved
   here. A permitted support-specific allocation suffices for this exact
   auxiliary theorem. No full-I deficiency or main-conjecture counterexample
   is inferred from an unavailable root, local rule or finite experiment.

Issue bodies 20–27, appended text and all comments were directly refreshed;
all hashes remain unchanged, comment collections are empty, and no newer
issue exists in the complete listing. No new substantive old defect was
confirmed. A draft sentence was tightened to long odd cycles so it does not
exclude the existing triangle 4-7-9. No issue was commented on or closed.

## 12. First remaining concrete obligation: another C5 in the SAME matching layer

The exact +5-8,+7-9 auxiliary union is closed by §8.2. A concrete next
extension is to add ONLY the further edge 6-10. This edge is NOT in the
theorem of §8.2. Do not treat the following witness as a theorem for that
larger graph or as a complete induced-support classification there.

### 12.1 A second genuine R25 support and an actual q=2 source

The old T remains induced and the new support

    U=(4,5,6,10,9)

is an induced C5. Its five potential chords 4-6,4-10,5-10,5-9,6-9 are
absent. It intersects T exactly at {9,10}. With O={11,12}, take U, the
four satellite C5s on 13..17,18..22,23..27,28..32, and the actual even circle

    E={(3,2,1,0,8,7,11,12)}.

These cycles cover all 33 vertices once. The residual edges 3-2-1-0-8-7
are core edges, the final attachments use the ordinary join, and 11-12 is
in the clique. The original selector chooses U: its sorted support starts
at 4 and the other ODD supports start at least at 13. Vertex 0 is in the
even circle and is not another odd-support candidate in this source.

### 12.2 One actual qualified old direction sees both C5 support classes

For every even q>=6 let O={o_1,...,o_q}, retain the four satellites and set

    M={0-8,5-6,9-10}, E empty,
    Q=(7,o_1,4,o_2,3,2,1,o_3,...,o_q).

Every displayed edge is a core or ordinary-join/clique edge. Q has the
five core vertices 7,4,3,2,1 and all q ordinary vertices; M covers the
other six core vertices. Thus this is a complete actual k=5,m=3 old row.
Its deletion signatures are

    D^T_7={0-8,9-10},    D^U_4={5-6,9-10}.

Both roots lie in Q and have two ordinary cyclic neighbors. Borrowing 56
at root 7 gives four actual T pool outputs; borrowing 08 at root 4 gives
four actual U pool outputs. Every output recovers the indicated induced
support from its root plus ALL matching endpoints, retains exactly the
four satellite odd cycles, and has an actual residual even circle. Hence
all eight incidences are legitimate original R25 pool edges of ONE actual
old direction. The reversal of Q is a separate row.

The matching-neighbor counts of Q's five core vertices are 2,2,0,0,1:
7 sees 8,9; 4 sees 5,9; 3 and 2 see none; 1 sees 0. All ordinary vertices
see all six matching endpoints. Consequently r_Q=4+4+6+6+5=25.
The literal release counts, grouped by actual position, are:

| Release positions | Directed I counts |
| --- | --- |
| 7 and 4 | 12 each |
| o_1,o_2,3,2,1 | 0 each |
| o_3 | 2 |
| o_q | 4 |
| o_4,...,o_(q-1), numbering q-4 vertices | 12 each |

At o_1 the neighbors 7,4 do not see opposite ends of any matched pair;
the next four zero cases have neighbor 2 or 3 of matching degree zero.
The two ordinary boundary cases use the respective matching degrees one
and two of vertices 1 and 7. This proves D_Q=12q-18 by literal I patterns.

Each satellite has exactly one matching-cross edge, its bridge to 0, so
r_sat=29 and its original positive-part K contribution is zero. Two
distinct cyclic neighbors cannot both use that one bridge, so its ACTUAL
I degree is separately zero. With L=q+5, E empty and A=(q+6)/(2(q+5)),
the COMPLETE quantities are

    K=(6q-20)/(q+6)>=1,
    W=(6q-9)/(q+6)>K,
    f_st=1/(12q-18).

At q=6, K=4/3 and W=9/4. The bound 12L-4r=12q-40 is not substituted for
the actual degree. This is an unbounded analytic witness, not an enumerated
sample promoted to an infinite result.

### 12.3 What is still unproved

Matching size separates C5 from C7, but cannot separate these two C5
classes. Their eight incidences belong to one complete old-row account.
However the shared roots 7 and 4 are INACTIVE under the present T choice
9,10, and 9,10 are matched in this witness. Thus it proves neither an
overload of the current T rule nor a conflict forced by every possible U
allocation. It gives no deficient full-I cut and no permanent counterexample.

The first concrete next obligation is to classify the larger graph's full
actual supports, original selectors, residual covers and C5 pool/repair
overlap, then choose and prove a simultaneous legal allocation across those
same-layer support classes with complete K/W and every unchanged inverse.
No particular current recipe is declared impossible.

The original-K<1 rows, k=3 layers, other negative source classes, general F,
and nonempty residual-path interactions also remain outside this theorem.
The arbitrary-n symmetric 0/1 permanent inequality remains OPEN.
