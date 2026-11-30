# Review of root HANDOFF D7 synchronization

## Decision

**APPROVE** the exact candidate
`/workspace/scratch/ed9e1de5dec9/m12_publication/HANDOFF_d7_sync.md`,
SHA-256 `5fab72ec215f3029ba53ce2bfd60f6cd94807f04fb2c61e7b89b75ed1d48fa2a`.

The hash matched before the file was read. This is a publication/continuation
review, not a re-execution of the accepted D7 mathematics.

The diff from the already reviewed template at input HEAD
`e3bf7bd655826ed87601ad3cf81e2b456bc33f2b` is restricted to:

* replacing the mathematical-commit placeholders with the actual e3 commit;
* disclosing the missing earlier root HANDOFF publication;
* selecting the user's M12 support candidate as the next task;
* recording the already-corrected Q-scope public document issues and current
  external-status observations provided by the coordinator.

The complete candidate was read. It continues to use even `c>=4` for the
accepted interface/central theorem, odd `d>=5` for D7, and explicitly keeps
the `d=3` exception. It states nine open original-parent obligations and lists
them accurately. It rejects the old `I_d=1` candidate. The proposed M12 support
`G(2,1^4,d)=1` is explicitly unproved at this correction stage. No parent
SG equality, general Q theorem, or staircase theorem is promoted.

A newly executed byte/domain check completed with process exit 0 and observed:

```json
{
  "sha256": "5fab72ec215f3029ba53ce2bfd60f6cd94807f04fb2c61e7b89b75ed1d48fa2a",
  "tail_bytes": 17004,
  "tail_sha256": "a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45",
  "placeholders": 0,
  "accepted_D7_domain": "odd d>=5",
  "d3_exception_retained": true,
  "M12_status": "candidate, unproved",
  "open_obligation_count": 9
}
```

The historical tail was compared byte for byte with the actual input HEAD,
not merely with its quoted checksum. Its 17,004-byte identity is preserved.

**P0: none. P1: none in this candidate.** Publishing these exact bytes closes
the inherited root-continuation P1 documented in `INHERITED_AUDIT_REPORT.md`.
The wider public issues are not declared globally resolved: only their
research-branch Q portions were checked. `main`, Lean CI, and other research
lines remain outside this review.
