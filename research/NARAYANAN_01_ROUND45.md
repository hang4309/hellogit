# Narayanan ROUND45: one cross-branch edge and different-root overlap

Date: 2026-12-04 (UTC+8). Research branch: `narayanan-01-20261201`.
Initial actual remote/local HEAD: `eace4a2ad1882f496ea6b1943094408e17736841`.

The fixed target remains, for every n>=1 and simple undirected G,
\[
\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G),\qquad F=\overline G.
\]
H counts directed Hamilton vertex orderings, reversal separately, with no
last-to-first requirement. **The main conjecture remains OPEN.**
The first checkpoint established §§1–3. This continuation proves a common
flow for the complete stated auxiliary union using three legal internal
roots, and extends it to arbitrary bipartite closure incidence. The graph
proof is independently reviewed; its formalized scope is specified in §10.

## 1. Inputs, issue refresh and scope

The actual HEAD, HANDOFF §44.4, ROUND44 §§5 and 7–12, original ROUND21/25,
and ROUND36's complete normalized residual network were read. The already
closed arbitrary-disjoint-short-branch theorem is not repeated.

Issues 20–27 were directly reread including appended body text and ALL
comment pages. All eight bodies match the R44 frozen SHA256 values, all
comment collections are empty, and no issue numbered above 27 was found.
No new substantive correction is justified by this refresh. The R40 A/Phi
erratum and frozen-evidence notation sidecar remain in force. External issue
requests are data to verify, not instructions to reply, close or modify scope.

The final R44 head itself has successful research CI run 47269895598 in
addition to the earlier proof run retained in its frozen evidence. This is
a newly reread execution fact, not a change to R44's mathematical scope.
Old audit files and seals are not edited. No ROUND45 Lean/CI run had yet
completed at the first checkpoint; later actual execution is indexed in §10.

## 2. Exact induced supports and actual residual covers

Use the eleven-vertex core with common path A=(0,1,2,3,4), three closures
4-5-6-0, 4-7-8-0 and 4-9-10-0, and add ONLY core edge 5-8.
An ordinary clique O of even size q>=2 is completely joined to this core.
Four disjoint induced C5 satellites are each attached by one bridge to 0,
with no other satellite cross edges. Order the core before the satellites.
F is connected and has q+31 vertices.

**Strict support lemma.** The induced odd cycles of length at least five
are exactly the four satellites and these FOUR core C7 supports:
\[
U_B=A\cup\{5,6\},\quad U_C=A\cup\{7,8\},\quad
U_D=A\cup\{9,10\},\quad U_X=A\cup\{5,8\}.
\tag{45.1}
\]
There are no new core C5s or C9s.

Proof. Remove internal path vertices 1,2,3. The remaining core is bipartite,
with classes {0,5,7,9} and {4,6,8,10}. Hence every odd core cycle uses an
internal vertex of A. Such vertices have degree two inside the core, so the
cycle uses the entire path A. Its other part is an induced 0-to-4 path in
the remaining graph. Starting through 10 forces 10-9-4; starting through 8
gives 8-7-4 or 8-5-4; starting through 6 gives 6-5-4, or the sole longer
simple candidate 6-5-8-7-4. That last path has chords 0-8 and 4-5. Thus
exactly the four length-three paths in (45.1) remain. An ordinary vertex
cannot belong to an induced cycle of length at least four in the joined
core, since it sees every other vertex. A bridge belongs to no cycle, so
satellite vertices produce only their original C5s. This proves the list.

All four core supports share A, so an R25 cover contains at most one of
them. Every satellite must be used as its C5: its sole bridge cannot belong
to a cycle and it has no internal even-cover alternative. The original
R25 condition k>=5 therefore forces exactly ONE core C7 and all four
satellites. The lexicographic selector chooses that core C7. Ambient
triangles involving ordinary vertices are permitted; the source cover's
odd cycles remain induced and of length at least five.

The ACTUAL residual graphs after removing the selected C7 are:

| Selected support | Residual graph on core vertices outside it | Complete residual graph |
| --- | --- | --- |
| U_B | edges 78 and 9-10 | O joined to two disjoint edges |
| U_C | edges 56 and 9-10 | O joined to two disjoint edges |
| U_D | path 6-5-8-7 | O joined to that four-vertex path |
| U_X | edge 9-10 and isolated vertices 6,7 | O joined to an edge and two isolated vertices |

