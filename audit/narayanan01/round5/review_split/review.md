# Independent review: Round 5 direction-preserving odd splitting

## Verdict and exact scope

**Approve the intrinsic split-only Hall theorem and its displayed bounds (1)–(11) for the reviewed artifact.** I found no P0, P1, or P2 defect. The chordless obstruction is also valid for its stated graph family and lies within the original all-graph goal.

This is an internal, role-separated review by a reviewer who did not draft the note. It is not external peer review, a Lean result, a CI result, or a solution of the unrestricted Narayanan problem. The joint certificate author is responsible for the other forward relations and their combined column load. This review does not certify an unseen joint certificate.

The review covers the operation, forward uniqueness, full inverse count, common denominator, chord accounting, the weighted deletion argument, both length guarantees, the chordless obstruction, and the stated comparison with the old transposition condition. No draft or repository file was edited. The reviewer wrote and ran independent fixed-template checks without importing or executing author code.

## Verified handoffs

The split draft's SHA-256 was verified **before its contents were read**:

```text
NARAYANAN_01_ODD_SPLIT.md
70eeb3ecc09261f56efe1497397b7e506eaa21e5320f991a6194a28cfd9c536c
```

The old spectrum note was subsequently supplied for the definition of its source condition. Its hash was also verified before reading:

```text
NARAYANAN_01_EVEN_SKELETON_HALL.md
8ce1b62665642bc131c0044257aae50c7158f4fa88cfeaebbca95c2866c45fa4
```

The latter is supporting context for definitions and scope, not a new review of the old proof. Both hashes were checked again by the executed reviewer script.

## Severity findings

| Severity | Finding | Consequence |
|---|---|---|
| P0 | None found. | No displayed split theorem, count, or inequality was falsified. |
| P1 | None found. | No unaddressed failure of the stated split certificate was identified. |
| P2 | None found. | The limitations acknowledged by the draft remain part of its stated scope. |

### Scope clarification: the original goal and an old auxiliary hypothesis

The task owner clarified during review that the original symmetric 0/1 Narayanan target concerns every `n>=1` and every simple undirected graph, with no density assumption. The condition `n=2k+1` and `k >= Delta(G)+2` appeared in earlier restricted auxiliary certificates; it is not an assumption of the original all-graph problem. This distinction is used throughout the verdict.

The chordless family in Section 6 has `Delta(G)=n-3` when every component is a cycle and `Delta(G)=n-2` if an edge component occurs. It therefore lies outside that old restricted density condition for the indicated orders, while remaining inside the original all-graph problem. The split note does not impose the old global density condition. Its `delta` is solely an internal missing-degree parameter in a sufficient condition for a particular source row.

An initial reviewer query incorrectly inferred an original-problem density restriction from wording in the supplied baseline. That query was withdrawn after the problem scope was clarified; it is not a defect of the reviewed draft.

## Mathematical review

### 1. Directions, forward uniqueness, and the `2ab` inverse bound

Deleting the released vertex fixes a directed path with a distinguished first vertex `p_1`. Each candidate separates that path into two contiguous odd blocks. All retained directed path edges appear in the output cycles in their original direction. Rotation equivalence does not remove this information; reversal remains a different directed cycle.

The root of the target determines `v`. Of the two disjoint output supports, exactly one contains `p_1`, and its cardinality determines `a`. This recovers the forward choice even when the two cardinalities are equal. The unchanged even cycles cannot masquerade as odd output cycles. Thus the row sum counts actual distinct target objects.

For a fixed target, its two concrete odd cycles can be ordered in two ways, including when they have the same length. Each directed cycle has one cut choice per directed edge. Opening both cycles and putting their paths after `v` determines the full source. Conversely, the resulting directed source anchored at `v` determines the ordering and both cut edges, so two slots cannot yield the same source-target relation edge. The incoming count is at most `2ab`, and it equals `2ab` when all required edges exist.

The target also fixes the original odd support and all original even cycles. There is no omitted multiplication for other spectra or even skeletons in the split relation.

### 2. Common denominator and the conditional role of its reserve

The split column load is at most `2ab / D_*`. The two possible identities of the retained original odd cycle give `a+b` possible edge insertions of the root into the other cycle. When the other cycle is a triangle, the root and its three vertices have exactly three perfect matchings into transpositions. Both concrete triangle identities are counted when both target cycles are triangles.

