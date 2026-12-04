# ROUND42 fresh independent global review

**Role:** fresh independent reviewer/verifier, not an author of the mathematical notes or implementation.  
**Starting research commit:** `0d10ff732e4351c090033745587fd3d29cb30382`.  
**Branch:** `narayanan-01-20261201`.  
**Final reviewed main:** `research/NARAYANAN_01_ROUND42.md`, SHA-256 `b33a84ff63b0e24e5435886edbce99b60e31be06403e00bd2957a504eb819473`.

## 1. Verdict and severity

**APPROVE the frozen main's stated auxiliary-union theorems and witness claims.** This is an analytic review supported by the independent finite executions described below. It is not a machine-checked proof, an all-cover enumeration, or approval of the main Narayanan conjecture.

| Severity | Result | Disposition |
| --- | --- | --- |
| P0 | None found. No reviewed mathematical or evidence claim was falsified. | No redraft required. |
| P1 | None found. No omitted shared-column competitor, source-direction multiplier, original-qualification bypass, or integration defect was found. | No pre-freeze correction required. |
| P2 | The evidence remains finite; the theorem concerns only the specified source union; the prospective theta carrier lacks a proved joint table. | These limitations are already explicit in main §§4, 8, 10. Nonblocking; no broader signoff is given. |

The author diagnostic's claimed PASS was not treated as independent evidence. I did not read or import its implementation, its JSON result, another reviewer's code, or another reviewer's result. The independent program was written from the mathematical definitions using Python's standard library only.

## 2. Hash gates and reviewed sources

Each handed-off author note was hash-checked against its announced hash before content review. The integrated main was separately hash-checked after the independent execution and then read in full. The execution itself rechecked all eight original/author inputs listed in its `input_sha256` object before constructing any graph. `FRESH_GLOBAL_review_gate.json` records the final combined gate, including the main.

| Reviewed input | SHA-256 |
| --- | --- |
| `research/NARAYANAN_01_ROUND21.md` | `32d36e812c8459f394f013cad0dae6d17d09833884f46c6b4e6d1185b226d25c` |
| `research/NARAYANAN_01_ROUND25.md` | `fe4d83b02653843b5836b34bbf829b78f066acd35deefc0bab1f28e274cf703d` |
| `research/NARAYANAN_01_ROUND27.md` | `aa7c776f27742658a14d29e4fdd509fdb00581b7eba5207850fd53cd9c07795b` |
| `research/NARAYANAN_01_ROUND36.md` | `fee706fcdc15583e79548846d4e54c6d4222935cace7e763a93a5e86b698196a` |
| `research/NARAYANAN_01_ROUND41.md` | `eabf5ca56abac195a0f892ba3815f2f57e06f43dd434571d821f1c736f3ca216` |
| `WITNESS_ANALYSIS.md` | `4219d9b748161a6c4f889e139a108196737dd7a9c387afb7f1212ba685c951b7` |
| `SLOT_CAPACITY.md` | `1dc26f030b7116ef181c747185e974b0c9a608b09c87a3ffbad4f91abd3c98bc` |
| `DENSE_FAMILY.md` | `b1a50b567b472785dc004134e49c20136b6fc26e27bcbffddf2fe4029d7c6d7e` |
| `research/NARAYANAN_01_ROUND42.md` | `b33a84ff63b0e24e5435886edbce99b60e31be06403e00bd2957a504eb819473` |

The original R21 gate, R25 source restrictions/selector, R27 exact collision test, R36 joint network, and R41 restricted scope were reviewed before the new proofs. In particular, the R25 no-triangle condition is a restriction on the selected source cover; ambient triangles were allowed throughout this audit.

## 3. Global carrier and selector review

Main §2's support classification survives the new dense edges and also works for the broader chordal ordinary core.

- A mark's full neighborhood is a clique: its ordinary neighbors are a clique by hypothesis, its only U neighbor sees all of them, and marks are independent. Thus a mark cannot occur on an induced cycle of length at least four.
- In an induced cycle using both U and the ordinary core, five or more vertices force at least three vertices on one side of the complete join. A vertex on the other side would have three neighbors on the cycle, giving a chord. The ordinary core's chordality excludes a cycle entirely within it.
- A satellite's only external edge is a bridge. It cannot participate in a cycle that leaves the satellite.

Consequently the only eligible induced odd supports are the specified U and four satellites. An R25 source, which requires at least five such disjoint supports, uses all five. Ordering U first preserves the **original support selector**, including the equal-length case ell=5. No orientation or support label is added to a source.

Different group pools are disjoint by the original reconstruction: root plus all matching endpoints recover the selected support; the induced-path/alternating matching test recovers its deletion; actual retained directed cycles recover the rest of the group. This does not make old rows or repair columns private.

For the dense C7 member, the actual added edges are between different original ordinary-nonport sets. The graph remains distinct from one obtained merely by renaming nonports as ports: an ordinary nonport still misses six foreign marks. The independent q128 reconstruction counted all 302400 added edges and checked the recorded genuine cross-block transition 789--173.

