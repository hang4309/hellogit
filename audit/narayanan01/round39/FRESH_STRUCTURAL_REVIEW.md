# ROUND39 fresh structural review

## Verdict and limits

**Verdict: accept the two analytic certificates on their stated domains.**
I found no P0 or P1 mathematical defect in the frozen channel-compensation
or duality notes, or in their integration into ROUND39 §§1–4. The claims
that survive review are conditional structural results for the selected
ROUND21/ROUND25 source union. They do not establish the main conjecture,
arbitrary-F coverage, or an unrestricted deficient Hall cut.

This is an independent analytic review with a focused exact-rational
execution. I did not write or edit either author note or the manuscript.
I did not import or execute author code, generate or traverse an actual F
graph, or sweep graph orders, cyclic words, or abstract networks. In
particular, I did not independently reproduce the author diagnostic's
complete 53-vertex inverse-column inventory, its maximum final load
11/216, its group residual 215/24, or its 39-vertex collision inventory.
Those execution claims require the separately recorded verifier/root
evidence. The named examples' structural constructions and the exact
rational expressions discussed below were reviewed analytically.

**P2 limitations, already disclosed by the drafts:** the chosen m=3
full-withdrawal schedule can exceed its stated cap; the normalization
reserve needs its quantitative hypotheses; and additional frozen traffic
or previously spent resources must be included in the current ledger.
These are scope limitations, not counterexamples to the stated theorems.
No Lean, Lake, or CI run was performed, and no formalization is certified.

## 1. Hash gate and reviewed scope

Starting repository HEAD was
`1f1b3e2072350f69f9d57633bca91e120fc52372` on the assigned research
branch. The three channel handoff hashes matched before the substantive
note was read. The supplied short diagnostic/result filenames resolved
to the actual `CHANNEL_diagnostic.py` and `CHANNEL_results.json` files.
The duality and manuscript hashes matched before their contents were
read. Full prerequisite reads used the hashes published in the author
note; those hashes matched as well.

| Frozen input | Observed SHA-256 |
| --- | --- |
| CHANNEL_COMPENSATION_REVIEW.md | `17694ffe3740c9bd4ef07ee5f9c030389f77402f9a1d1fe1618ed1d8be1598bc` |
| CHANNEL_diagnostic.py | `6521d5f4514969710611e520d9e3643c6f106bf7cf86dae464afcd8bb1f5619e` |
| CHANNEL_results.json | `ae299dd5b4990c27c5397e4b3adcae7de5eacdecfe4ae300d098859848d2aeb0` |
| DUALITY_REVIEW.md | `7cfca6b30aae3ace2779c9e9c07ced17381404f3f08fe8da05419d36a75f0089` |
| research/NARAYANAN_01_ROUND21.md | `32d36e812c8459f394f013cad0dae6d17d09833884f46c6b4e6d1185b226d25c` |
| research/NARAYANAN_01_ROUND25.md | `fe4d83b02653843b5836b34bbf829b78f066acd35deefc0bab1f28e274cf703d` |
| research/NARAYANAN_01_ROUND37.md | `b959cf1e39643eb8d3c81a19d8dcc75b6e82f5b120c7d77fd0769a9c87c84e86` |
| research/NARAYANAN_01_ROUND38.md | `dede86db0d5f15989fc23dac95566025185509a25a7927220243e087b52838a8` |
| research/NARAYANAN_01_ROUND39.md, integrated version reviewed | `de9ff64a4a6c3a9e094cc52bc1afe64d0ec3cb5e6c1df3e6c8efbb14f974d6b3` |
| research/NARAYANAN_01_ROUND39.md, subsequent scoped diff gate | `5d033814bfe35df8e6c1308c90c4ae705ded0dc33fc7d300760ecdc40a54a427` |

Prerequisite scope was R21 source identities, original K, I edge weights
and all-cycle inverse budget; R25 source and selector; R37 sparse-cycle
and degree-four classification; and R38 shared invalid-block caps,
complete normalization, and (38.35). Manuscript review covered its target
statement and §§1–4, plus the structural claims and limitations in §§9–10.
The new seven-center family in §§5–8 is assigned to a separate reviewer;
this report does not certify that proof or its finite execution.

The invariant target is the symmetric 0/1 inequality
\(\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G)\), for arbitrary
simple undirected G and F its complement. H counts directed Hamilton
vertex orderings, reversal separately, with no wraparound condition.

## 2. Other-channel compensation

