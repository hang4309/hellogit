# ROUND37 direct issue audit

Date: 2026-12-04 (UTC+8). Actual starting research HEAD:
5e092666c464e0a037bc4f7171c4aeac1610178e.

The primary agent directly read the current repository issue collection,
the full bodies of #20–#26, every appendix in #22, and all seven complete
comment collections. The collection had no item newer than #26; all seven
issues were open and had no comments. Exact fetched text and timestamps
are retained in issues_20_26_snapshot.json. A final prepublication refresh
is recorded separately.

Issue text was treated as material to verify. The instruction in #26 to
reply was not followed: the user prohibited issue replies and closures.
No issue, PR, or unrelated external service was changed.

## Independent checks and disposition

| Issue / items | Check against the actual branch | Disposition |
| --- | --- | --- |
| #20.1 | lakefile.lean still declares only the default Main library. Narayanan01 is not a Lake target. | Genuine open infrastructure gap; no new build claim. |
| #20.2–4 | lean.yml triggers on the three recorded branches and explicitly builds Main and checks Miller axioms. The research branch is absent. Main.lean, Narayanan01.lean, lakefile.lean and workflow bytes are protected. | Lean/Lake/CI were not run in ROUND37. No workflow success is claimed. |
| #21.1–3 | Mutable research/HANDOFF markdown is scanned for control characters, escaped backticks and literal newline artifacts. The ROUND12 formulas and closed inline expressions remain repaired. | No newly introduced formatting defect. |
| #21.2 frozen copies | The four named round-10 author/frozen snapshots are compared byte-for-byte with the actual starting commit. ROUND25 already documents their retained control characters. | Preserve historical evidence and its annotation. |
| #22.1–3,5,9,C,D | The named round files and HANDOFF have ordinary backticks; HANDOFF 15.1 and 15.2 carry immediate WITHDRAWN notices. Twelve targets per fixed row remains withdrawn. | Earlier repair retained. |
| #22.4,6–8; #24.2–3 | The original mixed-C and V inverse identities are separate. ROUND17/26 now give the mixed-C upper bound \(6(e-1)/(7e-4)+4/(7e-1)<1\), with positive difference numerator \(7e^2-15e+14\). V-R has the R-pair missing-edge bound and two actual reconnections. The fixed-carrier restoration uses ROUND26, not an absent ROUND14 lemma. | **Two residual ROUND16 status sentences repaired:** their “still unproved” language described the old checkpoint although the preceding ROUND17 continuation had resolved the good-row/post-transfer premises for that carrier. The local status now identifies ROUND17 and the superseding ROUND18 four-output proof. No arbitrary-fiber assertion is made. |
| #22 appended A | The retained C4 is included in \(\Phi=2/3+e/[2(e-1)]\), so the inverse weight is \(3/[2(7e-4)]\le1/(2e)\). | Corrected normalization retained. |
| #22 appended B | ROUND19 states a full actual external-load bound at most \(1/4\); its old \(7d_B+5\) count is only an S/C/P sub-bound. Distinct-within-row outputs and shared-column counts are distinguished. | No new repair needed. |
| #22 appended E | ROUND22 separates the isolated-layer statement for arbitrary F from its combination with the existing table, which requires component-extension exclusion; overlapping source identities have priority/deduplication. | Scope retained. |
| #23 | ROUND23 and HANDOFF use \(L_i+1\ge4\), because an old triangle produces C4. The zero-domino-only target has no long even cycle, preserving the spectrum exclusion. | No new repair needed. |
| #24.1,4 | ROUND24 and HANDOFF use an actual three-edge arc, including C4 and C6. The shortest-cycle-distance substitution is not used for E-safety. Mutable files have no literal backslash-n bullet artifacts. | Earlier repair retained. |
| #25.1 | For \(m\ge3,k\ge5\), \(6k(2m-3)-(2m-1)>0\); thus the K-only threshold is stricter than the ROUND25 threshold. | The text correctly says it is subsumed, not extra source coverage. |
| #25.2–3 | The W comparison requires \(\sum A_i^{-1}<(2m-1)/[3(2m-3)]\). For the formal example, \(\sum A_i^{-1}=75/139<5/9\), but no actual row in that gap is asserted. ROUND25 has the corrected W/K/loss delimiters. | No false source-domain separation. |
| #26.1–4 | The source-cover ban on triangle cycles does not ban ambient F triangles. The additional local no-matching-triangle hypothesis implies \(r_i\ge L_im\), hence \(K_k=0\). The issue's five-C5/three-domino object is an old ROUND21 row: \(D_1=52,w_1=1/12,W_1=13/3\), four other channels each contribute 5, so \(W=K=73/3\); four collision outputs have mass \(1/3\). Each target recovers a different zero-domino source. | ROUND34–35 corrections remain valid. This arithmetic does not refute the actual row-surplus condition on that particular example; ROUND35 supplies its separate zero-surplus counterexample. |
| #26.5–6 | ROUND29/30/HANDOFF distinguish successful-group allocation from the unresolved source-domain comparison. C4 examples are restored with ROUND35 qualification and full-direction audits, not merely by admissibility. | No unrestricted ambient-triangle-free inference reintroduced. |

## Additional arithmetic copy found during the issue audit

ROUND16's retrospective V-C4 paragraph still displayed the numerator
\(47e-2\) for
\[
1-\frac{6(e-1)}{7e-4}-\frac e{7e-1}.
\]
Direct expansion gives
\[
(7e-4)(7e-1)-6(e-1)(7e-1)-e(7e-4)=17e-2.
\]
ROUND27 had corrected the same expression in its other copies. ROUND37
repairs this remaining mutable copy and adds a local provenance sentence.
The positive-gap conclusion is unchanged. Explicit historical mentions of
the old wrong numerator are retained as correction history.

## Evidence boundary

The integrity script records exact protected-file comparisons, mutable
format scans, and preservation of the 16,943-byte embedded main-history
block. These are repository checks, not mathematical or Lean proofs.
No main, CRIM, Draft PR #5, issue comment/closure, reset or force-push is
part of this round.
