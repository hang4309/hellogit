# ROUND38 fresh mathematical verification

## Verdict and exact reviewed version

**Approve the stated selected-source mathematical results after the two
findings below were corrected. No remaining P0/P1 mathematical defect was
found in the reviewed manuscript.** The verdict applies to
`research/NARAYANAN_01_ROUND38.md`, SHA-256
`dede86db0d5f15989fc23dac95566025185509a25a7927220243e087b52838a8`.

The author supplies analytic arguments for all parameter values, actual
directed tours, even partitions, and spectator directions. The finite
diagnostics below are independent checks of those arguments, not the basis
for extrapolating the unbounded conclusions.

The review does **not** certify the arbitrary-graph permanent/Hamilton
inequality, a universal legal-I Hall theorem, Lean formalization, compiler
success, CI success, or remote publication and issue-audit actions. The
manuscript keeps those boundaries explicit. Its positive result concerns all
original K-qualified ROUND21 rows together with all ROUND25 rows on each of
the two displayed graph families, not every negative source on those graphs.

This verifier had no role in drafting either construction. The task briefing
included the advertised formulas. The new actual-F checker computes the
original gate, complete legal rows and complete inverse columns directly;
it imports no author or prior-round checker. Its implementation was written
before reading author diagnostic code. A separate fresh sub-verifier
independently checked the cyclic cap and chosen-root cut arguments.

## 1. Findings, corrections, and handoff integrity

### P1 — missing insertion-domain hypothesis; fixed

The initial combined manuscript omitted the explicit condition
`0 <= h_t <= 1` that appears in the selective-ledger derivation. Without it,
the advertised local sufficiency is false: `H=A=1, h=2` gives
`delta=2=hA` and `lambda=2`, requiring withdrawal of twice the old edge mass.
The current manuscript explicitly supplies the condition. Neither graph
construction was affected, because both use `h=2/N<1`.

### P2 — diagnostic signature label; fixed

The initial evidence table called 31 records “local K/D/W types.” These are
31 signatures incorporating root class, defect positions and weak-neighbor
status; there are 11 distinct `(K,D,W)` triples. The revised text states
both counts accurately. No numerical result changed.

### Exact revisions checked

The first manuscript hash was
`4239794ff870e889ce071feb0805ebf648aae969aa4d9e784fa01bb90a86af26`.
Its exact text is preserved in `REVIEWED_MANUSCRIPT_v1.json`, whose SHA-256 is
`5fa4bcc1bd3ab1778eb3441f2483fd4e01a1a99d7e918dc7d8a8ff9b96fbc0b6`.
The archived text hashes back to that first manuscript value. A full textual
diff to the approved version contains exactly the two changes above.

`MANY_FAULTS_REVIEW.md` was still being finalized at the initial freeze.
Its hash changed from
`06e46b38d1d5a844823c9f804eef00e829356bcc003b6472ddc2abfbd7d9e008`
to `2cbdd964fe83403965eaf2bf8c12383cf25483d74ad20f3fde6ac42f67896d45`.
The final file's first 434 lines, equivalently first 18,738 bytes, hash to
the original value. Thus the entire initial proof text is byte-for-byte
unchanged; only 1,432 bytes of execution observations were appended. The
final full report was reread and its appended figures agree with the
reproduced diagnostic. This drift and its resolution are recorded, not
silently treated as an unchanged handoff.

Current `HANDOFF.md` hash
`f820a4170582d16939e292073dff7ac0ddb82d565e1608802c03cb716ea0d30e`
and `research/NARAYANAN_01_STATUS.md` hash
`68e7eff16eca77d8e9be585ca5606fc87bf3aee61155954ccc97569bf37ace50`
were checked before reading their new summaries. The ROUND38 summaries
preserve the qualifications, complete-row normalization, actual shared
ledgers and remaining-gap distinctions of the approved main text.

## 2. Structural source classification and exact identities

