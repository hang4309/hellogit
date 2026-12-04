# R55 publication chain and final evidence boundary

All remote updates below advance only `narayanan-01-20261201`, using
`force=false` and an exact expected-parent lease. Each published tree
was matched to the local committed tree, then checked by API ref/commit
readback and an independent Git fetch. The different local and remote
commit metadata are explicitly recorded; no reset or force push occurred.

| Stage | Exact remote commit | Actual verification |
| --- | --- | --- |
| Initial R54 state | `805145cf9ff3cce775c50da097c60a4ea063ccda` | Prior R54 run 47376656371 and eleven complete workflows checked at intake |
| First strict R55 short result | `4fe7f12de664dc15ae1422a310712b347c5bb684` | Published before the full theorem and new Lean module; eleven inherited workflows succeeded |
| Full R55 proof and frozen contracts | `2fa296ab8ae478be688e4c6cc256fca1aebe87d0` | R55 run 47395558694 succeeded with a verified artifact; total eleven of twelve, with the original R54 Lake-integrity failure retained |
| Compatible full revision | `91ca0f4862ae32de2b759689fcfb43e82996e61e` | All twelve workflows and jobs succeeded; R55 run 47397304941 and R54 run 47397304892 have independently verified full artifacts |

The final evidence seal adds reports, complete API/job/log/ZIP/source
records and current documentation. It leaves the mathematical sources,
production Lean, specifications, frozen checks, workflow, dependencies
and restored Lake configuration identical to the compatible full
revision. Its own SHA is read back only after publication.

## Complete evidence and original failure

* [Full proof readback](full_proof_readback.json).
* [Published source and frozen-evidence scope](published_scope_check.json).
* [Compatibility revision readback](compatibility_readback.json).
* [Independent root platform readback](compatible_platform_readback.json).
* [Remote full artifact review](../remote_ci_review/REMOTE_CI_REVIEW.md).
* [Minimal correction and original cause](../integration_review/COMPATIBILITY_REPAIR.md).
* [Independent correction review](../integration_review/COMPATIBILITY_REVIEW_V2.md).

The original full-proof run is never relabeled twelve-of-twelve. Its
R54 failure was a single Lake-file hash mismatch before compilation.
Both its successful R55 archive and failed R54 archive remain sealed.
The new compatible revision has its own separate successful R54/R55
archives. The correction does not change old frozen evidence or relax
its checker.

## Final source and document checks

`final_checks/receipt.json` records actual successful notation and
selected-prose gates, all 746 entries in six independent evidence
manifests, and direct byte equality of the mathematical/production/
configuration inputs with the successful compatible commit. The new
evidence directory contains the actual ZIP bytes as well as extracted
text and source snapshots. Compiled object files and bytecode caches
are excluded. Temporary signed download URLs are not committed.

The final evidence commit's workflow state is checked separately after
publication. No later commit is assigned an earlier run's status. The
main Narayanan conjecture remains open, and the graph-level auxiliary
source-union theorem remains an analytic proof with the explicitly
bounded formal contract coverage described in the R55 evidence index.
