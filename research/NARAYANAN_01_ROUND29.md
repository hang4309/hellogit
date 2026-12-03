# Narayanan round 29: aggregate slack rerouting for a two-orientation zero-domino group

Date: 2026-12-02 (UTC+8). Research branch only. The arbitrary-n symmetric 0/1 Narayanan inequality remains open. All writes in this round explicitly target `narayanan-01-20261201`. No Lean/Lake/CI run, no main/CRIM/PR #5 change, no issue comment, and no external contact.

## 1. Remote baseline and protected refs

Starting research HEAD: `a4d57e0fddafe6aa0b3f3dc05b13e1ba51b65552`. HANDOFF, ROUND28, ROUND27, ROUND25 and ROUND21 were read. main and PR #5 were read-only checked. The research branch was the only write target. Issues #20–#24 remain open; no related issue after #24 was found. PR #5 remains open, Draft, unmerged. No main ref update or main write was made.

## 2. Exact inverse-slot formula for a zero-domino target group

Fix a ROUND25 zero-domino source group. Its selected unlabelled induced odd cycle is \(Q\), of odd length \(L\ge5\); its retained directed long-even-cycle family is \(E\). For every \(v\in Q\), let \(t_v\) be the target obtained by deleting v, pairing \(Q-v\) consecutively, and making v the singleton path. The two orientations of Q are two distinct source rows, and both have exactly the same L target columns \(t_v\).

For a directed even cycle
\[
R=(r_0,r_1,\ldots,r_{q-1}),\qquad q\ge4,
\]
keep the **indexed directed three-edge arcs**
\[
\mathcal A(R)=\{(r_j,r_{j+3}):j\in\mathbb Z/q\mathbb Z\}.
\]
Do not quotient these arcs by unordered endpoint pairs. In particular, when q=6, j and j+3 give opposite directed arcs with the same unordered endpoint pair, and both are distinct inverse slots. For q=4, the endpoints of a three-edge arc are adjacent along the complementary one-edge arc, but the three-edge arc is still a distinct indexed arc.

Define
\[
b_R(v)=\#\{j: vr_j,vr_{j+3}\in E(F)\}.
\]
The ROUND21 inverse reconstruction says that an I inverse using R is legal exactly at these indexed arcs; each legal arc gives two orientation identities. Each inverse edge has weight
\[
\frac1{4(q-1)\Phi(E)},\qquad
\Phi(E)=\sum_{R\in E}\frac{|R|}{2(|R|-1)}.
\]
Therefore the full old-I column load satisfies
\[
\boxed{
H_I(t_v)\le
\sum_{R\in E}\frac{b_R(v)}{2(|R|-1)\Phi(E)}.
}
\]
This sums every possible inverse slot, including sources that later fail original-\(\Gamma\) qualification or are not retained. Restricting to the actual retained old-I table can only decrease the load.

Since \(\sum_R q_R/[2(q_R-1)\Phi(E)]=1\), the residual old-I column capacity \(c_v=1-H_I(t_v)\) obeys
\[
c_v\ge
\sum_{R\in E}\frac{\beta_R(v)}{2(q_R-1)\Phi(E)},
\qquad \beta_R(v)=q_R-b_R(v).
\]

Let \(D_R(v)=N_G(v)\cap V(R)\). An indexed three-edge arc is excluded from b exactly when at least one endpoint lies in \(D_R(v)\). Every vertex \(r\in D_R(v)\) occurs as the first endpoint of the arc indexed by r and as the second endpoint of the arc indexed by \(r-3\). These are two distinct indexed arcs for every even q>=4, including q=6 where the unordered endpoint pair repeats. Thus
\[
D_R(v)\ne\varnothing\quad\Longrightarrow\quad \beta_R(v)\ge2.
\]
Put
\[
n_R(Q)=|\{v\in Q:D_R(v)\ne\varnothing\}|.
\]
Summing over all roots gives the graph-structural lower bound
\[
\boxed{
\sum_{v\in Q}(1-H_I(t_v))
\ge
\sum_{R\in E}\frac{n_R(Q)}{(|R|-1)\Phi(E)}.
}
\tag{29.1}
\]
This condition is directly checkable from G-cross-neighborhoods; it does not require enumerating every three-edge arc. It is sufficient, not necessary. The sharper exact criterion is the left side itself.

## 3. Aggregate two-row rerouting theorem: old I flow is not reduced

Let \(c_v=1-H_I(t_v)\) be the actual residual capacity at t_v after the complete old-I table is fixed. Suppose
\[
\boxed{\sum_{v\in Q}c_v\ge2.}
\tag{29.2}
\]
Then the two orientation rows of the zero-domino source group can both be assigned unit mass to the targets \(t_v\), without changing a single old-I edge.

