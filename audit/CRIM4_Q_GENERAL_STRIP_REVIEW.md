# Independent review record: the complete positive-even four-left-one strip

**Outcome:** the independent Reviewer and fresh-context Verifier accept
the four new proofs on their exact stated domains, relative to the
accepted inputs at commit `51e8d15167099ac50de40762d6ab717c0592960a`.
Both executed their own new symbolic checks with exit code 0 and
reported no P0, P1, or P2 mathematical finding.

The resulting theorem is

$$
G(X_d(4,n))=2\qquad(d\ge5\text{ odd},\ n\ge2\text{ even}).
$$

Only even n>=6 is new here; the n=2 and n=4 theorems remain fixed
accepted inputs. The immediate consequence is G(X_c(5,n))!=2 for
even c>=4 and positive even n, including Q(5,n)!=2. General Q!=2,
exact Q=3, the larger-left X families, the missing v=0 one-witness,
and the staircase theorem remain open.

## 1. Proofs and role separation

| Current proof | Independent mathematical reports |
|---|---|
| [L/V short replacement](../research/CRIM4_Q_R_ZERO_THREE_REPLACEMENT.md) | Reviewed in both reports below |
| [R general strip](../research/CRIM4_Q_R_GENERAL_STRIP.md) | Reviewed in both reports below |
| [C3 short replacement](../research/CRIM4_Q_A_ZERO_THREE_REPLACEMENT.md) | Reviewed in both reports below |
| [A general strip](../research/CRIM4_Q_FOUR_LEFT_GENERAL_STRIP.md) | Reviewed in both reports below |

The authors did not act as the independent Reviewer or fresh Verifier.
The Reviewer and Verifier each checked draft hashes before reading,
read the actual fixed theorem domains, and wrote and executed their
own checker. The fresh Verifier read no author checker, author
observations, or sibling review report. The root coordinator checked
and archived their frozen evidence; it did not relabel author checks
as independent verification.

- [Independent mathematical review](crim4_q_general_strip/reviewer/review.md).
- [Fresh-context mathematical verification](crim4_q_general_strip/verifier/report.md).
- [Reviewer publication binding](crim4_q_general_strip/reviewer/publication_binding.md).
- [Fresh Verifier publication binding](crim4_q_general_strip/verifier/publication_binding.md).

## 2. What was actually checked

The new checks use affine expressions over arbitrary nonnegative
integers, compressed runs, complete one-step move lists and literal
single replies. Short-family child collisions are checked for the
whole parameter domain. Arbitrary runs use left/right splits around
the chosen coordinate or pair. The P assertions use exact finite DFA
orbit closure, with only the fixed transition constants read from the
old automaton file. Positive SG values are obtained from the complete
mex/induction arguments and accepted theorem inputs.

The critical boundaries explicitly covered are:

- L at odd d=3, including the fixed K input at even c=2.
- C3's twelve raw operations and ten distinct children, with final
  domain odd d>=5 because its fixed C-prefixed M call uses d-1>=4.
- R M/E at even c>=4, including the replacement of the inapplicable
  SG-1 row/rectangle helpers.
- New A M/E only at even c>=6. The fixed E_4(0) is separate; neither
  A M_4(q) nor A E_4(p>0) is claimed.
- J at p=0, s=0 and s=1, including the changed s=0,p>0 reply to
  E_(d+1)(p-1), and the double-zero boundary.
- All eight A-prefix operations and all arbitrary-run suffix classes.
- Both X induction branches n->n-2, including n=6 calling only the
  fixed n=4 input at d or d+2, and the acyclic L/R/C3/A order.

The Reviewer recorded 446 symbolic/provenance observations. The fresh
Verifier recorded 425 symbolic obligations, checked 18 fixed source
hashes, and rejected nine deliberately invalid control obligations.
These are transparent coverage records, not sampled SG positions,
independent statistical trials, or success-rate claims. The checkers
are not formal proof assistants; they support the independently read
mathematical proofs and do not re-establish the accepted old theorems
or the adopted P/N automaton theorem.

No SG evaluator, SG recursion, game-tree expansion, numerical parameter
grid, old certificate/test rerun, or CI invocation was used. No old
n=2/n=4 proof was repeated.

## 3. Frozen evidence and publication binding

The [proof binding manifest](crim4_q_general_strip/proof_bindings.json)
contains each exact author hash and its published-proof hash. The
[four-proof diff](crim4_q_general_strip/proof_status_link_changes.diff)
contains only status and link changes; both independent roles
regenerated it from the actual bytes and bound the final files.

