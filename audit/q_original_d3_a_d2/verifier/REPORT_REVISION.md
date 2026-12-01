# Report wording revision v1 to v2

Revision recorded in UTC: `2026-12-01T01:01:30.277181+00:00`.

The root assembler identified one wording ambiguity in the already frozen
Fresh Verifier report. After F's D1 operation the initial coordinate becomes
zero and is followed by three existing zero coordinates. Thus four leading
zeros are removed in total.

This is a documentation-only revision. The exact single replacement in
`FRESH_VERIFIER_REPORT.md`, Section 2, is:

- Before: “with all three newly leading zeros removed.”
- After: “with the decremented initial zero and the following three zeros removed.”

Only this phrase and its line wrapping changed. The report's mathematical
conclusions, severity classification, scope and execution claims did not
change. No mathematical checker was rerun. The original `run_001` remains
the sole Verifier mathematical execution of this checker version.

## Preserved originals and current report

| Artifact | SHA-256 |
|---|---|
| `report_history/FRESH_VERIFIER_REPORT.v1.md` — original frozen report bytes | `25d4d2a86a57f23aa31d2e4f2554ab031e0e4041f9296765d913d299494c45fc` |
| `report_history/SHA256SUMS.v1` — original frozen manifest bytes | `291649087edd592d184ebcee98848ac4de5487c5c4e5ddbfa2a85be47a6cc04f` |
| `FRESH_VERIFIER_REPORT.md` — current wording-revised report | `1b89d24bcb3daa785910339698fcac0cc72d7a60517f081ed15b7bea02c70633` |

The historical manifest is retained byte-for-byte. Its report entry refers
to the pre-revision report, now archived as
`report_history/FRESH_VERIFIER_REPORT.v1.md`; it is not a manifest for the
revised tree. The current root `SHA256SUMS` binds the current report,
original archives, this traceability note, and all other delivery files.

## Unchanged execution evidence

All 17 other original manifest-listed files were rehashed and
matched their previously frozen SHA-256 values. This includes `verify_f.py`,
`run_frozen_f.py`, every `run_001` artifact, all five pinned input snapshots,
and `REPLAY.md`. These were byte-integrity checks, not a new mathematical
execution.

- Unchanged checker: `b149e85d7d6cc1e8fb00c3b81ee45b2ba14f2d55db089bd176c9605131cb8a17`.
- Unchanged recorder: `d21d6356afe0c29a232e964cd814c27905ac0e2f87b9e8b959ac19cf50dd931a`.
- Unchanged evidence: `b56c260d559aa7ed489edbc68c2e98fa23f69e86c0ea25accb08014af864184e`.
- Unchanged execution record: `7d4326070a78637de08ee24f90eeb4bbae8a1edc56aea1e840c7675a67e9383d`.
