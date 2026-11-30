# Evidence for the Q O-M12 value-one continuation

Main acceptance: [O-M12 review](../CRIM4_Q_O_M12_REVIEW.md).
Accepted mathematical input:
30f25b37b1f39a9080e8f2e5ce915bb01853c821.

## Reading and reproducing the evidence

The authoritative mathematical manuscripts are under research/.
Their accepted hashes are recorded in the main review and in the
acceptance gate. Copies inside sealed independent packages are preserved
input snapshots, not additional accepted mathematical inputs. The Reviewer and fresh Verifier have separate
implementations, reports, actual execution records and relative
SHA256SUMS files.

The fresh Verifier's report supplies the explicit portable command
using --repo, --proof-dir and --output-dir. Old mathematical inputs
always come from git show at the fixed commit; a later HEAD never
replaces that fixed mathematical input. Use a new output directory outside
the input repository. publication_replay/ contains the actual run
from the final repository paths, with unchanged verifier bytes.

From the repository root, check the complete assembled package with:

    sha256sum -c audit/q_om12_reply/SHA256SUMS

This manifest excludes itself. It binds the evidence map, reports,
scripts, historical runs, preserved input hashes, all three frozen
mathematical files and the current navigation files. It does not
pretend to know the subsequent commit's own identifier.

## Artifact roles

| Path | Role |
|---|---|
| author/left/ | Author's single-support proof bookkeeping, real run and v1/v2 history |
| author/right/ | Author's two-support bookkeeping and real run |
| author/main/ | Main-author bookkeeping, two real failed text-guard runs and final successful run |
| reviewer/ | Separate Reviewer source contracts, independent code, decisions and actual runs |
| verifier/ | Fresh-context independent verification, report, implementation and actual run |
| acceptance_gate.json | Root acceptance bound to exact independent final reports and manuscript hashes |
| remote_incremental.json, remote_prepublication.json | Actual read-only GitHub and accessible Gmail observations |
| navigation_postassembly.md | Independent review of final navigation, links, scope and preserved history |
| publication_replay/, publication_checks.json | Actual unchanged independent verifier replay from final paths and assembly identities |
| staging_checks.json | Actual formatting check output, with frozen evidence whitespace retained when present |
| EVIDENCE_MAP.json, SHA256SUMS | Role/path bindings and final artifact hashes |

Original author delivery manifests describe their original source
directory layouts. The evidence map sends their accepted manuscripts
to the single research/ copy; use the global manifest to check the
assembled repository layout. An archived older draft is historical
evidence and is not an additional accepted mathematical input.

## Honest execution history

The main author's first two actual runs failed at source-text scope
guards. Their original executed script/helper bytes, UTC timestamps,
argv, exit and raw outputs remain present. The final version reads
the correctly anchored old section and compares its actual residual
table. No mathematical manuscript was changed to fit these guards.

The left author's v1-to-v2 change replaces two prose punctuation
artifacts only. v1 had no manuscript-bound author execution;
its archive and revision record do not fabricate one.

Independent verdicts do not rely on any author run. No SG evaluator,
recursive game tree, parameter sweep, old mathematical test or CI
was executed in this continuation.

## Exact accepted scope

For every odd d>=3, V12=(2,1,0,0,1,d,1,1) has value one, closing
O's local M12 and reducing the noncentral list from four to
D2,D8,M89. General pointwise O conditions still include the central
child, giving four; at d=3 actual O1 removes it, leaving three.
Larger d retains the strict smaller-O premise.

The four complete new tables have 48 operations, 34 within-table
distinct rows and 137 exact pair equations, with 34 full-domain
word identities and four mex proofs. Supplemental checks of old
context have separate counts.

Original-parent counts remain 13/18 for odd d>=5 and 12/18 at
d=3. O=2, original D4, original-parent equality, general Q=3 and
the staircase formula remain open. Only Q is being continued.
