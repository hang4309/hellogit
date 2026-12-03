# ROUND40 author derivation: a paired-clique interface with two occupied repair channels

Author note, not an independent verification. Starting source is research
HEAD `c8f93757e0701681de8bf0407746680a8428fd46`. The scope is the
original-qualified ROUND21 I source union with **all** ROUND25 sources
on the graph family below. The main inequality for arbitrary F remains open.

## 1. Actual graph and all eligible odd supports

Let q be any even integer at least28. Retain the ROUND39 U=C7, seven
Kq blocks B_i with marked y_i seeing only u_i in U, ordinary block
vertices seeing all U, and four C5 satellites singly bridged to u0.
Choose two ordinary interface vertices in each of B0 and B1, denoted
I0 and I1. Add every edge from I0 to B1 and every edge from I1 to B0.
There are 4q−4 new edges, linear in q. All other interblock edges stay
absent. These edges form a genuinely connected two-block component;
the argument does not reuse the seven-disconnected-block result.

The four interface vertices form a clique joined to all vertices of
B0∪B1. Removing this separator leaves two disjoint cliques. Thus the
induced graph on B0∪B1 is chordal. Each marked vertex is still
simplicial: for y0 its neighborhood is (B0−y0)∪I1∪{u0}, a clique;
the formula with indices exchanged holds for y1, and the other five
marks are unchanged. No mark belongs to an induced cycle of length≥4.

After removing the marks, every remaining block vertex sees every U
vertex. An induced cycle with no U lies in one chordal block component.
With exactly one U, that U would meet all other vertices, so length≥4
is impossible. With exactly two U, each block vertex must have those
two as its cycle neighbors, giving length≤4. With at least three U,
any block vertex has a chord. A cycle entirely in U is U itself.
Satellite bridges lie on no cycle. Consequently the only induced odd
supports of length≥5 are U and the four satellites.

Every R25 source uses all five supports, and its original sorted-label
selector is U. Its remaining vertices admit **any actual directed even
cover** inside the six block components: B0∪B1 and B2,…,B6. Mixed
cycles between B0 and B1 are fully included. All actual directions of
every cycle are included, with reversal separate.

## 2. Original K, complete normalization, and low cycle count

Write e for the number of actual even cycles in a pool column. Then
e≥6. Every inverse chooses one actual cycle R of length a, an adjacent
borrowed pair p, and one of the two old directions; its old operated
cycle C has L=a−1, contains one U vertex v and otherwise block
vertices, and its matching is D_v∪{p}. Each satellite has at most one
F edge to this matching, so its positive-part K and its **entire actual
I degree** are both zero. Thus

\[
K(s)=\frac{(4-r_C/L)_+}{\Phi(E_t)},\quad
w_C=\frac1{4L\Phi(E_t)},\quad W_s=D_sw_C,\quad f_{st}=w_C/W_s.
\]

The last formula only applies to original-qualified rows, K≥1; then
W≥K≥1. Complete W includes every old root, borrowed pair, legal
cross pattern and both output directions. It is calculated once.

If e≥8, Phi(E_t)>e/2≥4, hence every inverse has K<1. Those pool
columns receive no original-qualified I flow. All withdrawals occur
at e=6 or7, independently of cycle lengths, tours or mixed partitions.

## 3. Every qualified pool row has four legal different-root exits

Here is a simple deterministic choice that is valid on the paired
family. Let d be the number of marks in C. The root v misses at least
four matching endpoints; each retained mark misses at least five of
the six D_v endpoints. Their contributions are on different old
vertices, so r_C≥4+5d. Original K≥1 and Phi>3 imply

\[
r_C\le(4-\Phi)L<L.
\]

Treat v and the d marks as exceptional positions. If C had no three
consecutive ordinary block vertices, each ordinary run would have
length≤2, so L≤3(d+1). But
L>4+5d>3(d+1), a contradiction. Therefore choose the least ordinary
block vertex z whose two cyclic neighbors are ordinary, and choose
the least pair a∈D_v. Both neighbors are F-complete to U, so both
patterns and both output directions are legal: four distinct actual
I outputs.

