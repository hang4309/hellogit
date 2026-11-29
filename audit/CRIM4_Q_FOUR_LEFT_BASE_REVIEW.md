# Q four-left-one base: independent reviews and execution evidence

The completed mathematical result is
$$
G(X_d(4,2))=2\qquad(d\ge5\text{ odd}),\qquad X_d(a,b)=(1^a,d,1^b).
$$
It follows from three independent terminal-reply lemmas and the old
proved inputs at `a38867595284c3eb0d2bc1a6f8de761e0f88ddef`.
The first reply has its separate
[review and evidence record](CRIM4_Q_FIRST_ZERO_LAST_REPLY_REVIEW.md).
This record covers the second reply, last-left-merge reply, and their
combination in the complete fourteen-child mex. The immediate consequence
is G(X_c(5,2))!=2 for even c>=4, including Q(5,2); no exact Q value is claimed.

## Frozen mathematical artifacts

| Proof | SHA-256 |
|---|---|
| [First-zero reply](../research/CRIM4_Q_FIRST_ZERO_LAST_REPLY.md), separate input | 329b955f3fbc90dc2f33ce94eb7247c523e19b9e7773f30ce3d5d3a8715ac68a |
| [Second-zero reply](../research/CRIM4_Q_SECOND_ZERO_LAST_REPLY.md) | ddf2afbdeaa7e46d7b9857f3cd4090049257addda81679b63dd938c957a3b2bd |
| [Last-left-merge and full base](../research/CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md) | 4d5c87a883f4c8adb4708cb36489ce093af4ed2e83cbce2b89857a63be6db3d1 |

The second-zero note proves G(2,0,0,d,1)=2, the lower bound
G(1,0,1,d,1)>=3, and G(1,1,0,1,d,1)=2 for odd d>=3.
The last-left-merge note proves G(1,1,2,d,1)=2 on the same domain.
All three terminal replies include d=3. The combined parent theorem
retains d>=5 because its central/right-zero uses of the old Closure
theorem require even c=d-1>=4. The whole u=4 strip and general Q remain open.

## Roles, resolved finding, and observed checks

The mathematical Reviewer and fresh-context Verifier were distinct from
the proof authors and from one another. Both approved the frozen claims.
Neither found a P0 or P1 error. A P2 heading error called the two zeros in
(2,0,0,d,1) "three-zero"; it was corrected to "two-zero", and both roles
checked the exact heading-only change. No mathematical content changed.

The independent Reviewer generated moves from cumulative row lengths and
compared them with the actual manuscript tables. The fresh Verifier
separately checked affine one-step operations, complete option sets,
reply legality, fixed-seed/EE DFA identities, input-domain substitutions,
and the acyclic mathematical dependencies. Both read the exact original
positive-value statements and domains in the pinned historical blobs.
An imported fact contract is an explicit assumption of an old proved
lemma; it is not a computational reproof of that lemma.

| Family | Formal moves | Distinct children |
|---|---:|---:|
| D=(2,0,0,d,1) | 8 | 6 |
| Second-zero K=(1,1,0,1,d,1) | 11 | 10 |
| Last-left-merge L=(1,1,2,d,1) | 10 | 10 |
| X_d(4,2) | 14 | 14 |

The actually executed fresh check exited with code 0 and recorded four
complete mex families, 196 affine pairwise collision systems, 16 DFA
seed/EE identities, 20 legal one-step responses or witnesses, and 22
imported fact contracts, including 20 affine parameter-domain substitutions.
The first new reply is expressly a separately verified input, not counted
as a fifth complete mex here. No recursive SG evaluator, parameter sweep,
old finite-certificate run, CI rerun, or formal proof certification occurred.

## Preserved evidence and reproducibility

| Evidence | SHA-256 |
|---|---|
| Reviewer record below | c914a6125a122652ec7ae11487b88e2edbcd1726c51d095d74e5d4814a1db171 |
| Fresh Verifier record below | 47fd6e00b9b353c5e9bc519f8013cfc3992f23585b004de9ca4bdf95caa825fd |
| [Fresh symbolic checker](crim4_q_four_left_base_symbolic_check.py) | c377468408d7dd3ee4c167987f6ced9343d6bf8a5f9c4cd2609f2d776be404f5 |
| [Fresh executed observations](crim4_q_four_left_base_symbolic_observations.json) | 2b6a26a7a4276bde0f4997079c024a32ad416c96c1dcf24c6cf6f7b005376cbe |
| [Archived Reviewer checker](crim4_q_four_left_base_reviewer_check.py) | d983e269040aa8fd8fc5cd6a22b33227211b271d9ba5db7e30097b3200e911a4 |
| [Reviewer executed observations](crim4_q_four_left_base_reviewer_observations.json) | 992a02c2b19166ffb9f507ef0eca0e5498d8fa74f22e45b5d43fe27762f9ba31 |
| [Status and handoff scope review](CRIM4_Q_FOUR_LEFT_BASE_SCOPE_REVIEW.md) | 08e1f1a5a0d90f6235ff97a2353d8afc40bb8befc10a6db59e4bd67523112484 |

