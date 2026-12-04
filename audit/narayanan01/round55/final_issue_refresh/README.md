# R55 final issue and protected-ref refresh

## Observed outcome

Fresh direct GitHub reads found **no new allegation, body addendum or
comment** in issues #20 through #28. Every field of each complete normalized
issue object equals the R55 intake record, including the full body and
`updated_at`. All nine complete comment arrays remain empty, agreeing with
their declared zero comment counts. The comment connector retrieves all
pages; no comment page was omitted by a caller-side limit.

The reads ran from `2026-12-04T18:07:56.848Z` through
`2026-12-04T18:08:05.509Z`, corresponding to 02:07:56–02:08:05 on
5 December 2026 at UTC+8. Complete responses and each actual retrieval
start/completion time are preserved in `raw/`.

The later repository-wide issue collection used `state=all`, updated order,
100 records per page and page 1. It returned 28 records: 23 issues and five
pull requests. The page is shorter than the requested size, so the inventory
is complete at that read. The maximum number is 28. Its issue bodies,
timestamps and comment counts agree with all nine earlier direct reads.

## Protected state

| Read-only object | Actual value | Comparison with R55 intake |
| --- | --- | --- |
| main | `f82d7321cad795548e12c22adcfe503092250e91` | Equal to the initial main/PR base |
| CRIM branch | `e9800af1bcff47dffb8afcf181f580f859370f96` | Equal to the initial CRIM/PR head |
| PR #5 head branch | `crim4-staircase-sg-20261129` | Unchanged |
| PR #5 head SHA | `e9800af1bcff47dffb8afcf181f580f859370f96` | Unchanged |
| PR #5 base branch/SHA | main at `f82d7321cad795548e12c22adcfe503092250e91` | Unchanged |
| PR #5 state | open, draft, unmerged | Unchanged |
| PR #5 merge commit | null | Unchanged |
| PR #5 update timestamp | `2026-12-02T15:21:15Z` | Unchanged |

The research branch was observed at
`4fe7f12de664dc15ae1422a310712b347c5bb684`. This is the head at the
specified read time, **not a claim about a later final publication SHA or
its CI**. This refresh made no mutation to any ref, issue, comment, PR,
workflow or research document.

## Evidence and reproducibility

[comparison.json](comparison.json) records every issue-field comparison,
full-body hashes, complete-comment equality, the later inventory agreement,
protected-state comparisons and the observed research SHA.
[compare_refresh.py](compare_refresh.py) reproduces those comparisons from
the complete captured responses.

Before comparing the earlier issue evidence, the script verified the
previous repair-directory seal at SHA256
`e8057c21886a63bf8d9f0701cd20c8bff6f93754108ef19c59356a2c57feeff2`
and recomputed **all 34 listed file hashes**, including the corrected R49
and R50 documents and the frozen R48 report. Every hash matches. No earlier
sealed file was modified. The comparison command exited 0, with its full
stdout and empty stderr retained here.

This is a fresh read-only remote-state check. It is not a new independent
mathematical review of prior results, a new independent review of the
spacing patch, or an execution/CI claim. Since no new allegation appeared,
there is no new mathematical or documentation correction to recommend from
this refresh. The original report's broader unresolved historical notation
candidates remain scoped as before.

`SHA256SUMS.txt` seals this directory except the manifest itself.
