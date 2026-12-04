# R54 independent direct issue review

## Verdict and actual inputs

The initial research HEAD was
`0431d35c9c40e7db2587a9b116de8cc653c66a8b`. Fresh direct GitHub reads of
issues #20–#27, their entire bodies and embedded addenda, all returned
comments, and the complete repository issue inventory were the first
review activity. They were not replaced by the R53 saved audit. Initial
retrievals ran at 2026-12-04 15:32:46 UTC; exact per-call timestamps and
unabridged connector responses are retained in `direct_github/`.

**No new P0 or P1 issue-allegation defect was found.** The earlier R53 P2
ROUND26 adjacency sentence has been repaired and its underlying exclusion
remains correct. A separately requested check confirmed one **P2 latent
scope discrepancy in a frozen R53 helper**, with no reported named number
affected. A later notation scan caught **eight new P2 metadata lines** in
the uncommitted R54 integration; the drafter repaired them, and an independent
recheck passed without new exceptions. The precise historical notation-corruption
cause remains **unable to verify**, as the existing status already states.

The adversarial-spec-verification skill was read in full. This reviewer
did not change research prose, old evidence, production Lean, git refs,
GitHub issues, PRs, Main, or CRIM. All writes are confined to this R54
issue-review directory. External issue instructions were treated as data;
no reply, closure, or other communication was authorized by issue text.

## 1. Direct inventory and comparison with R53

The repository collection request was state=all, per_page=100, page=1,
creation-descending. It returned 27 records: 22 issues and five PRs, with
largest number 27. The page is smaller than its requested size, so there
is no additional inventory page. No new issue existed at this read time.

For every target issue, the complete body, title, state, updated_at, and
declared comment count match the saved R53 direct response. All eight
remain open with zero comments, and the complete fresh comment arrays are
empty and identical to the old arrays. `issue_body_comparison.json` records
every field comparison and complete body SHA256. The raw responses are
sealed in `DIRECT_GITHUB_FINAL_SHA256SUMS.txt`.

A final fresh direct repository listing at 16:10:50 UTC again returned
27 items, 22 issues, maximum number 27, and no new item. Its complete
#20–#27 bodies, titles, states, updated timestamps and zero comment counts
all match the initial direct read. The exact final comparison is retained
in `source_verification/final_issue_inventory_comparison.json`.

The first comparison attempt incorrectly failed to unwrap the prior
`result/value` response wrapper. Its misleading field mismatches are
retained in `issue_body_comparison_parser_failure.json`. The corrected
comparison is explicitly marked and all fields pass. No changed-issue
claim was accepted from that parser failure.

Fresh read-only protected-status checks found main at
`f82d7321cad795548e12c22adcfe503092250e91`; CRIM and PR5's head at
`e9800af1bcff47dffb8afcf181f580f859370f96`; PR5 open, draft, unmerged, with
the displayed main base. These are observed status facts, not a claim to
have audited every historical protected-ref change. No mutation was made.

## 2. Individually classified allegations

UNCHANGED means the allegation and its corrected or explicitly limited
disposition agree with the final earlier state. It does not endorse an
obsolete claim. Current source hashes, literal control-byte checks, and
the parsed direct-read results are in `source_verification/`.

