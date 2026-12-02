# Independent mathematical review — mixed-fiber total budget, round 10

## Verdict and immutable scope

**Approve the revised draft as the conditional local allocation theorem it states. No P0 or P1 mathematical defect was found.** This is not approval of a proof of Narayanan's conjecture, a solution of the complete residual network, or a newly realized graph family containing a B source still deficient after all previous rules.

The reviewer did not author the draft or modify it. The initial handoff was hash-verified before its contents were read. The revised handoff and preserved initial copy were also hash-verified before the limited revision was inspected.

| Item | Observed SHA256 / version |
|---|---|
| Initial draft, now `cut_extension/frozen-v1/MIXED_FIBER_TOTAL_BUDGET.author.md` | `1b070f65e63a631fc14972b5b198b34685d95789908f0fbf494d80c308e0493a` |
| Reviewed revised draft, `cut_extension/MIXED_FIBER_TOTAL_BUDGET.author.md` | `32296ac3214287e0f096e330fe75f03aa16dbbd3628e6ab7a805130334cbe128` |
| Read-only research checkout HEAD | `3364154a936ea237b5edb4309e5bc7293f2cc3a7` |

The revision changes exactly one paragraph: it omits fibers with empty M and states that every remaining local pool is nonempty. No theorem, coefficient, source set, allocation formula, or claimed application changed.

### Severity findings

| Severity | Finding | Disposition |
|---|---|---|
| P0 | None found: no reviewed mathematical conclusion is contradicted by the proof or independent diagnostics. | No blocker. |
| P1 | None found: no unaccounted competitor or current-row bookkeeping failure was found. | No blocker. |
| P2 | The initial unrestricted phrase “any finite set of fibers” included M empty and potentially L empty, whereas the displayed mixture uses division by k=\|L\|. Empty source families require no construction, but the initial formula did not separate this case. | Independently noticed; the sole v2 sentence resolves it. This did not falsify the nonempty-fiber theorem. |

The draft's limitations concerning original Gamma eligibility, graph realizability, and the complete residual relation are material and correctly stated. They are not unresolved defects in this local theorem.

## 1. Current versus reference tables

The starting table is the entire current unit table f, including modern rows already covered in rounds 8 and 9. The outside load in §1 is computed **after deleting every selected current P/B row in its entirety**. Thus a selected P source loses its previous C/M allocations and a selected B source loses any previous J/I/D allocations before its new local row is inserted. Newly added local sources had no old row to delete. No source is retained on its old unit row and simultaneously added on a second local unit row.

This distinction is essential and is implemented correctly. An alternative definition that removed only selected local edges would retain modern nonlocal mass and produce a row-sum error; that is not what the draft does. Conversely, h includes every retained current competitor, whether old or modern. The theorem therefore does not depend on an incomplete “old O only” definition of occupation.

For the standard round-8/9 spectra, after selected modern P/B rows are removed, the only local V/D occupants are the eligible old I identities cited in §5. The reference definitions support this simplification:

* A's target spectra are different from the local V/D spectra.
* P's C/M outputs and B's J outputs are different spectra.
* Any other modern P/B source with a local edge to one of these targets has the same concrete directed e-cycle and the same complementary five-point support, so it belongs to the selected fiber and was removed.
* Old S/C/P outputs are double-odd targets, not local all-even V/D targets.
* MAIN does not enter these spectra under its original parameter restrictions; the e=6 boundary is explicitly excluded by those restrictions in the round-8 reference.

The seventh-round reference separately excludes local P sources from O and excludes the apparent B identity in a V column from O. Thus the partial-release old set Z and the selected modern source sets have no concealed overlap under the cited source definitions.

The independent odd-component extension is not silently repartitioned. The draft inherits the existing compatibility restriction and does not restart a B replacement when that extension already exhausts the B domain.

## 2. Actual objects, directions, and fiber disjointness

A local target records a root, one directed e-cycle, and either a directed four-cycle or two unoriented two-cycles. Since e is even and at least six, its e-cycle is uniquely distinguished by length. A reversed directed R is a different target cycle, as required. The complement of its vertices identifies S. Hence concrete local pools are disjoint without any extra fiber label.

Source spectra similarly identify their unique e-cycle. P has an odd five-cycle; B has an odd three-cycle and one two-cycle. Neither can create a second competing e-cycle identity. The argument therefore applies to any finite number of selected concrete fibers, not merely to one fixed vertex support or one chosen direction of R.

For the K5 diagnostic, cycles were generated modulo rotation only. Reversal was never identified; matching pairs were canonicalized without an extra orientation. This independently recovers 24 P sources, 20 B sources, 30 V targets, and 15 D targets.

## 3. Strict Hall surplus and the total-budget theorem

The established inverse-slot bounds give local unit rows g0. For each source type, dividing an inverse-degree weight by that source's own full local row is the correct normalization. The lower row bounds yield column bounds by summing over all actual predecessors of the target. It would be wrong to replace the normalizing denominator with a convenient reference row in an arbitrary support; the draft does not do so.

