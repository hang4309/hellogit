# Narayanan R61 partial result: ordinary actual {4,16}

Date: 2026-12-05 (UTC+8). Research branch only.
The fixed arbitrary-n symmetric 0/1 conjecture remains OPEN.

## 1. Scope and status

The target remains the exact R50+x complement graph, unchanged R50/R51
selector and allocations, every original R21 direction with ORIGINAL
K>=1 and COMPLETE W normalization, both orientations separately, and
actual physical columns. The residual even profile is one actual
ordinary C4 plus one actual directed C16; the old Q has length 15.

This publication records the verified row-family proofs, including the
new exhaustive c=6,m=3,g=0 all-core physical exit certificate in §9.
The conservative ordinary-column calculation is now assembled at 26/27,
subject to the explicitly inherited R50/R51 allocation and R52/R55
shared-loss lemmas. The post-correction CI evidence seal remains pending;
the arbitrary-n conjecture is not proved.

## 2. Shared loss rule retained from R50/R51/R55

For one old directed row write f_s=beta_Q/W_s with its complete original
W_s and original K>=1 gate. For each complete deletion matching D, the
R50/R51 allocation has the shared bound sum_v h_D(v)<=1 recorded in
R55 §5.2. This is the allocation bound for the same fixed core selector
and physical pool reconstruction; the present use does not import the
whole R55 {4,4,e} theorem. A fixed root/borrowed-pair has at most four
actual pool outputs, so one complete D contributes at most 4f_s to
the one combined row loss. Multiple pool descriptions of the same
physical target are counted once.

## 3. Verified c=7,m=3 mixed-pair case

There are six induced core C5 supports U. For each of the 42 pairs
(U,d), with d outside U, the fixed 21-edge core check verifies
\[
N_F^{\rm core}(d)\not\subseteq U.
\]
Equivalently, d has an actual F-neighbor u in CORE\(U union {d}),
which is a Q-core vertex other than the released root.

When g=0, the seven cyclic gaps contain eight ordinary vertices and
each gap has length at most two. Their multiplicity types are
(1,6,0), (2,4,1), (3,2,2), (4,0,3), where entries count gaps of
length 2,1,0. If there are at least two length-two gaps, each supplies
four legal directed exits for the mixed borrowed pair, giving at least
eight. If there is exactly one length-two gap, the other six gaps all
have length one. The Q-core neighbor u of d is incident to a length-one
gap; its ordinary singleton has two core Q-neighbors and the actual
d-u F-edge gives one legal attachment pattern and two orientations.
Together with the four outputs from the unique length-two gap this
gives six distinct non-pool exits. Since this is one complete D,
ell_s<=4f_s, and the worst increment per exit is 2f_s/3.

For an ordinary-ordinary borrowed pair all eight ordinary singleton
roots have both attachment patterns and both orientations, giving
32 exits. If g>0, a gap of length at least three supplies at least
eight mixed-pair exits. These cases are closed under the original
selector and the original K gate.

## 4. Verified m=4, c=5/6 C7-support cases, including C7_5x

The original R54 support/allocation table has FIVE selected C7 supports,
not four:
`C7_56=(0,1,2,3,4,5,6)`,
`C7_58=(0,1,2,3,4,5,8)`,
`C7_5x=(0,1,2,3,4,5,x)`,
`C7_78=(0,1,2,3,4,7,8)`, and
`C7_9t=(0,1,2,3,4,9,10)`, with x=11.
The four old supports have permitted positive roots 1,2,3 and
h=2/3 at each. The omitted fifth support C7_5x has all seven roots
0,1,2,3,4,5,x, each with the actual inherited h=2/7. These are the
R54 §10.3 allocation values, not a newly assumed uniform total budget.

