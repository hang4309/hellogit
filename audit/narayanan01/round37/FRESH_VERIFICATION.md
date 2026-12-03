# ROUND37 fresh mathematical verification

Reviewer: fresh independent verifier, separate from all three exploratory
drafters and the primary manuscript author. Base research HEAD:
`5e092666c464e0a037bc4f7171c4aeac1610178e`.

## 1. Version-specific verdict and scope

**No P0 or P1 mathematical defect was found in the reviewed manuscript.**
The analytic arguments support the explicitly stated selected-source
theorems, the saturated C7 family, and the local forcing counterexamples.
This is a mathematical review, not a machine-checked proof. It does not
certify the main inequality, all negative sources, arbitrary frozen traffic,
or unreviewed later file versions.

The exact main version reviewed is:

`research/NARAYANAN_01_ROUND37.md`

SHA256: `4f2e1ecfedb1b044c9146551626fe20e0b6cc4650c74b836fa8dae7a6ff0e231`.

The main hash was checked against the author's handoff before reading.
The same was done for all four initially assigned exploratory/diagnostic
artifacts, whose hashes are recorded below. The review also consulted
the original ROUND21/25/27/32 definitions, ROUND35 Sections 7–9, and the
ROUND36 current-table and residual-network statements.

The exploratory reports are scoped mathematical contributions, not
independent current summaries of the whole round. In particular, the
long-family report's final reference to an induced-C5/weak-neighbor gap
means that its own clique-block construction does not resolve that route.
The combined main manuscript supplies the sparse reserve for induced
collision edges and correctly states the remaining obligation in terms of
non-sparse weak-neighbor collisions. The current manuscript's integrated
scope prevails; no stale contribution-only status is adopted as the round's
current frontier.

The fixed target is only
`per(I + Adj(G)) >= H(G)` for a simple undirected graph and arbitrary
`n >= 1`, where H counts directed Hamilton vertex orderings, reversal
separately, and F is the complement. **That conjecture remains open.**

## 2. Analytic audit: actual inverse slots and mixed reserve

For a fixed actual directed target cycle R of length q, deleting its
adjacent block j leaves endpoints at j-1 and j+2. Thus the exact structural
test is `epsilon[j-1] * epsilon[j+2] = 1`; each usable block reconstructs
at most the two old directions. This checks the positions, the orientation
factor, and the fact that the retained odd cycles supply no extra factor.
All these inverse edges have original weight
`1 / (4(q-1) Phi(E_t))`, so summing their full per-cycle budgets over the
actual E_t gives exactly one.

If R has an induced old inverse of length at least five, the root is
adjacent only to the two endpoints of the retained path; the two removed
vertices remain arbitrary. The word in (37.8) follows. The two forced
ones are at distance three in both directions for q=6 and in just one
direction for q>=8. Neither optional vertex supplies a further ordered
pair at cyclic separation three. This proves b=2 and b=1, respectively,
without using a finite q sample. Chords of R can invalidate an induced
ancestor but cannot create an extra usable block under this root word.

For q=4 a zero invalidates the two distinct positions j+1 and j-2.
The triangle and induced-long marked bounds follow cycle by cycle;
the two marked types occupy disjoint cycle lengths. The stronger sparse
classification marks an entire actual R, including all its competing
inverse identities. Therefore

`H_t + U_t/(1-h) <= 1`

really is a joint bound and implies both the proposed final column load
and the direct residual amount `h(1-H_t)`. No uncharged second copy of a
cycle or old row enters this calculation.

## 3. Analytic audit: every root/channel and the shared restoration

The exact collision condition forces the two surviving root neighbors
to be in different matching pairs. This yields:

* d=2: exactly two type-1 pairs; collisions use type-0 pairs, at most two.
* d=3: exactly three type-1 pairs; collisions use type-1 pairs, at most three.
* d=4: exactly one type-2 pair and two type-1 pairs; the single type-2 pair
  is the only collision candidate.

The inherited d=2 bound is consistent with the fixed-endpoint path
criterion. In particular, it is not a count of arbitrary G nonedges.
The d=4 bound is stronger than the crude degree-only bound of two.

