# ROUND36 exploratory result: a real three-pool cap-cut failure and complete repair

Role: exploratory drafter, not an independent verifier of the parent draft.
Base read: `a97010718ab3c9b8600b41ffe8529f49418384ef`.
Definitions read: ROUND21, ROUND25, ROUND27 and ROUND35 §§7–9.
No Lean/Lake/CI run. No Git ref or issue mutation by this agent.

## 1. Exact graph; an unbounded spectator extension

The nine core vertices are

\[
v,A,B,a_1,b_1,a_2,b_2,a_3,b_3.
\]

On \(\{v,a_i,b_i:1\le i\le3\}\), include exactly
\(va_i,a_ib_i\) for all i, and all three edges of the triangle on
\(b_1,b_2,b_3\). Join each of A and B to every other core vertex,
including the edge AB. No other core edges are included.

Add two disjoint induced C4 supports \(E_1,E_2\), and an even number
\(r\ge4\) of disjoint induced odd satellites \(S_1,\ldots,S_r\), of
arbitrary odd lengths at least five. Join each added cycle to v by
one edge, to one fixed vertex of that cycle. There are no other edges.
Thus F is connected. Order all nine core vertices before every satellite,
and take v first. The graph order is

\[
n=17+\sum_{h=1}^r |S_h|.
\]

The diagnostic uses \(r=4\) and four C5 satellites, so \(n=37\).
The proof below works for every stated r and satellite length. The
spectators are not an enumeration parameter in the program.

Write \(p_i=\{a_i,b_i\}\), \(M_0=\{p_1,p_2,p_3\}\), and

\[
U_{ij}=(v,a_i,b_i,b_j,a_j),\qquad i<j.
\]

These are precisely the induced core odd cycles of length at least five.
Indeed, a core cycle containing A or B has a chord if its length is at
least five. A core cycle avoiding the two hubs and avoiding v is confined
to the b-triangle with attached leaves. A cycle through v goes through
two a-vertices; inserting the third b-vertex creates the chord between
the first and last b-vertices. Thus the only induced long odd cycles are
the three displayed C5s. The single connecting edges are bridges and
belong to no cycle.

Every ROUND25 source must therefore use all satellites and exactly one
\(U_{ij}\). If k is the complementary index, its remaining core support
is \(\{A,B,a_k,b_k\}\), which is K4 and must carry one of its six actual
directed Hamilton C4 tours. E1 and E2 each retain one of two directions.
All selected odd supports have length at least five, and U is the
lexicographically least selected support. No ambient triangle restriction
is used.

For fixed E1/E2 and satellite directions, there are 18 zero-domino groups:
three supports, six actual K4 tours each. Each group has two actual
zero-domino rows and five actual root targets. There are 90 pool columns.
Distinct supports cannot share a pool column because root plus all
matching endpoints recovers U. Reversal of every retained cycle remains
a visible identity. The full direction factor is \(4\cdot2^r\).

## 2. The only qualified I rows entering a changed column

For every actual pool column, a core root has at most one F-neighbor in
either E1 or E2. These cycles cannot be the new even cycle in an I inverse.
Only the displayed core C4 can be consumed. Its inverse normalization is

\[
\Phi(E_t)=3\cdot\frac23=2,\qquad w=\frac1{4\cdot3\cdot2}=\frac1{24}.
\]

Every formal inverse has an old triangle C, three matching pairs, E1/E2,
and all r satellites. Each satellite has at most one F-edge to the
matching, hence contributes zero to both the actual I degree and K.
Writing \(r_C=e_G(C,V(M))\), the original ROUND21 gate is exactly

\[
K=\frac{\max(0,3-r_C/3)}2.
\]

For each fixed spectator context, define the following eight actual rows:

* \(s_v^\pm\): the two directions of \((v,A,B)\), matching M0;
* \(s_i^\pm\), i=1,2,3: the two directions of \((b_i,A,B)\), matching
  \(M_i=\{\{v,a_i\},p_j,p_k\}\), where \(\{i,j,k\}=\{1,2,3\}\).

All have \(r_C=3\), K=1, and actual I mass W=1. In each row, the two
hub vertices are F-complete to the six matching vertices, while the
third triangle vertex has exactly three matching neighbors, one in
each pair. Releasing that third vertex gives 12 outputs; releasing A
or B gives six outputs each. Thus D=24 and W=24w=1. Other odd channels
have no operation, so this is the full row rather than one channel.

Here is a complete pool inverse classification. In a group Uij, write
\(k\notin\{i,j\}\). A core tour has AB as an edge if and only if it has
\(a_kb_k\) as an edge; four of the six directed tours do so.

