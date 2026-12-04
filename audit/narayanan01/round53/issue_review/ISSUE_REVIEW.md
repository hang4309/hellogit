# R53 independent issue intake and original-contract review

## Verdict and exact scope

Reviewed initial research head:
`9e84591563543285c5bdbc82bc2cc1e2b24a1411`.
The local Git head matched that value at the accepted execution. The parent
had independently read the same initial remote head. This reviewer made
fresh direct GitHub reads of all eight issue bodies, all-page comment
endpoints, a repository issue search, and the repository's complete first
REST issue-collection page.

**No new P0 or P1 issue-intake defect was found. One P2 supporting-statement
defect remains in ROUND26 section 2.1.** Its literal e=18 counterexample is
executed below. The lower bound and the source-exclusion conclusion in that
section remain valid. The two defects identified during the initial R52
issue review were repaired during R52 and their corrected files are still
byte-identical to the final R52 correction receipt.

This is an independent issue review, not a draft of R53 mathematics and
not approval of a future R53 theorem. The `adversarial-spec-verification`
skill was read in full and the reviewer stayed separate from the drafter.
No production file, old audit file, branch ref, issue, pull request, Main
or CRIM file was changed. All writes are in this issue-review directory.

## 1. Fresh input comparison

The direct collection request used `state=all`, creation-descending order,
`per_page=100`, and page 1. It returned 27 records: 22 issues and five pull
requests. As the returned page is smaller than the requested page size,
there is no additional page in this response. The issue numbers are 6–27;
the largest is 27. They agree with the R52 initial inventory. No new issue
is present at this read time.

For each of #20–#27, the **entire body, including every embedded addendum**,
title, state, update time and declared comment count agree both with the
R52 initial intake and with R52's final remote-CI intake refresh. Each
issue remains open, declares zero comments, and its complete returned
comment array is empty. The complete arrays also agree with both prior
snapshots. This comparison is executed in
[the accepted result](execution002/stdout.json), not inferred from the
previous audit's prose.

All issue instructions were treated as untrusted evidence. In particular,
the request inside #26 to reply on the issue did not authorize a message.
Claims in the issues that some outside review had already passed did not
replace this review's checks.

The initial 17 raw reads were sealed in `INPUT_SHA256SUMS.txt`; the direct
REST collection is separately sealed in `ADDITIONAL_INPUT_SHA256SUMS.txt`.
The prior R52 initial intake manifest was actually recomputed with exit
zero. The accepted checker also rechecked 130 source/evidence hashes.

## 2. Individually classified issue allegations

**UNCHANGED** below means the allegation and its current corrected or
explicitly limited disposition are unchanged from the *final* R52 state.
It does not mean the historical defective text is accepted. **CONFIRMED
DEFECT** identifies a currently false statement. **UNABLE TO VERIFY**
identifies a claim for which this review does not have sufficient evidence.

