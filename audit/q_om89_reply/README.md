# O-M89 accepted proof evidence

Start with [the aggregate audit](../CRIM4_Q_O_M89_REVIEW.md), then the unchanged
[Reviewer](reviewer/REVIEW_REPORT.md) and
[fresh Verifier](verifier/VERIFICATION_REPORT.md) reports. The three mathematical
manuscripts are stored once, under `research/` in the repository.

- `reviewer/` is the independent reviewer's sealed mathematical run plus its
  separate later navigation review. Its mathematical manifest intentionally
  does not include that navigation report.
- `verifier/` is the fresh-context verifier's exact package. Final acceptance
  binds final script/run_02/result; run_01's missing script version is disclosed.
- `publication_replay/` contains one assembly replay of the unchanged final
  verifier at the final repository paths. It is not another independent review.
- `author/` holds author-only provenance. `author/next_d3/` is explicitly
  unreviewed exploration and closes no additional parent row.
- `recovery/` holds O-D2 recovery evidence and the later actual confirmation
  resolving the historical pending-publication gate.
- `provenance/` holds the frozen navigation manifest and actual external
  snapshots. The initial snapshot copy omits a private Gmail message identifier;
  its original digest and exact transformation are recorded in the copy.
- `acceptance_gate.json` records the exact scope and assembly gate.
- `SHA256SUMS.txt` is relative to the repository root and excludes itself.

## Portable final-verifier replay

With a checkout containing fixed commit
`714b1451054e5e84dd2c3aa5712091d54ca929b8` and the final files, run from its root:

```bash
python audit/q_om89_reply/verifier/verify_om89.py \
  --repo . --proof-dir research --output /tmp/om89-fresh-replay
```

Choose a fresh output directory. The program reads all old source contracts by
`git show` of the fixed commit. It uses Python standard-library symbolic affine
identities and literal DFA transitions, not SG evaluation or a finite parameter
sweep. The expected `verification.json` SHA-256 is
`27a8f31131357c1c81029fd2fd6fdce67229ece5e551dd2dc02d60ac1066b8c1`.

Historical review and author execution records retain their actual original
absolute paths and are not rewritten to pretend execution occurred in this
archive. The fresh final verifier above supports the published flat proof layout.
No review file is itself a remote publication receipt.
