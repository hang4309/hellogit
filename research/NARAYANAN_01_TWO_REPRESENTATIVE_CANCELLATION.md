# Two representatives per odd complement cycle: an injective cancellation criterion

Date: 2026-12-02 (UTC+8). This is a separate sufficient graph-class criterion for the original symmetric 0/1 target. It is not a proof for arbitrary graphs and does not replace the round-11 main task.

## 1. Exact condition

Let C(G)=\operatorname{per}(I+\operatorname{Adj}(G)) and F=\overline G. A directed odd cycle means a cycle of odd length at least three, considered up to rotation; its two orientations are distinct. For a vertex r, let \mathcal O_r be the family of undirected odd cycles of F that avoid r. For the empty-path case, use a sentinel \bot and let \mathcal O_\bot be all undirected odd cycles of F.

Call x eligible for Q at r if x\in V(Q) and xr\in E(G). For r=\bot, every x\in V(Q) is eligible.

Assume that, for every r\in V(F)\cup\{\bot\}, there is an assignment
\[
Q\longmapsto \{x_Q^+,x_Q^-\}
\]
for all Q\in\mathcal O_r such that:
- x_Q^+ and x_Q^- are distinct and both eligible for Q at r; the labels + and − are fixed to the two orientations of Q;
- the two-element sets assigned to different undirected cycles are pairwise disjoint.

Equivalently, the bipartite incidence graph between \mathcal O_r and eligible vertices, with each cycle requiring capacity two, satisfies
\[
\left|\bigcup_{Q\in\mathcal X} E_r(Q)\right|\ge 2|\mathcal X|
\quad\text{for every }\mathcal X\subseteq\mathcal O_r.
\]
Here E_r(Q) is the set of eligible vertices of Q. This is precisely the capacitated Hall condition; it is not an additional graph-theoretic assertion.

**Theorem.** If the condition holds for every r and for \bot, then
\[
\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G).
\]
The theorem uses the original ordered Hamilton-list convention, including both path orientations, fixed points, transpositions, and H(\varnothing)=1.

## 2. Injective sign-reversing transformation

Use the signed complement-cycle identity
\[
C(G)-H(G)=
\sum_{\substack{\mathcal C\ne\varnothing\text{ vertex-disjoint directed }F\text{-cycle collections}}}
(-1)^{|U(\mathcal C)|}H(G-U(\mathcal C)),
\]
where a 2-cycle is counted once and long-cycle reversals separately. This identity is the round-10 inclusion-exclusion identity; its attribution and relation to the permanent-determinant formula are discussed in Section 4.

Fix a total order on the directed odd cycles and on all finite cycle collections. For each negative configuration (one with odd support), choose its first odd cycle Q. All cycles in a cycle collection are vertex-disjoint, so the residual Hamilton path is disjoint from Q. Let r be its first vertex, or \bot if the residual path is empty. The selected Q belongs to \mathcal O_r.

Write the selected orientation as
\[
Q=(x,v_1,v_2,\ldots,v_{2k}),\qquad x=x_Q^+\text{ or }x_Q^-,
\]
according to its orientation. Delete Q from the cycle collection and insert the k transpositions
\[
(v_1v_2), (v_3v_4),\ldots,(v_{2k-1}v_{2k}).
\]
Each is an actual F-edge because it is an edge of Q. Move x to the front of the residual path:
- if the old residual path is r followed by P', use (x,r,P');
- if it was empty, use the one-vertex path (x).

This is a valid G-path: the only new adjacency is xr, which holds by eligibility. The other directed cycles remain unchanged. The support loses exactly x, so its parity flips from odd to even.

The map is injective. In the image, the first path vertex x identifies a unique undirected Q and its orientation, because all representatives assigned to all cycles are globally disjoint and the +/− representative is fixed by orientation. The fixed table therefore recovers Q and its direction. It also determines the exact pairing of Q\{x}; remove those specified transpositions and restore Q. The second path vertex recovers r when present; a one-vertex residual path identifies the sentinel case. All other cycles and the remainder of the path are unchanged. This remains injective when the original configuration contains several odd cycles: only the deterministically selected one is transformed.

Thus every negative signed contribution injects into a distinct positive (even-support, nonempty) contribution, with the same multiplicity of residual paths. Hence the total positive mass is at least the total negative mass, proving the theorem.

The proof uses a fixed representative table for each r. It does not require a one-step local decoder from an unmarked two-cycle; the representative is the decoding key.

## 3. Two explicit unbounded graph families satisfying the condition

All paths below are internally vertex-disjoint and have no extra edges beyond those stated.

