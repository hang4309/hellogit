# Reproducing the independent R52 reviews

All reviewer writes are under this directory. The reports bind different
immutable inputs and should not be rerun against later production text
while silently replacing their expected hashes.

| Check | Required input |
| --- | --- |
| `independent_checks.py` | Initial git head fccb4745e281890f633c8ed183102ac2fa7dbec9, the supplied R52 intake JSON files, and this review directory |
| `check_r52_draft001.py` | The first reviewed manuscript, hash c79cb2e6e9b9e72b37ff7e812dab53c24fcdc3c4ed8ec681261d971a28ae0294, at `research/NARAYANAN_01_ROUND52.md` |
| `check_public_spec001.py` | The approved V1 public spec, hash ce8208b8da546b77b2dbc6425d03e62eb7b0b6d80cfbd2d494289e9b9a0e2b8d, at `audit/narayanan01/round52/public_spec.md` |
| `check_public_spec002.py` | The approved V2 public spec, hash 4bd8c7f1f1496bde432d8db43a9b3bcfaba60f415a91a4688b85ee5f55b718cc, at that same spec path |
| `check_two_circle_v2.py` | The immutable second mathematical draft in `mixed_geometry/DRAFT_ORDINARY_C4_ONE_LONG_V2.md`, hash 138302fd6db6e0e6edce3777cdc936293b8b340f40dfc56b3e9cc606f296767a |

Use an isolated temporary checkout or fixture with the same relative
directory layout. For the first mathematical draft, copy the preserved
`checkpoint/manuscript_reviewed.md` into the fixture's research path.
For spec V1 use the preserved `spec_versions/public_spec_v1.md`. Do not
replace current production files merely to replay an old review.

Run each script with Python 3 from the fixture's repository root. The
two-circle check imports only the earlier reviewer's graph helper
`check_r52_draft001.py`, whose exact source hash is recorded in its
execution receipt. It does not import author computations or stored
ledgers. No external Python package is required.

The issue check intentionally fails if a frozen input changed. Root's
later ROUND17/ROUND18 corrections are accepted separately in
`historical_corrections_followup.json`; they do not erase the original
counterexample or alter `SOURCE_SHA256SUMS.txt`.

The old `notation_lint.stdout.json` describes the actual file inventory at
that execution. A later lint may scan more newly added documents and
therefore have a different file count without contradicting the record.

No local Lean compile is claimed by these Python checks. The formal
verifier has its own frozen typed contracts, source builds, axiom checks,
execution receipts and exact source binding.
