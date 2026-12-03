# ROUND39: other odd channels pay degree-four collision losses

This is an analytic author contribution, with two named actual-F diagnostics.
It is not a fresh independent verification of its own statements. The fixed
target remains the symmetric 0/1 inequality
\(\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G)\), where
\(F=\overline G\) and H counts directed Hamilton vertex orderings, reversal
separately, without a last-to-first condition. **The main conjecture remains
open.** This note proves a structural joint-flow extension for the selected
ROUND21/ROUND25 source union.

Starting HEAD: `1f1b3e2072350f69f9d57633bca91e120fc52372`. Input files were
hashed before reading. Their digests are in §10. Only `CHANNEL_*` files in
this directory were written by this task; no main, HANDOFF, remote, issue,
Lean, Lake, or CI operation is claimed.

## 1. Outcome and exact scope

The useful qualification dichotomy is stronger than a quantitative
lower bound such as \(K_C\le1-h/2\).

> **Other-channel theorem.** Suppose an actual originally qualified old row
> has a ROUND25-ineligible odd cycle C, while all its other selected odd
> cycles are induced and have length at least five. Let its complete original
> I row be normalized once. If \(m\ge4\) and **any one other channel has a
> positive original \(K_j\) contribution**, actual I outputs of the other
> channels can simultaneously restore every withdrawal bounded by
> \(h_m f_{st}\) from **all degree-four collision roots of C together**,
> where \(h_m=2/(2m-1)\).

The capacities are indexed by actual output columns and actual even-cycle
inverse slots. All unchanged qualified ancestors are included. Multiple
roots, source directions, originating pools, and old rows share those same
resources. Other-channel outputs retain C, so they lie outside every
ROUND25 pool and are disjoint from the target class used by same-C-channel
repairs. Both repairs can therefore use their full proved capacities in one
joint table.

This applies in particular whenever \(K_C<1\), because original
qualification \(\sum_iK_i\ge1\) then forces a positive other \(K_j\).
It does **not** assume that any individual channel qualifies the row.
The strictness of \(K_C<1\) can be arbitrarily small: integrality of the
positive-part numerator is what supplies a useful actual operation.

For \(m=3\), the same conclusion holds if \(|C|\le5\), or if a positive
other channel has length at least seven, or if at least two other C5
channels have positive contributions. The long-C, one-positive-C5 boundary
must keep the exact capacity test. Section 8 gives a real family where the
full uniform withdrawal exceeds precisely this chosen cap schedule; it is
not a deficient unrestricted Hall cut.

## 2. The unique odd cycle that can cause a nonsparse collision

Call an actual selected old odd cycle **ineligible for retention** when it
is a triangle or is a chorded cycle of length at least five. Every odd cycle
retained in a ROUND25 target is induced and has length at least five.
Consequently:

1. A row with two ineligible selected odd cycles has no ROUND25 collision.
2. A pool-incident row with one ineligible cycle C can collide only by
   consuming C. Every other actual old channel is an induced odd cycle of
   length at least five.
3. A row with no ineligible cycle has only induced-long collision edges.
   ROUND37 §3.1 places all those edges on sparse actual target cycles, so
   the sparse-cycle schedule keeps them unchanged.

In particular, every row actually withdrawn from by ROUND37's nonsparse
schedule has a **unique** ineligible cycle C. This is a conclusion about
the actual source identity, not a channel label added to it.

Every other-channel output retains this same actual C. It fails the
ROUND25 retained-odd-cycle requirement regardless of the reconstructed
singleton-plus-matching support or the selector. Conversely, an output
made by operating C retains only eligible induced odd cycles. Thus the
following two actual target classes are disjoint:

- outputs of same-C-channel repairs, whose retained odd cycles are all
  eligible;
- outputs of other-channel repairs, which retain the unique ineligible C.

No target is given two copies of a missing-slot reserve by this separation.

## 3. A shared capacity on every induced-long-channel edge