| Actual root | AB in tour? | Formal triangle types, two old directions each | Original r_C and K |
|---|---:|---|---|
| v | yes | (v,A,B); one (v,hub,a_k) | 3 and 1; 7 and 1/3 |
| v | no | two (v,hub,a_k) | 7 and 1/3 each |
| a_i or a_j | yes | (a_i,A,B) or (a_j,A,B) | 4 and 5/6 |
| a_i or a_j | no | none | — |
| b_i or b_j | yes | (b_i,A,B); one (b_i,hub,b_k), or the j version | 3 and 1; 6 and 1/2 |
| b_i or b_j | no | two (b_i,hub,b_k), or the j version | 6 and 1/2 each |

The r_C counts use G-edges, namely missing F cross-edges. Only the
eight displayed rows qualify. In particular, an actual row with K=5/6
is excluded even if an unrelated calculation could give it a large
actual degree. Every original gate is retained.

In the 90 pool columns, 36 have exact original qualified I load 2w=1/12
and 54 have load zero. Each special row s_v has 12 pool edges, while
each s_i has eight. This already implies that the two new rows can be
added directly with weight 1/5 per edge, without changing any old row:
the largest resulting pool load is \(1/12+2/5=29/60\). This direct
certificate is deliberately acknowledged; this graph is not a failure
of the unrestricted joint Hall criterion or a newly deficient group.

## 3. A genuine failure of the fixed ROUND35 missing-block cap strategy

Fix one orientation s_v, and let C be the union of all 90 pool columns
in its spectator context, or the full pool union across all contexts.
There are exactly 12 legal collision edges from s_v. Root v and any
borrowed pair p_i leave Ujk, an induced C5 with the required alternating
matching and selector. Both cross-pairings are legal, each has two
resulting even-cycle directions. Root A or B has four F-neighbors among
the remaining four matching vertices, so none of its targets is a
ROUND25 column.

Consequently

\[
W(s_v)=1,\quad L_{s_v}=12w=\frac12,\quad
\delta_{s_v}=L_{s_v}-(W(s_v)-1)=\frac12.
\]

There are exactly 12 legal outside I edges from this row. Each has root
A or B, which is F-adjacent to all four vertices of its newly created
C4. The actual C4 adjacency word is 1111: every borrowed block is
structurally usable and there is no missing-block resource. The two
spectator C4s have no I inverse at the root. Therefore the edge increment
cap supplied specifically by ROUND35 §7 is zero on every outside edge.

For the old-row subset \(Y=\{s_v\}\), the fixed-cap version of (35.22)
has

\[
\sum_{s\in Y}\delta_s=\frac12>0
=\sum_{t\notin C}\min\{r_t,\sum_{s\in Y}c_{st}\}.
\]

This is a real F and a real subset of actual rows. It is a failure of
the pre-clear strategy with the stated missing-block caps. It is not
a failure of (35.22) with every conceivable safe choice of edge caps,
and certainly is not an unrestricted joint Hall failure. The actual
outside columns have substantial residual capacity; the missing-block
lemma supplies only one sufficient certificate for using that capacity.

## 4. Full simultaneous repair, including a shared actual target

Start by truncating every qualified I row proportionally to total one.
The eight affected rows already have W=1 and do not change. Every other
I edge is no larger than the original ROUND21 weight. Each actual row is
present once, regardless of how many pool groups it touches.

Do the following for every spectator context, and for both orientations
of each displayed old triangle:

1. Delete all pool edges of the eight rows. These are all qualified old
   I entries in the pool, by §2.
2. For s_v, increase each of its 12 outside edges by w. The lost mass
   and recovered mass are both 12w=1/2.
3. For each s_i, increase each of its 16 outside edges by w/2. The lost
   and recovered mass are both 8w=1/3.
4. Put weight 1/5 from each actual zero-domino source direction to each
   of its five pool columns. Every pool column now has load exactly 2/5.

The eight old rows all remain exactly one. No row-surplus budget is
spent, and no withdrawn mass is also counted as surplus.

All outside targets fall into three structural types. Their full
qualification inventory follows by the same inverse reconstruction;
no E1/E2 inverse is possible at any such root.

| Type | Actual target description | Number per context | Qualified old ancestors | Original load | Added load | Final load |
|---|---|---:|---|---:|---:|---:|
| X | root A (or B), C4 `(v,a_i,b_i,B)` (or swap hubs), remaining p_j,p_k | 12 | s_v^± and s_i^± | 4w | 3w | 7/24 |
| Y | root A (or B), C4 `(b_i,b_j,a_j,B)` (or swap hubs), i≠j | 24 | s_i^± | 2w | w | 1/8 |
| Z | root b_i, one of four actual C4 tours on A,B,v,a_i containing AB and va_i | 12 | s_i^± | 2w | w | 1/8 |

Types X and Y have eight formal I inverse identities; type Z has four.
For X, the other four identities have K=1/3. For Y, the other six
identities have K=5/6,1/2,1/3, two each. For Z, the other two have K=1/3.
Thus the table includes every qualified baseline ancestor, not only the
rows whose changes were initially proposed.