### 2.1 Actual target separation

A genuine R25 target retains only induced odd cycles of length at least
five. Operating on one old cycle can remove at most one ineligible old
cycle. Thus an incident row has at most one ineligible cycle. If there is
none, every collision inverse consumes an induced long odd cycle, and
R37's actual-cycle calculation makes that edge sparse. A row from which
the nonsparse schedule withdraws therefore has a unique ineligible C.

Operating on another cycle retains this actual C, so every such output
is outside every R25 pool. Operating on C retains only eligible odd
cycles. This partitions the actual replacement target classes, including
when different old rows or groups are considered. It is stronger than
assigning separate names to two recipes: a column cannot have both kinds
of retained odd family. Hence the channel reserve and the ordinary
same-C missing-block reserve are not spent twice on a common column.

### 2.2 Shared caps include all baselines and both directions

For an actual output z and actual even cycle R of length q, the inverse
block count is determined by the singleton's root word. An induced old
cycle forces certain ones at positions 0 and q−3, optional ones at q−2
and q−1, and zeros elsewhere. For q=6, the certain ones are separated by
three steps in both indexed directions, giving exactly two usable blocks.
For even q≥8, only the indexed pair q−3 to 0 remains, giving exactly one.
No optional one creates an additional distance-three indexed pair.

This counts every usable inverse block, not only the marked induced
ancestors. There are at most two old directed identities per block. All
original baseline traffic is therefore at most \(2b_Rw_R\), and the
total marked increments are at most \(2b_R\gamma_{q-1}w_R\). The choices
\(\gamma_5=2\), \(\gamma_{q-1}=q-1\) for q≥8 give exactly the
formal cycle budget \(2qw_R\). Summing actual cycles gives one. Original
qualification or row normalization can only decrease the baseline used
in this bound. Distinct output reversals are distinct columns; the two
old directions at one inverse block are already included.

The cap cannot be added to a second full reserve on the same output.
The actual target separation above is exactly what permits its stated
combination with same-C repair.

### 2.3 All degree-four roots are paid from one row account

At a degree-four collision root, deleting the borrowed pair must leave
exactly two root neighbors in different matching pairs, at the ends of
the induced matching path. There is consequently one type-2 candidate
collision pair, not one candidate per pool. It has at most two legal
cross patterns and two output directions, giving at most four distinct
collision outputs per actual root.

Summing over at most \(L_C\) roots gives
\(B_{4,s}\le4L_Cw_C=1/A_C\). With the complete original row normalized
once, the combined assigned loss is at most
\(h_mB_{4,s}/W_s\le h_m/A_C\). This includes all assigned roots,
patterns, directions and pools. No discarded \(W_s-1\) mass is reused.

If another original \(K_j\) is positive, its integer numerator is at
least one. R21's actual degree estimate gives \(D_j\ge4\), hence
\(W_j\ge1/(L_jA_j)\). The comparison for a C5 is valid for every
m≥4 because
\[
(2m-1)A_C-5A_5
\ge(2m-6)\Phi+(2m-1)/2-3>0.
\]
For odd length at least seven, \(A_j\le\Phi+4/7\), and
\((2m-1)A_C>2A_j\) already for m≥3. The stronger claim for any
actual long-channel output also holds: output reversal supplies at
least two outputs, and \((2m-1)A_C>4A_j\); the smallest constant
margin is \(5/2-16/7=3/14>0\).

Thus the proportional allocation using the raw per-edge cap restores
the whole assigned loss, while the common column calculation protects
every other unchanged ancestor. This proves the asserted m≥4 result.
The conclusion from \(K_C<1\) uses the original sum \(K\ge1\), with
each channel's positive part intact; it does not assume \(K_C\ge1\)
or replace qualification by the possibly larger W.

### 2.4 The m=3 boundary and nonempty boundary family

For m=3 and \(L_C\le5\), \(A_C\ge A_5\), so one positive C5
channel suffices. Two positive C5 channels suffice for any C because
\(2A_C>A_5\). These comparisons do not extend to a long C with just
one positive C5 channel. The separate exact test is necessary for the
specified schedule.