If both cyclic neighbors of the operated root are matching-complete,
each selected pair provides exactly two cross patterns and two directed
outputs per pattern. With a type-1 pair the remaining matching degree is
1 for d=2 and 3 for d=4. With a type-0 pair it is 3 for d=3. Thus the
chosen columns fail every ROUND25 inverse, independently of the pool
selector or the actual even-cycle direction. The m=3,d=3 exception is
explicitly retained outside this recipe.

For m>=4, the largest eight-way increment is `2w/7 < w/2`, and the
largest four-way increment is `6w/7 < 2w`. For m=3,d=2 or4 it is at most
`w/5`. These bounds use the complete normalized row `beta/W` with
`W >= K >= 1`; no W-1 surplus is counted after normalization.

The same original source edge cannot be selected by two of its own
root/channel recipes: the singleton identifies the root, and the
retained actual odd family identifies the operated cycle. Across rows,
the cap resource is the actual triple `(target, actual R, invalid block)`.
Each invalid block supplies `2w_R` total, divided across at most two
claimant blocks and both old orientations. The one-missing cap is at
least `w_R/2`; the double-missing pair has two exclusive claims, total
`2w_R` per old orientation. This protects the whole current I baseline
and all increments simultaneously.

Together with the sparse bound, the described residual paths conserve
every old row and supply exactly two per new group. The full two-direction
group assignment is essential. The manuscript correctly excludes the
interpretation that a previously admitted direction can be omitted from
both the old load and the new demand. Frozen additional traffic and
previously spent caps require the general ROUND36 ledger.

## 4. Analytic audit: saturated C7 family and general even blocks

The core has no induced odd cycle of length at least five using clique
vertices: each such vertex sees every U vertex on the cycle; with at
most two U vertices, any longer clique segment has a chord. Bridges
cannot appear in a cycle. Each satellite is therefore its whole odd
cycle in every zero-domino cover, and the fifth odd cycle must be U.
The remaining K8 cover is exactly C8 or C4+C4. The counts 5040 and 1260
retain directions, identify only rotation, and divide the unordered
4+4 partition by two once.

At a Hamilton pool, each old C7 inverse has six matching-complete block
vertices; its U root sees exactly four matching endpoints. Its missing-F
cross-edge count is therefore `2m-4`, giving K=1. The exact degree
`20m+16=16B` counts all seven roots and both output directions. Every
spectator channel has at most one matching F edge and has both zero
degree and zero K contribution. This remains true when the bridge
endpoint belongs to the matching. Thus W=1, not just W>=K.

For a split cover, Phi strictly increases; the numerator of the exact
K expression is increasing in the consumed even length. Both possible
lengths fail the original K gate. Hence no qualified traffic was discarded
merely because a formal inverse looked inconvenient.

The affected row has exactly four pool edges: only its U root can be
released, and only the original block pair can be borrowed. Choosing an
interior U pair preserves four root neighbors in the remaining matching,
so every chosen endpoint is outside every pool. Both source directions
share the same two endpoints by the stated undirected pattern choice.

The mixed C8 has four unusable blocks. Conservatively retaining all
formal baselines yields `1-8w`; at most two actual rows add `2hw` each.
The resulting bound `1-8w+4hw < 1` includes all other cycle channels.
Independently, direct missing-F edge counts give K'=(5m-6)/(4B) and
K''=(m+16)/(4B), both below one. Exactly the original two directions
remain qualified; their exact final load is `(2+4h)w`.

The distinction between the partial residual schedule and the optional
full-clearing schedule is correct. They are alternative tables, not
additive budgets. The direct-addition obstruction is genuine: an entire
Hamilton group has zero direct residual. It is not presented as failure
of the unrestricted joint Hall problem, which the displayed augmentation
solves for the selected union.

For general even q, the degree and gate formulas reduce to
`D=4[m(q-3)+4]=2Bq`, and the two other mixed inverse numerators agree
with direct missing-F counts. Proper even partitions raise Phi. The
integrality condition is `3m = 4 mod (q/2)`, solvable exactly when 3 does
not divide q/2. The impossible q=6 specialization is correctly limited
to this particular exact saturation parameterization.

