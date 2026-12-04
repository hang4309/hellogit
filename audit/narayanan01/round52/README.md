# Round 52: actual short and mixed even-cover evidence

Research branch: `narayanan-01-20261201`. Fixed graph: EXACT R50+x,
with x adjacent to core vertices 0,5,10, the ordinary clique joined
to all twelve core vertices, and the four original single-bridge
C5 satellites. The arbitrary-n symmetric 0/1 Narayanan conjecture
remains **OPEN**. Neither auxiliary theorem below is the main conjecture.

Read [the manuscript](../../../research/NARAYANAN_01_ROUND52.md) and
[current HANDOFF](../../../HANDOFF.md) before resuming. The manuscript's
section 16, not its historical checkpoint section 9, is the live frontier.

## 1. Two strict analytical results

| Result | Exact added source domain | Complete receiver accounting |
| --- | --- | --- |
| Theorem 52.1 | Original R25 core-C5 support; one actual C4, four actual even circles each length >=190; all partitions, tours and directions | Actual short pool inverses fail ORIGINAL K<7/8. Every remaining qualified long direction keeps its complete W. Ordinary-root repairs fit its raw beta surplus after all affected directions are combined. Unchanged short inverse directions stay in the same physical column. Full H,S0,SK,SW and positive margin >=77/116820. |
| Theorem 52.2 | Any actual original core support; one C4 wholly inside the ordinary clique and one actual even circle e>=30; all partitions, tours and directions | Short losses each combine all at most four actual pool edges. At most two affected directions share one set of four actual missing slots at a core-root receiver. Long repairs use ordinary roots and retain the exact eight-direction short baseline 2/(3m). The full two-part normalization reserve pays all arriving repairs together; at e=30 the complete bound is 151/153. |

Both domains fail the R51 long-circle hypotheses and are not deductions
from its empty-pool test. Their explicit witness families have genuine
ORIGINAL-K-qualified positive old pool loss for every allowed even length.
They join the full R51 section 14.3 domain and ALL originally qualified
R21 source rows in one simultaneous legal table. Circle multisets and
matching size are physical invariants; no type receives a private column.

For 30<=e<38, the second result uses actual short SW together with long
SW. It does not assert that the coarse repaired long edge is individually
at most its raw beta. Every unchanged inverse retains its own original
complete W and original physical column.

## 2. Early checkpoint and actual starting revision

The actual initial HEAD was
`fccb4745e281890f633c8ed183102ac2fa7dbec9`.
R51 proof `9882c517fb5946e292169329d423a19a77a038b0` and successful
exact-SHA CI `47335992747` were read directly, without redoing R51.
See [intake](intake/) and [independent contract intake](contract_intake/).