The common-fault-vertex support proof is valid even when several vertices
in every block miss the same U vertex. An induced core cycle with at least
four U vertices gives every block vertex at least three neighbors on that
cycle. With exactly three U vertices, the only possible set includes u0;
all included block vertices miss u0 and see the other two U vertices.
Those two must also be u0's neighbors, yielding only a C4 with one block
vertex and a degree-three obstruction with more. With two U vertices, a
two-block-vertex segment would require missing joins at both distinct U
ends, impossible when every missing join has U endpoint u0. Zero or one U
vertex leaves a clique segment and hence a chord in every long cycle.
Satellite bridges cannot lie on cycles.

Consequently the only eligible induced odd supports are U and the four C5
satellites. A complete ROUND25 cover uses all five; the selector chooses U.
Each remaining K8 has either one C8 or two C4s. The counts are therefore
`5040 + 1260 = 6300` actual directed even covers per block, and `6300^B * 16`
two-direction groups. An alternating four-mark C8 has `3! * 4! = 144`
directed tours modulo rotation, with reversal retained, so the stronger
restricted-failure witness includes `144^B * 16` groups.

Every actual pool inverse selects an actual even cycle and adjacent pair,
then reconstructs the old path and its two directions. No retained-odd-cycle
factor is present. The four satellite channels have at most one F edge to
the old matching; both their positive K terms and actual I degrees are zero.
That inactivity is proved before computing W, rather than assumed by
omitting channels.

Every qualified pool-incident row has one U vertex and six vertices of one
K8 in its operated C7. Its only pool operation releases that U vertex and
borrows the complementary block pair. Both patterns and both directions are
legal, giving exactly four actual pool columns in four groups. Other borrows
fail recovery of U; other released roots cannot be roots of the only
canonically selected support. This is one shared old row across those four
groups.

## 3. Original qualification and complete normalization

The four-fault formula follows from actual missing F cross edges. At a
noncenter root, v misses `2m-4` matching endpoints; each of the e marked old
block vertices misses only u0. Hence `r_C=2m-4+e` and
`K=(S-e)/(S-4)>=1` on every actual Hamilton tour.

The full directed degree is

`D = 4(7m-r_C) + 2 H_GG = 4(S-e) + 2 eta*kappa`.

A double-missing cross pattern must use v and a marked vertex as the two
cyclic neighbors of its released root. Two marked vertices cannot form such
a pattern: both miss the same matching endpoint, while a cross pattern uses
distinct matching endpoints. The remaining pattern exists exactly when the
marked vertex is two cyclic steps from v and v misses u0's matching partner.
This proves `H_GG=eta*kappa`, including cases with two marked positions.
The partner is an F-neighbor of v exactly at `v=u0±2`.

At v=u0, every actual usable complementary path has unmarked endpoints.
The six old block vertices are matching-complete and the root misses a of
the two borrowed endpoints. Thus `K=W=(S-a)/(S-4)` and `D=4(S-a)`; there is no
double-missing correction. Old reversal remains a distinct row.

The analogous one-fault inventory gives the three stated row types,
including the corrected rows with `W>K`. The defective vertex's borrowed,
endpoint and second-from-end positions give precisely the displayed
16-slot inventory in every directed C8 tour. Complete normalization gives
the manuscript's H formulas, not the values obtained by replacing W by K.

Splitting any K8 raises Phi by `16/21`. For either inverse length a=4 or 8,
the original numerator is at most `S/7`; with at least one split block,
`7 Phi > S` for both parameter choices. Every split-pool inverse therefore
fails the original K gate. This covers every inverse channel, including
unchanged C8s and rows for which W exceeds K.

## 4. Whole-group failure and the actual repair

For the four-fault alternating groups, the u0 word alternates zero and one,
so it has no usable inverse block. Every other root sees an all-ones C8,
and every old inverse has one marked cyclic neighbor, e=3 and kappa=1.
All such rows qualify and every occupied incoming old edge is weak. The
loads are exactly the stated `0`, `(S-4)/(S-3)`, and `(2S-8)/(2S-5)`.

Summing all N columns, including the free center, gives

