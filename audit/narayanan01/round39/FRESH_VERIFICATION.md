# ROUND39 fresh independent verification: seven-center family

## Verdict and exact scope

**Approved for the stated selected-source theorem.** I found no P0 or P1
mathematical defect in the frozen `MULTICENTER_REVIEW.md`, and independently
verified the integrated manuscript's §§5–8 against that proof. The theorem
is for all original-positive-part-K-qualified ROUND21 rows and all ROUND25
rows of the specified graph family, for every even q≥28. It is not a proof
of the arbitrary-n permanent/Hamilton inequality.

One **P2 precision defect** occurred when the integrated manuscript
compressed the induced-cycle argument. Its sentence about every block
segment having at most one vertex with “at most two U vertices” has an
induced-triangle exception. The drafter repaired this by separating the
zero-, one-, and two-U cases. The original sentence, concrete counterexample,
and exact revision gate are preserved; no error was silently removed.
There is no remaining blocker in the reviewed seven-center proof.

This is a fresh reviewer/verifier pass, not author self-certification.
I derived the forward/inverse operation, original K, complete W, and
column inventory before reading the author diagnostic code. I then wrote
and ran independent code with no author imports. The author code/output
was inspected only after that successful execution. The fixture was the
publicly named q=28 graph; this is not advertised as a hidden holdout.

The integrated-manuscript review here covers §§5–8 and the corresponding
evidence/scope statements in §§9–10. It does not independently certify the
other-channel or duality theorems in §§2–4, remote issue-history claims,
or protected-file claims made by other subtasks.

## 1. Hash gates and reviewed versions

Starting repository HEAD was
`1f1b3e2072350f69f9d57633bca91e120fc52372` on the research branch.
All claimed hashes below were recomputed before their contents were relied
upon.

| Artifact | SHA-256 |
| --- | --- |
| Frozen multicenter proof | `db76fb48ca9331af12fd1cd2686570fe98329c6021d1d69d15a4bff8de4e47fd` |
| Author diagnostic source | `f67a136c79d6d5302b145a86e12aac7ca793bdcae2a79143ae35502378045399` |
| Author diagnostic result | `f6e935af819536020828342c453f72f168b8da038318a71e88de2ff13ca6a3a9` |
| First integrated manuscript | `de9ff64a4a6c3a9e094cc52bc1afe64d0ec3cb5e6c1df3e6c8efbb14f974d6b3` |
| Corrected integrated manuscript reviewed here | `5d033814bfe35df8e6c1308c90c4ae705ded0dc33fc7d300760ecdc40a54a427` |
| Final manuscript after evidence-only update | `3efe0b177df997dec6a586fbeeb52b00d830e922a98775a6b51729697d1aaf04` |

The HANDOFF and ROUND21/25/36/37/38 hashes also matched the frozen proof's
input table. The original ROUND21/25 definitions and ROUND38 normalization
ledger were read directly. Their full hashes are in `FRESH_input_hashes.json`.
At final housekeeping the root-owned HANDOFF had subsequently changed to
`aae630bb786d3f632bed762f3b836ffeabc6b7dbddc768e6c5601c685ef1846e`.
The initial verified HANDOFF hash is retained in the input record; the
later HANDOFF was not reread or used to change this mathematical review.
The detected housekeeping mismatch is preserved there and does not alter
any frozen proof, diagnostic, or manuscript hash.

For the manuscript correction, I did more than inspect a fresh paragraph:
replacing the corrected paragraph by the exact previously read paragraph
reconstructed the first manuscript's SHA-256. Thus the checked revision
changed exactly that paragraph and nothing else. The reconstruction is
recorded in `FRESH_manuscript_diff_gate.json`.

The final §9 evidence update also passed an exact reconstruction gate:
removing its new evidence row and restoring the previously read evidence
paragraph reconstructs the corrected manuscript's hash. Its counts,
shared-column fractions, independence claim and P2 record agree with this
review. `FRESH_final_manuscript_gate.json` records that check. The present
approval therefore includes the final hash `3efe0b17…`; later edits still
require their own diff/hash gate and are not silently certified by a
matching pathname.

## 2. Independent all-q scrutiny

### 2.1 Induced supports, full covers, and selector

The simplicial claim for each y_i is exact: its entire neighborhood is
the ordinary part of B_i together with u_i, a clique. Such a vertex cannot
lie on an induced cycle of length at least four. After removing marked
vertices, an ordinary block vertex sees every chosen U vertex, so an
induced cycle containing it has at most two U vertices. With no U vertex
the cycle lies in one clique; with exactly one U vertex its remaining
path lies in one clique and cannot form an induced cycle of length at
least four. With exactly two U vertices, a block segment of length at
least two creates a chord. Bridges cannot belong to a cycle.