Fix an actual output column z, its singleton u, and an actual even cycle
\(R=(r_0,\ldots,r_{q-1})\) of z. Put
\[
 \epsilon_a=\mathbf1_{\{ur_a\in F\}},\qquad
 b_R=\sum_a\epsilon_{a-1}\epsilon_{a+2},\qquad
 w_R=\frac1{4(q-1)\Phi(E_z)}.
\]
There are at most two old directions for each usable adjacent block, so
**all** original I baselines through R total at most \(2b_Rw_R\).
The formal full-cycle budget is \(2q w_R\), and summing this budget over
all actual even cycles of z gives one.

Suppose at least one marked inverse through R consumed an induced odd
cycle of length \(\ell=q-1\ge5\). Rotate its borrowed block to the last
two positions. Inducedness of that actual old cycle forces
\[
 (\epsilon_0,\ldots,\epsilon_{q-1})
 =(1,\underbrace{0,\ldots,0}_{q-4},1,\eta,\theta),
 \qquad \eta,\theta\in\{0,1\}.
\tag{C.1}
\]
The count is exact:
\[
 b_R=2\quad(q=6),\qquad b_R=1\quad(q\ge8).
\tag{C.2}
\]
For q=6, the two certain ones are endpoints of three-edge arcs in both
directions. No optional one is three steps from another one. For q≥8,
the certain ones give exactly one such indexed arc; again no optional one
adds an arc. This argument uses actual cycle positions and includes every
possible other inverse block, even if that other restored old cycle is
not induced.

Define
\[
 \gamma_\ell=
 \begin{cases}
 2,&\ell=5,\\
 \ell,&\ell\ge7\text{ odd}.
 \end{cases}
\tag{C.3}
\]
Give each marked actual directed edge an increment cap
\(\gamma_\ell w_R\). There are at most \(2b_R\) marked directions. Hence
\[
 \begin{aligned}
 \text{all unchanged original baselines through R}
 +\text{all marked increments}
 &\le 2b_R(1+\gamma_\ell)w_R\\
 &=2q w_R.
 \end{aligned}
\tag{C.4}
\]
The equality is \(4(1+2)=12\) for q=6 and
\(2(1+q-1)=2q\) for q≥8. A cycle with no marked edge receives no new
increment and retains its usual \(2q w_R\) bound.

Summing (C.4) over every actual even R proves a full column bound of one.
Qualified normalized baselines only decrease the original weights, so
unqualified formal inverses were safely included rather than silently
discarded. Reversal is a different directed column; the two old directions
per usable block have already both been counted. There is no multiplier
for the unlabelled retained odd family.

This capacity is stronger than the endpoint-only missing-block cap on
these particular outputs. It may not be added to another full missing-slot
allocation on the same target. Section 2 gives the actual target separation
that permits the two uses in the present theorem.

## 4. One full row, all degree-four roots, and positive-part integrality

For an actual old row s write
\[
 A_j=\Phi(E_s)+\frac{L_j+1}{2L_j},\quad
 w_j=\frac1{4L_jA_j},\quad
 W_j=D_jw_j,\quad
 K_j=\frac{(L_jm-r_j)_+}{L_jA_j}.
\tag{C.5}
\]
Here \(r_j\) is the number of G cross edges, equivalently **missing F**
cross edges. \(D_j\) is the number of distinct actual legal I outputs in
that channel, including every root, legal pattern, and output direction.
The positive part is applied independently for each j.

Use the complete actual row mass
\[
 W_s=\sum_jW_j\ge\sum_jK_j\ge1,\qquad
 f_{st}=\beta_{st}/W_s.
\tag{C.6}
\]
Nothing in the argument renormalizes a channel separately or spends
\(W_s-1\) after (C.6).

Let \(B_{4,s}\) be the raw mass of the degree-four collision edges
assigned to other-channel repair. At a degree-four root, a true collision
has exactly one possible type-2 borrowed pair: deleting it leaves the two
root neighbors at the ends of the induced path, in different matching
pairs. There are at most two legal cross patterns and two actual output
directions, hence at most four such outputs at that root. If a_s roots
are assigned to this repair, then
\[
 B_{4,s}\le4a_sw_C=\frac{a_s}{L_CA_C}\le\frac1{A_C}.
\tag{C.7}
\]
This bound sums **all** relevant actual roots and all their pools. It does
not assign four outputs or a loss budget separately to each group.

