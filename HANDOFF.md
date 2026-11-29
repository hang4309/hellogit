# Q 模块最新交接 — 2026-11-30（UTC+8）

**下一窗只继续 Q，不开新题。当前入口是单个局面的排除条件**
$$
\boxed{G(1,1,1,1,3,0,1)\ne2,}
$$
**它仍未证明。** 已证明的是下述等价归约及其无界辅助引理，不能把等价关系写成目标已经成立。

本节是当前研究分支的最新 Q 交接。下方原有总交接完整保留为历史记录；其中旧分支 SHA、CI/邮件快照以及旧的启动提示，不代表本轮重新核验的状态，也不替代本节的 Q-only 续接范围。

## 1. 仓库、分支与读取顺序

- 公开仓库：[hang4309/open-math-research](https://github.com/hang4309/open-math-research)。
- 研究分支：`crim4-staircase-sg-20261129`。
- [PR #5](https://github.com/hang4309/open-math-research/pull/5)：准备本交接时已核验为 **open、Draft、未合并**。继续保持 Draft，不合并、不改 main，不做分支基线同步或冲突处理。
- 最新数学证明提交：[d4d9c25](https://github.com/hang4309/open-math-research/commit/d4d9c256206a3c81cdbc196a10e167403f781688)，完整 SHA：`d4d9c256206a3c81cdbc196a10e167403f781688`。这是本次交接提交的父版本；含本交接的实际 HEAD 应重新从 PR #5 读取。
- 上一个已证两左 1 参数族的提交：[23ad8b3](https://github.com/hang4309/open-math-research/commit/23ad8b37166d35e1f6aba6aaddc140eaa398dce0)。
- 本研究分支在上述数学 HEAD 尚无根目录 HANDOFF.md。因此，本次沿用 [main 上现有总交接的固定版本](https://github.com/hang4309/open-math-research/blob/f82d7321cad795548e12c22adcfe503092250e91/HANDOFF.md)，保留其全部原文，并只在研究分支增加本文件；main 不作修改。

新窗口先读取 PR #5 当前 HEAD 的本文件，然后依次读取：

| 用途 | 当前研究分支相对路径 | 本轮固定版本 |
|---|---|---|
| 本轮完整证明与精确断点 | [CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md](research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md) | [固定提交全文](https://github.com/hang4309/open-math-research/blob/d4d9c256206a3c81cdbc196a10e167403f781688/research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md) |
| Q 总证明笔记，最新状态在 Section 10 | [CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md) | [固定提交全文](https://github.com/hang4309/open-math-research/blob/d4d9c256206a3c81cdbc196a10e167403f781688/research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md) |
| 已证两左 1 参数族及所需回复 | [CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md](research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md) | [固定提交全文](https://github.com/hang4309/open-math-research/blob/d4d9c256206a3c81cdbc196a10e167403f781688/research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md) |
| 已证裸后缀、u=0 与 SG-1 见证 | [CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md](research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md) | [固定提交全文](https://github.com/hang4309/open-math-research/blob/d4d9c256206a3c81cdbc196a10e167403f781688/research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md) |
| 当前任务范围 | [CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md](research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md) 的 Current Q checkpoint | [固定提交全文](https://github.com/hang4309/open-math-research/blob/d4d9c256206a3c81cdbc196a10e167403f781688/research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md) |

承接现有无界 P/N 分类及上述正值引理，不重做已有自动机推导或有限 SG 枚举。公开源定理仍归原作者；本轮没有重新作优先权检索，也不新增原创性结论。

## 2. 主目标与此前已证范围

采用增量编码
$$
X_d(a,b)=(1^a,d,1^b),\qquad Q(a,b)=X_4(a,b).
$$
G 表示 normal-play Sprague–Grundy 值。合法走法为：正增量减一并修剪开头零、合并相邻增量、删除末尾增量。

用户选定的当前主引理是
$$
G(X_5(u,v))=2
\quad
(u,v\ge0\text{ 均偶},\ u+v\ge6).
$$
它只需要偶偶子族；不要为此同时攻奇奇子族。对原 Q 目标中的奇总量，删掉奇数侧的一个外部 1，减量与界面合并可分别到同一偶偶参数的 X4 与 X5；所选 X5 引理是排除 Q=2 的充分路线。总量 5 的旧基础证书仍须单独看待，不能把阈值外参数偷渡进引理。

| 主引理参数域（u、v 均偶且 u+v>=6） | 已证内容 | 尚缺内容 |
|---|---|---|
| u=0，v>=6 | 精确 SG=2 | 无 |
| u=2，v>=4 | 精确 SG=2 | 无 |
| u>=4，v>=2 | SG=0、SG=1 的选项 | 所有孩子均不为 SG=2 的完整证明 |
| u>=6，v=0 | SG=0 的选项 | SG=1 见证及所有孩子均不为 SG=2 的完整证明 |

此前实际上已证更广的
$$
G(X_d(0,n))=G(X_d(2,n))=2
\quad(d\ge5\text{ 奇},\ n\ge4\text{ 偶}).
$$
已有 Q 排除包括 Q(0,b)、Q(2,b) 对所有 b>=1，以及 Q(1,b)、Q(3,b) 对所有偶数 b>=4 均不取 2。不要重做这些证明。

## 3. 本轮已证结论

### 3.1 四左 1 前缀的全部回复闭包

令
$$
F_q=(1^4,4,1^q,0,1),\qquad B=(1^4,3,0,1).
$$

完整证明 Part I 已处理 F_q 的每个前缀走法：其孩子都有一个已证 SG=2 的一步回复。所需较小前缀为
$$
\varnothing,\quad S_2=(1,1),\quad D=(2,0),\quad
R=(3,1),\quad C=(1,1,0,0).
$$
相应受限 F 族的 q=0 基础和 q 归纳均已证明。新前缀提升的域严格是中央偶数 c>=4、一个零，以及中央奇数 d>=5、两个零；不可未经证明推广到 c=2 或任意 OAE 前缀。这里的 D/R/C 等仅为 Q 证明中的局部记号，不是转入其他研究模块。

F_q 的 SG-0、SG-1 见证独立成立。对 q>=1，其余后缀孩子均可一步回复到 F_(q-1)，包括 q=1 的边界情况。

### 3.2 无界行值公式

完整证明 Part II 给出
$$
\boxed{
G(1^4,c)=
\begin{cases}
1,&c\ge1\text{ 奇},\\
2,&c\ge2\text{ 偶}.
\end{cases}}
$$
包含独立的 S5 基础情形及完整符号归纳，不依赖有限扫表。

因此，对所有正偶数 c，
$$
G(X_c(4,1))\ne2,
$$
因为删除末尾 1 到达值为 2 的 (1^4,c)。特别地，Q(4,1)!=2 有了符号证明。由此得到的 X5(4,0)=1 位于 u+v=4，不在原目标 u+v>=6 内，不构成反例。

### 3.3 旧奇矩形回复已被严格否定

完整证明 Part III 给出
$$
\boxed{G(1,2,1,d,0)=2\quad(d\ge3\text{ 奇}).}
$$
继而
$$
\boxed{G(1^4,d,0)\ge3\quad(d\ge3\text{ 奇}).}
$$
三个一步选项分别为：中央 d 减一得到 P；删末尾零得到已证奇行值 1；合并中间两个左侧 1 得到上式 SG=2 家族。

所以 B 删除末尾 1 到 (1^4,3,0) 不能提供 SG-2 回复。该辅助式已被证明错误；F_q=2 及主 X5 引理仍是未证明，而非被此反驳。

## 4. 精确断点：只剩一个局面的排除

完整证明 Part IV 严格证明了
$$
\boxed{
[\forall q\ge0\text{ 偶},\ G(F_q)=2]
\iff
[\forall q\ge0,\ G(F_q)=2]
\iff
G(B)\ne2.
}
$$
**等价关系已证，三个等价命题本身仍未证明。**

F0 的全部不同后缀孩子为：

| 孩子 | 当前证据 |
|---|---|
| B=(1,1,1,1,3,0,1) | **唯一未闭合项：须排除 SG=2** |
| (1^4,4,0,0) | SG=1，已证 |
| (1^4,4,1) | 删除末尾 1 到 (1^4,4)，后者已证 SG=2，故本孩子不为 2 |
| (1^4,4,0) | P，已证 |

每个前缀孩子也已排除 2，因此
$$
G(F_0)=2\iff G(B)\ne2.
$$
若 B!=2 成立，q=0 基础和整个 q>=1 归纳立即闭合；没有额外未证明的无限参数族输入。现有 P/N 分类只说明 B 是 N，不能把它提升为 B!=2。

### 已失败及仍未证明的回复

- **已失败：** B -> (1^4,3,0)，目标已证至少为 3。
- **已失败：** B -> (1^3,3,0,1)。该孩子可再合并左界面到已证 SG=2 的 (1^2,4,0,1)，所以它本身不为 2。
- **未证明的充分候选：** G(1^4,2,0,1)=2。若成立，B 可把中央 3 减一得到它。但这不是已知引理，也不是 B!=2 的必要条件。它拟用的 SG-1 孩子 (1^4,2,0,0)，共轭于 (3,0,1^4)，仍未证明为 1；即使补上这个见证，还须独立证明该候选的所有孩子不为 2。
- **未证明的另一候选：** (2,1,1,3,0,1)，由 B 合并最前两个 1 得到。其 no-two 检查仍包括 (2,2,3,0,1)、(2,1,1,3,1)、(2,1,1,2,0,1) 等未解决项。不要把探索稿当定理。
- **禁止的泛化：** 任意 OAE 前缀保持正 SG 值并不成立；旧笔记已有反例。较小 S2 的公式不能直接提升到 S4。

## 5. 条件性后果与不可越过的边界

如果将来证明 B!=2，则 F_q=2 对所有 q>=0 成立，从而 Q(4,b)!=2 对所有 b>=2 成立：把倒数第二个右侧 1 减为零，就到 F_(b-2)。b=1 已由行值公式处理。

这仍是**条件性后果**；当前没有证明整个 Q(4,b) 参数族。即使这个条件补齐，也不会自动处理 X5(4,v) 的所有其他孩子。第 2 节的主引理剩余域保持不变。

一般 Q!=2 与精确 Q=3 是两个不同的命题，两者目前都未证明。不要将一个 SG-2 选项或 Q!=2 自动写成精确 Q=3；也不要把公开 P/N 结果当作正 SG 值证明。

## 6. 证明与提交证据

- [本轮数学提交 d4d9c25](https://github.com/hang4309/open-math-research/commit/d4d9c256206a3c81cdbc196a10e167403f781688)：新增完整四左 1 证明笔记，并更新 Q 总笔记、正值计划和两左 1 笔记的范围说明。
- [此前两左 1 提交 23ad8b3](https://github.com/hang4309/open-math-research/commit/23ad8b37166d35e1f6aba6aaddc140eaa398dce0)：已证 u=2 的 X5 参数族及额外 Q 排除。
- 本轮数学笔记经三个独立审查方向核对：前缀闭包与最终等价关系、行值归纳、奇矩形失败回复。最终正文及摘要范围均复核通过；相关数学提交的四个文件已远端回读一致。
- 完整四左 1 笔记的 SHA256：`2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e`。
- 这些是符号数学证明与内容核验；没有重跑有限 SG 扫表，也没有新增 Lean 形式化。旧 Actions 成功不构成这些无界 SG 结论的证明。
- **本次用户要求仅写交接：只提交根目录 HANDOFF.md，不更改证明文件、代码、workflow、其他模块、main 或 PR Draft 状态。**

## 7. 下一窗短提示（直接粘贴）

> 只继续 Q。先读取 hang4309/open-math-research 的 PR #5 当前 HEAD 下根目录 HANDOFF.md，再读 research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md，承接 d4d9c25 的已证前缀闭包、行值公式及 Part IV 等价归约。本窗先只处理 G(1,1,1,1,3,0,1)≠2；这仍未证明，若成立则整个 F_q=(1^4,4,1^q,0,1) 的 SG=2 归纳闭合。不要重试两个已否定的回复，不重跑有限 SG 枚举，不把候选辅助值当已证；若卡住，准确写出第一个未闭合 mex 条件和最小依赖。区分 Q≠2 与精确 Q=3，不切到 T/U/V 或奇奇 X5，不合并、不改 PR #5 Draft、不改 main；成果提交到同一研究分支。

---

## 以下完整保留原有总交接（历史快照）

原文来源：[main@f82d732/HANDOFF.md](https://github.com/hang4309/open-math-research/blob/f82d7321cad795548e12c22adcfe503092250e91/HANDOFF.md)。下方内容逐字保留；其中“Current”“latest”“下一步”等措辞属于该旧快照，当前 Q 续接请以上文为准。

---

## Current live state — 30 November 2026 (UTC+8)

- Canonical repository: https://github.com/hang4309/open-math-research
- Current `main` head before this handoff refresh: `7872fb0b96208be63af4bac4bd038449e1f76a18`. Latest main Lean CI [run 46285903989](https://github.com/hang4309/open-math-research/actions/runs/46285903989) passed.
- Active research branch `crim4-staircase-sg-20261129` head: `9172061b1785705cc4b5d95355b536c7925c61a0`.
- Draft PR #5: open, Draft, unmerged. GitHub reports `mergeable=false` / `mergeable_state=dirty` against base SHA `719e5f86e362dec284885ec2377d2d35e4d380e6`; do not merge. It needs a separate base-sync/conflict-resolution pass before any future merge, and user approval is required.
- Latest completed CRIM finite-check CI [run 46286349753](https://github.com/hang4309/open-math-research/actions/runs/46286349753) passed at Q-note commit `8a30d5989fa347b06efb16dadc485fef5f6ae835). It ran the C finite verifier, independent Python recursion, 17-state automaton transcription, exact odd one-domino base checker (totals 1, 3, 5), and Q total-five/cross-axis boundary checker. The one-domino checker assertion was corrected after the first run exposed an overly strong witness-key assertion; the failed development run [46286014849](https://github.com/hang4309/open-math-research/actions/runs/46286014849) is retained transparently.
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
- `Z_L(u,v,w)=(1^u,0,1^v,2,1^w)), with `u>=1`;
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
2. Prove the `Q) family (single increment 4) first; finite data show SG 3 in all 72 T-child instances.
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