The exact R54 root-to-deletion-matching table for C7_5x is:
| Root | Actual three-edge D | h |
|---:|---|---:|
| 0 | {12,34,5x} | 2/7 |
| 1 | {0x,23,45} | 2/7 |
| 2 | {01,34,5x} | 2/7 |
| 3 | {0x,12,45} | 2/7 |
| 4 | {01,23,5x} | 2/7 |
| 5 | {0x,12,34} | 2/7 |
| x | {01,23,45} | 2/7 |

The fixed-core checker reconstructs each of these deletion sets and
enumerates its perfect matchings from the literal 21 F-edges. Across
all five C7 supports it finds 19 distinct deletion vertex sets, each
with exactly one perfect matching, and 19 distinct matching D values.
No two positive root allocations share a D in this C7 subfamily.
For each D it records its actual prescribed h (2/3 for the four old
supports, 2/7 for C7_5x); the maximum C7-subfamily sum on a D is 2/3.
This is a per-D allocation audit, not an assertion that an uncomputed
global sum_v h_D(v) is harmless.

### C7_5x root-2 regression: an actual four-pool candidate

The newly restored root-2 row has D={01,34,5x}, h=2/7, and borrowed
pair {10,p0}, with p0 ordinary. Use the actual Q-core order
(2,6,7,8,9), with two ordinary vertices in each of its five gaps:
[
Q=(2,o_{0a},o_{0b},6,o_{1a},o_{1b},7,o_{2a},o_{2b},
8,o_{3a},o_{3b},9,o_{4a},o_{4b}).
]
The matching is M={01,34,5x,10p0}. The literal 21-edge core table
gives r=24, J=0, D_I=144. With m=4, e=16 and A=6/5, the complete
row values are K=W=2. Root 2 has matching degree 3 and borrowed-pair
degree 1, satisfying the original R36 incidence condition. Its two
Q-neighbors are ordinary; they attach to {10,p0} in both patterns
and both orientations, giving four distinct actual pool candidates.
The checker verifies these four outputs and the exact arithmetic.
This is a genuine selector/allocation regression for the omitted
C7_5x root. It does NOT assert H>0, rho>0, or positive pool withdrawal.

For m=4 these three deletion pairs exhaust the six core endpoints of D,
leaving one borrowed pair. At c=5 the remaining pair is either mixed
or ordinary-ordinary. With g=0 the five gaps all have length two. A
mixed pair gives four exits per gap, hence at least 20; an ordinary
pair gives 40. If g>0, a gap of length at least three gives at least
eight exits for a mixed pair. At c=6 the remaining pair must be
ordinary-ordinary and all nine ordinary roots give 36 exits. These are
legal non-pool outputs at ordinary singleton roots. Applying the inherited
complete-D loss cap 4f_s gives the corresponding per-exit increments:
- c=5, g=0, mixed pair: at most 4f_s/20=f_s/5;
- c=5, g=0, ordinary-ordinary pair: at most 4f_s/40=f_s/10;
- c=5, g>0, mixed pair: at most 4f_s/8=f_s/2;
- c=6, ordinary-ordinary pair: at most 4f_s/36=f_s/9.
The g>0 mixed case is therefore f_s/2, not f_s/8.

The supplied full regression graph has 12 core vertices, an ordinary
clique of 31 vertices, and four independent C5 satellites (20 vertices),
total 63. The displayed Q and matching are disjoint and use 23 vertices
(12 core plus 11 ordinary). The checker verifies the 63-vertex partition
count, the ordinary C4/C16 cycles inside the ordinary clique, and the
local Q/matching row; it does not reconstruct every satellite bridge or
claim a full-graph source-union proof. The local Lean module is unchanged:
its 23 theorems are scalar identities and conditional capacity
arithmetic, not a proof of the 19 deletion sets or the C7_5x
selector/allocation.

## 5. Verified c=5,m=3 all-core matching subcase