The record hashes apply to the exact text between their BEGIN/END markers,
including original final newline(s). All scripts and JSON are copied
byte-for-byte. The Reviewer development checker retains its original
execution paths as archival evidence. The portable fresh entry point from
a repository checkout is:

```bash
python audit/crim4_q_four_left_base_symbolic_check.py --repo . --out /tmp/crim4-q-four-left-base-observations.json
```

This invocation is documented for reproducibility, not reported as a new
integration run. The saved JSON contains the actual original execution
paths. A later run elsewhere can differ in path metadata and omit the
optional historical heading-diff record; the frozen proof/script hashes
and mathematical claims remain the same. All old inputs are read with
git at the pinned commit, never silently replaced by updated status files.

The separate scope review approved the three updated status documents and
the handoff prefix with commit-SHA placeholders. Those placeholders will
be replaced only by the actual mathematical commit metadata; no proof
statement changes at publication. The historical handoff tail is preserved.

## External audit context and branch scope

Before integration, PR #5 remained open, Draft and unmerged at a388675.
The latest public Claude audit issue remained #15; its research-branch
backtick corrections were already committed in 58c5a5c. No new public
proof-gap report appeared in the latest issue read. The accessible personal
mail query found only the old failed-run 46286014849 notification.
No work mailbox, reconnection, outgoing email, issue comment or issue
closure was used. These external reads were performed by the implementer;
the mathematical review records do not independently certify mailbox state.

Only Q research and its evidence/status files are included. PR #5 remains
Draft; no main update, merge, base synchronization or old CI rerun is part
of this change. The next selected position is X5(4,4), with its terminal-two
child already replying by final deletion to the new X5(4,2) base.

---

<!-- BEGIN REVIEWER RECORD -->
# Independent review: second-left-zero, last-left-merge, and X_d(4,2)

## Verdict and approved artifacts

**APPROVE both submitted final notes on their stated domains.** No P0 or
P1 defect was found. One editorial P2 was corrected before this verdict;
there are no outstanding P2 findings. The approval is conditional only
on the previously adopted P/N DFA and the already-established symbolic
lemmas at the pinned input commit, rather than a reproof of those inputs.

The reviewer is distinct from the authors and did not edit either
mathematical note. All delivered hashes were checked before the
corresponding content was read or compared.

| Artifact | Approved SHA-256 |
|---|---|
| q_second_zero_final.md | ddf2afbdeaa7e46d7b9857f3cd4090049257addda81679b63dd938c957a3b2bd |
| q_last_merge_base_final.md | 4d5c87a883f4c8adb4708cb36489ce093af4ed2e83cbce2b89857a63be6db3d1 |

The old input checkpoint is
`a38867595284c3eb0d2bc1a6f8de761e0f88ddef`. Source statements and parameter
domains were read from that exact commit.

The combination proof also uses the independently reviewed first-zero
note `q_first_zero_final.md`, approved at SHA-256
`329b955f3fbc90dc2f33ce94eb7247c523e19b9e7773f30ce3d5d3a8715ac68a`.
Its separate report is `q_first_zero_review.md`, SHA-256
`02d2525f88b01c81b311c9f1d7a0f4f07fef30f8ba3416ad5ecd4fe6cbb9353f`.

### Resolved editorial P2

The initial second-zero final file had SHA-256
`180d53c76dbe4b50070108dd266fac11857b59de7aa05b5546bc2fc94fbafbb3`.
Its Section 2 heading called D = (2,0,0,d,1) a "three-zero helper",
although the displayed increment sequence has two zero entries.
The author corrected this heading to "two-zero helper". Both versions
were hash-checked, and an exact byte-replacement assertion verified that
this heading was the only change. Every mathematical byte remained
identical. This was a P2 description error, not a false SG claim, and is
resolved in the approved hash above.

## 1. Scope of the mathematical approval

For every odd d >= 3, the second-zero note establishes

\[
G(2,0,0,d,1)=2,\qquad G(1,0,1,d,1)\ge3,
\]

\[
G(1,1,0,1,d,1)=2,\qquad G(1,1,0,1,d,1,1)\ne2.
\]

Its rejected penultimate-decrement candidate has the proved zero value

\[
G(1,1,0,1,d,0,1)=0.
\]

For every odd d >= 3, the last-merge note independently establishes

\[
G(1,1,2,d,1)=2,\qquad G(1,1,2,d,1,1)\ne2.
\]

Combining the three independent terminal replies with the pinned old
inputs gives the approved broader statement

