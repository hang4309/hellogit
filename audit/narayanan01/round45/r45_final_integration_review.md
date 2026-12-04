# ROUND45 final independent integration review

Reviewer: `/root/audit_issues`. Date: 2026-12-04 (UTC+8).
Review mode: read-only repository; no drafting or repair of repository files.

## Exact input and verdict

Reviewed manuscript: `research/NARAYANAN_01_ROUND45.md`.
**Final reviewed SHA256:**
`98c56ad101b30776840240538871fa130f4864d23e8f1d4d39b831c134900bab`.

I first hash-checked and read the full integrated manuscript at
`21d7dc8f3d3d7f793eefc36448ced6fa3a2255b8376e130b8183edfc0ab4ed0c`.
The author then made §8's inherited hypotheses explicit in two lines:
mutually disjoint vertex parts and the core-before-satellite selector order.
I read the new bytes and verified that deleting exactly those two lines
recovers the preceding hash. No other mathematical change occurred between
these two reviewed versions.

**PASS on the stated analytic scope.** The integration faithfully preserves
the independently approved geometry, three-root common flow, arbitrary
bipartite-closure extension, qualified star example, positive-withdrawal
family and genuine same-side-edge applicability boundary. No remaining
P0/P1 mathematical defect was identified. The formal/actual 45-versus-47
candidate issue is now accurately qualified in §7.

## Mathematical scope and integration checks

- §§2–4 retain the exact four induced C7 supports, actual residual graphs,
  the empty q=2 UX family, original selector, complete K/W calculation,
  and the distinction between formal doubles and actual 0/2/4-edge
  contributions. The twin restoration is explicitly only local for the
  old uniform allocation. The added partial-twin control is arithmetically
  coherent: its listed degree sequence sums to 52, and r=16,A=26/21 give
  K=18/13,W=3/2. No positive-overload claim is inferred for either q=8 row.
- §§5–7 use the unchanged R36 legal pool with a new allocation, 1/3 per
  actual direction at roots 1,2,3. Every original-qualified R21 row keeps
  complete W. Only actual active losses are withdrawn, once per actual
  directed row. The legal A exits, exact 4/4 or 8/8 counts, disjoint
  receiving matching classes, all-origin actual-block deduplication and
  same-circle shift remain present. The full S0+SK+SW ledger yields the
  stated nonnegative final margin. Inactive twins are retained, not
  discarded or copied; their matching contains all of A so their original
  I outputs cannot have an internal root.
- §8 explicitly retains all required graph and selector hypotheses. Its
  arbitrary J theorem does not import the fixed graph's global two-signature
  bound. The actual K=4 star construction correctly demonstrates unbounded
  qualified different-root overlap, while only the active signature count
  is bounded. Actual-cover qualifications and the r=0 ordinary-cycle
  nonvacuity case are included.
- §9 keeps the +5–8 graph's changed r=23 counts for B/C and r=24 for D,
  justifies the degree identity by the actual weak-neighbor condition,
  treats all marked W values as complete, and distinguishes the analytic
  all-N proof from the named numerical execution. The nonadjacent edge 58
  is not counted as a selected inverse block. The seven-root direct-residual
  obstruction and actual strictly positive withdrawal are both retained.
- §11's induced C5 and q=2 residual C8 are actual legal source data. The
  text correctly describes failure of applicability of this three-root
  rule, without claiming a deficient cut or main-conjecture counterexample.

The theorem continues to concern the specified auxiliary source union. It
does not certify the old uniform seven-root algorithm, arbitrary F, the
remaining negative source classes, or the unrestricted permanent inequality.

## Reported numerical evidence versus this review

I did not rerun the fresh verifier's N=56 inverse enumeration and do not
claim its inverse counts as my independently regenerated data. Equations
(45.22)–(45.24) are the reported empirical results of that separate execution.
As a transcription/consistency check I did execute exact rational arithmetic
on those displayed numbers. All of the following passed with exit 0:

`1-H=S0+SW`, both `lambda=1-1/(3H_pool)` identities,
`Delta=4*lambda_B/788+2*lambda_D/784`, and the displayed final slack.

The same arithmetic confirms the strict analytic lower bound for Delta,
`Delta<=1/196`, and `S0-Delta>=5/196` at N=56. This check validates internal
fraction consistency; it is not a second complete-column enumeration.

## Formalization and observed retained execution