Every such target releases z outside U. Since all R25 sources select
U, none is in **any** R25 pool. Equivalently z retains at least four
U neighbors in its matching, so its recovered root degree is not two.
This is an actual selector/exact-support exclusion, not a fixed-cap
test. The two old source directions remain distinct; the same four
chosen targets can be shared by their restoration.

An incident old row has at most four pool outputs. Indeed the only
possible pool release is its unique U vertex v, and the only possible
borrowed pair is its unique non-U pair p. A mixed tour can make one
of the two patterns illegal; the upper bound four still holds. Do not
count those possible different directed-tour groups as different old
row allowances.

## 4. Shared actual-column certificate, with multiple occupied channels

For every actual replacement column t and its actual even cycle R,
put

\[
B_R=2|R|w_R=\frac{|R|/[2(|R|-1)]}{\Phi(E_t)},\qquad
L_R=\sum_{\substack{s\text{ qualified}\text{inverse through }R}} f_{st}.
\]

There are at most2|R| actual incoming directions, each f≤w_R, so
L_R≤B_R. If every selected increased actual edge in channel R is
allocated at most hw_R, h=2/7, then its total increment is at most
hB_R. This is one bound for all source rows, directions and pools
sharing the actual column and actual cycle R; it is not a private
per-row allowance.

Let J be the block component containing the released z. The new
mixed cycle lies in J∪U. Each of the other five block components has
at least one retained pure even cycle. Root z has no neighbor in those
components, so their inverse block counts are zero. Since the column
has e≤7, at most two actual cycles can have any usable inverse channel.
They can both have positive qualified normalized traffic, as §6 shows.

Every even cycle has Phi contribution at most2/3 and at least1/2.
Writing Phi_A for the sum over potentially active channels and Phi_0
over the five or more rigorously inactive cycles,

\[
\Phi_A\le4/3,\quad\Phi_0\ge5/2,\quad
\sum_{R\in A}B_R=\frac{\Phi_A}{\Phi_A+\Phi_0}\le\frac8{23}.
\]

Therefore the **complete unchanged baseline plus every simultaneous
increment**, including all competing other inverse channels, obeys

\[
\boxed{\sum_R L_R+\sum_{s\to t}\Delta_{st}
\le(1+h)\sum_{R\in A}B_R\le\frac{72}{161}<1.}
\]

This uses neither the old1/7 bound nor a missing block in the mixed
cycle. The mixed channel in the witness is all-one and has no invalid
borrow block. The reserve is explicitly the sum of true channel
budgets left after all active baseline and increases are charged.

Equivalently, since sum_R B_R=1, the inequality proves directly that
all increases fit sum_R(B_R−L_R). No separate resource is assigned to
a source row, and no unnormalized excess W−1 is counted a second time.

## 5. Complete simultaneous flow on all actual groups

Insert each R25 group once with h=2/7 per actual pool column and1/7
from each of the two actual new source directions. At a pool t let H_t
be its complete normalized original-qualified I baseline and set

\[
\delta_t=(H_t+h-1)_+,\qquad
\lambda_t=\begin{cases}\delta_t/H_t&H_t>0,\\0&H_t=0.\end{cases}
\]

Because H_t≤1, 0≤lambda_t≤h. The independent §4 certificate permits
withdrawal lambda_t f_st from every incoming old row. For each actual
old row s sum its losses over all pool outputs once:

\[
\ell_s=\sum_{t\in\mathrm{pools}}\lambda_t f_{st}
\le4h w_C/W_s.
\]

Restore ell_s/4 on each of its four selected different-root outputs.
Each increment is at most h w_C because W_s≥1. At a target, w_C is
exactly that target's w_R for the actual consumed cycle, so §4 applies
simultaneously to every such row. Old row sums remain1. Pool columns
end at min(H_t+h,1). Columns with e≥8 have H_t=0. Outside columns
that receive increases obey72/161; all other columns are unchanged.
Every new actual row sums to1.