### 3.1 One common edge and many even paths

Let F consist of one edge uv and k\ge2 internally vertex-disjoint u-v paths P_1,...,P_k, each of even length at least four. The odd cycles are exactly Q_i=uv\cup P_i.

For r=\bot, choose any two distinct internal vertices of each P_i. For a vertex r:
- if r=u or v, every Q_i contains r, so \mathcal O_r is empty;
- if r is internal to P_j, Q_j is excluded, and for every i\ne j choose two internal vertices of P_i.

These representatives are pairwise disjoint across cycles. Since distinct path interiors have no F-edges between them, every chosen representative on P_i is G-adjacent to r. Thus the condition holds for every r and the family has unbounded order and arbitrarily many odd cycles.

### 3.2 Triangle with three independent even detours

Let the three triangle vertices be A,B,C. For each side, include both its direct edge and an internally vertex-disjoint path P_AB, P_BC, P_CA of even length at least six. There are no other F-edges.

The odd cycles are exactly seven:
- the three local cycles consisting of one direct side and its detour;
- the central triangle;
- the three cycles consisting of two detours and the remaining direct side.

Each detour has at least five internal vertices. Assign two distinct internal vertices of P_AB to its local cycle and two different internal vertices of P_AB to the composite cycle using P_AB and P_BC. Assign P_BC's four representatives to its local cycle and the composite cycle using P_BC and P_CA. Assign P_CA's four representatives to its local cycle and the composite cycle using P_CA and P_AB. This makes all six noncentral cycles' representatives pairwise disjoint. (Any cyclic permutation of the three composite assignments works.)

For the central triangle, choose two of A,B,C that are not F-neighbors of r. This is always possible when the central triangle avoids r: if r is internal to one detour, it is adjacent in F to at most one triangle endpoint; if r is a triangle vertex, the central triangle contains r and is excluded. These two representatives are disjoint from all detour interiors.

Now check eligibility of the detour representatives. If r is a triangle vertex, every composite cycle and the central triangle contains r; only the local cycle on the opposite side can remain, and its chosen detour vertices have no F-edge to r. If r is internal to P_i, every cycle using P_i is excluded. All representatives for remaining local/composite cycles lie on the other two detours and have no F-edge to r. The central triangle has at least two eligible vertices as above. The sentinel case has no adjacency restriction. Thus the two-representative condition holds for every r.

The graph has exactly seven odd cycles and satisfies the criterion at unbounded order (the three detour lengths can grow).

## 4. Prior-art and scope audit

- Irving and Omar, *Revisiting the Rédei-Berge Symmetric Functions via Matrix Algebra*, Electronic Journal of Combinatorics 32(4) (2025), #P4.43, DOI 10.37236/13841, Proposition 2, gives
  \[
  \mathrm{ham}(D)=\sum_{S\subseteq V}\det((J-A_D)[S])\operatorname{per}(A_D[V\setminus S]).
  \]
  For an undirected simple G, J-Adj(G)=I+Adj(\overline G). This is exactly the determinant-permanent identity used in the branch. The identity is prior art, not a new result here. The signed complement-cycle identity used in Section 2 is a separate inclusion-exclusion expansion, proved elementarily in the round-10 manuscript; it should not be attributed as the literal statement of Proposition 2.
- The 2021 Raghavan REU log mentions previously proved trees and even cycles in a nearby cycle-weight/order-weight investigation. Its surrounding discussion includes a related adjacency-permanent expression and a distinct squared order-weight variant. The existing prior-art audit correctly warns that these remarks do **not** establish the present looped target per(I+Adj(G))>=H(G) for those classes. No transfer of those claims is made here.
- This note proves a sufficient condition and two explicit graph families only. It does not establish that the condition is necessary, that either construction is new, or that the original inequality holds for arbitrary G. No external priority claim is made.

References:
- Irving–Omar paper: https://doi.org/10.37236/13841 and https://arxiv.org/abs/2412.10572
- Raghavan REU log: https://archive.reu.dimacs.rutgers.edu/2021/ar1899/public_html/
- Original target and conventions: audit/priority/NARAYANAN_01_PRIOR_ART.md

## 5. Remaining proof obligations

1. Prove a useful structural sufficient condition for the two-representative Hall inequalities without checking every odd-cycle subfamily.
2. Determine whether the representative criterion can cover a wider class than the two explicit path constructions.
3. Do not use this criterion to claim the arbitrary-graph conjecture. The round-11 main task remains the complete actual outside-occupation budget for a true residual K5 fiber.