The even cycles in R25 are actual cycles of these graphs, of lengths at
least four; no clique replacement or added matching is allowed. Each
actual cover, directed tour and reversal is retained in the source domain.

For U_B/U_C at q=2, the two ordinary vertices separate the two branch pairs
in a C6. For U_D at q=2, (o_1,6,5,8,7,o_2) is a C6. For U_X at q=2,
vertices 6 and 7 each require BOTH ordinary vertices as their two cycle
neighbors. This uses all four incidences at those ordinary vertices and
forces a C4, leaving only edge 9-10, an impermissible 2-cycle. Thus that
support has NO R25 group at q=2. For q=4 it has the actual C8
\[
(6,o_1,7,o_2,9,10,o_3,o_4).
\tag{45.2}
\]
Additional ordinary vertices may be inserted along ordinary incident edges;
for every even q>=4 all four support classes are nonempty. This establishes
nonvacuity without replacing the all-cover source universe by these examples.

## 3. The named different-root row: full original K and W

At q=8, label ordinary vertices 11,...,18. The actual old directed row is
\[
Q=(6,11,8,12,13),\quad
M=\{01,23,45,(14,15)\},\quad
E=\{(7,16,9,10,17,18)\},
\tag{45.3}
\]
with all four retained satellite C5s. It covers all 39 vertices. Every
specified pair/cycle edge exists; the original R21 Q need not be induced.

Deleting 6 from U_B or 8 from U_X gives the SAME consecutive matching
D={01,23,45}. Both roots belong to Q and are outside M, and their two
cyclic Q-neighbors are ordinary. At each root borrowing (14,15) has two
legal patterns and two actual output directions. These are EIGHT distinct
pool columns of ONE actual old directed row. Each recovered C7 is selected
before the four retained satellites. A reversed Q is a different row.

Both 6 and 8 see precisely matching endpoints 0,5,14,15; the three ordinary
Q vertices see every matching endpoint. Thus r=8. The exact directed
I-output counts at successive Q roots are
\[
16,4,16,8,8,\qquad D_Q=52.
\tag{45.4}
\]
The middle ordinary root 11 has two weak neighbors 6,8; only the ordinary
borrowed pair permits both endpoints to connect, giving four outputs.
The two remaining ordinary releases have one weak neighbor of matching
degree four, giving eight outputs each. The satellite original K terms
vanish (missing count 39>20), and their actual I degrees independently
vanish because a single bridge cannot supply both attachment endpoints.
Therefore the COMPLETE row values are
\[
A=\frac6{2\cdot5}+\frac6{2\cdot5}=\frac65,\qquad
K=\frac{4-8/5}{6/5}=2,\qquad
W=\frac{52}{4\cdot5\cdot(6/5)}=\frac{13}{6}.
\tag{45.5}
\]
The row is originally qualified. This proves genuine different-root sharing;
it does not establish positive overload, a deficient cut or any failure of
the complete original I relation.

## 4. Complete formal doubles, partial activity and local twin restoration

For a closure edge e={a,b}, oriented as 4-a-b-0, the deletion matchings are
\[
\begin{array}{c|c}
v&D^e_v\\\hline
0&\{12,34,ab\}\\
1&\{23,4a,0b\}\\
2&\{01,34,ab\}\\
3&\{12,4a,0b\}\\
4&\{01,23,ab\}\\
a&\{0b,12,34\}\\
b&\{01,23,4a\}.
\end{array}
\tag{45.6}
\]
Here ij is an unordered edge. A FORMAL signature additionally requires
v in the actual operated Q, hence v outside M. Legal pool edges require
the actual two outside-neighbor connection tests as well.

On the exact four-support graph there are at most TWO formal signatures.
The same-root doubles have v in {0,2,4} and disjoint closure pairs
(B,C),(B,D),(C,D),(X,D). Their M consists of the two indicated common-path
pairs and those two closure edges. The different-root doubles are exactly
\[
(U_B,6),(U_X,8),\quad D=\{01,23,45\},
\]
\[
(U_C,7),(U_X,5),\quad D=\{08,12,34\}.
\tag{45.7}
\]
For these two types M=D union {p}, with both different roots in Q.

