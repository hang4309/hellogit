# Q 模块最新交接 — 2026-11-30（UTC+8）

**本轮承接旧 F 族，将 X5(4,2) 的八个未闭合排除条件减为四个。**
左接口、末端合并、第一个与中间的左侧合并孩子已经关闭；完整
X5(4,2)=2、整个 u=4 条带、一般 Q 不取 2及精确 Q=3 仍未证明。

**下一窗只继续 Q。选定位置是**
$$
Z_5=(1,1,1,0,5,1,1),\qquad G(Z_5)\ne2.
$$
这个排除尚未证明。删除末尾 1 的候选回复已被严格否定，不能再把它当作 SG-2 回复。下文给出四个可能的单步 SG-2 回复以及另一条完整 mex 路径。

原总交接历史段除修正 3 处反引号排版外逐字保留；见本轮 [issue #15 修正](https://github.com/hang4309/open-math-research/commit/58c5a5cbb7adf9173e71f47709b0449a51d23286)。此前 Q 交接可在
[2bda035](https://github.com/hang4309/open-math-research/blob/2bda03505c880ad7cfcc0e0cf4c1bf97a17bdfbc/HANDOFF.md)
读取；其“八个剩余孩子”已由本节更新。无需搬运旧聊天或重做此前证明。

## 1. 分支与固定版本

- 唯一工作分支：crim4-staircase-sg-20261129。
- [PR #5](https://github.com/hang4309/open-math-research/pull/5) 本轮读取时为 open、Draft、未合并；继续保持 Draft，不合并、不改 main，不同步基线或处理合并冲突。
- 本轮数学提交：[2f3ac6f](https://github.com/hang4309/open-math-research/commit/2f3ac6fd94038972b137f3235d7901acfa12225e)，完整 SHA：2f3ac6fd94038972b137f3235d7901acfa12225e。本交接另作后续提交，实际最新 HEAD 从 PR 读取。
- 上轮 F 族与四左 1 基础闭合：[7e2840e](https://github.com/hang4309/open-math-research/commit/7e2840e900d432d126c831f420d077f8dfd6055a)；先行审计修正：[cfbce8c](https://github.com/hang4309/open-math-research/commit/cfbce8cdcc91f74368b9e0dc856d51dada21d583)。

新窗口先读本交接和 Q 总笔记 Section 12，然后按所需引用阅读证明：

| 用途 | 文件 |
|---|---|
| 当前证明范围与四个剩余条件 | [Q 总笔记 Section 12](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#12-four-boundary-exclusions-closed-four-remain-30-november-2026) |
| 下一处左零断点、失败回复及完整十二孩子 | [CRIM4_Q_LEFT_ZERO_BOUNDARY.md](research/CRIM4_Q_LEFT_ZERO_BOUNDARY.md) |
| 三左 1 接口回复 | [CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md](research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md) |
| 末端 SG-2 回复及独立前提 | [CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md](research/CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md)、[CRIM4_Q_TERMINAL_TWO_SUPPORT.md](research/CRIM4_Q_TERMINAL_TWO_SUPPORT.md) |
| 第一个左合并孩子的 SG-1 值 | [CRIM4_Q_FIRST_LEFT_MERGE.md](research/CRIM4_Q_FIRST_LEFT_MERGE.md) |
| 当前计划 | [正值证明计划](research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md#current-q-checkpoint-four-base-exclusions-remain) |
| 本轮审计、真实缺口及修复记录 | [CRIM4_Q_CONTINUATION_REVIEW_2026-11-30.md](audit/CRIM4_Q_CONTINUATION_REVIEW_2026-11-30.md) |

上述文件均包含在固定数学提交 2f3ac6f 中。旧 Old/S2/Four/Closure 输入保持原数学正文，按需调用，不重建 P/N 自动机或旧有限 SG 证书。

## 2. 已经闭合的前序结果

沿用
$$
X_d(a,b)=(1^a,d,1^b),\qquad Q(a,b)=X_4(a,b).
$$
合法走法为正增量减一并修剪开头零、合并相邻增量、删除末尾增量。

上一轮已经证明
$$
G(1^4,3,0,1)\ne2,
$$
$$
G(1^4,c,1^q,0,1)=2
\quad(c\ge4\text{ 偶},\ q\ge0),
$$
$$
G(1^4,d,1^q,0,0,1)=2
\quad(d\ge5\text{ 奇},\ q\ge0),
$$
以及
$$
G(X_c(4,b))\ne2
\quad(c\ge4\text{ 偶},\ b\ge1).
$$
这些无界结论继续有效，完整证明在
[四左 1 基础闭合](research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md)。
不扩张到 c=2、q>=1，也不假定任意 OAE 前缀保持正 SG 值。

## 3. 本轮新证明

### 3.1 左接口

接口笔记完整证明
$$
G(1,1,1,c,1)=
\begin{cases}
1,&c\ge1\text{ 奇},\\
2,&c\ge2\text{ 偶}.
\end{cases}
$$
所以 X_c(3,2) 删除最终 1 即到值 2，给出所有偶 c>=2 的排除。
结合旧 S2 (8.4)，对偶 c>=4、正偶 v，
$$
G(X_c(3,v))\ne2.
$$
因此 u=4、正偶 v 的中央 X4(4,v)、左接口 X6(3,v) 和右接口
X6(4,v-1) 三类排除现已全部成立。

### 3.2 末端与两个左合并孩子

对所有奇 d>=3，本轮完整证明
$$
G(1,2,1,d,2)=2,\qquad G(2,1,1,d,1,1)=1.
$$
前者分别供给
$$
(1^4,d,2)\longrightarrow(1,2,1,d,2),
$$
$$
(1,2,1,d,1,1)\longrightarrow(1,2,1,d,2)
$$
两条 SG-2 回复。因而这两个父局面都不取 2；第二条精确 SG-1
公式处理第一个左侧合并孩子。这里没有给上述父局面赋未证明的精确值。

### 3.3 实质缺口及修复

独立审阅拒绝了第一左合并稿中一处错误：J_d=(1^3,d,0,0)
被误判为 P，实际 DFA 终态为 9。修订稿明确改为：先证明
L_d=(2,1,d,0,0) 的全部孩子为 P，故 G(L_d)=1；J_d 合并头两个
1 到 L_d，因此 J_d 不取 1。这个合法回复补足原 mex，而没有沿用
错误零值。修订稿又经独立复核。

另一处支持稿将三次同目标合并误写为“两次”，已改为三次。
审阅记录区分原始缺口与发布稿结论；不把有限转录检查当作数学证明或形式化认证。

## 4. X5(4,2) 还剩四个排除条件

当前主目标仍为
$$
G(X_5(u,v))=2
\quad(u,v\ge0\text{ 均偶},\ u+v\ge6).
$$
完整等式仍只在 u=0、偶 v>=6 与 u=2、偶 v>=4 上证明。
对偶 u>=4、正偶 v，SG-0 和 SG-1 见证早已成立；对偶 u>=6、v=0，
SG-1 见证仍缺失。

X5(4,2) 的十四种不同孩子中，十种已经证明不取 2。剩下的恰为：

| 类型 | 尚需排除值 2 的孩子 |
|---|---|
| 第一个内部左零 | (1,0,1,1,5,1,1) |
| 第二个内部左零 | (1,1,0,1,5,1,1) |
| 第三个内部左零，当前选定 Z5 | (1,1,1,0,5,1,1) |
| 最后一个左合并孩子 | (1,1,2,5,1,1) |

由于父局面已有零、一见证，**X5(4,2)=2 当且仅当这四个孩子全都不取 2**。
这只是 v=2 的精确归约；更大的偶 v 尚有其他内部孩子要处理，不能宣称完整
u=4 条带已证。

## 5. 选定 Z5 的精确断点

对奇 d>=3，定义
$$
Z_d=(1^3,0,d,1,1),\qquad K_d=(1^3,0,d,1).
$$
左零边界笔记已证明
$$
G(1,2,0,d,1)=2,\qquad G(K_d)\ge3.
$$
因此 Z_d 删除最后 1 到 K_d 的路线严格失败。S2 提升也不能直接用：
G(1,0,d,1)=2，但 G(3,0,d,1)=1，两个配对目标值不相同。

Z_d 的十二个不同孩子中，八个已排除值 2；可能的单步 SG-2 回复只剩：

| 记号 | 候选孩子 |
|---|---|
| A_d | (1,1,0,d,1,1) |
| B_d | (1,0,1,0,d,1,1) |
| C_d* | (1,1,1,0,d,0,1) |
| D_d* | (2,1,0,d,1,1) |

这些是 Z_d 的孩子，**不是**上一节 X5(4,2) 的四个剩余孩子。
四候选的精确值均未在本轮证明。

Z_d 已知有零选项。因此完整逻辑是：
$$
G(Z_d)\ne2
\iff
[\text{Z}_d\text{ 没有 SG-1 孩子}]
\ \lor\
[\text{上表四候选至少一个为 SG 2}].
$$
两条路径都未闭合。不能把“存在 SG-2 回复”误当作 G(Z_d)!=2 的必要条件，
也不能未经证明假设 Z_d 已有 SG-1 孩子。

## 6. 本轮外部状态与复查边界

本轮重新核对 PR、按更新时间排列的公开 issue 及已连接的个人邮箱。
PR 起点为 2bda035。初次核对时没有新增审计，提交前复查出现
[issue #15](https://github.com/hang4309/open-math-research/issues/15)，指出历史交接的三处反引号未闭合。
已在研究分支提交 58c5a5c 修复三处排版并改正保留说明；数学内容、SHA、运行号和来源链接不变，main 未改。
个人邮箱最新相关通知仍是旧 run 46286014849 的失败通知。没有访问工作邮箱，没有重新连接授权，
也没有发送邮件或 issue 评论。上轮 #12 范围修正与 #9 局部排版修复保持有效；
其他模块/main 事项未处理。

新证明采用与起草分离的审阅，并对修订稿作独立复核。
附带脚本只核对已列符号走法、共轭及 DFA 恒等式，不求 SG、不递归搜索、
不扫描参数。未重跑旧证明、旧有限证书或 CI；提交使用 [skip ci]。
没有 Lean 形式化或全球原创性认证的新声明。

## 7. 可复制的下一窗提示

> 读取 PR #5 研究分支最新 HANDOFF.md，从 Q 总笔记 Section 12 续接。
> 先核对是否出现新的公开审计或个人邮箱 GitHub 通知，不访问工作邮箱。
> 旧 B/F 基础、三左 1 接口、终端二回复、第一个左合并 SG-1 已证，勿重做。
> X5(4,2) 仍有本交接列出的四个孩子需排除值 2；当前只攻其中
> Z5=(1,1,1,0,5,1,1)。其删末1回复已证明失败；按左零边界笔记的完整
> 十二孩子表，尝试四候选中的真实 SG-2 回复，或完整排除所有 SG-1 孩子。
> 不把这两条路线混同，不假定四候选的值，不扩大有限 SG 扫表。
> 符号证明经独立核验后提交原研究分支，及时更新交接；PR #5 保持 Draft，
> 不合并、不改 main、不切模块、不全文搬运旧聊天。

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