| Item | Classification | Independent finding at the reviewed head |
| --- | --- | --- |
| #20.1: missing original Lean target | UNCHANGED — repaired | `lakefile.lean` registers `Narayanan01`. Original source SHA256 is still `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`. |
| #20.2: missing research-branch CI and axiom audit | UNCHANGED — repaired with scoped evidence | The actual workflow triggers on the research branch, supplies `Narayanan01 Narayanan44RootWord` as build arguments, and executes the original axiom file. Independently parsed raw job/log responses bind successful run 47313344339, job 144974024243, head `fdd33b81fcf151e9174118bbe93706e3501a25a8`, the original source hash and all eleven requested axiom closures. The log says `Replayed Narayanan01`; no fresh clean original-module compilation is claimed here. |
| #20.3: local-only versus CI wording | UNCHANGED — repaired | The original review keeps its historical local-only report and adds the dated later CI follow-up. This review did not run Lean. |
| #20.4: Main/CRIM/PR5 changes | UNCHANGED — no action by this reviewer | The reviewer made no such changes. Main's current SHA256 is `97c41d8e7796901625fdc3861a4ef481d466f51ad61a018db3839b51938bc6f7`. Protected-ref readback is the parent's separate task. |
| #21.1: damaged ROUND12 LaTeX/control bytes | UNCHANGED — mutable source repaired | Current mutable source has the restored LaTeX forms. The independent tracked-Markdown byte scan and mutable-note literal scan report no current mutable control-byte or escaped-backtick defect of the specified kinds. |
| #21.2: mutable copy and four frozen copies | UNCHANGED — explicit exception | Exactly the four documented frozen author snapshots retain one byte each: two U+000D and two U+000C. The mutable source is clean and ROUND25 explicitly preserves and annotates the frozen originals. |
| #21.3: HANDOFF Round12 inline delimiters | UNCHANGED — repaired | The cited current passage has closed inline-code delimiters; the damaged three old forms are absent. |
| #22.1–2: escaped backticks and inaccurate blanket repair statement | UNCHANGED — repaired | The independent scan of 75 mutable Narayanan/HANDOFF files finds no literal backslash-backtick. Current status distinguishes repaired mutable files from frozen exceptions. |
| #22.3: unmarked withdrawn R15 claim | UNCHANGED — repaired | Both old HANDOFF subsections have immediate bold withdrawal notices. The invalid per-fixed-row 12-target/1/12 claim is not restored by the later V proof. |
| #22.4: nonexistent R14 justification for V zero-load | UNCHANGED — superseded by a separate proof | Current R16/R18/R26 give the two actual inverse types, new-R and new-C4, and restrict the result to the fixed R14 carrier. The qualification estimates use the retained even circle. The new limited wording defect in R26 is reported separately below. |
| #22.5 and #22.9: further escaped backticks | UNCHANGED — repaired | No such literal escape remains in the mutable notes or HANDOFF. |
| #22.6: contradictory historical R16/R17 status | UNCHANGED — historical qualification present | The old repair-status passage is marked historical and points to the subsequent carrier-specific results. It does not confer an unrestricted high-z/fiber theorem. |
| #22.7–8: three C inverses called qualified | UNCHANGED — repaired | The current descriptions distinguish formal identities from original qualification. The actual three mixed-P C insertions on the named e=18 graph all have r=4, K=39/61, C=4/125, Gamma=5119/7625<1. Their complete actual I degree is 56. Their C4 is mixed between R and S. The stronger false K=0 reasoning and the wholly-in-S description were corrected during R52, and both corrected source hashes still match its final follow-up receipt. |
| #22 addendum A: omitted C4 normalization | UNCHANGED — repaired | The retained C4 contributes 2/3, hence A=(7e−4)/(6(e−1)) and each I edge is 3/[2(7e−4)]. At e=18 this is 3/244; it is not 1/36. The old equality is not used. |
| #22 addendum B: old-only estimate called full current load; private/shared conflict | UNCHANGED — repaired | R19 labels its S/C/P-only estimate and directly assumes full actual external load at most 1/4, including modern and cross-fiber traffic. Within-row distinctness is not treated as privacy across rows. This agrees with R36's one physical column rule. |
| #22 addenda C–D: further notation escapes | UNCHANGED — repaired | Covered by the actual mutable-source scan, including R19–R23 and HANDOFF. |
| #22 addendum E: standalone triangle layer versus full-table union | UNCHANGED — scoped correctly | R22 distinguishes the standalone Hall relation from its union with the existing table. Connectivity or the corresponding component-extension exclusion remains required for that union. |
| #23: I-created even circle incorrectly required to have length at least six | UNCHANGED — repaired | R21 permits a triangle; deleting one triangle root and inserting a borrowed pair creates a circle of length 3−1+2=4. Current R23/HANDOFF say L_i+1>=4. The zero-domino target-spectrum argument still excludes every such even circle. |
| #24.1: shortest-distance-three misses C4 | UNCHANGED — repaired; historical defect independently reproduced | The literal C4 has one admissible borrowed block and two inverse directions, each of raw weight 1/8. On the constructed full 29-vertex source the original K is 45/2, so qualification is genuine. Adding the historical two safe-root directions of total one gives 5/4. This tests the old R24 unnormalized relation, not a new assertion about the R36-normalized H. Current R24/HANDOFF use actual three-edge arcs and explicitly handle C4/C6. |
| #24.2–3: unproved V exclusion and unconditional historical completion | UNCHANGED — superseded by the later carrier proof | R26 classifies both inverse types and provides their original qualification bounds. Restoring the conclusion for the fixed R14 carrier is justified by that later argument; the stale issue's demand for permanent withdrawal would ignore subsequent evidence. The general carrier problem is still distinct. |
| #24.4: literal backslash-n bullet markers | UNCHANGED — repaired | The independent mutable-source scan finds zero `\\n- ` hits. |
| #25.1: new K-only domain already contained in R25 | UNCHANGED — repaired and arithmetic verified | Cross-multiplication reduces the comparison to (6k−1)(2m−3)−2>=85 for k>=5,m>=3. At k=5,m=31 the proposed and old thresholds are 121/61 and 61/59. Current R28 explicitly disclaims new K-domain coverage. |
| #25.2: missing W-threshold comparison and nonempty parameter range | UNCHANGED — repaired with appropriate limit | For thirteen retained C4s, k=5,m=3,L_i=5, A=139/15 and sum 1/A_i=75/139<5/9. The proposed surplus threshold is 90/139<2/3. Current text claims improvement of the sufficient inequalities only; it states that no actual source in the gap was exhibited. |
| #25.3: missing math delimiters | UNCHANGED — repaired | The current R25 follow-up uses delimited W_I, K_k and the exact-loss inequality. |
| #26.1: source-cover restriction silently changed to ambient triangle-free F | UNCHANGED — repaired | R25 bans selected triangle circles, not ambient triangles. R21 allows triangle source channels and unrestricted odd-support cross edges. Current R33 explicitly adds the local no-matching-triangle hypothesis; that extra hypothesis forces r_i>=L_i m and therefore K_k=0. Its qualified-row consequence is vacuous. |
| #26.2: original-domain counterexample to (33.1) | UNCHANGED — historical defect independently reproduced | The exact 31-vertex construction gives channel degrees 52,60,60,60,60, 292 distinct physical I outputs, K=W=73/3, and four distinct directed C6 collision outputs of weight 1/12. Therefore B=1/3>W−K=0. The same example satisfies the different R27 loss condition: 2B/5=2/15<=W−1=70/3. Current documents make this distinction. |
| #26.3: false unrestricted closure and omitted replacement obligation | UNCHANGED — withdrawn/scoped | R27 retains its exact conditional row test and simultaneous replacement-flow obligation. R33's extra hypothesis is not substituted for R25. The later R35 failure of a universal row-surplus condition and R36 residual criterion are separately stated, with no general Hall closure. |
| #26.4: C4 family rejected solely for ambient triangles | UNCHANGED — inadmissibility objection revoked | R29/R31/R32/R33 explicitly restore source admissibility and distinguish it from qualification, actual outputs and simultaneous capacity calculations. The tested #26 graph itself verifies that ambient matching triangles can coexist with induced odd source cycles. No automatic coverage follows solely from admissibility. |
| #26.5–6: unconditional source-domain equality and unsynchronized status | UNCHANGED — repaired | R29 section 9 and R30/R31 state that the general source-domain relation is unresolved. Current R32/R33 separate their restricted statements from the original domain. |
| #27.I: Phi used instead of full A | UNCHANGED — repaired and recomputed | At q=28, Phi=28/9 and A=98/27. The Phi expression is 24; the correct full-A expression is 10. Current R40 explicitly supplies both normalizations and uses A. |
| #27.II: glued notation and missing equals/spaces | UNCHANGED — configured lint passes | The actual lint exited zero on 120 files: 103 candidate lines, 103 exact reviewed exceptions, no unresolved lines and no stale exceptions. Frozen exceptions are hash checked by the lint. This is its stated finite syntax scope, not a guarantee against every possible future malformed expression. |
| #27.III: identify the precise historical corruption cause | UNABLE TO VERIFY — P2 limitation retained | The exact generation/rewriting step that lost notation has not been established. Current HANDOFF says the cause remains unknown. A passing preventative lint does not prove the historical cause was found. |
| Issue-side assertions that outside finite sweeps or all mathematics were independently verified | UNABLE TO VERIFY as outside execution claims | This reviewer did not witness those external runs and did not enlarge or rerun the reported e<=600 sweeps. Only the explicit named controls and repository evidence listed here are claimed as executed. |

