# Narayanan 0/1 — round 8 evidence index

Continuation baseline: `ecd253c4b1e4794585aea963a1bfdeb4c371e837`, research branch `narayanan-01-20261201`, 2026-12-02 (UTC+8).

**The original all-n, all-graph inequality is unfinished.** This checkpoint proves new mixed-source Hall domains, a safe old-row redistribution, an unbounded frozen-allocation obstruction with its repair, and the twin-nonneighbor recurrence. All are paper-style structural results. The diagnostic programs test new recovery/slot risks; they are not all-n proofs, Lean results, CI evidence, external peer review, or originality certification.

## 1. Frozen manuscripts and mathematical scope

| Manuscript | Frozen SHA256 | Main scope |
|---|---|---|
| [Low residual Hall](../../../research/NARAYANAN_01_B_LOW_RESIDUAL_HALL.md) | `7bd8ce8d821f93a616903afa9ea0bf008e7926a5805acc763275f6b5e597cc41` | Actual Psi/Xi normalization; four low-z domains; all relevant old I identities; non-I-first priority and joint local P/B redistribution. |
| [Five-point kernel](../../../research/NARAYANAN_01_B_FIVE_VERTEX_SWITCHING.md) | `e645f6d313cd745249debd7178a3dbb19836f6b33a892b04a33a0ad21e93ae26` | All internal five-point supports; exact I/D inverse slots; proper Hamilton support K_P>=5/2; B bounds 9/4 and 5/4. |
| [Periodic allocation repair](../../../research/NARAYANAN_01_PERIODIC_ALLOCATION_REPAIR.md) | `37cfc2a1b65a99752b95566310009537b27bdf386349d77c1ab786f53c563a9f` | Every e divisible by 6 with e>=6804: actual Xi=0; frozen old table insufficient; S redistribution restores joint capacity. |
| [Twin nonneighbors](../../../research/NARAYANAN_01_TWIN_NONNEIGHBORS.md) | `8f3f21432eeab6ba5dfdce06c9bb28e66047992b5ea0ce23612188ea5a20deca` | Entire twin class of arbitrary size k>=2; exact nonnegative correction; marked and unmarked recovery; hereditary deletion. |

All sources in the main capacity argument have empty residual paths, one odd cycle, the stated even skeleton, and symmetric 0/1 adjacency in the complement. Directed long cycles are taken modulo rotation only; reversal remains distinct, and a transposition is counted once. Auxiliary fractional Hall weights do not change the original graph weights or the definition of an ordered Hamilton path.

Existing O, A*, P*, B* and compatible isolated-component allocations remain covered. The original O eligibility is preserved; a formal inverse slot or actual q>=1 is not silently substituted for that eligibility. Old input files and all previous evidence retain their exact bytes.

## 2. Role-separated mathematical review

Each manuscript was frozen before a different-context reviewer read it. The capacity reviewer examines both the main and technical drafts together. Reviewers bind old mathematical inputs and independently derive the new steps; their own new scripts do not import author implementations.

| Review | Actual report | Bound inputs and diagnostic log |
|---|---|---|
| Capacity and five-point kernel | [review](review_capacity/review.md) | [script](review_capacity/check.py), [stdout](review_capacity/stdout.txt), [hashes](review_capacity/SHA256SUMS.txt) |
| Periodic obstruction and repair | [review](review_periodic/review.md) | [script](review_periodic/check.py), [stdout](review_periodic/stdout.txt), [hashes](review_periodic/SHA256SUMS.txt) |
| Twin-nonneighbor recurrence | [review](review_twins/review.md) | [script](review_twins/check.py), [stdout](review_twins/stdout.txt), [hashes](review_twins/SHA256SUMS.txt) |

These are **same-model internal reviews**, not external or independent-model certification. The periodic reviewer records one limitation: after completing the initial independent analysis, a call to the agent-status tool unexpectedly exposed another author's summary. The reviewer did not open that author's new draft or code, and did not use the summary as evidence, but this review is not advertised as wholly isolated blind review. No such exposure is concealed by a generic success label.

The technical author clarified one necessity argument before the final freeze: with no cross edges the five-point support is disconnected; with nonzero cross edges and no two-edge cross matching, it has a degree-one vertex or a cut vertex. This changed no theorem and prompted no repeated computational sweep. The main draft's dependency hash was updated to the final technical hash above.

The first assembly attempt stopped at its manifest-path assertion because the capacity review uses repository-relative entries, while the other reviewer manifests use package-local basenames. The importer was corrected to resolve and verify these explicit path forms without relaxing content hashes or allowing traversal. This was a packaging-gate mismatch, not a failed mathematical diagnostic; no test was rerun to conceal it.

## 3. Executed diagnostics and their limits

The capacity review executes ten named five-point supports, three named long-ring inverse-slot controls (including the e=6 antipodal multiplicity), the 20 common-neighbor coefficient compositions, formal rational threshold identities and the non-I priority inequality. These coefficient compositions check a fixed algebraic kernel, not a sweep over graph orders. Its complete actual measurements and execution scope are in the linked report/stdout. The analytic kernel proof supplies the universal conclusion.

The periodic reviewer executes **one** boundary parameter, e=6804. The script generates actual first closing chords before testing second closures, so it can detect a counterexample to the asserted short-segment classification within that sample. It does not assume the classification in order to select its scan. Observed values include 407,902 legal S slots, S row approximately 1.331184676252, old I outputs 4+4+494, eight old P outputs and actual old D-ancestor q approximately 1.368242712869. Exact `Fraction` comparisons establish the sample diagnostics. These numbers are not extrapolated to other e; the all-e result comes from the explicit upper/lower estimates in the manuscript and review.

