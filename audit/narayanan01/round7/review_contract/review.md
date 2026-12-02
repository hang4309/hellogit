# Round 7 independent review: pentagon contraction and four-cycle capacity

## Verdict and review identity

**ACCEPT within the assigned technical scope. No P0 or P1 defect was found.** The four-cycle contraction, the complete old-source identities and eligibility exclusion, the normalized residual capacity, the two strengthened degree ranges, the equal-length contraction boundary, and the isolated chordless-component compatibility are sound under the frozen old certificate inputs.

This is a **fresh-context, same-model internal review**, performed by a reviewer other than the technical drafter. It is not external certification, a formal proof, a Lean result, or a CI result. The reviewer independently reconstructed the mathematics and wrote and executed the attached standard-library checker. The drafter's own arithmetic script and all old test suites were not run or treated as evidence.

The highest target is unchanged and **unfinished**: for every order and every simple graph, the original symmetric-0/1 inequality `per(I + Adj(G)) >= H(G)`. Fractional weights occur only in the auxiliary Hall certificate. This review does not certify a weighted version of the original problem or a global cancellation.

**P2 scope limitation.** The final technical note now cross-references a separate main-draft theorem for `B_e = Q3 + R_e + one transposition`, including its `e >= 24 Delta + 20` sufficient range. That new theorem is assigned to the separate main-draft review. It is not independently certified by this report. The old-domain exclusion of `B_e`, which this report does prove and check, remains valid. It must not be described as saying that no round-7 extension can cover `B_e`.

## Frozen handoffs and old inputs

The original handoff was hashed **before its contents were read**:

`0dc00e20867098e7b82d655fc6198b8463833321c9a8a0fb4efe534bd93c4c7c`

The final reviewed technical draft is `research/NARAYANAN_01_PENTAGON_FOUR_CYCLE_CAPACITY.md`, bound to:

`c5fdf1befe49d689a40fb3818e4d90cd9b987affff5ca63bb0dfbd3a1b8a0e28`

The root integrator changed only the scope discussion in §6 after the main author added the separate `B_e` extension. The reviewer verified the final hash before reading that revision. Replacing those revised §6 paragraphs by the original paragraph reconstructs the original SHA256 exactly. Thus the mathematical arguments reviewed in §§1–5 and the equal-five-cycle boundary in §6 are unchanged. The public checker verifies this reconstruction as well as the final hash.

The read-only baseline repository HEAD was verified as:

`5f9b536e552348c1f17a76c5ef75c8cc7a8edfaa`

The following old mathematical inputs were read for their definitions, channel weights, source eligibility, and component mechanism. Their theorems are assumptions of the present extension; this review is not a rerun of their old verification.

| Input | Relevant material | SHA256 |
|---|---|---|
| `research/NARAYANAN_01_TWO_ODD_JOINT_HALL.md` | I/S/C/P, `D_*`, the actual-row strengthened eligibility variant, one common column budget | `c2b55f3dfabdabb49eabf9631075bb30bb257e85d38402ca01642938010b87c2` |
| `research/NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md` | Old whole-row normalization, triangle source eligibility, all three actual output spectra | `7e32c82e61a6fba81f394080c0d8e8e26dce85d48627cff5f02e602ce55f8d6b` |
| `research/NARAYANAN_01_MERGE_AND_MATCHING.md` | Fixed isolated chordless odd component, root encoding, external-cycle preservation | `28a97152f45a707cacbfa71af34dd6b470376d2ccc1b7b2629fe251d5b07e316` |
| `research/NARAYANAN_01_MIXED_34_HALL.md` | MAIN source/target spectra and original `Delta >= 5`, `k >= Delta + 2` hypotheses | `db6c18d4eda0cd7d9929fe6610bc5d438df2a3b5e897c54edbaabd65b3a7c4dc` |

## 1. Forward map, reverse slots, and actual target identities

