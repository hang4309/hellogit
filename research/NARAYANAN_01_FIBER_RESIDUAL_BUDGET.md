# Round 10 author draft: an exact total budget for a complete five-point fiber

Status: mathematical author draft, prepared for a fresh independent review. This is a local residual-allocation theorem, not a proof of Narayanan's conjecture. No new graph family with a genuinely post-round-9 deficient B source has been established. No Lean, Lake, CI, graph-order enumeration, repository write, or remote write is used here.

The original goal remains `per(I+Adj(G)) >= H(G)` for every finite simple undirected graph, with H counting ordered Hamilton vertex permutations. This note retains the original objects and the original qualification of O by Gamma >= 1; an actual row q >= 1 does not replace that qualification.

## 1. Inputs and the precise current table

Read-only inputs are the current HANDOFF, `NARAYANAN_01_B_LOW_RESIDUAL_HALL.md`, `NARAYANAN_01_B_FIVE_VERTEX_SWITCHING.md`, and `NARAYANAN_01_ACTUAL_T2_AMPLIFICATION.md` from the research checkout at baseline `3364154a936ea237b5edb4309e5bc7293f2cc3a7`. Their established inverse-slot and zero-old-I local-row estimates are used as inputs; their old proofs and old diagnostics are not rerun.

Fix even e >= 6, n=e+5, and F=the complement of G. Directed long cycles are identified only under rotation; their reverses remain different. Two-cycles have no extra direction.

Let f be the **entire current table**, including O, A*, P*, B*, all round-8 additions, and the applicable round-9 transfers. Every current source has row exactly one and every actual target has column at most one. This includes modern rows already covered by an I/D allocation; they cannot be omitted merely because they are not in O.

For a concrete directed e-cycle R, put S=V(F)\V(R). The local source family is

    M(S,R) = P(S,R) union B(S,R),

containing all legal directed five-cycles on S with R, and all legal directed triangles plus their complementary two-cycle on S with R. Let L(S,R) consist of the actual local V/D targets:

* root v in S, a directed four-cycle on S\{v}, and the unchanged R;
* root v in S, a perfect matching on S\{v}, and the unchanged R.

Here B's I targets are precisely the V pool. All target edges must belong to F. The target itself identifies its unique e-cycle, hence R and S. Therefore distinct concrete fibers have disjoint L sets, and their P/B source sets are also disjoint. No target receives a fiber label or an extra copy.

Choose any finite set of fibers. Fibers with an empty M set require no replacement and are omitted; every remaining local pool is nonempty. Remove the **whole current row** of every current P or B source belonging to their M sets, including its C/M/J edges outside the local pool. Write M_sel for this source union. Every other current row remains unchanged. Define, for a selected local target t,

    h(t) = sum_{u in U\M_sel} f(u,t),
    H(S,R) = sum_{t in L(S,R)} h(t).

Thus h is the complete actual outside occupation after the selected modern rows are removed. It is not a count of formal inverse slots, a new source qualification, or a separate allowance for each old ancestor. In the standard tables the only outside occupants of these local spectra are the eligible old I rows, but the theorem uses the full definition above and does not need that simplification.

Old independent-odd-component extensions are handled as in round 8: if that extension already covers every possible B, there is no remaining B domain on which to restart this replacement. Nothing here reallocates their reserved images without the established compatibility argument.

## 2. A zero-old-I joint table with strict column slack

The established five-point inverse-slot lemma provides local unit rows as follows. For P use inverse-degree weights 1/d_P(t), divided by that source's full local inverse-degree sum K_P(p). For B use 1/d_B(t), divided by K_B(b), with D alone in the no-Hamilton-five-cycle case. All inverse degrees count every legal local source, with both directions and all matching identities.

Call the resulting joint table g_0. Its source rows are one. The two source types pay the same actual column, giving these upper bounds:

| F[S] | P column bound | B column bound | Joint beta < 1 |
|---|---:|---:|---:|
| K5 | 8/15 | 4/9 | 44/45 |
| A proper subgraph with a Hamilton five-cycle | 2/5 | 4/9 | 38/45 |
| K5 with one edge deleted, using its sharper counts | 2/5 | 2/5 | 4/5 |
| No Hamilton five-cycle | 0 | 4/5 | 4/5 |