## 5. Analytic audit: C5 forcing counterexamples

For the induced displayed C5, summing the missing-F counts at its five
vertices gives `4m-4`. Its exact degrees by the actual selected roots are
`(4,4,4m,4,4)`, and the other odd channels are inactive. With m=3e-1,
the full row satisfies K=W=1. Only the original p gives an output at
root v, because its weak cyclic neighbor has no edge to another pair.
The two matching neighbors of y lie in one pair, so y cannot create
another valid induced-path collision.

Adding the stated old chords does not change which cyclic neighbors an
I move uses. Adding the two v-to-p edges decreases the missing-F count
by two and changes the two root degrees from 4 to 8. Thus the dense
variant has `r=4m-6` and `D=4m+24`; m=3e-3 again gives K=W=1. Its actual
new C6 sees v at all six vertices, so it is non-sparse and has no same-root
escape other than p. This refutes the proposed K-only implication, not
joint Hall feasibility. The main manuscript states that distinction.

A separate fresh C5 verifier was assigned the frozen C5 artifacts, author
reruns, and an independent actual-F diagnostic. Its version-specific
results are in the `FRESH_C5_*` evidence, separate from the mathematical
checks and executions listed in this report.

That verifier reported exit code 0 and no P0/P1 finding. Both author
outputs reproduced byte-for-byte. This primary verifier then checked the
handed-off script/result hashes before reading the independent code and
observations. They check all 128 actual direction rows of the induced
e=2 fixture and all 256 rows of the dense e=3 fixture, including every
source channel/root and every root of each recovered U group. The observed
degrees are 36 and 48, K=W=1 in both, four collision edges per row, and
zero same-root outside outputs. The qualified root-v pool loads are
1/18 and 1/24, respectively; the other recovered-U roots have zero formal
inverses in those fixtures. This confirms the explicit direct slack and
prevents treating the no-same-root-escape example as a Hall obstruction.

Focused additional controls use original K and the actual pool selector,
detect a changed selector or a chord in U, and verify shared restoration
with five colliding channels or three roots of one old cycle. These remain
finite named controls; they do not promote the analytic theorem to a
formal or exhaustive graph result. The C5 verifier did not read or certify
the final main manuscript; that version-specific task is performed here.

## 6. Executed evidence, independent of reported PASS labels

The author's exact command was executed unchanged:

`python3 audit/narayanan01/round37/LONG_focused_diagnostic.py`

Exit code: 0. Stdout was captured in `FRESH_author_LONG_run.json` and is
byte-for-byte identical to the supplied `LONG_focused_diagnostic.json`.

The reviewer then wrote and executed a separate script without importing
the author's code:

`python3 audit/narayanan01/round37/FRESH_independent_check.py`

Exit code: 0. Stdout: `FRESH_independent_check.json`.

### 6.1 Nonstandard-tour 75-vertex context

All six actual C8 tours were independently permuted, retained satellite
directions were mixed, and root 3 placed the bridge endpoint in the matching.
The 96 complete pool predecessors were reconstructed from actual F.
All had K=W=1, 96 directed outputs, and exactly four true collision edges
belonging to four actual groups per row. Their collision groups overlapped
in 103 actual group identities overall; no separate row budget was issued
for those descriptions.

All 96 changed actual columns were then independently inverted and gated.
Every one had K histogram `{1:2, 5/6:6, 7/12:80}` and exactly the same two
qualified rows that claimed its increments. Each final partial load was
`11/336`. The complete 96-row losses and gains were checked exactly.
A split cover in a different K8 produced histogram `{7/11:16, 9/11:80}`,
so every formal inverse failed K there.

### 6.2 One 49-vertex actual column with multiple active channels

This separately constructed F combines actual root words 1110, 100100,
10000100, and 110110 on four retained cycles. It has 18 actual inverse
rows, all original-K qualified, each with at least four active odd
channels. Every normalized load used the complete row mass.