On K5, independent direct generation gives inverse degrees

| Relation | Actual inverse degree |
|---|---:|
| P to D | 8 |
| P to V | 4 |
| B to D | 4 |
| B to V | 8 |

Thus P has local row 15/8 before normalization and B has local row 9/4. Every P row has five D entries 1/15 and five V entries 2/15. Every B row has three D entries 1/9 and twelve V entries 1/18. Each actual column receives 8/15+4/9=44/45. Both source types are charged to the same column.

For a nonempty source subset X, summing its rows in g0 yields

    |X| <= beta |N(X)| < |N(X)|,

where beta<1. In particular N(X) is nonempty, and integrality gives |N(X)|>=|X|+1. The use of strict fractional slack to gain one **integer** target is valid; no uniform positive lower bound on the future residual capacity is needed.

Deleting any prescribed target reduces every neighborhood by at most one, so Hall's theorem supplies a matching M_t covering all local sources and avoiding t. This argument is valid for every five-point support covered by the cited g0 lemma. For K5, each such matching uses exactly the other 44 targets.

If H=sum h<=1, the probabilities p_t=h(t)+(1-H)/k are nonnegative and sum to one. In the revised draft k>0. The mixture of the M_t has unit source rows and column at most 1-p_u<=1-h(u), since M_u avoids u and every other matching uses u at most once. This is a valid nonuniform-capacity construction on actual objects. On K5 the local column equals 1-p_u, and the combined outside-plus-local column is exactly 1-(1-H)/45.

For K5, total remaining local capacity is 45-H while the 44 local unit rows require mass 44. This proves necessity precisely for the fixed-outside, local-only allocation problem. Together with the construction it proves the stated if and only if. The necessity is not asserted for an allocation allowed to modify outside rows or use nonlocal outputs.

For noncomplete supports, the theorem claims sufficiency only. That is appropriate: additional unused targets can provide larger total surplus. This review accepts the already established noncomplete-support inverse-slot bounds as inputs, as requested; it did not enumerate five-point graphs or rerun the old diagnostics.

## 4. Mixing fibers and retaining arbitrary current sources

Disjoint actual local pools permit all selected replacements to be made in one table. An outside source may have weight in several pools, but its single current row remains unchanged. Only its actual edge portions enter the several h values. No duplicate unit of occupation or released mass is created.

For nonempty X_j in fiber j,

    sum_{t in N(X_j)} (1-h(t))
      = |N(X_j)| - sum_{t in N(X_j)} h(t)
      >= |X_j|+1-H_j.

This is the draft's equation (5). Summing is valid because those neighborhoods lie in disjoint pools. More importantly, the constructed full table directly handles source subsets that mix modern and retained current sources: each source has row one, each actual target has column at most one, and every positive table entry is an allowed edge. This gives one common Hall certificate. It does not require concatenating independently chosen global matchings.

The deterministic recovery statement is also appropriately scoped. A fixed ordering and matching procedure determines a joint matching that may be recomputed from the graph. The draft does not claim that an output object locally reveals a unique inverse slot without that common reconstruction.

## 5. Partial old-row release

The exact construction in §4 uses the complete current table in c_Z. Temporarily deleting whole old rows makes their old non-I occupation available again, while retaining occupation from every other current source. Equal splitting by actual chosen inverse degree d_Z charges each alternative column once.

The condition R_o>=b_o is sufficient and necessary for the claimed monotonicity conclusion of this particular formula. It gives

    0 <= delta_o=max(0,1-R_o) <= i_o.

The new non-I row is min(1,R_o), and the uniformly scaled I row is delta_o. Their sum is one. The non-I entries do not exceed a(o,t), so chosen alternative columns stay within c_Z; every I edge decreases or stays fixed. The i_o=0 case is treated explicitly, and there is no division by zero. R_o=0 is allowed when b_o=0 and then leaves the I row unchanged.

Old S/C/P alternative targets are double-odd and cannot be one of the selected local all-even V/D targets. Thus the only change to a selected local pool is the uniform shrinkage of old I edges. Removing selected modern rows then gives exactly

    H'_j = H_j - sum_o (i_o-delta_o) p_oj.

Here p_oj is the fraction of the **current** I row of o that actually entered pool j; it is not a formal slot count or an original unnormalized row proportion. Since pools are disjoint, sum_j p_oj<=1. This prevents a shared ancestor's release from being credited in full to multiple fibers.

The analytic 1/kappa variant correctly requires modern-free alternative columns, the complete original-O inverse set, and the bound 1/D_* on every unselected outside old edge. Its selected entries are at most 1/kappa after the partial normalization. The draft explicitly falls back to complete c_Z accounting after prior amplifications invalidate the original-edge bound. No separate S/C/P budgets are introduced.