I read `Narayanan45RowRestoration.lean`, SHA256
`685751d564150a2a6ec107f55acacf58e20164bbbd8cc98a0fcf0a72dd65ec19`.
Its actual theorem has disjoint pool/repair finite sets of equal positive
cardinality, nonnegative old row f, constant pool weight c, and bounded
withdrawal fractions. It defines the finite loss and repair increment and
proves the cap, removed/added mass identity, complete edge updates,
nonnegativity and preservation of the sum over the entire finite target
type. The conclusion is not assumed as a premise. Applying c=beta/W and
establishing legal graph sets are external mathematical steps, as §10 states.
It does not formalize the full graph/support/selector theorem or the optional
a>d twin recipe. The manuscript's formalization description is accurate.

The retained `local_validation/execution.json` and stdout record seven actual
zero-exit steps: three-target Lake build, notation check, three axiom commands
and two gates. The build stdout says success (6,418 jobs) and contains
module-system warnings; it is not warning-free. The axiom outputs contain
11 original, 12 R44 and 1 R45 declarations, with 23+1 exact gate successes.
The saved individual source compilation and axiom check also bind to the
same new Lean source hash. These are inspected execution records; I did
not independently rerun Lean or initiate/verify a new ROUND45 remote CI run
in this integration review. The manuscript appropriately leaves actual
execution/CI status to its evidence index rather than inferring it from
source inspection.

Direct hashes confirm `Main.lean`, `Narayanan01.lean` and
`Narayanan44RootWord.lean` remain at their previously verified values:
`97c41d8e7796901625fdc3861a4ef481d466f51ad61a018db3839b51938bc6f7`,
`7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`,
and `8add3c2e212541d4a206eacb403c00dee5d9bd16ee964d9f08f989fcc7df7de8`.

## Honest retention of the reviewer's diagnostic execution

The prior control's first-run stdout and exit 0 were observed in the tool
transcript, but I had not saved that original stdout as a separate artifact.
I have not reconstructed or relabeled a transcript as an old raw log.
Under root's explicit authorization, I reran the unchanged independent
control once to retain a new real execution at
`2026-12-04T05:42:58.699710+00:00` (UTC).

The raw new stdout, empty stderr and status metadata are in
`r45_independent_control_retained_rerun/`. The new execution returned **0**;
all assertions passed, including the 284 necessary active matching
structures and the named actual q=8 row with K=2,W=13/6. It is the same
bounded diagnostic scope described in the earlier review, not a graph-order
sweep or a program that parses/proves the integrated manuscript.

| Retained artifact | SHA256 |
| --- | --- |
| unchanged `r45_independent_review_control.py` | `0d31be9327554f3e8f499fa9ace44e5edc9867a7c8e8fdb5aae1aa32112d36e9` |
| new `execution.json` | `47052aa04788e2f13962d32dfe05d16e1a276618d78d32f0c0620d33c57e09f0` |
| new `stdout.json` (2,087 bytes) | `9d135b9dc27a17df159bbd137171c486e81a76d82d0c0d3dccd4b9d3a011cd98` |
| new `stderr.txt` (0 bytes) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

The execution metadata records its real command, working directory, source
hash, timestamps, return code and integrated manuscript hash. The stdout's
older draft hashes remain literal outputs of the unchanged diagnostic; they
have not been substituted with the integrated manuscript hash.

## Final portability-only repair of the reusable control

Before publication, the two optional sibling-draft SHA256 reads at the end
of the control were made conditional on `is_file()`. If a superseded draft
is not supplied, its output field is now JSON null. These are the only two
changed source lines; no mathematical calculation, assertion or input graph
was changed. `r45_control_portability_provenance.json` contains the exact
two-line diff and the old/new source hashes. Reversing that exact plumbing
change recovers the previously executed source hash.

The final reusable control has SHA256
`711a37f14401d60216a958e11899f46bde3f76347a1e17a4b066de845a8129e4`.
It was copied into `r45_independent_control_portable_run/`, a separate
directory containing neither sibling draft, and actually executed once.
The observed exit was **0**, stderr was empty, and both optional draft hash
fields were null. Every mathematical stdout field exactly matches the
earlier retained run. This run tests portability of the same diagnostic;
it adds no graph-order sweep or new mathematical diagnostic scope.

The new execution record has SHA256
`e7a550ebb240bcf9fa88af4f1af027f49c973cef567b45e53f1d036d50562b0a`;
the direct 1,963-byte stdout has SHA256
`3e80bfbad3403846e00ffb3a2db0212b1efc417b8625b601c15e723e24e9db90`.
All three raw files in `r45_independent_control_retained_rerun/` were
hash-checked unchanged. Their earlier source hash and execution provenance
remain as originally recorded. The reviewed manuscript hash and mathematical
verdict at the start of this report are unchanged.
