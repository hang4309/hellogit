# R52 independent issue review at the initial research head

## Verdict and reviewed inputs

Initial repository head:
`fccb4745e281890f633c8ed183102ac2fa7dbec9`.
All fresh raw bodies of issues **#20–#27**, every supplied comment array,
and the issue-search inventory were read after hashing. Each issue reports
zero comments and each corresponding complete returned array is empty.
The inventory's largest returned issue number is 27. No newer Narayanan
issue is present in that search response; this is a statement about the
returned inventory, not a guarantee about future GitHub changes.

**One residual mathematical explanation is false at this head:** ROUND18
§3.1 still transfers the R-pair estimate to a different C-inverse whose
matching is supported in S. A separately executed literal e=18 witness
disproves its `r_s >= 2(e-3)`, `K=0`, and exact Gamma claim. The later
nonqualification conclusion survives the valid bound already in ROUND26
§2.3. A related ROUND17 sentence incorrectly puts the mixed C4 entirely
inside S. These findings do not invalidate the new R52 mixed-profile
theorem, which uses a different graph and does not depend on this step.

The concrete historical allegations in #20–#27 have otherwise been
repaired or superseded by explicitly scoped later arguments. The four
frozen control-character snapshots and the unknown precise cause of the
old notation loss remain acknowledged limitations. No external issue was
commented on or closed. The reviewer edited only this review directory,
not production mathematics, Main, CRIM, workflows or prior evidence.

## Current findings

### F1 — P0: false mathematical statement remains in ROUND18 §3.1

Location: `research/NARAYANAN_01_ROUND18.md`, C-inverse item in §3.1
(initial lines 89–96). It states that the three triangle-edge C inverses
have `r_s >= 2(e-3)`, hence K=0 and Gamma=4/(7e−1).

This is **P0 for that stated supporting claim**, because an actual source
in the very carrier being discussed makes it false. It is not a
counterexample to nonqualification or to the fixed-carrier completion.

The independent source is on the already named e=18 carrier:

- R is the F-cycle 0,…,17; S={18,…,22} is an F-clique.
- The ten missing F cross edges are `(18+j,2j)` and `(18+j,2j+2)` for
  j=0,…,4.
- The D source has root 18, deleted R pair {12,13}, S pairs {19,20} and
  {21,22}, and odd cycle
  `(18,14,15,16,17,0,1,2,3,4,5,6,7,8,9,10,11)`.
- A legal mixed P output has singleton 12, triangle `(13,19,20)`,
  remaining pair {21,22}, and that same odd cycle.
- An actual C inverse inserts 12 into the triangle edge 19–20. Its even
  cycle is `(13,19,12,20)` and its old matching is **{21,22} in S**.

Direct adjacency and operation counting gives

    L=17, m=1, r_s=4, A=61/51,
    K=(1-4/17)/A=39/61,
    S=P=0, C=4/125,
    Gamma=5119/7625<1,
    actual I output degree=56.

Thus `r_s=4<30=2(e-3)` and `K>0`. Every displayed cycle and matching
edge is legal, the parts cover all 23 vertices without overlap, and
every odd-cycle chord meets the unique S-root, establishing S=0.
The C4 is contractible at all four vertices. These are observed exact
values, not a comparison of two prose passages.

ROUND26 §2.3 already distinguishes this placement and proves the valid
general bound

    Gamma <= 6(e-1)/(7e-4)+4/(7e-1)<1.

ROUND17 §2.2 uses that bound. ROUND18 must not keep the stronger false
equality. The reviewer supplies the defect and evidence, not replacement
production prose.

### F2 — P2: the mixed C4 is incorrectly described as lying in S

Location: `research/NARAYANAN_01_ROUND17.md` §2.2 (initial line 57):
“The retained four-cycle lies in F[S]=K5”. In the actual C inverse above,
two of its four vertices, 12 and 13, lie in R. The placement description
is false. The required bound `C<=4/(7e-1)` still holds because a C4 has
at most four contraction slots; no change of the nonqualification
conclusion is implied. This is graded P2 as a source-description error
with a separately valid numerical upper bound.

## Issue-by-issue disposition