\[
G(X_d(4,2))=2\qquad(d\ge5\text{ odd}),
\]

and the direct response corollary

\[
G(X_c(5,2))\ne2\qquad(c\ge4\text{ even}).
\]

The restriction d >= 5 in the combined parent proof is observed. No
d = 3 extension, entire u = 4 strip, general even-even X5 theorem,
general Q exclusion, exact Q = 3 formula, or staircase conclusion is
approved by this review.

## 2. Independent execution and evidence

The reviewer wrote and executed `q_four_left_base_reviewer_check.py`.
It completed successfully and emitted observed move tables, reply
edges, DFA states, and structural hypotheses. The complete output data
were saved as `q_four_left_base_symbolic_observations.json`.

| Evidence artifact | SHA-256 |
|---|---|
| q_four_left_base_reviewer_check.py | d983e269040aa8fd8fc5cd6a22b33227211b271d9ba5db7e30097b3200e911a4 |
| q_four_left_base_symbolic_observations.json | 992a02c2b19166ffb9f507ef0eca0e5498d8fa74f22e45b5d43fe27762f9ba31 |

The checker derives moves from cumulative row lengths: deleting a row
removes that cumulative sum, while deleting a column class decreases
the appropriate suffix of cumulative row lengths. It then reconstructs
the canonical increments. Thus its option sets were not obtained by
assuming the draft's own tables were exhaustive.

The checker parses the actual tables in the frozen notes and compares
their tuples with these generated sets. It solves affine collision
conditions between rows, checks the displayed one-move replies, and
validates parameterized E-runs through fixed seeds and EE loops. It
does not compute a positive SG value. Imported positive values and
their domains were checked by reading the pinned mathematical inputs.

No SG recursion, parameter sweep, old-certificate rerun, or repository
modification occurred. The old DFA source was read by AST to check the
independent transcription, without importing or executing its program.

### Observed exhaustive table sizes

| Family | Positive decrements | Adjacent merges | Final deletion | Distinct children |
|---|---:|---:|---:|---:|
| D = (2,0,0,d,1) | 3 | 4 | 1 | 6 |
| K = (1,1,0,1,d,1) | 5 | 5 | 1 | 10 |
| L = (1,1,2,d,1) | 5 | 4 | 1 | 10 |
| X = (1,1,1,1,d,1,1) | 7 | 6 | 1 | 14 |

For D, its first three adjacent merges have the same target. For K,
the two edges incident to its zero have the same target. The L and X
tables have no repeated target. No extra affine collision occurs for
d >= 3. The claimed full-X theorem nevertheless remains restricted to
odd d >= 5 by its positive-value inputs.

## 3. Second-zero note: complete mexes and domains

### 3.1 The D helper

The six independently obtained children are

| Child | Checked value or exclusion |
|---|---|
| (1,0,0,d,1) | 1 by Support Section 2 |
| (2,0,0,d-1,1) | Its first decrement reaches (1,0,0,d-1,1), value 2 |
| (2,0,0,d,0) | P |
| (2,0,d,1) | P |
| (2,0,0,d+1) | P |
| (2,0,0,d) | 3 by Four I.6 |

The protected-ends word length is exactly d+7, even for odd d, and its
ends contain EE and NN. The other two zero claims also match uniform
DFA calculations, with final state 2 in all three cases.
The Support formula includes positive even c = d-1 >= 2, so d = 3
does not introduce an uncovered base. This complete table contains zero
and one and excludes two, proving G(D) = 2.

### 3.2 The U lower bound

The three displayed children of U = (1,0,1,d,1) are all legal:

| Move | Child | Established value |
|---|---|---:|
| Decrement its final 1 | (1,0,1,d,0) | 0 |
| Decrement its first 1 and normalize | (1,d,1) | 1 |
| Delete its final increment | (1,0,1,d) | 2 |

This suffices for G(U) >= 3; no completeness or exact-value assertion
is required at U. The zero child has prefix state 5, odd-run output 8,
and suffix NN reaching accepting state 2.

### 3.3 The K mex

The ten-row K list matches the independent complete move set. Its four
P rows have the following observed DFA data:

| Child | Prefix state | After E-run | Suffix | Final state |
|---|---:|---:|---|---:|
| (1,0,0,1,d,1) | 10 | 4 | NEN | 2 |
| (1,1,0,0,d,1) | 10 | 4 | NEN | 2 |
| (1,1,0,1,d-1,1) | 12 | 12 | NEN | 14 |
| (1,1,0,d+1,1) | 13 | 12 | NEN | 14 |

Besides these four zero children, two children have value one:
E_d = (1,1,1,d,1) and (1,1,0,1,d+1). The first child is U >= 3.
The remaining three exclude two through the single legal replies