For any actual withdrawals \(0\le x_{st}\le h_mf_{st}\), their complete
other-channel loss obeys
\[
 \ell_s=\sum_{t\text{ assigned}}x_{st}
 \le\frac{h_mB_{4,s}}{W_s}
 \le\frac{h_m}{A_C}.
\tag{C.8}
\]
The available actual other-channel capacity is
\[
 \mathcal C_s=\sum_{j\ne C}\gamma_{L_j}W_j.
\tag{C.9}
\]
The exact sufficient row test is
\[
 \boxed{\ell_s\le\mathcal C_s.}
\tag{C.10}
\]
It is valid even when some or all other \(K_j\) are zero: only actual
legal outputs contribute to (C.9).

Now suppose one other \(K_j>0\). Since \(L_jm-r_j\) is an integer,
\[
 L_jm-r_j\ge1,\qquad D_j\ge4,\qquad
 W_j\ge\frac1{L_jA_j}.
\tag{C.11}
\]
This is where a positive original K contribution gives an actual capacity,
without assuming that contribution is close to one.

### 4.1 A positive C5 channel, m≥4

Write \(\Phi=\Phi(E_s)\), \(A_5=\Phi+3/5\), and \(N=2m-1\).
Equations (C.9)–(C.11) give
\[
 \mathcal C_s\ge\frac2{5A_5}.
\]
For m≥4, N≥7, and \(A_C\ge\Phi+1/2\),
\[
 NA_C-5A_5
 \ge (N-5)\Phi+\frac N2-3>0.
\tag{C.12}
\]
Therefore
\[
 \mathcal C_s\ge\frac2{5A_5}
 >\frac2{NA_C}=\frac{h_m}{A_C}\ge\ell_s.
\tag{C.13}
\]
One positive other C5 channel pays the entire degree-four loss from the
whole row, even if every root of C is involved.

### 4.2 A positive other channel of length at least seven

Now \(A_j\le\Phi+4/7\), and (C.11) gives
\(\mathcal C_s\ge1/A_j\). Already for m≥3, N≥5,
\[
 NA_C-2A_j
 \ge(N-2)\Phi+\frac N2-\frac87>0.
\tag{C.14}
\]
Hence \(\mathcal C_s>h_m/A_C\), proving the same conclusion.

There is a further safe strengthening: if such a length-at-least-seven
channel has **any** actual output, then \(D_j\ge2\), so
\(\gamma_{L_j}W_j\ge1/(2A_j)\). The inequality
\[
 NA_C-4A_j
 \ge(N-4)\Phi+\frac N2-\frac{16}7>0
 \quad(N\ge5)
\]
still pays (C.8). This last observation uses actual degree, not a claim
that a zero \(K_j\) is positive.

### 4.3 The remaining m=3 C5 cases

When \(|C|\le5\), \(A_C\ge A_5\), so N=5 directly yields
\(2/(5A_5)\ge h_m/A_C\). If two other C5 channels have positive K,
their joint capacity is at least \(4/(5A_5)\); since \(2A_C>A_5\),
this also suffices for every old C length.

For a long C and only one positive C5 channel, use (C.10), or the sharper
input bound \(h_ma_s/(L_CA_CW_s)\), rather than extending (C.12).
Section 8 shows why that boundary cannot be removed for the chosen full
uniform schedule merely by replacing a strict inequality by a weak one.

## 5. Original qualification converts missing-edge density to compensation

Consider the focal all-one, degree-four collision at root v, with actual
old cyclic neighbors x,y and unique type-2 pair p. Suppose there is no
legal same-root borrow \(q\ne p\).

