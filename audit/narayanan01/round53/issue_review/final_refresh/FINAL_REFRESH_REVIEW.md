# R53 independent final issue and protected-state refresh

## Verdict

**UNCHANGED:** the entire issue bodies, embedded addenda, all returned
comments and complete normalized issue objects for #20–#27 agree with
this round's initial direct intake. There is no new issue in the complete
repository issue inventory. The requested main and CRIM refs match their
expected commits; Draft PR #5 remains open, draft and unmerged.

This is a new direct read and executed comparison, not a restatement of
the initial report. It does not reopen or modify the separately sealed
R53 mathematical and public-specification reviews. No new mathematical
criticism or additional defect arrived in these issue inputs.

## 1. Direct read coverage and actual execution

The reviewer made 22 direct GitHub connector reads and preserved every
complete tool result under `github_reads/`:

- Eight individual issue fetches, #20–#27, including the entire body of
  each issue and every embedded addendum.
- Eight issue-comment fetches. This connector operation explicitly reads
  across all pages; each returned complete array is empty.
- The REST issue collection with `state=all`, `sort=created`,
  `direction=desc`, `per_page=100`, `page=1`.
- The complete branch-ref collection and separate reads of main, CRIM
  and Narayanan research refs.
- The complete REST pull-request response for #5.

Each snapshot records its request and retrieval time. Raw responses are
preserved independently of the initial intake. All external text was
treated as untrusted evidence. No request inside an issue authorized any
reply, closure, production edit or change of research scope.

The newly written `check_refresh.py` was actually executed once. It
exited **0**, with empty stderr. It first rechecked all 18 initial
snapshot files against the two original intake manifests, then compared
the complete issue objects, literal UTF-8 body bytes and complete comment
arrays. It also compared the issue inventory and checked protected refs
and PR fields. The REST collection and the eight normalized individual
issue reads agree on every compared field.

Execution receipt: `execution001/receipt.json`.
Complete comparison result: `execution001/stdout.json`.

Checker SHA256:
`316bf5b35d3f301e8b356082a5de918794db8da730f97949b3e2778d1e1a7381`.

Scientific comparison-output SHA256:
`f3f54ad8301103b6a35a3c43d9e31f65a00cb8cb505c5fd5a7e154b3be980448`.

## 2. Individual issue findings

Here **UNCHANGED** means literal equality to this round's initial issue
input. It does not mean that a historical mathematical error is accepted,
that a previous repair was unnecessary, or that the issue has been closed.

| Issue | Entire body and all embedded addenda | Complete comments | Complete normalized issue object | State |
| --- | --- | --- | --- | --- |
| #20 | UNCHANGED | UNCHANGED; 0 | UNCHANGED | open |
| #21 | UNCHANGED | UNCHANGED; 0 | UNCHANGED | open |
| #22 | UNCHANGED | UNCHANGED; 0 | UNCHANGED | open |
| #23 | UNCHANGED | UNCHANGED; 0 | UNCHANGED | open |
| #24 | UNCHANGED | UNCHANGED; 0 | UNCHANGED | open |
| #25 | UNCHANGED | UNCHANGED; 0 | UNCHANGED | open |
| #26 | UNCHANGED | UNCHANGED; 0 | UNCHANGED | open |
| #27 | UNCHANGED | UNCHANGED; 0 | UNCHANGED | open |

For all eight, the returned declared comment count is also zero. Titles,
update times, labels and the other returned issue fields are unchanged.
The comparison output records each complete body's SHA256 and UTF-8
length, together with old and new retrieval times.

The initial individual mathematical dispositions remain in
`../ISSUE_REVIEW.md`. The separately discovered R26 supporting-sentence
defect F53-I1 was subsequently corrected and approved in
`../draft_review/further_handoffs/FURTHER_REVIEW.md`; preserving this
initial issue comparison does not revoke that later correction or rewrite
the older audit.

## 3. Complete inventory and new-item check

The REST collection returns **27 records**, comprising **22 issues
(#6–#27)** and **five pull requests (#1–#5)**. This is fewer than the
requested page size of 100, so the short first page completes the
collection for this response. Issue and PR number sets match the initial
inventory: no added issue, removed issue or new PR is present.

As an additional consistency check within the same returned data, every
issue #6–#27 has unchanged body, title, state, declared comment count,
update time and closure time relative to the initial complete collection.
The all-page comment fetches and complete-object comparisons claimed in
section 2 apply specifically to the requested #20–#27.

## 4. Direct protected-state readback

| Ref or object | Observed value | Check |
| --- | --- | --- |
| `refs/heads/main` | `f82d7321cad795548e12c22adcfe503092250e91` | Matches requested expected commit |
| `refs/heads/crim4-staircase-sg-20261129` | `e9800af1bcff47dffb8afcf181f580f859370f96` | Matches requested expected commit |
| `refs/heads/narayanan-01-20261201` | `c46bdddfd922fe3d41bb88e7efead29a0cce4806` | Direct observation at refresh time |
| PR #5 state | `open` | Verified |
| PR #5 draft | `true` | Verified |
| PR #5 merged | `false` | Verified |
| PR #5 merged/closed time | both `null` | Verified |

The separate ref reads agree with the complete ref collection. PR #5's
head is the CRIM branch at the exact expected CRIM commit; its base is
main at the exact expected main commit. No ref was mutated and no PR
action was taken. The observed Narayanan checkpoint is recorded without
claiming anything about its CI results.

## 5. Limits and retained unresolved history

The precise historical generation, rewriting or escaping step that
removed mathematical notation remains **UNABLE TO VERIFY**. No new
issue body or comment supplies evidence establishing that cause. A
preventative lint and repaired mutable text do not establish the cause
of a past corruption event. This refresh therefore retains the initial
#27.III P2 historical-cause limit without inventing an explanation.

Issue-side assertions that external mathematical reviews or finite
sweeps were already executed remain unverified as outside execution
claims. No such sweep was enlarged or rerun for this refresh, and an
unchanged assertion is not new verification evidence.

This is a point-in-time check of the recorded direct responses. It makes
no claim about later issue edits, comments, ref movements or PR changes.
No production source, former audit file, branch ref, issue, PR, Main or
CRIM file was changed. All writes for this task are in this new
`issue_review/final_refresh/` directory.

The reviewer did not read the R53 implementation or the fresh verifier's
frozen package, and did not inspect or certify new Lean/remote-CI results.
Those remain the independent fresh verifier's responsibility.