The unbounded e-family is nonempty on the original gate: the C-root
inventory is independently \((4,8,4m,4,8)\). At root v only p is
legal; at x and y the number of patterns equals v's four matching
neighbors; a has both neighboring vertices matching-complete; b has
only p available. This gives \(D_C=4m+24\) and \(r_C=4m-6\).
The Q construction has exactly two roots adjacent in its selected C5
to its exceptional vertex, one legal p-pattern at each and two output
directions, giving \(D_Q=4\), \(r_Q=5m-1\). The other odd channels
have no matching cross edges. Hence \(K=W=1\), with \(K_C<1\).
Only v can collide: three other C roots have matching degree above
four, while y's two matching neighbors are in the same pair.

In the m=3 long-clique family, every C root has the same four matching
neighbors, all legal C outputs borrow p, and all reconstruct the stated
induced C5. Thus \(D_C=4L\), \(W_C=K_C=1/A_C\), while the Q
channel contributes 1/6. Complete normalization gives
\[
\ell=\frac{24L}{71L+5},\qquad
\ell-\frac13=\frac{L-5}{3(71L+5)}>0\quad(L\ge7).
\]
This establishes failure of the specified full-withdrawal/cap schedule,
without asserting that such withdrawal is required or that unrestricted
Hall fails.

## 3. Missing-edge duality and the same-cycle reserve

### 3.1 The exact identity and original positive parts

The two cross patterns at a matching pair use disjoint sets of two edge
positions. A legal pattern contributes zero missing edges; a blocked
pattern contributes one, plus one extra exactly when both of its edges
are missing. Summing gives \(2(m-1)-P+J\), with P counting patterns,
not pairs. Adding the root's \(2m-4\) missing matching edges and the
two remaining disjoint vertex classes proves D4 / (39.6) exactly.

Consequently \(r_C\ge4m-6-P\). The map \(u\mapsto u_+\) is
monotone, so this yields the advertised upper bound on the operated
original K term. The other terms stay in the sum. No inference that
P=0 forces \(K<1\) is made.

For the same-root exit certificate, a type-1 legal pattern supplies two
directed edges of cap w/2, and a type-0 pattern supplies two of cap 2w.
The total is \(w(P_1+4P_0)\). All selected pool outputs at this
actual root number at most four. This yields the precise D8a threshold
and the conservative D8 thresholds. When the collision pair has one
legal pattern, at most two outputs are incident; the stated improvement
is consistent. For m≥5, a single outside pattern pays the entire
four-output root loss because \(4h<1\).

### 3.2 Deficits belong to the same actual R

For an all-one actual even cycle, its reconstructed old row has exactly
\(2m-4\) missing root-to-D edges, \(T-s_j\) missing remaining-R-to-D
edges, and \(\chi_j\) missing remaining-R-to-borrowed-block edges.
These classes are disjoint and exhaustive, proving D11. Subtracting
from \((q-1)m\) proves D12 with its positive part.

A no-exit block has neighbor deficits at least \(2m-2\). Each
individual deficit appears in exactly two indexed neighbor sums on
this one actual R, so the no-exit count is at most \(T/(m-1)\).
There is no borrowing from a different tour or group.

D15 makes every operated-channel numerator at least \(a+s_j\),
so every actual inverse is originally qualified and its complete W
is at least \(1+s_j/a\). A selected subfamily can only reduce its
contribution. Therefore \(b_j\le a/(a+s_j)\), where both old
directions are included and absent selected directions contribute zero.
The lower bound
\[
\sum_j(1-b_j)\ge
\frac{\sum_js_j}{a+\min(T,4m-4)}
=\frac{2T}{a+\min(T,4m-4)}
\]
is valid term by term. Combining this with the no-exit upper bound
and D22 gives precisely the charge \(hB/(1-h)\) required to freeze
the no-exit load. The T=0 exception is handled without division by T.

The simple domain follows because the difference between
\((m-1)(2m-3)\) and \((2m-7)m+4\) is \(2m-1>0\).
The other-channel variant is also sound: \(0\le\nu\le1\) ensures
the operated numerator remains nonnegative; adding the uniformly proved
other-channel contribution restores the same lower bound on K and W.
It does not license dropping D22.

### 3.3 Explicit deduction of (38.35)

Each pool cycle contributes either its sparse frozen-traffic inequality,
or the newly derived inequality with only its no-exit rows frozen.
Their actual-cycle budgets sum to one, yielding
\(A_t+B_t/(1-h)\le1\), and hence
\(\delta_t\le hA_t\). The prescribed proportional minimum
withdrawals sum to \(\delta_t\) at each pool.

