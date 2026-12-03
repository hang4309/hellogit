# ROUND38 evidence index

Date: 2026-12-04 (UTC+8). Research branch only.
Starting actual HEAD: eabf2d633bbf2084b5e18d83377278a647925631.

The complete primary deliverable is
[ROUND38](../../../research/NARAYANAN_01_ROUND38.md).
The arbitrary-n symmetric 0/1 permanent/Hamilton inequality remains open.

## Proven progress and limits

The exact selective condition uses the full current column load:
delta=(H+h−1)_+<=hA, with 0<=h<=1. Actual outputs and their shared
capacities are proved before old edges are certified movable.
One whole row is normalized and restored once.

There are two analytic unbounded real-graph results.

- One missing u0 join in each of r K8 blocks, including r=B, gives
  positive dense weak traffic that can remain frozen. Every Hamilton
  group's normalized direct residual is nevertheless strictly below two.
- Four missing u0 joins in every K8 give alternating-tour groups in
  which every occupied incoming old edge is weak and dense. Freezing
  all these edges cannot meet the group's two-unit demand. A proved
  safe pair avoiding u0 supplies four actual outside outputs per old
  row, and the full shared-column ledger completes all R21/R25 rows.

All original K gates, complete W normalizations, induced-support
classification, actual directions and even partitions are covered.
Neither a restricted-design deficit nor finite checking is presented
as an unrestricted Hall counterexample. The precise remaining chosen
root-cap condition is (38.35); general all-legal-I Hall remains open.

## Author derivations and actual-F reproductions

| Artifact | Scope |
| --- | --- |
| [SELECTIVE_LEDGER_REVIEW.md](SELECTIVE_LEDGER_REVIEW.md) | Exact delta test; actual legal pattern supplies; shared invalid-block proof; variable insertion and joint root-cap cut; first remaining condition |
| [PERTURBED_K8_REVIEW.md](PERTURBED_K8_REVIEW.md) | One-fault family for all t and all r<=B, all actual tours, all roots, frozen weak-edge repair |
| [MANY_FAULTS_REVIEW.md](MANY_FAULTS_REVIEW.md) | Four-fault family, all-tour K/D/W, real all-weak group deficit, complete repair and unchanged competitors |
| [PERTURBED_focused_diagnostic.py](PERTURBED_focused_diagnostic.py) and [JSON](PERTURBED_focused_diagnostic.json) | Two named n=77 graphs; full actual rows and inverse columns; all nine group roots; split and shared outside checks |
| [MANY_FAULTS_diagnostic.py](MANY_FAULTS_diagnostic.py) and [JSON](MANY_FAULTS_diagnostic.json) | One n=67 graph; fixed local marked-position checks, all seven alternating-group roots and 124 full shared outside columns |
| [PERTURBED_execution_record.json](PERTURBED_execution_record.json), [MANY_FAULTS_EXECUTION.json](MANY_FAULTS_EXECUTION.json) | Actual commands, exits, scope and hashes; missing wall time is not invented |
| [SELECTIVE_LEDGER_DIAGNOSTIC.py](SELECTIVE_LEDGER_DIAGNOSTIC.py) and [output](SELECTIVE_LEDGER_DIAGNOSTIC.txt) | Local shared-cap and inequality controls; not actual-F Hall witnesses |
| [ROOT_symbolic_checks.py](ROOT_symbolic_checks.py) and [JSON](ROOT_symbolic_checks.json) | Primary-agent independent algebraic expansions and the exact t=1 numbers |

The one-fault direct residuals are 24055/15428 and 12315/7714.
The four-fault t=1 group has residual1241/903, deficit565/903.
Author diagnostics count 31 local signatures, including geometry and
weak flags; there are 11 distinct K/D/W triples. The 3,600 local row
records are not 3,600 different theorem cases or graph orders.

The first algebra-script run used SymPy structural expression equality
where algebraic equality was intended. That assertion rejected two
equivalent factorizations. The script now tests their simplified
difference, exits zero, and preserves the same rational identities.
No mathematical result is inferred merely from this diagnostic.

## Independent verification, with revisions visible

[Fresh verification](FRESH_VERIFICATION.md) records the final reviewed
manuscript hashes and scoped verdict.
[FRESH_actual_graph_check.py](FRESH_actual_graph_check.py) is independent
code with no author imports; its [output](FRESH_actual_graph_check.json)
checks actual F, original K, complete I degree/W, full group residual,
actual source directions, pool multiplicity and all unchanged qualified
ancestors at increased columns.

The separate [cap review](FRESH_CAP_REVIEW.md) proves the arbitrary
cyclic-word resource bound and the exact chosen-root cut independently.
Its [diagnostic](FRESH_CAP_DIAGNOSTIC.py) and
[results](FRESH_CAP_RESULTS.json) retain its executed finite word/network
controls. Those controls are ancillary verification, not new source
coverage and not a graph-order search. No further enumeration is needed
for the analytic claims.

The fresh reviewer found two defects in the first combined manuscript:
an omitted 0<=h<=1 premise (P1, graph families unaffected) and an imprecise
description of the 31 local signatures (P2). Both were corrected.
[REVIEWED_MANUSCRIPT_v1.json](REVIEWED_MANUSCRIPT_v1.json) preserves
the initial full text, hash and findings. Final mathematical inputs
are explicitly rehashed by the reviewer. The four-fault report's
post-initial-hash change was only an appended execution-observation
section; the original proof bytes were preserved.

Author reruns, the verifier's independent executions, and their actual
commands and errors are kept in the FRESH files. A successful rerun is
not described as a separate unbounded proof.

## Issues, integrity and publication

The primary agent personally read #20–#26 bodies, appendices and
comments, including the repository collection for new items:
[direct audit](ISSUE_AUDIT.md),
[initial full snapshot](issues_20_26_snapshot.json),
[prepublication readback](prepublication_readback.json).
At both recorded checks the latest item was #26; all seven issues
had zero comments and unchanged bodies. The named
[issue26 recheck](issue26_recheck.json) preserves the old-R21 versus
new-R25 distinction.

[check_integrity.py](check_integrity.py) and
[integrity_checks.json](integrity_checks.json) verify allowed paths,
protected bytes, historical handoff preservation, formatting and local
links. [SHA256SUMS.txt](SHA256SUMS.txt) lists the final deliverable hashes.

**Lean, Lake and CI were not run.** Neither lean nor lake was on PATH.
Narayanan01.lean, Main.lean and existing build/workflow files are unchanged;
issue #20 is not claimed closed. No main, CRIM, Draft PR #5, issue reply
or closure, reset, force-push, or unrelated external contact occurred.