\[
(1,1,0,1,d,0)\longrightarrow(1,1,0,0,d,0),
\]
\[
(2,0,1,d,1)\longrightarrow(2,0,0,d,1)=D,
\]
\[
(1,1,0,1,d)\longrightarrow(1,1,0,1).
\]

All three targets have the cited value two. Therefore the complete mex
is two. Deleting the final increment of B = (1,1,0,1,d,1,1) reaches K
and proves its exclusion.

### 3.4 Imported positive values

| Used position or family | Pinned input | Required domain check |
|---|---|---|
| (1,0,0,c,1), values 1/2 at odd/even c | Support Section 2 | Includes c = d and c = d-1, especially c = 2 |
| (2,0,0,c), values 3/0 at odd/even c | Four I.6 | Includes c = d and c = d+1 |
| (1,d,1) = 1 | S2 Section 2.1 | Every positive odd d |
| (1,0,1,d) = 2 | Four II.2, equation (2.2) | Every positive odd d |
| (1,1,0,0,d,0) = 2 | Four I.6 | Odd d >= 3, including 3 |
| E_d = 1 | Interface | Every positive odd d |
| (1,1,0,1,c) = 1 | Four II.2, equation (2.1) | Positive even c; c = d+1 >= 4 |
| (1,1,0,1) = 2 | Four II.2 fixed base | Exact tuple is proved there |

All substitutions lie inside their original domains. No unstated
positive-value lift or missing small-parameter lemma is used.

### 3.5 Rejected alternative candidate

For V = (1,1,0,1,d,0,1), prefix state 12 goes by an odd E-run to 15.
EE fixes 15, and the actual NNEN state trace is

\[
15\xrightarrow{N}12\xrightarrow{N}9\xrightarrow{E}11
\xrightarrow{N}14.
\]

The last state is accepting. Thus V is P on the whole odd d >= 3
domain, and cannot be the desired SG-2 reply. Its legal generation
from B by the penultimate decrement was also checked.

## 4. Last-left-merge note: independent L proof

The ten L children are exhaustive and distinct. The three rows
requiring positive replies have the legal moves

\[
(1,2,d,1)\longrightarrow(2,d,1),\qquad
(1,1,2,d-1,1)\longrightarrow E_{d-1},
\]
\[
(1,1,2,d)\longrightarrow(1,1,2).
\]

Their value-two inputs are respectively Interface Section 2 at positive
odd d, the Interface E theorem at positive even d-1, and S2 Section 2.2
at c = 2. The second target at d = 3 is E_2, explicitly covered by
the existing theorem.

The remaining rows consist of E_d with value one and six zero children.
The six observed DFA data rows are

| Child | Prefix state | After E-run | Suffix | Final state |
|---|---:|---:|---|---:|
| (1,0,2,d,1) | 2 | 4 | NEN | 2 |
| (1,1,2,d,0) | 5 | 8 | NN | 2 |
| (2,2,d,1) | 2 | 4 | NEN | 2 |
| (1,3,d,1) | 14 | 16 | NEN | 14 |
| (1,1,d+2,1) | 10 | 4 | NEN | 2 |
| (1,1,2,d+1) | 5 | 5 | N | 2 |

In particular, the fourth row is correct: NEN sends 16 through 9 and
11 to accepting state 14. The intermediate rejecting states are not
being mistaken for the terminal classification. Each parameter run
has a fixed seed followed by an EE loop; these are uniform identities,
not bounded numerical observations.

The complete mex therefore gives G(L) = 2. The parent
M = (1,1,2,d,1,1) reaches L by deleting its final 1, so G(M) != 2.
This proof uses only pinned old inputs and the DFA. It does not use
either new left-zero theorem or the full X result.

## 5. Full fourteen-child mex and response corollary

The actual X table agrees exactly with all seven decrements, six
adjacent merges, and the last deletion generated independently.
The classification of all fourteen children is valid:

| Parent move | Checked reason the child avoids two |
|---|---|
| First left decrement | Odd spike with odd outer total 3+2; P |
| Second left decrement | Independently approved first-zero terminal reply |
| Third left decrement | Second-zero terminal reply proved independently above |
| Fourth left decrement | Earlier C reply at the pinned commit |
| Central decrement | Closure Section 7.3 at even c = d-1 >= 4, b = 2 |
| Penultimate decrement | Decrement d to Closure Section 7.1 at c = d-1 >= 4, q = 0, value 2 |
| Final decrement | Old Theorem 3 with OAE prefix S4 and suffix Y_d(1), value 1 |
| First left merge | Existing first-merge theorem, value 1 |
| Middle left merge | Merge the last two 1s to (1,2,1,d,2), value 2 |
| Last left merge | Delete its final 1 to the independently proved L, value 2 |
| Left interface merge | Interface exclusion at even c = d+1 >= 6 |
| Right interface merge | Closure Section 7.3 at even c = d+1 >= 6, b = 1 |
| Terminal right merge | Merge the second and third left 1s to (1,2,1,d,2), value 2 |
| Final deletion | Odd spike with odd outer total 4+1; P |

