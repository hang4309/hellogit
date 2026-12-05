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
- There are 98 relevant six-subsets for r <= 27: 95 with a single active deletion set D and 3 with two active D sets.
- The actual two-gap multisets are (2,2,2,1,1,1) and (2,2,2,2,1,0).
- For a single D, the minimum crossing count is 10 in the first profile and 14 in the second.
- For a double D, the audited minima are:
  - M={56,08,79}: 10/16;
  - M={78,9-10,5x}: 12/16;
  - M={08,79,5x}: 12/16.
- M={45,78,9-10} at r=28 is excluded from this r <= 27 domain; do not silently include it.

The two-gap argument is physical, not merely a count of abstract gaps:
- A length-one gap contributes no crossing pair by itself.
- A length-two gap must use its actual two adjacent ordinary vertices and the corresponding actual core-neighbor incidences.
- For the relevant long-two-gap construction, the two crossing incidences must be paired against the same actual matching pair.
- A zero gap is usable only when the required core edge is actually in F.
- Distinct physical receiver columns and legal directed orientations must be counted, not inferred from multiplicity alone.

The first T10/V10 matching group has combined h-budget at most 1.5 and at most 6f. The other two double-D groups use their actual h-values, not a uniform substitute. If only the conservative 8f complete-D exit budget is used, the resulting bound remains the universal 2/3. No 3/5 claim is inferred from this partial ledger.

For c=7,m=3 mixed borrowed-pair cases:
- For each induced C5 support U, there is no outside d satisfying N_F^core(d) subset U.
- Therefore d has an actual Q-core neighbor in the one-core/two-ordinary gap configuration.
- A length-two gap gives four directed exits; a length-one gap gives two.
- The unique D has loss at most 4f, hence the conservative cap is 2/3.

For c=5,m=4 or c=6,m=4:
- Only one complete D can be active in the c=5/6 cases described by the R61 matching analysis.
- In c=5,m=4, the long-gap contribution is at least 4(l-1) >= 20; the pure ordinary case has at least 36 exits.
- For c=6,m=4, the inherited C7 allocation has total h per D at most 1; when the actual h-values are used, the bound is at most 4f.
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
There are 12 core vertices and 29 ordinary vertices, for 41 vertices total. The witness data supplied for independent recomputation are
\[
r=27,\quad J=14,\quad D_I=100,\quad K=1,\quad W=25/18,
\quad f=1/100.
\]
The four T10 pools contribute 4f = 1/25 to the row's loss. This is a lower bound on complete-row loss, not an equality for the complete row; any same-matching V10 pool contribution must be separately accounted for. This witness proves only strict positivity for this exact row if the literal embedding, matching, legal attachments, and pool incidences are verified. It does not prove a uniform lower bound for all rows.

## First remaining obligation

**Do not wait for Lean before depositing this checkpoint.** The first unclosed obligation is to reconstruct the complete R61 ordinary long-row restoration ledger for every original K >= 1 direction, using the literal C4+C16 graph and actual physical columns:
1. Verify the c=6,m=3,g=0 gap-to-crossing map against all 21 core F-edges, including both single-D and double-D cases and physical receiver distinctness.
2. Verify the c=7 mixed-pair root-neighbor argument against every selected support and actual matching pair.
3. Verify the c=5,m=3 and c=5/6,m=4 branches with the original R55/R52 hypotheses, not a transplanted R60 count.
4. Sum all pool withdrawals by complete old row, including every actual T/V/etc. pool arising from the same matching. Keep the complete-row upper bound distinct from the witness's T10-only lower bound.
5. Recompute all ordinary receiver loads from all originally qualified directions with complete W, then certify C <= 2/9, L <= 4/9 and the conservative 26/27 total.
6. Only if the entire domain independently supports alpha <= 3/5 may the stronger 14/15 bound be stated.

## Evidence boundary and next artifacts

The next checker must rebuild, rather than hard-code, the fixed core edge set, support-to-matching selector, physical gap incidences, actual pool targets, complete-row loss, and ordinary receiver columns. A checker that merely substitutes asserted h/H/rho values into formulas is not an independent reconstruction of the pool allocation.

Lean should formalize only exact local statements actually represented by its definitions: rational identities, finite fixed-core combinatorics where explicitly encoded, and scalar inequalities. Do not claim that Lean proves the graph embedding, selector completeness, all physical exits, complete source-union flow, or the arbitrary-n theorem unless those objects are actually formalized.

CI must compile the exact Lean module, run the checker, compare generated JSON byte-for-byte with the committed output, inspect all #print axioms results, and verify the negative controls. A skipped step, queued job, historical green run, or checker-only pass is not a successful R61 evidence seal.

## R60 audit carry-forward

Claude issue #36 is valid. The R60 checker hard-coded h_T10=1 and H_T10,lower=2f_s; it did not independently derive the R50/R51 allocation or complete source-union flow. The same matching M={08,56,79} also has V10 pools, so four T10 withdrawals prove only ell_s >= 4f_s, not equality for the complete row. The correct R60 documentation correction is already present in the current HANDOFF. Do not reintroduce the overclaim in R61.

## Status

- R61 checkpoint: this document.
- Checker: not yet deposited for R61.
- Lean: not yet deposited for R61.
- R61 CI: not yet run/verified.
- Complete C4+C16 auxiliary result: not yet certified.
- Stronger alpha <= 3/5 and 14/15: withheld.
- Arbitrary-n conjecture: OPEN.