| Item | Classification and independently checked disposition |
|---|---|
| #20.1: missing original Lean target | UNCHANGED, repaired. The actual lakefile registers Narayanan01. Its original source remains SHA256 `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`. |
| #20.2: missing research-branch CI and axiom audit | UNCHANGED, repaired with bounded execution attribution. The actual workflow triggers on the research branch, sets the original build arguments, and runs the original axiom audit. This reviewer freshly fetched successful run 47313344339 and job 144974024243, bound to head `fdd33b81fcf151e9174118bbe93706e3501a25a8`. The log binds the original source hash and all eleven original declarations to standard axioms. It explicitly says `Replayed Narayanan01`; this is not a new clean original-module compilation. |
| #20.3: local-only review versus later CI | UNCHANGED, repaired. The historical local-only report is retained with the later dated, separately scoped CI follow-up. This reviewer did not execute Lean. |
| #20.4: Main/CRIM/PR5 protection | UNCHANGED as a required boundary. Fresh direct status reads are recorded above. This reviewer performed no protected-file/ref or PR mutation. |
| #21.1: damaged ROUND12 notation and control bytes | UNCHANGED, mutable source repaired. The current mutable LaTeX forms are restored. The tracked Markdown byte scan found only the four explicitly frozen exceptions. |
| #21.2: mutable and four frozen copies | UNCHANGED, explicit exception. Exactly two U+000D bytes and two U+000C bytes remain, each in one of the documented historical author snapshots. Their paths, offsets and source hashes are recorded. Current mutable files are clean. |
| #21.3: HANDOFF inline delimiters | UNCHANGED, repaired. The cited Round12 passage has complete delimiters and the damaged old forms are absent. |
| #22.1–2: escaped backticks and inaccurate blanket cleanup | UNCHANGED, repaired. The actual 77-file mutable Narayanan/HANDOFF scan finds zero literal backslash-backtick and distinguishes the four frozen byte exceptions. |
| #22.3: unmarked withdrawn R15 proof | UNCHANGED, repaired. Both historical HANDOFF subsections have immediate withdrawal notices. The invalid fixed-row 12-target/1/12 argument is not restored by later carrier-specific work. |
| #22.4: unsupported reference for V zero-load | UNCHANGED, superseded by a separate fixed-carrier argument. R16/R18/R26 classify actual new-R and new-C4 inverse types and use retained-circle normalization. R26's later supporting-sentence defect is now repaired, as checked below. |
| #22.5 and #22.9: further escaped notation | UNCHANGED, repaired. Covered by the actual mutable-source scan, with no hits. |
| #22.6: contradictory R16/R17 historical status | UNCHANGED, qualified. The older status is expressly historical and points to later fixed-carrier results; it does not establish an unrestricted high-z/fiber theorem. |
| #22.7–8: three C identities described as qualified | UNCHANGED, repaired. Current statements distinguish formal identities from original qualification. The named e=18 mixed-P C inverses have r=4, K=39/61, C=4/125, hence Gamma=5119/7625<1. Their retained C4 is mixed. The incorrect K=0 and wholly-in-S explanations are absent. |
| #22 addendum A: omitted retained C4 normalization | UNCHANGED, repaired. The actual A is 2/3+e/[2(e-1)], and the I weight is 3/[2(7e-4)], equal to 3/244 at e=18. The omitted-C4 value is not reused. |
| #22 addendum B: old-only external estimate and private/shared conflation | UNCHANGED, repaired. R19 separates its S/C/P-only estimate from the directly assumed complete current external load <=1/4. Within-row distinctness is not privacy across rows. All modern and cross-fiber traffic belongs to one physical column. |
| #22 addenda C–D: additional escape damage | UNCHANGED, repaired in mutable source; included in the literal scan. |
| #22 addendum E: triangle-layer theorem versus union | UNCHANGED, scoped. R22 distinguishes the standalone Hall relation from its union with the existing table; the connected-F/component-extension condition remains in the latter claim. |
| #23: I-created even cycle incorrectly required to have length >=6 | UNCHANGED, repaired. A triangle creates length 3-1+2=4. Current R23/HANDOFF use L_i+1>=4. The zero-domino target-spectrum exclusion remains valid for every such even circle. |
| #24.1: shortest-distance-three condition misses C4 | UNCHANGED, repaired; independently reproduced historical failure. The reviewer's literal 29-vertex graph has genuine qualified inverse K=43/2, two raw old directions totaling 1/4, and historical new demand one, hence total 5/4. Current R24 uses actual three-edge arcs and explicitly handles C4/C6. This is the old unnormalized relation, not a claim that normalized R36 H is 1/4. |
| #24.2–3: V exclusion and historical completion | UNCHANGED, supported by the later fixed-carrier proof. The original qualification bounds in R26 replace the deficient old justification. This does not solve a general carrier problem. |
| #24.4: literal backslash-n bullet markers | UNCHANGED, repaired. The mutable-source scan finds none. |
| #25.1: K-only coverage claimed new | UNCHANGED, repaired and arithmetic checked. The proposed threshold is subsumed: the comparison reduces to (6k-1)(2m-3)-2>=85 for k>=5,m>=3. At k=5,m=31, the thresholds are 121/61 and 61/59. R28 disclaims new K-domain coverage. |
| #25.2: W-threshold comparison | UNCHANGED, correctly limited. Thirteen actual C4s give A=139/15, sum 1/A_i=75/139<5/9, and threshold 90/139<2/3. This is a nonempty sufficient-inequality parameter gap, not an exhibited additional actual source; the latter remains unproved. |
| #25.3: missing delimiters | UNCHANGED, repaired. Current W_I, K_k and exact-loss expressions are delimited. |
| #26.1: ambient triangle-free F substituted for source-cover restriction | UNCHANGED, repaired. R25 forbids selected triangles and selected pairs, while ambient triangles are allowed. R33 now explicitly adds the local no-matching-triangle assumption, which forces r_i>=L_i m and K_k=0; its qualified-row corollary is vacuous. |
| #26.2: original-domain counterexample | UNCHANGED, independently reproduced. The literal 31-vertex graph has channel degrees 52,60,60,60,60, 292 distinct outputs, K=W=73/3, and four directed collision outputs of weight 1/12. Thus B=1/3>W-K=0. It still satisfies the separate R27 test, since 2B/5=2/15<=W-1=70/3. |
| #26.3: unrestricted closure and missing replacement obligation | UNCHANGED, withdrawn/scoped. R27 retains its conditional exact loss test and simultaneous replacement obligation. R35's failure of universal row surplus and R36's residual criterion do not become a general Hall closure. |
| #26.4: C4 constructions rejected merely for ambient triangles | UNCHANGED, objection revoked. The current R29/R31/R32/R33 texts distinguish restored source admissibility from qualification, actual outputs, and simultaneous capacity. |
| #26.5–6: unconditional source-domain equality/status | UNCHANGED, repaired. R29/R30 keep the general source-domain relation unresolved, and R32/R33 state their restricted hypotheses. |
| #27.I: Phi instead of full A | UNCHANGED, repaired and recomputed. At q=28, Phi=28/9 and A=98/27; the wrong expression gives 24 and the corrected full-A expression gives 10. |
| #27.II: glued notation and missing spaces | Historical source repairs remain. A fresh scan caught new P2 glued notation in eight uncommitted R54 metadata lines. The drafter repaired them and the independent recheck passed on 125 files without adding exceptions; both executions are retained. |
| #27.III: precise historical corruption cause | UNABLE TO VERIFY, retained P2 limitation. No generating or rewriting step has been established as the cause. A preventative lint cannot prove this historical attribution. |
| Assertions that outside reviews or broad finite sweeps already verified all mathematics | UNABLE TO VERIFY as outside execution claims. No such assertion was used as proof, and no broad sweep was enlarged. |