These counts justify the numerical reserve in

\[
D_*(a,b)=2ab+a+b+3\mathbf 1_{a=3}+3\mathbf 1_{b=3}.
\]

The fixed complete-support checks also confirmed that the split, insertion, and two-transposition inverse source sets are disjoint and attain their combined count on the chosen targets. This is a check of the inverse accounting. It does not supply the absent row proofs for the other channels. The draft correctly leaves those forward relations and the full combined certificate as a separate obligation.

For the split relation itself, all sources with `W(Q)>=1` can be included at once: summing row weights over any source subset gives its cardinality as a lower bound, and summing over actual neighboring targets gives their cardinality as an upper bound. This proves Hall for the whole qualifying union, with arbitrary unchanged even skeletons.

### 3. Chord classes and missing-edge counts

On an odd directed cycle, the two directed distances of an undirected chord have opposite parity. A chord therefore has exactly one even forward distance. For a fixed nonzero such distance, translating the starting position around the cycle lists `L` distinct undirected chords. A repeated unordered edge would require twice that distance to be zero modulo odd `L`, which cannot happen for a proper distance.

Thus the `q_a` classes are disjoint and each has size at most `L`. They need not cover every missing internal edge; using their total only as an upper bound by the internal missing-edge count is correct.

For a fixed split length, the two missing-closure event sets have sizes `q_a` and `q_b`. Their union is the exact set of invalid releases. This proves (3) without independence assumptions. In the central case they both have size `q_a`, so the bound uses `2q_a`. Their overlap can be nonempty.

There is also no implicit assumption that `d_a=d_b`: one executed unequal-pair template gave `d_3=10` and `d_7=9`. The draft's pair loss estimate remains valid because it separately bounds both rows by the same union bound. Symmetry of the denominators, rather than equality of those counts, proves (4).

### 4. Weighted deletion and its central capacity

An unequal pair has complete contribution `2L/D_*`, loss rate at most `2/D_*` per missing-edge budget unit, and effective capacity `L`. A central equal pair has complete contribution `L/D_*` and the same loss rate, with capacity `L/2`. The half-integer capacity when `L` is odd is a valid relaxation of an integer missing-edge count.

The total effective budget is at most `sum q_a <= L delta/2 <= Lh`. Under `L>=4h+7`, the first `h` outer pairs are unequal and at least one split length remains. The only denominator-ordering issue is the triangle correction. The first inward step changes the denominator by `4L-39`, positive for the applicable `L>=11`; thereafter the product term increases toward the centre and the correction vanishes.

Hence an exchange of spent budget from an inner pair to an unfilled outer pair cannot decrease the permitted loss. The first `h` outer pairs have total capacity exactly `hL`, so this relaxed optimization deletes no more weight than their complete contribution. The surviving lengths are exactly the interval in (5), and none is a triangle. This proves the claimed weighted deletion lemma uniformly in the graph order. It does not require every relaxed budget allocation to be realizable by a graph.

The script exercises central overlap, central saturation, one fully exhausted outer pair, and two fully exhausted outer pairs. In the last two templates, the actual row attains the retained complete contribution in (5), providing useful boundary checks of the indices and capacities.

### 5. The logarithmic estimate and the linear sufficient condition

On the retained interval, `a,b>=A`, so

\[
2ab+a+b\le 2ab(1+1/A).
\]

Partial fractions and symmetry of the retained odd indices give (6), with the displayed factor `L/(L-1)`. Integrating `1/x` over each interval `[a,a+2]` gives the exact endpoint `L+1-A` in (7).

Under `L>=17A`, the logarithm's argument exceeds 16. The other coefficient is at least `3/8`, and the positive-term expansion of `2 atanh(1/3)` gives `log 2>2/3`. The resulting lower bound is strictly greater than one. The assumption needed for the deletion lemma follows as well. The separate `delta=0` treatment correctly uses the complete-support theorem. No finite-range observation is needed for these conclusions.

### 6. Complete support, partial fractions, and `L>=23`

With `B=L-1`, the defined epsilon satisfies

\[
\varepsilon(B+\varepsilon)=B/2,
\qquad B+2\varepsilon=\rho.
\]

These identities factor `D_0` as `2(a+epsilon)(b+epsilon)` and yield (9). The inequalities `L/rho>1` and `0<epsilon<1/2` prove (10). For every odd `L>=23`, the sum includes the same first nine positive terms, giving the displayed uniform lower bound.