The hypothesis for the seventh row is explicit: S4 has partition
(4,3,2,1), whose odd-indexed row lengths and conjugate column heights
are even, so it is OAE. The suffix is exactly Y_d(1), with odd d >= 3
and odd n = 1. This is the restricted Old Theorem 3, not an arbitrary
positive-SG preservation claim.

The two endpoint children are P; their uniform DFA terminal states
were also checked independently as 14 and 2. The final decrement and
first left merge supply value one. Every child avoids two. The full
mex consequently gives G(X_d(4,2)) = 2 for odd d >= 5.

The lower bound d >= 5 is correctly retained. The central child and
the penultimate-decrement reply both need Closure at c = d-1 >= 4.
Their use would not by itself cover d = 3. The manuscript does not
claim that extension.

Finally, for even c >= 4, merging the fifth left 1 with c in
X_c(5,2) gives exactly X_(c+1)(4,2). The independent affine move check
confirms this target, and c+1 is odd and at least 5. The resulting
SG-2 option proves the corollary G(X_c(5,2)) != 2, including Q(5,2).
No exact Q value follows or is claimed.

## 6. Dependency and severity assessment

The second-zero chain is old inputs, then D and U, then K, then the B
exclusion. The L chain uses only old Interface/S2 inputs and the DFA.
The full X theorem uses those completed exclusions, the separately
approved first-zero theorem, and older proved results. Only after X is
proved is the even-c response corollary deduced. No chain returns to
an assumption of its own conclusion.

| Severity | Result |
|---|---|
| P0 | None found: the complete mex claims and resulting domain statements are supported |
| P1 | None found: no missing move, domain exception, illegal reply, or circular dependency identified |
| P2 | One editorial heading error corrected and byte-diff verified; none outstanding |

Approval is locked to the two final hashes listed at the top. The
separate first-zero approval remains locked to its own final hash.
Any subsequent mathematical change requires a new handoff. Repository
integration and document synchronization remain work for the
implementer and a separate fresh verifier; they are not certified by
this mathematical Reviewer report.

## Appendix: pinned input SHA-256 values

All following files are under `research/` at the stated input commit.

| File | SHA-256 |
|---|---|
| CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | 9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415 |
| CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md | 8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1 |
| CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md | 39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126 |
| CRIM4_Q_TERMINAL_TWO_SUPPORT.md | 63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f |
| CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md | ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9 |
| CRIM4_Q_FIRST_LEFT_MERGE.md | 8b5e83a54f9a343a70f56cdedcabc22eb7d27a097023e1c886658c52ea764617 |
| CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md | 2da770257b61926ac3518d2f1a475204778395ef75dd502443b0885d4c69e33f |
| CRIM4_Q_LEFT_ZERO_C_REPLY.md | 0afa86c6772847d0ad2301007e89831c67b931c30282121686f103f1b3e41055 |
<!-- END REVIEWER RECORD -->

---

<!-- BEGIN FRESH VERIFIER RECORD -->
# Q 四左一基底：全新独立验证报告

## 结论与角色边界

**Verdict：APPROVE（在逐项列明的既有定理输入下）。未发现 P0、P1 或遗留 P2 问题。**

第二稿的 `D_d=(2,0,0,d,1)`、`K_B=(1,1,0,1,d,1)` 的 SG-2 证明成立于所有奇数 `d>=3`；第三稿的 `L_d=(1,1,2,d,1)`（本任务所称 `K_M`）同样成立于所有奇数 `d>=3`。连同第一稿的独立新输入和固定旧输入，第三稿完整十四子 mex 证明了

\[
G(X_d(4,2))=2\quad(d\ge5\text{ 奇数}),
\qquad G(X_c(5,2))\ne2\quad(c\ge4\text{ 偶数}).
\]

因此 `X5(4,2)=2` 与 `Q(5,2)!=2` 均在已写明的域内。这里没有推出父局面 A、B、M 的确切正 nimber，也没有推出一般 Q 的确切值。

本验证者不是三稿的 drafter；本次仅审阅交付稿、固定旧输入并新写独立检查代码，没有改写数学稿件、修改仓库或提交。第一稿按任务分工作为**独立新输入**接受并审读其结论；已核它的哈希与用于组合的单步末删及失败候选回复。第一稿整个十子 mex 的独立复核由另一条验证记录承担，本报告不将其计入本次四套完整 mex 检查。

本报告以固定旧正值定理和已采用的完整 P/N DFA 定理为输入；不冒充对所有旧证明或外部 DFA 定理的重新证明，也不声称 Lean/形式化认证。

## 1. 交付身份与最终标题修正