The first strict theorem was published BEFORE the wider theorem and
formal implementation, at
[2992c94715d74d5e49a5c6c27bec47fa45407da3](https://github.com/hang4309/open-math-research/commit/2992c94715d74d5e49a5c6c27bec47fa45407da3).
The [publication receipt](checkpoint_publication.json) records the
expected-parent, non-forced update and independent Git fetch/tree equality.
All eight inherited push workflows succeeded on that exact commit:
[direct response](checkpoint_ci_final.json),
[independent parsed inventory](issue_review/final_integration/checkpoint_ci_check.json).
No R52 contract workflow existed at that checkpoint.

The [checkpoint mathematical snapshot](checkpoint/manuscript_reviewed.md)
remains frozen, including its original bytes. The full continuation was
published and independently read back at
[530a82b48136f43f23b06a7609581c7463691c38](https://github.com/hang4309/open-math-research/commit/530a82b48136f43f23b06a7609581c7463691c38).
The [proof publication receipt](proof_publication.json) binds its parent,
exact tree, independently fetched bytes and module API readback. All
NINE push workflows succeeded on that exact proof SHA, including the new
R52 [run 47346969354](https://github.com/hang4309/open-math-research/actions/runs/47346969354),
job 145089091872. See [raw final CI response](proof_ci_final.json) and
[parsed exact workflow inventory](proof_ci_summary.json). The independent
exact-input and raw-log/artifact review is preserved in
[remote_530a82b4](remote_ci_review/remote_530a82b4/).

The evidence-only continuation preserves the reviewed full manuscript
SHA256 `159842aa7cb14d77607d277ecddff4514cbad5e72590c6ccdcee919a97bfee9d`,
new Lean source, frozen contracts and both execution drivers unchanged.

## 3. Independent mathematical review and finite controls

- [First-theorem review](issue_review/R52_DRAFT001_REVIEW.md), with one
  N=190 actual receiver and its 1,528 distinct qualified old directions.
- [Second-theorem V2 review](issue_review/TWO_CIRCLE_V2_REVIEW.md), with
  one e=38 graph and both a core-root and an ordinary-root receiver.
- [Final analytical integration and workflow review](issue_review/final_integration/REVIEW.md).
- [Exact first receiver ledger](issue_review/r52_draft001.stdout.json)
  and [exact two-circle ledgers](issue_review/two_circle_v2.stdout.json),
  retaining per-direction K,W, complete H,S0,SK,SW and every increment.
- [Portable replay](reproduce_controls.py) and [actual root replay](control_replay/).
  The independent reviewer also executed a fresh replay under
  [final_integration/replay_execution_001](issue_review/final_integration/replay_execution_001/).

These are TWO named graphs and THREE physical columns. Both independent
scientific outputs reproduce byte for byte. This is finite control
evidence, separate from the unbounded analytical proofs. No wider graph
enumeration is used as a replacement for the length-parametric arguments.

## 4. Precisely scoped Lean verification

The approved [public specification](public_spec.md), SHA256
`4bd8c7f1f1496bde432d8db43a9b3bcfaba60f415a91a4688b85ee5f55b718cc`,
has eleven definitions and twelve finite/algebraic theorem contracts.
The separate verifier froze independent definitions, complete typed
wrappers and the 57-name axiom gate BEFORE the implementation existed;
see [freeze receipt](formal_contract/freeze_receipt.json).

The delivered [implementation](../../../Narayanan52MixedProfiles.lean)
has SHA256
`d0a373550abae8ba446235d80c060743d1608089fe520e28d826d4efda21450c`.
The [independent local execution report](formal_contract/VERIFICATION_REPORT.md)
and [summary](formal_contract/verification_summary.json) record five
fresh compilations: R50, R51, R52, independent definitions, and the
original frozen contract. All returned zero, all stderr files were
empty, and all original wrappers compiled unchanged. No adapter was used.

Actual output prints all 22 definition bodies, 57 declaration types
and 57 closures. The entire axiom union is exactly `propext`,
`Classical.choice`, `Quot.sound`. The source snapshots, commands,
return codes and output hashes are retained under
[verification_runs/attempt01](formal_contract/verification_runs/attempt01/).
The [portable runner](run_ci.py) discards inherited project LEAN_PATH,
uses new project objects, verifies all nine pinned package revisions,
and runs the original frozen gate on actual compiler stdout.

This formalizes complete finite-weight ledgers and unbounded real
parameter inequalities, including the full e>=30 column inequality.
The graph, I-operation legality, original K classification, identity
of actual source directions, and full physical-column completeness
remain analytical. `Narayanan01.Conjecture` is not proved by this module.

The local receipt's checkout base `2992c947` does NOT contain the new
module; this is a source-hash-bound local verdict. The later successful
R52 remote run is bound separately to actual proof SHA `530a82b4`,
with its source readbacks, original job log and artifact evidence in
[the independent remote audit](remote_ci_review/remote_530a82b4/REPORT.md).

That audit actually downloaded artifact **15848535765**, 65,632 bytes,
SHA256 `73d7fc42d6a24f594d3238553d831cf4b2e33f58cfde6eb6463b60b6632e7dbb`,
matching both API digest and the job's upload log. All 48 members have
safe relative paths. All 28 binding/integrity/execution checks passed,
including five actual fresh compile commands, the original frozen
wrappers, all 57 closures, complete type/definition prints, pinned
package revisions and project-cache exclusion. The actual remote
contract stdout has the same SHA256 as the independent local stdout.
Both fixed scientific outputs are byte-identical to the exact-SHA
published expected outputs. This audit runs the frozen output parser;
it does not rerun Lean or enlarge the graph controls. Download transport
secrets are not retained in public evidence.

## 5. Issue audit and verified historical corrections

Fresh issue #20--27 bodies, embedded addenda, complete comments and
new-issue search were directly retrieved; the initial snapshot has
zero comments on all eight and #27 as latest. See
[independent issue review](issue_review/ISSUE_REVIEW.md),
[reproduction guide](issue_review/REPRODUCE.md), and
[correction follow-up](issue_review/historical_corrections_followup.json).
The [later full refresh](remote_ci_review/intake_refresh/comparison.json)
confirmed all eight bodies/addenda and complete comments unchanged,
all 22 repository issues returned with no newer issue, and identical
main/CRIM/PR5 state.

Only two confirmed leftover defects were changed: ROUND18 section 3.1
assigned the wrong mixed-P C-inverse estimate and K=0; its e=18 witness
actually has r=4, K=39/61 and Gamma=5119/7625<1. The corrected original
Gamma bound preserves nonqualification. ROUND17 section 2.2 incorrectly
located the mixed C4 wholly in S; the corrected at-most-four-positions
argument preserves its numerical bound. Frozen old evidence remains
unchanged. The precise historical notation-loss cause is unknown;
the existing explicit-exception lint passes. No issue reply or closure.

## 6. Partial results, failed attempts and boundaries retained

- The [earlier e>=38 draft](mixed_geometry/DRAFT_ORDINARY_C4_ONE_LONG.md)
  is retained beside the [approved e>=30 V2](mixed_geometry/DRAFT_ORDINARY_C4_ONE_LONG_V2.md).
  The weaker short-raw-budget estimate is insufficient for part of
  30<=e<38; that does not prove an actual overload or deficient cut.
- [Public-specification V1](spec_versions/public_spec_v1.md) and both
  specification reviews are preserved. The approved final contract
  was frozen before implementation, with no subsequent contract repair.
- The implementer's initial failing R52 compilation (attempt 003), its
  exact source and diagnostics are preserved with the corrected attempt
  004 and inventory attempt 005 in [implementation history](lean_implementation/).
  That history is separate from the verifier's fresh successful run.
- The original direct Git push could not authenticate and made no
  remote change. Publication used a guarded fast-forward Git-data update,
  with its exact tree independently fetched back.
- No actual complete-column failure requiring a relay, necessary R36
  chain, or deficient full-I cut is established.

## 7. First remaining obligation

Prove a complete joint theorem for an actual C4 MEETING THE CORE and
one arbitrarily long remaining circle, with original-K-qualified
positive short pool loss. Its inverse geometry and unchanged short
baseline cannot be replaced by those of the pure ordinary C4. Classify
every affected actual direction, combine its loss once, keep complete
old W on each actual column, and spend shared S0+SK+SW only once.
Only a verified failure of the complete direct budget would justify
seeking original R36 legal relay arcs with explicit capacity/conservation.

Multiple short circles and remaining shorter profiles outside the
proved domains also remain open. Do not redo the closed N>=60 shifted-root
family, R51 long/empty domains, C6/S_e receiver, or these two R52 domains.
Main, CRIM and Draft PR #5 are outside this round's write scope.
