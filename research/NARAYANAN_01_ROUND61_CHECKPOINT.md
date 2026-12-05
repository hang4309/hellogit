# Narayanan R61 checkpoint — exact R50+x, ordinary C4 + actual C16

Date: 2026-12-05 (UTC+8). Research branch only.

## Fixed conjecture and scope

For every n >= 1 and every simple undirected graph G with symmetric 0/1 adjacency,
\[
\operatorname{per}(I+\operatorname{Adj}(G)) \ge H(G),
\]
where H counts directed Hamilton vertex permutations, counts the two orientations separately, and imposes no closing-edge condition. Write F for the complement graph.

**The arbitrary-n conjecture remains OPEN.** This checkpoint is an auxiliary exact-boundary result/candidate on the unchanged R50+x construction, not a proof of the conjecture. Do not start R62. Do not change main, CRIM, PR #5, or the frozen Lakefile. Do not reply to or close Claude issues.

## R61 target

Retain the exact R50+x graph, original selected-support selector, original allocation, all originally K >= 1 old directions, complete W-normalization, and actual physical columns. The residual even profile is {4,16}: one actual directed C4 and one actual directed C16, with Q of length 15 and nine ordinary Q vertices.

The inherited short and long receiver classes remain strictly separated:
- R52 core-singleton short receivers and their shared reserve are used only for short-row repair.
- Ordinary-root receivers are used only for ordinary long-row repair.
- No short receiver is silently counted as an ordinary long receiver, and vice versa.
- No old direction failing its original K >= 1 gate is admitted; no complete W is replaced by a partial normalization.

## R61 conservative analytic ledger

The stronger claim alpha <= 3/5 mentioned in the prior window has not yet been independently covered by the deposited checker/Lean evidence. Until that coverage exists, use the conservative bound alpha <= 2/3. With the exact ordinary-C16 long baseline L <= 4/9 and short baseline C <= 2/9, this gives
\[
C+(1+\alpha)L
\le \frac29+\frac53\frac49
=\frac{26}{27}<1.
\]
Thus the conservative complete ordinary-column margin is 1/27. The stronger 14/15 column bound is NOT adopted unless the full-domain alpha <= 3/5 claim is independently established.

The short baseline remains C <= 2/9. The R52 short receiver repair must retain its own complete shared reserve and remain physically disjoint from ordinary long receivers.

## Independent fixed-core and gap audit supplied for R61

The fixed 12-core has 21 actual F-edges. The six original R59/R60 support cycles and their actual three-edge matching compatibility remain the selector universe; do not enlarge the support list or replace it with an abstract support family.

For c=6,m=3, all-core case:
The matching-count audit is over the 455 actual three-edge matchings on the 12-core, not over six-subsets. For the six original supports and their permitted roots, restricted by r <= 27, it gives 98 matchings with exactly one active deletion set D and 3 matchings with two active D sets, hence 101 qualifying matchings total. Do not relabel this as 98 total matchings or conflate it with a separate six-subset count. The fourth dual-D pattern M={45,78,9-10} has r=28 and fails the original K gate; it is excluded.

The two-gap exit construction is physical and differs by gap length:
- A length-one gap has one ordinary root z between consecutive Q-core vertices u,v. For each actual matching pair {d,d'}, use the two legal attachments (u-d,v-d') and (u-d',v-d), and count both directed orientations for each legal pattern. This gives two patterns and their reversals at that physical root when the required F incidences hold.
- A length-two gap has two ordinary roots. At either root z, let u be its adjacent Q-core vertex and z' its other, ordinary Q-neighbor. One actual crossing edge u-d to an endpoint d of an actual matching pair {d,d'} suffices; z'-d' is present because every ordinary vertex is F-adjacent to every core vertex. Count both directions. The two roots are handled separately; they do NOT need to use the same borrowed matching pair.
- A zero gap has no ordinary singleton root and contributes no ordinary exit. The Q arrangement is admissible only when its direct consecutive core-core edge is actually in F.
- Deduplicate by actual physical directed cycle/receiver and retained matching; count only distinct legal columns and directions. A gap count alone is not an exit certificate.

The exact physical enumeration is now deposited in `audit/narayanan01/round61/check_c6_m3_g0.py` with deterministic output `c6_m3_g0_output.json`. It checks all 120 cyclic orders of the six Q-core vertices and all 20/30 gap vectors in the two profiles, including the actual-F-edge admissibility condition for the zero gap. The minimum original K is 1 and minimum complete W is 37/36 across accepted arrangements.