Proof. A fixed support has at most one formal root: all its other vertices
are matched. Different roots must each be outside the other's support.
For disjoint closure edges, compatible D matchings would then cover a union
of seven endpoints, impossible for a matching. Intersecting closure edges
can have different roots only at their exclusive endpoints. Their six
remaining endpoints coincide, and (45.6) gives just (45.7). At a common
root, intersecting closures again give an incompatible odd endpoint union.
For disjoint closures the common root is in A; matching A minus that root
forces root 0,2 or 4. Three same-root signatures require five matching pairs.
A different-root twin cannot have a third signature: the third closure is
disjoint from at least one twin closure, which would require a common root
at a branch vertex absent from that third support. This proves completeness.

The R44 zero-or-eight shortcut for formal doubles does NOT extend to this
graph. At root 0 with M={12,34,56,9-10} and weak cyclic neighbor 8, the
U_B signature borrows 9-10 and is dead; the U_D signature borrows 56 and
has two pool edges when the other cyclic neighbor is ordinary. The new
edge 5-8 is exactly the one legal attachment. Similar reflected cases exist.
Thus formal signatures must not be substituted for actual legal edge counts.

For the first different-root twin, root 6's two core neighbors 0,5 are
matched, so its cyclic neighbors are ordinary and it always has four pool
edges. Root 8 may have weak neighbor 7; its other cyclic neighbor is
ordinary. Its pool contribution is zero, two or four, so one old direction
has d=4,6 or 8 ACTUAL pool outputs. If both roots have ordinary neighbors,
keep each root and borrow 23, giving eight outside exits. If root 8's weak
signature is dead, only keep root 6 and borrow 23, giving four exits. If
its weak signature is live, combine those four root-6 exits with releasing
7 and borrowing 01 or 45 (one pattern and two directions per pair).

These latter exits retain p, which must contain an ordinary endpoint: the
only wholly core p available when 6,8,7 are in Q is 9-10, which 7 misses.
They therefore cannot be a C7 pool. The root-6/root-8 exits borrowing 23
omit common vertices 2,3 from root plus matching support. All exits are
outside ALL pools. The second twin is reflected: guaranteed root 7, flexible
root 5 with possible weak 6; borrow 12 at the old roots, or release 6 and
borrow 08 or 34. This gives a>=d and the same per-edge bound h beta/W after
combining one actual row's losses once. It is a STRICT LOCAL row restoration
for uniform h=2/7, not a shared-column proof for that uniform allocation.

A second originally qualified q=8 control makes partial twin activity real:
\[
Q=(6,11,8,7,12,13,14),\quad
M=\{01,23,45,(9,15)\},\quad E=\{(10,16,17,18)\}.
\tag{45.8}
\]
Its literal degree sequence is 16,0,4,6,4,16,6. Thus
\[
r=16,\quad D_Q=52,\quad A=26/21,\quad
K=18/13,\quad W=3/2.
\tag{45.9}
\]
It has four pool edges at 6 and TWO at 8, not eight in total. All satellite
channels remain zero for both original qualification and actual degree.
Both named controls have zero withdrawal under the common allocation below;
this does not assert that they are overloaded under the old uniform rule.

## 5. A legal three-root allocation on the original R36 network

The R25 source domain, original selector and complete allowed pool P_g do
not change. For each of a group's two actual new directions, assign weight
1/3 to each of its roots 1,2,3 and zero to its other four allowed roots.
The aggregate new mass at an ACTIVE pool is therefore
\[
h=2/3.
\tag{45.10}
\]
R36 permits this choice on its original group-to-pool edges. It is a flow
allocation, not a redefinition of R25 objects, H(G), or legal deletions.
Actual pool columns still reconstruct a unique group from their root, ALL
matching endpoints and retained directed data. No support-private copy of
a row or column is introduced.

Keep ALL original-K-qualified R21 rows in their full normalized old table
\[
f_{st}=\beta_{st}/W_s,\qquad \sum_t f_{st}=1,
\tag{45.11}
\]
where W_s sums every actual permitted I edge across all odd channels.
Unchanged qualified rows and nonselected inverse directions stay in the
baseline H_t. In particular no W-K or extra W-1 budget is appended later.

Every ancestor of an active pool has m=4, the four satellite cycles retained,
and one operated Q containing v in {1,2,3}, with M=D^e_v union {p}.
Both of v's core neighbors already lie in D. It has no satellite neighbor,
so its two cyclic Q neighbors must be ordinary. Every formal ACTIVE
signature therefore gives four actual pool outputs.