## 4. Original K, complete W, and simultaneous flow

Every pool inverse has its unique U vertex v, a unique core matching pair p, and the four retained satellites. A satellite has at most one edge into the matching, so its own original positive-part K term is zero and its actual I degree is zero. This is a graph-derived exclusion, not a deletion of inconvenient channels. The program nevertheless calculates every odd channel directly.

Only releasing v and borrowing p can reach another R25 pool. The maximum of four pool outputs therefore applies to the **entire actual row across all groups**. Reversal of the old cycle remains a different source; it is never divided out as a source identity. In the independent enumerator, complete output objects are deduplicated, and the enumerated number is checked against the channel degree count.

The global repair counts in main §3 also apply to actual columns rather than to group descriptions:

- A released-mark column contains three U vertices in its sole changed even circle. To recover the matching of a pool ancestor, an inverse must borrow two U vertices. Three vertices of an induced odd cycle of length at least five span at most two edges, giving at most four actual old directions. The mark sees at most one of these three vertices, giving at least two zero positions and four absent direction slots in that same channel.
- A same-U-root column contains exactly two U vertices, in its one inserted adjacent pair. There is only one candidate U--U block, hence at most two actual directions globally. Any D_v pair has at least one endpoint missing from v's neighborhood. A single zero forbids block starts j+1 and j-2; they are distinct modulo every even output length at least four. This is the necessary ell=5 boundary argument, with no type-0 assumption.

The root classes are disjoint. In the dense specialization, the optional ordinary-root C5 branch adds a third disjoint class, and its unique U--U block gives at most two increased directions. Every other actual inverse channel remains in the baseline.

The flow in main §4 respects R36's one-row/one-column accounting. A complete original-qualified row is normalized once. At a pool, the actual overload is withdrawn proportionally; 0<=lambda<=h follows from the original normalized load being at most one. An old row combines all its withdrawals before splitting the loss among four distinct exits. Equal operated length and retained length multiset make the relevant beta equal to the repair slot weight. The per-column direction bounds then control the sum of all restores, including every possible originating group.

Each old row remains exactly one. Each new actual direction has ell outputs of weight 1/ell. Previously admitted pure R25 rows are counted once in the replacement table; R21/R25 rows are disjoint by matching count. No removed W-1 is spent again. This explicitly constructs the residual routes needed by R36, rather than assuming that individual pool checks imply a joint flow.

## 5. Exact deficit and dense-window review

The exact structural count uses the actual cyclic word, including C4. The decomposition into structural absence, original K exclusion, and normalization deficit accounts for each actual block/direction once and sums to 1-H. The missing-cross-edge identity in main (42.5) counts disjoint endpoint classes. The independent program checks this identity for every structurally usable inverse it constructs, and checks the exact deficit identity for every audited column.

For the C5 override, ordinary p endpoints and the ordinary clique are essential. In a non-U--U inverse, the distinct old U endpoints alone contribute at least six missing cross edges, while the satellite terms remain zero. The strict lower endpoint Phi>14/5 excludes these ten directions by **total original K**. The U--U inverse has r=4 and degree 64, with both old directions preserved. At Phi=16/5 it remains qualified with K=W=1; the argument does not incorrectly discard this boundary. The general L window is scoped to the same three-U, ordinary-clique, zero-other-K structure and is not imported into the chordal-H theorem.

The occupied C38 certificate also respects the actual table. Its inverse old circle and every matching endpoint have all required cross edges, giving r=0, D=592, K=W=4/Phi and incoming 1/592. Twenty-two different occupied direction slots provide their current deficits. They are not twenty-two copies of a donor-row surplus. This certificate and the ten K-excluded C6 slots are alternatives; neither deletes another channel's baseline.

## 6. Unbounded witness review

The proof of main §7 was checked independently of the named finite computation.

The five ordinary small channels contribute 103/144 at every pool root. For the giant circle, subtracting at most 24 structurally absent directions and another 28 directions borrowing a mark leaves at least 2j-52 directions. Their missing count is at most 54, including root-to-U, mark-to-U, and mark-to-borrowed-ordinary edges. At j>=79 this passes the original K gate, and the complete degree upper bound 16(j-1) yields H>=4/5. Hence the **whole group's** direct residual is at most 7/5<2, uniformly over all actual tours on the stated supports.

All four pool outputs of either marked C5 direction remain in this subdomain. Their actual overload fractions satisfy lambda>=3/28. Combining the four withdrawals once per row and dividing among its four exits yields the genuine common-column increment Delta>=3/896. This is a lower bound on actual restoration, not a comparison against a maximal permitted increment.

With the stated mark spacing, the six root-word zeros forbid exactly twelve distinct giant blocks. All other channels have no structural absence. Thus S0=24w_J<2/(j-1)<=2/737<3/896<=Delta. This proves the required shortage of the exact weighted structural component. The existence of legal same-root alternatives, and the distinction from a full Hall failure, remain explicit.

## 7. Independent executions and observed values

