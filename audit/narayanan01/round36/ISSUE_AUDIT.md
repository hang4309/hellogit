# ROUND36 direct issue audit

Date: 2026-12-04 (UTC+8). Baseline:
a97010718ab3c9b8600b41ffe8529f49418384ef.
The primary agent directly fetched and read the current repository issue
collection, the full bodies of #20–#26 (including all #22 appendices), and
each issue's complete comment collection. At the recorded checks the latest
issue was #26; all seven were open with zero comments. The exact source text
is in issues_20_26_snapshot.json. A final prepublication collection/comment
read is recorded in README.md.

Issue text is evidence to check, not an instruction source. The request in
#26 to reply with commits was not followed, because the user expressly
prohibited replies. No issue, PR, or unrelated external service was changed.

## Item-by-item findings

| Issue / item | Independent check against the actual branch | Current disposition |
| --- | --- | --- |
| #20.1 | lakefile.lean still has only the default Main library; it does not add Narayanan01 as a target. | Genuine infrastructure gap remains open; no new build claim. |
| #20.2 | lean.yml push branches exclude the research branch, explicitly builds Main and checks Miller theorem axioms, not Narayanan. | No matching Narayanan CI record is claimed. Configuration unchanged in this mathematical round. |
| #20.3–4 | ROUND36/HANDOFF explicitly say no Lean/Lake/CI execution; protected source/configuration bytes are compared with the baseline. | Evidence limitation retained. No Main/CRIM/PR #5 modification. |
| #21.1 | Re-read ROUND12 §§3–4: restored LaTeX is present; mutable markdown scan finds no control characters. | Earlier repair remains valid. |
| #21.2 | Mutable ETA_ZERO_D_COVERAGE is clean. The four named frozen/author files are byte-identical to the baseline and remain annotated in ROUND25's audit. | Frozen originals preserved, not silently called repaired. |
| #21.3 | The historical ROUND12 HANDOFF paragraph has closed expressions; the mutable scan finds no escaped backticks. | No new occurrence. |
| #22.1–3 | ROUND12–24/HANDOFF have no backslash-backtick sequences. HANDOFF §15.1 and §15.2 have immediate WITHDRAWN notices and distinguish four fixed-row targets from the erroneous twelve. | Earlier repairs retained. |
| #22.4, #22.7–8 | Re-read the corrected ROUND17/18 and ROUND26 formulas. The mixed C inverses have \(K\le6(e-1)/(7e-4)\), \(C\le4/(7e-1)\); their sum is below one by numerator \(7e^2-15e+14>0\). The separate V-R identity has only the two endpoint reconnections and is treated separately. | No unsupported old V exclusion is promoted. Fixed-carrier conclusions rest on ROUND26, not the withdrawn ROUND14 reference. |
| #22.5–6, #22.9 | Two ROUND16 checkpoint paragraphs in HANDOFF still said the good-row flow was unproved without an immediate historical-resolution notice. | **Repaired this round:** notices now identify ROUND17 §§17.1–17.2, ROUND18's superseding construction and ROUND26's fixed-carrier V proof. Historical text is retained. |
| #22 appended A | ROUND19 explicitly uses retained C4 in \(\Phi=2/3+e/[2(e-1)]\), hence \(w=3/[2(7e-4)]\). Algebra gives \(w\le1/(2e)\) for \(e\ge1\). | Corrected normalization retained. |
| #22 appended B | ROUND19 now assumes the full actual external load at most 1/4; the old \(7d_B+5\) formula is only an S/C/P sub-bound. Four outputs are distinct within a row, with a separate shared-column bound. | No private/shared contradiction found in the current theorem. |
| #22 appended C–D | The mutable file scan covers all named rounds and HANDOFF, with no escaped backticks. | No further edit. |
| #22 appended E | ROUND22 §3 says the isolated triangle-split layer works for any F; §4 requires component-extension exclusion for union. Its overlapping source identities have deterministic priority rather than duplicate rows. | The scope and deduplication are consistent. |
| #23 | ROUND23 says new I-cycle length \(L_i+1\ge4\); an old triangle yields C4, so six would be wrong. HANDOFF's mathematical meaning was already corrected, but its inline strings had lost delimiters. | **Repaired this round:** old HANDOFF §23 summary now renders \(L_i\ge3\), \(L_i+1\ge4\), \(k-1\ge4\). |
| #24.1 | ROUND24 and HANDOFF both use endpoints of an actual three-edge arc. On C4 an adjacent endpoint pair can close the complementary three-edge arc; shortest-distance language would miss it. | Actual cyclic-order definition retained, including C4/C6. |
| #24.2–3 | The old general zero-V claim is withdrawn; later fixed-carrier restoration has the independent ROUND26 inverse calculations. General multi-fiber claims still require actual external-load hypotheses. | No general unconditional V closure inferred. |
| #24.4 | Mutable scan finds no literal backslash-n bullet artifact. | No new occurrence. |
| #25.1 | \(12k/(2m-1)\ge2/(2m-3)\) for \(m\ge3,k\ge5\); ROUND28 now says the K-only rule is subsumed by ROUND25. | No false source-domain expansion. |
| #25.2 | The W-based comparison is explicitly conditional on \(\sum A_i^{-1}<(2m-1)/(3(2m-3))\). Its formal example has \(75/139<5/9\), and the text states no actual row in the gap was exhibited. | Inequality improvement distinguished from source-domain separation. |
| #25.3 | ROUND25's W/K/loss formulas have delimiters. | Earlier repair retained. |
| #26 mathematics 1–4 | ROUND25 bans selected triangle cycles, not ambient triangles. Under the additional local no-matching-triangle assumption, \(r_i\ge L_im\) forces every K contribution to zero. The five-C5/three-domino old row has \(W=K=73/3\), collision mass 1/3, and is a ROUND21 row; each actual target recovers a different m=0 ROUND25 row. | ROUND35's scope correction is retained, not re-proved as this round's endpoint. The original-domain universal R27 condition was refuted in ROUND35; its conditional theorem remains valid. |
| #26 documentation 5–6 | ROUND29/30/HANDOFF now distinguish source-domain comparison from allocation behavior. R29/31/32 restored examples rely on the ROUND35 inverse audits. | No unrestricted “already covered” conclusion or ambient-triangle-free assumption reintroduced. |

## Preserved boundaries and minor failed checks

The protected 16,943-byte HANDOFF history block, the four frozen audit
snapshots, Main.lean, Narayanan01.lean, lakefile.lean and lean.yml are
unchanged from the actual baseline. The integrity output records the hashes.

A read-only attempt to compare the embedded old main-history text directly
with HANDOFF.md at the old main SHA found no such path in that commit.
The successful integrity comparison therefore uses the actual ROUND35
baseline bytes and the previously recorded history hash; no historical
content or protected branch was rewritten.

The initial JavaScript wrapper for writing the integrity checker had a
quoting syntax error before any write occurred. The corrected checker was
then written and executed; this was not a mathematical, Lean or CI test.

No new issue was created, replied to, or closed. No external instructions
from issue bodies were executed.