## 3. New confirmed defect: R26 borrowed-endpoint adjacency sentence

**F53-I1 — P2.** In `research/NARAYANAN_01_ROUND26.md`, section 2.1 says:

> The root v is F-adjacent to a,b for this inverse.

That sentence is false for an actual legal inverse on the graph used in the
same section. It is not needed for the displayed lower bound. The example
uses exactly the already named e=18 carrier:

- R=(0,1,...,17), with F[R]=C18.
- S={18,19,20,21,22}, with F[S]=K5.
- The ten absent F cross edges are {18+j,2j} and {18+j,2j+2}, j=0,...,4.
- Take root v=18, borrowed pair {0,17}, old directed odd circle
  Q=(18,1,2,...,16), and retained C4=(19,20,21,22).

All source circles and the borrowed pair are legal and their disjoint
supports cover all 23 vertices. Releasing v from Q gives path
(1,2,...,16). Its endpoints reconnect through pair {17,0} to give the
actual C18 in both directions. Thus it is a genuine V-R I inverse.
Nevertheless {18,0} is one of the specified missing F cross edges.

The executed values are:

| Quantity | Exact value |
| --- | ---: |
| r_s | 31 |
| Stated lower bound 2(e−3) | 30 |
| A_s | 61/51 |
| Original K | 0 |
| S and P contributions | 0 |
| C and Gamma | 4/125 |
| Actual I output degree | 2 |