Before choosing those withdrawals, every movable degree-four root has
chosen a real outside pattern and its shared cap. Its total pool
withdrawal across every selected group is bounded by \(4hw/W_s\),
which is below the minimum chosen pattern capacity w for m≥5. For
each root, the amount from any subset Z is therefore bounded both by
its one root capacity and by \(\sum_{t\in Z}hf_{\rho t}\).
Summing proves D32 / (39.19), which is exactly (38.35).

Different roots of one row have different singleton outputs; different
channels retain different odd families. Their recipes therefore do not
reuse an edge within that row. Across different rows, the preallocated
invalid-block cap includes all claimants and both old directions.
The deductions preserve the complete W, each actual old row once,
both new group directions, all unchanged ancestors, and each target
resource once. The generic optional third class in the worksheet is
expressly required to share the same ledger or use disjoint resources;
isolated certificates are not automatically addable.

### 3.4 Original-boundary realization

For the displayed m=5, q=6 construction, \(\Phi=11/5\) and a=11.
The no-exit inverse has r=14, K=1, and its only two old vertices
with missing matching adjacencies are adjacent in its selected C5.
They cannot jointly be the two neighbors of a root, so there is no
double-G degree correction. Its actual degree is 44 and W=1.
Retained odd satellites have no pair of legal cross connections.
D15 holds with equality, while D22 reads 19≤28. The neighboring
blocks that remove the deficient vertex have operated K at least
19/11. This is a legitimate original-boundary example, not an
invocation of the former high-margin gate.

## 4. Focused independent execution

I wrote and ran `STRUCTURAL_FRESH_rational_check.py` with the standard
library `fractions.Fraction`; the process exited zero and printed the
observed quantities. It imports no author module and generates no graph.
Its JSON result is `STRUCTURAL_FRESH_rational_results.json`.

| Named arithmetic check | Independently observed result |
| --- | --- |
| e=3, m=5 channel example | A=12/5, w=1/48, D_C=44, D_Q=4, K_C=W_C=11/12, K_Q=W_Q=1/12, complete K=W=1 |
| Same example's assigned loss and cap | loss=1/54, other-channel cap=1/6, increment per Q output=1/216≤1/24 |
| L=7, m=3 schedule boundary | A_C=41/35, K=W=251/246, loss=84/251, specified cap=1/3, excess=1/753 |
| Duality's original-boundary example | Phi=11/5, a=11, r=14, D=44, K=W=1, D15 equality, D22 comparison 19<28 |
| Its reserve and root-cap comparison | normalized deficit lower bound 16/19 exceeds required charge 4/7; worst root loss is at most (8/9)w<w |

These are exact checks of the named formulas after the analytic
inventory reasoning. They do not turn finite observations into an
unbounded theorem, and they do not substitute for actual-F execution.

## 5. Integration and remaining obligation

At manuscript hash `de9ff64a4a6c3a9e094cc52bc1afe64d0ec3cb5e6c1df3e6c8efbb14f974d6b3`,
§§1–4 preserve the hypotheses, positive parts, actual row identities,
complete normalizations, degree-four scope, shared capacities and
m=3 exception of the two frozen notes. The manuscript's general
m=3 gap \((L-5)/(3(71L+5))\) is algebraically correct. Its explicit
(39.19) deduction proves (38.35) only on the described structural
domain. The numerical diagnostic table in §9 remains separately
scoped author/fresh execution evidence. Assertions about remote issues,
protected files and other reviewers' executions were not independently
audited by this structural reviewer.

The subsequently supplied manuscript hash
`5d033814bfe35df8e6c1308c90c4ae705ded0dc33fc7d300760ecdc40a54a427`
also matched. I recomputed the original manuscript hash from the archived
snapshot contents, compared those contents directly with the current
file, and verified that the preamble, §§1–4, and §§9–10 are byte-for-byte
unchanged. The only difference is the separate family reviewer's §5.1
zero/one/two-U clarification. This structural verdict therefore carries
forward to the new hash on the same scope. The observed comparison is
preserved in `STRUCTURAL_FRESH_integration_gate.json`.

The first general gap is not filled by writing (38.35): one still needs
enough actual shared exits or usable normalization reserve for rows
outside these certificates. In particular, \(K_C\ge1\), inadequate
other-channel capacity, and complicated competing other-root outputs
are not resolved by the two notes alone. Failure of their selected cap
schedule or sufficient inequalities does not establish an unrestricted
Hall obstruction. ROUND39 §10 retains these distinctions and leaves
the symmetric 0/1 main conjecture open.
