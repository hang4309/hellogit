# Narayanan round 59: ordinary C4 plus actual directed C20, complete shared capacity

Date: 2026-12-05 (UTC+8). Research branch only.

The fixed conjecture is unchanged: for every n>=1 and every simple
undirected graph G with symmetric 0/1 weights,
    per(I+Adj(G)) >= H(G),
where H counts directed Hamilton vertex permutations, reversals
separately, with no closing-edge requirement, and F is the complement.
**The arbitrary-n conjecture remains OPEN.**

## 1. Result and exact source profile

**Theorem 59.1 (ordinary C4 plus one actual directed C20).** On the exact
R50+x graph, with the unchanged R50/R51 source selector, original K>=1
gate, complete W normalization, R51 allocations, R55 shared
deletion-matching budget, and inherited R52 short-row repair, the
complete actual source union with residual even profile {4,20} is
simultaneously repairable. The C4 is an actual directed 4-cycle wholly
in O; it is NOT claimed induced, since O is a clique. The C20 is an
actual directed 20-cycle. All actual supports, matching pairs, tours,
partitions, directions, originally qualified old rows and complete W
values are retained.

At ordinary-root receivers the complete repaired column is at most
    1961/2142 < 1,
with margin 181/2142. The inherited short-row repair remains on
core-singleton receivers and retains its own complete four-slot
reserve. Thus this closes the auxiliary {4,20} source profile, not
the arbitrary-graph conjecture.

## 2. Correct the e=20 support-collision premise

The R50-only statement "the unique dual-active pair is T10/V10" is
FALSE after adding x. R51 explicitly admits the two new actual induced
core C5 supports
    X1=(4,5,x,10,9),
    X2=(5,7,9,10,x),
where x is core vertex 11. Their new-source allocation is uniform
over all five roots. The old four supports retain their R50 root sets:
    T: {9,10}; U: {9,10}; V: {7,9,10}; W: {6,8}.

For m=3 the selected support has length five; a C7 requires m=4 and
is impossible. On the fixed twelve-core F graph, the six induced
core C5 supports are exactly T,U,V,W,X1,X2. The R49/R51 selector
continues to select the one actual core support in each actual
vertex-disjoint source cover; an induced cycle that is not in that
actual cover is not a competing selector choice.

For a fixed old matching M of three disjoint core-core F edges, an
actual pool candidate is determined by:
- an allowed root v of one of those six selected support types;
- D=U\{v}, which must be exactly two pairs of M;
- the third pair p in M, disjoint from U;
- the third pair p is the remaining pair of M. R36 allows root
  matching degree d=2,3,4; in particular a d=2 candidate has zero
  root-neighbors in p and must NOT be discarded.

A complete exact enumeration of all 455 three-edge matchings on the
twelve fixed core vertices gives the following two separate counts:
    support/root candidate count:
      339 matchings with zero candidates,
      106 matchings with one candidate,
       10 matchings with two candidates;
    distinct active deletion-matching count:
      339 matchings with zero D,
      112 matchings with one D,
        4 matchings with two D,
        0 matchings with three or more D.
Six of the ten two-candidate matchings have both candidates using
the SAME D; R55's sum over all roots for that D pays them once.
Thus every actual old row has at most two distinct active D, even
after including the d=2 type-zero roots of X1/X2. The four possible
dual-D matching patterns are:

| Old matching M | First active support/root; D; borrowed p | Second active support/root; D; borrowed p |
| --- | --- | --- |
| {08,56,79} | T10; {08,79}; 56 | V10; {56,79}; 08 |
| {08,5x,79} | T10; {08,79}; 5x | X2 at 10; {5x,79}; 08 |
| {5x,78,9-10} | W6; {78,9-10}; 5x | X1 at 4; {5x,9-10}; 78 |
| {45,78,9-10} | W6; {78,9-10}; 45 | X1 at x; {45,9-10}; 78 |

Therefore the old T10/V10 pair is one real case, not the unique case.
The new-support dual cases are not removed by R51's shifted-root
exclusion: that exclusion concerns an operated Q containing adjacent
10,x. The witnesses below include x in the old matching or place x
on Q without making it adjacent to 10.