The checker enumerates all 455 three-edge F-matchings and all six
five-core Q sets disjoint from each matching, for 2730 profiles. It
applies the R36 root-degree/borrowed-pair incidence condition and the
original K>=1 gate. There are 588 active profiles, with at most two
distinct D, aggregate h at most 3/2, and each D contributing at most
1. Every active profile has at least 16 distinct legal ordinary exits.
Thus ell_s<=6f_s and the uniform per-exit increment is at most 3f_s/8.
The actual filtered maximum ratio in the checker is 1/4.

For c=5,m=3 with a non-core matching pair there is only one possible
core D. At g=0 the five gaps all have length two; a mixed borrowed pair
gives at least 20 exits and an ordinary-ordinary pair gives 40. If
g>0, a gap of length at least three supplies at least eight exits for
a mixed pair. These cases are also closed under the original K gate.

## 6. Remaining matching-size and core-count classes

The following partition is stated with its actual inherited lemma and
the reason a class is covered or excluded. It is not an extrapolation
from the C6/M3 enumeration.

- **c<=4, any m>=3:** the 15-cycle Q has
  g>=15-3c>=3 ordinary vertices with two ordinary cyclic neighbors.
  R55 §5.2 supplies the shared per-deletion-matching allocation
  sum_v h_D(v)<=1 and the complete old-row loss bound
  ell_s<=4m f_s. Borrow every one of the m actual matching pairs at
  each of the g good roots, both patterns and both directions, for
  4mg distinct ordinary exits. Thus the row increment per selected
  exit is at most ell_s/(4mg)<=f_s/g<=f_s/3. This is the inherited
  R55 lemma being used; the R55 {4,4,e}, e>=28 theorem itself is NOT
  being transplanted to e=16.

- **c=5,m=3, all-core matching:** §5's exact 455-matching / 2,730
  profile checker applies the original R36 root-degree/borrowed-pair
  condition and original K>=1. It finds 588 active profiles, at most
  two distinct D, actual aggregate h<=3/2, at most 4f per D, and at
  least 16 physical ordinary exits. Hence the conservative row loss
  cap is 6f and the per-exit increment is at most 3f/8 (the filtered
  exact maximum in that checker is 1/4).

- **c=5,m=3, a non-core matching pair:** the selected C5 deletion
  requires two core-core pairs, so there is only one eligible D.
  For g=0 all five gaps have length two: a mixed borrowed pair gives
  at least 20 actual ordinary exits, while an ordinary-ordinary pair
  gives 40. For g>0, a gap of length at least three gives at least
  eight mixed-pair exits. Apply the same R55 per-D loss bound 4f;
  these caps are 1/5, 1/10, and at most 1/2 respectively, all below
  2/3.

- **c=6,m=3, fewer than three core-core matching pairs:** a selected
  C5 deletion still needs two core-core pairs, so at most one D is
  active. For g=0 the six cyclic gaps have either three length-two
  and three length-one gaps, or four length-two, one length-one and
  one zero gap. A mixed borrowed pair gives at least 12 actual exits;
  an ordinary pair gives 36. For g>=1, the ordinary-root count gives
  at least 4m g=12 exits. With loss<=4f, the worst cap is f/3.

- **c=7,m=3:** mixed borrowed pairs are covered by §3's 42 actual
  endpoint tests and six-exit minimum; ordinary-ordinary pairs have
  eight ordinary singleton roots and 32 actual outputs. With one D
  and loss<=4f, the mixed cap is 2f/3 and the ordinary cap is f/8.

- **c=8,m=3:** positive pool loss forces the two deletion pairs to
  exhaust the four core vertices outside Q; the third pair is therefore
  ordinary-ordinary. The seven ordinary singleton roots give 28
  distinct outputs. The loss is at most 4f, hence at most f/7 per exit.

- **c>=9,m=3:** no pool is possible. A selected C5 support needs four
  core matching endpoints outside Q, but only 12-c<=3 core vertices
  remain.

- **m=4,c>=7:** no C7 pool is possible. A selected C7 deletion needs
  six core matching endpoints outside Q, but only 12-c<=5 remain.
  The c=5/6 cases, including all five C7 supports and C7_5x, are
  handled in §4.