For K5 every local target has both kinds of predecessors and the column sum is **exactly** 44/45. There are 24 P sources, 20 B sources, 30 V targets, and 15 D targets. Explicitly, a P row uses five D edges of weight 1/15 and five V edges of weight 2/15; a B row uses three D edges of weight 1/9 and twelve V edges of weight 1/18. These are the same true local inverse-slot relations, not newly marked positive objects.

For any nonempty subset X of the local modern sources,

    |X| = sum_{s in X,t in N_loc(X)} g_0(s,t)
         <= beta |N_loc(X)| < |N_loc(X)|.

Both cardinalities are integers, so

    |N_loc(X)| >= |X|+1.                                  (1)

This strict **integer** surplus is the extra content used below. It permits an arbitrary distribution of one unit of outside occupation over the entire pool; it is stronger than requiring the same residual lower bound separately in every column.

## 3. Total-budget theorem and an explicit common table

**Theorem.** If H(S,R) <= 1 in every selected fiber, all its P/B sources can be covered using its actual local V/D relation, while keeping every outside current source row unchanged. All the selected fibers may be processed simultaneously, even if they share old ancestors. For a K5 fiber, H(S,R) <= 1 is also **necessary** when the outside occupation is fixed and every one of its 44 P/B rows is required to use this local pool.

### 3.1 A matching avoiding any prescribed actual target

Fix a selected fiber and any target t in L. Removing this one target decreases every neighborhood size by at most one. Equation (1) therefore gives Hall's inequality for all local modern sources in L\{t}. Fix a deterministic source/target order and let M_t be the first matching covering all local sources while avoiding t, for example the matching selected by a prescribed deterministic augmenting procedure.

No extra target or marked slot is created: t is one of the actual original positive objects. M_t is a finite matching in the already defined local relation. For K5 it uses all 44 other targets, since there are exactly 44 sources and 45 targets.

Let k=|L| and H=sum_t h(t)<=1. Put

    p_t = h(t) + (1-H)/k.

These numbers are nonnegative, sum to one, and satisfy p_t>=h(t). Define

    g(s,u) = sum_{t in L} p_t 1_{(s,u) in M_t}.             (2)

Every source row of g is exactly one. The matching M_u does not use column u, and each other matching uses it at most once. Hence

    sum_s g(s,u) <= 1-p_u <= 1-h(u).                       (3)

For K5 the first inequality is an equality. Adding the unchanged outside table gives column at most one. This proves sufficiency without requiring a uniform lower bound on the individual free capacities.

Given the graph and the fixed object order, the table and final joint matching can be recomputed deterministically. This is a shared-table recovery statement. It does not claim that an unmarked local target alone reveals one inverse slot in a single local step.

### 3.2 Exact K5 necessity and the scope of a failed local cut

For K5 the 45 actual local columns have remaining total capacity 45-H. All 44 local source rows require total mass 44. Therefore a local-only allocation requires

    44 <= 45-H,

equivalently H<=1. Combined with (2), this is an **exact local criterion**, with arbitrary nonuniform occupation:

    all 44 local K5 P/B unit rows fit in their local pool
         if and only if H<=1.                            (4)

If H>1, the full set of these 44 sources is a strictly deficient cut for this fixed local-only problem. It is not a deficient cut for the complete residual relation, which can change outside rows and use C/M/J, other I columns, or longer alternating chains. It says nothing by itself against the original permanent inequality.

For noncomplete five-point supports, H<=1 is sufficient. No necessity claim is made; some such fibers have much larger total surplus.

### 3.3 Several fibers and mixed source subsets

The local pools are disjoint actual target sets. Replace all their selected modern rows by (2) at once; all outside unit rows remain unchanged. An old source shared by many fibers still has its one original current row. Only the different portions of that row in disjoint target pools enter their h values.

More quantitatively, if X_j is a nonempty modern source subset in fiber j, then

    sum_{t in N_loc(X_j)} (1-h(t))
      >= |X_j|+1-H_j.                                    (5)

Summing (5) over any set of active fibers gives a surplus at least sum_j(1-H_j), without multiplying the capacity of a shared target or assigning a private pool to a source type. The table proof then covers every subset mixing the new modern sources with arbitrary unchanged current sources.

## 4. Partial old-row release is enough; complete clearing is unnecessary

This section is a conditional, quantitative extension of round 9's full-row transfer. It does not assert that its hypotheses hold for every residual B.

