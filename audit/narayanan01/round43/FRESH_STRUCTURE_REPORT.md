# ROUND43 fresh structural verification

## Decision and independence

**PASS for the double-C7 auxiliary-union theorem and the frozen main integration in the scope below. No P0 or P1 finding. One P2 precision finding concerns frozen `SIGNATURES.md` §8; it does not invalidate `COMMON_FLOW.md` or the integrated theorem.**

This is a fresh reviewer/verifier report, not an author/coauthor proof. I read the original ROUND21 and ROUND25 source definitions, ROUND36 §§2–3 and its earlier theta carrier in §5, ROUND42's original-K/complete-W/slot ledger and its stated remaining theta obligation. I then checked the frozen author prose and the frozen main manuscript. I did not read, import, execute, or reuse any author or other reviewer's executable or result file. The independent implementation is `FRESH_STRUCTURE_check.py`, using only the Python standard library. The finite checks below are supporting controls; the all-parameter decision rests on the analytic audit in this report.

The supplied base identifier was `fa73944d2d500d151fa66d23f19114366a836f60`. It is recorded as the parent-provided base, not as a Git operation performed by this reviewer. I made no Git, network, issue, or protected-file operation. Every file I wrote has the prefix `FRESH_STRUCTURE_` in this audit directory. No Lean, Lake, or CI execution is claimed.

### Frozen read gates

Before reading either author note I executed:

```text
sha256sum audit/narayanan01/round43/COMMON_FLOW.md audit/narayanan01/round43/SIGNATURES.md
```

It exited 0 and printed the two expected hashes below. The initial tool call did not capture a wall-clock timestamp; none is fabricated here. Before reading the main candidate, I separately executed `sha256sum research/NARAYANAN_01_ROUND43.md`, which exited 0 and matched its supplied hash.

| Input | SHA-256 verified |
| --- | --- |
| `COMMON_FLOW.md` | `a77271092bd0c978a3970f15fe70d80f6922e31ec5bb74b1d0ad1c6ea64711b2` |
| `SIGNATURES.md` | `cb7436d7c5501c6d9b5f5db5700b656143e25cb6b25e0fc2ee2a9f02457762b3` |
| Original ROUND21 | `32d36e812c8459f394f013cad0dae6d17d09833884f46c6b4e6d1185b226d25c` |
| Original ROUND25 | `fe4d83b02653843b5836b34bbf829b78f066acd35deefc0bab1f28e274cf703d` |
| ROUND36 | `fee706fcdc15583e79548846d4e54c6d4222935cace7e763a93a5e86b698196a` |
| ROUND42 | `b33a84ff63b0e24e5435886edbce99b60e31be06403e00bd2957a504eb819473` |
| Frozen main ROUND43 | `63806bbe6360e949afab8773eed42c1dfa5e3e40a81d93d83996af8bc47ee7a2` |

The executed checker hashes its six prose inputs before any graph checks and aborts on a mismatch. Main integration was reviewed after its separate first-read gate. `FRESH_STRUCTURE_review_gate.json` records both initial commands and the final input recheck; `FRESH_STRUCTURE_INTEGRATION.json` records the integration decision.

## 1. Exact source domain and support selector

The graph classification is sufficient for **all** original R25 rows on this carrier. A core ordinary vertex is adjacent to every other core vertex, and therefore cannot lie on an induced cycle of length at least four. A bridge cannot occur in any cycle. Inside the theta, a simple cycle uses exactly two of the three internally disjoint endpoint paths, whose lengths are 4, 3, 3. Its only three cycles are the two induced C7s and the induced C6. Consequently the only induced odd supports of length at least five are the two C7s and the four satellites.

An R25 cover needs an odd number of at least five pairwise disjoint such supports. Since the C7s overlap, it uses exactly one C7 and all four satellites. Placing all theta vertices before all satellite vertices makes that C7 lexicographically first in the actual odd family. This does not require the ambient graph to be triangle-free. The complement of the chosen C7 in the core is a clique on q+2 vertices, so every admissible residual even cover and every tour/direction is within the argument. For every even q at least 2, a Hamilton cycle of that clique proves nonvacuity; the proof does not restrict the domain to that Hamilton cover.

The target's singleton together with all six matching endpoints reconstructs its selected seven-vertex support. The retained actual directed cycles reconstruct the remaining group data. Thus different groups really have disjoint actual pools. This fact is used only to avoid duplicating new demand; it does not give private old rows or private outside capacities.