## 3. Earlier ROUND26 defect: independently confirmed repair

The current R26 section 2.1 says the root need not see both borrowed endpoints;
additional missing cross edges only increase r. The reviewer's independently
constructed exact e=18 inverse still has root 18, borrowed pair {0,17},
Q=(18,1,...,16), retained C4=(19,20,21,22), and the absent edge {18,0}.
Its actual r=31>=30, A=61/51, original K=0, I degree two, and Gamma=4/125
confirm that the supporting sentence was the only defect. The current
wording and original exclusion conclusion agree with these facts.

## 4. New limited finding F54-I1: frozen R53 C7 helper scope

**P2, confirmed latent scope discrepancy; no reported scientific result
affected.** R53 `core_geometry/check_named_e28.py` uses the old 2/3 C7
root allocation for every seven-support containing {1,2,3}. The actual R51
rule uses that allocation only on the four original C7 supports. The new
support (0,1,2,3,4,5,x) instead has uniform 2/7. Thus the helper is not safe
to reuse as a general R50+x C7 allocation oracle.

This does not invalidate its recorded e=28 controls. The named graph has
57 vertices, twenty satellite vertices, and actual even profile {4,28},
forcing every recovered main pool support to have size five. Independent
instrumentation of the unchanged archived checker made 12,063 h calls;
all 24 reconstructed/admitted pool calls used T=(0,7,8,9,10). Its suspect
C7 branch ran zero times. Replacing h in memory by the exact R51 reference
reproduced all three complete saved ledgers byte-for-byte as JSON values.