Indeed choose \(x_v=c_v/\sum_{u\in Q}c_u\). Then
\[
\sum_vx_v=1,\qquad 2x_v\le c_v.
\]
Send \(x_v\) from each of the two orientation rows to t_v. Both rows have total one, and the combined new load at t_v is \(2x_v\le c_v\). The old I load remains exactly \(H_I(t_v)\).

The target groups of distinct zero-domino source pairs are disjoint: from a target, the singleton root plus all domino endpoints recover the selected undirected support Q; the retained directed odd cycles and even cycles are also visible in the target; and the fixed lexicographic selector certifies that Q was the selected cycle. Only the two orientations of that one selected Q share the group. Thus every group satisfying (29.2) can be processed simultaneously, with no cross-group competition and no repeated charging of an old I source.

Combining (29.1) and (29.2), a simple sufficient graph-structural gate is
\[
\boxed{
\sum_{R\in E}\frac{n_R(Q)}{(|R|-1)\Phi(E)}\ge2.
}
\tag{29.3}
\]
This is a strict unbounded group-flow theorem. It is not a rephrasing of a Hall condition: it gives an explicit source-row flow and a computable lower bound on the residual capacities from G-cross-edges.

## 4. [ROUND34 RESTORATION] C5/C4 complete-F-join candidate (ambient F-triangles permitted)

The following family realizes the mechanism and has unbounded order.

### 4.1 Source graph and configuration

Take:
- \(Q=C_5\), an induced F-cycle;
- \(R=C_4\), the sole retained directed even cycle;
- four further vertex-disjoint induced odd F-cycles \(S_1,\ldots,S_4\), of arbitrary odd lengths \(s_j\ge5\).

Choose the fixed vertex order so that Q is lexicographically least among these five odd-cycle supports. The source has these five odd cycles, no triangle or 2-cycle source component, the even-cycle family \(E=\{R\}\), no old 2-cycles, and empty residual path.

Specify G/F on the core \(Q\cup R\):
- \(F[Q]=C_5\), so \(G[Q]=\overline{C_5}=C_5\);
- \(F[R]=C_4\), so \(G[R]\) is the opposite-edge matching;
- choose a bijection between \(Q\setminus\{v_0\}\) and \(R\), and make exactly those four cross pairs G-edges; all other Q-R pairs are F-edges. In particular \(v_0\) has no G-neighbor in R.

For each \(S_j\), keep \(F[S_j]=C_{s_j}\), and add exactly one F-edge from \(S_j\) to the core; make every other S_j-to-core pair a G-edge. There are no cross F-edges between distinct S_j. Then F is connected, each listed odd cycle remains induced, and each S_j has only one F-edge to the six core vertices. The lengths \(s_j\) are arbitrary odd integers at least five, so the family has unbounded order.

For the five roots of Q:
- \(D_R(v_0)=\varnothing\), so \(b_R(v_0)=4\);
- for each \(v\ne v_0\), \(D_R(v)\) is a singleton, which blocks exactly two of the four indexed arcs, so \(b_R(v)=2\).

Consequently **there are zero E-safe roots**: every root has at least one legal three-edge-arc inverse (indeed v0 has all four).

### 4.2 Exact old-I load at the exceptional root v0

For a target \(t_{v_0}\), an I inverse must use the only even cycle R. There are four indexed three-edge arcs and two old-odd orientations per arc, hence exactly eight formal inverse identities.

