# R53 final mathematical integration and portable-control review

## Verdict and exact manuscript

**APPROVE the mathematical integration through section 13. No unresolved
P0 or P1 integration defect was found.** The approved manuscript is
`research/NARAYANAN_01_ROUND53.md`, SHA256
`2588477fc6c326c54b56e3afce2ab5cf46853a1efc20c7fb3b2fe0a227780c78`.
Its exact bytes are preserved as `manuscript_final_reviewed.md`.

Both the first submitted integration hash
`b0986ab18654915d276848e57990219761d0057157eb0b13528e1f60ffe7ad94`
and the final hash were verified before reading. The final change corrects
an introductory P2 description: the text now expressly acknowledges the
approved uniform 77/85 addition instead of saying that only certification
wording changed. The exact follow-up diff is retained.

This is mathematical integration and replay review. It does not certify
an R53 Lean implementation, fresh kernel verification, or any remote-CI
run. The current manuscript makes no such R53 execution claim. Later
execution-status additions need their own source/output/evidence binding;
the approved mathematical body must remain identifiable by these bytes.

## 1. The one-core theorem is faithfully integrated

Mechanical section comparisons establish:

- Sections 2, 3, 4, 5 and 8 are byte-identical to the independently approved
  V1 draft, including all triangle K/W/J formulas, original gates, complete
  pool lists, one combined loss, actual exit policies, receiving-column
  inventories and the every-even-e positive-loss witness.
- Section 1 has the same body, with a certification heading change only.
- Section 6 differs only by the uniform 77/85 comparison already approved
  in the exact public specification. The difference factor and denominator
  are unchanged from that approved identity. It gives a genuine uniform
  real-parameter consequence, not a finite-length extrapolation.
- Section 7 differs only by the reviewed proposal-to-result wording. Its
  physical receiver signatures, complete H/S0/SK/SW accounting and existing
  source-union compatibility remain intact.

Theorem 53.1 retains exactly one core vertex on the C4, one actual even
circle e>=28, every actual original induced support and every actual tour
and direction in that domain. It keeps every original-K-qualified R21
row, complete W and the one simultaneous physical table. The R51 and both
R52 domains are retained under their original scopes. The theorem is not
expanded to arbitrary C4 core patterns or to the main conjecture.

## 2. The all-core qualification lemma and its limits are integrated

The fixed-core incidence proof and the complete unbounded K-exclusion
case split in sections 11.2 and 11.3 are byte-identical, apart from their
section headings, to the approved classification proposal. Its seven
triangles, all external endpoint sets and the b=4/b>=5/m>=4 distinctions
are preserved. The positional list retains all nine cells and its explicit
warning that positions do not themselves establish existence, legality
or qualification.

The previously reported P2 shorthand is repaired in the actual integrated
table: k=0 cites the R52 ordinary-C4 theorem with e>=30; the completed k=1
cells explicitly have e>=28. The table separately states that the
positional classification itself has no such threshold restriction.
This is the agreed treatment, now checked in the actual final manuscript.

Theorem 53.2 is correctly stated as a **pool-specific** original-K
exclusion. It does not remove all-core short directions from other
receivers, discard unchanged physical short baseline, certify a complete
long-only profile or assert empty full columns. The three remaining
potentially qualified short cells, (2,0,2), (2,1,1) and (3,1,2), remain
open subject to actual legality and original qualification. Shorter e and
other uncovered multiple-short profiles also remain open.

The revised frontier and preserved-route section correctly require a
complete shared-column deficit before claiming the need for an R36 relay.
They do not infer a deficient unrestricted Hall cut from failure of a
particular bound. The optional backup domain is explicitly unused and
uncertified. No new success is claimed for those routes.

## 3. Evidence wording agrees with the actual records

The independent named control has three complete physical receivers,
with 64 formal directions each. Its A receiver has 40 legal and qualified
directions, two arrivals and increment 1/14. Its B receiver has 64 legal
and qualified directions, short baseline 9/28 and increment 1/9. Its long
receiver has 64 legal and qualified directions, short baseline 5/18 and
**26** arriving modified directions totaling 5023/1752192. These are the
reviewer's original exact outputs, not the drafter's self-report.