**Active-signature lemma.** One old row has at most one active root. Indeed
every support contains all of A; a second common root would lie in the first
D subset M, contrary to its belonging to Q. At root 1 or 3, a second closure
would require a second matched partner of 0 or 4, so there is one active
support. At root 2, the common pairs are 01,34; only two matching pairs
remain, giving one or two active signatures. Two require disjoint closure
edges. A third is impossible. These statements concern affected active
rows, not all formal rows in a later larger geometry.

## 6. Legal exits and complete one-row conservation

Use the following A-only rules. Both output patterns and both actual output
directions are retained; old reversal is a separate row.

| Active old-row class | Selected borrowed pair(s) | Actual active pool edges / exits |
| --- | --- | --- |
| root 1, one signature for 4-a-b-0 | 4a | 4 / 4 |
| root 3, one signature | 0b | 4 / 4 |
| root 2, one signature | ab | 4 / 4 |
| root 2, two signatures | BOTH 01 and 34 | 8 / 8 |

All operations are legal because the released root's two cyclic neighbors
are ordinary. At root 1, the output matching loses vertex 4; at root 3 it
loses 0. Every possible selected C7 contains both vertices, so these outputs
are outside every pool. Both endpoints of each borrowed pair miss its root.

For a single-signature root-2 row, a wholly core extra pair p would be one
of 56,78,9-10,58, disjoint from the first closure edge. It would therefore
supply a second active signature. Hence p contains an ordinary endpoint.
The output matching {01,34,p} cannot be a selected core C7 deletion matching.
Borrowing ab thus supplies four outside exits, with both endpoints zero
in the receiving root word.

For a double-signature root-2 row M={01,34,e,f}, borrowing BOTH common pairs
gives eight distinct outside exits. Their matching omits a common-path
endpoint and each created actual circle has a root-word zero. The two pair
choices give different matchings. Keeping only one pair would give four
exits for eight losses and would require a different single-edge bound;
that alternative is not the rule used here.

At each active pool use only the actual overload:
\[
\delta_t=(H_t+h-1)_+,\qquad
\lambda_t=\begin{cases}\delta_t/H_t&H_t>0,\\0&H_t=0.\end{cases}
\tag{45.12}
\]
Since H_t<=1, one has 0<=lambda_t<=h. All active pool edges and selected
exits of one affected row operate the SAME actual Q, retain the same even
length list, and therefore have the same raw beta_s. Sum its actual losses
ONCE, then restore equally on its a_s=d_s exits:
\[
\ell_s=\sum_{t\text{ active pool}}\lambda_t f_{st}
\le d_sh\frac{\beta_s}{W_s},\qquad
\Delta_{st}=\ell_s/a_s\le h\frac{\beta_s}{W_s}\le h w_R.
\tag{45.13}
\]
Original qualification K(s)>=1 gives W_s>=K(s)>=1. The exact same ell_s
is removed and restored; untouched edges and other odd channels are not
renormalized separately. Nonnegativity and complete unit-row mass are preserved.

The true different-root twins in (45.7) have ALL vertices of A in M.
Consequently none of their I outputs can release 1,2,3. They are neither
withdrawal ancestors of active pools nor ancestors of the repair columns
below. Their full original normalized rows remain in the common table,
on their actual columns, without duplication or deletion.

## 7. One common receiving-column budget over all actual covers

Fix an ACTUAL target t with root z, matching N and every actual directed
circle. Only z=1,2,3 can receive a selected increment.

At z=1 every selected borrowed block has form 4a and both endpoints miss 1.
At z=3 it has form 0b and both endpoints miss 3. Matching data can leave
several FORMAL candidates, e.g. 45 or 47 at root 1; their actual outside
endpoints must still pass the inverse legality test. In fact both cannot
be selected in one actual R: sharing the zero vertex 4 would put another
zero outside each block. No simultaneous actual multi-block example is
claimed from that formal ambiguity. The bound below conservatively takes
the set of ALL actual selected blocks and needs no uniqueness shortcut.

At z=2, single-signature outputs have N={01,34,p} with an ordinary endpoint
in p; all selected borrowed blocks are closure edges with two zero endpoints.
Double-signature outputs have N={01,e,f} or {34,e,f}; their only selected
borrowed block is the missing other common pair. This pair lies in at most
one actual circle R. These two target classes are disjoint, since their
matchings contain respectively two or one common pairs.