`R4 = 1 + 3(N-3)/(2S-5) + 2/(S-3)`

and the claimed positive deficit

`2-R4 = (4S^2+27S-127)/(5(S-3)(2S-5))`.

Thus no nonuniform direct placement can meet the two-row demand while
freezing all weak edges. The proof concerns that restricted design. It does
not infer failure of unrestricted legal-I Hall or necessary cross-pool
routing. The one-fault group's exact residual and worst-r selective margin
also simplify to the displayed formulas and positive polynomials.

The stronger family's legal exits are structural: at v!=u0 the two end U
matching pairs are distinct, so at least one avoids u0. Both cyclic neighbors
see both endpoints of that pair, whether marked or not. At v=u0 the actual
cyclic neighbors are unmarked and matching-complete; the type-1 or type-0
choice exists exactly as stated, including the smallest m=4 case. Each
chosen pair yields four distinct directed outputs. Their remaining root
degree is one or three, which excludes every ROUND25 pool without relying
on a guessed selector exclusion.

At each pool, the actual minimal withdrawal is bounded by h times the
current old mass. A row's four withdrawals are aggregated before its loss
is divided among its four exits. For the one-fault family, the corresponding
eight-way restoration preserves the frozen weak edges. No normalized
surplus is added again.

At any increased column there is a unique mixed C8. A root nonneighbor on
it destroys at least two distinct inverse blocks, so the full formal
baseline is at most `1-4w`, including all unchanged qualified competitors.
An increased ancestor must consume that mixed cycle and borrow its unique
two-U pair. This reconstructs at most the two old C7 directions. Consuming
another cycle would retain the mixed cycle and could not yield a
pool-incident row. The combined increment is at most `2hw` in the four-fault
case and `hw` in the one-fault case. Thus the complete column bounds are
strictly below one, with one shared budget per actual target.

## 5. Selective theorem and the two different cut conditions

With `0<=A<=H<=1` and `0<=h<=1`, the exact local reverse-capacity condition
is `delta=(H+h-1)_+ <= hA`. Proportional withdrawal reaches that minimum,
does not make an old edge negative, and sends only `min(h,1-H)` directly to
existing slack. The insertion ceiling and its `A=H=1` boundary value are
correct.

The cyclic missing-block proof treats each invalid block as one resource
of total `2w_R`, shared among at most two usable claimant blocks and both
old directions. Single-missing outputs have conservative per-direction cap
`w_R/2`; double-missing outputs claim two distinct exclusive resources and
have cap `2w_R`. C4 aliases do not identify the resources; C6 aliases do
not authorize duplicate budgets. The separate fresh cap review supplies
the arbitrary-even-q proof and negative controls.

Equation (38.35) is exact for the **chosen, independently divided root
capacities**. Minimizing each root's cut side gives
`min(C_rho, sum_{t in Z} h_t f_(rho,t))`. Its sufficiency depends on fixed
valid outside allocations; it is not an assertion that those allocations
always exist. When the advance root bound holds, the subset inequalities
reduce to sums of the local conditions.

Equation (38.36) concerns every legal I edge with u=1 and actual deduplicated
rows and targets. A failed chosen-root allocation may still be repaired by
another root, another channel, other outputs, or intermediate pools. The
manuscript and new summaries preserve this distinction and do not turn a
restricted capacity failure into a main-conjecture counterexample.

## 6. Independent executed diagnostics

`FRESH_actual_graph_check.py` uses actual adjacency, rotation-canonical
directed cycles with reversal distinct, actual G cross-edge counts, all
legal I outputs at every old root/channel, and complete inverse columns.
The analytic K/D/W formulas are assertions after those computations.
Pool recognition includes induced root-plus-matching support, retained
induced odd cycles, and the selector. Replacement-column ancestors are
identified from their actual full output sets rather than presumed to be
only the two desired rows.

