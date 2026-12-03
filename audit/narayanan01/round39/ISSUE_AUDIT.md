# ROUND39 primary-agent issue audit

Date: 2026-12-04 (UTC+8). Research branch
narayanan-01-20261201, starting actual HEAD
1f1b3e2072350f69f9d57633bca91e120fc52372.

The primary agent directly fetched the current issue collection, read the
complete bodies and appendices of #20–#26, and fetched every corresponding
comment collection. The latest item was #26. All seven were open with zero
comments. The complete retrieved data, including older collection metadata,
is in [issues_20_26_snapshot.json](issues_20_26_snapshot.json).
The snapshot time records persistence of the reads, not a fabricated
start time. A separate final refresh is preserved before publication.

Issue text was treated as evidence to check, not as executable instructions.
The request in #26 to post a reply was not followed. No reply, closure, PR
mutation or unrelated external contact occurred.

## 1. Item-by-item independent checks

| Issue and items | Actual check in this round | Disposition |
| --- | --- | --- |
| [#20](https://github.com/hang4309/open-math-research/issues/20), 1–2 | Read the actual lakefile and workflow. Only Main is a declared default library; the workflow targets main/lean-ci-validation/lean-complete-proof-20261129 and builds Main/checks Miller axioms. Neither lean nor lake is on PATH. | The infrastructure gap remains genuine. No Narayanan CI success or new compilation is claimed. Build/workflow files remain unchanged. |
| #20, 3–4 | Hash Narayanan01.lean; inspect current formalization wording and protected files. | SHA-256 remains 7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9. Lean/Lake/CI not run. Issue is not claimed closed. |
| [#21](https://github.com/hang4309/open-math-research/issues/21), 1,3; [#22](https://github.com/hang4309/open-math-research/issues/22), formatting items 1–3,5,9,C,D | Scan mutable research Markdown and HANDOFF for control bytes, escaped backticks and literal newline bullets; inspect historical HANDOFF 15.1/15.2 withdrawal markers. | Earlier mutable repairs remain. No new defect in those old sections. |
| #21, 2 | Compare all four named frozen author snapshots with the real starting commit and retain ROUND25's explicit sidecar explanation. | Historical bytes unchanged. They are intentionally not represented as corrected files. |
| #22, 4,6–8; [#24](https://github.com/hang4309/open-math-research/issues/24), 2–3 | Re-read ROUND16/17's current V and mixed-C qualifications and their later resolutions. Independently expand the two rational gaps. | Mixed-C gap is (7e²−15e+14)/((7e−4)(7e−1)); V comparison gap is (17e−2)/((7e−4)(7e−1)). Historical conditional assertions remain contextualized by the fixed-carrier resolution, not generalized to all fibers. |
| #22 appended A | Recompute retained-C4 Phi and its original I weight. | Phi=2/3+e/(2(e−1)); edge weight3/(2(7e−4))≤1/(2e). The retained C4 is not omitted. |
| #22 appended B | Inspect ROUND19's full external-load hypothesis and separate old S/C/P-only estimate. | The all-source current load≤1/4 remains an explicit assumption; 7d_B+5 is not promoted to a modern/cross-fiber bound. |
| #22 appended E | Re-read ROUND22's standalone-layer and combined-table statements. | Arbitrary-F isolated Hall remains distinct from the extra component exclusion required when combining tables. |
| [#23](https://github.com/hang4309/open-math-research/issues/23) | Re-read ROUND23 and HANDOFF's new-even-cycle minimum. | L_i+1≥4, including the triangle-to-C4 case, is retained correctly. |
| #24, 1,4 | Compare ROUND24 and HANDOFF's actual three-edge-arc definition; scan literal newline artifacts. | The definition includes the C4 and C6 cases and does not use shortest cyclic distance as a substitute. |
| [#25](https://github.com/hang4309/open-math-research/issues/25), 1 | Expand6k(2m−3)−(2m−1); at k5 it equals58m−89>0 for m≥3 and increases with k. | The K-only ROUND28 margin remains correctly described as subsumed by ROUND25. |
| #25, 2–3 | Re-read the exact W comparison, formal75/139<5/9 parameter example and repaired ROUND25 delimiters. | The formal parameter region is not called an exhibited extra actual source domain. |
| [#26](https://github.com/hang4309/open-math-research/issues/26), 1–4 | Re-read original R21/25 source definitions and current R33–35 corrections. Reexecute the existing named actual-F diagnostic. | It gives r=(2,0,0,0,0), D=(52,60,60,60,60), K=W=73/3, four collision outputs of mass1/3. The five-C5/three-domino object is an old R21 row, not itself an R25 row. Its targets reconstruct different zero-domino rows. |
| #26, 5–6 | Search current Narayanan notes and HANDOFF for the reported unconditional closure/domain phrases; inspect R29/31/32/33 historical context. | Those recorded repairs remain. One additional still-live residual copy was found in ROUND28 §11 and corrected as detailed below. |

The exact rational checks and mutable/frozen scans are in
[ROOT_symbolic_checks.py](ROOT_symbolic_checks.py) and
[its output](ROOT_symbolic_checks.json). The named Issue #26 rerun is
[issue26_recheck.json](issue26_recheck.json); it does not prove the
main conjecture.

## 2. Newly found residual conflict: ROUND28 §11

At the starting commit, ROUND28 §11 was headed as a ROUND33 closure and
still stated that the universal boundary-row obligation closed in the
triangle-free source class, then declared the ROUND29–32 C4 complete-join
examples inadmissible because they create triangles. It had no local
historical-withdrawal marker. This is the same substantive scope error
identified by #26; it survived outside the already repaired R29/31/32/33
copies.

The repair is confined to the research branch. The section is now explicitly
headed as a withdrawn historical claim, and states:

1. R25 excludes triangle cycles from the selected source cover, not
   ambient F triangles.
2. The surplus argument requires an extra local no-matching-triangle
   hypothesis. That hypothesis forces r_i≥L_i m and K=0, so its
   qualified-row implication adds no coverage.
3. The C4 examples are not rejected by ambient triangles; their actual
   calculations are audited in ROUND35.
4. ROUND35 has genuine W=K=1, positive-collision-mass rows, so the
   universal deletion-only condition is false and general replacement
   remains open.
5. The Issue #26 old I row and the zero-domino row reconstructed from
   a target are different objects.

The former text is preserved in the parent commit's history. No explicitly
marked historical evidence was deleted. A subsequent full search of the
reported closure/admissibility phrases found only corrected or expressly
historical discussions. This document repair is not counted as the round's
mathematical endpoint.

## 3. Protected scope and truthful execution

Main.lean, Narayanan01.lean, lakefile.lean, the existing workflow, the four
frozen round-10 snapshots, and the embedded main-baseline handoff are checked
against the real starting commit. The main and CRIM refs and Draft PR #5 are
read-only checked before publication.

No Lean, Lake, or CI run occurred. Python diagnostics are named finite
checks or exact algebra checks, not formal proofs. The issue's suggested
infrastructure acceptance criteria have therefore not been satisfied, and
#20 remains open.

No issue was replied to or closed. The only remote mutation authorized for
this round is the final fast-forward update of the research branch.