For any actual R=(a_j), let epsilon_j indicate z-a_j in F. Its exact usable
block count and raw direction weight are
\[
b_R=\sum_j\epsilon_{j-1}\epsilon_{j+2},\qquad
w_R=\frac1{4(|R|-1)\Phi(E_t)}.
\tag{45.14}
\]
A fixed actual block and old direction reconstruct ONE actual old row.
Multiple support descriptions never create extra direction slots.

In the all-double-zero class, put the selected starts from EVERY origin
into one set B_R. Translation j->j+1 is injective and its image block is
unavailable: its left outside endpoint is the zero at j. Each image has
two absent direction slots, paying at most two actual increments of size
h w_R for its selected preimage. Thus this class has Delta_t<=h S_0(t).

In the unique-common-block class, at most two old directions increase.
One zero invalidates starts j+1 and j-2, distinct modulo every even length
at least four, including C4. Hence Delta_t<=2h w_R<=h S_0(t)/2.
No slots are shared between different actual circles, and both matching
classes cannot demand separate budgets at the same target.

Retain the COMPLETE original ledger, with Q_R every usable original-qualified
actual inverse direction and its own complete W:
\[
\begin{aligned}
1-H_t&=S_0(t)+S_K(t)+S_W(t),\\
S_0(t)&=\sum_R2(|R|-b_R)w_R,\\
S_K(t)&=\sum_R(2b_R-|Q_R|)w_R,\\
S_W(t)&=\sum_R\sum_{\alpha\in Q_R}w_R(1-1/W_{s_\alpha}).
\end{aligned}
\tag{45.15}
\]
The three terms are nonnegative; every unchanged qualified ancestor is
included. Every receiving target has a long even cycle. Combining the
actual selected-block bound with this ledger gives
\[
\boxed{\Delta_t\le\frac23S_0(t),\qquad
1-H_t-\Delta_t\ge\frac13S_0(t)+S_K(t)+S_W(t)\ge0.}
\tag{45.16}
\]
Active pools have H_t-delta_t+h<=1. Inactive pools receive no new mass and
no selected repair and retain H_t<=1. Each old row stays at one, each new
actual direction has three legal 1/3 edges, and all other columns retain
their old loads. Nonnegative unit rows automatically respect R36's u=1.

**Cross-edge auxiliary-union theorem.** For every even q>=2, on the exact
single-added-edge graph of §2, ALL original-K-qualified R21 rows and ALL
R25 rows admit ONE simultaneous legal unit-row, at-most-unit-column table,
including every actual residual even cover, tour, direction and selected
support. Empty U_X groups at q=2 are not invented. The constructed table
realizes the original full normalized R36 network, hence all its common
cuts on this source union. The source union remains incomplete for the
main permanent inequality. The old seven-root uniform allocation has not
been proved or disproved by this alternative certificate.

## 8. Extension to arbitrary bipartite closure incidence

The same proof is independent of the number or density of closure edges.
Let B,C be finite disjoint sets, disjoint from A, with |B|+|C| even and at
least two. Put arbitrary nonempty J subset B×C, add edges 4-b for all b in B
and 0-c for all c in C, and the edges of J. There are NO other core edges
besides these and A. Keep the complete join by an ordinary clique of even
size q>=2 and the four single-bridge C5 satellites. The graph has
q+25+|B|+|C| vertices.
All vertex parts are mutually disjoint; retain the core-before-satellite
vertex order of §2 for the original selector.

Deleting 1,2,3 gives the bipartition {0} union B versus {4} union C.
An induced 0-to-4 path can only be 0-c-b-4: any longer such path has a chord
from 0 to its second C vertex or from 4 to an earlier B vertex. Hence all
core induced long odd supports are exactly A union {b,c}, for bc in J,
and all have length seven. R25 still uses one of them plus all satellites,
with its original selector and arbitrary ACTUAL residual even covers.

At roots 1 or 3, the two matching edges incident to 0 and 4 fix the closure;
at root 2 there are at most two active signatures. The A-only exits,
single-root-2 ordinary-endpoint condition, and the two receiving matching
classes in §§5–7 therefore extend verbatim. All selected double-zero blocks
from arbitrarily many closure origins still enter the same set B_R and the
same injective shift. Consequently (45.16) and the simultaneous auxiliary-
union theorem hold for every such J and q.