The single-D minima are 10 exits for (2,2,2,1,1,1) and 14 for (2,2,2,2,1,0). The three double-D rows are exactly:
- M={08,56,79}, T10/V10: inherited h total 3/2, complete-row loss cap 6f, minima 10/16.
- M={08,5x,79}, T10/X2(10): inherited h total 7/5, conservative complete-row cap 8f, minima 12/16.
- M={5x,78,9-10}, W6/X1(4): inherited h total 7/5, conservative complete-row cap 8f, minima 12/16.

Thus single-D rows have at most 4f over at least 10 exits; T10/V10 has at most 6f over at least 10 exits; the other double-D rows have at most 8f over at least 12 exits. This gives the conservative \(\alpha\le2/3\) bound for the complete c = 6, m = 3, g = 0 all-core family. No global 3/5 claim is inferred. The fourth formal dual pattern {45,78,9-10} has r=28 and fails original K>=1, so it is excluded.

For c=7,m=3 mixed borrowed-pair cases:
- For each induced C5 support U, there is no outside d satisfying N_F^core(d) subset U.
- Therefore d has an actual Q-core neighbor in the one-core/two-ordinary gap configuration.
- A length-two gap gives four directed exits; a length-one gap gives two.
- The unique D has loss at most 4f, hence the conservative cap is 2/3.

For c=5,m=4 or c=6,m=4:
- The selected C7 support universe has FIVE supports, including the R54 support C7_5x=(0,1,2,3,4,5,x), x=11. The four earlier supports have roots 1,2,3 with h=2/3; C7_5x has all seven roots 0,1,2,3,4,5,x with h=2/7.
- The exact R54 §10.3 root-to-D table is reproduced and checked in `check_c7_m4.py`. There are 19 distinct deletion sets across the five supports; each has a unique three-edge perfect matching, and the 19 actual D matchings are distinct. Each D's actual prescribed C7 allocation is individually recorded, not replaced by an unsupported global-sum assertion.
- The previously omitted C7_5x root-2 regression uses D={01,34,5x}, h=2/7, Q-core order (2,6,7,8,9), two ordinary vertices in each gap, and borrowed pair {10,p0}. It has r=24, J=0, D_I=144, K=W=2, root matching degree 3 and borrowed-pair degree 1. The two ordinary Q-neighbors give two legal attachment patterns and two directions, hence four actual pool candidates. This is not a claim that H or rho is positive.
- In c=5,m=4, the long-gap contribution is at least 4(l-1) >= 20; the pure ordinary case has at least 40 exits.
- For c=6,m=4, the remaining pair is ordinary-ordinary and the nine ordinary roots give 36 exits; the inherited C7 allocation has one actual active D and h=2/3 or 2/7 according to the selected support.
- The mixed case occurs only at c=5.

For c=5,m=3:
- With g=0, the five gaps of length two and r <= 27 force at least three actual crossing edges, hence at least 12 directed exits.
- The g >= 1 branch is inherited from R55 and must retain its original hypotheses.

These are checkpointed analytic obligations/results from the prior-window independent audit. They are not yet a substitute for the deposited exact checker or a complete Lean/CI evidence chain. Every count must be reconnected to the literal graph, original selector, actual matching, and physical columns before being promoted beyond this status.

## Positive-loss boundary witness (strict positivity only)

A strict-positive-loss witness is recorded on the exact R50+x graph:
\[
Q=(1,o_0,2,o_1,3,o_3,4,o_5,o_6,10,o_7,o_8,x,o_9,o_{10}),
\qquad M=\{08,56,79\}.
\]
Q contains 6 core vertices, namely {1,2,3,4,10,x}, and 9 ordinary vertices. M={08,56,79} has six core endpoints {0,8,5,6,7,9}, disjoint from Q's core vertices. Thus Q together with M occupies 12 core plus 9 ordinary vertices, 21 total. The ordinary C4 and C16 contribute 20 further ordinary vertices, so Q, M, C4 and C16 together occupy 12 core plus 29 ordinary vertices, 41 total. The four independent five-vertex C5 satellites add another 20 vertices, giving 61 vertices in the complete positive-loss witness graph. The ordinary C4 and C16 contribute 20 further ordinary vertices, so Q, M, C4 and C16 together occupy 12 core plus 29 ordinary vertices, 41 total. The four independent five-vertex C5 satellites add another 20 vertices, giving 61 vertices in the complete positive-loss witness graph. The witness data supplied for independent recomputation are
\[
r=27,\quad J=14,\quad D_I=100,\quad K=1,\quad W=25/18,
\quad f=1/100.
\]
The four T10 pools contribute 4f = 1/25 to the row's loss. This is a lower bound on complete-row loss, not an equality for the complete row; any same-matching V10 pool contribution must be separately accounted for. This witness proves only strict positivity for this exact row if the literal embedding, matching, legal attachments, and pool incidences are verified. It does not prove a uniform lower bound for all rows.