Root v has exactly four matching F-neighbors, so it contributes
\(2m-4\) missing F edges. On each q≠p, the 2-by-2 cross graph from x,y
to q has no perfect matching. It therefore has at most two F edges and
at least two G edges. These edges belong to x,y, distinct from v's edges.
Thus
\[
 r_C\ge(2m-4)+2(m-1)=4m-6.
\tag{C.15}
\]
Consequently
\[
 K_C\le\frac{((L_C-4)m+6)_+}{L_CA_C}=:\kappa_C.
\tag{C.16}
\]
If
\[
 \boxed{L_CA_C>((L_C-4)m+6)_+,}
\tag{C.17}
\]
then \(K_C<1\). Original \(\sum_iK_i\ge1\) forces some other
\(K_j>0\); it does not force C itself to qualify. For m≥4, §4 then
restores all assigned degree-four losses in the row, not only the one
root used to establish (C.15).

This is an unbounded structural subdomain derived from the original gate
and actual missing-edge counts. No fixed positive margin below one is
required in (C.16). More exact missing-edge bounds can replace (C.15)
without changing the proof.

If \(K_C=1\) and all other \(K_j=0\), the conclusion does not follow.
An actual other-channel degree may still make (C.10) succeed, or another
root, normalization slack, or a full-column argument may work. None of
those possibilities is replaced by an asserted universal K-only escape.

## 6. A simultaneous joint construction, combined with same-channel exits

Take a connected F, selected originally qualified R21 rows, and selected
R25 groups with their actual source directions deduplicated. The baseline
same-spectrum table is the full normalized original I table on those rows.
No unaccounted frozen same-spectrum load or previously spent increment
reserve is allowed in this statement.

One explicit allocation is ROUND37's sparse-cycle schedule. At every
two-direction group pool column put \(h_m=2/(2m-1)\). Keep old traffic
through sparse actual cycles unchanged and withdraw \(h_m f_{st}\) from
each nonsparse old edge. Its actual per-cycle proof gives the required
column bound, including every frozen sparse competitor. Alternatively,
any independently verified ROUND38 selective withdrawal satisfying
\(x_{st}\le h_mf_{st}\) may be used.

For every withdrawn row, divide its actual withdrawn edges once:

- roots with independently proved same-channel outside exits are restored
  using their actual shared caps and complete root loss over all pools;
- the remaining assigned edges have degree-four roots and satisfy §4,
  or directly satisfy (C.10).

For the second class, distribute the complete loss by
\[
 \Delta_{sz}
 =\frac{\ell_s}{\mathcal C_s}\,
    \gamma_{L_j}\beta_{sz}
 \quad\text{on each actual edge in another channel }j.
\tag{C.18}
\]
The increments total \(\ell_s\), and each is at most its proved cap.
If \(\ell_s=0\), add nothing. A row's first-class and second-class
restorations sum to its actual total withdrawal, so its final mass is one.

At a target retaining an ineligible odd cycle, §3 protects every
unchanged I baseline and every other-channel increment together. There
is no R25 traffic at such a target. At an all-eligible retained-odd target,
only the same-channel repair can add mass, and its already proved
actual-column cap ledger applies. Section 2 proves these target classes
are disjoint. Pool columns have the chosen verified withdrawal ledger;
all other columns are unchanged.

The construction therefore gives a common unit-row, at-most-unit-column
table, and verifies the unrestricted legal-I cuts **for this structural
source union by an actual flow**. It does not assert that all remaining
originally qualified rows in every graph satisfy the structural partition.
With additional frozen traffic or earlier cap spending, subtract that
traffic and spending in the complete current ledger before reusing any
capacity.

## 7. An exact unbounded boundary family using the other channel

Fix e≥3 and set \(m=3e-4\). Use old
\(C=(v,x,a,b,y)\), with the cycle edges and additional chords va,vb.
Let the matching consist of p and the consecutive matching of an induced
path \(D=(d_1,\ldots,d_{2m-2})\). Within the matching support put exactly
the path edges and the separate edge p. Specify old C-to-M adjacency by:

- v sees both endpoints of p and the two endpoints of D;
- x,a,b see all matching endpoints;
- y sees exactly the endpoints of p.

Retain e induced C6 even satellites. Retain four induced C5 odd cycles,
one designated Q. Every vertex of Q sees one fixed endpoint of each
matching pair. Add exactly one extra Q-to-M edge from one vertex z0 of Q
to p's other endpoint. The remaining odd satellites and every even
satellite attach to v by a single bridge; there are no other cross edges.
Q is already connected through its matching edges. Put v before all
satellite vertices in the fixed vertex order.

The recovered \(U=\{v\}\cup V(D)\) is an induced \(C_{2m-1}\),
and U is the canonical selected support in each displayed R25 inverse.
Its other retained odd cycles are induced C5s. Inter-support F edges are
allowed by ROUND25 and do not change any of those induced supports.

All active channels have
\[
 A=\frac{3(e+1)}5,\qquad 5A=m+7,
 \qquad w=\frac1{4(m+7)}.
\]
The complete channel calculations are
\[
\begin{array}{c|c|c|c|c}
\text{channel}&r&D&K&W\\\hline
C&4m-6&4m+24&(m+6)/(m+7)&(m+6)/(m+7)\\
Q&5m-1&4&1/(m+7)&1/(m+7)\\
\text{each other odd}&10m&0&0&0.
\end{array}
\tag{C.19}
\]
For C, the root-degree output inventory in order v,x,a,b,y is
\((4,8,4m,4,8)\). For Q, the only legal patterns borrow p at the two
neighbors of z0, one pattern at each root, with both output directions.
The single complete endpoint in every pair prevents any double-G
correction. Therefore
\[
 \boxed{K=W=1,\qquad K_C<1.}
\tag{C.20}
\]
Exactly the four root-v, borrowed-p outputs collide. The new C6 root word
is all ones because v sees x,a,b,y and p. There is no same-root output
borrowing any q≠p, since y has no neighbor in q. Other C roots cannot
collide: x,a,b have matching degree 2m>4, while y's two neighbors lie in
one matching pair.

The whole row's uniform four-pool loss is
\[
 \ell=\frac{h_m}{m+7},
\]
and its actual other-channel capacity is
\(2W_Q=2/(m+7)\). Each of Q's four actual outside outputs receives
\(\ell/4=h_mw\), within its cap \(2w\). The two Q directions share
these outputs and are covered simultaneously by §3, not by separate
private budgets.

The graph order is \(n=2m+25+6e=12e+17\), so this is unbounded.
For the named e=3 graph, m=5 and n=53. The actual-F diagnostic obtains
\[
 K=W=1,\quad D_C=44,\quad D_Q=4,\quad
 \ell=1/54,\quad\mathcal C_s=1/6.
\]
It also normalizes every qualified ancestor of eight shared outside
columns, for both C and Q directions, and obtains maximum final load
\(11/216\). The complete direct residual of one corresponding nine-root
group is \(215/24>2\). This example establishes nonvacuity and actual
shared operations; **it is not an augmentation-necessity or group-deficit
example.** The structural theorem is what permits these operations amid
other simultaneous competition satisfying its hypotheses.

## 8. A real m=3 limit of the chosen full-withdrawal cap schedule

Let L≥7 be odd. Take a complete old support \(F[C]=K_L\), retain an
actual Hamilton odd cycle C on it, and put m=3. The matching is p and
the two alternating pairs of an induced four-vertex path D. Every C
vertex sees both endpoints of p and the two endpoints of D, and sees
neither internal vertex of D.

Retain one induced C6 even satellite and four induced C5 odd cycles.
Make one C5 channel Q active by exactly the construction in §7: one
fixed endpoint per matching pair is Q-complete, with one extra edge
to the other endpoint of p. Attach all inactive satellites by bridges
to a fixed C vertex. Put C labels before the satellites.

Every C root gives exactly four legal outputs, all borrowing p; there
is no same-root q≠p output anywhere in C. Every such target reconstructs
an induced C5 from its singleton and D. It has an all-one new
\(C_{L+1}\) root word. Thus the whole C-channel mass is genuine collision
mass across all its actual roots and pools.