- **m>=5,c>=5:** no selected odd support pool is possible. A support
  of size 2m-1 requires 2m-2>=8 core matching endpoints outside Q,
  but only 12-c<=7 core vertices remain. The complementary c<=4
  range is covered by the R55 good-root bound above.

This is the exhaustive (c,m) row-domain split used for R61's
conservative alpha<=2/3 ledger. The c=6,m=3,g=0 all-core physical
exit enumeration is separately in §9; no claim is made that its
finite checker proves any of the other bullets.

## 7. Conditional complete ordinary-column budget

At e=16,
\[
A=\frac23+\frac{16}{2(16-1)}=\frac65,\qquad
\beta_{16}=\frac1{4\cdot15A}=\frac1{72}.
\]
There are 32 formal long inverse slots. Keeping every original K>=1
direction and its complete W>=1 gives L<=32/72=4/9. The unchanged
ordinary C4 short baseline is C=2/(3m)<=2/9. Sections 3--6 and the
new §9 all-core enumeration supply legal ordinary-root restorations
for every long-row class with conservative alpha<=2/3. Hence
\[
C+(1+\alpha)L\le\frac29+\frac53\frac49
=\frac{26}{27}<1,
\]
with margin 1/27. This is the complete conservative ordinary-column
bound for the exact R50+x {4,16} source profile, conditional on the
inherited R50/R51 per-D allocation and R52/R55 shared-loss lemmas.

R52 §11 remains valid for the short core-singleton receivers:
w_4=1/(12A)=5/72, K_short=W_short=(m+4)/(3A), equal to 35/18
and 20/9 for m=3,4. The short edge cap 1/[4(m+4)] is below w_4.
At a physical core receiver the increment is at most 2w_4=5/36,
paid from one shared four-slot reserve 4w_4=5/18, leaving 5/36.
Short repairs remain on core-singleton receivers; long ordinary-root
repairs do not enter those columns. At ordinary receivers the complete
short baseline C remains unchanged.

## 8. Positive-loss witness, strict positivity only

The already deposited literal witness subchecker
audit/narayanan01/round61/check_c15_witness.py reconstructs the exact
21-edge core F graph, the 15-cycle
Q=(1,o0,2,o1,3,o3,4,o5,o6,10,o7,o8,x,o9,o10), and
M={(0,8),(5,6),(7,9)}. It independently recomputes
r=27, J=14, D_I=100, K=1, W=25/18, beta_Q=1/72 and f_s=1/100.
The four T10 outputs contribute at least 1/25 to complete-row loss.
This is not an equality claim; same-matching V10 pools may add loss.
The checker does not reconstruct h from R50/R51 or the complete
source-union loss.

## 9. Closed c=6,m=3,g=0 all-core physical exit ledger

The remaining all-core family is now enumerated by ACTUAL matching,
not by six-subset. The checker
`audit/narayanan01/round61/check_c6_m3_g0.py` enumerates all 455
three-edge F-matchings on the fixed 12-core, applies the six actual
C5 supports, their permitted R50/R51 roots, the R36 root-degree and
borrowed-pair incidence condition, and the original K>=1 gate.
For r<=27 with at least one active original support/root, it finds
101 matching rows: 98 with one distinct active deletion set D and
3 with two distinct active D sets. This is not a count of six-subsets;
candidate roots sharing the same D are combined once.

For each of those 101 rows it checks all 120 cyclic orders of the six
Q-core vertices and all distinct assignments of the two actual gap
profiles:
- (2,2,2,1,1,1): 20 gap vectors and 2,400 order/vector combinations
  per matching;
- (2,2,2,2,1,0): 30 gap vectors, with the zero gap accepted only
  when its actual consecutive core-core edge belongs to F. The
  number of valid order/vector combinations per matching ranges
  from 480 to 1,680.