It follows that the complete induced odd-support list of length at least
five is U and the four satellite C5s. A satellite's vertices cannot be
covered by a different cycle using its bridge. Therefore every R25 full
cover uses all four satellite cycles; its required odd number of at
least five eligible odd cycles then forces U as the fifth. Ordering every
U vertex before every satellite vertex makes the original lexicographic
selector choose U. The remaining cover consists of even cycles of length
at least four separately inside the seven blocks.

The exponential generating function counts actual directed permutation
cycles, with rotations identified and reversal distinct. Consequently
the stated E_q^7·2^4 group count and ((q−1)!)^7·2^4 Hamilton-group count
use the correct direction convention. No enumeration is needed for these
identities or the theorem.

### 2.2 Complete pool inverses and the original positive-part gate

At a Hamilton pool column, every I inverse must choose one of its seven
actual C_q tours, remove one adjacent two-vertex block, close the remaining
path with the actual singleton v, and choose one of the two old directions.
No other inverse channel exists. The matching has exactly four pairs:
D_v and the removed block.

All satellite channels have at most one F edge to the matching. This
both makes their original positive K terms zero and prevents every actual
I operation on those channels. The operated channel has precisely the
missing counts 4, 5, 9, or 10, according to the stated cases. Hence

\[
\Phi_H=\frac{7q}{2(q-1)},\quad w=\frac1{14q},\quad
K=\frac{[4-r_C/(q-1)]_+}{\Phi_H}
\ge\frac{8q-28}{7q}\ge1.
\]

Qualification uses this original positive part, not complete degree or
the later normalized row weight. Each structurally usable Hamilton
inverse is thus included.

If any block is split, there are at least eight even cycles. Each actual
cycle of length a contributes a/(2(a−1))>1/2, so Phi>4. The consumed
channel numerator is at most four, and every satellite K term stays zero.
Thus K<1 for every split-pool inverse, including inverses producing old
triangles from C4s. This argument covers every allowed even partition,
all tours, and both old directions.

### 2.3 Complete W and the double-G correction

Expanding both legal cross patterns at every actual old root and matching
pair gives

\[
D=4(Lm-r_C)+2H_{GG}.
\]

Each missing cross edge appears at the two neighboring roots; this
explains the factor four. A doubly missing pattern restores the final
positive term. In the operated channel only v and possibly y_i can miss
matching endpoints. A double-G pattern therefore requires those vertices
to be two cyclic steps apart. Its count is four in the center case and
4−eta otherwise, with eta=0 exactly at distance two in U. This independently
recovers all seven degree signatures and their adjacent-block multiplicities.

The two old directions remain distinct rows. Each legal pattern has both
actual output directions. Reversing an old row does not license discarding
its duplicate output incidence. The exact row normalization is W=Dw,
including every old root and all four matching pairs, not W=K.

The table shows D≤16q−32. It also gives the claimed A_q, B_q, C_q and
H=A_q+2B_q+4C_q. The count at each root is one center, two distance-two
centers, and four generic centers. The satellite bridges break visible
graph rotation symmetry but contribute no active operation or K term, so
they do not invalidate this load invariance.

### 2.4 Whole-group deficit and the exact obstruction

There are 14q−24 usable actual old directions at every Hamilton pool
column. Thus

\[
H\ge\frac{14q-24}{16q-32}
=\frac78+\frac1{4(q-2)}>\frac78.
\]

Every qualified normalized contribution is at most its original edge
weight. The original inverse bound yields H≤1; in fact the missing formal
slots already give H≤(14q−24)/(14q)<1. The complete direct residual of
the seven-column group is consequently 7(1−H)<7/8<2. This rules out
direct addition under every distribution across that group, not merely
a uniform one.

For the center inverse with y_i adjacent to v in the old cycle, the root
word on the actual pure block tour is all ones. The root has pair types
2,1,1,0. Since y_i misses every U matching endpoint, both patterns fail
on all three U pairs. Only the borrowed block pair works; its four outputs
are all genuine pools. The stated K=W=(8q−28)/(7q), including K=W=1 at
q=28, follows from the complete degree and the original gate. This is a
true no-same-root-exit row, not a failure of an artificially small cap.

This does not prove that every alternative allocation must move that
row. It proves that the explicitly chosen minimum-overload withdrawal
moves it and therefore needs an independently justified alternative root.

### 2.5 Deterministic other-root exits and the full shared reserve

