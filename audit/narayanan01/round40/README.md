# ROUND40 audit index: occupied inverse-slot supply

Research branch: narayanan-01-20261201.
Actual starting HEAD: c8f93757e0701681de8bf0407746680a8428fd46.
Date: 2026-12-04 (UTC+8).

Main mathematical record:
[ROUND40](../../../research/NARAYANAN_01_ROUND40.md).
Final reviewed main SHA-256:
827c4b43dcb01abb617156dca1a8a3f94e097613284bf73f04974a1180bfe664.

## Results and exact domains

- **Seven occupied channels, explicit donor injection.** The global-port
  graph connects all seven blocks. Every repair root word can be all one
  while all seven inverse-cycle channels have actual qualified positive
  flow. At most two actual directions are marked. Five distinct occupied
  inverse slots per direction supply 15w/52>2w/7 from complete normalization.
  This inserts ALL pure-Hamilton R25 groups with ALL original-qualified
  R21 rows. New mixed/split R25 groups on that graph remain excluded.
- **All mixed covers on connected regions.** A separate interface graph
  joins two through five blocks. All actual R25 groups, including mixed
  covers, and all original-qualified R21 rows have a common table.
  Full actual-column bounds are 72/161, 9/14, 144/175 and 90/91.
  Five occupied channels are analytically possible at the r=5 endpoint.
- Both families preserve whole-group direct residual below two and
  genuine K=W=1 collision rows with no legal same-root outside edge.
  No deficient all-legal u=1 cut or main-conjecture proof is claimed.

## Author derivations and named diagnostics

| Artifact | Role and scope |
| --- | --- |
| [CAPACITY_REVIEW.md](CAPACITY_REVIEW.md) | Exact per-actual-slot deficit identity, two marked directions, original-K donor dichotomy, five-to-one occupied-slot assignment, shared region budget |
| [CAPACITY_rational_check.py](CAPACITY_rational_check.py) and [results](CAPACITY_rational_results.json) | Exact rational endpoints and symbolic coefficient identities; no actual-graph verification claim |
| [GLOBAL_PORT_REVIEW.md](GLOBAL_PORT_REVIEW.md) | All-q/all-pure-tour graph/support/selector/row-flow proof; mixed new groups explicitly excluded |
| [GLOBAL_PORT_diagnostic.py](GLOBAL_PORT_diagnostic.py) and [results](GLOBAL_PORT_results.json) | One q28,n223 graph; one pure pool and two named replacement columns, all actual inverses and complete W |
| [INTERFACE_REVIEW.md](INTERFACE_REVIEW.md) | Paired-interface all-cover proof and actual two-occupied-channel witness |
| [INTERFACE_REGION_EXTENSION.md](INTERFACE_REGION_EXTENSION.md) | Analytic r=2 through5 extension with fallback roots; no separate r5 finite execution |
| [INTERFACE_diagnostic.py](INTERFACE_diagnostic.py), [results](INTERFACE_results.json), [execution](INTERFACE_execution.json) | One paired q28 graph, full named inverse inventories, actual six/seven-cycle mixed controls |
| [ROOT_execution_issue_checks.py](ROOT_execution_issue_checks.py) and [record](ROOT_execution_issue_checks.json) | Primary agent's actual author-script re-executions, exact issue controls, frozen/mutable file checks, timestamps and exit codes |

The two author graph programs explicitly adapt the ROUND39 author's
basic canonical-cycle/inverse helpers, without executing that old main.
They are not described as independent code. The fresh programs below
were derived and run without reading or importing author programs.

## Fresh independent verification

| Reviewer artifact | Actual execution and mathematical scope |
| --- | --- |
| [FRESH_GLOBAL_REVIEW.md](FRESH_GLOBAL_REVIEW.md) | Analytic global-port theorem for all q/pure tours; independent one-graph actual-F reconstruction and complete operation enumeration |
| [FRESH_GLOBAL_check.py](FRESH_GLOBAL_check.py), [results](FRESH_GLOBAL_results.json), [execution](FRESH_GLOBAL_execution.json) | q28,n223, 11210 F edges; actual obstructed source; 368 qualified pool directions; seven-channel column with 392 usable/340 qualified directions; ten actual donors; separate nonport control |
| [FRESH_GLOBAL_stdout.txt](FRESH_GLOBAL_stdout.txt), [stderr](FRESH_GLOBAL_stderr.txt), [exit code](FRESH_GLOBAL_exitcode.txt) | Original raw execution output; exit0, empty stderr, actual duration4.324s |
| [FRESH_INTERFACE_REVIEW.md](FRESH_INTERFACE_REVIEW.md) | Analytic paired and r2..5 all-mixed-cover theorem; independent actual two-channel and mixed-cover checks |
| [FRESH_INTERFACE_check.py](FRESH_INTERFACE_check.py), [run wrapper](FRESH_INTERFACE_run.py), [executed source snapshot](FRESH_INTERFACE_SOURCE_RUN_1.py) | Independent actual-F forward/inverse implementation, no author imports |
| [FRESH_INTERFACE_RESULT.json](FRESH_INTERFACE_RESULT.json), [execution](FRESH_INTERFACE_EXECUTION_1.json) | q28,n223,4115 edges (108 new),2518 fully profiled actual rows; mixed C56/C4+C52 controls with270/20 qualified directions; e8 control with368 usable but0qualified |

Both independent mathematical reviews find no remaining P0/P1 defect
within their stated scopes. They are independent agents in this session,
not external peer review or Lean certification. The all-q conclusions
are analytic arguments; finite scripts are not proofs by enumeration.

