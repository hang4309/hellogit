# Q 模块最新交接 — 2026-11-30（北京时间，UTC+8）

**当前断点：已证明 G(X_d(4,4))=2，全部奇 d>=5；十八个不同后继全部排除 SG 2。**
两个左合并孩子到同一个 R 前缀 SG-2 目标；最后的右合并孩子改用中央 d 与后继 1 合并，
到短 E(0) 族。下一选定父局面是 X5(4,6)，其值尚未证明。

## 1. 固定版本与当前入口

- 研究分支：crim4-staircase-sg-20261129。
- [PR #5](https://github.com/hang4309/open-math-research/pull/5)：Open、Draft、未合并；不改 main，不同步基线。
- 本轮起点：[064d7b7](https://github.com/hang4309/open-math-research/commit/064d7b7d2f1e389a07e329b8e4357ba1e5895bed)。
- 本轮证明提交：[cef90ae](https://github.com/hang4309/open-math-research/commit/cef90ae4fef5f05271e0749a4c22efdb240532bc)；完整 SHA：cef90ae4fef5f05271e0749a4c22efdb240532bc。
- 本交接另作后续提交；最新 HEAD 以读取 PR 为准。

| 用途 | 文件 |
|---|---|
| 当前结论与下一断点 | [Q 总笔记 Section 17](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#17-the-four-left-one-v4-theorem-is-closed-30-november-2026) |
| 两条底层替代回复 | [H/K 短引理](research/CRIM4_Q_R_SHORT_REPLACEMENTS.md) |
| 两个左合并的共同目标 | [R 前缀四个右 1](research/CRIM4_Q_R_FOUR_RIGHT_ONES.md) |
| A E(0)、M7,8 与完整 v=4 结论 | [v=4 闭合证明](research/CRIM4_Q_FOUR_LEFT_V4_CLOSURE.md) |
| 已更新的十八后继表 | [v=4 完整台账](research/CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md) |
| 独立审阅与实际符号核验 | [本轮审计](audit/CRIM4_Q_V4_CLOSURE_REVIEW.md) |
| 当前计划 | [正值证明计划](research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md#current-q-checkpoint-the-v4-theorem-is-closed) |

## 2. 本轮已证明的精确结果

记 R=(3,1)、A=(1,1,1,1)，X_d(a,b)=(1^a,d,1^b)，meld 为边界词连接。

| 族 | 精确参数域 | SG |
|---|---|---:|
| K_c=(3,0,c,3) | 偶 c>=2 | 2 |
| H_d=(3,0,d,2,1) | 奇 d>=3 | 2 |
| R meld(c,2,1) | 偶 c>=4 | 2 |
| R meld(d,2,0,1) | 奇 d>=5 | 2 |
| R meld(d,1,1,1,1) | 奇 d>=5 | 2 |
| A meld(c,2,1) | 偶 c>=4 | 2 |
| X_d(4,4) | 奇 d>=5 | 2 |

两个左合并孩子分别合并开头的 2、1 或 1、2，到共同目标 R meld(d,1^4)=2。
最后的 M7,8 孩子使用新的短回复：

$$
(1^4,d,1,2,1)\longrightarrow(1^4,d+1,2,1),
$$

合并的是中央 d 与紧邻的 1。目标中央参数 d+1 为偶数且至少 6，已在 A E(0) 的证明域内。
这关闭上一断点剩余三项；与既有十五项和 0、1 见证合并，完整 mex 等于 2。
先前选定的 G(3,1,5,1,1,1,1)=2 和 G(X5(4,4))=2 均已成立。

一步推论：偶 c>=4 时，X_c(5,4) 的左界合并到 X_(c+1)(4,4)=2，故
G(X_c(5,4))!=2。特别得到 Q(5,4) 排除 2；不指定其精确 SG 值。

## 3. 本轮证明边界与旧结果

H/K 的证明先闭合短基底与 K 的二步参数归纳，再证 H，不使用新的 R E/J/X 或 A E/X。
R 的完整十四后继证明只需要短 E(0)、短 J(0,0) 以及两个 terminal-two 值，
没有先证明整个 R 条带。A E(0) 的十四操作表以既有 v=2 为输入，再关闭 M7,8；
所证 v=4 从未作为其自身的前提。

参数域必须保留：v=4 仍要求奇 d>=5；A E(0) 覆盖偶 c>=4，其中 c=4 使用既有
X_3(4,2)=2 端点。这不把 v=4 下界降低到 d=3。R X 结论只有四个右 1，
A E 结论只有 p=0。不要按前缀相似性扩成一般 E/J/X 定理。

继续复用以下已证输入，不重做证明：

- [v=2 基础](research/CRIM4_Q_FOUR_LEFT_BASE_D3.md)：奇 d>=3 时 G(X_d(4,2))=2。
- [双零间隔族](research/CRIM4_Q_FOUR_LEFT_TWO_GAPS.md)：D/R/C/A 前缀，奇 d>=5，任意两个非负段长。
- [D/C X 条带](research/CRIM4_Q_DC_PREFIX_X_STRIPS.md)：奇 d>=5、偶 n>=4；C meld(d,1,1) 仍不取 2。
- [用户指定的 C_d 回复](research/CRIM4_Q_LEFT_ZERO_C_REPLY.md)：G(1,1,1,0,d,0,1)=2，奇 d>=3。
- [M6,7 直接回复](research/CRIM4_Q_V4_CENTRAL_MERGE_REPLY.md)：合并相邻 d 与 2 到旧 X_(d+2)(4,2)=2，无需 A-prefixed J。

较早的 A E_(d-1)(1) 候选和一般 A-prefixed J 仍未赋值；关闭本轮孩子不需要它们。
一般 OAE 正值保持不是输入。

## 4. 下一选定断点

只继续 Q。下一选定父局面为 X5(4,6)，先复用 v=2/v=4、零孩子和前缀结果，
找出剩余合并行再选最短的合法 SG-2 回复。不得把新 R 的 n=4 或 A E 的 p=0
擅自推广到这个新断点。

完整 u=4 条带、一般偶偶 X5、一般 Q 排二、精确 Q=3、阶梯结论，以及
偶 u>=6、v=0 的 SG-1 见证缺口仍开放。本轮没有声称解决其中任一一般命题。

## 5. 审计与外部状态

本轮复查 PR #5、公开 Claude issue 及已连接的个人 Gmail GitHub 通知。
最新公开审计仍为 [#15](https://github.com/hang4309/open-math-research/issues/15)，
其历史交接反引号问题已在研究分支修复。个人邮箱仍只有旧 run 46286014849 通知；
没有新增属实证明缺口，也没有访问工作邮箱或发送消息。

本轮新证明由作者、独立 Reviewer 与全新上下文 Verifier 分开承担。
核验覆盖新后继表、一步回复、任意长度 E 偶块的有限 DFA 闭合、最小参数和依赖顺序。
旧十八后继分类及既有十五项作为固定输入复用；没有 SG 递归、游戏树展开、参数扫表、
旧测试或 CI 重跑。审计中保留实际执行记录与原始摘要，终稿另绑定状态和链接变更。

Q Sections 15、16 及旧审计现明确属于历史断点；当前结论看 Section 17。
旧原始审阅文件、脚本和观察保持原字节。下方历史总交接也逐字节保留，摘要为
a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45。
提交使用 [skip ci]；PR #5 保持 Draft，不合并、不改 main。

## 6. 下一窗短提示

> 读 PR #5 最新 HANDOFF.md 和 Q Section 17，只继续 Q。
> v=4 已闭合：G(X_d(4,4))=2，奇 d>=5；R meld(d,1^4)=2 和 A meld(c,2,1)=2 的精确域见新三篇短证明。
> M7,8 使用中央 d 与后继 1 合并到 A E_(d+1)(0)=2；M6,7 继续用用户指出的 d 与 2 合并到旧 v=2 基例。
> 下一选定父局面 X5(4,6) 未证明；先复用已证结果找剩余合并行，不能假设一般 R 条带或一般 A E/J。
> 先核对新增公开审计和个人邮箱 GitHub 通知，不访问工作邮箱；只修属实缺口。
> 不重做旧证明、不跑 SG 扫表或旧测试、不全文搬运旧聊天。成果独立核验后提交现有研究分支。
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


