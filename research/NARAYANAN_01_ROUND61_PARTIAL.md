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

## 4. Verified m=4, c=5/6 C7-support cases

The four actual C7 supports have roots 1,2,3. The fixed core has exactly
twelve deletion sets D=U-v; each has exactly one perfect matching by
three actual F-edges. For m=4 these three pairs exhaust D, leaving one
borrowed pair. Hence there is only one complete D and the inherited
shared bound gives ell_s<=4f_s.

At c=5 the remaining pair is either mixed or ordinary-ordinary. With
g=0 the five gaps all have length two. A mixed pair gives four exits
per gap, hence at least 20; an ordinary pair gives 40. If g>0, a gap
of length at least three gives at least eight exits for a mixed pair.
At c=6 the remaining pair must be ordinary-ordinary and all nine
ordinary roots give 36 exits. These are legal non-pool outputs at
ordinary singleton roots. The corresponding row increments are at most
f_s/5, f_s/8, or f_s/9 in the stated cases.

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

## 6. Other inherited easy row classes

For c<=4, g>=15-3c>=3. The inherited R55 long-row bound
ell_s<=4m f_s and 4mg distinct good-ordinary-root exits give at most
f_s/3 per exit. For c=6,m=3 with a non-core borrowed pair there is one
D; at g=0 the six gaps have either three length-two gaps and three
length-one gaps, or four length-two gaps, one length-one gap and one
empty gap. A mixed pair gives at least 12 exits; an ordinary pair gives
36. For c=7,m=3 with an ordinary pair there are 32 exits. For c=8,m=3
the remaining pair is ordinary-ordinary and the seven ordinary roots
give 28 exits. These statements do not close the remaining c=6,m=3
all-core gap/receiver ledger below.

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
