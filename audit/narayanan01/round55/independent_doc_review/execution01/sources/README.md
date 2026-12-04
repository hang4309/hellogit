# R55 issue intake and issue 28 spacing repair

This is the **repair author's report and public self-test evidence**, not an
independent verification verdict. All issue text was treated as audit data.
No issue was answered, closed or otherwise changed. Only the two current
research documents were edited; no mathematical symbol, number, conclusion,
Lean declaration or frozen historical file was changed.

## Confirmed corrections

The stated issue baseline is commit
`805145cf9ff3cce775c50da097c60a4ea063ccda`. All 53 listed occurrences exist
at the exact stated one-based lines in that commit. The two current research
documents contain 50 of those occurrences; the other three are in one frozen
R48 implementation-report line. Three further unambiguous joins in those same
current documents were confirmed: the core-root reference on R49 line 332,
the derived bound on R50 line 488, and the core-edge count on R50 line 500.

| File | Listed occurrences | Additional confirmed occurrences | Disposition |
| --- | ---: | ---: | --- |
| `research/NARAYANAN_01_ROUND49.md` | 24 | 1 | Insert 25 ASCII spaces |
| `research/NARAYANAN_01_ROUND50.md` | 26 | 2 | Insert 28 ASCII spaces |
| `audit/narayanan01/round48/lean_implementation/IMPLEMENTER_REPORT.md` | 3 | 0 | Preserve all bytes; exact erratum below |

Every listed and additional occurrence has its original line and column,
before/after line text, intended mathematical referent, file hashes and
disposition in [the exact before/after record](issue28_exact_before_after.json).
The repair builder loads the three original blobs using `git show` at the
specified commit; [baseline copies](baseline_sources/) preserve the original
texts. Removing ASCII spaces from each current research document gives
**exactly the original byte sequence**. Thus this patch cannot change a
number, inequality, variable, graph edge or mathematical conclusion.

## Frozen R48 erratum

The report's original and current SHA256 is
`a27350d4100e6ee9b63c1251cb37e216b23819ed4e3835d618cf664667bf3d49`.
Its original manifest is left untouched. Line 40 is interpreted as:

> conflicts (45 versus 57, 9-10 versus 79, 6-10 versus 0-10), transports

The three corrected words separate the prose comparison from the second
matching edge. They do not alter the pair conflicts or their endpoints.
The exception is bound to the full frozen file hash, exact original line
hash, one-based line 40 and each token's original column. Both the exact
gate and the selected-prose check reject changed or removed exception
bytes. Public tests also mutate a copy in memory to check that a seemingly
helpful in-place spacing repair and a trailing-space alteration both fail
the frozen hash check. No frozen file is edited by these tests.

## Why the old check missed this report

The actual pre-repair invocation of the unchanged R44 checker returned
zero unresolved and zero stale exceptions; its complete result is
[retained](baseline_legacy_lint.json). That is a result for its configured
patterns and scope, not proof that all prose is clean.

Two independent limitations explain this false negative. First, the old
regular expression uses a fixed word list, omits the cited numeric-word
prefixes, and has no general reviewed word-plus-single-variable rule.
Second, its audit-directory scope is only `README.md`; it never opens
`IMPLEMENTER_REPORT.md`. Expanding the old word list alone cannot detect
the latter three occurrences.

This explains the **checker miss**, not the original historical production
of the missing spaces. No evidence identifies the generating, escaping or
rewriting step that caused the original corruption. That historical cause
remains unverified. The old checker and old evidence remain unchanged.

## New conservative check and its exact scope

[prose_spacing_lint.py](prose_spacing_lint.py) supports three separate uses:

1. Its default exact regression gate detects all 53 reported original
   occurrences and all three additional ones, checks the documented
   current file hashes and space-only edit invariant, and validates the
   three frozen exceptions. The [recorded result](issue28_gate_result.json)
   has 53 reported baseline detections, three additional detections,
   zero unresolved scoped items and zero stale exceptions.
2. `--check-prose REPO_PATH ...` checks explicitly selected current prose
   files. Recognized prose joins fail; unclassified candidates and literal
   code examples remain visible for review. The [three-file check](selected_prose_check.json)
   finds zero unresolved prose, zero unclassified/code candidates and
   exactly the three valid frozen exceptions.
