# Main-author execution record for the frozen O-M12 proof

The accepted-input pin for this author's work is
30f25b37b1f39a9080e8f2e5ce915bb01853c821.
The frozen main mathematical manuscript has SHA-256
f4ce591e5120bd3e459fda8f9b11b67abee258d3b7e2d8f3d69ed441a5c8c76c.
This package is author bookkeeping, not an independent verdict.

Three manuscript-bound author runs occurred:

| Actual run | Exit | What happened |
|---|---:|---|
| author_run01 | 1 | The old Section 33 locator used an unanchored heading substring, which also matched a subsection heading, so its subsequent residual-text guard failed. |
| author_run02 | 1 | Anchored headings fixed the first issue; the remaining guard incorrectly expected a contiguous comma-list where the old source has a four-row table. |
| author_run03 | 0 | The corrected guard parses the actual residual table and checks all four literal tuples. All author checks completed, with empty stderr. |

The mathematical manuscript and both companion hashes remained
unchanged through all three runs. Each run captures its actual
script and helper bytes before execution, real UTC start/end,
argv, exit, stdout and stderr. No failed run is removed or
substituted with the successful result. The failures are source-text
parsing errors in this author's harness, not mathematical revisions.

The final actual run measures one complete V12 table: 14 operations,
12 distinct rows, 66 exact affine pair equations, 12 canonical
prefix/seed/EE/suffix identities, eight zero rows, four actual
value-one replies, and one O-to-V12 identification edge.
The main positive conclusion follows from the complete mex
certificate using the precisely bound companion/old contracts.

Portable command, with author_check.py and symbolic.py adjacent:

    python AUTHOR_DIR/author_check.py --repo REPO --proof-dir PROOF_DIR --output-dir NEW_OUTPUT_DIR

PROOF_DIR must contain the three exact frozen manuscripts. The old
mathematical sources are read at the fixed pin. The final code has
SHA-256 259641ba6aa78da2f38bf7980c4498ae7bfe645262b29cc2d429fcc883455f13;
symbolic.py has SHA-256
e31462e91e1e4166653396e7d8ee9a00f17acb5804fab77065b251b4c2d6e71d.

Early named-family exploratory tables are not part of this frozen
delivery manifest or the main proof's denominators. No SG evaluator,
recursive tree, parameter sweep, old checker/certificate or CI
was used. Independent Reviewer and fresh Verifier acceptance is
recorded elsewhere.