The four dual-D cases are not formal signatures only. The following
four actual {4,20} old rows all have Q length 19, six core vertices,
thirteen ordinary vertices, two actual Q-neighbors ordinary at each
active root, and original K=W>1:

| Dual pattern | r | J | D_I | Original K=complete W | beta_Q | f=beta_Q/W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| T10/V10 | 27 | 0 | 120 | 45/34 | 3/272 | 1/120 |
| T10/X2 | 26 | 0 | 124 | 93/68 | 3/272 | 1/124 |
| W6/X1 | 27 | 0 | 120 | 45/34 | 3/272 | 1/120 |
| W6/X1 with x-root | 28 | 0 | 116 | 87/68 | 3/272 | 1/116 |

The exact literal Q and M for all four, their actual root-neighbor
lists, root matching degrees (including the d=2 X1 root), and their
two legal patterns/four directed outputs per support are in
audit/narayanan01/round58/check_symbolic.py and its committed JSON output. In particular, the R58 §6.1 T10/V10 witness arithmetic
was wrong for its displayed Q,M: the correct values are r=27,J=0,
D_I=120,K=W=45/34,f=1/120, and its four T10 pool withdrawals total
1/30, not r=31,J=4,D_I=112,K=39/34,W=21/17,f=1/112.

## 3. Universal old-row loss bound

Fix one actual originally qualified old directed row s, with operated
odd Q of length 19, matching M of size m, complete W_s and
    f_s = beta_Q/W_s.
For each complete actual deletion matching D, R55 gives
    sum_v h_D(v) <= 1.
For each fixed borrowed pair and root there are at most four actual
pool outputs (two attachment patterns and two directed outputs), and
the actual withdrawal satisfies rho_t<=h_D(v). Summing the one
combined row loss over every actual pool edge associated with this
complete D gives
    ell_s(D) <= 4 f_s.
No support name, root, direction or pool description creates a
second row account. Since section 2 proves at most two active D,
    ell_s <= 8 f_s.                                    (59.1)
If only one D is active, the sharper ell_s<=4f_s applies.

Let g_s count ONLY ordinary vertices z of Q whose two cyclic
neighbors in Q are both ordinary. Never count core vertices in g_s.
The cyclic-neighborhood bound is
    g_s >= 19 - 3c,
where c is the number of core vertices on Q.

## 4. Every e=20 core-count case and its actual non-pool exits

The old ordinary-root exits at each good root are obtained by borrowing
each of the m actual matching pairs, using both attachment patterns
and both output directions. They are 4m g_s distinct legal exits.
An ordinary singleton root cannot reconstruct an original R25
core-supported pool.

### 4.1 c<=5

Here g_s>=4. The general R55 bound is ell_s<=4m f_s, and there are
4m g_s old exits. Therefore each exit receives at most
    ell_s/(4m g_s) <= f_s/g_s <= f_s/4.                 (59.2)

### 4.2 c=8

The pool deletion D has four core endpoints. Since Q already uses
eight core vertices, D must be the remaining four core vertices.
The third pair p is the unique ordinary-ordinary pair; no other
deletion can be all-core. Q has eleven ordinary vertices. Borrow p
at every ordinary root; both patterns and both directions are legal,
giving 44 distinct non-pool exits. Since ell_s<=4f_s,
    increment per exit <= f_s/11.                      (59.3)

### 4.3 c=7

A positive-loss row has exactly one eligible deletion D. Its third
pair p is either mixed (one core, one ordinary endpoint) or
ordinary-ordinary. If g_s>=1, the 12g_s old exits give
    increment per exit <= 4f_s/(12g_s) <= f_s/3.        (59.4)

If g_s=0, there are twelve ordinary vertices in seven cyclic gaps,
each of length at most two. If a is the number of length-two gaps,
b the number of length-one gaps, and z the number of empty gaps, then
    2a+b=12,  a+b+z=7.
Thus a is either 5 or 6: the only multisets are
    (2,2,2,2,2,1,1),   (2,2,2,2,2,2,0).
In particular there are at least five length-two gaps.

