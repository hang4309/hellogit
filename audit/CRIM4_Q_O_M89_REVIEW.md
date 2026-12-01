# Q / O-M89: accepted proof and publication audit

## Accepted result and boundary

**The three frozen manuscripts below are independently accepted.** For every odd
`d>=3`, they prove `G(O_d)=2`, where
`O_d=(1,1,1,0,0,1,d,1,1)`. This closes **both** original-parent rows D4 and D5
for `P_d=X_d(6,2)=(1,1,1,1,1,1,d,1,1)`. The original-parent ledger becomes
**15/18 for odd d>=5** and **14/18 at d=3**.

This acceptance is conditional on the prior mathematical contracts and P/N
automaton theorem at commit
[`714b1451054e5e84dd2c3aa5712091d54ca929b8`](https://github.com/hang4309/open-math-research/commit/714b1451054e5e84dd2c3aa5712091d54ca929b8).
Their entire transitive proof history is not re-proved here. No exact value of V,
original-parent equality, `X_5(6,2)=2`, general Q=3, staircase formula or Lean
formalization is claimed.

This document records acceptance and preparation. It does not contain a guessed
SHA for its own future commit. Actual remote publication must be established by
the branch/PR/commit readback after the expected-head update.

## 1. Exact mathematical inputs

| Frozen manuscript | SHA-256 |
|---|---|
| [Fixed endpoints](../research/CRIM4_Q_O_M89_FIXED_ENDPOINTS.md) | `e9950546eed561a6ff9838c2d78a4953838003666ec15dc7029f351d50e3ae8b` |
| [Even support](../research/CRIM4_Q_O_M89_EVEN_SUPPORT.md) | `c8a7961843868d179741bf0babf7267cf0da5e8b30c50125defb3a97b8918be0` |
| [O-M89 reply and O theorem](../research/CRIM4_Q_O_M89_REPLY_TWO.md) | `e1226d68188656651ff6f6c11dfb147c45410340b1533a86d041a72cecfe210c` |

Each reader checked these digests before reading; all three texts are published
without any change after the accepted handoffs. Local letters always refer to
the displayed full tuple, not to other historically reused names.

## 2. Independent decisions and actual executions

The authors, independent Reviewer, and fresh-context Verifier are different
agents. Neither independent reader used author scripts or author observations.
The fresh Verifier did not see the Reviewer program or report. Both independently
constructed symbolic move generation, affine collision checks, DFA profiles,
old-domain applications and mex obligations from the manuscripts and fixed old
sources. Both report **zero unresolved P0, P1 or P2 mathematical findings**.

| Evidence | SHA-256 |
|---|---|
| [Reviewer report](q_om89_reply/reviewer/REVIEW_REPORT.md) | `9cf345613c594f91697e3608151b3f4ca21a394b2db8e6b381b113fd6e508513` |
| [Reviewer program](q_om89_reply/reviewer/verify_om89.py) | `7f72d334d573468d07078f0ebfa8fe56bdace7cfc3cceece924ccaada1e8bd3a` |
| [Reviewer observations](q_om89_reply/reviewer/run_001/observations.json) | `4c65ebb09334981981eb388f832ae9d3dd201a53a6f732494c40347c2c644275` |
| [Reviewer frozen math manifest](q_om89_reply/reviewer/MATH_SHA256SUMS.txt) | `3bdbab6755ed1d7095ebcde3d29e3105b3d3a80ceb7d2fb6424bc083baaedc9f` |
| [Fresh Verifier report](q_om89_reply/verifier/VERIFICATION_REPORT.md) | `627d8fd7aa89375b66cbad8cbae3ac5ac940eea35ea115bb2a90a29ce16fd4ae` |
| [Fresh Verifier program](q_om89_reply/verifier/verify_om89.py) | `a311aa5924810684c0e59ecfb55a564c92c9f79aec085b43892c290f4a933757` |
| [Fresh final observations](q_om89_reply/verifier/verification.json) | `27a8f31131357c1c81029fd2fd6fdce67229ece5e551dd2dc02d60ac1066b8c1` |
| [Fresh frozen manifest](q_om89_reply/verifier/MANIFEST.sha256) | `d08963ddcf707879d941d201c528940691fd7f882260d35ff93a8dce5b6c6e0e` |

The Reviewer's one actual mathematical run was `run_001`, exit 0, empty stderr;
its recorder retained start/end times, exact argv and identical script hashes
before/after. The fresh Verifier ran twice, both exit 0. Its accepted reproducible
version is **run_02** with the final script/result hashes above. Run_02 explicitly
added the C-to-L domain record, row-derived profile totals, full residual tuple
comparisons and affine rank difference. The earlier script bytes were not
retained. Run_01 stdout/stderr/status are historical evidence only; they are not
attributed to the final script or current result. This limitation is stated in
the Verifier's report and preserved without alteration.

The final-path replay under `q_om89_reply/publication_replay/` is an assembly
check of that unchanged accepted final program. Its execution receipt binds
the actual argv, script hashes, output hashes and exit. It is **not a third
independent mathematical review**. See the [acceptance gate](q_om89_reply/acceptance_gate.json).

## 3. Why the proof closes the obstruction

The proof chain starts with actual fixed positions
`Q2=(2,0,0,2,2)=2` and `R1=(2,0,0,0,1,2)=2`. Their complete fixed option-value
sets are `{0,1}`. They extend the corresponding previously proved even>=4 and
odd>=3 domains by disjoint union with the proved missing endpoints; the old
theorems' lower bounds are not changed.

These endpoints support, for all even `c>=2`,
`H_c=(3,0,0,0,c,2)=1` and `L_c=(1,2,0,0,0,c,2)=2`.
The separate complete odd-family arguments then establish
`S_d=(3,0,0,1,d,2)=1` and `W_d=(1,2,0,0,1,d,2)=2` for odd `d>=3`.
W's central exclusion really uses `L_(d-1)`, including actual L2 at d=3.
The other endpoint-sensitive L2 replies use the new R1/Q2 and the old **actual**
M1, T3(2) and short-even-R(2) contracts. No W1 or smaller-W premise is used.

For `V_d=(1,1,1,0,0,1,d,2)`, its complete table has a unique value-two option:
the actual M23 move to W. Six other rows are zero; the remaining five each
have a legal value-two reply and so avoid two. Thus `G(V_d)!=2`; no exact V
value is assigned. The path O -> V -> W is not treated as one move.

The accepted old pointwise criterion is
`G(O_d)=2 iff G(B_d)!=2 and G(V_d)!=2`, with
`B_d=(1,1,1,0,0,1,d-1,1,1)`.
The old actual base is O1=2. The legal reply `B_d --D7--> O_(d-2)` strictly
decreases rank `(d-1)/2` by one and reaches that actual base at d=3.
The W/V argument is independent of O. Hence the central condition and V
condition establish O=2 by well-founded induction.

Finally, the original D4 child `(1,1,1,0,1,1,d,1,1)` has local D5 to O,
and the original D5 child `(1,1,1,1,0,1,d,1,1)` has local D4 to O.
These are two distinct original rows, each now proved to avoid two.

## 4. Honest accounting and remaining obligations

| New component | Complete tables | Raw operations | Rows, summed within tables | Pair comparisons | DFA evidence | Direct mexes |
|---|---:|---:|---:|---:|---|---:|
| Q2 and R1 | 2 | 17 | 12 | 30 fixed | 12 fixed words | 2 |
| Even H and L | 2 | 20 | 14 | 43 affine | 14 EE profiles | 2 |
| Odd S, W, and V inventory | 3 | 36 | 30 | 139 affine | 30 EE profiles | 2 |
| **Total** | **7** | **73** | **56** | **212** | **44 EE + 12 fixed** | **6** |

The 29 specified reply/application/context edges split as eight in even support
and twenty-one in the main manuscript. Pair collisions are solved over the
entire parity domain; EE fixed-point identities prove whole progressions. This
is not a sample sweep. The inherited O and original-parent tables were checked
separately, not counted as new tables. O's induction is not a seventh direct mex.
There was no SG evaluator, recursive game tree, old executable checker, CI run
or proof-assistant formalization in this mathematical review.

| Domain | Prior closed rows | Current closed rows | Still open |
|---|---:|---:|---|
| odd d>=5 | 13/18 | **15/18** | D3, M23, M45 |
| d=3 | 12/18 | **14/18** | D3, D7, M23, M45 |

The remaining general full tuples are
`(1,1,0,1,1,1,d,1,1)`, `(1,2,1,1,1,d,1,1)`, and
`(1,1,1,2,1,d,1,1)`. The extra d=3 D7 tuple is
`(1,1,1,1,1,1,2,1,1)`. They have not received new positive values.

The [next D3 author note](q_om89_reply/author/next_d3/CRIM4_Q_ORIGINAL_D3_MINIMAL_NEXT.md)
and its adjacent execution record are deliberately **unreviewed exploration**.
They select `A_d=(1,1,0,0,1,1,d,1,1)`, the D3 source's local D4 child, as the
next candidate. A=2 is unproved. Their extra exploratory table and identities
are excluded from all accepted counts above and close no further parent row.

## 5. Recovery, navigation, external state, and publication constraints

O-D2 was not already on the research branch when this session recovered the
previous context boundary. The remote tree existed, while the branch still
pointed to ad41. The original frozen tree was committed **once** as 714b, with
sole parent ad41; all 474 changed blobs (7,520,131 bytes), commit/tree, PR head
and selected raw files were actually read back. See the
[O-D2 confirmation](q_om89_reply/recovery/od2_postpublication_confirmation.json).
The [earlier recovery review](q_om89_reply/recovery/OD2_RECOVERY_REVIEW.md)
retains its historically pending publication finding; that gate was subsequently
resolved by this confirmation, not silently edited away. The old staging exit 2
was disclosed whitespace checking, not a mathematical failure.

The five navigation files are bound by the
[preview manifest](q_om89_reply/provenance/navigation_manifest.json) and
[separate navigation acceptance](q_om89_reply/reviewer/NAVIGATION_REVIEW.md),
SHA-256 `75474571cdc0c4f8d061efecb88c2427bebf171463cf8b039ca5433cc40ed5e2`.
The previous HANDOFF is preserved in full, and the prior mathematical sections
remain intact. The navigation acceptance's conditions are satisfied by the
actual fresh acceptance and installation of all five planned link targets.
Two missing links inside the inherited historical HANDOFF remain disclosed;
this publication does not claim to repair that frozen historical region.

The [actual external snapshot](q_om89_reply/provenance/remote_prepublication.json)
was checked at **2026-12-01 00:02:22 UTC / 08:02:22 UTC+8**. PR #5 was Open,
Draft and unmerged at 714b, and main remained
`f82d7321cad795548e12c22adcfe503092250e91`.
Claude audit issues [#16](https://github.com/hang4309/open-math-research/issues/16)
and [#17](https://github.com/hang4309/open-math-research/issues/17) were unchanged,
with no comments. Their false historical routes are explicitly retired in the
accepted source documents; the similarly named new tuples above are different.
The personal Gmail account was accessible and checked. The known #11 GitHub
notification was read; the overlapping incremental query returned no new
research-repository messages. This is a completed mail check, not an unchecked
mailbox or a claim to have inspected other accounts.

The latest listed CRIM CI success was
[run 46291772192](https://github.com/hang4309/open-math-research/actions/runs/46291772192)
at old head `6316eec00f5549f25352acb47615f04d34289a6a`. It does not certify these
new notes. Publication uses `[skip ci]`; PR #5 must stay Draft, with no merge,
no base synchronization and no main change.

For a portable replay, see the [evidence README](q_om89_reply/README.md).
The repository-root [SHA-256 manifest](q_om89_reply/SHA256SUMS.txt) binds the
prepared changed files, excluding only itself. Hash validity is evidence
integrity, not a substitute for the two mathematical reviews.