The respective usable-block counts were 2, 2, 1, and 4. The first three
are sparse for h=2/5 and carry triangle or induced-long traffic; the last
is a deliberately dense chorded case outside the sparse hypothesis.
The marked normalized inequality was checked exactly. The simultaneous
formal baseline plus all correctly shared caps was `437/512 <= 1`.

The 110110 cycle has two invalid blocks with two structural claimants
each. A deliberately incorrect unshared allocation spends `21/256`
against each resource `21/512`; the diagnostic detects that factor-two
overcharge. The manuscript's shared division spends exactly the resource.
This is an adversarial control of a known capacity failure, not a new
defect in the reviewed theorem.

These are two named actual-F fixtures, not a graph-order sweep, a hidden
holdout score, or a finite proof of any unbounded statement.

## 7. Severity and remaining limits

* **P0: none found.** No reviewed analytic safety/capacity claim was
  falsified by the independent derivations or executions.
* **P1: none found.** No unrecorded repair was needed to make the stated
  selected-source theorem valid.
* **P2, acknowledged mathematical limitation:** a non-sparse collision
  at a root without both matching-complete cyclic neighbors, and the
  remaining m=3,d=3 dense long-cycle case, are not covered in general.
  The original K gate does not remove this limitation. All competing
  rows must remain in the actual current-table ledger.
* **P2, evidence limitation:** the scripts are finite arithmetic checks.
  No Lean, Lake, CI, or theorem-prover verification was run. No conclusion
  about all negative sources or the main inequality follows.

No draft, primary manuscript, protected file, ref, GitHub object, issue
reply, or PR was modified by this verifier. Only `FRESH_*` evidence files
were written. A later main/report/script hash requires a new check;
this verdict is not a blanket approval of unknown subsequent versions.

## 8. Exact reviewed/executed hashes

| Artifact | SHA256 |
| --- | --- |
| `research/NARAYANAN_01_ROUND37.md` | `4f2e1ecfedb1b044c9146551626fe20e0b6cc4650c74b836fa8dae7a6ff0e231` |
| `JOINT_ODD_REVIEW.md` | `1155e04b99e7ddbd900cc64b188ec4fa4c5748fe59fd9b17cf67fb1d29322193` |
| `LONG_SATURATED_REVIEW.md` | `97469b89c0f952a4dbdb89ecd03f4f2b88586568ede9ca18ee019ded270464ce` |
| `LONG_focused_diagnostic.py` | `a617009f424cbd5867c3c3b78f6bf0f49518aecc2aa30b195758a342175444d0` |
| `LONG_focused_diagnostic.json` | `d13c163c8f009d6f2df822bebdcf0cee3258c765cae3e7e85887ad3a5991025e` |
| `FRESH_author_LONG_run.json` | `d13c163c8f009d6f2df822bebdcf0cee3258c765cae3e7e85887ad3a5991025e` |
| `FRESH_independent_check.py` | `795b0a7a6bbe225f290ee9074c129e7d4b45a59fbd6dc517a93c1d62478e7e96` |
| `FRESH_independent_check.json` | `84f0b0cf563ad3d43b70ec922a0cf97200ba54b8c9a3f41ace1d33257204f5e7` |

C5 execution evidence was produced by the separate fresh C5 verifier.
The following handed-off hashes were independently recomputed here before
reading its diagnostic code and result:

| Artifact | SHA256 |
| --- | --- |
| `FRESH_C5_independent_check.py` | `6b8d599eeabe99dc6c9894c3c9afa08cbada90f9590c52d0e32e4197a9b1ba69` |
| `FRESH_C5_independent_results.json` | `95aab35f247fe644fd0a19b21eeb1febe320f7a233fbc5bf099100d4c9f1cc70` |
| `FRESH_C5_public_induced.json` | `36167e3d779620701aee684649a839364da5fdab635fd2bb2fe9edcf45b5d4ea` |
| `FRESH_C5_public_dense.json` | `4e4280da0800d5e048638b8d45c78a8a5a213a207f5fa435f25b181a6a5043e2` |