The program [FRESH_GLOBAL_check.py](FRESH_GLOBAL_check.py) uses only standard-library modules. It constructs adjacency sets, actual directed cycles with rotation identified and reversal retained, complete source/target identities, every odd-channel K and degree, all inverse channels, exact Fraction weights, the original selector test, complete marked-row output sets, and all their actual pool withdrawals.

There was one execution of this independent script. It returned exit code **0**, with empty stderr, in **22.667075091 seconds**. Exact command, runtime path, UTC timestamps, output hashes, stdout and stderr are preserved in [FRESH_GLOBAL_execution.json](FRESH_GLOBAL_execution.json), [FRESH_GLOBAL_stdout.txt](FRESH_GLOBAL_stdout.txt), and [FRESH_GLOBAL_stderr.txt](FRESH_GLOBAL_stderr.txt).

| Reviewer fixture | Important observed result |
| --- | --- |
| ell=5, ordinary core K4 with one edge deleted, mark-free predecessor | K=W=3; all four exits use a type-1 pair with exactly one root-word zero; one U--U block and two qualified pool-incident old directions at each output. |
| ell=5, ordinary core K6 with one edge deleted, two marks attached to U vertex 0 | K=7/4 while W=2; the least mark is adjacent to the old U root; all four exits are legal and outside every pool; two U--U blocks are present, with two qualified pool-incident directions in this fixture. The proof's upper bound of four is not claimed attained. |
| Frozen named q128 graph and cover, reconstructed independently | Entire-group residual 1.1176966636032606; exact S0=0.0025806031636799866; true Delta=0.004687286159117232; final repair load 0.6743293357742681. All exact fractions agree with the frozen witness note. |
| Reviewer-selected q128 cover: all four C38s alternate vertices from two different original blocks, giant tail reversed | Entire-group residual 1.125899181872724; same exact S0; true Delta=0.004646275542203516; final repair load 0.6738542548441316. The giant has 1440 qualified directions, compared with 1444 in the named cover, demonstrating that the program did not impose tour symmetry or reuse the first ledger. |

For the named reconstruction, the exact values were:

    whole-group direct residual = 9455847169061820952690463 / 8460119348104526103566880
    S0 = 555 / 215066
    true Delta = 1217288088273563070509 / 259699972852269376470688
    H + Delta = 6065650691955709498067841978054055641 / 8995086480986476302676862041496022860

Both q128 covers retain all six positive-flow repair channels. Each C38 contributes 19/148; the modified C6 contributes 1/32. Both marked old directions are reconstructed and their complete four-column withdrawal ledgers are retained. Both the ten ineligible-slot reserve and the twenty-two occupied-slot reserve separately exceed the measured total increment.

The output contains 35368 distinct cached undirected-channel/matching profiles per q128 cover. That number is an internal numeric-cache count, **not** a count of distinct source directions, hidden cases, graph orders, or complete graphs. Source identity and direction multiplicity are handled separately.

These are two named covers on one q128 graph specification and two small ell=5 boundary fixtures. There was no graph-size sweep or broad graph enumeration. The finite computations do not establish the claims for all q, ell, covers, or tours; those are the analytic obligations reviewed in §§3–6 above.

## 8. Final-main integration and prospective theta route

The final main was read in full after its separate hash gate. It correctly distinguishes the general two-branch chordal-H theorem from the C7 dense qualification window. The named author C38 supports are not mislabeled as all mixed; the analytic family and the independent mixed-cover fixture are separate. It preserves all six channel baselines, actual source directions, original qualification, and withdrawal-based increments.

Main §10's concrete theta construction has two induced C7 supports and an even third theta cycle. Its completely joined ordinary clique adds no new induced long cycle, and the two odd supports overlap. The stated next task is explicitly **not proved**: its original qualifications and global inverse multiplicities require new analysis. Neither the earlier R36 theta result nor the present unique-U proof is presented as closing it. This integration introduces no unsupported extension of the proved theorem.

The review did not verify the primary agent's separate remote issue reads, remote branch refresh, or author rerun provenance. Those are outside this mathematical/code audit and have their own records. It also did not run Lean, Lake or CI. No protected file, author file, historical research note, git state, issue, or external service was modified by this reviewer. Only `audit/narayanan01/round42/FRESH_GLOBAL_*` files were written.

## 9. Frozen evidence

| Artifact | SHA-256 |
| --- | --- |
| `FRESH_GLOBAL_check.py` | `9f49b625dc147f08c0c5fefef61f29bb58bead512f0dcccc7b227eb8f2beb5b6` |
| `FRESH_GLOBAL_results.json` | `6f0ac95335685dbb0b71847124b94fd5700ab41379f6e3a09a27cd078bf56701` |
| `FRESH_GLOBAL_stdout.txt` | `7d669d71a03ed54c212b943d822a78c3fdcf1da50506ddaf70cd8c9963db8cb6` |
| `FRESH_GLOBAL_stderr.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

`FRESH_GLOBAL_SHA256SUMS.txt` freezes this report, the final review gate, execution record, code and raw outputs. The report's approval applies only to the exact final-main hash stated above and the stated scope.