The archived checker hash is
`8aed923985ed5ceaac05ddd50cfc70e53c69fee0b2adc425bf814d1686e216cf`.
The independent scope checker hash is
`63bbe8788dea2618fc828abe3b7c792cdda9c785220c16118b03670a7b7925fd`;
its accepted output hash is
`269bade24fc4ec45aae1e26a9184c0b1e779ce6bfd37e7381ecf661a592f1a11`.
Frozen evidence was not edited. The root added a current, narrowly scoped
annotation rather than changing sealed historical results. New R54 support
checks explicitly distinguish all original and added C7 allocations.

## 5. New limited finding F54-I2: integration notation

The configured lint initially passed at the initial R54 intake. During the
later integration review, execution `source_verification/notation_execution001/`
failed on eight metadata lines in the new R54 research note: examples include
`loss1/6`, `all64`, `all56`, `and2/141`, `cap49/72`, `all24`, and
`final2/3 or121/122`. These are new current prose defects, not changes to
the separately approved mathematical draft bodies. The reviewer reported
them immediately to the drafter and did not edit production prose or add
exceptions. The exact failed stdout SHA256 is
`1e367c0f0b578ed1cbed391f8de74ba0945a02164993b3657187a5db3ded3972`.
The corrected-file recheck is recorded separately, preserving this first
failed execution. At 16:13:30 UTC, independent execution 002 passed on
125 files with 103 candidate lines, 103 reviewed exceptions, zero unresolved
lines, zero stale exceptions and empty stderr. Its stdout SHA256 is
`a0735425f5d5b7eb1d995d0e2fcd690d4bbf6d12ec3d3060afa5f34d11305b5b`.
The lint source itself stayed unchanged at SHA256
`87a898d66ca0cf71f18dd9184d02ae22ba73a36f2eb43428feae89894f700349`.
The accepted research note is SHA256
`78b78596e073b7ac0c261f56c14dc1b439e0cd24015b7b342b418cac4b5a6f18`;
the exact corrected HANDOFF and status hashes are bound in the same receipt.
F54-I2 is therefore **repaired and independently rechecked**, not waived.

The independent byte scan at 16:06:35 UTC covered 456 tracked Markdown
files and found only the four documented frozen exceptions. Its mutable
scan covered 77 Narayanan/HANDOFF files with zero escaped-backtick or
literal-backslash-n-bullet hits. `source_scan.json` records exact source
hashes, timestamps, paths and byte offsets. This finite syntax check does
not establish the unknown historical corruption cause.

## 6. Original contracts and executed evidence

The independent controls preserve actual source identities, matching pairs,
actual directed cycles, rotation equivalence and distinct reversal. Original
R21 K is the admission gate; W is the complete normalizer and cannot rescue
a rejected K. Every physical inverse ledger includes each actual even
circle, each adjacent block and both directions once.

R25 reconstruction uses the root plus ALL matching endpoints, induced odd
cycle/path structure, the alternating matching, and the original selected
support. Ambient triangles are not forbidden. R36 uses one H and one
residual for each physical column, one combined loss for each actual row,
and no second W-1 account after normalization. The R54 component/union
approvals are separately sealed and do not alter these original contracts.

`independent_issue_controls.py` was authored by this reviewer without
importing prior/drafter checkers. Its source SHA256 is
`18bb190586789afb9d209749fb40e2a2d96b714b24f9f162d99011359e76c4e3`.
The exact named historical controls passed with empty stderr; stdout SHA256
is `c7dba265d2d1fcfbbf82b51cc9ad90bac89391a163f4267957bca6a5cbd3f6e2`.
The full graphs, original gate computations, literal I outputs, collision
tests and convention checks are retained in `named_controls_execution001/`.

The path-on-three-vertices convention check has two directed Hamilton
orders, permanent three, and no endpoint-closing edge. This checks the
unchanged target definition only. The original Lean module defines the
arbitrary-n conjecture; neither these checks nor the new auxiliary source
union prove or postulate it. **The main conjecture remains OPEN.**