This constructs a table for all originally qualified R21 rows and all
R25 rows on every paired-interface graph q even≥28. It includes every
actual mixed even partition and tour, every retained satellite
direction, every actual old direction, and both new source directions.
It proves the unrestricted u=1 cuts for this selected source union by
an explicit legal flow. It does not solve arbitrary F or the main
inequality.

## 6. Genuine group competition and an occupied second inverse channel

For a pure Hamilton cover, one directed Cq in each original block,
every pool ancestor still has C and p inside one original block.
The added interblock edges do not change **any** cross edge used in its
K or full D. Its complete normalized load is exactly the ROUND39
H(q)=A_q+2B_q+4C_q. Therefore every pure Hamilton group's direct
residual is7(1−H(q))<7/8<2. This is group failure after complete
normalization, not merely a single overloaded column.

Likewise rootv=u_i with old cyclic neighbor y_i still has no legal
same-root outside pattern. At q28 it has K=W=1. The new interface
does not add any missing U edge at y_i, so this genuine obstruction
survives.

The named q28,n223 check labels U=0,…,6, B0=7,…,34, B1=35,…,62,
interfaces I0=(8,9), I1=(36,37). Use B0 tour(7,8,9,10,…,34), and B1
tour(36,38,39,37,35,40,…,62). Other tours are increasing; satellites
have increasing direction.

The selected actual old row has
C=(0,10,11,…,34,7), matching D0∪{(8,9)}. It is a genuine no-exit
K=W=1 row with old cyclic neighbor y0=7. Its least good root is11;
borrow(1,2). One chosen replacement has matching
((3,4),(5,6),(8,9)). Its mixed cycle has56 usable inverse directions,
four original-qualified directions each of flow1/392. Two are the
modified source directions; two are unchanged competing ancestors.
Thus this channel's complete baseline is1/98.

The same actual column's retained pure B1 cycle has one usable
adjacent borrow block, (38,39), and **both** old directions qualify.
One old cycle is (11,37,35,40,…,62,36). Its exact r=6,D=408 and
K=W=51/49, so each direction has flow1/408, giving baseline1/204.
The five other inverse channels have no usable block. Hence

\[
H_{\rm outside}=\frac1{98}+\frac1{204}=\frac{151}{9996}.
\]

The root word on the mixed cycle is all ones. Its full baseline cannot
be dropped merely because a second channel was just introduced.
Both actual positive-flow channels and all unchanged qualified rows
are included in the diagnostic inventory.

The exact pure load, group direct residual, simultaneous increase and
final replacement-column load are

\[
H=\frac{246836864497}{266393782200},\quad
7(1-H)=\frac{19556917703}{38056254600},
\]
\[
\Delta=\frac{56555591497}{48380025441412},\quad
H_{\rm outside}+\Delta=
\frac{20078350852697}{1233690648756006}<\frac{72}{161}.
\]

This is a real repair of the obstructed rows in the presence of a
second occupied qualified inverse channel. The second channel is
not only formally reversible.

## 7. Computation scope and first remaining limitation

`INTERFACE_diagnostic.py` adapts the original ROUND39 author's basic
canonical-cycle/profile/inverse helpers; it is an author diagnostic,
not independent code. It checks one q28 graph, the entire actual
inverse inventory of one pure pool, the entire inverse inventory of
the named two-channel column, and two genuine mixed even covers
(six cycles with one C56; seven cycles with mixed C4 and C52).
The mixed controls have270 and20 qualified actual directions,
respectively, and every such row passes the different-root test.
This bounded computation is not the all-q/all-tour proof, which is
given in §§1–5. No graph-order search or mechanical scaling was used.

The strict boundary of this proof is its independently verified
component budget. If the released root can support enough occupied
inverse cycles that the active-budget ratio exceeds1/(1+h), the
uniform h w_R cap proof is insufficient. It does not show a true
deficient all-legal Hall cut. The first further obligation is a joint
budget using actual L_R and actual common withdrawals, or a real
relay, on those more connected targets. General F and all other
previously open source classes remain open.

Lean, Lake and CI are not run by this author note. No compiled
statement is claimed.