If p is ordinary-ordinary, every one of the twelve ordinary roots
can borrow p, giving 48 distinct outputs and increment <=f_s/12.
If p is mixed, use the ten ordinary vertices in any five length-two
gaps. Each such root z has one core neighbor u and one ordinary
neighbor z'. Borrow p={d,o}, where d is core and o ordinary.
The cross pattern u-o and z'-d is legal because every ordinary
vertex is F-adjacent to every core vertex. Both directed outputs
are distinct for each root, giving 20 exits and
    increment per exit <=4f_s/20=f_s/5.                (59.5)

### 4.4 c=6, m=4

A pool deletion uses three core-core pairs. Q uses six core vertices,
so the six deletion endpoints exhaust the other core vertices and
the fourth pair is the unique ordinary-ordinary pair. Thus there is
only one active D and ell_s<=4f_s. Since g_s>=1, the 4m g_s exits
give increment <=4f_s/16=f_s/4.

### 4.5 c=6, m=3, fewer than three core-core matching pairs

A pool deletion must consist of two core-core pairs. If M has fewer
than three core-core pairs, there is at most one eligible D; its
third pair is mixed or ordinary-ordinary. Here g_s>=1, so the twelve
old exits give increment <=4f_s/12=f_s/3.

### 4.6 c=6, m=3, all three matching pairs core-core

Section 2 proves at most two active D, so ell_s<=8f_s.
If g_s>=2, the 12g_s old exits give increment <=8f_s/24=f_s/3.

If g_s=1, the six cyclic gaps between the six core vertices have
length multiset exactly
    (2,2,2,2,2,3).
Indeed the unique good ordinary root is the middle of the unique
length-three gap; the other five gaps must each have length two.