Start with the complete current unit table f. Choose old sources Z whose alternative edges are actual original non-I S/C/P edges. Let i_o be the current I-row mass of o, and b_o=1-i_o its current non-I mass. Remove the rows of Z temporarily and retain every other current row. On the chosen alternative targets define

    c_Z(t) = 1-sum_{u in U\Z} f(u,t),
    d_Z(t) = #{o in Z : t is a chosen alternative of o},
    a(o,t) = c_Z(t)/d_Z(t),
    R_o = sum_t a(o,t).

Only actual edges use these denominators. Assume R_o>=b_o for every o. This assumption is essential: an arbitrary equal split of available columns need not preserve the source's old non-I mass. Define

    delta_o = max(0,1-R_o),
    g_o = i_o-delta_o >= 0.

Put a(o,t)/max(1,R_o) on the non-I alternatives. Their row is min(1,R_o). If i_o>0, multiply every current I edge of o by delta_o/i_o; if i_o=0, the assumption forces R_o>=1 and no I edge is needed. Every replaced source again has row one. Alternative columns pay at most c_Z, and I edges never increase. Thus this partial release preserves all current rows and column capacities.

For a selected modern fiber j, let

    p_oj = [sum_{t in L_j} f_I(o,t)]/i_o   if i_o>0,
    p_oj = 0                              if i_o=0.

The local pools are disjoint, so sum_j p_oj<=1. The outside occupation after the partial old-row change and removal of the selected modern rows is exactly

    H'_j = H_j-sum_{o in Z} g_o p_oj.                       (6)

Consequently, the explicit condition

    H_j-sum_{o in Z} g_o p_oj <= 1 for every selected j      (7)

allows all their local P/B rows to be filled by Section 3. Unlike full clearing, (7) does not require R_o>=1 for every old ancestor. Each ancestor's total released I mass g_o is split among its actual old incidences; it cannot be credited in full to several fibers.

The root-degree mechanism of round 9 supplies an analytic version. If outside old edges on the chosen, modern-free two-odd targets are at most 1/D_*(a,b), and every complete actual O inverse set satisfies m_O(t)<=kappa(t)<=D_*(a,b), one may use 1/kappa(t) instead of a(o,t). For a root v and target odd cycles A,B,

    kappa(t) = min(D_*,
      2 d_A d_B+c_A+c_B+1_{|A|=3}d_A+1_{|B|=3}d_B)

is the established common bound, counting S/C/P together. Let W_o=sum_t 1/kappa(t). If W_o>=b_o, the same proof uses R_o=W_o. Selected edges are at most 1/kappa, unselected old edges are at most 1/D_*<=1/kappa, and the whole actual column has at most m_O predecessors. The actual inverse sets are filtered by the original O qualification.

If previous amplifications make the outside-edge bound false, one must use the full c_Z construction or include the affected old rows in the same change. Modern occupation, if present, remains in c_Z. No new copy of the double-odd pool is introduced.

## 5. Original Gamma filtering gives an exact local charge formula

This section specializes H to the standard post-round-8/9 tables, where old I edges have only been scaled uniformly within a row or removed, and no old I edge has increased above its original weight. The definition of H in Section 1 remains valid without this specialization.

Write R=(r_0,...,r_{e-1}) and let i be a slot with vr_i and vr_{i+3} in F. The associated inverse odd cycle Q_vi has length e-1: remove the consecutive pair r_{i+1},r_{i+2}, insert v into the remaining directed path, and allow its two old orientations. A D ancestor retains a perfect matching on S\{v}; a V ancestor retains a directed four-cycle there. Every candidate must still be checked for its **original Gamma qualification** and the actually selected old certificate. The apparent B identity in a V column is excluded by the established global old-row bound below one.

Write an old I edge as mu_o times its original weight. In these standard tables 0<=mu_o<=1: initially mu_o=1/q_o, non-I prioritization replaces it by (1-eta_o)/i_original when eta_o<1, and full round-9 release sets it to zero. Let A_D(v,i) be the sum of mu_o over the eligible D ancestors for this slot, all perfect-matching identities and both orientations included. Let A_V(v,i) be the analogous sum over eligible V ancestors, all directed-four-cycle identities included. Then the exact full-pool old charge is

    H(S,R) = (1/(2e)) sum_{v,i} A_D(v,i)
           + (3/(2(7e-4))) sum_{v,i} A_V(v,i).             (8)