The diagnostic includes an abstract current-table control with two old sources sharing one alternative, retained modern mass on other alternative columns, and modern nonlocal edges that must be deleted in full. Both old rows have R=3/8<1, with b=1/4 and 1/3. The actual releases are 1/8 and 1/24. It computes H=(13/12,7/12) and H'=(47/48,25/48), exactly as equation (6) predicts, while preserving all retained unit rows and all column capacities. This is an arithmetic control, not a Gamma-qualified graph construction.

## 6. Original eligibility and the full-pool charge

Equation (8) is correctly restricted to standard tables in which each original old I row has a single nonincreasing scale mu_o. Its applicability does not follow merely from arbitrary feasibility of a current table; §5 explicitly imposes the additional structure.

For each slot (v,i), the borrowed pair is the two specified consecutive vertices of R. Removing that pair and inserting v determines the inverse odd cycle up to its two retained source orientations. In a D column the retained perfect matching on the other four S vertices is part of the actual old source. In a V column the retained directed four-cycle is likewise part of the source. The e-cycle and all retained components determine the actual incidence, so the grouping in A_D and A_V neither omits an identity nor counts a newly marked target.

For K5, there are three perfect matchings times two inverse odd-cycle orientations, giving A_D<=6; there are six directed four-cycles times two orientations, giving A_V<=12. These are upper bounds after eligibility filtering and mu_o<=1, not claims that all these candidates qualify. The per-edge old weights 1/(2e) and 3/[2(7e-4)] agree with the reference table. Multiplying and summing gives coefficient 3/e+18/(7e-4) in (9). Replacing sum_v z_v by 5 max_v z_v gives exactly the cited old K5 threshold.

The apparent B identity that would create the four-cycle is excluded using the existing global old-row upper bound below one, not by treating its unnormalized inverse slot as unavailable without proof. The references also exclude its MAIN identity. A candidate with current actual row q>=1 is never promoted into O solely on that basis. The original Gamma qualification and actual selected old certificate remain required.

The e=6 orientation issue is handled by counting directed slots i. Opposite ends may yield two different removed consecutive pairs, hence different old source data. The proof does not replace the slot count by a count of unordered external neighbor pairs.

## 7. Artificial separation example

The fixed K5 relation independently reproduces the overlap assertion: after choosing a D target t0, eight P sources meet it. For a B predecessor of t0, its other two D targets each have 4 of 8 P predecessors also meeting t0, and its twelve V targets each have 2 of 4.

After the specified P normalization, direct exact rational computation gives

    Lambda(0)   = 21/20,
    Lambda(1/3) = 329/330,
    Lambda(1)   = 94/105.

The entire B row histogram at lambda=1/3 is four rows at 329/330, eight at 229/220, and eight at 689/660. This confirms a separation from the stated one-pass inverse-degree Lambda test. It does not establish failure of every possible allocation keeping P fixed, does not establish failure after every conceivable repeated B reassignment, and does not assert any Gamma-qualified realization of the outside occupation. The draft's claims are narrow enough to respect those distinctions.

## 8. Independent execution and frozen evidence

The reviewer wrote `independent_cut_diagnostic.py` from direct cycle and matching definitions. It imports no author script and reruns no old diagnostic. The only enumerated incidence structure is the single fixed K5 local relation; no ambient graph, graph-order family, or original Gamma-qualification family is enumerated.

The successful command was:

    python3 /workspace/scratch/narayanan-round10-20261202/reviews/cut/independent_cut_diagnostic.py > /workspace/scratch/narayanan-round10-20261202/reviews/cut/diagnostic-run-1.stdout.txt 2> /workspace/scratch/narayanan-round10-20261202/reviews/cut/diagnostic-run-1.stderr.txt

Observed exit code: **0**. Stderr is empty. This was the only diagnostic execution; there was no failed run silently replaced.

In addition to the counts and rational identities above, it constructs all 45 leave-one-target matchings and verifies their actual edges, distinct targets, and coverage of all 44 sources. It checks zero occupation, a single D occupation of 1/3 or 1, a single V occupation of 1, and a nonuniform distribution of total mass one. As a failed-capacity control, total occupation 4/3 gives exact local max flow 131/3, short of 44 by 1/3.

| Evidence | SHA256 |
|---|---|
| `independent_cut_diagnostic.py` | `2f396b98d6918f38e3c6a72bbd6cf05c3d7e80ad0bfc645687710996b65129ad` |
| `diagnostic-run-1.stdout.txt` | `e5fe3f5910d688cf5d085aceea4bffbe1e1f58da856eb8f051e8189a29732163` |
| `diagnostic-run-1.stderr.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

The report's own hash is recorded separately in `FREEZE.sha256.txt` to avoid a self-referential checksum. Read-only input hashes are in `INPUTS.sha256.txt`.

No repository or remote files were changed, no external messages were sent, and no Lean, Lake, CI, ambient graph-order enumeration, or old test suite was run. The analytic proof, rather than these small diagnostics, establishes the theorem for arbitrary even e>=6 and any finite number of concrete fibers.