3. `--inventory` inventories every tracked and nonignored untracked
   Markdown file. Generic word-number candidates are not restricted to a
   fixed dictionary. The compact repository inventory records actual file
   hashes and every detected position, grouped by token/classification.
   It includes historical drafts, quoted reports and code. Those candidates
   have **not** all been adjudicated and are not called mathematical errors.

Numeric candidates use word boundaries; known module names, accounts,
paths, full hashes and conventional indexed scalars have explicit reasons.
Single-variable suffix detection deliberately requires a reviewed prose
stem. A generic rule that treats every final letter of an English word
as a variable would misread normal English and mathematical identifiers.
The script never rewrites text. The full inventory is not a claim of zero
remaining typography defects across the repository.

The public tests include all reported positives and legitimate graph
notations, indices, indexed Greek scalars, module names, accounts, paths,
digests, normal English words, literal code and frozen-byte mutations.
These are author-designed regression tests; a separate reviewer must assess
their adequacy. The first test attempt had two incorrect fixture expectations:
ten input identifiers were counted as eleven, and a 42-character example
was described as a full 40-character digest. The failing source and output
remain in `public_test_attempt01/`. The corrected tests preserve the actual
detector behavior rather than changing it to accept the incorrect fixtures.

Example release commands, from the repository root:

```sh
python audit/narayanan01/round44/notation_lint.py
python audit/narayanan01/round55/issue_review/prose_spacing_lint.py
python audit/narayanan01/round55/issue_review/test_prose_spacing_lint.py
python audit/narayanan01/round55/issue_review/prose_spacing_lint.py --check-prose research/NARAYANAN_01_ROUND49.md research/NARAYANAN_01_ROUND50.md audit/narayanan01/round48/lean_implementation/IMPLEMENTER_REPORT.md
```

Future rounds can select their new current prose for the third command
mode. They must inspect unclassified candidates and preserve any frozen
historical evidence. A successful scoped check cannot be advertised as a
repository-wide clean bill of health.

## Direct issue refresh

Fresh direct GitHub reads of complete issue bodies, embedded addenda and
all comment collections for #20 through #28 are preserved in `raw/`.
Every issue currently has zero comments. The exact body, title, state,
update timestamp and declared comment count of #20 through #27 match the
R54 direct responses, and all eight complete comment arrays also match;
see [the field comparison](issue_updates_comparison.json). Issue #28 is
new, is open, and was last updated at `2026-12-04T17:06:13Z` in the read.

Current source inspection reconfirmed these existing dispositions:

| Audit | Current disposition inspected in source |
| --- | --- |
| #20 | The original Lean target exists; its source hash and later CI attribution are retained. This document does not claim a new original-module compilation or a new CI run. |
| #21 | Current mutable notation is repaired; historical frozen byte exceptions remain separately identified. |
| #22 | The fixed-row private-target error is withdrawn; formal C inverses are distinguished from qualified rows; the later V exclusion is restricted to its fixed carrier. |
| #23 | The created-even-cycle minimum is four, including triangle inverses. |
| #24 | E-safety uses actual three-edge arcs and explicitly covers C4/C6, rather than shortest cyclic distance. |
| #25 | The K-only threshold is expressly subsumed. The W comparison gives a sufficient-inequality parameter gap and does not claim an exhibited new actual source. |
| #26 | The added local no-matching-triangle condition is explicit and forces zero K; the original-domain surplus counterexample and restored C4 admissibility remain recorded. |
| #27 | R40 uses full A, with the retained Phi term shown separately. The general historical corruption cause remains unverified. |

No changed allegation in #20 through #27 required a new mathematical edit.
This light refresh does not rerun or re-certify all historical mathematics,
old external review claims, or CI runs. The new proof and its CI belong to
the separate R55 mathematical work. The arbitrary-graph conjecture remains
open; this spacing repair makes no new mathematical claim.

## Deliverable seal

`SHA256SUMS.txt` seals this repair directory, except itself and bytecode
caches, after the final public tests. It also records the two edited current
research documents and the untouched R48 report. No main, CRIM, PR metadata,
git ref, workflow or remote publication was changed by this repair agent.