## 2. Signatures and exact four/eight pool outputs

For one selected support, two different proposed roots cannot both occur: each lies among the other's matching endpoints. For different supports and different roots, root exclusion first forces the roots into the two branch-only parts. The union of the endpoint sets then has seven vertices. A compatible union of matching edges has an even number of endpoints, a contradiction.

For two actual signatures the root is therefore the same common-path vertex. Their endpoint union is all of T minus that root. The two branch pairs must remain internally paired; a branch-to-common-path pair would conflict with the second signature's matching at its common endpoint. The four remaining common-path vertices admit the required path matching exactly when the deleted root is 0, 2, or 4. The three displayed four-pair matchings are consequently exhaustive. This argument incorporates the condition that the root is outside the matching; pure matching containment is not sufficient.

Every valid signature produces four actual pool columns. Its root's old cyclic neighbors and the original conflict pair all lie in the residual clique, so both cross patterns are legal. For either pattern the two directed output cycles are different; the two patterns also have different undirected edge sets, including in the triangle-to-C4 boundary. Different signatures produce different target matchings. Hence the counts are exactly four or eight, rather than only upper bounds.

An actual edge can be a pool edge only if the remaining target matching equals one of the D matchings and its target root is the corresponding old root. Thus these signatures also exhaust all pool outputs of the row across all groups. The reverse old direction is a different row, but two signatures on one fixed old direction are not two budgets.

For a double row, all other theta vertices are in the matching. Its old cycle consists of the root plus ordinary vertices, and retained even cycles are ordinary. If d is its theta degree, the root has 8-d missing matching adjacencies. Among the L old roots, L-2 have two ordinary cyclic neighbors and give 16 operations each; the two neighboring roots give 2d each. This proves D=16(L-2)+4d, and the complete equality K=W follows. This is valid for L=3 as well as longer cycles, subject separately to original K qualification.

## 3. Exhaustiveness and legality of the repair recipes

Relative to a signature, the old core odd cycle contains the selected root and at most the two alternative-branch vertices. A selected root can be adjacent to at most one of those two. Therefore its actual cyclic neighborhood is either all ordinary or contains precisely that one alternative neighbor. In the latter case, the alternative neighbor's other cyclic neighbor is ordinary or its branch partner. These are exactly A, B, and C. Double rows fall in A automatically.

In A-single, an induced C7 gives two distinct type-1 matching pairs at the selected root and exactly one type-0 pair. Its ordinary cyclic neighbors make both patterns legal. Borrowing that pair cannot return to the original pool; if it reached the other pool, the row would have a second actual signature. For A-double the two common-path pairs give eight legal exits. Both branch pairs remain in the matching, excluding both pool supports. Every chosen pair supplies at least one nonneighbor of the root. At root 2 neither common pair is type 0; this is why using an arbitrary type-0 rule for double rows would be wrong.

In B, releasing the alternative vertex leaves the selected root and an ordinary vertex as its old neighbors. Each of the two indicated D pairs contains exactly one neighbor of the selected root, so precisely one pattern per pair is legal, giving four directed exits. The retained original conflict pair contains an ordinary vertex because it avoids both the entire selected support and the released alternative vertex. An outside matching endpoint is therefore ordinary, excluding both all-theta pool supports. Both borrowed D endpoints are nonneighbors of the new root. The argument remains correct for an old triangle and its actual C4 output.

In C, both alternative-branch vertices are on the old cycle, so the conflict pair is entirely ordinary. The leaf's two old neighbors see both conflict endpoints, giving four outputs. The remaining matching is the original D. With the new leaf root it reconstructs neither C7, so the outputs are outside both pools. The new cycle retains exactly the selected root and the adjacent alternative vertex, including their actual edge. The leaf misses the former and sees the latter, yielding a zero. The other even cycles contain only ordinary vertices. The missing edge from the leaf to the selected root excludes an old triangle.

All selections are properties of the actual row and are invariant under reversal. Reversal does not duplicate the chosen pairs within a row, while both old directions and both new directions remain actual objects.

## 4. All marked inverse blocks at one actual column

The crucial distinction is between an actual I ancestor and an ancestor whose edge is selected for an increment. Fix the entire actual target, including every directed retained cycle. For one actual even cycle R, an adjacent block fixes the old matching and the consumed old support; at most two old orientations remain. No support label supplies extra actual directions.

For A, the old selected root equals the target root. For each possible support, D minus the current matching must be one particular missing pair. It cannot be empty because designated outputs lie outside every pool. This gives at most one block per support, and at most four directions for a common root or two for a branch root. A fixed pair can occur in at most one actual even cycle.