For `Q = (v,q1,q2,q3,q4)`, the contraction is legal precisely when `q4 q1` is an F edge. Its output retains the directed four-cycle `(q1,q2,q3,q4)` and the directed even cycle `R_e`, and releases the singleton root `v`. Different released vertices give different actual targets. Therefore the forward degree is exactly `h(Q)`.

For a fixed target, `e >= 6` makes its four-cycle uniquely recognizable by length. Insert the root into one of that four-cycle's four directed edges, checking both required root edges. The target orientation fixes the restored pentagon orientation. The resulting pentagon, together with the target, determines the inserted directed edge, so legal slots cannot coincide. Thus the inverse degree equals the number of legal insertions and is at most four. Reversing the pentagon reverses the target four-cycle; it does not create a second source for the same directed insertion slot.

The checker includes a complete-support case with four distinct reverse sources, a graph with exactly one legal slot, and a graph with no legal slot. It also contains an intentionally excluded `e=4` control: two concrete four-cycles give **eight** distinct sources, four from each possible contracted-cycle identity. This demonstrates why the theorem's length guard matters.

The actual cycle spectra separate V from the other pentagon channels: D has two transpositions and one long even cycle; M has one long even cycle; C has two odd cycles. At the same order, the triangle family's three spectra are `(2,e+2)`, `(3,e+1)`, and `(e+4)`. None equals `(4,e)`. Consequently every normalized triangle row contributes **zero** to every V column. This is an exclusion by actual objects; no source labels or duplicated target pools are used.

## 2. All old I identities and the global low-row exclusion

The old S, C, and P channels produce two odd cycles, so they cannot enter a V column. MAIN's `T4/T6/T44` spectra also differ from `(4,e)` for `e >= 6`. The only possible old channel is I, and both choices of its newly created concrete target cycle must be included:

| New I cycle | Restored source | Maximum reverse slots |
|---|---|---:|
| The four-cycle | `Q3 + R_e + one transposition` | 8 |
| The e-cycle | `Q_(e-1) + C4 + one transposition` | `2e` |

All these sources have the same I denominator parameter

\[
\phi=\frac23+\frac{e}{2(e-1)}=\frac{7e-4}{6(e-1)}.
\]

For the first identity, there are at most twelve outgoing I edges, each of weight `1/(12 phi)`. S is empty because the odd cycle is a triangle; P is empty because there is only one transposition. The only C operation contracts the e-cycle, giving at most e edges at weight `1/(7e-1)`. Hence even the **actual whole row**, not merely a lower-bound eligibility statistic, obeys

\[
q_s\le\frac{6(e-1)}{7e-4}+\frac e{7e-1}
=1-\frac{17e-2}{(7e-4)(7e-1)}<1.
\]

The exact numerator identity is checked symbolically. This excludes the first identity from both the original U5 eligibility rule and its actual-degree strengthened variant. It also cannot be a MAIN source: its long even cycle has length at least six, while S34 requires a four-cycle and S3/S5 have no long even cycle.

The second identity need not be excluded, and must retain its actual eligibility and whole-row normalization. A concrete complete-support `e=8` case makes this distinction visible: the first eight formal sources each have actual row `1363/1430 < 1`, while the other sixteen each have row `2389/2145 > 1`. The checker reconstructs all four old operations and their actual targets to obtain these values. It does not infer eligibility from source labels.

The universal exclusion is relative to the old domain O. It is not a proof that these triangle-plus-even-plus-transposition sources have been canceled, and it creates no permanent entitlement to their potential target capacity. The final §6 clarification states this correctly.

## 3. Whole-row normalization and the V residual bound

Every eligible old source has actual whole row `q_s >= 1`, so dividing its actual I edge weight by `q_s` cannot increase that edge's contribution. For the remaining identity there are at most `2e` legal slots, each with original weight `1/[4(e-1) phi]`. Thus the actual normalized old load is at most