A qualified pool-incident row has exactly one U vertex in its operated
old cycle, exactly four pool edges, and four different actual directed-tour
groups. Any other root has the wrong singleton support; satellite channels
have zero degree. The row cannot acquire additional pool edges from a
different group or a split cover.

There are at least q−3 ordinary vertices in that old cycle. At most four
are adjacent in the actual cyclic order to v or y_i. Therefore at least
q−7 ordinary vertices have two ordinary cyclic neighbors. The least such
vertex z and the least U matching pair are well-defined and unchanged by
reversal. Both patterns and both directions are legal. The remaining
matching has six endpoints, all adjacent to z. The recovered odd support
therefore has root degree six, excluding **every** R25 pool without any
assumption about its originating group.

The resulting column has one mixed C_q and six pure cycles in other
blocks. The singleton z has no F neighbor in any of those other blocks.
Consequently none of their actual cycles supplies any inverse; this is a
complete inverse exclusion, not a qualification shortcut. The mixed cycle
has at most 2q actual old directions and common original weight w. For
every qualified ancestor W≥K≥1, so its full normalized baseline is at
most w, whether or not it is modified. Hence the complete baseline is
at most 2qw=1/7.

Giving each eligible actual inverse edge its one allowance hw, h=2/7,
adds at most 2qhw=h/7. The resulting whole-column bound is 9/49. An actual
column/edge is counted once even when it is shared by reversed source
directions or several originating groups. The argument protects all
unchanged qualified ancestors and even reserves slots for unqualified
formal inverses. It does not need a missing block on the mixed cycle:
its root word is indeed all ones.

### 2.6 Conservation over all groups

Exact support/matching/selector recovery makes distinct R25 pools
disjoint. The initial table contains every originally qualified R21 row,
normalized once. At every Hamilton pool set delta=H+h−1 and lambda=delta/H.
H>7/8 gives positivity, and H≤1 gives lambda≤h. Removing lambda times
each old normalized edge leaves total column load H−delta+h=1.

The same actual old row loses 4lambda/D across its four groups. Restoring
lambda/D on each of its four chosen outside edges exactly restores its
unit row. Since lambda/D=lambda w/W≤hw, every restoration respects the
previously allocated shared-column cap. There is no repeated W−1 budget
and no separate row allowance for each originating group.

All split pools receive h directly, with no qualified old traffic. Every
other column is unchanged or is one of the audited mixed-column forms.
Each new direction has seven entries h/2=1/7. This proves the simultaneous
unit-row, at-most-unit-column table and therefore the unrestricted u=1
cuts for this selected finite source union on each graph in the family.
The quantifier over all even q≥28 is justified by these analytic bounds,
not by the finite check below.

## 3. Bounded independent execution

`FRESH_diagnostic.py` builds the actual n=223 graph with 4,007 F edges.
It uses labels 0,…,6 for U, marks the least vertex in each block, and
uses consecutive satellite labels 203,…,222. It preserves all directed
cycles as tuples modulo rotation, never modulo reversal. Its edge-set
checksum, full cover data, per-channel K/W records, and inverse identities
are in `FRESH_results.json`.

The only tested Hamilton column is the u_0 column of the named natural
block tours and satellite directions. Its complete inverse inventory
already realizes all seven signatures:

| r_C | Complete D | Original K | Complete W | Actual old directions |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 416 | 52/49 | 52/49 | 4 |
| 5 | 412 | 103/98 | 103/98 | 24 |
| 9 | 396 | 99/98 | 99/98 | 264 |
| 9 | 402 | 99/98 | 201/196 | 16 |
| 9 | 404 | 99/98 | 101/98 | 8 |
| 10 | 392 | 1 | 1 | 48 |
| 10 | 400 | 1 | 50/49 | 4 |

All 368 actual inverse directions qualify under their original K. For
each, all actual forward outputs were generated and deduplicated; their
count equals the independently summed complete root/pair/pattern/direction
degree. No legal operations collapsed to duplicate actual edges.

The exact normalized sum is

\[
H=\frac{246836864497}{266393782200},\qquad
7(1-H)=\frac{19556917703}{38056254600},\qquad
\lambda=\frac{56555591497}{246836864497}.
\]

The whole-group interpretation uses the analytically checked root/tour
invariance; the script does not claim to have sampled all groups. Four
obstructed actual directions at this one named column have exactly four
same-root outputs, all pools, and K=W=1.

One actual split control replaces the first C28 by C4 and C24. At its
single u_0 column, all 368 structurally usable directions fail the original
gate; the maximum is 396/445. This is one control, not a partition census.

### 3.1 A genuinely shared column, including unchanged traffic

