# Q recovery: independent review, new obstruction, and publication boundary

**Current mathematical status:** the three frozen manuscripts listed below
have been independently reviewed and checked by a separately started
Verifier, relative to the exact previously accepted source theorems.
No P0/P1 mathematical defect was found in their stated scope. The original
D4, O=2, general Q, and the staircase conjecture remain unproved.

Their author-draft / pending-review labels are preserved as part of the
hash-bound review input. This document, the individual review reports,
[Q Section 31](../research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#31-o-local-d3-is-closed-and-three-reply-routes-are-excluded-1-december-2026)
and [HANDOFF](../HANDOFF.md) state the current acceptance status.

## 1. Remote checkpoint and recovery decision

The starting branch was `crim4-staircase-sg-20261129` at
[`6495f318a05ab106f31f42c5a8a606964a938a08`](https://github.com/hang4309/open-math-research/commit/6495f318a05ab106f31f42c5a8a606964a938a08),
committed 2026-11-30 17:18:34Z. Both the branch ref and the complete
remote tree were read. No later O-D3/short-K publication existed.
The branch's HANDOFF and O manuscript still had nine noncentral
residual conditions.

Historical conversation retrieval returned the late announcement of an
O-D3 proof and short-K obstruction, followed by an explicit statement
that the package was not yet committed. The complete conversation page
could not be opened through the available browser connection. No claim
of reading that full page, recovering former files byte-for-byte, or
inheriting the former reported PASS is made.

The two recovery results were therefore derived again from the actual
remote inputs. New continuation then investigated the leading-trim W
reply and common-merge S reply and proved that both proposed value-two
routes fail. All work remains within Q.

## 2. Exact accepted statements and frozen inputs

Every statement in this table has domain **all odd integers d>=3**.

| Manuscript | Accepted result | Effect on the frontier |
|---|---|---|
| [Local O-D3](../research/CRIM4_Q_D4_O_D3_REPLY.md) | G(1,1,0,0,0,1,d,1)=2; the local O-D3 child can drop to it | Closes exactly O's local D3; nine noncentral conditions become eight |
| [Short K](../research/CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md) | G(2,1,0,0,1,d)=2; G(1,1,1,0,0,1,d)!=2 | Excludes the two proposed O-M78/M89 replies through short K; closes neither source row |
| [W/S candidates](../research/CRIM4_Q_O_D2_FIRST_REPLY_OBSTRUCTION.md) | G(1,0,0,1,d,2)=2; W=(1,0,0,1,d,1,1)!=2; S=(3,0,0,1,d,1,1)=0 | Excludes O-D2's first-decrement reply and the common O-M12/M23 merge reply; closes none of those rows |

The positive supports and actual fixed endpoints stated inside the
manuscripts are included in acceptance, on their exact stated domains.
In particular short V1 is only proved at least 3, whereas V_even=2
starts at 2 and V_odd=1 starts at 3. O3-B1 is an actual conjugate
of (1,1,5,0)=2. The optional O3-K1 and W1 fixed conjugations are
distinct and have different values.

The SHA-256 values were checked before review and match the published
research files exactly:

| File | SHA-256 |
|---|---|
| `CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md` | `75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a` |
| `CRIM4_Q_D4_O_D3_REPLY.md` | `cf205ab8428ce7408a48771235175858750c9a32f306db5f232b0445df622806` |
| `CRIM4_Q_O_D2_FIRST_REPLY_OBSTRUCTION.md` | `c58f029904a4273b02b73f19ad64a0c8dc6e7c36f4b8edcca884a40c03225440` |

All three import old results at the fixed commit `6495f318`.
The accepted DFA theorem is only a zero/nonzero classifier; its
rejecting states never supply a positive SG value. Each positive
claim instead uses a complete mex argument, a stated old theorem,
an actual conjugation, or a strict induction with its actual boundary.

## 3. Separate roles and actual verification

The short-K proof was drafted by the main researcher. A separate
drafter reconstructed O-D3 and then wrote the new W/S obstruction.
A Reviewer that authored none of these proofs independently rebuilt
the legal tables and checked the mathematics. A Verifier was started
without conversation history and received only frozen manuscripts and
the fixed-source location. It did not read author or Reviewer test
results before producing its independent code and verdict.

The mechanical evidence covers affine tuples over the whole stated
domain, exact collision equations, DFA seed/EE-period identities,
specified legal single moves, and fixed conjugations. The Reviewer
and Verifier separately inspect imported theorem domains, full mex
logic, true induction bases, and strict decreases. Their code is a
structural check, not a replacement for those mathematical arguments.

The Reviewer also independently rechecked the previously published
O-terminal theorem and O conditional reduction before accepting the
new inputs. It found no new P0/P1 defect in that stated scope. The
current O=2 assertion was correctly left conditional.

Public evidence files are mapped in
[the evidence index](q_od3_recovery/README.md). The index links the
actual author scripts/observations, separate Reviewer programs and
reports, and fresh Verifier program/report/observations. It also
identifies the executed run metadata and complete file hashes.

Counts of named table rows in those reports are bookkeeping counts,
not empirical success rates or counts of independent parameter
instances. One checker combines the two V parity branches into one
affine table; another checks their domains separately. They represent
the same logical obligation and are not added together as progress.

No SG evaluator, recursive game-tree expansion, parameter sweep,
old mathematical test execution, or CI run was used for these new
results. These proofs have not been formalized in Lean.

## 4. Exact remaining conditions

The eight noncentral O exclusions still open are

`D2, D6, D8, M12, M23, M67, M78, M89`.

At an arbitrary fixed odd d>=3, the central child is a ninth
condition. At d=3 it is already excluded by its reply to the actual
O1=2. For larger d, its reply to O_(d-2) is useful only once that
smaller value is proved. The universal O=2 assertion is equivalent
to the eight noncentral inequalities holding over the **entire**
odd domain; neither side is established.

The original X_d(6,2) counts stay unchanged:

| Domain | Closed exclusions | Open original rows |
|---|---:|---|
| odd d>=5 | 13/18 | D3,D4,D5,M23,M45 |
| d=3 | 12/18 | D3,D4,D5,D7,M23,M45 |

The local O-D3 tuple differs from the original-parent D3 tuple.
A two-edge chain from O to a value-two position does not constitute
a value-two option of O. The obstruction results likewise do not
exclude two from the *parents* of their refuted candidate replies.

These are scope limitations, not unresolved defects in the three
accepted claims. They are retained in every current navigation file.

## 5. GitHub issues, personal mail, and CI

Read-only GitHub and personal Gmail checks were performed before
proof work and repeated at 2026-11-30 18:56:56Z (2026-12-01
02:56:56, UTC+8). Personal Gmail was accessible; it was **checked**,
not marked unavailable. No reconnect or new authorization was needed.

- The latest relevant personal-mail discussion is the #11 comment
  at 2026-11-30 05:28:09Z. It recommends a fixed Challenge.lean
  statement and `lake comparator` for MNS CI. This was recorded but
  not implemented, because the current task remains Q only and main
  must not be modified.
- Mail increments since 2026-11-30 16:35:06Z, followed by a second
  increment since 18:43:01Z, returned no new repository GitHub
  notifications, no unavailable message IDs, and no next page.
- [#16](https://github.com/hang4309/open-math-research/issues/16)
  and [#17](https://github.com/hang4309/open-math-research/issues/17)
  remained the newest public Q audit issues, with no comments.
  Their finite positive SG numbers are external reports, not
  independently recomputed results in this continuation. The old
  commit had already retired R=2, H=1 and L^M45=2 from universal
  targets and repaired the three-L naming ambiguity. No duplicate
  repair was made.
- [#15](https://github.com/hang4309/open-math-research/issues/15)
  backtick repairs and the claimed 17,004-byte historical HANDOFF
  suffix were directly checked. Its SHA-256 matches
  `a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.
  [#12](https://github.com/hang4309/open-math-research/issues/12)'s
  Z_R domain correction was already present in all four inspected
  branch statements.
- PR #5 had no conversation comments, inline comments, or reviews.
  It remained Open, Draft, and unmerged. Actual main was
  `f82d7321cad795548e12c22adcfe503092250e91`. This publication does
  not merge, synchronize the base, edit main, send mail, or post
  comments.
- The starting HEAD had no check-runs and was marked `[skip ci]`.
  The last successful CRIM finite workflow was
  [46291772192](https://github.com/hang4309/open-math-research/actions/runs/46291772192)
  at old commit `6316eec00f5549f25352acb47615f04d34289a6a`.
  That success is not evidence that the current manuscript or new
  publication HEAD passed CI. Existing Lean CI does not formalize
  these CRIM positive-nimber proofs.

## 6. Publication discipline

Only new Q manuscripts, their evidence, and the current navigation
are included. The pre-existing O mathematics and original-parent
mathematical body remain byte-preserved after their status headings.
The historical HANDOFF suffix remains byte-identical. The branch
update must use expected parent `6495f318` and reject an unexpected
remote change; no forced rewrite or duplicate recovery commit is
authorized by this record.

The final commit identity is established by the remote ref and
content readback, not filled in prospectively here. Current source
files and evidence are bound by `q_od3_recovery/SHA256SUMS`.
