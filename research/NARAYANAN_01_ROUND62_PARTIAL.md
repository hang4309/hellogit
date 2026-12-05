# Historical R62 partial snapshot — pre-#40, not an executablely verified result

Date: 2026-12-05 (UTC+8). Fixed R50+x 12-core only. This is not an arbitrary-n theorem.

> **Audit status (2026-12-05):** This file is a preserved pre-#40 snapshot, not a sealed certificate. Claude issue #40 correctly identified that the checker never completed at the cited HEAD, so the numeric enumeration claims in §§5 and later are **unverified** until regenerated from the repaired checker and committed JSON. In particular, 7/10 is only a candidate conservative loss-cap/exit ratio, not an actual positive-loss lower bound or a global maximum. The length-one-gap exit rule in §§1 and 4 is superseded: the I-splice does not require the old endpoints to be an F-edge. The exact replacement witness is in [ROUND62_C4_C14_CHECKPOINT.md](NARAYANAN_01_ROUND62_C4_C14_CHECKPOINT.md). Do not cite this snapshot's counts or ratios as verified evidence.

## 1. Exact 7/10 attaining row

Let x=11. The five Q-core vertices and all-core matching are
\[
S=(1,2,3,4,10),\qquad
M=\{\{0,8\},\{5,11\},\{7,9\}\}.
\]
The gap vector is (2,2,2,1,1), giving the directed 13-cycle
\[
Q=(1,o_{00},o_{01},2,o_{10},o_{11},3,o_{20},o_{21},
4,o_{30},10,o_{40}).
\]
There are eight ordinary Q vertices. The matching endpoints
{0,5,7,8,9,11} are disjoint from S.

The core F-edges used by the support/root incidences, matching and exits are
\[
\{01,08,0(10),45,47,49,57,5x,78,79,9(10),x(10)\}.
\]
Every Q-cycle edge has an ordinary endpoint, so it is an F-edge by the ordinary-clique rule. The two length-one gaps are between core pairs (4,10) and (10,1); neither is an F-edge, so neither contributes a length-one exit. In general a length-one gap can contribute only when its two actual consecutive core neighbors are themselves F-adjacent, as required for the resulting C4.

## 2. All positive inherited support/root entries

For this exact (S,M), the fixed R50/R54 positive allocation tables give precisely two active support/root candidates:

| Support/root | Source | D | Borrowed pair B | root degree on D | root degree on B | total root degree | h |
|---|---|---|---|---:|---:|---:|---:|
| T / 10 | inherited R50 | {08,79} | {5,x} | 2 | 1 | 3 | 1 |
| V_x / 10 | added R54 (checker alias X2) | {5x,79} | {08} | 2 | 1 | 3 | 2/5 |

Both satisfy the original R36 root-degree/borrowed-pair incidence gate. The actual induced support tours are
\[
T=(0,8,7,9,10),\qquad
V_x=(5,x,10,9,7).
\]
The original selector and h-values are inherited from R50/R54; the checker does not claim to regenerate the global selector or the entire source-union allocation. The old R50 T10 pool and the added R54 V_x pool are two distinct D channels in one directed old row. Both have two ordinary Q-neighbors at root 10.

For each root, the borrowed pair has two attachment patterns and both directed orientations, giving four potential pool outputs. The complete combined old-row loss cap is
\[
\ell_s\le (4\cdot1+4\cdot\tfrac25)f_s
=\frac{28}{5}f_s.
\]
This is only a conservative upper bound. It is NOT an observed loss, NOT a lower bound on positive loss, and does NOT assert H_t>0 or rho_t>0.

The reverse Q orientation is a separate directed source row with the reversed outputs and the same arithmetic. It is not counted as an extra pool budget on this one direction.

## 3. Original K and complete W

Direct counting on the literal 21-edge core and the Q/M above gives
\[
r=23,\quad J=4,\quad D_I=4(3\cdot13-23)+2\cdot4=72.
\]
With
\[
A=\frac{47}{39},\qquad
K=\frac{3-23/13}{47/39}=\frac{48}{47}>1,
\]
and the complete row weight
\[
W=\frac{72}{4\cdot13\cdot(47/39)}
=\frac{54}{47}>1.
\]
Thus the original K gate is passed and the full W normalization is retained. For m=3 and Q of length 13, the exact integer K gate is r<=23.

The normalized row scale is
\[
f_s=\frac{\beta}{W}
=\frac{3/188}{54/47}=\frac1{72}.
\]

## 4. Eight distinct physical ordinary exits

The exact legal directed ordinary-root exits are:

| Ordinary singleton | Adjacent core | Retained pair | Actual F crossing | Directions |
|---|---:|---|---|---:|
| o00 | 1 | {0,8} | 1-0 | 2 |
| o21 | 4 | {5,x} | 4-5 | 2 |
| o21 | 4 | {7,9} | 4-7 and 4-9 | 4 |

For a length-two gap, the other Q-neighbor of the ordinary singleton is ordinary and automatically attaches to the other endpoint of the matching pair. The eight keys are distinct by (ordinary singleton, retained pair, attachment, direction). The two length-one gaps do not contribute because F(4,10)=F(10,1)=0. Ordinary singleton exits are outside all selected core-only R25 pools. This is a row-local statement; cross-row receiving-column injectivity is a separate obligation below.