For B, a branch target root determines both the other selected support and the unique old endpoint adjacent to it. Again the missing D pair fixes one block, giving at most two old directions over all groups and channels.

For C, the branch target root fixes its partner, the opposite endpoint, and the old selected support. To restore the specified consecutive chain, the inverse must replace the pair immediately next to the partner on its side away from the endpoint. Borrowing on the other side would delete the endpoint. A block elsewhere does not make the restored root adjacent to the partner. Hence there is exactly one possible block, if it is ordinary and usable; this gives at most two directions. Other formally usable or qualified OO blocks must remain in the baseline. They simply do not receive a C increment at this target.

Adding these bounds at the same target yields 4 for a common root and 6 for a branch root, per actual R. These are conservative global bounds; they do not require recipe classes to be disjoint or claim that 6 is attained. Coincident source identities are counted once. This step does not assume that only the marked ancestors exist.

Each incremented R has a zero in its root word. A zero at position j makes starts j+1 and j-2 unusable. Their difference is 3, which is nonzero modulo every even length at least 4. Therefore that very channel has at least two missing blocks, or four missing direction slots. This is the actual three-edge-arc test and includes C4.

## 5. Complete baseline, original qualification, and conservation

For every pool-incident old row, the other odd channels are exactly the four satellites. Their matching endpoints are all in the core. At most one matching/satellite F edge exists, so their missing counts are at least 39 and every original positive K term is zero. Separately, an I connection needs two cross edges at distinct old cyclic neighbors, so a single bridge cannot supply an actual satellite operation. Thus their actual degrees are zero as well. This justifies simplifying both K and W, rather than improperly inferring zero degree from zero K.

The baseline normalizes every original-qualified R21 row by its complete actual W. General rows may have W strictly larger than K. All root/pair/pattern/direction choices of the consumed core cycle belong to W, and rows without pool edges remain in the normalized table. The source/target spectrum makes every possible R21 ancestor of a repair column an m=4, k=5 row with the four retained satellites; no other baseline source is omitted from its actual inverse slot inventory.

At a fixed target, the sum of the raw budgets 2|R|w_R over all actual even circles is exactly one. Partitioning those slots into structurally absent, original-ineligible, and qualified normalized slots gives the exact identity 1-H=S0+SK+SW. All three terms are nonnegative. The four missing direction slots in each incremented R consequently supply the claimed lower bound on 1-H, with no deletion of unchanged ancestors and no second use of W-1.

The overload withdrawal is legal: with H at most one, lambda=(H+h-1)_+/H is between 0 and h. A single-signature row has four old pool edges, a double row eight. The old Q and resulting even-length multiset are the same on all designated pool and repair edges, so their raw beta agrees. Combining **all** losses once per actual row and dividing by four or eight gives at most h beta/W on each marked edge. The shared per-R bound is then at most 6h w_R, smaller than 4w_R because h=2/7.

Every old row restores exactly its one combined loss; each new actual direction has seven edges of mass 1/7. Pools finish at H-delta+h at most one. Outside columns keep the whole old baseline and add at most their shared reserve. This provides an actual feasible table, not merely a reformulation of the ROUND36 cut criterion. It automatically respects legal ceiling u=1 because every final nonnegative row sums to one.

These arguments cover every even q at least 2 and arbitrary actual residual even covers. They do not depend on the numerical test order, a particular Hamilton cover, a supply of private donors, or an unproved absence of baseline traffic.

## 6. Independent executed controls

The fixed graph has q=14, n=43, ordinary vertices 9 through 22, and four bridged C5 satellites on vertices 23 through 42. No graph-size sweep was performed. The seed generation exhausts positions and assignments of the at most two alternative theta vertices for named old lengths 3, 5, 7, and 11, with representative ordinary orderings and explicit one-, two-, and three-circle retained shapes. It does not enumerate every tour or claim a finite proof of the infinite theorem.

Actual I outputs are constructed by removing the chosen old root, inserting the ordered borrowed pair, checking every cycle edge in F, and canonicalizing rotation while retaining reversal. Actual source and column identities are sets/tuples of their real data, not support labels. Every inverse slot of every selected control column is reconstructed. Each inverse receives its complete original K and W before inclusion in H, and the selected recipe is separately tested against the actual target.

