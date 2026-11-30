# Q 模块最新交接 — 2026-11-30（北京时间，UTC+8）

**当前断点：X5(4,4) 的十八个不同后继中，十四个已排除 SG 2，恰剩四个合并孩子。**
全部左零与右侧内部零孩子已在相应无界参数域上闭合；父局面的完整 SG=2 等式仍待这四项。

本轮还将已证的 v=2 基础补齐为
$$
G(X_d(4,2))=2\qquad(d\ge3\text{ 奇}),
\qquad X_d(a,b)=(1^a,d,1^b).
$$
旧的奇 d>=5 证明保留原文；新的 d=3 端点只补两处固定基础回复。

## 1. 固定版本与入口

- 工作分支：crim4-staircase-sg-20261129。
- [PR #5](https://github.com/hang4309/open-math-research/pull/5)：Open、Draft、未合并；不改 main，不同步基线。
- 本轮起点：[ab45922](https://github.com/hang4309/open-math-research/commit/ab45922aec042178ac06f29c9feb0e1c6838ca04)。
- 本轮数学提交：[ced35bb](https://github.com/hang4309/open-math-research/commit/ced35bb71c8fa1f4bea18d555b0611d37235afc1)；完整 SHA：ced35bb71c8fa1f4bea18d555b0611d37235afc1。
- 本交接另作后续提交；最新 HEAD 以读取 PR 为准。

| 用途 | 文件 |
|---|---|
| 当前结果、四个剩余条件 | [Q 总笔记 Section 15](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#15-four-merge-exclusions-remain-at-x544-30-november-2026) |
| 两零间隔族与全部右零排除 | [CRIM4_Q_FOUR_LEFT_TWO_GAPS.md](research/CRIM4_Q_FOUR_LEFT_TWO_GAPS.md) |
| D/C 完整 X 条带及两条左零回复 | [CRIM4_Q_DC_PREFIX_X_STRIPS.md](research/CRIM4_Q_DC_PREFIX_X_STRIPS.md) |
| d=3 的基础端点与直接推论 | [CRIM4_Q_FOUR_LEFT_BASE_D3.md](research/CRIM4_Q_FOUR_LEFT_BASE_D3.md) |
| 十八后继表与完整左前缀表 | [CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md](research/CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md) |
| 独立审阅与实际符号核验证据 | [CRIM4_Q_V4_PROGRESS_REVIEW.md](audit/CRIM4_Q_V4_PROGRESS_REVIEW.md) |
| 当前计划 | [正值证明计划](research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md#current-q-checkpoint-four-merge-exclusions-remain-at-x544) |

原总交接历史段保持上轮版本，包含
[58c5a5c](https://github.com/hang4309/open-math-research/commit/58c5a5cbb7adf9173e71f47709b0449a51d23286)
已完成的三处反引号修正；本轮没有改动该历史段。
上一轮交接见 [ab45922/HANDOFF.md](https://github.com/hang4309/open-math-research/blob/ab45922aec042178ac06f29c9feb0e1c6838ca04/HANDOFF.md)，不搬运旧聊天。

## 2. 本轮已证的无界参数结果

### 2.1 两零间隔与所有内部右零

令
$$
Z_d(p,q)=(d,1^p,0,1^q,0,1),
$$
并在本交接中记
$$
D=(2,0),\quad R=(3,1),\quad C=(1,1,0,0),\quad A=S_4=(1,1,1,1).
$$
已证
$$
G(P\diamond Z_d(p,q))=2
\quad(P\in\{D,R,C,A\},\ d\ge5\text{ 奇},\ p,q\ge0).
$$
外层依照空/S2、D、R/C、A 的有限前缀顺序，内层对 p+q 归纳。
基底和唯一外部后缀回复均为旧的 restricted F；没有假定任意 OAE 保持正 SG。

因此
$$
G(1^4,d,1^p,0,1^r)\ne2
\quad(d\ge5\text{ 奇},\ p\ge0,\ r\ge1).
$$
r=1 时减 d 回复到旧偶中央 F；r>=2 时将倒数第二个尾 1 减零，回复到新 Z。
末 1 减零的孩子仍使用旧 SG-1 见证，与上述内部零分开处理。

### 2.2 D 与 C 的完整 X 条带

已证
$$
G(P\diamond(d,1^n))=2
\quad(P\in\{D,C\},\ d\ge5\text{ 奇},\ n\ge4\text{ 偶}).
$$
先完成整个 D 系列，再完成 C；每一层依次使用或证明
F/Z、B/M、受限 NN 终零 SG-1、E/J、两个 terminal-two SG-1 基础，最后作 X 的 n 归纳。
M 的零参数基底用的是 D/C 的真实偶数行与奇宽矩形 SG-2 值；
E 的零参数基底用的是旧 D/C-prefixed odd terminal-two 值，包括 c=4 对应的 d=3。
NN 终零后缀单独处理，未混入只适用于 NNN 的引理。

两个孩子
$$
(1,1,0,1,d,1^n),\qquad(1,1,1,0,d,1^n)
$$
分别减去相应左 1，均到 C meld(d,1^n)=2，故均不取 2。
结合直接 S2 回复，X_d(4,n) 在奇 d>=5、偶 n>=4 时的全部左 1 递减孩子已闭合。

### 2.3 v=2 基础的 d=3 端点

旧 Closure Section 5 已证固定 C_*=(1^4,2,0,1)=2。
X3(4,2) 的中央递减孩子 X2(4,2) 可将倒数第二个 1 减零到 C_*；
右零孩子 (1^4,3,0,1) 可减中央 3 到 C_*。
其余十二行的旧输入均已覆盖 d=3，故十四后继 mex 完整闭合。

直接推论为
$$
G(X_c(5,2))\ne2\quad(c\ge2\text{ 偶}),\qquad
G(1^4,d,2,1)\ne2\quad(d\ge3\text{ 奇}).
$$
后一条回复是减 distinguished 2 到 X_d(4,2)，仅补一个 E 中央孩子的排除，
没有因此证明整个 S4-prefixed E 族。

## 3. 当前恰剩四个合并孩子

对 X5(4,4)，剩余条件及合法候选回复为：

| 仍需排除 SG 2 的孩子 | 一个充分的候选 SG-2 回复目标，目标值尚未证明 |
|---|---|
| (2,1,1,5,1,1,1,1) | 合并开头 2 与 1，到 (3,1,5,1,1,1,1) |
| (1,2,1,5,1,1,1,1) | 合并开头 1 与 2，到同一目标 |
| (1,1,1,1,5,2,1,1) | 倒数第二个 1 减零，到 (1,1,1,1,5,2,0,1) |
| (1,1,1,1,5,1,2,1) | 中央 5 减一，到 (1,1,1,1,4,1,2,1) |

因为其余十四个孩子已排除 2，且父局面已有 0、1 见证，
$$
G(X_5(4,4))=2
\iff
\text{上表四个孩子全部不取 2}.
$$
等价式针对孩子的排除条件；表中具体目标为 SG 2 只是充分路线，不能写成必要条件。
任何其他合法且已证的 SG-2 回复同样可以完成对应排除。

计数经过纠正：固定旧输入加直接回复本来已闭合十一项；
(1^4,d,1,0,0,1) 是旧 F_{d,2}(1)，不能算成新 Z 带来的进展。
本轮 Z 新增一项右零排除，C strip 新增两项左零排除，得到十四项。

## 4. 下一断点与禁止误用的路线

**下一选定候选：先核验 G(3,1,5,1,1,1,1)=2。**
若能证明，它同时关闭前两个左合并孩子。现在不为它预设 SG 值。
也可直接给两个孩子寻找其他回复，但不要重做已闭合的零孩子或 v=2 基础。

两条右合并路线分别需要 S4 meld J_5(0,0) 与 S4 meld E_4(1) 的 SG-2 值。
它们仍未证明。新 D/C 的 E/J 定理不涵盖 R 或 S4；
特别是 R 的偶数行及奇宽矩形旧值为 1，不能照抄 D/C 的 SG-2 基底。

几个精确边界必须保留：

- v=2 基础现在覆盖奇 d>=3；新 Z 和 D/C strip 仍要求奇 d>=5。
- C meld(d,1,1) 仍不取 2，故 C strip 的偶 n>=4 不能下放至 n=2。
- S4 meld(d,2) 是 X_d(4,2)=2 的孩子，不能当成 SG-2 回复。
- 用户先前指定的 (1,1,1,0,d,0,1)=2 继续有效；其他零位置不得类推。
- 旧的错误 P 标签及任意 OAE 正值保持假设不得恢复。

完整 u=4 条带、一般偶偶 X5、一般 Q 排二、精确 Q=3 和原阶梯结论仍开放。
对偶 u>=6、v=0，SG-1 见证缺口不变。只继续 Q，不切其他模块。

## 5. 审计与验证边界

本轮起点 PR HEAD 为 ab45922；重新检查公开 Claude 审计与已连接的个人 Gmail。
没有发现新增公开审计，最新仍是已在研究分支修正的
[#15](https://github.com/hang4309/open-math-research/issues/15)。
个人邮箱仍只见旧 run 46286014849 的失败通知。没有访问工作邮箱、重新连接授权、
发送邮件、发布评论或关闭 issue；未处理 main 和其他研究模块。

新证明由起草者之外的 Reviewer 审阅，再由全新上下文 Verifier 独立核验。
实际证据使用符号块身份、合法单步回复、有限前缀配对、生存与规范化检查、
参数域及固定 DFA 恒等式。任意非负块变量覆盖 p/q/n 的无界性，
没有把少量参数样例当证明，没有 SG 求值、游戏树递归、扫表或旧测试复跑。
旧输入均绑定固定提交与内容哈希；审稿和执行记录保留原文。

提交使用 [skip ci]，不声称新增 CI、Lean 形式化或全球原创性认证。
PR #5 继续保持 Draft，不合并、不改 main。

## 6. 下一窗短提示

> 读 PR #5 研究分支最新 HANDOFF.md 和 Q 总笔记 Section 15，只继续 Q。
> v=2 已证全部奇 d>=3；新 Z 和 D/C 条带分别闭合全部内部右零和剩余左零，勿重做。
> X5(4,4) 十八孩子现有十四个排除 2，剩四个合并孩子见交接表。
> 先核验候选 (3,1,5,1,1,1,1) 的 SG=2，若成立可同时关闭前两个左合并；不要预设它成立。
> 两条右合并候选是 S4 meld J_5(0,0) 与 S4 meld E_4(1)，不能借用 D/C 的值。
> 先核对新增公开审计与个人邮箱 GitHub 通知，不访问工作邮箱；先修属实缺口，再推进这些合并孩子。
> 不扩大有限 SG 扫表。新符号证明经独立核验后提交同一研究分支并更新交接。
> PR #5 保持 Draft，不合并、不改 main、不切模块、不全文搬运旧聊天。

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