所有稿件均先核 SHA-256，再读数学内容：

| 稿件 | 最终 SHA-256 |
|---|---|
| `q_first_zero_final.md` | `329b955f3fbc90dc2f33ce94eb7247c523e19b9e7773f30ce3d5d3a8715ac68a` |
| `q_second_zero_final.md` | `ddf2afbdeaa7e46d7b9857f3cd4090049257addda81679b63dd938c957a3b2bd` |
| `q_last_merge_base_final.md` | `4d5c87a883f4c8adb4708cb36489ce093af4ed2e83cbce2b89857a63be6db3d1` |

第二稿先前数学审读的版本 SHA 为 `180d53c76dbe4b50070108dd266fac11857b59de7aa05b5546bc2fc94fbafbb3`，保存在 `q_second_zero_final_before_heading.md`。收到标题修正后，先分别复核新旧完整哈希，再运行实际 diff。**唯一差异**为：

```diff
-## 2. A short three-zero helper
+## 2. A short two-zero helper
```

checker 另以字节级单次替换相等断言确认其余全文完全相同。两个零增量与三连 N 边界字母不再在标题中混淆。最终 checker 锁的是上述 `ddf2…` 新稿。

所有旧内容只由

```text
git show a38867595284c3eb0d2bc1a6f8de761e0f88ddef:<path>
```

取得。使用前分别核定完整 SHA-256。没有以可变 working tree 的 STATUS、HANDOFF 或其他状态文件作数学依据或做输入哈希。11 个固定旧 blob 的完整路径、预期及实际哈希都写入 observations JSON。

## 2. 独立脚本实际做了什么

实际运行命令：

```bash
python /workspace/scratch/261f044369bd/q_four_left_base_symbolic_check.py --out /workspace/scratch/261f044369bd/q_four_left_base_observations.json
```

最终运行退出码为 0。脚本自己产生 JSON；报告没有手工填充输出中的通过数。

| 实际检查项 | 实际结果 |
|---|---:|
| 完整符号 mex 家族 | 4 |
| 完整子列表中的仿射碰撞方程组 | 196 |
| DFA 固定种子加 EE 自环证书 | 16 |
| 明确的一步合法回复或见证检查 | 20 |
| 显式外部事实合同 | 22 |
| 上述合同中的仿射参数域代入 | 20 |

方法是把每个坐标写成 `a*d+b`，从增量游戏定义独立生成全部合法一步操作：正坐标减一并处理首端零裁剪、相邻合并、末增量删除。生成集合必须与稿件完整列表完全相同。对每对不同符号元组解所有坐标相等的仿射方程，检查唯一可能的有理根是否为域内的相应奇偶整数。它没有通过“把 d 取若干小值”推测互异性。

碰撞求解器另有四个直接控制：域内 `d=3` 碰撞必须被检出，`d=4` 因奇偶域被排除，不相容坐标根必须被排除，完全相同的仿射元组必须检出恒等碰撞。这些控制不是 SG 计算。

DFA 的 17 状态转移表仅通过 AST 提取固定 blob 中的字面量：

```text
research/crim4_family_automaton_check.py
SHA-256 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66
```

没有 import 或执行这个旧脚本，没有运行其任何测试。checker 计算固定前缀的实际状态、有限种子 E-run、自环 `EE`、有限后缀的完整状态链，并证明剩余 run 长度恒为非负偶数。因此每条证书覆盖整个无界参数域。JSON 保存了所有链，且只有接受态被用来推断 SG 0；从未由拒绝态赋予正 nimber。

旧正 nimber 定理的数学正确性属于固定输入层；其源文件、全元组和原域由本次人工对照审读确认，脚本验证具体参数替换和后续的 mex 逻辑。这与“用脚本从零计算出所有 SG 值”有明确区别。

## 3. 第二稿核验

### 3.1 `D_d=(2,0,0,d,1)`

独立一步生成得到 8 个形式操作、6 个不同子局面。两个相邻零附近的三种合并确实全部给 `(2,0,d,1)`；没有漏掉末删或误把两次子操作当一步。

完整 mex 的 0 见证为表中第 3、4、5 行，1 见证为第 1 行。第 2 行 `(2,0,0,d-1,1)` 减首 2 后到 `(1,0,0,d-1,1)`，Support §2.2 的值为 2，因为 `d-1` 是至少 2 的偶数。第 6 行 `(2,0,0,d)` 按 Four I.6 为 3。因此六行均排除 2，mex 确为 2。

第 3 行边界字长确为 `d+7`，奇数 d 时为偶数；初端 EE 与末端 NN 均在。脚本还直接给出它的 DFA 证书，独立交叉检查 protected-ends 引用。第 4 行的前缀 `(2,0)` 状态 2，奇数 E-run 到 4，NEN 到接受态 2。

