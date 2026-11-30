# Q 模块最新交接 — 2026-11-30（UTC+8）

**本轮只处理原父 M34，已证 G(1,1,2,1,1,d,1,1)=1，覆盖所有奇 d>=3。**
先独立证明短接口 A_d=(1,2,1,1,d,1) 的 SG=1，再分别用删末与首减修剪补齐长局面的两个端点。
长局面完整账为 16 个不同后继：6 个 P、10 个均有实际 SG-1 回复的非 P 后继。
所选 X5(6,2) 的 18 个原始后继现为 13 项排二闭合、5 项待证。
父局面 SG=2、一般 Q 排二、精确 Q=3 和阶梯结论仍未证明；原父 d=3 的 D7 继续开放。

## 1. 固定版本与当前入口

- 研究分支：`crim4-staircase-sg-20261129`。
- [PR #5](https://github.com/hang4309/open-math-research/pull/5)：Open、Draft、未合并；不改 main，不同步基线。
- 本轮固定数学输入：[9b1535a](https://github.com/hang4309/open-math-research/commit/9b1535a18da79a7b65d1c0bd6d3033e035957f87)，其中 D6 已证到全部奇 d>=3。
- 本条实际根目录交接与新证明、审计记录在同次提交发布。最新 HEAD 以读取 PR/分支为准；以下相对链接定位本文件所在版本。

| 用途 | 文件 |
|---|---|
| 当前 M34 结论、完整回复与剩余义务 | [Q Section 27](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#27-a-proved-short-interface-closes-original-m34-30-november-2026) |
| 短接口 A、两个实际归纳基例及长局面 mex | [M34 主证明](research/CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md) |
| R、Z、U、V 的完整 mex 与 T 排一 | [M34 末零支持](research/CRIM4_Q_M34_TERMINAL_SUPPORTS.md) |
| 两路独立核验及发布绑定 | [M34 审计](audit/CRIM4_Q_M34_REVIEW.md) |
| 已接受的 D6 及其短支持 | [D6 证明](research/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md) |
| 已接受的 D6 T4 | [D6 末零支持](research/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md) |
| 已接受的 D8 双末零支持 | [D8 证明](research/CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md) |
| 原父完整十八子账 | [父局面历史账](research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md) |

## 2. 先证 A；两个缺口使用不同的实际操作

对所有奇 d>=3，A_d=(1,2,1,1,d,1) 有 12 个不同后继，P 行恰为 D2、D3、D5、M45。
其余 8 行都有实际 SG-1 回复。三个新短支持分别处理合并行：

| A 的后继 | 实际一步回复 | 支持范围 |
|---|---|---|
| M23: (1,3,1,d,1) | D4 到 J_(d-1)=(1,3,1,d-1,1) | J_c=1，全部偶 c>=0，含实际 J_0 基例 |
| M34: (1,2,2,d,1) | M12 到 P_d=(3,2,d,1) | P_d=1，全部正奇 d，含实际 P_1 基例 |
| M56: (1,2,1,1,d+1) | M12 到 Eshort_(d+1)=(3,1,1,d+1) | Eshort_c=1，全部偶 c>=2 |

J 的证明先用完整全 P 表建立 H_c=(4,1,c,0)=1，偶 c>=2；H_0 直接满足旧保护端定理。
P 的证明先建立 B_d=(2,2,d)=1（正奇 d）与固定 F=(5,0,1)=1。
J、P 的两步归纳均有真正的起点；d=3 分别下降到 J_0 和 P_1，未借用 c>=4 的旧结论填 c=2。

得到 G(A_d)=1 后，长局面 L_d=(1,1,2,1,1,d,1,1) 的 D1 子项删末到 A_d；
L 的删末子项则减首项并修剪首零到 A_d。不是从两个候选的外形推断其值相同。

## 3. L 的完整 mex 与末零回复方向

以下操作标签属于 L 或显示的子局面；不要与原父 X_d(6,2) 的标签混同。
L 有 8 个正坐标，所以 8 次减一、7 次相邻合并和删末穷尽合法操作，16 个后继在全域内互异。
6 个 P 行为 D3、D4、D6、D8、M56、M78。另 10 行如下：

| L 的非 P 后继 | 实际 SG-1 回复及依据 |
|---|---|
| D1 | 删末到新证 A_d |
| D2 | D8 减末项到新 V=(1,0,2,1,1,d,1,0) |
| D5 | D8 减末项到旧 D6 T4=(1,1,2,1,0,d,1,0) |
| D7 | D8 减末项到旧 D8 支持 (1,1,2,1,1,d,0,0) |
| M12 | D7 减末项到旧指定前缀支持 (2,2,1,1,d,1,0) |
| M23 | **D6 减倒数第二个 1** 到新 U=(1,3,1,1,d,0,1) |
| M34 | D7 减末项到 (1,1,3,1,d,1,0)，精确 OAE 前缀 (1,1,3,1) 后接 (d,1,0) |
| M45 | D7 减末项到新 Z=(1,1,2,2,d,1,0) |
| M67 | D3 将 2 减成 1，到旧 (1^5,d+1,1)=1；c=d+1>=4 |
| 删末 | D1 首减修剪到新证 A_d |

每个 P 行取值 0；其余每行均有值 1 的合法选项，所以自身不可能取值 1。完整 mex 因而为 1。
其中到 U 的操作不是减最后一项，必须保留正确下标 D6。

Z 的证明先用真实方向 T=(1,2,2,d,1,0) 经 D1 修剪到旧 (2,2,d,1,0)=1，排除 T 的值 1；
再用新全 P 支持 R=(4,2,d,1,0)=1 完成 Z 的其余行。
没有从较短 T 走到较长 Z 的反向边，也没有用 Z=1 循环证明 T!=1。
R、Z、U、V 的四张表共 49 个操作、44 个不同后继，36 个 P、8 个有实际 SG-1 回复的非 P。

## 4. 原父准确进度与下一断点

对所有奇 d>=5，13 项排二已闭合：
D1、D2、D6、D7、D8、D9、M12、M34、M56、M67、M78、M89 和末项删除。

**仍需排二的 5 项恰为：D3、D4、D5、M23、M45。**
这是 X5(6,2) 的当前断点。旧零、一见证继续有效，父 SG=2 尚未证明。
d=3 有 12 项闭合、6 项待证：上述 5 项再加原父 D7=(1^6,2,1,1)。
本轮只有原父 M34 从开放表移出。旧零右边界 M34 与本轮带两个右 1 的 L 必须分开。

下一窗从这 5 项选择一项，复用本轮短支持及末零支持、D6、D8、M12、已证域内的 D7、
六左零右边界和四左条带。I_d=(1^5,d,1)=1 已被否定，不可再用；
旧 M45、D5/D6 共用候选、失效 S2 移位输入等未决项仍保持各自原范围。

## 5. 审计、证据和外部状态

先读最新 HEAD、实际根目录交接和公开审计。与 9b1535a 相比未见新增相关 Q 审计缺口；
#9 的 Q 排版、#12 的平衡方块条件、#15 的历史反引号修复均保留。
继承范围审查未发现新的 P0/P1 缺陷。没有认证这些 issue 的 main 或其它研究线部分，未全局关闭 issue。

辅助稿与主稿分别交独立 Reviewer 和无历史上下文启动的 Verifier 核验。
各角色先核哈希，再独立检查完整合法表、全参数碰撞、P/N 恒等式、实际回复、
旧源范围、实际归纳基例及无环依赖。两角色判断前均未读作者检查器、作者输出或对方新报告。
作者记录中的失败状态标签核验、被否定路线，以及 Verifier 的 AST 提取失败都按实际留档。
发布阶段另作字节和范围绑定，不重跑数学。

这是模型分工核验的符号证明，不是 CRIM Lean 形式化。
不跑 SG 求值/递归、游戏树展开、参数扫表、旧数学程序/测试/证书或 CI。
邮件只查询已授权个人 Gmail 的本仓库 GitHub 通知；未访问工作邮箱、未重新授权、未发邮件或评论。
公开 PR 评论为空；最近相关通知仍为此前公开 #11 建议与历史提交失败通知。
实际 main 保持 `f82d7321cad795548e12c22adcfe503092250e91`。
最近列出的分支工作流仍是历史 6316eec 的 run 46291772192，不能作为本轮无界证明的 CI 认证。

> 下一窗先读 PR #5 最新 HEAD、根目录 HANDOFF、Q Section 27 和 M34 审计。
> A=(1,2,1,1,d,1) 与原父 M34=(1,1,2,1,1,d,1,1) 均已证 SG=1，覆盖全部奇 d>=3。
> X5(6,2) 尚有 D3、D4、D5、M23、M45 五项排二；d=3 另加原父 D7。
> 只攻 Q，先核相关公开审计；邮件只看已授权个人 Gmail 的 GitHub 通知。
> 经独立核验的成果与实际根目录交接提交同一研究分支；保持 PR #5 Draft，不合并、不改 main。

下方历史总交接逐字节保留：17,004 字节，SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`。
其中旧快照的两个缺失相对导航目标仍为既有历史文档事项，不是本轮证明依赖。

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