The chosen obstructed source has matching
{(1,2),(3,4),(5,6),(8,9)}, operates on its old C27, and chooses new root
z=11 with borrowed pair (1,2). Its reversal is a distinct actual row and
chooses the same four output columns. The full selected-column inverse
inventory is:

| Inventory item | Actual observed result |
| --- | ---: |
| Mixed-cycle actual inverse directions | 56 |
| Inverses through each of six other actual C28s | 0 |
| Original-K-qualified directions | 4 |
| Qualified directions receiving an increase | 2 |
| Qualified directions remaining unchanged | 2 |
| Other actual directions excluded only after original K evaluation | 52 |

The two changed directions are the two orientations reconstructed by
borrowing (1,2). The two unchanged directions instead borrow (0,7).
All four have K=W=1, D=392 and baseline 1/392 each. Thus the complete
qualified baseline is **1/98**, including the two unchanged competitors.
The exact full ledger is

\[
H_{\rm base}=\frac1{98},\qquad
\Delta=\frac{56555591497}{48380025441412},\qquad
H_{\rm final}=\frac{550229320491}{48380025441412}
\approx0.01137306802695516<\frac9{49}.
\]

Each changed row's four pool outputs were recovered by the complete
induced-support/matching/selector test, found to belong to four distinct
groups, and charged once in its combined loss. The script examines every
qualified inverse at this shared column to decide whether its exact
restoration recipe changes that edge. It does not limit the incoming
inventory to the initially chosen rows.

After completing this independent run, I compared the actual column
against the frozen author output. Its plain-tuple identity hash is
`7332968ca9a6ac02aedb850448661242534b64be364dceaf76fcea5d975680f8`.
The author record for that exact column agrees with all counts and exact
fractions above. This later comparison is corroboration, not the source
of the independent result.

The primary execution finished with exit code 0 and empty stderr on
2026-12-03 at 21:32:17 UTC. The executed script hash is
`2698e3512ef8be2c6c6b8eb0211042ead9533b26e667153b20bd8c1dc6db9021`.
`FRESH_execution.json` preserves the command, start/end times, exact
stdout, exit code and script hash. The bounded independent scope was
sufficient; I did not rerun the author's broader sample to inflate the
number of diagnosed objects.

For publication, the executed script is preserved byte for byte as
`FRESH_executed_script.py`. The current `FRESH_diagnostic.py` changes only
the result-JSON write call from indentation to compact separators. The
existing result was losslessly reformatted from 1,854,408 to 573,228 bytes;
all actual rows and inverse records remain. Parsed JSON equality and
exact reconstruction of the original pretty JSON bytes were both checked.
No mathematical code changed, and no rerun was performed or claimed after
formatting. `FRESH_format_record.json` preserves the old/new script and
result hashes and the exact one-line format change. The current script
hash is `8797806a3b3b8aeecd4af71662832a9ed5dcab2133bbc5157d5d3a830228a974`;
the compact result hash is
`d26fe52869aafee40809d90a0cf9e4817b0ebd7abbea1c68168bb02c01b26823`.

## 4. Preserved precision finding and limits

For the initial manuscript's §5.1 sentence, the actual vertices
{0,8,9} induce the triangle with edges (0,8), (0,9), (8,9): one U vertex
and a two-vertex block segment. The statement about every such segment
having length at most one was therefore literally too broad. It did
not contradict the classification of induced odd cycles of length at
least five. `FRESH_precision_finding.json` records this concrete example
and its repaired status. The replacement paragraph correctly separates
the three U-count cases, matching the frozen proof's valid argument.

The finite run is not an all-q proof, an all-tour census, a graph-order
sweep, a word census, or a network sweep. No Lean, Lake, CI, or new compiled
theorem was run or claimed. No P0/P1 counterexample was discovered, and no
failed diagnostic run was discarded. The only discovered error was the
preserved and corrected P2 sentence above.

The manuscript correctly leaves the arbitrary-F problem open. In
particular its 1/7 reserve relies on the actual absence of all six pure
inverse channels at the new singleton; that bound cannot be transferred
to an arbitrary mixed column whose other cycles are genuinely occupied.
The group deficit is not an unrestricted Hall counterexample and does
not prove that every selective-freezing strategy must fail.

Only this `FRESH_VERIFICATION.md` and `FRESH_*` diagnostics, results,
execution, finding and hash records were written by this verification
subtask. No author, HANDOFF, main/CRIM, Lean, PR, or remote artifact was
modified.

`FRESH_SHA256SUMS.txt` freezes this subtask's review, source versions,
complete result, execution log, input gates, precision finding, manuscript
revision gates, post-run author comparison, and lossless format record.
It does not purport to freeze artifacts owned by the separate structural
reviewer.