\[
\frac{2e}{4(e-1)\phi}=\frac{3e}{7e-4}.
\]

Adding normalized triangle rows does not change this column. The available residual is therefore at least `4(e-1)/(7e-4)`. Sharing this one residual among the actual `a4(t)` new inverse sources gives column load at most one. Because `a4(t) <= 4`, a source receives V row at least `h(Q)(e-1)/(7e-4)`.

This reasoning does not require an invented lower bound on the second identity's old row beyond its actual qualification. In the complete-support `e=8` named case, the normalized old load is exactly `12870/31057`, and the residual is `18187/31057 > 7/13`, where `7/13` is the claimed uniform lower bound. The exact whole-row normalization leaves more capacity in this case, as expected.

Zero inverse degree is harmless: no actual new edge exists and no division is performed. Restricting to qualifying new rows can only reduce column loads. Hence one shared fractional table yields Hall for the union of admitted sources.

## 4. D capacity and both strengthened ranges

A D target has exactly two transpositions outside its retained e-cycle. Ordering those two concrete blocks and orienting each gives `2! * 2^2 = 8` candidate pentagons. Three connecting edges must be checked. The restored pentagon and root determine the order and orientations, so slots are distinct. A complete-support case gives exactly eight inverse sources; each source has exactly five forward D targets.

An old I source for such a target has one `(e-1)`-cycle and three transpositions. Its I edge weight is `1/(2e)`. The six matching endpoints imply `r_s <= 6 Delta`, so the actual whole row is at least

\[
q_s\ge\frac{12(e-1)-24\Delta}{2e}
=\frac{6(e-1-2\Delta)}e.
\]

Other old channels and all three triangle target spectra do not enter D. For `e=6`, D has a MAIN-like six-cycle spectrum, but the order is eleven and `k=5`, incompatible with MAIN's original `Delta >= 5` and `k >= Delta+2`. For larger e, its long-cycle length already excludes MAIN.

Writing `u=e-1-2 Delta`, the normalized old load is at most `e/(6u)` in the positive range, and the D row is at least `(5/8)(1-e/(6u))`. The complete-support `e=6` check explicitly includes all twelve old I reverse sources: their actual row is `229/41`, producing residual `188/229 >= 4/5`. The pentagon sources themselves have old row `1/10`, confirming source disjointness in this boundary fixture.

Independently starting from the D and V lower bounds, the checker multiplies `D+V-1` by `48(7e-4)u`. This gives the stated polynomials:

\[
N_5=79e^2-(262+228\Delta)e+168+336\Delta,
\]

\[
N_4=31e^2-(166+132\Delta)e+120+240\Delta.
\]

Substituting `e=3 Delta+3+x` and `e=5 Delta+5+x`, respectively, gives exactly

\[
N_5=79x^2+(246\Delta+212)x+27\Delta^2+288\Delta+93,
\]

\[
N_4=31x^2+(178\Delta+144)x+115\Delta^2+300\Delta+65.
\]

All coefficients are positive. In the first range, `u=Delta+2+x` and `6u-e=3 Delta+9+5x`; in the second, `u=3 Delta+4+x` and `6u-e=13 Delta+19+5x`. Thus the denominators and residual lower bounds used in the derivation are positive throughout the respective ranges. The strict source-row gains are uniform in the order and do not follow from a finite sweep.

It follows that all pentagon sources with `h(Q)=5` and `e>=max(6,3 Delta+3)`, or with `h(Q)>=4` and `e>=max(6,5 Delta+5)`, can be added to B6 in the same residual table. For the first range, full coverage of the triangle family still needs its separate `e>=5 Delta` guarantee or actual row eligibility. The check includes `e=12, Delta=3`, which satisfies the h5 range but not that triangle guarantee. The h4 range does imply it.

## 5. Equal five-cycle contraction boundary

When `e=6`, a C target contains two concrete directed five-cycles. Either may be the retained original Q. Inserting the root into each of the five directed edges of the other cycle gives at most ten sources in total. Their retained Q supports differ, so the two identities cannot coincide.