## Remaining verification boundary

The prior first remaining mathematical obligation, c=6,m=3,g=0 all-core physical exits, is now closed by the deposited exact fixed-core checker and its row-normalization audit. Together with the c=7,m=3, c=5,m=3, m=4, and inherited easy row classes in the R61 partial proof, the conservative long-row factor is alpha<=2/3. The exact ordinary column is therefore 26/27, provided the inherited R50/R51 per-D allocation bound and R52 short-row disjoint reserve are applied as stated.

The checker deliberately imports the established R50/R51 h-values; it does not pretend to regenerate the full allocation. The complete-row loss bounds include every active D from the same matching, including V10 in the T10/V10 pattern. The T10-only 1/25 witness remains a strict lower bound only.

The remaining gate is evidence sealing: run the exact c6 checker and both pre-existing R61 checkers in CI, byte-compare all three JSON outputs, inspect the 23 Lean axiom results and both negative controls, verify notation and artifacts. The stronger alpha<=3/5 and 14/15 column bound remain withheld.

## Evidence boundary and next artifacts

The c6 checker rebuilds the fixed core edge set, all 455 matchings, the six support/root candidates, original K and complete W, gap incidences, and physical directed exits. It imports the exact R50/R51 h allocation table and applies the inherited shared per-D loss lemma; it does not claim to independently regenerate h/H/rho or the entire source-union allocation.

Lean should formalize only exact local statements actually represented by its definitions: rational identities, finite fixed-core combinatorics where explicitly encoded, and scalar inequalities. Do not claim that Lean proves the graph embedding, selector completeness, all physical exits, complete source-union flow, or the arbitrary-n theorem unless those objects are actually formalized.

CI must compile the exact Lean module, run the checker, compare generated JSON byte-for-byte with the committed output, inspect all #print axioms results, and verify the negative controls. A skipped step, queued job, historical green run, or checker-only pass is not a successful R61 evidence seal.

## R60 audit carry-forward

Claude issue #36 is valid. The R60 checker hard-coded h_T10=1 and H_T10,lower=2f_s; it did not independently derive the R50/R51 allocation or complete source-union flow. The same matching M={08,56,79} also has V10 pools, so four T10 withdrawals prove only ell_s >= 4f_s, not equality for the complete row. The correct R60 documentation correction is already present in the current HANDOFF. Do not reintroduce the overclaim in R61.

## Status

- R61 checkpoint: this document.
- R61 partial checkers and exact JSON: deposited, including C7_5x's seven actual roots and all 19 C7 deletion matchings, the C7_5x root-2 four-pool regression, and the c = 6, m = 3, g = 0 all-core physical exit certificate.
R61 C15 count correction: Q has six core vertices {1,2,3,4,10,x} and nine ordinary vertices; M={08,56,79} contributes the other six core vertices {0,8,5,6,7,9}. Hence Q+M uses 12 core plus 9 ordinary vertices (21 total); C4+C16 add 20 ordinary vertices (41 total combined); four C5 satellites add 20 more (full graph 61).

- The C7_5x checker reproduces R54 §10.3 root-to-D/h assignments for all 19 C7 rows; each D has its unique actual perfect matching. Root 2 has r=24,J=0,D_I=144,K=W=2 and four legal candidate outputs. No H>0 or rho>0 is asserted.
- The C7_5x regression graph's stated vertex partition is 12 core + 31 ordinary clique + 20 satellite vertices = 63; checker verifies the partition count, ordinary C4/C16 cycles, and Q/matching subconfiguration, not every satellite bridge.
- Lean partial scalar contract remains unchanged (23 public theorem axiom entries); it contains no C7 deletion-set constants and does not prove this enumeration.
- Latest exact R61 workflow on the complete C7_5x-corrected proof/checker/fixture/HANDOFF commit: run 47476173707. Jobs r61-lean 145536061654, r61-symbolic 145536061787, and r61-notation 145536061865 were all queued at the time of inspection; no artifact or green claim yet.
- Conservative ordinary-column proof: analytically assembled at 26/27, pending strict post-correction CI seal.
- Stronger alpha <= 3/5 and 14/15: withheld.
- Next unclosed auxiliary boundary after R61: ordinary actual {4,14}; not started in this round.
- Arbitrary-n conjecture: OPEN.