| Executed scope | Result |
| --- | ---: |
| Distinct directed seed rows | 5,968 |
| A-single / A-double / B / C seeds | 5,392 / 48 / 448 / 80 |
| Original-qualified seeds in those classes | 5,144 / 42 / 304 / 32 |
| Complete double-row K=W checks | 48 |
| Repair columns with complete inverse inventories | 455 |
| Structurally marked actual edges checked | 936 |
| Original-qualified marked actual edges checked | 768 |
| Complete cached row profiles | 12,554 |
| Complete cached target ledgers, including withdrawal pools | 2,075 |
| Control columns with actual positive restoration | 9 |
| Largest observed marked count per R, common / branch root | 4 / 2 |

The observed branch count 2 is a finite observation, not a replacement for the proved upper bound 6. All seed rows passed exact four/eight pool-output checks; all selected exits were legal, distinct, and outside both pools. Minimum absent-block counts were 3 for A-single, 2 for A-double, 3 for B, and 2 for C. C4 used the same actual arc criterion as longer cycles.

### A positive C4 control with all current channels retained

One target has root 0, matching `{(1,2),(5,6),(9,10)}`, and actual even cycles
`(3,4,11,12)`, `(7,8,13,14)`, `(15,16,17,18)`, `(19,20,21,22)`.
Its complete channel baselines are respectively `1/16`, `1/18`, `1/5`, and `1/5`. Thus

```text
H = 373/720, S0 = 5/16, SK = 1/16, SW = 77/720.
```

The two marked old directions have K=W=1. Each has four actual pool withdrawals with lambda=1/21, one combined loss 1/168, and per-exit restoration 1/672. Their shared increment is 1/336. All four old channel baselines remain in H; no empty-channel assumption is used.

### Distinct support origins at a shared target

A root-2 target with matching `{(0,1),(3,4),(9,10)}` and cycles
`(5,6,11,12)`, `(7,8,13,14)`, `(15,16,17,18)`, `(19,20,21,22)` receives four distinct marked actual rows, two from each support. Its exact ledger is

```text
H = 21/40, S0 = 3/8, SK = 0, SW = 1/10, Delta = 1/168.
```

Here the marked blocks occupy two different actual channels. The implementation counts both channels in the same column and both support families in the same ledger.

### Chain inverse inventory and the precision finding

The named longer chain has old cycle `(0,8,7,11,12,13,14)`, matching
`{(1,2),(3,4),(5,6),(9,10)}`, and retained C8 `(15,16,17,18,19,20,21,22)`.
Its complete values are K=13/8 and W=29/16. The repair target has root 7,
matching `{(1,2),(3,4),(5,6)}`, created cycle `(0,8,9,10,11,12,13,14)`, and the retained C8.

There are 28 structurally usable original-qualified directions in the whole column, including 10 qualified pool-ancestor directions. Exactly two directions are selected by C, through the single block `(9,10)`. Its ledger is

```text
H = 34779235/94617952, S0 = 1/8, SK = 0,
SW = 48011473/94617952, Delta = 0.
```

The zero Delta is recorded honestly; this control establishes the distinction between current ancestors and selected edges, not positive competition. The separate positive controls above use actual nonzero withdrawals.

### Exact commands, versions, and failure disclosure

The command for the final run was:

```text
python3 audit/narayanan01/round43/FRESH_STRUCTURE_check.py
```