Therefore
\[
\frac{\text{complete-row loss cap}}{\text{distinct ordinary exits}}
\le\frac{(28/5)f_s}{8}
=\frac7{10}f_s
=\frac7{720}.
\]
The dimensionless conservative loss-cap/exit ratio is exactly 7/10. It is not an actual loss or rho lower bound.

## 5. Inherited R50-only exception must remain separate

The complete c=5,m=3 all-core enumeration has 522 active (S,M) rows and 558 positive root entries. Partitioning by whether any added R54 U_x/V_x support is active gives:
- 289 rows / 321 root entries with at least one added R54 channel; these are the rows charged to the new ordinary-root alpha ledger;
- 233 rows / 237 root entries with R50-only channels.

Among the R50-only rows, the only multi-root signature is T10/V10, occurring in four fixed-core configurations. If one incorrectly forces this inherited pair through the new ordinary-root-only policy, its raw loss-cap/ordinary-exit ratio can reach 3/4. That is NOT a counterexample to the R50 result: the T10/V10 pair is precisely the inherited coupled case handled by R50 §§4–5 with its shared common-exit and full-column accounting. It must be routed through that theorem, not silently deleted and not charged to the new R54 ordinary alpha.

For the 289 new-channel rows, the exact finite enumeration checks 24 cyclic Q-core orders and all 15 gap vectors with total eight ordinary vertices and no gap longer than two. A zero gap is accepted only if its actual consecutive core-core pair is in F. It yields:
- three length-two gaps: 69,360 accepted arrangements, minimum 6 exits;
- four length-two gaps plus one zero gap: 10,680 accepted arrangements, minimum 16 exits;
- minimum original K=48/47 and minimum complete W=48/47;
- maximum conservative complete-row loss-cap/exit ratio exactly 7/10, attained by §§1–4.

The exact executable is `audit/narayanan01/round62/check_r62_fixed_core.py`. The checker applies the inherited R54 support/root/h table and the local R36 incidence condition; it does not independently regenerate the global selector or R50/R51 full source-union flow. Its first CI attempt exposed a genuine matching-recursion bug (it enumerated fewer than 455 matchings); the recursion has been corrected to pair the first vertex with each later vertex and recurse on the remaining tuple. The corrected exact-SHA workflow is pending.

## 6. Exact shared ordinary-column budget, conditional on physical slot injection

The candidate short and long baseline bounds are not independent private reserves. They come from the one R52 ordinary-receiver column ledger. For e=14,
\[
A=\frac{47}{39},\qquad
B_{\rm short}=\frac{8}{12A}=\frac{26}{47},\qquad
B_{\rm long}=\frac{2e}{4(e-1)A}=\frac{21}{47},
\]
so B_short+B_long=1. The eight all-ordinary short inverse directions give the complete unchanged short baseline C_p=2/(3m)=2/9 for m=3. The 28 actual directed long slots (14 actual adjacent blocks, two orientations each), each retaining its original K>=1 and complete W>=1, give
\[
L_p\le28\beta=28\cdot\frac3{188}=\frac{21}{47}.
\]
Thus the single shared residual decomposition is
\[
1-H_p=(B_{\rm short}-C_p)+(B_{\rm long}-L_p),
\]
with short residual at least
\[
\frac{26}{47}-\frac29=\frac{140}{423}.
\]
If every new R54 long-row loss cap is distributed over distinct actual long slots with alpha<=7/10, the extra long load is at most
\[
\alpha L_p\le\frac7{10}\frac{21}{47}=\frac{147}{470}.
\]
The remaining shared slack is exactly
\[
\frac{140}{423}-\frac{147}{470}=\frac{77}{4230},
\]
equivalently
\[
C_p+(1+\alpha)L_p\le\frac{4153}{4230}<1.
\]
This spends the short residual once; it does not create a second private copy of the column capacity. It is the R52 §§12.1–12.2 scalar ledger specialized to e=14, not yet a proof that every enumerated exit maps injectively into a distinct one of the 28 actual slots.

The strict scalar threshold follows from
\[
\frac29+(1+\alpha)\frac{21}{47}<1
\iff \alpha<\frac{20}{27}.
\]
At alpha=20/27 the upper bound equals 1 exactly. The 7/10 candidate is below this threshold, but its use remains conditional on the complete row-domain and physical-slot injection proof.

## 7. Conditional scalar consequence and real remaining boundary

For ordinary actual {4,14}, the candidate formal long-slot ledger is
\[
\beta=\frac3{188},\qquad L\le28\beta=\frac{21}{47},
\qquad C\le\frac29.
\]
If all new R54 row classes and their physical shared-column assignment are proved with alpha<=7/10, then
\[
C+(1+\alpha)L
\le\frac29+\frac{17}{10}\frac{21}{47}
=\frac{4153}{4230}<1,
\]
with margin 77/4230. The strict threshold is alpha<20/27; equality gives exactly 1. This is still conditional, not a complete ordinary-column theorem.

The unresolved tasks are:
1. seal the corrected fixed-core checker and inspect its deterministic artifact;
2. verify every remaining (c,m) class and its exact inherited R36/R50/R51/R55 lemma;
3. prove that every ordinary exit maps injectively to the actual physical receiving-column slot across different old rows, with no repeated target;
4. combine all originally K-qualified directions, complete W, inherited R50-only T10/V10 shared flow, new R54 losses, and R52 short receivers in one actual shared column ledger;
5. verify c=4,m=4,g=1 and all no-pool exclusions.

No Lean proof or arbitrary-n theorem is claimed here. The conjecture remains OPEN.