The author and fresh GLOBAL checks use DIFFERENT valid actual tours and
different allowed donor orderings. They obtain the same main aggregate
counts/weights, but are not represented as the same target identity.
Their nonport controls also differ: author p=(20,21), fresh p=(8,15).
All actual identities are retained in their separate result records.

The independent paired check includes all six qualified directions:
two increased, two unchanged in the mixed channel, and two unchanged
in the second actual positive-flow channel. It does not omit the
unchanged competitors.

## Frozen reviews and exact revisions

1. [REVIEWED_MANUSCRIPT_v1.json](REVIEWED_MANUSCRIPT_v1.json) preserves the
   entire first reviewed manuscript, hash
   2c79cbd740f776c4cd64503974ee75306567184051f637c81f4310f406dbf5f5.
   Fresh review found “every old row has four pool outputs” too broad.
   It was corrected to pool-incident rows; unaffected old rows stay
   unchanged. Both exact replacements are archived.
2. [REVIEWED_MANUSCRIPT_v2.json](REVIEWED_MANUSCRIPT_v2.json) preserves the
   quantifier-corrected manuscript, hash
   9bd3cfe2cfc6036261826a540fc943d170219c0f7cd608cf699646cf384d1f93.
   The primary agent then compared actual GLOBAL target identities and
   made one evidence-only clarification: equal recorded numbers do not
   mean identical actual tours.
3. The final main hash is 827c4b43... above. Exact hash/diff gates:
   [global integration](FRESH_GLOBAL_integration_gate.json),
   [global final diff](FRESH_GLOBAL_final_diff_gate.json),
   [interface integration](FRESH_INTERFACE_INTEGRATION_GATE.json),
   [interface final](FRESH_INTERFACE_FINAL_GATE.json).
   Earlier review reports/gates are retained, not rewritten to hide history.

Both findings are resolved P2 precision issues. Neither changes a
formula, graph theorem or capacity argument. The unaffected-row
qualification is explicit in the main text and current HANDOFF.

## Lossless result formatting and original bytes

The fresh executables produced indented JSON of 13039401 and3173633 bytes.
For publication, only whitespace was compacted to2667051 and666036 bytes.
**No record or field was removed and neither program was rerun or edited.**
The EXACT original execution bytes remain as gzip artifacts:

- [Global original JSON](FRESH_GLOBAL_results.json.execution-original.gz),
  decompressed SHA256 082deae8c35cd05d0e7bf45561f74a8fc88f0e5de77e457ec0ae871d8422ab05.
- [Interface original JSON](FRESH_INTERFACE_RESULT.json.execution-original.gz),
  decompressed SHA256 f8cd51e0727dec588070784694e2aa066d486d7334208f34864993cc088bb7a9.

[RESULT_FORMAT_RECORD.json](RESULT_FORMAT_RECORD.json) records original,
archive and delivered hashes and semantic equality.
The [independent format gate](FRESH_GLOBAL_format_gate.json) verifies them.

The old FRESH_* manifests retain the execution-format result hashes.
Their result entries must therefore be checked against decompressed
original bytes; all their other entries are unchanged. Ordinary
sha256sum -c against the current compact result paths is NOT claimed
to pass those historical manifests.
The current top-level [SHA256SUMS](SHA256SUMS) covers the delivered
compact files AND the original-byte archives. The integrity checker
knows this distinction and validates both layers.

## Reproducibility and limits

From the repository root, current delivery integrity:

~~~text
python -B audit/narayanan01/round40/check_integrity.py
sha256sum -c audit/narayanan01/round40/SHA256SUMS
~~~

Mathematical diagnostics (run in a disposable checkout if preserving
delivered byte hashes is required):

~~~text
python -B audit/narayanan01/round40/GLOBAL_PORT_diagnostic.py
python -B audit/narayanan01/round40/INTERFACE_diagnostic.py
python -B audit/narayanan01/round40/CAPACITY_rational_check.py
python -B audit/narayanan01/round40/FRESH_GLOBAL_check.py
python -B audit/narayanan01/round40/FRESH_INTERFACE_run.py
~~~

Each fresh program regenerates its original execution-format JSON.
The current compact-file manifest is an integrity check of the delivery,
not a requirement to preserve whitespace when rerunning an executable.
The archived actual records state precisely which commands were run,
their inputs, stdout/stderr and exit codes. No graph-order sweep occurred.
The plain staged git diff check reports only preserved diff-context and
end-of-file whitespace, recorded in [DIFF_CHECK_RECORD.json](DIFF_CHECK_RECORD.json).
It is not claimed to exit zero; frozen reviewed bytes are kept unchanged.

## Issues, protected files and first remaining obligation

[ISSUE_AUDIT.md](ISSUE_AUDIT.md) gives the primary agent's item-by-item
checks of #20–#26 bodies, appendices and comments. Initial full text is
in [issues_initial_snapshot.json](issues_initial_snapshot.json).
The [prepublication readback](prepublication_readback.json), at
2026-12-03 22:18:18 UTC (2026-12-04 06:18:18 UTC+8), confirms unchanged
bodies, empty comment collections, latest issue26, unchanged research
base and protected main/CRIM/PR5 state.

First still open: all mixed/split R25 groups on the fully global-port
graph, or general actual replacement columns with too little donor
deficit and no proved shared withdrawal/relay. The region r6/r7 bound
failures are not deficient unrestricted cuts. Keep (36.4) with every
actual source and target once. ArbitraryF, remainingm3,k3, other negative
source families, unhandled residual paths and the main conjecture remain open.

**Lean, Lake and CI were not run.** Neither Lean nor Lake is on PATH.
No compiled R40 theorem is claimed. Main.lean, Narayanan01.lean,
lakefile/workflow files, main, CRIM and Draft PR5 are unchanged.
No issue replies/closures, reset, force push, unrelated issue instruction
execution, or external contact.