For `L>=9`, the only altered denominators are the two distinct triangle endpoints. Their exact correction is (11). Differentiating the correction leaves the sign of `550-49L^2`, which is negative throughout that domain. Therefore its value at 23 controls every larger odd length.

All displayed rational constants are correct:

\[
2\sum_{d\in\{7,11,15,19,23,27,31,35,39\}}\frac1d
=\frac{380816990}{366134769},
\]

\[
\frac{380816990}{366134769}-\frac{69}{9452}
=\frac{3574218890419}{3460705836588}
\approx1.032800549712>1.
\]

As a fixed arithmetic check, the actual common-weight row at `L=23` is

\[
W(23)=\frac{5877719}{5675648}\approx1.035603159322.
\]

The universal threshold follows from the symbolic comparison and monotonic correction, not from the fixed arithmetic checks.

### 7. Chordless obstruction and remaining scope

Every split closure is a non-cycle chord for the stated range of `a`, so the split degree is zero on a chordless odd component. A simple cycle in a cycle component must use that entire component. Since only one component is odd, there are no two vertex-disjoint odd cycles, and the entire specified two-odd target space is empty. This establishes the structural obstruction on that graph family. Such graphs are allowed in the original all-graph problem; no global density restriction removes this obstruction from the universal channel question.

If the chosen source even cycles have length at least four and there are no transpositions, borrowing a transposition is unavailable. Removing one vertex from a directed chordless even cycle requires its two neighbours to be adjacent, and that chord is absent. Disjoint components supply no cross edges. These additional claims are correct.

The old condition supplied for comparison is

\[
m-\Delta\ge\Phi(E)+\frac{L+1}{2L},
\qquad
\Phi(E)=\sum_{C\in E}\frac{|C|}{2(|C|-1)}\ge0.
\]

For `m=0`, its left side is nonpositive and its right side positive. Thus the claim that suitable `m=0` split sources lie outside the old sufficient condition is correct. Complete `F` supplies examples even if one separately imposes the old auxiliary density restriction.

Short odd cycles, several odd source cycles, nonempty residual paths, already-used target capacity, and the old bridge benchmark remain outside this note. The draft does not claim to settle them.

## Independent execution evidence

The script uses named, fixed cycle and missing-edge templates. It does not enumerate a family of graphs, scan a growing finite parameter range, execute author code, or infer a universal theorem from finite success.

| Check | Observed evidence |
|---|---|
| Forward uniqueness with rotation-only cycle normalization | `L=7,11,13` gave 7, 33, and 52 distinct target objects; every source was recovered from every generated target. |
| Split inverse count, including equal lengths | `(a,b)=(3,3),(3,5),(5,5),(5,7),(3,9)` gave 18, 30, 50, 70, and 54 distinct sources. |
| Common inverse reserve | The combined inverse source counts were 30, 41, 60, 82, and 69, exactly `D_*`. |
| A fixed incomplete target support | Individual missing edges blocked 2, 6, and 10 slots, their union blocked 14, and 16 of 30 split slots survived. |
| Missing-edge overlaps and central capacity | The output records the exact class counts, release counts, overlaps, row weights, and relaxed retained bounds. |
| Fixed rational constants | All displayed complete-support constants agreed exactly; the lower bound exceeds one. |
| Fixed chordless representatives | `L=7,11,23` each had split degree zero and absent even-contraction chords. |

The exact command run was:

```bash
python /workspace/scratch/narayanan-round5-20261202/review_split/check.py --draft /workspace/scratch/narayanan-round5-20261202/split/NARAYANAN_01_ODD_SPLIT.md --baseline /workspace/scratch/narayanan-round3-20261201/open-math-research/research/NARAYANAN_01_EVEN_SKELETON_HALL.md > /workspace/scratch/narayanan-round5-20261202/review_split/stdout.log
```

It exited with code 0. `stdout.log` contains the actual output. The script accepts optional `--draft` and `--baseline` paths for handoff verification; its mathematical checks can also be reproduced with `python check.py` from any directory, with no dependency on the original scratch paths.

The evidence bundle consists of `review.md`, `check.py`, `stdout.log`, and `SHA256SUMS.txt`. The manifest hashes the three substantive reviewer artifacts. These are reproducibility records for this internal review, not a substitute for a fresh review of any changed proof artifact.
