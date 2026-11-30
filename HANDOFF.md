# Q 模块最新交接 — 2026-11-30（北京时间，UTC+8）

**当前断点：X5(6,0) 仍缺实际 SG-1 后继，另有七个 no-two 条件未闭合。**
本轮证明短端点 G(1,2,1,1,0)=2，核验十四后继台账，并把两条候选见证路线
整理成精确条件。下一局部测试为 V=(2,0,1,1,6)，尚不指定其值。
既有完整正偶右侧条带 G(X_d(4,n))=2（奇 d>=5、正偶 n>=2）继续有效。

## 1. 固定版本与入口

- 研究分支：crim4-staircase-sg-20261129。
- [PR #5](https://github.com/hang4309/open-math-research/pull/5)：Open、Draft、未合并；不改 main，不同步基线。
- 本轮起点：[223f5a5](https://github.com/hang4309/open-math-research/commit/223f5a5a4ff4dbba708f4b3ad8f09a4ca261e899)。
- 本轮证明与审计提交：[6b5c2f2](https://github.com/hang4309/open-math-research/commit/6b5c2f27cd1741a2ca8207d50afd6b499ff8203b)；完整 SHA：6b5c2f27cd1741a2ca8207d50afd6b499ff8203b。
- 本交接另作后续提交；最新 HEAD 以读取 PR 为准。

| 用途 | 文件 |
|---|---|
| 当前结论、条件与下一局部测试 | [Q Section 19](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#19-the-six-left-zero-right-boundary-remains-open-30-november-2026) |
| X5(6,0) 的十四个不同后继 | [边界台账](research/CRIM4_Q_SIX_LEFT_BOUNDARY.md) |
| 新 d=1 端点与失败的末项删除策略 | [短端点证明](research/CRIM4_Q_SIX_LEFT_TERMINAL_OBSTRUCTION.md) |
| 中央 X4(6,0) 的五个 no-one 条件 | [中央候选约化](research/CRIM4_Q_SIX_LEFT_CENTRAL_OBSTRUCTION.md) |
| 直接 D3 的六个 no-one 条件 | [D3 符号约化](research/CRIM4_Q_SIX_LEFT_D3_WITNESS_REDUCTION.md) |
| B6 的十后继与单个剩余条件 | [B6 约化](research/CRIM4_Q_SIX_LEFT_B6_REDUCTION.md) |
| 独立审阅与全新上下文核验 | [本轮审计](audit/CRIM4_Q_SIX_LEFT_BOUNDARY_REVIEW.md) |
| 当前计划 | [正值证明计划](research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md#current-q-checkpoint-the-six-left-zero-right-boundary) |

## 2. 本轮已证的正值与失败策略

新证 H=(1,2,1,1,0) 的 SG=2；共九个合法操作、八个不同后继，完整 mex 已闭合。
这只补旧 Four III.5 的 d=1 端点，与旧奇 d>=3 结果合并后得到
G(1,2,1,d,0)=2 对所有正奇 d 成立。旧域不重证，参数 1 的旧输入逐项核域。
共轭 H'=(2,1,1,0,1) 同为 2。

令 P_a=(1^a,2,1^(4-a))。a=0、1、2 三个目标各有实际 0/1/2 后继，故均至少为 3；
不指定精确值。P3、P4 的值 2 仍直接引用旧证明。

在 X5(6,0) 的七个尚未排二的孩子中，D4/D5/D6 的末项删除目标分别共轭于
P2/P1/P0，M12/M23/M34 删除到 P0/P1/P2，D7 删除到 S6=0。
所以七项都不能靠“删除末项得到 SG 2”闭合。这是该回复策略的失败证书，
不是父孩子排除 2 的证明，也没有减少七个未闭合项。

## 3. 父局面的完整状态

P=X5(6,0)=(1,1,1,1,1,1,5)。D_i 表示递减第 i 项，M_i,j 表示相邻合并。

| 已核验信息 | 孩子 |
|---|---|
| SG 0 | D1、删除末项 |
| 至少为 3，有明确 0/1/2 后继 | D2、M56、M67 |
| 不取 2，有旧 SG-2 末项删除回复 | D3、M45 |
| 仍须排除 2 | D4、D5、D6、D7、M12、M23、M34 |

尚可作为 SG-1 见证的九个候选是 D3,D4,D5,D6,D7,M12,M23,M34,M45；
没有一个在本轮被证明取 1。零后继已具备，但不能把父局面问题只剩下七项排二。

## 4. 两条精确条件路线与下一测试

中央候选 X4(6,0) 的完整十四后继中，八个 P，另一个至少为 3。
它取 1 当且仅当其 D3,D5,D7,M23,M45 五个孩子均不取 1。
特别保留 X3(6,0)!=1 这个未证条件，不能由 DFA 的 N 状态推出。
旧值给出 B_d=(1,1,0,1,1,d) 在正奇 d 时不取 1：消去零一步到 (1^4,d)=1。
因此中央 D3 合并到 B5 的尝试不能提供 SG-1 回复。

另一条路线直接取父局面的 D3：Y_d=(1,1,0,1,1,1,d)，奇 d>=3。
十三个操作产生十二个不同后继，其中四个 P、一个有固定 SG-1 回复、删除末项取 2。
Y_d 取 1 当且仅当六个显示在证明中的 U_i(d) 均不取 1；若任何一个取 1，Y_d 至少为 3。
这是全参数符号约化，没有声称 Y5=1。

在 d=5，U6(5)=B6=(1,1,0,1,1,6)。其十个不同后继除 V=(2,0,1,1,6)
外均已排除 1，并有零后继，故精确地有

G(B6)=1 当且仅当 G(V)!=1。

**下一局部测试：核验 V=(2,0,1,1,6) 是否取 SG 1。**
若 V=1，只闭合直接 D3 路线的 U6 条件，其余五个仍待证；若 V!=1，则 B6=1，
Y5 至少为 3，这条候选见证路线失败。不要把这条条件链等同于 X5(6,0)=2；
中央路线和其他见证候选独立保留。不展开游戏树或转向一般 X3/T 分类。

## 5. 固定结果、外部状态与审计

[完整 u=4 条带](research/CRIM4_Q_FOUR_LEFT_GENERAL_STRIP.md)仍为已证输入：
奇 d>=5、正偶 n>=2 时 G(X_d(4,n))=2；只在旧 n=2 定理中另含 d=3。
R M/E 偶参数域 c>=4，新 A M/E 仅 c>=6；旧 E_4(0) 单独可用。
用户原 C_d=(1,1,1,0,d,0,1)=2（奇 d>=3）和 M6,7 合并 d+2 的回复均保持已证。
本轮不重做这些证明，不把正右侧 SG-1 见证套到 v=0。
一般偶偶 X5、一般 Q 排二、精确 Q=3、阶梯结论均仍开放。

已核对 PR、公开 Claude issue 和可访问的个人 Gmail GitHub 通知。
最新公开审计仍为 [#15](https://github.com/hang4309/open-math-research/issues/15)，
其历史反引号问题已在本分支修复；个人邮箱仍只有旧 run 46286014849 通知。
没有新增属实的旧证明缺口。未访问工作邮箱，未发送邮件、issue 或 PR 评论。
实际 main ref 仍为 f82d7321cad795548e12c22adcfe503092250e91。

五份冻结稿分别经过独立 Reviewer 与全新上下文 Verifier；先核摘要，再读固定来源，
检查完整一步分类、共轭、实际回复、参数域、精确 DFA 闭合和 mex 逻辑。
两路各自编写并实际执行新的核验；终稿另绑定状态与链接差异。
没有 SG 求值/递归、参数扫表、游戏树展开、旧测试/证书或 CI 重跑。
提交使用 [skip ci]，PR 保持 Draft，不合并、不改 main。

下方历史总交接原字节保留，17,004 字节，SHA-256：
a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45。

## 6. 下一窗短提示

> 读 PR #5 最新 HANDOFF 与 Q Section 19，只继续 Q。
> 已证 u=4 正偶右侧条带不重做；X5(6,0) 仍缺 SG-1 后继和七项排二。
> 新短端点 H=(1,2,1,1,0)=2 已证；剩余七项的末项删除都不能给 SG-2 回复。
> 中央 X4(6,0)=1 有五个未证 no-one 条件；直接 D3 的 Y5=1 有六个。
> 下一局部测试 V=(2,0,1,1,6)：B6=1 iff V!=1；V=1 只解决 Y5 的一个条件。
> 不从 DFA 拒绝状态推正 SG，不假设 V=1 或 X4(6,0)=1，不展开游戏树。
> 核对新公开审计和个人邮箱 GitHub 通知，不访问工作邮箱；先修属实缺口。
> 不重跑旧证明/测试，不全文搬运旧聊天；独立核验后提交现有分支。
> PR #5 保持 Draft，不合并、不改 main。

---


## 以下完整保留原有总交接（历史快照）

原文来源：[main@f82d732/HANDOFF.md](https://github.com/hang4309/open-math-research/blob/f82d7321cad795548e12c22adcfe503092250e91/HANDOFF.md)。下方内容除修正 3 处反引号排版外逐字保留；其中“Current”“latest”“下一步”等措辞属于该旧快照，当前 Q 续接请以上文为准。

---

## Current live state — 30 November 2026 (UTC+8)

- Canonical repository: https://github.com/hang4309/open-math-research
- Current `main` head before this handoff refresh: `7872fb0b96208be63af4bac4bd038449e1f76a18`. Latest main Lean CI [run 46285903989](https://github.com/hang4309/open-math-research/actions/runs/46285903989) passed.
- Active research branch `crim4-staircase-sg-20261129` head: `9172061b1785705cc4b5d95355b536c7925c61a0`.
- Draft PR #5: open, Draft, unmerged. GitHub reports `mergeable=false` / `mergeable_state=dirty` against base SHA `719e5f86e362dec284885ec2377d2d35e4d380e6`; do not merge. It needs a separate base-sync/conflict-resolution pass before any future merge, and user approval is required.
- Latest completed CRIM finite-check CI [run 46286349753](https://github.com/hang4309/open-math-research/actions/runs/46286349753) passed at Q-note commit `8a30d5989fa347b06efb16dadc485fef5f6ae835`). It ran the C finite verifier, independent Python recursion, 17-state automaton transcription, exact odd one-domino base checker (totals 1, 3, 5), and Q total-five/cross-axis boundary checker. The one-domino checker assertion was corrected after the first run exposed an overly strong witness-key assertion; the failed development run [46286014849](https://github.com/hang4309/open-math-research/actions/runs/46286014849) is retained transparently.
- Latest branch Lean CI before the most recent note/plan updates: [run 46285598985](https://github.com/hang4309/open-math-research/actions/runs/46285598985), successful. Main Lean CI [run 46285903989](https://github.com/hang4309/open-math-research/actions/runs/46285903989), successful.
- Lean CI builds the repository's existing Lean targets; it does **not** formalize the CRIM positive-Grundy proofs. The Python scripts are exact finite base certificates, not infinite proofs.
- Claude Code audit issues [#6](https://github.com/hang4309/open-math-research/issues/6) and [#7](https://github.com/hang4309/open-math-research/issues/7) have been inspected and their requested documentation/base-case fixes are complete. The stable-range conjectures and the infinite Q/T/staircase proofs remain open.
- The Q note states the OAE/EAO definitions and source Theorems 1 and 2 with their exact hypotheses; the odd-spike P result is an application of those source theorems, not a new result.
- The one-domino note now separates odd totals 1, 3, and 5 as fixed base cases; its stable induction starts at total 7. The Q note has the corrected central-row merge and the exact finite total-5 base case.
- Existing hourly automation **Math GitHub Watch** remains enabled; reuse it rather than creating another.


# Research handoff — 2026-11-29

Canonical public repository: https://github.com/hang4309/open-math-research

This file is the restart point for a fresh ChatGPT conversation. Fetch current GitHub state before acting; SHAs and Actions statuses can change.

## Operating rule: prior-art gate

The user requires this order for every candidate:
1. Read the exact latest primary statement and version history.
2. Search GitHub first: repositories, code, issues, PRs, commits, releases, and equivalent formulations.
3. Search papers and cited-paper chains: arXiv, Crossref, Google Scholar/OpenAlex/Semantic Scholar where accessible, plus conventional literature.
4. Inspect apparent solutions rather than trusting titles or README claims.
5. Check connected Gmail for correspondence and GitHub notices.
6. Record search scope and positive prior art in a durable audit.
7. If the same result already has a public proof, kill the candidate. Do not duplicate it.
8. Only admitted candidates proceed to proof, exact computation, Lean formalization where appropriate, and public GitHub publication.

Keep these categories separate: infinite theorem, fixed-parameter certificate, finite computation, conjectural pattern, and application of an existing theorem. Finite checks are never an infinite proof. Do not merge a draft PR without user approval.

## Active target: CRIM staircase Grundy conjecture

Source: Bašić, Gottlieb, Krnc, *CRIM: A Natural Game on Integer Partitions*, [arXiv:2606.16828v1](https://arxiv.org/abs/2606.16828v1), Section 5.

For the staircase partition S_n=[n,n-1,...,1], the conjecture is:
- G(S_n)=0 for even n;
- G(S_n)=1 for n=1,3,5;
- G(S_n)=2 for odd n>=7.

The paper already proves the P/N status of staircases. The even case is known; the target is the exact positive Grundy values for odd staircases.

### Prior art

The staircase formula is the k=r-1 slice of the paper's square-rectair conjecture because R^(r-1)_(r,r)=S_r.

The bounded GitHub-first search found:
- a Lean refutation of the broader square-rectair formula only at the unrelated boundary r=1,k=0; this does not refute the staircase slice r>=2;
- Raghav's public finite boundary-word computation, confirming staircases through n=15, but not an infinite proof;
- no public infinite proof or Lean theorem of the exact staircase formula in the bounded search;
- Omega Institute issue #34411 is about padded staircases, not this ordinary staircase target;
- near-square rectair counterexamples concern a different family.

Full record: [CRIM4_STAIRCASE_SG_PRIOR_ART.md](audit/priority/CRIM4_STAIRCASE_SG_PRIOR_ART.md).

### Structural reduction

Encode a partition by bottom-to-top row-length increments c_1=s_1 and c_i=s_i-s_(i-1). The legal CRIM moves become:
1. decrement a positive increment by one (trim leading zero increments if the first becomes zero);
2. merge adjacent increments by replacing them with their sum;
3. delete the last increment.

This is a merge-and-decrement composition game, not a disjunctive sum.

The staircase is the all-ones sequence. Deleting a row gives S_(n-1) for the top row, and otherwise gives
P(a,b)=(1^a,2,1^b)=S_a ⋄ [2] ⋄ S_b,
where a=n-i, b=i-2 and a+b=n-2.

It is sufficient to prove the odd-sum formula:
- G(P(a,b))=3 when a+b=1 or 3;
- for odd a+b>=5, G(P(a,b))=3 if a>b and G(P(a,b))=1 if a<b.

Then the staircase follower set is {0,3} for n=3,5 (mex 1), and {0,1,3} for odd n>=7 (mex 2). The central decrement 2->1 gives an even staircase, hence SG 0.

### Four child-family conjectures and current proof status

Use the increment encoding in [CRIM4_COMPOSITION_GAME.md](research/CRIM4_COMPOSITION_GAME.md). The four option families from the one-domino parent are:
- `Z_L(u,v,w)=(1^u,0,1^v,2,1^w)`, with `u>=1`;
- `Z_R(u,v,w)=(1^u,2,1^v,0,1^w)`;
- `D(a,b,c)=(1^a,2,1^b,2,1^c)`;
- `T(a,b)=(1^a,3,1^b)`.

**Infinite P/N classification already proved by application of prior public work:**
- `Z_L` is a P-position iff `u,w` have opposite parity;
- `Z_R` is a P-position iff `u,w` have the same parity;
- `D` is a P-position iff `a,c` have the same parity;
- `T` is a P-position iff `a,b` have opposite parity;
- `P(a,b)=(1^a,2,1^b)` is never a P-position.

Source: Raghav's public [R07 CRIM solution](https://github.com/raghavs1729/Research-Math/blob/2fbe0ded702af68698f28916cbdf5a5f3521caef/2026-11-number-theory-q-series/07-other/conj-sweep/R07-crim.md), which itself records earlier public boundary-word work by Zijian Zeng. We claim neither the automaton nor its P/N theorem as new. Exact transition derivation: [CRIM4_AUTOMATON_FAMILY_REDUCTION.md](research/CRIM4_AUTOMATON_FAMILY_REDUCTION.md). Its transcription audit passed 37,884 parameter tuples through total 40 in [run 46238697015](https://github.com/hang4309/open-math-research/actions/runs/46238697015); the finite audit is a typo guard, while the infinite P/N conclusion follows from the cited automaton theorem and symbolic transitions.

**Positive-Grundy formulas remain conjectural.** The current finite-data targets are:
- `Z_L`: for even `u+v+w>=6`, SG 2 when `v` is even (equivalently outer lengths same parity); SG 0 when `v` is odd.
- `Z_R`: for even `u+v+w>=6`, SG 2 when `v` is odd (equivalently outer lengths opposite parity); SG 0 when `v` is even.
- `D`: for odd `a+b+c>=5`, SG 2 when `b` is even (equivalently outer lengths opposite parity); SG 0 when `b` is odd.
- `T`: for even `a+b>=6`, SG 2; its odd-total branch is SG 0 by the P/N theorem.
- Even-sum `P(a,b)`: finite data suggest the off-diagonal 1/3 split and diagonal exceptions/values recorded in [CRIM4_ONE_DOMINO_OPTIONS.md](research/CRIM4_ONE_DOMINO_OPTIONS.md). None of these positive-nimber formulas is yet proved for all parameters.

### Proven subfamilies from source theorems

[CRIM4_PROVED_SUBFAMILIES.md](research/CRIM4_PROVED_SUBFAMILIES.md) preserves direct infinite deductions from the original paper's OAE, EAO even-rank, and balanced-rectair meld results:
1. `G(T(a,b))=0` for odd `a+b`;
2. `G(Z_R(u,v,w))=0` for arbitrary `v` when both outer lengths are even;
3. `G(Z_R(u,0,w))=0` when both outer lengths are odd;
4. `G(D(0,b,0))=0` for odd `b`.

These are useful independent cross-checks, but the public automaton gives the stronger complete P/N classification above.

### T-family attack: exact option taxonomy

Target: prove `G(T(a,b))=2` for even `a+b>=6`.

Dedicated note: [CRIM4_T_FAMILY_OPTION_AUDIT.md](https://github.com/hang4309/open-math-research/blob/crim4-staircase-sg-20261129/research/CRIM4_T_FAMILY_OPTION_AUDIT.md). It exhaustively classifies every legal move from `T(a,b)` into:
- end reductions to a P-position;
- central decrement to `P(a,b)`;
- zero-gap families `U_L/U_R`;
- mixed two-domino/three families `V_L/V_R`;
- single-4 family `Q`.

For the candidate SG-1 option from `T(a,b)`:
- if `a>b`, decrement the left 1 adjacent to the 3, giving `U_L(a-1,0,b)`;
- if `a<=b`, decrement the second 1 to the right of the 3, giving `U_R(a,1,b-2)` (here `b>=3) because `a+b>=6) is even).

The candidate child has finite SG 1 and its own local mex mask passed the checked ranges. The parent T positions have finite option SG union `{0,1,3,4,5}`, so the observed mex is 2. **The infinite no-SG-2 proof for every option remains open.**

Finite audit details from [run 46246815508](https://github.com/hang4309/open-math-research/actions/runs/46246815508), successful:
| Option family | Instances across 40 parents | Observed SG values |
|---|---:|---|
| End reductions | 76 | `{0}` |
| `P(a,b)` | 40 | `{1,3,4,5}` |
| `U_L` | 154 | `{1,3}` |
| `U_R` | 190 | `{1,3}` |
| `V_L` | 154 | `{1,3}` |
| `V_R` | 154 | `{1,3,4,5}` |
| `Q` | 72 | `{3}` |

Total: 840 child instances. The checker verifies that the symbolic option-family list exactly equals literal deletion of each boundary-word letter. It is finite evidence only, not an infinite theorem.

### Finite verification scope

- All-parity P/N automaton transcription audit: [run 46238697015](https://github.com/hang4309/open-math-research/actions/runs/46238697015), 37,884 tuples through total 40.
- T-family C mex check: [run 46245096213](https://github.com/hang4309/open-math-research/actions/runs/46245096213), 40 splits at totals 6, 8, 10, 12.
- Independent Python T-family mex/witness check: [run 46245359361](https://github.com/hang4309/open-math-research/actions/runs/46245359361), same 40 splits and 1,062,270 memoized states.
- Exact taxonomy vs literal boundary-word deletion and category-wise SG audit: [run 46246815508](https://github.com/hang4309/open-math-research/actions/runs/46246815508), 40 parents / 840 children.
- Latest branch Lean CI [run 46247012920](https://github.com/hang4309/open-math-research/actions/runs/46247012920) and latest main Lean CI [run 46247202852](https://github.com/hang4309/open-math-research/actions/runs/46247202852) both passed. These build the repository's existing Lean targets; **they do not formalize the CRIM proofs**.

### Next CRIM work: exact continuation order

1. Start from [CRIM4_T_FAMILY_OPTION_AUDIT.md](research/CRIM4_T_FAMILY_OPTION_AUDIT.md), not from old chat summaries.
2. Prove the `Q` family (single increment 4) first; finite data show SG 3 in all 72 T-child instances.
3. Prove `U_L/U_R` families next; finite data show values in `{1,3}` on the T-child ranges.
4. Prove `V_L` then `V_R`; finite data show `V_L` in `{1,3}`, `V_R` in `{1,3,4,5}`.
5. Prove the required positive Grundy values of `P(a,b)` independently; the P/N automaton only says these positions are non-P.
6. Use those family lemmas to prove that no legal option of `T(a,b)` has SG 2, then establish the mex 2 result. Do not promote T to a theorem before this is complete.
7. Only after T, attack `Z_L/Z_R`, then `D`, then close the one-domino/staircase induction.
8. Formalize the stable combinatorial lemmas in Lean; do not mistake the existing repository-wide Lean CI for a CRIM formalization.
9. Keep PR #5 Draft. Do not merge without user approval.

## Other research lines

### MNS Conjecture 4.2
Source: [arXiv:2605.19083v2](https://arxiv.org/abs/2605.19083v2). The elementary proof and Lean formalization are in Main.lean. Latest repository-wide Lean CI run 46206729336 passed; theorem axiom closures contain only propext, Classical.choice, and Quot.sound. This is a formal proof candidate, not a global priority or peer-review claim.

### Gupta Conjecture 5.18
Source: [arXiv:2606.22614v3](https://arxiv.org/pdf/2606.22614v3). The exact fixed case (d,s)=(10,5) certificate was merged in [PR #4](https://github.com/hang4309/open-math-research/pull/4). Three transfer engines agreed; beta_4=2896 and beta_5=beta_6=beta_7=0, with hold-outs. Strict CI: [run 46197059543](https://github.com/hang4309/open-math-research/actions/runs/46197059543). This is one fixed-case computational certificate, not a proof of the uniform conjecture. A printed Appendix-B p_10 coefficient / interpolation-code affine discrepancy is disclosed in the result note and still merits author clarification.

### Killed duplicates
- OEIS A343368 Conjecture 1: already disproved in public Python/C and Lean repositories: [disproof](https://github.com/guirguispierre/oeis-a343368-disproof), [Lean proof](https://github.com/guirguispierre/oeis-a343368-lean). Draft PR #3 was closed. Do not duplicate.
- OEIS A397434: complete paper proof and multiple public Lean proofs found in [HorneSci/oeis-proofs](https://github.com/HorneSci/oeis-proofs), [lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents), and [trureturing](https://github.com/the-omega-institute/trureturing). See [audit](audit/priority/OEIS_A397434_PRIOR_ART.md). Do not duplicate.

## GitHub mail monitoring

Hourly automation **Math GitHub Watch** is enabled:
- ID: Automation_5d8191847f2081919122cff2b215157f
- Timezone: Asia/Shanghai
- It checks Gmail for GitHub Actions, CI annotations, PR reviews/comments, merge conflicts, security notices, issues/releases, and cross-checks live GitHub status/commit SHA.
- Reuse it; do not create a duplicate.

An earlier Gmail search surfaced a cluster of old CRIM failure notifications for commits through fb3cb23; treat those as historical. The latest Gmail search returned no new GitHub/CRIM notices. No PR #5 review comments were present at the last check.

## GitHub state at handoff preparation

- `main` head before this handoff refresh: `7872fb0b96208be63af4bac4bd038449e1f76a18`.
- CRIM branch `crim4-staircase-sg-20261129` head: `9172061b1785705cc4b5d95355b536c7925c61a0`.
- PR #5: open, Draft, unmerged; currently `mergeable_state=dirty`. Do not merge. The branch's base SHA is behind current main and needs explicit conflict-resolution work.
- Claude audit issues #6 and #7: requested fixes completed; see issue comments and commits on the CRIM branch. Both issues can be closed as completed without implying that the infinite conjecture is solved.
- CRIM finite-check workflow [run 46286349753](https://github.com/hang4309/open-math-research/actions/runs/46286349753) passed. It checks finite base cases and transcription only; it does not prove unbounded positive-Grundy formulas.
- Main Lean CI [run 46285903989](https://github.com/hang4309/open-math-research/actions/runs/46285903989) passed. Existing Lean targets do not formalize CRIM.
- Re-fetch refs, PR, Actions, and issue comments when starting the next window; these identifiers are a snapshot, not permanent truth.

## Fresh-window startup

Read this file first, then fetch current `main`, branch `crim4-staircase-sg-20261129`, PR #5, and the latest Actions runs. Do not repeat the prior-art search or the P/N automaton derivation unless new evidence requires it.

**Paste this exact instruction in the next window:**

`Read HANDOFF.md, verify the latest GitHub branch/PR/CI state, then continue CRIM T-family positive-Grundy proofs from CRIM4_T_FAMILY_OPTION_AUDIT.md. Start with the Q family; prove it symbolically, not by extending finite tables. Keep PR #5 Draft.`