The twelve old good-root exits are not enough for the 8f_s loss.
The F-core graph is connected. The six Q-core vertices and six
matching-core vertices partition its twelve vertices, so there is
a real F edge u-d crossing this partition. Every Q-core vertex u
is incident to at least one length-two gap, since only one of the
six gaps has length three. Choose a length-two gap incident to u;
let z be its ordinary vertex adjacent to u and z' the other ordinary
vertex in that gap. Let {d,d'} be the actual matching pair containing
d. Borrow that pair and use the actual cross pattern
    u-d,  z'-d'.
Both edges are in F: u-d by the chosen crossing edge, z'-d'
because z' is ordinary. The two directed outputs are legal. Their
singleton root z is ordinary with one core and one ordinary Q-neighbor,
so it is outside the original twelve good-root exits and outside
every R25 pool. Hence there are fourteen distinct exits in total, and
    increment per exit <= 8f_s/14 = 4f_s/7.             (59.6)

The c=6,m=3,g_s=0 case is impossible: six gaps of length at most
two can contain at most twelve ordinary vertices, but Q has thirteen.

Combining all cases, every affected long old row in the actual
{4,20} source union has a legal non-pool exit distribution with
    increment per selected exit <= (4/7) f_s.           (59.7)
Rows with zero pool loss are unchanged. Each changed row is restored
by exactly its one combined loss.

## 5. Complete physical ordinary-column capacity

At one physical ordinary-root receiver retain the entire original
qualified short baseline C and long baseline L, including every actual
inverse direction with its own complete W.

For the short C4 inverse directions, the exact R52 ordinary-receiver
calculation remains
    C = 2/(3m) <= 2/9,  m>=3.                            (59.8)
All eight short directions pass their ORIGINAL gate at e=20 because
A=68/57 and m/A>1. The inherited short-row repair sends no increment
to ordinary-root columns; it arrives only at core-singleton receivers.

For the long C20, there are 20 adjacent blocks and two actual
directions per block, hence at most 40 formal long inverse slots.
We do NOT use the R52 lower bound kappa(20)=63/68 as an admission
test; it is below one. Instead retain only directions that really pass
the original K>=1 gate. For each such direction W_s>=K_s>=1, so its
normalized edge is at most its raw beta_e=1/[4*19*A]=3/272.
Consequently the complete qualified long baseline obeys
    L <= 40*(3/272) = 15/34.                            (59.9)
The looser inherited bound 10/21 is also valid, but unnecessary.

By (59.7), every arriving long increment is at most 4/7 of its
corresponding original long edge, so the total long restoration
satisfies Delta<=4L/7. The complete physical column is therefore
    H+Delta <= C + (1+4/7)L
             <= 2/9 + (11/7)*(15/34)
             = 1961/2142 < 1.                              (59.10)
The exact spare capacity is
    1 - 1961/2142 = 181/2142.

## 6. Inherited short-row repair and source-union compatibility

At e=20,
    A=68/57,  w_4=1/(12A)=19/272.
For a short-row matching size m>=3, the R52 original gate and
edge-weight inequalities remain valid:
    K_short=(m+4)/(3A) >= 133/68 > 1,
    c_short=1/[4(m+4)] <= 1/28 < w_4.
The original R52 short-row repair has at most four actual pool
withdrawals and four actual legal core-singleton exits. Each exit
receives at most c_short. At a physical core-singleton receiver at
most two old directions arrive, so the increment is at most
2w_4, paid from the one actual four-missing-direction reserve
4w_4, leaving at least 2w_4=19/136. The complete S0+SK+SW ledger
from R52 is retained; no slot is duplicated.

The short and long repairs are physically disjoint:
- short-row repairs arrive only at core-singleton receivers;
- the e=20 long-row repairs in sections 4.1--4.6 arrive at
  ordinary-root receivers;
- the ordinary receiver's C bound in (59.8) retains the complete
  unchanged short baseline, while its L bound retains every
  originally qualified long inverse.

Every actual {4,20} source has the same matching-size and actual
even-length profile under the R36 operations. R52 source-union
deduplication is unchanged. Every old row is counted once, every
new directed source row keeps total one, every active pool uses its
own complete H_t and rho_t, and no ordinary-root exit is an R25 pool.
Thus (59.10) and the inherited core-singleton short reserve give one
simultaneous nonnegative unit-row, column-at-most-one table for the
complete actual {4,20} auxiliary source union.

## 7. Formalization and execution boundary

The exact symbolic checker enumerates only the fixed 12-core
three-pair matchings (455 cases), checks the six induced C5 supports
and allowed roots, verifies all three actual dual witnesses, and
recomputes every rational e=20/e=22 bound. It is not a graph-order
sweep. The R59 Lean source had a compile error in the fourteen-exit
restoration lemma: the rewrite targeted (8/14) while the hypothesis
contained ((8f)/14). The source has now been corrected with the exact
identity ((8f)/14=(4/7)f), proved by `ring`, followed by `linarith`.
The corrected source is not called a compiled formalization until the
independent R59 Lean job compiles it and its 27-theorem axiom audit
passes on the exact current commit. The analytic graph/source-union
claims remain outside Lean's formalized scope.

Lean does NOT formalize:
- the R50+x graph embedding and all actual F incidences;
- the R51 actual-cover selector and the fact that the six listed
  C5s exhaust the m=3 selected-support possibilities;
- the R55 graph-derived shared allocation identity;
- the physical identity/disjointness of all ordinary exits;
- the connectivity-to-cross-edge graph argument and its actual
  I-operation reconstruction;
- compatibility of all actual source covers and complete W ledgers;
- the arbitrary-n conjecture.

The R58 checker failure at run 47441921073 was a byte-comparison
failure caused by the stale committed checker/output pair, not a Lean
failure. The checker and output are corrected in this round; the
exact-source R58/R59 CI status is recorded in HANDOFF only after
the actual job and artifact are re-read.

## 8. First remaining boundary: e=18

The {4,20} ordinary-C4 source profile is closed. The next profile is
the actual {4,18} ordinary-C4 source. Its long Q has length 17 and
the universal core-count bound is c<=8, but the c=6,m=3,g=1
ordinary-port argument and the c=7 zero-good-root gap classification
must be redone with only eleven ordinary vertices. Do not extrapolate
the e=20 exit counts: the first unclosed obligation is the actual
e=18 zero-good-root/multiple-D classification and its complete
ordinary-column capacity. No e=18 overload or counterexample is
currently asserted.

The arbitrary-n Narayanan conjecture remains OPEN.
