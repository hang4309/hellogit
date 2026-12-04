# R55 post-publication issue and protected-state refresh

## Result

**No new issue, update, appended audit text or comment was found.**
Fresh direct reads ran from `2026-12-04T18:28:11.976Z` through
`2026-12-04T18:28:20.391Z` (5 December 2026, 02:28:11–02:28:20 at UTC+8).
The observed research HEAD was exactly
`91ca0f4862ae32de2b759689fcfb43e82996e61e`, matching the published head
specified for this final check.

For each of #20 through #28, the complete normalized issue object equals
both its sealed R55 intake and the preceding final refresh. Full bodies,
embedded addenda, all fields and update timestamps are unchanged. All
comments were fetched with the connector's full pagination handling;
all nine complete arrays are empty and all declared comment counts are zero.

The repository issue inventory used `state=all`, updated order, 100 records
per page, page 1. It returned 28 records (23 issues and five PRs), fewer
than the page size. Its maximum number is 28. **Every complete inventory
record**, including records before issue #20, equals the preceding refresh;
the comparison found zero changed records and zero new numbers. The later
inventory also agrees with the nine directly fetched bodies, timestamps and
comment counts.

## Protected state

| Object | Observed value |
| --- | --- |
| main | `f82d7321cad795548e12c22adcfe503092250e91` |
| CRIM branch and PR #5 head | `e9800af1bcff47dffb8afcf181f580f859370f96` |
| PR #5 head branch | `crim4-staircase-sg-20261129` |
| PR #5 base branch/SHA | main at `f82d7321cad795548e12c22adcfe503092250e91` |
| PR #5 state | open, draft, unmerged |
| PR #5 merge commit | null |
| PR #5 updated_at | `2026-12-02T15:21:15Z` |

Every protected field matches the R55 initial read. This agent made no
mutation to a ref, issue, comment, PR, workflow, current manuscript or
previously sealed evidence. There is no new audit allegation requiring a
source correction from this refresh.

## Reproducible evidence

- `raw/`: complete provider responses, with actual per-request start and
  completion timestamps.
- `compare_refresh.py`: deterministic comparison of the captured records;
  verifies full body hashes, entire issue objects, complete comment arrays,
  complete inventory records, protected fields and the expected research SHA.
- `comparison.json`: every field comparison, actual hashes and statuses.
- `comparison.stdout.json` and `comparison.stderr.txt`: actual successful
  execution; exit 0 with empty stderr.

Before comparing, the script reverified both prior seals: the original
repair evidence at manifest SHA256
`e8057c21886a63bf8d9f0701cd20c8bff6f93754108ef19c59356a2c57feeff2`
and the earlier final refresh at manifest SHA256
`0bc7e88d58c53b7ab34f64c6d14d09f33d3cacf64f1c46060725fd0dd1afa6db`.
All 34 original file hashes and all 19 preceding-refresh file hashes match.
The corrected R49/R50 documents and frozen R48 report are unchanged.

This final readback is limited to remote issue/protected-state facts. It
does not independently certify mathematical results, the spacing patch or
CI success; those have separate reviews and execution evidence. No repeated
refresh of unchanged issue text is required by this record. The timestamps
above define its observation boundary.

`SHA256SUMS.txt` seals this directory except itself.