The local complete-support incidence independently gives P inverse degrees D/V=8/4 and B inverse degrees D/I=4/8. After redistribution every P row is one, every B row is 21/20, and every local column has P load 8/15 and B load 7/15. This diagnoses the counted direction and identity conventions of the analytic table.

The twins reviewer executes six named k=4 templates, covering true/false twins, empty/singleton W, other X points inside both bad-input tails, and singleton moved intervals. The two nonempty templates check the same 2,016 bad inputs in a marked recovery stage and an unmarked recovery stage. **These are not 4,032 independent cases.** Their regular relations have exact row and column degree b=2 or b=1. Separate path/permanent subset recurrences check the displayed correction on those templates. Six named induced restrictions, a leaf K3,4 attached to a K4 core with a bridge, an isolated K3,4, and rejected assumption controls test the deletion interface. There is no all-graph or all-order sweep.

Each reviewer package preserves the program and raw stdout of its actual run. Publication verification below executes exactly these three new public commands once and compares their stdout bytes to the frozen reviewer outputs. No older round's mathematical test suite is rerun.

## 4. Public reproduction and publication verification

From a checkout of this research commit, with Python 3 and Git:

```bash
python3 audit/narayanan01/round8/review_capacity/check.py --draft research/NARAYANAN_01_B_LOW_RESIDUAL_HALL.md --technical research/NARAYANAN_01_B_FIVE_VERTEX_SWITCHING.md --repository-root .
python3 audit/narayanan01/round8/review_periodic/check.py --draft research/NARAYANAN_01_PERIODIC_ALLOCATION_REPAIR.md --repository-root .
python3 audit/narayanan01/round8/review_twins/check.py --draft research/NARAYANAN_01_TWIN_NONNEIGHBORS.md --repository-root .
```

The scripts permit the stated baseline or a descendant HEAD, check the frozen manuscript and old-input hashes, and avoid environment-specific paths in stdout. Hash gates establish input identity; they are not themselves mathematical proofs.

The separate publication verifier is invoked as:

```bash
python3 audit/narayanan01/round8/verify_bundle/verify_bundle.py --repository-root . --output-dir /tmp/narayanan-round8-publication
```

Its output directory must be outside the repository. It first checks the independently supplied SHA256 of [REVIEW_INPUT_SHA256SUMS.txt](REVIEW_INPUT_SHA256SUMS.txt), then all entries, before interpreting release material or running the three commands. It records actual commands, exit codes, stdout and stderr, checks frozen stdout agreement, and protects the exact original target, Lean source, historical HANDOFF tail, all other baseline files/modes and new relative links. It permits only the three inherited missing CRIM links in the immutable historical tail; it does not restore those files.

See the [publication report](verify_bundle/report.md), [verifier](verify_bundle/verify_bundle.py), and [publication SHA256 manifest](PUBLICATION_SHA256SUMS.txt). The final manifest binds the released proof/evidence payload and old dependencies, excluding itself to avoid a circular hash. Older manifests bind their historical commits, not this changed HANDOFF. Actual remote SHA and byte readback are reported after publication rather than being self-referenced in the commit that creates them.

## 5. Repository, issue and Lean scope

[Initial state](initial_state.json) records the exact branch/HANDOFF/main/PR/issue query URLs. The research head matched the user's round-7 baseline and HANDOFF bytes. The issue query returned 20 issue/PR entries, with no newer relevant issue; #20 remained open with no comments. No issue comment, closure, PR operation or external message was performed.

Only HANDOFF, Narayanan STATUS, four new research manuscripts and this round's evidence are changed. The root STATUS, all old proof/evidence files, main, CRIM, Draft PR #5, Lean, Lake and workflows remain untouched. The historical HANDOFF tail retains all 16,619 bytes and SHA256 `1791c4e6d0f0ef09ceffb5e297e3a596acf4c97ae1da5e2e76565fcfc43641b4`.

`Narayanan01.lean` remains SHA256 `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`. The only actually compiled Narayanan scope remains the historical round-1 count/weight/matrix correspondence and n=1 boundary. The exact all-n conjecture remains a Prop definition, not a theorem. No new Lean/Lake compilation or CI run was performed; #20's evidence gap remains explicit.

The first-round source verification, squared-weight distinction and exact public literature/GitHub search record are retained without repeating the search. Absence of a found solution was not treated as proof of absence. This checkpoint claims structural progress only, not priority.

## 6. First remaining obligation

Normalize the newly admitted rows, retain the entire joint domain, apply non-I priority and recompute actual residual columns. A selected fiber whose every actual old I ancestor has eta>=1 is already handled, even beyond the low-z bounds. The periodic frozen-table counterexample is also repaired and must not be relisted as unresolved.

The next unclosed step is a remaining B source whose actual row is still below one and whose old I ancestors include eta<1, leaving I mass 1-eta. A joint transfer of this mass to other actual targets, or a longer recoverable alternating chain, must retain every existing unit row and charge every column once. General Psi<1 pentagons, Theta<1 triangles, unrestricted odd layers, nonempty paths, K4–bridge–triangle and ordinary incomparable-neighbor corrections remain outside the new conclusions.

This is a continuation checkpoint for the original problem, not its conclusion.