Every one is an admitted ROUND21 source row. For a chosen borrowed pair p (the middle two vertices of the corresponding three-edge arc), the old source has:
- the old odd triangle \(Q'= \{v_0\}\cup(R\setminus p)\);
- three matching pairs: p and the two dominoes on Q-v0;
- the four retained cycles S_j;
- no old long even cycle, so \(A=(3+1)/(2\cdot3)=2/3\).

Its Q'-to-matching G-edge count is exactly
\[
r_{Q'}=
\underbrace{2}_{G[R]\text{ across }R\setminus p\text{ and }p}
+
\underbrace{2}_{G[Q]\text{ from }v_0\text{ to }Q-v_0}
+
\underbrace{2}_{\text{the two Q--R matching cross-edges}}
=6.
\]
Thus its ROUND21 row lower-bound contribution from Q' is
\[
K_{Q'}=\frac{3-r_{Q'}/3}{2/3}
=\frac{3-2}{2/3}
=\frac32.
\]
For each S_j, there are six matching endpoints in the core and all but at most one of the \(6s_j\) S_j-to-core pairs are G-edges. Hence \(r_{S_j}\ge6s_j-1>3s_j\), so its K contribution is zero. Also, only one F edge joins S_j to the core, so no I output can use S_j as the operated odd cycle: an I move needs two F cross-edges from the two Q-neighbors to a borrowed pair. Therefore \(K_k=3/2\ge1\), and all eight formal inverse rows are admitted; no old S/C/P or modern A/P/B row enters this target because it has four retained odd cycles, and F-connectedness excludes component extension.

Here
\[
\Phi(\{R\})=\frac4{2(4-1)}=\frac23,
\qquad
w_I=\frac1{4(4-1)\Phi}=\frac18.
\]
There are exactly eight admitted inverse edges and no other current row family in this target spectrum. Therefore
\[
\boxed{H_I(t_{v_0})=1.}
\]
This is a genuinely saturated old-I column.

### 4.3 The other four columns have at least one-half residual capacity

For every \(v\ne v_0\), \(b_R(v)=2\). There are at most four inverse identities, each of weight 1/8, so
\[
H_I(t_v)\le\frac12,
\qquad c_v\ge\frac12.
\]
At v0, \(c_{v_0}=0\). Thus
\[
\boxed{\sum_{v\in Q}c_v\ge4\cdot\frac12=2.}
\]
The structural gate (29.3) gives the same result:
\[
\Phi(\{R\})=\frac23,\quad n_R(Q)=4,\quad
\frac{n_R(Q)}{(4-1)\Phi}=\frac4{2}=2.
\]

The zero-domino target load at every root is
\[
h_0(t_v)=\frac2{|Q|}=\frac25.
\]
Uniformly reserving \(2/5\) at every root would make the saturated column t_v0 carry \(1+2/5>1\). There are no two E-safe roots to use the older safe-root construction.

Instead, send each of the two Q-orientation rows with weight \(1/4\) to each of the four targets \(t_v\), \(v\ne v_0\), and send zero to t_v0. Each row has total one. Each of those four columns receives total new load \(1/2\), exactly within its guaranteed residual capacity. **No old-I edge is scaled, deleted, or moved.** The saturated column is simply avoided.

This is a strict unbounded no-reduction flow result for a family with zero E-safe roots and a genuinely overloaded per-column uniform reservation. The family is unbounded as any \(s_j\to\infty\).

## 5. Comparison with ROUND24–ROUND28: exact novelty boundary

Do not overstate the source-domain novelty.

- **ROUND24 safe-root route:** does not apply; this family has zero E-safe roots.
- **ROUND25 uniform I scaling:** for the inverse rows here m=3, so its factor is \((2m-3)/(2m-1)=3/5\) and its sufficient selected-I threshold is \(K_k\ge5/3\). These inverse rows have \(K_k=3/2\), so they lie outside that stated high-margin selected-I subdomain. The present group flow keeps them as external old-I load and uses the aggregate residual across roots.
- **ROUND27 exact target-local scaling:** this family does satisfy its exact row condition. Each inverse row has \(W_I\ge3/2\). If the borrowed pair is p in R, the root v0 passes the exact inverse test; either other root x in \(R\setminus p\) has three F-neighbors among Q-v0 (the Q-R cross relation is a matching, with all other cross pairs in F), so it fails the required “exactly two root-neighbors, at the path endpoints” test. If the borrowed pair is either Q-domino, the four remaining matching endpoints are p plus the other Q-domino; their induced F-subgraph has at least four edges (the two internal pair edges plus at least two Q-R cross edges), not the required induced P4. Thus the only genuine collision is the borrowed pair p at root v0. It has at most four actual I outputs, each of weight 1/8, so \(\ell_{\rm exact}\le(2/5)(4/8)=1/5\), and \(W_I-\ell_{\rm exact}\ge13/10>1\). Thus ROUND27 already certifies this source family after scaling the affected I column.
- **ROUND28 coarse row-loss bound:** here k=5,m=3, so its simple sufficient threshold is \(K_k\ge1+12k/(2m-1)=13\), far above \(3/2\); it does not certify these rows. Its exact proportional column rule still can scale the saturated t_v0 column.

Accordingly, the strict new statement is **not a new set of source rows beyond ROUND27**. It is a stronger allocation property: for this explicit unbounded family, the two zero-domino rows can be added while preserving the entire old-I flow unchanged, even though one target is saturated, no root is E-safe, and uniform per-column reservation overflows. This is the precise additional guarantee proved in ROUND29.

## 6. First remaining obligation

For a general zero-domino group, prove a usable structural lower bound for
\[
\sum_{v\in Q}(1-H_I(t_v))
\]
or identify when it is below two. Formula (29.3) supplies one sufficient condition. The next step is to sharpen it using the actual root neighborhoods \(D_R(v)\) and their indexed three-arc coverage, and to combine groups only after verifying target-group disjointness.

If the aggregate capacity is below two, determine the exact deficit
\[
\delta_Q=\max\left(0,2-\sum_{v\in Q}(1-H_I(t_v))\right)
\]
and relate it to the actual surplus of old I rows or legal alternate positive targets. No general proof that every group has aggregate capacity at least two is obtained. No global theorem that all old I rows can be kept unchanged is claimed.

## 7. Evidence status

Strict analytic:
- the ROUND21 indexed-arc formula for actual I inverse-column upper load;
- the aggregate two-orientation group-flow theorem under \(\sum_v(1-H_I(t_v))\ge2\);
- the graph-structural sufficient gate (29.3);
- the explicit unbounded C5/C4/four-odd-cycle family with zero E-safe roots, one saturated old-I column, and an unchanged-old-I rerouting;
- the exact K and inverse-edge calculations for the eight saturated-column inverse rows.

Comparison only:
- the explicit family is not new source-domain coverage beyond ROUND27's exact target-local sufficient condition; ROUND29 adds preservation of the full old-I flow.

Not proved:
- aggregate capacity at least two for every zero-domino group;
- a universal deficit-recovery theorem when the aggregate is below two;
- universal preservation of all boundary I rows;
- k=3 shared short-cycle columns and the arbitrary-n Narayanan inequality.

No finite graph-order enumeration was used. No Lean, Lake, or CI was run.

## 8. Post-publication Issue #25 audit

Issue #25 appeared after the initial Round-29 commit and was read directly. It remains open with zero comments and was not commented on or closed.

Its comparison of ROUND28's sufficient conditions is correct and has been repaired in ROUND28 and HANDOFF:
- \(K_k\ge1+12k/(2m-1)\) is subsumed by ROUND25's \(K_k\ge1+2/(2m-3)\) for all \(m\ge3,k\ge5\), so it is no longer called new coverage;
- the \(W_I\)-based bound is better than uniform scaling of actual \(W_I\) only when \(\sum_iA_i^{-1}<(2m-1)/[3(2m-3)]\). The parameter region is nonempty (k=5,m=3,L_i=5,E=13 copies of C4), but no actual source row in the numerical gap has been constructed, so no source-domain coverage is claimed;
- ROUND25 §6's \(W_I\), \(K_k\), and \(\ell_{\rm exact}\) expressions now have correct math delimiters.

No Lean, Lake, or CI was run.


## 9. Round-30 continuation

ROUND30 resolves a useful class of aggregate-deficient groups: for one retained even cycle R and \(m\ge8\), aggregate residual \(C_Q<2\) forces every I inverse channel into the group to have \(K_i\ge3/2\). This permits uniform reservation only on deficient-group columns while keeping every old I row above one. For multiple E, the same argument works under the explicit condition
\[
m(q_R-3)\ge2q_R-10+\frac{11}{2}(q_R-1)\Phi(E)
\quad\forall R\in E.
\]
The same source-domain is already covered by ROUND25/27; ROUND30 improves preservation of old I flow on successful groups. Full details: [NARAYANAN_01_ROUND30.md](NARAYANAN_01_ROUND30.md).


## 10. [WITHDRAWN BY ROUND34] Round-33 admissibility correction — C5/C4 witness withdrawn

The explicit C5/C4 complete-F-join construction in §4 is **not an admissible ROUND25 zero-domino source**. ROUND25 §2 requires F to have no triangles. A complete F-join between Q and a C4 R creates a triangle \(v-a-b-v\) for every \(v\in Q\) and every F-edge ab of R. Therefore the displayed saturated-column family and its claimed ROUND29 graph-theorem witness are withdrawn as source examples. The abstract aggregate residual estimate and two-orientation group-flow lemma remain valid conditional statements for admissible source groups. See ROUND33 §2.


## ROUND34 source-domain qualification
Any claim in §9 that the same source domain is already covered by ROUND25/27 is not established on the original ROUND25 domain. The ROUND33 argument relied on the stronger ambient condition that F has no triangles. ROUND25 only excludes triangle cycles from the selected source cover. The relationship of ROUND29 successful groups to ROUND30/27 remains unresolved on the original domain. See [ROUND34](NARAYANAN_01_ROUND34.md).
