# ROUND38 direct issue audit

Date: 2026-12-04 (UTC+8). Actual starting research HEAD:
`eabf2d633bbf2084b5e18d83377278a647925631`.

The primary agent directly fetched and read the repository issue collection,
the full bodies and appendices of #20–#26, and all seven comment collections.
The first read was recorded at 2026-12-03 20:43:13 UTC. The latest issue was
#26; all seven were open with zero comments. The full fetched data is in
[issues_20_26_snapshot.json](issues_20_26_snapshot.json). A final refresh is
recorded separately before publication.

Issue text was independently checked, not accepted as instructions. In
particular the request inside #26 to post a reply was not followed. No issue
reply, closure, PR change, or unrelated external contact was made.

## Item-by-item disposition

| Issue / items | Independent branch check | Current disposition |
| --- | --- | --- |
| #20.1–2 | Read the actual lakefile and workflow. Only the default Main library is declared; lean.yml lists main, lean-ci-validation and lean-complete-proof-20261129 and explicitly builds Main / checks Miller axioms. Neither lean nor lake is on the execution PATH. | The infrastructure gap is genuine and remains open. No new Lean/Lake/CI result is asserted. Existing formalization and build/workflow bytes are unchanged. |
| #20.3–4 | The current handoff and this round's report explicitly distinguish analytic/finite evidence from formal compilation. Narayanan01.lean still has SHA-256 7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9. | No misleading Narayanan CI claim; Main/CRIM/PR #5 protected. |
| #21.1,3; #22.1–3,5,9,C,D | Re-read the repaired ROUND12/HANDOFF wording; scan mutable research notes and HANDOFF for control characters, escaped backticks, and literal newline bullets. Check immediate WITHDRAWN notices under historical HANDOFF 15.1 and 15.2. | Previous repairs retained; no new mutable formatting repair required. |
| #21.2 frozen evidence | Compare the four named round-10 author/frozen files with the actual starting commit and retain ROUND25's explicit annotation. | Historical bytes intentionally unchanged; they are not described as repaired. |
| #22.4,6–8; #24.2–3 | Read ROUND16's current retrospective resolution and ROUND26's full two-type V proof. Separate the mixed-P C inverse from V-R; the former uses 6(e−1)/(7e−4)+4/(7e−1), the latter uses its R-pair missing-edge estimate. | Fixed-carrier closure is justified by ROUND26 and the later status corrections; no arbitrary-fiber closure is inferred. Historical open-status text remains historical. |
| #22 appended A | Recompute Phi=2/3+e/[2(e−1)] and inverse weight 3/[2(7e−4)]≤1/(2e). | Correct retained-C4 normalization remains in place. |
| #22 appended B | Re-read ROUND19's full external-current-load assumption ≤1/4 and its separate old S/C/P-only count. | No reuse of 7d_B+5 as a complete modern/cross-fiber bound. |
| #22 appended E | Re-read ROUND22's isolated-layer statement and the extra exclusion needed when combining tables. | Arbitrary-F isolated Hall and combined-table scope remain distinct. |
| #23 | ROUND23/HANDOFF use the actual lower length L_i+1≥4. A triangle produces C4, so “at least six” remains corrected. | No new repair needed. |
| #24.1,4 | ROUND24/HANDOFF use an actual three-edge arc in cyclic order; C4/C6 are explicit. Mutable literal newline artifacts remain absent. | The shortest-distance replacement is not used. |
| #25.1 | Independently verify 6k(2m−3)−(2m−1)>0 for m≥3,k≥5. | The K-only ROUND28 threshold is correctly called subsumed by ROUND25. |
| #25.2–3 | Re-read the exact W comparison, its formal 75/139<5/9 example, and ROUND25's repaired delimiters. | A nonempty parameter region is not promoted to an exhibited extra source domain. |
| #26.1–4 | Re-read the source-cover meaning of “no triangles” in ROUND21/25 and corrected ROUND33/34/35. Independently rerun the named existing actual-F issue diagnostic. It returns channel degrees 52,60,60,60,60, W=K=73/3, four collision outputs and mass 1/3. | The object with five C5s and three dominoes is an old ROUND21 I row; each collision target reconstructs a different m=0 ROUND25 row. The example refutes W−K≥B, not its own row-surplus test. No scope-error proof is counted as ROUND38 progress. |
| #26.5–6 | Check ROUND29/30/31/32/33 and HANDOFF's restored-example notices and unresolved successful-group/source-domain comparison. | Historical scope errors remain marked, and actual coverage is referred to the ROUND35 inverse/flow audit. No new contradictory current claim found. |

The old arithmetic was checked independently in
[ROOT_symbolic_checks.py](ROOT_symbolic_checks.py):
\[
1-\frac{6(e-1)}{7e-4}-\frac4{7e-1}
=\frac{7e^2-15e+14}{(7e-4)(7e-1)},
\]
\[
1-\frac{6(e-1)}{7e-4}-\frac e{7e-1}
=\frac{17e-2}{(7e-4)(7e-1)}.
\]
The discriminant of the first numerator is −167; the second is positive
for e≥1. This confirms the existing ROUND37 numerator correction rather
than introducing a second repair. The issue-26 recheck output is
[issue26_recheck.json](issue26_recheck.json). It is a named finite audit,
not a proof of the arbitrary graph inequality.

## Evidence and protected boundary

The round's integrity script checks the protected Lean/build/workflow
files, all four frozen snapshots, the embedded historical main handoff,
and the allowed research-branch paths. No main, CRIM, Draft PR #5, reset
or force-push is involved. **Lean, Lake, and CI were not run.**
Issue #20 is not claimed closed. This audit found no new issue-body or
comment update and required no new historical mathematical correction.