The drafter's separate named control uses a different long receiver. Its
saved scientific output actually reports short baseline 16/63, two arriving
directions and increment 1/4455, as the manuscript says. The portable replay
below re-executed that control and reproduced its complete ledger bytes.
Its two-arrival result is not substituted for the independent 26-arrival
column, and replaying it is not relabeled as a new independent proof.

The issue audit summary matches the fresh raw snapshots and the accepted
ROUND26 correction. It retains the unknown historical notation-loss cause.
The initial failed issue-checker attempt is transparently described as the
local workflow-parser mismatch that the preserved traceback shows. No
existing failed evidence was overwritten.

The original target remains per(I+Adj(G))>=H(G), with directed Hamilton
vertex permutations, reversal distinct and no closing-edge condition.
The main arbitrary-n conjecture remains explicitly OPEN. No inference from
the named finite controls is used as the unbounded proof.

## 4. Portable replay: static inspection and actual independent execution

Reviewed driver: `audit/narayanan01/round53/reproduce_controls.py`, SHA256
`3f2babb99246b83cfb9a5c250d96bc7c229f4e4d8360b751cea09715c6e05d02`.
The hash was checked before reading the driver.

The driver pins ten input files: the immutable mathematical drafts,
independent and drafter checkers, exact expected scientific outputs and the
drafter's full expected ledger. It checks their hashes before constructing
a fixture. The output directory must be newly created. It copies only the
needed checker/source files into an isolated fixture and checks each
copied hash. The original sources and checker files are not edited.

All three controls are run as actual subprocesses with captured stdout,
stderr, exit code and script hash. Acceptance requires exit zero and
byte-identical scientific stdout. The drafter control must additionally
reproduce its full ledger exactly. A mismatch stops the accepted path.
The verifier's own fixed-core control retains the original classification
draft hash; the small graph control retains its exact reviewed draft hash.

The reviewer executed the driver directly:

    python3 audit/narayanan01/round53/reproduce_controls.py --output audit/narayanan01/round53/issue_review/draft_review/integration_review/replay_execution001

The process exited zero. All three subprocesses exited zero with empty
stderr and byte-identical scientific results:

| Replayed control | Observed scientific stdout SHA256 |
| --- | --- |
| Independent e=28 complete columns | `2ecc2c58b7b9ac7a2456c348f13afb0b411125d4c34f565f4b178b1bd8633ce5` |
| Drafter e=28 complete columns | `240a5afdac96b88882bd77c456f17b721e645c71a06c41ca3f33134ab66c8a07` |
| Independent fixed twelve-core incidence | `fe5797beb787107f5fdb6a252fb813edd75a7cdf9db41ef695312f007b96e125` |

The drafter's full ledger also reproduced its pinned hash
`e0c133bc85835e0d50d6239eda345e61ba4548656a936ac3c41f24435747ea67`.
After execution, this reviewer independently recomputed all ten original
input hashes and the copied checker hashes; they remained unchanged.

The actual replay receipt has SHA256
`9bd6ce2c4786f6eb969124e90ca92129e32354ade58b7e25c7798a6c7baf7365`.
The receipt, fresh fixture, stdout/stderr files and full drafter ledger
are retained under `replay_execution001/`. This replays one named e=28
family with the recorded different receiver choices and one fixed core.
It varies neither graph order nor long-circle length and is not a hidden
holdout or a new unbounded theorem.

## 5. Integrity and handoff boundary

The earlier issue, V1 mathematical, supplementary and public-specification
seals were recomputed successfully: 35, 9, 11 and 12 files respectively.
No previous review artifact was changed. `integration_and_replay_checks.json`
records these seal checks, the exact section comparisons, the current
threshold wording, the actual replay exit and all expected-output hashes.
`classification_body_identity.json` records the separately compared
fixed-core proof and original-gate exclusion bodies.

This approval makes the current mathematical integration reviewable at its
exact hash. It does not shorten the already approved nine-definition/five-
theorem public contract, grade an implementation or replace the separate
fresh formal verifier's freeze and execution. Any future Lean or remote-CI
section must preserve these mathematical claims and state only what its
own exact execution receipts establish.