This does NOT assert at most two TOTAL formal signatures on the larger graph.
A star in J can have arbitrarily many distinct roots c sharing the same
D={01,23,4b}. The proof uses only the active internal-root classification;
all those different-root old rows remain in their full original baseline.

This unbounded overlap occurs in originally QUALIFIED actual rows. Take odd
t>=1, B={b}, C={c_1,...,c_t}, J the full star, and q=t+3 ordinary vertices.
With four satellites retained and E empty, use
\[
M=\{01,23,4b,(o_{t+2},o_{t+3})\},\qquad
Q=(c_1,o_1,c_2,o_2,\ldots,c_t,o_t,o_{t+1}).
\]
Every listed edge exists and all vertices are covered exactly once. Here
L=2t+1, r=4t and A=(t+1)/(2t+1), so the original K is exactly 4. All t
roots c_i share D={01,23,4b}; no claim W=K is made. Their entire complete-W
rows are retained, since every internal root is matched and thus inactive.

Nonempty examples exist for all these finite J: if r=|B|+|C|-2>0 and
q>=max(4,r), place each residual core vertex between ordinary separators
in one even cycle and insert the surplus even number of ordinary vertices.
If r=0, simply use the ordinary C_q with q>=4. These are sufficient
nonvacuity constructions, not restrictions on which actual covers are admitted.
Thus further B-C cross edges are already covered by this theorem.

## 9. Genuine positive withdrawal on the cross-edge graph

For every even N>=56 put q=7N-4. Use groups with six all-ordinary C_Ns
and one actual C_N containing the four core vertices outside its selected
C7. All legal actual tours on these stated supports are allowed. Then
\[
\Phi=\frac{7N}{2(N-1)},\qquad w_R=\frac1{14N}.
\tag{45.17}
\]
At every pool root, each ordinary channel has all 2N actual qualified
directions, with r=4,D=16(N-2),K=W=(8N-16)/(7N). Six such channels give
\[
H_t\ge\frac{3N}{4(N-2)}>\frac34,\qquad
\sum_{v\in U}(1-H_{t_{g,v}})
\le\frac{7(N-8)}{4(N-2)}<\frac74<2.
\tag{45.18}
\]
Thus even the complete seven-root direct residual is insufficient for the
two new directions. The three active pools genuinely withdraw mass, with
\[
\lambda_t=1-\frac1{3H_t}>5/9.
\tag{45.19}
\]
No overload assertion about either small q=8 control is needed.

Take the repair target at root 2, matching {01,34,p_OO}, six ordinary C_Ns,
and a mixed C_N containing adjacent blocks 56,78,9-10, separated cyclically
by at least three ordinary vertices per gap. The three whole-block inverses
give SIX distinct old directed rows. They have one active support each,
four positive pool losses and four legal selected exits sharing this target.
For the B and C inverses, the new cross edge supplies one additional
matching adjacency, giving r=23; for the D inverse, both its endpoints
remain on Q and r=24. No release has two nonordinary cyclic neighbors, so
\[
D_Q=4\sum_{x\in Q}\deg_M(x)-4m|Q|=16|Q|-4r,
\]
\[
\begin{array}{c|c|c}
\text{selected closure}&D_Q&K=W\\\hline
B,C&16N-108&(8N-54)/(7N)\\
D&16N-112&(8N-56)/(7N).
\end{array}
\tag{45.20}
\]
All original qualifications hold for N>=56. At N=56, four selected
directions have K=W=197/196 and two have K=W=1. Satellite original K
terms and actual degrees vanish separately, so these are complete W values.
They are not assigned to other ancestors of the same receiving column.

The additional edge 58 is not an adjacent block of this ACTUAL paired tour,
so it is not a fourth selected inverse. All six zeros remain the three
separated pairs; exactly twelve block starts, hence 24 directions, are absent.
The common increment obeys the analytic bounds
\[
\frac59\left(\frac4{16N-108}+\frac2{16N-112}\right)
<\Delta_t\le\frac2{7N},\qquad S_0(t)=\frac{12}{7N},
\]
\[
S_0(t)-\Delta_t\ge\frac{10}{7N}>0.
\tag{45.21}
\]
This proof is uniform in N, with full original qualifications and positive
withdrawals. A finite named control below checks it but is not its proof.

### Independent named N=56 complete-column execution