### 3.2 `U_d` 下界与 `K_B`

`U_d=(1,0,1,d,1)` 的三种明确合法操作分别给：

| 值 | 目标 | 依据 |
|---:|---|---|
| 0 | `(1,0,1,d,0)` | DFA 种子/EE 证书 |
| 1 | `(1,d,1)` | S2 §2.1，正奇数 d |
| 2 | `(1,0,1,d)` | Four II.2，正奇数 d |

故仅取其 `>=3` 下界已足够，没有假设 U 的确切值。

`K_B=(1,1,0,1,d,1)` 独立生成 11 个形式操作、10 个不同子局面。仅零两侧合并重合。其第 2、3、4、8 行为 P，第 7、9 行为 SG 1，其他四行分别由 U 的下界或合法 SG-2 回复排除 2。特别检查：

- 末 1 减零后的回复为 `(1,1,0,0,d,0)`，Four I.6 的原域确含奇数 d=3。
- 首两个 1 合并后的子局面 `(2,0,1,d,1)`，减其孤立 1 直接得到已独立证明的 D；没有少减或多删一个零。
- 末删子局面再删除 d 得固定 `(1,1,0,1)`。Four II.2 对这个**实际固定局面**给值 2，没有把它误认作未经处理的“参数零基底”。
- `E_(d-1)` 与 Support 的正偶数输入所需下界都是 2；d=3 时不越域。

第二稿排除的替代回复也正确：

\[
(1,1,0,1,d,0,1)
\]

从前缀状态 12，经奇数 E-run 到 15，后缀 NNEN 实际走 `15→12→9→11→14`，终态接受，故确为 P。这个局面不能充当 SG-2 回复。

## 4. 第三稿的末删回复

`L_d=(1,1,2,d,1)` 有 5 次正坐标减一、4 次相邻合并和 1 次末删；10 个不同子局面与稿件逐行吻合，奇数 d=3 也无额外碰撞。

其六个 P 行是第 2、5、6、7、8、9 行，第 3 行 `E_d` 是 SG 1；其余三个子局面的回复分别为：

| 子局面 | 一步回复 | 输入原域 |
|---|---|---|
| `(1,2,d,1)` | 首 1 减零并裁剪到 `(2,d,1)` | Interface §2，正奇数 d |
| `(1,1,2,d-1,1)` | 2 减为 1 到 `E_(d-1)` | Interface，偶数 `d-1>=2` |
| `(1,1,2,d)` | 删除 d 到 `(1,1,2)` | S2 §2.2，固定偶数 c=2 |

例如易混淆的 `(1,3,d,1)` 前缀状态为 14；奇数 E-run 到 16，NEN 实际为 `16→9→11→14`。中途出现拒绝态 9、11 不影响最终 P 判断，稿件和本次脚本没有重复旧的中间态误判。

因此 `G(L_d)=2` 在所有奇数 d>=3 上成立；`M_d=(1,1,2,d,1,1)` 末删一步到 L，故 `G(M_d)!=2`。L 的证明只依赖固定旧 Interface/S2/DFA，不依赖两份新左零稿，也不依赖待合成的 X 值。

## 5. `X_d(4,2)` 的完整十四子审计

令 d 为奇数且 d>=5。独立生成得到 7 次减一、6 次合并、1 次末删，共 14 个不同子局面。全部逐行满足排二条件：

| 行 | 子局面 | 原域内的已证信息或合法回复 |
|---:|---|---|
| 1 | `(1,1,1,d,1,1)` | 奇 spike、外侧总数 5 为 P；本脚本另核 DFA 终态 14 |
| 2 | `(1,0,1,1,d,1,1)` | 第一新稿 K_A 末删回复；其原域奇数 d>=3 |
| 3 | `(1,1,0,1,d,1,1)` | 本次核验 K_B 末删回复 |
| 4 | `(1,1,1,0,d,1,1)` | 固定旧 C-reply 式 (2)，奇数 d>=3 |
| 5 | `X_(d-1)(4,2)` | Closure §7.3，偶数 `d-1>=4` |
| 6 | `(1,1,1,1,d,0,1)` | d 减一到 Closure §7.1 的 q=0、偶数 c=d-1>=4 的 SG-2 值 |
| 7 | `(1,1,1,1,d,1,0)` | Old Theorem 3 的指定 Y_d(1) 后缀 SG-1 提升；S4 是 OAE |
| 8 | `(2,1,1,d,1,1)` | 固定旧 First-merge 式 (1)，奇数 d>=3，值 1 |
| 9 | `(1,2,1,d,1,1)` | 合并末两个 1 到 `(1,2,1,d,2)`，Terminal-two 的 SG 2 |
| 10 | `(1,1,2,d,1,1)` | 末删到本次已核 L，值 2 |
| 11 | `X_(d+1)(3,2)` | Interface 式 (2)，偶数 c=d+1>=6 包含于原域 c>=2 |
| 12 | `X_(d+1)(4,1)` | Closure §7.3，偶数 c=d+1>=6 包含于原域 c>=4 |
| 13 | `(1,1,1,1,d,2)` | 合并第 2、3 个左 1 到 `(1,2,1,d,2)`，值 2 |
| 14 | `(1,1,1,1,d,1)` | 奇 spike、外侧总数 5 为 P；本脚本另核 DFA 终态 2 |