The checker obtains ten distinct legal sources on complete support, five from each identity, and reconstructs the target forward from every source. An unequal-length `e=8` control has only the seven insertions into its seven-cycle. Thus the technical note correctly avoids importing the triangle family's always-unequal-length simplification at `e=6`.

## 6. Isolated chordless C5, domain removal, and unbounded odd layers

Fix an entire chordless C5 component Q0. Every full cover uses its complete cycle in one of two orientations; no other component can join it. Therefore a pentagon source must use Q0 as its Q and exactly one exterior even cycle as R. The zero-transposition triangle family cannot cover Q0 at all.

Old I has no cross-component connecting edges, old S is empty on a five-cycle, and old C/P roots lie outside Q0. MAIN's density range is impossible for an isolated odd-cycle component. New V needs a missing chord and new M needs missing cross-component edges, so both are empty. New C roots remain exterior.

For a D target rooted in Q0, the five-vertex support is fixed. It admits exactly the two orientations of the chordless component. Thus its actual new inverse degree is **two**, its old load is zero, and every pentagon source has exact D row `5/2`. The degree eight bound must not be used as an equality here.

The old component injection releases one of two fixed roots to encode direction and preserves the whole exterior cover. Before already-covered sources are removed, it really can hit a new D target. The attached checker deliberately witnesses this collision. After removal, a remaining component image cannot have exactly one exterior even cycle, because its original source would then be an already-admitted pentagon source. This external-data distinction excludes D collisions; root position excludes C collisions. No V/M targets exist.

One fixed fixture, `F = C5 disjoint-union K12`, simultaneously checks an actually qualified old source (six exterior transpositions, old row `120/41`), new pentagon D degree two, exterior roots of old and new C/P outputs, the collision before removal, and two distinct retained component images preserving four exterior odd cycles.

The arbitrary-layer statement is not justified by that fixture alone. It follows because the map preserves **all exterior cycles without any bound on their number**. If there are `2r` exterior odd cycles, the negative source has `2r+1` odd cycles and the positive image has `2r`, for every nonnegative integer r. The only changed component is Q0. For Q0 of length three or at least seven, the pentagon family is empty, so the already-established component compatibility is unchanged.

This is compatibility with a pre-existing component mechanism. It does not first prove the old whole-graph classes, handle intersecting non-isolated odd cycles, or resolve the old K4-plus-bridge-plus-triangle mixed collision involving a nonempty residual path.

## Execution record and reproducibility

Files in this review package:

- `check.py`: independently written portable Python standard-library checker.
- `stdout.txt`: actual stdout from its successful final-draft run, with exit code 0.
- `SHA256SUMS.txt`: hashes of this report, the checker, and stdout.

The initial attempted execution stopped at the frozen-hash guard because the root's authorized §6 revision had arrived in the shared file. It did not run any mathematical check. After the new hash was supplied, verified, and the limited revision reviewed, the final-bound checker ran successfully. The stored stdout is from that actual successful run, not a predicted transcript.

Intended public command from the repository root:

```bash
python3 audit/narayanan01/round7/review_contract/check.py --draft research/NARAYANAN_01_PENTAGON_FOUR_CYCLE_CAPACITY.md --repository-root .
```

The checker is path-neutral in successful stdout and binds the four old input hashes instead of requiring the publication commit to retain the old HEAD. It uses only fixed named local operation cases and exact integer/rational algebra. Iterating the finitely many reverse slots or local outputs of a named source is not graph-order enumeration. There is no graph sweep, growing graph-order table, old-suite execution, Lean/Lake invocation, CI, or remote action.

The mathematical acceptance above rests on the general reconstruction and capacity arguments; the executed cases target concrete multiplicity, eligibility, and collision risks. No further optional checks were run after those risks and the exact algebra were resolved.
