# Narayanan R61 partial result: ordinary actual {4,16}

Date: 2026-12-05 (UTC+8). Research branch only.
The fixed arbitrary-n symmetric 0/1 conjecture remains OPEN.

## 1. Scope and status

The target remains the exact R50+x complement graph, unchanged R50/R51
selector and allocations, every original R21 direction with ORIGINAL
K>=1 and COMPLETE W normalization, both orientations separately, and
actual physical columns. The residual even profile is one actual
ordinary C4 plus one actual directed C16; the old Q has length 15.

This publication records verified partial row families and a conditional
complete-column calculation. It does NOT yet certify every c=6,m=3
all-core long row. Therefore it does not claim Theorem 61.1 or a complete
{4,16} auxiliary theorem.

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
There are 32 formal long inverse slots. Keeping only original K>=1
directions and their complete W>=1 gives L<=32/72=4/9. The unchanged
ordinary C4 short baseline is C=2/(3m)<=2/9. If the remaining long
rows can all be restored with alpha<=2/3, then
\[
C+(1+\alpha)L\le\frac29+\frac53\frac49
=\frac{26}{27}<1,
\]
with margin 1/27. This is a conditional scalar implication, not yet
a complete-column theorem because the c=6,m=3 all-core row ledger
remains open.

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

## 9. First remaining obligation

The first unclosed obligation is the c=6,m=3,g=0 all-core long-row
physical exit and receiver ledger. The prior-window audit checkpoint
records 98 relevant six-core subsets for r<=27 (95 single-D and
3 double-D), the two actual gap multisets (2,2,2,1,1,1) and
(2,2,2,2,1,0), and double-D minima 10/16, 12/16, 12/16 for the
three actual matching groups. These figures are retained as checkpoint
evidence, not re-certified by the new partial checker. In particular,
do not substitute an abstract gap count for the actual core-neighbor
incidences, do not reuse a mode failing original K, and do not turn
the T10-only 1/25 witness into a complete-row equality.

The remaining work is to reconstruct every legal physical exit for
those 98 subsets, recompute each complete old row loss including every
same-matching pool, and aggregate the actual ordinary receiver loads
with all originally qualified directions and complete W. Only after
that can the conditional 26/27 bound be promoted to a complete
ordinary {4,16} auxiliary theorem.

## 10. Formalization and evidence boundary

The partial fixed-core checker verifies the 42 c=7 mixed endpoint
conditions, the c=5,m=3 all-core matching profiles, the twelve C7
deletion sets, and their stated exit lower bounds. The existing C15
witness checker separately verifies its literal graph arithmetic.
Neither script proves the remaining c=6,m=3 full physical flow.

The local Lean module proves only exact scalar identities and the
conditional ledger-to-column inequality, short receiver arithmetic,
and witness rational values. It does not formalize graph support
completeness, the selector, all physical exits, the complete
source-union ledger, or the arbitrary-n conjecture. The conjecture
remains OPEN. No R62 work is started.