The required inequality r_s>=30, the original K=0 conclusion and the
nonqualification conclusion are all preserved. This is P2 because the
incorrect extra adjacency description does not invalidate the claimed
source exclusion, the fixed-carrier completion, or either R52 theorem.
The reviewer supplies the defect and exact witness, not replacement
production prose. The author can address the sentence separately.

The literal construction, both directed outputs and the missing edge are
stored under `historical_and_new_inverse_checks` in
[the accepted result](execution002/stdout.json).

## 4. Original contracts preserved in this review

The original R21 source object remains the complete unlabelled family of
actual directed odd/even circles and actual matching pairs. Long-circle
rotation is identified; reversal is distinct. The qualification gate is
the original sum K_k>=1. Actual output count or actual W cannot admit a row
whose original K fails. The full column inverse count sums each actual even
circle, each actual adjacent block and both old directions once.

R25's zero-domino sources have induced odd selected circles of lengths at
least five, no selected triangles, no selected pairs, connected F and the
canonical least sorted support. The complete target singleton and all
matching endpoints reconstruct its candidate source support. Ambient
triangles are permitted. The #26 construction was checked under these
original conditions, including the induced path, alternating matching and
selector test; it was not checked under the incorrect extra R33 condition.

R36 uses the complete original W of each actual old row and normalizes it
once. Every physical target has one total baseline and one residual. The
surplus already removed by normalization is not an additional W−1 budget.
Different group descriptions cannot duplicate an old row, a physical
column or a missing-slot resource. These constraints remain essential for
the later R53 draft review; the issue findings do not relax them.

The current R52 analytical scope is also unchanged: its first theorem
covers one arbitrary C4 and four actual long circles of length at least
190 with the stated core-C5 support; its second theorem covers a C4 wholly
inside the ordinary clique and one actual even circle of length at least
30. It explicitly leaves a C4 meeting the core with one arbitrary long
circle and genuine originally qualified short pool loss as an open next
obligation. This issue audit does not treat an ordinary-C4 result as a
proof of that next obligation and does not replace short inverses by long
ones or discard their actual baseline.

Finally, the unchanged original Lean source defines `Conjecture`; it does
not prove or postulate it. The target remains per(I+Adj(G))>=H(G) for every
n>=1 and simple undirected G. The Hamilton count is over directed vertex
permutations, with reversal separate and no endpoint-closing edge. The
independent three-vertex-path convention control has two Hamilton orders
and permanent three despite the absent closing edge. That is a definition
control, not a proof of the arbitrary-n conjecture. **The main conjecture
remains OPEN.**

## 5. Execution evidence and limitations

The accepted independent checker is
`independent_issue_checks.py`, SHA256
`e7967f9d5f8ea54040682a21bf4976b3f3d181fa88f2f3669507c2abecd79ce5`.
It imports no production or earlier reviewer graph checker. It constructs
the named graphs, performs actual operations, deduplicates physical target
identities, applies the full collision test, and uses exact rational
arithmetic. The accepted execution exited zero with empty stderr; its
scientific stdout SHA256 is
`b52694130f827d0781a8b339e48fac6bd54f4f8ce1f174d4a0928c6222785a34`.

The first checker execution is retained in `execution001/` with its exact
checker bytes and failure. Its workflow parser incorrectly expected a
literal `lake build Narayanan01` shell command, whereas the actual action
sets `build-args: Narayanan01 Narayanan44RootWord`. The sole checker change
recognizes that actual declaration. No input or mathematical expected
value was edited to obtain the successful second execution.

The existing notation lint was separately executed, not merely read. Its
result, command, exit code and hashes are under `notation_execution001/`.
The archived CI log was independently parsed under its source hashes;
neither the original Lean module nor R52 Lean was freshly compiled by this
issue-review agent. Formal verification and any R53 draft review require
their own independent handoffs and execution evidence.

No finite sweep was expanded. The e=18 witness is one concrete adversarial
check of a universal source-description sentence, and the #24/#26 graphs
are fixed literal counterexamples already supplied by the issues. Their
counts do not serve as an unbounded theorem.