The physical exit construction is:
- Length 1: one ordinary root lies between core vertices u,v. For
  each actual matching pair {d,d'}, count the two legal patterns
  (u-d,v-d') and (u-d',v-d), whenever their two actual F incidences
  hold, and count both directed orientations of each pattern.
- Length 2: treat its two ordinary roots separately. At either root,
  one actual crossing edge from its adjacent core vertex to one
  endpoint d of an actual matching pair {d,d'} suffices; the other
  ordinary Q-neighbor attaches to d' automatically. Count both
  directions. The two roots need not borrow the same matching pair.
- Length 0: it contributes no ordinary singleton exit; the direct
  core-core Q edge must itself be an actual F edge.

Outputs are deduplicated by physical ordinary root, actual borrowed
matching pair, attachment pattern and direction. The checker recomputes
the actual row K and complete W for every accepted arrangement:
minimum K=1 and minimum W=37/36, so no originally admitted row is
renormalized by a partial W.

For single-D rows, the minimum exit counts are 10 and 14 for the two
gap profiles, respectively; the complete-D loss cap is 4f. The three
double-D rows are exactly:
- M={08,56,79}, roots T10/V10: inherited h total 3/2, complete-row
  loss cap 6f, minimum exits 10/16;
- M={08,5x,79}, roots T10/X2(10): inherited h total 7/5, use the
  conservative complete-row cap 8f, minimum exits 12/16;
- M={5x,78,9-10}, roots W6/X1(4): inherited h total 7/5, use the
  conservative complete-row cap 8f, minimum exits 12/16.

The fourth formal pattern {45,78,9-10} has r=28 and fails the original
K>=1 gate; it is not in the 101 matching rows. The exact matching
histograms, worst physical Q-order/gap witnesses, per-row K/W minima
and double-D table are in `c6_m3_g0_output.json`.

Consequently the maximum conservative per-exit increment is at most
2f/3: single D uses 4f over at least 10 exits; T10/V10 uses 6f over
at least 10 exits; the other two double-D patterns use 8f over at
least 12 exits. This closes the previously open c=6,m=3,g=0 all-core
physical exit obligation without claiming the stronger global 3/5
bound.

## 10. Complete conditional ordinary-column ledger

All long-row classes in sections 3--9 now have legal ordinary-root
restoration with conservative factor alpha<=2/3, retaining every
original K>=1 direction and its complete W. The short R52 branch
remains on disjoint core-singleton receivers, with its shared reserve
and 5/36 residual slack. At an ordinary receiver the complete short
baseline remains C<=2/9. For the actual C16 there are 32 formal long
inverse slots and beta16=1/72, hence L<=4/9. Therefore
\[
C+(1+\alpha)L
\le\frac29+\frac53\frac49
=\frac{26}{27}<1,
\]
with margin 1/27. This promotes the conditional scalar calculation
to the complete ordinary-column bound for the exact R50+x {4,16}
source profile, subject to the inherited R50/R51 allocation and
R52/R55 shared-loss lemmas stated above.

The full exact C6 checker does not regenerate R50/R51 pool allocation:
its h-values are read from the inherited allocation table. It
reconstructs all support/root candidates and distinct D sets, then
uses the inherited per-D shared bound. Thus it does not claim an
independent graph-derived H_t/rho_t source-union calculation. All
same-matching T10/V10 pool channels are included in the combined
D-loss budget; no T10-only lower bound is substituted for complete
row loss.

## 11. Formalization and evidence boundary

The local Lean module proves exact scalar identities, the conditional
ledger-to-column inequality, short receiver arithmetic, and witness
rational values only. It does not formalize the graph support
completeness, matching enumeration, physical exit map, inherited
R50/R51 allocation, complete source-union flow, or arbitrary-n
conjecture. The exact Python checker supplies finite fixed-core
enumeration, not a graph-order sweep. The arbitrary-n conjecture
remains OPEN. No R62 work is started.