| Independent actual-F case | Observed result |
| --- | --- |
| Four faults per block, n=67 | All 70 local mark-position words at all 7 U roots; 6,960 usable old-direction records; 11 distinct `(K,D,W)` triples |
| Complete alternating group, n=67 | Residual `1241/903`, deficit `565/903`; zero complete-neighbor incoming rows at every occupied column |
| Four-fault restored rows/columns | 18 representative changed rows; 72 shared outside columns; exactly two increased old directions at every audited column |
| Four-fault largest observed final outside load | `1103/35260` in this independent sample |
| One fault, r=1, n=77 | All 9 group roots; residual `24055/15428`, deficit `6801/15428`; 184 shared outside columns; largest final load `101/5472` |
| One fault, r=6, n=77 | All 9 group roots; residual `12315/7714`, deficit `3113/7714`; 176 shared outside columns; largest final load `701/37152` |
| Named split pools, both families | Zero qualified load; every structurally usable inverse has original K<1 |
| Shared ledgers in all audited cases | Every complete old row conserved at one; all unchanged qualified inverse baselines included; all final column loads <=1 |

The independent four-fault sample differs from the author's 31-signature
sample. Its maximum is only an observed maximum in that sample, not a
universal optimum or a contradiction of the separately scoped author
maximum.

Both frozen public diagnostics were also executed. The one-fault output is
byte-identical to its original JSON. The many-fault checker was copied
byte-for-byte to a permitted `FRESH_*` filename before execution, since its
script writes a JSON beside itself. Its full JSON is byte-identical to the
author's original. The author's 3,600 records, 31 signatures, 124 columns
and `5503/176060` observed maximum were reproduced. No author evidence file
was rewritten by this verification.

The separate `FRESH_CAP_*` checker examined 349,520 fixed cyclic words,
588 local withdrawal cases and 177,147 tiny allocation-network cases.
Its independently enumerated allocations agree with the cut criterion and
its negative controls catch duplicated resources and unsupported
proportional root allocation. These finite checks do not add graph-family
coverage. No further word, graph-order or network sweep is needed or
claimed.

## 7. Commands, errors, and formalization boundary

All commands ran from
`/workspace/scratch/e98c3f1b2b18/open-math-research`.
Principal execution commands were:

```text
python audit/narayanan01/round38/FRESH_actual_graph_check.py
python audit/narayanan01/round38/FRESH_author_many_diagnostic_copy.py > audit/narayanan01/round38/FRESH_author_many_stdout.json
python audit/narayanan01/round38/PERTURBED_focused_diagnostic.py > audit/narayanan01/round38/FRESH_author_perturbed_stdout.json
python3 audit/narayanan01/round38/FRESH_CAP_DIAGNOSTIC.py --max-q 18 > audit/narayanan01/round38/FRESH_CAP_RESULTS.json
```

The first independent actual-F run exited 1 at a reporting-only call to
`max(empty histogram)`: a center-root split pool had no structurally usable
inverse. The reporter was corrected to record `None` for that empty maximum;
pool recognition was also strengthened to check retained odd inducedness.
No preceding mathematical assertion failed. The corrected run exited 0 in
20.376 seconds. Both public diagnostic reruns and the cap check exited 0.

A later strict hash-recheck command exited 1 on the appended many-fault
report described above. The change was reported immediately, byte-prefix
checked, and the final report reread before this verdict. These two failed
commands are retained in `FRESH_execution_record.txt`; they are not hidden
as a first-pass clean run.

`shutil.which('lean')` and `shutil.which('lake')` both returned `None`.
Neither executable was invoked, and CI was not run. The starting HEAD was
`eabf2d633bbf2084b5e18d83377278a647925631`; only the author's HANDOFF and
research-status tracked changes were present at the final review stage.
The reviewer wrote only `FRESH_*` files and made no remote changes.

The exact input and generated-artifact hashes are in
`FRESH_input_hashes.json` and `FRESH_SHA256SUMS.txt`. The secondary proof and
execution audit is in `FRESH_CAP_REVIEW.md`. No self-reported PASS was used
as a substitute for the mathematical review or actual execution.