It ran from `/workspace/scratch/e98c3f1b2b18/open-math-research`, starting at `2026-12-04T00:56:36.200735+00:00` and finishing at `2026-12-04T00:56:46.361122+00:00`. It exited **0**, with empty stderr. The exact executed code SHA-256 is `ec046bcc19b1016a3dfa3cbdb9393633239d2909a9c77358805a45e1845781ec`; stdout SHA-256 is `d54e836d6bb214544325614c8ddb437b2688549914d10ca5f765f676b9b4e743`; results SHA-256 is `b1188e29ca17abd6e8a2c2ac1b3dfc0d7e3f2f4be87fa126036eacd0b7117203`. The empty stderr SHA-256 is `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The first execution, preserved as `FRESH_STRUCTURE_attempt1_*`, exited **1** at my additional assertion that at least one selected representative column had positive restoration. Its structural assertions had completed, but representative selection omitted the conflict-pair theta content, allowing an ineligible representative to stand in for an eligible one. I added that content and the old theta count to the representative key on the **same graph**, leaving the operation, qualification, baseline, and recipe calculations unchanged. The next execution is the final run above. The initial code, execution metadata, empty stdout, and failure traceback are retained; this is not an unreported failed author-proof check.

## 7. P0/P1/P2 findings

**P0: none. P1: none.** No theorem-blocking counterexample or gap was found in the frozen common-flow proof or the structural integration.

**P2 — `SIGNATURES.md` §8 uses “marked” too broadly for a legal cross-support inverse.** For its root-7 chain target with matching D_B(0), the actual block `(0,8)` gives a qualified source with U_C signature at 7. Its edge to that target is legal. However, `(0,8)` is type 1 because 7 is adjacent to 8. The prescribed A-single rule borrows its unique type-0 pair `(1,2)`, so this edge is not among its designated increments. Consequently the phrase “four potential marked directions from these two recipes” must not be read as four directions actually selected by the common construction. The same distinction is witnessed explicitly by the independent longer-chain control above, with `actual_legal_edge=true` and `selected_edge=false`.

The root supplied `SIGNATURES_ERRATUM.md`; I hash-checked and read it after completing my independent finding. Its SHA-256 is `435aeba0cbad3bbe67a3a889c32a571d1bae69db3cdb52ba6b573d4917d9df24`. It correctly states that those extra two directions remain formal/current baseline ancestors while the A-single rule selects another pair. This resolves the P2 wording issue by an adjacent annotation. The frozen author file was not edited. COMMON_FLOW uses a safe upper bound that does not rely on the alleged overlap, so its proof remains valid.

## 8. Frozen main integration review

The main candidate at hash `63806bbe6360e949afab8773eed42c1dfa5e3e40a81d93d83996af8bc47ee7a2` preserves the proved domain and the complete normalization/slot accounting. Sections 1–6 correctly integrate the exact matching intersections, the eight-edge exception, exhaustive recipes, selected-block bound, and one-loss-per-row flow. Its statement that eight or more even channels imply zero qualified pool load follows because each contributes strictly more than 1/2 to Phi, so Phi>4 and original K<1.

Section 7 describes the extra block `(0,8)` as a different actual inverse with its own qualification. It does **not** assert that its legal edge is selected by A, so it avoids the P2 overstatement. The displayed q=4 control can be checked directly: the old core root degrees are 4,4,4,6,8, totaling 26; r=15 gives K=5/3 and W=13/6. The other old source has r=6 and D=56, giving K=W=14/3. These are analytic checks of the formulas, not a new q=4 program execution.

I also checked the analytic scaling in §§8–9. The seven-channel normalization gives w=1/(14N). The six ordinary-channel contributions imply H>3/4 and lambda>1/21. For the alternate-branch channel the bounds 16,11,6 follow by counting its zero, one, or two borrowed branch vertices, so the original gate holds for N>=40. The dual example restores one combined eight-edge loss. In the distinct-source example, the two separated branch pairs produce four distinct actual sources; their missing count is 14 in all created-channel block cases. The spacing removes the double-missing correction for the four marked sources and separates the eight invalid blocks. The displayed analytic bounds are consistent with the common construction. I did not independently execute or import the separate N40 witness code/results, so their large recorded fractions are outside this reviewer's execution claim.

Section 11's third-branch configuration is a valid qualified **open-obligation** example. Its old cycle has L vertices: one endpoint, four branch vertices, and L-5 ordinary vertices. With L-3 ordinary vertices in total, the other two form the conflict pair. The six D endpoints plus the five old theta vertices cover the entire three-branch theta. The missing counts are 4 from a0, 6 from each of c2,d2, and 5 from each of c1,d1, totaling 26. The satellites have zero K and degree as before. With E empty,

```text
K = (4-26/L) / ((L+1)/(2L)) = (8L-52)/(L+1).
```

At L=9 this is 2, and it increases with L, so qualification is genuine for every stated odd L>=9. Borrowing the ordinary pair at a0 is legal because both nonordinary neighbors see both ordinary endpoints. The two nonordinary cyclic neighbors invalidate the double-theta exhaustiveness argument as written; this does not prove that the larger graph lacks exits or a feasible table. The main correctly leaves that broader theorem open.

The main also preserves the limitations from ROUND21/25, ROUND36, and ROUND42: it does not cover original K<1 rows, k=3 shared layers, all other negative source types, arbitrary overlapping-support graphs, or the main permanent/Hamilton inequality. No earlier special-cover theta certificate is substituted for the new all-cover proof.

**Integration decision: PASS in this review scope, with the frozen companion-note P2 distinction recorded above.** No additional numerical sweep or optional testing was performed after the successful independent run and this analytic integration review.