Type X is a literal shared actual target. The same directed column
receives added mass from s_v^±, whose deletions meet all three different
induced C5 supports, and from s_i^±, whose deletions meet two of them.
Its added mass is counted once as

\[
2w+2(w/2)=3w=1/8,
\]

and its complete final load is

\[
4w+3w=7w=7/24<1.
\]

It is not replicated as a private output for each originating pool.
The six other unchanged source classes at formal inverse slots are
excluded by the original K gate, rather than silently discarded.

No outside target is a ROUND25 column. At root A/B the reconstructed
support has root degree four; at root b_i in type Z the reconstructed
five-vertex support contains the b-triangle, hence is not an induced
chordless C5. Other admitted source layers are excluded as in ROUND35:
at least four odd cycles are retained; the existing triangle-split layer
has no retained long even cycle; nonempty-path outputs have a different
path length; and connected F excludes the independent-component rule.
This certificate concerns the stated ROUND21/ROUND25 union, not all
negative sources on these graphs.

Different spectator directions cannot collide because the target keeps
all those actual directed cycles. This proves the construction for all
\(4\cdot2^r\) contexts without treating reversal as equivalent. The
satellite lengths and even r are unrestricted as stated in §1, so the
family is unbounded. No finite computation is used to infer this fact.

## 5. Why the proposed V-H identity is not unused capacity

Fix any actual odd C of length L and matching pair p. Let V be the
number of legal F/F cross-pairing patterns over all roots of C, and H
the number of G/G cross-pairing patterns. These counts omit the two
resulting even-cycle directions. For each cross-pairing,

\[
xy-(1-x)(1-y)=x+y-1.
\]

There are 2L patterns and each F cross-edge between C and p occurs
twice, so

\[
V-H=2(e_F(C,p)-L).
\]

Actual directed output counts double this identity. In the exceptional
row, every p_i has e_F(C,p_i)=5, V=4 and H=0. Its eight directed outputs
per pair already supply the entire K=W=1 baseline. The identity does
not create another supply of four patterns, and every legal outside
target still has adjacency word 1111 with zero missing-block cap.
The repair uses the actual residual of the complete target column,
not a second expenditure of V-H or of W-1.

## 6. Exploratory routes kept separate from the conclusion

The no-four-consecutive-root-neighbors condition on a retained even
tour implies that every usable inverse block can claim at least one
invalid block. The ROUND35 accounting then yields at least a w/2
increment cap per old inverse edge, hence H_I≤2/3. For pool length
at least seven, H_I+2/L≤1 already. This is a valid direct residual
criterion, not evidence of a necessary cross-pool augmenting step.

A cone-triangle full-clearing estimate must also retain its arithmetic
restriction. With d=3 root neighbors and c collision pairs, its available
root-preserving outside cap in units 4w is 2m−3−c. Full clearing needs
this to be at least c. The coarse count does not prove that for m=4,c=3.
Partial reservation has a smaller demand and is handled separately in
the parent's theorem; no unsupported full-clear claim is made here.

The pre-clear missing-cap counterexample above is genuine even though
the full joint problem on the same graph is easy by direct residual.
It therefore diagnoses the restriction in (35.22) rather than claiming
that the new flow formalism has encountered an unavoidable obstruction.

## 7. Reproducible evidence and proof boundary

Run from the repository root:

```sh
python audit/narayanan01/round36/AUGMENTATION_exception.py
```

The script constructs exactly the specified 37-vertex F, enumerates
only its 90 displayed pool columns and the 48 outside outputs of the
eight explicitly specified rows, and recovers every actual I inverse
at those columns. All comparisons are rational. It checks the original
K gate, complete row output counts, exact collision tests, and actual
shared-column totals. It does not sample general graphs or extrapolate
from graph order.

Observed diagnostic values:

* 8 affected actual rows, each K=W=1;
* 90 pool columns: 54 original loads zero, 36 original loads 1/12;
* 48 outside columns: 36 final loads 1/8, 12 final loads 7/24;
* all 90 pool loads after the full repair: 2/5;
* the missing-cap cut for one s_v orientation: demand 1/2, right side 0;
* the shared type-X column: eight formal inverses, four qualified, final
  load 7/24;
* no qualified inverse at any changed column outside the eight specified
  actual rows.

The unbounded result is the analytic construction and inventory above;
the finite script is a diagnostic. General F, arbitrary non-cone
boundary rows, k=3 shared traffic, nonempty residual paths outside
earlier conditional domains, and the main arbitrary-n inequality remain
open. The family also already satisfies a direct unmodified-I residual
certificate, so this report does not claim a new source-domain separation
from every earlier ROUND30 success-group rule.