0 由第 1 或 14 行见证，1 由第 7 或 8 行见证，十四行全部排除 2；这就是完整 mex，足以得值 2。没有将“找到一个 SG-2 子局面”与“父局面 SG 2”混淆；所有这类回复都用于从子局面排除 2。

Old Theorem 3 只应用于其已证明的特定终零后缀 `Y_d(1)`，不是任意 OAE 正 nimber 保持原理。

### 全域碰撞与端点

196 对子行方程中没有域内额外相等。可解的域外根仅为 d=0 或 d=1，JSON 明确记录对应行号。例如 X 的第 1、14 行仅在 d=1 相同；第 11、12 行仅可能在 d=0 相同。这些不是目标域的遗漏分支。

在 d=3，D/K_B/L 的全部引用和回复均合法且在原域；`d-1=2` 的正偶数端点已包括。在 X 的**现有写法**中，第 5、6 行调用的是 `c>=4` 的 Closure 一般定理，所以 d=3 未被本文认证；d=5 的 `c=d-1=4` 正好达域门槛，所有十四行适用。

这不表示 d=3 命题为假，也不表示旧仓库完全没有 c=2 结论：Closure §5 有特定 q=0 的固定基值。本稿没有默默把该固定基值扩成 c=2 的所有 q；本次验证也没有替 drafter 添加 d=3 扩展证明。

### 新排二 corollary

对每个偶数 c>=4，`X_c(5,2)=(1,1,1,1,1,c,1,1)` 合并第 5 个左 1 与 c，恰得到

\[
(1,1,1,1,c+1,1,1)=X_{c+1}(4,2).
\]

由于 c+1 是至少 5 的奇数，回复值由已证 X 定理等于 2。因此父局面排除 2。c=4 正是 Q(5,2)；文中只宣称排二，未宣称确切 Q=3。

## 6. 引用原域与非循环性

逐项人工对照的固定旧数学文件为 Composition、Old、S2、Four、Closure、Interface、Support、First-merge、Terminal-two、C-reply；完整固定 blob 哈希在 JSON 中。局部名称 K、D、C 的重用均按完整元组匹配，没有按字母名串接定理。

新论证的依赖顺序为：

1. 固定旧输入分别供给 D、U、L；第一稿 K_A 作为单独的新输入。
2. D、U 与固定旧输入供给 K_B。
3. K_A、K_B、L 分别供给 A、B、M 的排二结论。
4. A、B、M 与固定旧输入供给 X 的十四子 mex。
5. X 定理供给 `X_c(5,2)` 的排二 corollary。

checker 对该实际消费关系进行了有限有向图拓扑检查，得到无环顺序；图遍历与游戏 SG 递归无关。旧文中指向后续论文的说明性链接没有被误当作旧定理的证明前提。尤其 L 不依赖新左零结论或 X，K_B 不依赖 B/X 的待证排二。

一般 even-even X5、整个 u=4 strip、一般 Q!=2、确切 Q=3 和原阶梯结论不在本次新结论范围。稿件保留这些研究边界是准确的。

## 7. 证据交付

| 文件 | SHA-256 |
|---|---|
| `q_four_left_base_symbolic_check.py` | `c377468408d7dd3ee4c167987f6ced9343d6bf8a5f9c4cd2609f2d776be404f5` |
| `q_four_left_base_observations.json` | `2b6a26a7a4276bde0f4997079c024a32ad416c96c1dcf24c6cf6f7b005376cbe` |

checker 先支持交付的 scratch 稿件路径，也接受 `--draft-dir`、`--repo`、`--out`；未找到 scratch 稿件时，回退到 `research/CRIM4_Q_FIRST_ZERO_LAST_REPLY.md`、`research/CRIM4_Q_SECOND_ZERO_LAST_REPLY.md`、`research/CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md`。无论从何处载入都强制核对最终稿完整哈希。旧输入永远从固定 BASE_COMMIT 的 git blob 读取，不随工作树改变。

**严重性分级：P0=0，P1=0，遗留 P2=0。** 最终标题修正只消除了已确认的术语笔误，数学正文没有变化。本次代码与 JSON 支持上述限定结论，没有使用 SG 递归、参数扫表、旧测试运行结果或任意 OAE 正值保持假设。
<!-- END FRESH VERIFIER RECORD -->