The [frozen drafts](crim4_q_general_strip/frozen/) preserve their
original bytes, including then-current paths and author status.
Use the current proof links above for navigation. The raw reports and
programs below are also copied without alteration.

| Evidence | SHA-256 |
|---|---|
| [Reviewer report](crim4_q_general_strip/reviewer/review.md) | `1f0c36d5ed2a7580689b8b71124ccd12c0d1d1d28302ce3463179695ed54c539` |
| [Reviewer checker](crim4_q_general_strip/reviewer/review_v6.py) | `450426e93327776b6f028b6ac9e0800a699dd4ce0a9887df056d25cb2c4217dc` |
| [Reviewer observations](crim4_q_general_strip/reviewer/observations.json) | `24b84fecd06a61f19fe0ceb3d8143ef0fcc6b07893933489623c7939962af302` |
| [Fresh report](crim4_q_general_strip/verifier/report.md) | `cea1095f20a8731ab5167320a5c76360d1702a30ad2f955735b6fa4fa2163208` |
| [Fresh checker](crim4_q_general_strip/verifier/check_v6.py) | `c8f41803ada3c5e810bc7ba0da25827c9591dd8eb531aaf01e1b8bf9ee9d03a4` |
| [Fresh result](crim4_q_general_strip/verifier/result.json) | `7c15f6595eda148973eb704ee3536d080b578270494c7a3f2957b503fe9d226b` |

The separate publication reports bind the current Q summary, proof
plan and v=4 pointer, and HANDOFF template SHA-256
`c19e7ebda11c0696fedb7556093c20455d40b6ef5473845f05e48862225540cf`.
Only the two full-SHA placeholders and one short-SHA placeholder may
be replaced with the actual mathematical commit identifiers. The
historical block starting at the named snapshot marker remains
17,004 bytes with SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.
No mathematical rerun was needed for those status/link-only changes.

## 4. Reproduction without rerunning old research programs

Both checker interfaces take explicit paths to the four frozen drafts.
Use a clean checkout of the fixed old-input commit for the Reviewer;
its provenance gate deliberately requires that exact clean HEAD. The
fresh checker reads the same pinned Git objects independently of the
checkout HEAD. An output directory must be outside that clean input
checkout. The mathematical reports preserve the actual commands and
outputs from this execution.

For a later replay, with `Q_PINNED` identifying that clean checkout,
`Q_EVIDENCE` the absolute path to this audit's artifact directory,
and separate output directories:

```sh
python "$Q_EVIDENCE/reviewer/review_v6.py" \
  --repo "$Q_PINNED" \
  --l-proof "$Q_EVIDENCE/frozen/l_author.md" \
  --proof "$Q_EVIDENCE/frozen/r_author.md" \
  --a-short "$Q_EVIDENCE/frozen/c3_author.md" \
  --a-proof "$Q_EVIDENCE/frozen/a_author.md" \
  --out "$Q_REVIEW_OUTPUT"

python "$Q_EVIDENCE/verifier/check_v6.py" \
  --repo "$Q_PINNED" \
  --proof-l "$Q_EVIDENCE/frozen/l_author.md" \
  --proof-r "$Q_EVIDENCE/frozen/r_author.md" \
  --proof-c3 "$Q_EVIDENCE/frozen/c3_author.md" \
  --proof-a "$Q_EVIDENCE/frozen/a_author.md" \
  --out "$Q_FRESH_OUTPUT"
```

## 5. External state and next boundary

The coordinator rechecked the public repository and the verified
personal Gmail connection in this continuation on 30 November 2026
(UTC+8). Before publication, PR #5 was Open Draft and unmerged at
the fixed old-input head. The actual main ref was
`f82d7321cad795548e12c22adcfe503092250e91`. The latest public Claude
audit remained issue #15, updated 29 November at 21:57:24 UTC, with
zero comments; its branch-side historical backtick corrections were
already present. The personal GitHub-mail search returned only the
previously read run-46286014849 notification and no next page.
No work mailbox was accessed and no message, issue or PR comment
was sent. These external observations belong to the coordinator's
checks, not to either mathematical reviewer's scope.

The next selected parent is X5(6,0). Its SG-1 witness remains an
existing open obligation; no value for X4(6,0), nor additional
unreviewed boundary exclusions, is published here. Keep PR #5 Draft,
continue only Q, and preserve main. Publication commits use [skip ci].
