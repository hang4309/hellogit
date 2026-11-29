# Q 模块最新交接 — 2026-11-30（UTC+8）

**旧断点已经闭合：**
$$
\boxed{G(1^4,3,0,1)\ne2.}
$$
本轮进一步证明了两条无界受限 F 等式，以及
$$
\boxed{G(X_c(4,b))\ne2\quad(c\ge4\text{ 偶},\ b\ge1).}
$$
因此整条 **Q(4,b) 不取 2（b>=1）** 已有符号证明。下一窗只继续 Q，承接这些结果推进偶偶 X5 的 u=4 部分；完整 X5 主引理、一般 Q 不取 2、精确 Q=3 均未证明。

下方原有总交接除修正 3 处反引号排版外逐字保留为历史记录。它的旧 SHA、邮件/CI 快照和启动提示不代表当前断点。前一版 Q 交接可在用户指定的 [06c127f 固定版本](https://github.com/hang4309/open-math-research/blob/06c127f867f866950712377ec5a25139c9a8f7f0/HANDOFF.md) 查阅；无需搬运旧聊天或重做其中已证部分。

## 1. 分支、固定版本与读取顺序

- 仓库：[hang4309/open-math-research](https://github.com/hang4309/open-math-research)。
- 唯一工作分支：`crim4-staircase-sg-20261129`。
- [PR #5](https://github.com/hang4309/open-math-research/pull/5) 本轮核验为 open、Draft、未合并；继续保持 Draft，不合并、不改 main，不同步基线或处理合并冲突。
- 本轮数学提交：[7e2840e](https://github.com/hang4309/open-math-research/commit/7e2840e900d432d126c831f420d077f8dfd6055a)，完整 SHA：`7e2840e900d432d126c831f420d077f8dfd6055a`。本交接另作后续提交；实际最新 HEAD 从 PR #5 读取。
- 先行审计修正：[cfbce8c](https://github.com/hang4309/open-math-research/commit/cfbce8cdcc91f74368b9e0dc856d51dada21d583)。

新窗口先读 PR 最新 HEAD 的本文件，再按需要读取：

| 用途 | 文件 |
|---|---|
| 本轮完整新证明 | [CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md](research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md)；[固定数学版本](https://github.com/hang4309/open-math-research/blob/7e2840e900d432d126c831f420d077f8dfd6055a/research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md) |
| 当前汇总及八个剩余孩子 | [Q 总笔记 Section 11](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#11-four-left-one-base-closed-and-restricted-f-domains-proved-30-november-2026) |
| 主目标范围 | [正值证明计划的 Current Q checkpoint](research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md#current-q-checkpoint-the-four-left-one-base-is-closed) |
| 新证明的独立审阅、输入哈希与复查方法 | [CRIM4_Q_BASE_CLOSURE_REVIEW.md](audit/CRIM4_Q_BASE_CLOSURE_REVIEW.md) |
| 本轮 issue / 个人邮箱 / 旧证明审计 | [CRIM4_Q_REVIEW_2026-11-30.md](audit/CRIM4_Q_REVIEW_2026-11-30.md) |
| 已接受的先前归约，原来的 B 条件现已解除 | [四左 1 归约](research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md) |
| 按需调用，勿重新证明 | [两左 1 引理](research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md)、[裸后缀与 SG-1 辅助引理](research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md) |

旧四左 1 归约正文不作重写，保持其审阅哈希 `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e`；其中“B 尚未证明”是前一提交的历史状态，以上新证明已取代这一状态。

## 2. 审计结论及已经修正的事项

本轮先核对 PR、Claude 审计 issues 及可访问的个人 Gmail GitHub 通知，未访问工作邮箱。个人邮箱项目搜索得到 15 封 Actions 失败通知（13 封 CRIM、2 封 OEIS），没有找到审计 issue 的正文邮件。数学审计内容取自公开 issue，不能把通知邮件表述成另一份数学审计报告。

- [Issue #12](https://github.com/hang4309/open-math-research/issues/12) 属实：中间方形对所有 v>=0 都 balanced；相应 Z_R 条件应为 u、w 偶，v 任意。已修正 staircase 计划的四处过窄表述。旧条件是正确子域，因此这是范围说明修正，不是推翻正值定理。
- [Issue #9 的最新补充](https://github.com/hang4309/open-math-research/issues/9#issuecomment-7260689524) 所指 Q 笔记、正值计划、旧 one-domino 表格中的数学排版已修正。该 issue 的其他项目清理未处理，未关闭整个 issue。
- #6、#7 已关闭的阈值/基础修复保持有效。#10 Gupta、#11 Lean CI、#13 OEIS 及其他分支/main 事项不属于本次 Q 范围。
- [Issue #14](https://github.com/hang4309/open-math-research/issues/14) 审计的 CRIM 版本是 `7777355`，不能当作对后续两左 1 / 四左 1 新证明的认证。本轮对实际使用的新旧 Q 依赖另作了独立审阅。
- 邮箱最新相关失败通知对应旧 [run 46286014849](https://github.com/hang4309/open-math-research/actions/runs/46286014849)：过强的 witness-key 断言失败，已由后续修复处理。本轮查到的最近已完成分支有限检查 [run 46291772192](https://github.com/hang4309/open-math-research/actions/runs/46291772192) 在 `6316eec` 成功；它不是当前新数学证明的 CI。

本轮没有重跑旧 SG 枚举、参数扫表或旧有限证书，也没有改动 CI。提交采用 `[skip ci]`。没有向他人发送邮件、issue 评论或关闭 issue。

## 3. 新证明的准确结论

沿用增量编码
$$
X_d(a,b)=(1^a,d,1^b),\qquad Q(a,b)=X_4(a,b).
$$
G 为 normal-play Sprague–Grundy 值。合法走法是正增量减一并修剪开头零、合并相邻增量、删除末尾增量。

### 3.1 原基础断点

新证明分别建立 c=2 所需的较小前缀值，完整证明
$$
G(C_*)=G(1^4,2,0,1)=2,\qquad G(1^4,2,0,0)=1.
$$
其最后一个特殊孩子 P*=(1^5,0,1) 合并第三、第四个左侧 1，回复到新证的 Z=(1,1,2,1,0,1)，且 G(Z)=2。该排除由新的完整符号 mex 论证给出，不使用旧 total-five 有限证书。

于是 B=(1^4,3,0,1) 递减中央 3，一步到 C*，故 G(B)!=2。未求 B 的精确值。旧归约的 Part IV 立即推出 F_q=(1^4,4,1^q,0,1) 对所有 q>=0 都有值 2。

### 3.2 无界推广和 Q 的新条带

进一步对中央偶数和 q 作严格下降的归纳，得到
$$
\boxed{G(1^4,c,1^q,0,1)=2
\quad(c\ge4\text{ 偶},\ q\ge0),}
$$
$$
\boxed{G(1^4,d,1^q,0,0,1)=2
\quad(d\ge5\text{ 奇},\ q\ge0).}
$$
偶数 c 的 q=0 归纳在 c=4 时用新证 A_2(0)=C*；没有宣称 c=2、q>=1 的第一条公式，也没有假设任意 OAE 前缀保持正 SG 值。

对偶 c>=4、b>=2，从 X_c(4,b) 递减右侧倒数第二个 1，到达第一族的 q=b-2；b=1 则删除最后的 1 到旧行值 2。因此
$$
G(X_c(4,b))\ne2\quad(c\ge4\text{ 偶},\ b\ge1).
$$
特别得到 Q(4,b)!=2 的整条无界域，尚不赋 Q 的精确值。

### 3.3 审阅与计算的边界

新证明经过与起草者分离的第一轮审阅，以及未读前一审阅意见的独立复核；v2 与发布稿均未发现待修复的 P0/P1/P2 问题。早期草稿的 G(3,0,0)=1 笔误已改为正确的 0，且重新核对相关 mex；发布稿不含这一错误。

发布稿 SHA-256：`ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9`。

复查脚本 [crim4_q_base_closure_moves_check.py](audit/crim4_q_base_closure_moves_check.py) 只验证已列的有限走法、共轭、DFA 零值和域条件；实际运行全部匹配。它不计算 SG、不递归搜索、不扫参数，不能替代无界归纳。这里没有 Lean 或其他形式化内核认证。公开 P/N 定理和既有输入的归属保持原说明，不新增全球原创性断言。

## 4. 主目标及下一处精确断点

当前主目标仍为
$$
G(X_5(u,v))=2
\quad(u,v\ge0\text{ 均偶},\ u+v\ge6).
$$

| 参数域 | 已证 | 尚缺 |
|---|---|---|
| u=0，偶 v>=6 | 精确 SG=2 | 无 |
| u=2，偶 v>=4 | 精确 SG=2 | 无 |
| 偶 u>=4，偶 v>=2 | SG-0、SG-1 的选项 | 完整 no-SG-2 条件；u=4 的部分孩子本轮已关闭 |
| 偶 u>=6，v=0 | SG-0 的选项 | SG-1 见证及完整 no-SG-2 条件 |

下一步留在 u=4、偶 v>=2。中央孩子 X4(4,v) 与右界面 X6(4,v-1) 已由本轮统一排除 2。左界面 X6(3,v) 由旧 S2 (8.4) 在偶 v>=4 时关闭，**v=2 的 X6(3,2) 仍待证明不取 2**。

但这不是完整 X5 的单一剩余条件。X5(4,2) 的 14 种不同孩子中，目前论证处理了 6 种；其余恰为以下 8 种：

| 类型 | 仍需排除值 2 的孩子 |
|---|---|
| 三个内部左侧递减 | `(1,0,1,1,5,1,1)`、`(1,1,0,1,5,1,1)`、`(1,1,1,0,5,1,1)` |
| 三个左侧相邻合并 | `(2,1,1,5,1,1)`、`(1,2,1,5,1,1)`、`(1,1,2,5,1,1)` |
| 左界面 | `(1,1,1,6,1,1)=X6(3,2)` |
| 末端右侧合并 | `(1^4,5,2)` |

对右零缺口 ZR5(4,q,r)=(1^4,5,1^q,0,1^r)，在偶偶父局面中 r=0 已由旧 SG-1 引理处理；r=1 用中央 5->4 回复单零 F；r=2 用尾部倒数第二个 1->0 回复双零 F。r>=3 尚未全部处理。对偶 v>=4，部分左零/左双孩子可回复 X5(2,v) 或 X7(2,v)；在 v=2 时这两个回复都已知不是 2，不能沿用该办法。不要把上述局部进展写成完整 u=4 主引理已证。

## 5. 可直接复制的下一窗提示

> 先读 PR #5 最新 HEAD 的 HANDOFF.md，核对公开审计 issue 及可访问的个人邮箱 GitHub 通知，不访问工作邮箱。若有新证据，先核实并修复确实影响 Q 的缺口。随后只攻 Q：旧 B=(1^4,3,0,1) 不取 2 已闭合，四左 1 的单零/双零 F 族及偶 c>=4、b>=1 的 X_c(4,b) 不取 2 均已证明，勿重做。承接这些结果继续偶偶 X5 的 u=4、v>=2；SG-0/1 见证、中央和右界面排除已齐，左界面 X6(3,2) 与本交接列出的其余孩子仍待处理。X5(4,2) 还有八个排除条件，不能写成只剩一个局面。只用符号证明推进，勿扩大有限 SG 扫表、勿重做旧证明、勿搬运全文旧聊天。成果提交现有研究分支，PR #5 保持 Draft，不合并、不改 main，也不开 T/U/V 或奇奇 X5 新模块。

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