Only actual old sources with current positive I weight contribute. An ancestor shared by different outputs contributes its actual edge weight at each different output; it does not contribute a fresh unit row in each pool.

For K5, A_D(v,i)<=6 and A_V(v,i)<=12. Therefore, with

    z_v = #{i : vr_i,vr_{i+3} are in F},

we obtain the useful but coarser bound

    H(S,R) <= [3/e+18/(7e-4)] sum_{v in S} z_v.             (9)

Replacing sum_v z_v by 5 max_v z_v recovers exactly the old K5 threshold

    max_v z_v <= e(7e-4)/[15(13e-4)].

Thus (4) contains that old sufficient range while retaining the actual eligibility filters, current row scales, and nonuniform root/column occupation. Equation (8), rather than a large formal z alone, is the relevant charge. No assertion is made that (8) or (9) has already produced a new graph-realizable post-rule deficient B family.

## 6. Strict separation from the fixed-row rule in a local capacity model

The new joint criterion is not algebraically identical to keeping the current normalized P rows and testing each B by Lambda. This can be seen on the single fixed K5 local incidence graph.

Put artificial outside occupation lambda on one D target t0 and zero on the other 44 targets, with 0<=lambda<=1. Give P only its local D/V channels, and suppose B has no separately used J mass. Exactly eight P sources meet t0. Their P row before normalization is (15-lambda)/8; the other sixteen rows are 15/8. Take B whose triangle is the root of t0 plus one matched pair of t0, with the other pair as its original two-cycle. Besides t0, this B has two D and twelve V targets. At each of those targets exactly half the P predecessors also meet t0: 4 of 8 on each D target and 2 of 4 on each V target. These counts follow by the two choices of where to insert the released vertex, or by the four block-orientation choices in the D inverse grid.

Its fixed-row B value after the old P normalization is exactly

    Lambda(lambda)
      = 2[1-4/(15-lambda)-4/15]
        + (1/4)(1-lambda)[1-8/(15-lambda)]
      = [945-208 lambda+15 lambda^2]/[60(15-lambda)].        (10)

At lambda=1/3 this is 329/330<1, while H=1/3 and the joint local theorem covers all 44 sources. At lambda=1 it is 94/105<1, while the matching avoiding t0 covers all 44 sources.

**Scope restriction:** these are artificial capacity patterns on the true K5 local relation. This calculation has not constructed a graph whose actual Gamma-qualified old ancestors and all earlier transfers realize that occupation, nor established the absence of further C/M/J contributions in such a graph. It is a strict comparison of two local allocation rules, not a new deficient B family and not a counterexample to any full Hall statement.

## 7. The first remaining global obligation

The exact local criterion identifies a sharper fork after the previous rules.

* If the complete actual outside charge of a K5 fiber is at most one, all its P/B sources can be jointly filled, regardless of a failed fixed-row Lambda value.
* If that charge exceeds one, unchanged outside occupation cannot coexist with all 44 local rows using only the local pool. One must release at least H-1 mass from that pool, use genuine nonlocal outputs for some modern rows, or combine both. Equation (7) is an explicit partial-release target.

What is not proved is that the old sources and the nonlocal modern outputs always supply the required releases, especially across many high-charge fibers sharing the same ancestors and the same double-odd columns. The equations sum each ancestor's available release only once. The exact complete-relation mixed cut remains open beyond these quantitative sufficient conditions.

The eta=0 bridge carrier is not used as a counterexample: separate round-10 work proves its associated B already covered. The overall Narayanan conjecture, other low-Theta/low-Psi sources, other odd lengths, multiple odd cycles, and nonempty residual paths remain open at the scope recorded in the existing handoff.

## 8. Evidence scope

The proof is finite combinatorial reasoning valid for every e and any number of concrete fibers. A small author diagnostic builds only the fixed 5-vertex K5 local incidence graph and checks the inverse degrees and a few exact rational capacity formulas. It does not enumerate ambient graphs, assert original Gamma qualifications, or replace the analytic theorem. This is author evidence, not an independent PASS. Fresh review should check the whole-row removal, the strict integer surplus, the exact K5 necessity, shared-ancestor accounting in (6), the R_o>=b_o condition, and the qualification restrictions in (8).