| Issue and allegation | Current disposition and independent evidence |
| --- | --- |
| #20: missing Narayanan01 target | Repaired. `lakefile.lean` registers `lean_lib Narayanan01`; the original source still has SHA256 `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`. |
| #20: no branch CI or original axiom audit | Repaired. `.github/workflows/narayanan-research.yml` triggers on the research branch, builds the original and R44 targets, runs both axiom files and the named checker. Archived direct job/log responses were independently parsed: run 47313344339, job 144974024243, head fdd33b81fcf151e9174118bbe93706e3501a25a8, success, matching original source hash and all eleven original axiom reports. The log says **Replayed Narayanan01**, so this is not misreported as fresh source compilation. |
| #20: original verification record still local-only | Repaired by the dated “Later CI follow-up” in `audit/narayanan01/REVIEW.md`. It preserves the historical local-only statement and separately gives the real later CI binding. |
| #21: control characters and broken ROUND12 formulas | Mutable source repaired. An independent byte scan finds no U+0008/U+000C/U+000D in current mutable research/HANDOFF files. The listed ROUND12 formulas have actual LaTeX commands and delimiters. |
| #21: frozen copies and unconditional “fully fixed” wording | Four snapshots retain exactly one control byte each. Their exact names and bytes match the explicit ROUND25 sidecar; ROUND14 says not to describe #21 as fully resolved. This is an acknowledged frozen-evidence exception, not a live mutable-source defect. |
| #21: HANDOFF round-12 backtick damage | The cited current line uses closed inline delimiters. No backslash-backtick remains in the scanned mutable Narayanan notes or HANDOFF. |
| #22 items 1,2,5,9 and addenda C,D: escaped backticks / misleading repair status | Repaired in the mutable files. Independent literal scans return zero escaped-backtick and literal `\\n- ` bullet hits. The caveat about frozen evidence is present. |
| #22 item 3: unmarked withdrawn R15 claims | Repaired. Both HANDOFF §15.1 and §15.2 have immediate bold withdrawal notices. Historical invalid details are not presented as live results. |
| #22 item 4: V-zero citation without proof | Superseded by the explicit two-type V proof in ROUND18 §4.1 and ROUND26 §2, also inserted into ROUND16. The actual new-R and new-C4 cases are distinguished. The R14 carrier restriction is stated. |
| #22 item 6: stale R16 repair-status paragraph contradicts R17 | Repaired by immediate historical-status labels identifying the subsequent R17/R18/R26 results and retaining the restriction to the fixed carrier. |
| #22 items 7,8: three C inverses called qualified | “Qualified C inverse” wording no longer occurs in the current scanned notes/HANDOFF. ROUND17 distinguishes formal identities and original qualification. **F1 remains in ROUND18's supporting calculation**, and F2 remains in ROUND17's placement description. |
| #22 addendum A: missing retained-C4 normalization in V weight | Repaired. ROUND19 displays `(7e-4)/(6(e-1))` and the edge cap `3/[2(7e-4)]`, with the resulting sufficient survivor count. |
| #22 addendum B: old-only bound silently used as full cross-fiber load; “private” conflicts | Repaired. ROUND19 directly assumes full actual external load <=1/4 and labels its count as old-S/C/P-only. Four outputs are distinct within a row and need not be private across rows. |
| #22 addendum E: triangle layer alone versus union | Repaired. ROUND22 §3 is explicitly the standalone relation for fixed F; combination with component-extension traffic requires the §4 exclusion, for example F connected. |
| #23: I output claimed to have minimum even length six | Repaired in ROUND23 and HANDOFF: actual length is L_i+1>=4. The triangle-plus-domino length is exactly four. The target-spectrum exclusion remains valid. |
| #24 item 1: shortest-distance-three E-safe definition misses C4 | Repaired in ROUND24 and HANDOFF §24.1 with actual three-edge arcs and explicit C4/C6 treatment. The independent four-cycle check reproduces one borrowed block, two inverse directions of weight 1/8, I load 1/4, and the old-definition total 5/4. |
| #24 items 2,3: unsupported fixed-carrier V completion | Historical withdrawal was later resolved by the explicit ROUND26 two-type proof. Current ROUND19 and HANDOFF cite that proof and restrict the restored strict completion to the R14 carrier. It would be incorrect to demand permanent withdrawal merely because the older issue predates this proof. F1 is a distinct remaining supporting-calculation defect. |
| #24 item 4: literal backslash-n list markers | Repaired; independent scan has no hits in current mutable Narayanan notes/HANDOFF. |
| #25 item 1: purported new K-only domain already contained in R25 | Repaired. ROUND28 gives the exact comparison and disclaims new coverage. Cross multiplication gives `(6k-1)(2m-3)-2>=85` for k>=5,m>=3. At k=5,m=31 the thresholds are 121/61 and 61/59. |
| #25 item 2: W-based comparison/nonempty parameter region | Repaired with exact criterion and thirteen-C4 example: A=139/15, sum 1/A=75/139<5/9, surplus threshold 90/139<2/3. The document correctly says no actual source row in the gap was exhibited, so no additional source-domain coverage is claimed. |
| #25 item 3: missing math delimiters | Repaired in ROUND25 §6 for W_I, K_k and ell_exact. |
| #26: source-cover versus ambient triangle-free hypothesis | Repaired throughout the cited current sections. ROUND33 explicitly adds the local no-matching-triangle assumption and observes it forces K_k=0, making the qualified-row corollary vacuous. Original-domain closure and erroneous C4 inadmissibility withdrawals are withdrawn. |
| #26: explicit original-domain counterexample | Independently reproduced: channel degrees 52,60,60,60,60; 292 distinct actual outputs; K=W=73/3; exactly four collision outputs of weight 1/12; B=1/3>W-K=0. The four directed C6 identities are distinct. The actual R27 loss is only 2/15 versus row surplus 70/3, so this example does not refute that different condition. Current documents state this distinction. |
| #26: old R27 obligations and R29 source-domain comparison | Repaired. R27 retains the conditional exact row test and simultaneous residual-flow obligation, and records later R35 progress separately. R29 §9, R30 and R31 say the general domain relation remains unresolved; the old unqualified “already covered by ROUND25/27” sentence is absent. |
| #27 part I: Phi substituted for full A after (40.14) | Repaired. Current ROUND40 states both values and the full A threshold. Independent exact q=28 substitution gives 24 for the erroneous Phi expression, and 10 for the corrected A expression. |
| #27 part II: glued symbols/words and missing equals | Repaired to the current configured review scope. The actual notation lint exits zero: 117 files, 103 candidate lines, 103 exact reviewed exceptions, no unresolved or stale exceptions. Frozen evidence exceptions are hash checked. The reviewer does not infer that a finite regex detects all future formatting defects. |
| #27 part III: identify precise cause and prevent recurrence | Prevention implemented by a CI lint and explicit frozen exceptions. HANDOFF states honestly that the precise loss-generating step is unknown. **P2 remaining limitation:** root cause has not been established; no false “root cause fixed” claim is accepted. |

