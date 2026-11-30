# Q 模块最新交接 — 2026-12-01（UTC+8）

**新证：对全部奇 d>=3，T^O=(1,1,1,0,0,1,d,1,0) 恰为一，故 O=(1,1,1,0,0,1,d,1,1) 不等于一。**
原 D4 的目标仍是 H=(1,1,1,0,1,1,d,1,1) 排二，本轮尚未闭合。
新增外部审计报告了 H=1、R=2 和 M45 的 L=2 候选的小参数反例；这些候选已退出当前通用目标，条件等价式保留。

## 1. 远端起点与当前入口

- 研究分支：`crim4-staircase-sg-20261129`；仅继续 Q。
- 本轮起始远端确为 [629f240](https://github.com/hang4309/open-math-research/commit/629f24039300527772a9952a8ee9517f85623701)。前轮恢复提交 e4f01b6 和短接口提交 629f240 已在远端，不重复提交。
- [PR #5](https://github.com/hang4309/open-math-research/pull/5) 保持 Open、Draft、未合并；不改 main、不同步基线。实际 main 读数为 `f82d7321cad795548e12c22adcfe503092250e91`。
- 本交接与新证明、审查和导航修正同次发布；最新提交以实际分支回读为准。

| 用途 | 文件 |
|---|---|
| 当前结论、审计分界、下一断点 | [Q Section 30](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#30-o-has-a-proved-one-valued-reply-the-reported-false-routes-are-retired-1-december-2026) |
| O 的实际值一回复及五个支持族 | [O 末零证明](research/CRIM4_Q_D4_O_TERMINAL_REPLY.md) |
| R 的精确条件，含 d=3 例外 | [R 条件归约](research/CRIM4_Q_D4_R_ONE_WITNESS_REDUCTION.md) |
| S 的四候选与首候选两条件 | [S 条件归约](research/CRIM4_Q_D4_SEND_CONDITIONAL_REDUCTION.md) |
| O 值二的九项全域残差与实际 O1 基例 | [O 值二条件稿](research/CRIM4_Q_D4_O_TWO_REDUCTION.md) |
| 五左 I 值二的三项残差与 d=3 例外 | [I 值二条件稿](research/CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md) |
| 独立审查、冻结哈希、执行记录与外部核对 | [本轮审计](audit/CRIM4_Q_D4_O_AND_ROUTES_REVIEW.md) |
| 原父十八行台账 | [父局面归约](research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md) |

## 2. 新证明准确闭合了什么

O 的 D9 操作到 T^O。完整 T^O 表的非零子局面分别有实际回复到旧 Cgap=1、新 F0=1、新 F1=1、新 E=1，其余子局面是零。
五个新支持族与 T^O 的六张表、精确碰撞方程、DFA 种子/EE/后缀恒等式已分别由 Reviewer 与独立启动的 Verifier 重建。没有从拒绝态猜正 nimber。
因此 T^O=1、O!=1 是全体奇 d>=3 的结论；**O=2、H!=2 仍未证明**。

旧 Bgap=Cgap=1、A=(1,1,0,1,1,d,1)>=3 保持有效；A=1 的捷径已经解析地反证。
旧原 M12、M34、D6、D8 以及 d>=5 的原 D7 已证排二，不重做。

## 3. R/S 新稿只给条件归约

R=(1,1,1,0,1,1,d,1) 的 E^R 有值一回复，故排一覆盖全奇 d>=3；C^R 的对应回复调用偶参数 c=d-1>=4，所以只覆盖奇 d>=5。
d=3 时 c=2 不在旧定理域内，必须保留 C^R_3。

- 奇 d>=5：R!=1 当且仅当 M^R=1 或 T^R=1。
- d=3：还要在析取中保留 C^R_3=1。
- R=2 的等价式仍另有 C^R、M^R、I、E^R 四个排二条件，均未被排一结论消去。

S=S_end=(1,1,0,1,1,d,1,1) 的完整表只给出 S=1 当且仅当其 P、C^S、E^S、Z^S 四项都不等于一；首候选 P=1 又当且仅当其 Q、J 都不等于一。
这些局部 P/Q/J 不是总 Q 模块的同名族。七条实际回复和三个指定 OAE 前缀已核实，Theta 只在 c=d+1>=4 调用。
剩余候选没有被赋值。由新 O 定理得到的 H=1 条件恒等式仅作诊断，不作为下一目标，也不等同于 H 排二。

## 4. 外部审计：报告、核实与修正分开记录

本轮读到新公开 [#16](https://github.com/hang4309/open-math-research/issues/16) 和 [#17](https://github.com/hang4309/open-math-research/issues/17)，均针对 629f240。
它们报告以下有限值：L^{M45}=5（d=3,5,7,9）、R=1（奇 d=3..15）、H=3（奇 d=3..13）。
**这些 SG 数值是外部报告，本轮没有重新求值验证，也不是新的无界定理。**
据此停止把 L^{M45}=2、R=2、H=1 列为通用待证路线；并未撤销正确的条件等价式。

原文中三个不同 L 的命名歧义已实际核实并改清：

| 当前限定记号 | 元组 | 状态 |
|---|---|---|
| L^{M45}_d | (1,1,1,2,1,d,1) | 原 M45 的末删候选；其通用值二目标退出，精确值未在此证明 |
| L^{M12}_d | (2,1^4,d,1,1) | 已证恰为一，全奇 d>=3 |
| L^{M34}_d | (1,1,2,1,1,d,1,1) | 已证恰为一，全奇 d>=3 |

分笔记冻结数学正文保留局部符号，只更新状态和对应关系。另一个已证 D6 的 H=(1^5,0,d,1,1)=1 不是这里的原 D4 H，结论不受影响。

个人 Gmail 可访问，已实际检查该仓库 GitHub 审计通知。最近增量检查为 2026-12-01 00:35:06（UTC+8），自前次 00:07:11 起无新增匹配邮件、无下一页，也无新增或更新的 Q issue/comment；00:07 的公开 issue 检查已独立发现 #16/#17。
旧轮已读邮件范围及旧 #6/#7/#9/#12/#15 状态见此前审计，本轮没有重复修复已存在的变更，也未发邮件、评论或关闭 issue。
此前聊天已通过历史搜索取回相关结尾；链接的完整网页记录未成功打开，不声称已读取全文。

## 5. 原父台账与下一步

原 X_d(6,2) 在奇 d>=5 仍为十三项排二已闭合、五项开放：**D3、D4、D5、M23、M45**。
d=3 额外保留原 D7，即十二闭合、六开放。本轮未删去任何原父义务。
原父值二、一般 Q 排二、精确 Q=3 和阶梯公式仍未证明。

下一步直接处理原 D4 的 H!=2：若能对实际 D5 子局面 O 给出完整 O=2 证明，就能闭合该行。
新的 O 条件稿已有完整十六操作/十四不同子表、实际零和一见证，故 O>=2；合零子 J^O=(1,1,1,0,1,d,1,1) 回复到已证 X_d(4,2)=2，故该子排二。
真实 O1 共轭 X3(4,2)，恰为二；中央子可减到 O_(d-2)。逐参数仍有十项排二条件，d=3 的中央项由 O1 闭合；全域 O=2 则恰等价于另外九行 D2、D3、D6、D8、M12、M23、M67、M78、M89 对所有奇 d>=3 均排二。
这只是有真实基例的条件归纳，没有证明其中任何一个全域排二条件；不能在单个较大 d 上无条件删除中央项。
短候选 K=(1,1,1,0,0,1,d) 的 K1 另有实际值二回复，因此 K1!=2，不能借用 O1 的归纳起点。

另一份 I=(1^5,d,1) 一层稿已证 I>=2。奇 d>=5 的 I=2 恰剩 (1,0,1,1,1,d,1)、(2,1,1,1,d,1)、(1,1,2,1,d,1) 三项排二；d=3 额外保留 (1^5,2,1)!=2，不能把旧 c>=4 定理套到 c=2。
尚未证明 I=2，也没有因此解析地反证 L^{M45}=2 或 R=2。这里 I 与 O 合零子的 J^O 明确分开。#17 提到的其他 H 子局面仍只是外部候选。
M45 另找实际回复或直接排二论证，不继续要求 L^{M45}=2。
不要把 R/S 条件归约的未定析取当成已存在的见证。

使用完整命名一层表、精确仿射恒等式、合法单步回复、实际共轭基例和严格下降归纳。
没有运行 SG 求值、递归游戏树、参数扫表、旧数学测试/证书或 CI；这不是 CRIM Lean 形式化。

下方历史总交接保持原字节：17,004 字节，SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`。
历史段中的旧 head、next/current 和旧 CI 记录均不代表当前状态。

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