The exact quantities are
\[
 A_C=\frac{11}{10}+\frac1{2L}<\frac65,
 \quad A_Q=\frac65,
 \quad W_C=K_C=\frac1{A_C},
 \quad W_Q=K_Q=\frac16,
 \quad W_s=K=\frac1{A_C}+\frac16>1.
\tag{C.21}
\]
The actual C degree is 4L and Q degree is four; no channel positive part
or double-G term is discarded. After the one complete normalization,
withdrawing the full fraction \(h_3=2/5\) of every C collision edge costs
\[
 \ell_s=\frac{2/5}{1+A_C/6}>\frac13,
\tag{C.22}
\]
but the chosen other-channel increment caps supply only
\(\gamma_5W_Q=1/3\). Therefore this particular full-withdrawal schedule
fails (C.10). Its graph order is \(L+32\), giving another unbounded
actual graph family.

For the named L=7 case, n=39, the diagnostic obtains
\[
 A_C=41/35,\quad K=W=251/246,\quad
 B_C=35/41,\quad \ell_s=84/251,
\]
\[
 \mathcal C_s=1/3,\qquad
 \ell_s-\mathcal C_s=1/753>0.
\tag{C.23}
\]
All 28 actual C outputs are checked as genuine collisions. This is only
a failure of mandatory full uniform withdrawal with the stated other-
channel caps. It does not show that this much withdrawal is necessary,
that any whole group has direct residual below two, that larger actual
output slack is unavailable, or that unrestricted legal-I Hall fails.

## 9. Evidence and first remaining gap

Strict analytic results here are: unique-ineligible-channel classification;
the actual-column caps (C.3)–(C.4); whole-row loss/cap accounting;
positive-integer compensation for m≥4; the stated m=3 extensions;
the K/missing-edge implication (C.17); the combined joint construction;
and both unbounded graph calculations.

`CHANNEL_diagnostic.py` independently constructs the two named finite F
edge sets, generates actual legal directed outputs, computes every
channel's original positive-part K and complete actual W, and writes
`CHANNEL_results.json`. In the 53-vertex case it also reconstructs every
formal inverse of the eight selected shared outside columns, checks each
original K gate, normalizes complete rows, and measures the final loads.
The nine roots of one full group are all included. These are author
diagnostics of named cases; no graph-order search or finite extrapolation
is used as a proof, and a fresh verifier should run its own checks.

The first remaining gap for this route is a competing nonsparse row whose
unique ineligible C already supplies \(K_C\ge1\), whose other channels
have too little actual capacity in (C.9), and whose same-channel exits
are not covered by the separate structural certificates. Another root
or a full current-column reserve may still repair it. The m=3 example
shows an additional failure of this specified full-withdrawal schedule,
without supplying an unrestricted obstruction. General F, k=3 competition,
other negative-source classes, and the main inequality remain open.

## 10. Input hashes

| Read input | SHA-256 |
| --- | --- |
| HANDOFF.md | `f820a4170582d16939e292073dff7ac0ddb82d565e1608802c03cb716ea0d30e` |
| research/NARAYANAN_01_ROUND38.md | `dede86db0d5f15989fc23dac95566025185509a25a7927220243e087b52838a8` |
| research/NARAYANAN_01_ROUND37.md | `b959cf1e39643eb8d3c81a19d8dcc75b6e82f5b120c7d77fd0769a9c87c84e86` |
| research/NARAYANAN_01_ROUND36.md | `fee706fcdc15583e79548846d4e54c6d4222935cace7e763a93a5e86b698196a` |
| research/NARAYANAN_01_ROUND21.md | `32d36e812c8459f394f013cad0dae6d17d09833884f46c6b4e6d1185b226d25c` |
| research/NARAYANAN_01_ROUND25.md | `fe4d83b02653843b5836b34bbf829b78f066acd35deefc0bab1f28e274cf703d` |