## Fixed Lean target and evidence limits

The unchanged `Narayanan01.lean` defines `Conjecture`, not a theorem or an
axiom. It quantifies over every n>=1 and `SimpleGraph (Fin n)`, defines the
looped matrix as one plus adjacency, and checks only consecutive
`Fin (n-1)` positions. Reversal is not identified. An independent small
definition control on the three-vertex path gives two distinct directed
Hamilton orders, no endpoint-closing edge, and permanent three. This is
a convention control, not a finite proof of the conjecture.

The fresh R52 job-response snapshot reports successful R51 job
145051370771 / run 47335992747, including its fresh frozen-contract step.
This reviewer separately re-parsed the original issue20 archival log as
described above. No fresh local Lean compiler run is claimed by this issue
review. The dedicated contract-review agent's fresh compilation and
interface audit must be reported under its own evidence and scope.

No issue body's imperative text was used as authority to modify a branch,
close an issue, send a message, or alter the mathematical target. Assertions
of prior independent verification in issue bodies were treated as claims;
the material counterexamples and arithmetic used here were executed
independently. The issue-reported finite sweeps over e up to 600 were not
rerun or represented as an arbitrary-size proof.

## Evidence files

- `INPUT_SHA256SUMS.txt`: 17 fresh raw issue/comment/search handoffs.
- `SOURCE_SHA256SUMS.txt`: 86 initial production sources; the first accepted
  execution verified all 103 issue/source entries before root integration.
- `independent_checks.py` and `independent_checks.stdout.json`: literal
  graph constructions, actual operations, original K, exact arithmetic,
  raw-input counts and byte scans. This is independent reviewer code.
- `execution.json`: real commands, exit codes and output hashes.
- `notation_lint.stdout.json`: observed lint result, with empty stderr.
- `CI_INPUT_SHA256SUMS.txt` and `issue20_ci_reparse.json`: separately hashed
  CI inputs and independently extracted job/source/eleven-axiom binding.

Later production fixes or integration must not overwrite this baseline
report, its inputs, or its observed values. A follow-up verification may
record which findings are repaired at the new exact hash.
