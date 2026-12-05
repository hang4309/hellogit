# Narayanan R62 partial result — exact c=5,m=3 all-core 7/10 row

Date: 2026-12-05 (UTC+8). This is a fixed-core auxiliary result on the unchanged R50+x construction, not an arbitrary-n theorem.

## 1. Exact 7/10 attaining row

Use the R50 12-core, with x=11 and its literal 21-edge F table. Let the five Q-core vertices be
\[
S=(0,1,2,11,6)
\]
and let the three-edge all-core matching be
\[
M=\{\{9,10\},\{4,5\},\{7,8\}\}.
\]
The gap vector is (2,2,2,1,1), so the directed Q cycle is
\[
Q=(0,o_{00},o_{01},1,o_{10},o_{11},2,o_{20},o_{21},11,o_{30},6,o_{40}),
\]
of length 13 with eight ordinary vertices. The six matching endpoints are disjoint from S.

The actual core F-edges used by the two support/root incidences, matching and ordinary exits are
\[
\{08,0(10),45,49,5x,68,6(10),78,79,9(10),x(10)\}.
\]
All Q-cycle edges themselves have at least one ordinary endpoint, hence are F-edges by the R50 ordinary-clique rule. There are no zero gaps and therefore no unverified core-core Q adjacency.

## 2. All positive inherited support/root allocations for this row

The fixed matching has exactly these two R54-prescribed positive C5 root entries:

| R54 support/root | Complete deletion matching D | Borrowed pair B | root degree on D | root degree on B | total matching degree | inherited h |
|---|---|---|---:|---:|---:|---:|
| W / 6 | {78,9-10} | {45} | 2 | 1 | 3 | 1 |
| U_x / x=11 | {45,9-10} | {78} | 2 | 0 | 2 | 2/5 |

Here U_x is the R54 support (4,5,x,10,9); the current checker calls it X1. W is (6,8,7,9,10). Both are actual induced core C5s in the literal F graph. The R54 allocation table is inherited input; the checker does not regenerate the global selector or source-union allocation from first principles. The local R36 degree/borrowed-pair condition is satisfied at both roots.

Each root has two ordinary Q-neighbors. Its borrowed pair therefore has two legal attachment patterns and both directed orientations, i.e. four potential pool targets per root. The two root descriptions use different D and different borrowed pairs. The combined conservative old-row loss cap is
\[
\ell_s\le (4\cdot1+4\cdot\tfrac25)f_s
=\frac{28}{5}f_s.
\]
This is an upper bound from the inherited h-allocation and the four-pattern/two-direction count. It is NOT a lower bound on actual loss, does NOT assert positive H_t or rho_t, and does NOT claim that either pool actually withdraws positive mass.

The reverse orientation of Q is a distinct old directed source row; its own K/W and potential outputs are the reversed counterparts. It is not counted as an additional loss account for this one direction.

## 3. Original K, complete W, and exact row normalization

For the actual Q and M, direct counting gives
\[
r=23,\qquad J=2,\qquad D_I=4(3\cdot13-23)+2\cdot2=68.
\]
At the exact R62 parameter
\[
A=\frac{47}{39},\qquad
K=\frac{3-23/13}{47/39}=\frac{48}{47}>1,
\]
and the complete weight is
\[
W=\frac{68}{4\cdot13\cdot(47/39)}=\frac{51}{47}>1.
\]
Thus this row passes the ORIGINAL K gate, with the COMPLETE W retained. In fact the integer m=3 gate for Q length 13 is r<=23.

Its normalization is
\[
f_s=\frac{\beta}{W}
=\frac{3/188}{51/47}=\frac1{68}.
\]

## 4. Eight distinct physical ordinary exits

There are exactly eight legal directed ordinary-root exits for this Q/M:

| Ordinary singleton root | Adjacent core vertex | Retained matching pair | Actual F crossing edge | Directed orientations |
|---|---:|---|---|---:|
| o00 | 0 | {9,10} | 0-10 | 2 |
| o00 | 0 | {7,8} | 0-8 | 2 |
| o21 | 11 | {9,10} | 11-10 | 2 |
| o21 | 11 | {4,5} | 11-5 | 2 |

At each root the other Q-neighbor is ordinary and is automatically F-adjacent to the other endpoint of the borrowed pair. All eight keys are distinct by (ordinary singleton, retained pair, attachment pattern, orientation). The other ordinary singleton roots have no matching-endpoint crossing incidence; the two length-one gaps have no legal cross pattern. Ordinary singleton roots cannot be R25 selected-support roots, since every selected odd support in the inherited table is core-only. This is a row-local non-pool statement, not a proof of global cross-source column disjointness.

Therefore
\[
\frac{\text{complete-row loss upper bound}}{\text{distinct legal exits}}
\le\frac{(28/5)f_s}{8}
=\frac7{10}f_s
=\frac7{680}.
\]
The exact dimensionless loss-cap/exit ratio is 7/10. It is a conservative upper-bound ratio, not an observed loss or a positive-rho lower bound.

## 5. Fixed-core c=5,m=3 all-core enumeration

An independent exact enumeration of the 455 actual three-edge F-matchings, the six five-core Q-sets disjoint from each matching, the six R54 C5 supports and their prescribed positive roots, and the original r<=23 gate gives 522 active (S,M) rows and 558 positive root entries. It checks 24 cyclic Q-core orders and all 15 gap vectors with total eight ordinary vertices and no gap longer than two. A zero gap is accepted only when the actual consecutive core-core pair is in F.

For the 144,048 accepted physical Q arrangements:
- with three length-two gaps: 125,280 arrangements and minimum 8 distinct exits;
- with four length-two gaps and one zero gap: 18,768 arrangements and minimum 16 distinct exits;
- minimum original K is 48/47 and minimum complete W is 48/47;
- the maximum conservative complete-row loss-cap / physical-exit ratio is exactly 7/10, attained by the row in §§1–4.

The exact executable implementation is `audit/narayanan01/round62/check_r62_fixed_core.py`. Its syntax and output assertions are being sealed by the R62 fixed-core workflow. This finite check uses the inherited R54 root/h table and R36 local incidence condition; it does not prove the arbitrary-n conjecture, and it does not independently regenerate the global R50/R51 selector or full source-union flow.

## 6. Conditional scalar consequence and remaining obligations

For the actual {4,14} profile, the candidate long baseline has 28 formal slots with
\[
\beta=\frac3{188},\qquad L\le28\beta=\frac{21}{47},
\qquad C\le\frac29.
\]
If every admitted long-row class and the shared physical-column ledger are ultimately proved with alpha<=7/10, then
\[
C+(1+\alpha)L
\le\frac29+\frac{17}{10}\frac{21}{47}
=\frac{4153}{4230}<1,
\]
with margin 77/4230. The strict scalar threshold is alpha<20/27; equality gives exactly 1. This scalar implication is conditional and is not yet promoted to a complete ordinary-column theorem.

The first remaining mathematical obligations are:
1. verify the exact committed checker/workflow and the other c,m row-domain counts;
2. prove the ordinary exit map injects into the actual physical receiving columns across different old source rows, with no repeated target or duplicated shared-column capacity;
3. preserve every original K>=1 direction, complete W, the full old baseline, and the R52 short/long disjoint receiver classes in one shared ledger;
4. audit c=4,m=4,g=1 and all remaining m/c exclusions against their exact inherited R36/R50/R51/R55 lemmas.

No Lean result or arbitrary-n theorem is claimed by this partial note. The fixed conjecture remains OPEN.