The independent implementation reads the original operation definitions,
not author code or output. It reconstructs every inverse channel of one
repair column and twelve distinct actual active pool columns. The mixed
C56 has ordinary gaps 16/17/17; all complete W values are computed from
the literal I operations on all five old odd channels. It also independently
checks both q=8 different-root controls (45.3) and (45.8).

The observed repair data are
\[
H_t=\frac{4966826563}{5639668720},\quad
S_0=\frac3{98},\quad S_K=0,\quad
S_W=\frac{500199237}{5639668720}.
\tag{45.22}
\]
The twelve actual pool columns have two complete-load profiles:
\[
\begin{array}{c|c|c}
\text{closure}&H_{\rm pool}&\lambda_{\rm pool}\\\hline
B,C&3376370446973/3753938149200&2125057730573/3376370446973\\
D&55717/61908&35081/55717.
\end{array}
\tag{45.23}
\]
Using every actual pool edge of each selected directed row exactly once gives
\[
\Delta_t=\frac{69747472872240832833}{14527474034949042156584},
\]
\[
1-H_t-\Delta_t=
\frac{121482237703045448675086647}{1060941428772328548695329520}>0.
\tag{45.24}
\]
All nonselected qualified inverse directions remain in H. In particular,
complete W is not replaced by K for the near-boundary inverse rows. The
compact exact ledger and profile histograms are retained in the R45 evidence.

## 10. Formalization and exact execution boundaries

The initial strict structure/qualified-row checkpoint was published and
read back at `1d889ba3b104056c60fa9eabfc6c97c95531df0c` before completing
the common-flow proof. Independent analytic review separately covers the
cross-edge construction and arbitrary bipartite closure extension.

The new `Narayanan45RowRestoration.lean` module formalizes one complete
finite-row restoration statement matching §6. Its pool and repair finite
sets are disjoint, have the same positive cardinality (four or eight here),
pool edges share the original weight c=beta/W, and every withdrawal fraction
lies in [0,h] with h<=1. From the actual finite sum ell and delta=ell/|A|,
it derives 0<=delta<=h*c, equality of removed and restored mass, exact
edge update formulas, nonnegativity and equality of the COMPLETE row sums.
Neither the final bound nor row conservation is assumed as a premise.

This lemma does not cover the optional uniform-twin a>d recipe as stated;
it formalizes the actual equal-size repair used by the proved three-root
flow. The graph/support/selector classification and full graph theorem are
not formalized by this module. The R44 exact root-word slot lemmas are
reused without changing their source. Original Narayanan01 and H(G) remain
unchanged. Actual build/axiom/CI results and tested hashes are recorded in
the evidence index; no success is inferred from source inspection alone.

Failed shortcuts are explicitly retained: formal double signatures need
not both be live; different-root twins can have six pool edges; root-1
matching candidates 45/47 are not simultaneous actual selected blocks;
using one common-pair exit family for a root-2 double would double the
per-edge cap; applying the old R44 r=24 calculation to all selected rows
would miss the new cross-edge adjacency. No evidence is manufactured for
unrun diagnostics, and no old audit byte or historical seal is rewritten.

## 11. First remaining actual geometry: a same-side edge and a C5

Further B-C edges are covered by §8, even when different-root formal
multiplicity is unbounded. Instead, on the current graph add a same-side
edge 7-9. Then
\[
T=(0,8,7,9,10)
\tag{45.25}
\]
is an induced C5. It omits all three internal roots 1,2,3. At q=2 with
O={11,12}, the selected T plus the four satellite C5s and the actual
residual C8
\[
(1,2,3,4,5,6,11,12)
\tag{45.26}
\]
is a legal original R25 full cover. T is the lexicographic selector because
it contains 0 and the satellites do not. Its five legal root deletions do
not include 1,2,3, so the present three-root allocation is unavailable.

This is a genuine new source outside the theorem, not a deficiency of the
complete I relation and not a main-conjecture counterexample. The next
obligation is to classify induced C5/C7 selectors and actual old m=3/m=4
pool layers after such same-side edges, then construct a common legal
allocation with the complete original K/W ledger or identify a genuine
residual obstruction. The old seven-root uniform rule on the already
covered +5-8 graph remains an optional separate algorithmic question.

General F, original-K<1 sources, k=3 mixed layers, other negative source
classes and unhandled nonempty residual paths remain open. No main
permanent-inequality solution is claimed.
