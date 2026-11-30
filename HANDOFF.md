# Q 模块最新交接 — 2026-12-01（UTC+8）

**本轮实质推进：证明偶参数 K_c=(1,1,1,0,0,0,c,1) 在全部偶 c>=4 时恰为二，同时关闭 O 的局部 D6 与 M78。O 的全域非中央排二残差由八项降为六项。**

原父 D4 和 O=2 仍未闭合；原父台账不减少。只继续 Q。

## 1. 远端断点与发布约束

- 起始实际研究分支及 PR #5 HEAD 均为 [72d33fcc](https://github.com/hang4309/open-math-research/commit/72d33fcc7e748547fafff40c010b604be76cd7a2)。上一轮 O-D3 恢复包已在远端，本轮没有重复提交它。
- 研究分支 `crim4-staircase-sg-20261129`；[PR #5](https://github.com/hang4309/open-math-research/pull/5) 保持 Open、Draft、未合并。
- 实际 main ref 仍为 `f82d7321cad795548e12c22adcfe503092250e91`。不改 main、不合并、不做基线同步；PR 的 base.sha 快照不能替代实时 main ref。
- 本页与五份冻结证明、独立审查、新会话验证和导航同次提交。发布是否完成，以实际分支回读为准，不预填尚未生成的提交号。

## 2. 直接入口

| 用途 | 文件 |
|---|---|
| 当前六项残差及精确量词 | [Q Section 32](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#32-even-gap-replies-close-o-d6-and-o-m78-1-december-2026) |
| 同时关闭两项 O 义务的主定理 | [偶参数 K 证明](research/CRIM4_Q_O_EVEN_GAP_REPLY.md) |
| 主定理所用奇参数 M=2、偶末零 E=1 | [K6 奇参数障碍与支持](research/CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md) |
| 另三个候选的严格排除 | [首减 Y](research/CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md)、[四零 Z](research/CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md)、[中间 P](research/CRIM4_Q_O_D6_MIDDLE_REPLY_OBSTRUCTION.md) |
| 独立证据、命令、冻结哈希 | [本轮审计](audit/CRIM4_Q_O_EVEN_GAP_REVIEW.md) |
| 原始完整 O 表及中央归纳边界 | [O 条件归约](research/CRIM4_Q_D4_O_TWO_REDUCTION.md) |
| 原父完整十八行台账 | [原父归约](research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md) |

五份数学稿保留审查输入的原字节；其中 author/pending 等词是冻结时的记录，当前接受范围以本轮独立审计为准。

## 3. 两条真正的一步值二回复

对全部奇 d>=3，取 c=d+1>=4，主定理给出 G(K_c)=2。

| O 的局部行 | 完整 O 子局面 | 从该子局面的实际回复 |
|---|---|---|
| D6 | U_d=(1,1,1,0,0,0,d,1,1) | M78 -> K_(d+1) |
| M78 | V78_d=(1,1,1,0,0,1,d+1,1) | D6 -> K_(d+1) |

所以 G(U_d)!=2 且 G(V78_d)!=2。d=3 只调用 c=4；没有把 c>=4 引理用于 c=2。

K 的证明先建立七个明确短族的完整 mex，实际引入的中间正值均有合法后继、精确域和旧定理来源。四个只需排二的局面各有真实 0、1、2 后继，故至少三；未把下界写成精确值。证明不假定 O 或原父的值，也不依赖新的 T/Y 候选障碍。

## 4. 当前只剩六项全域非中央 O 义务

O_d=(1,1,1,0,0,1,d,1,1) 已有零和一的实际后继，所以 O>=2。此前 O-D3 加上本轮 D6、M78 已排二。剩余为：

| O 的局部操作 | 仍需证明不等于二的完整子局面 |
|---|---|
| D2 | (1,0,1,0,0,1,d,1,1) |
| D8 | (1,1,1,0,0,1,d,0,1) |
| M12 | (2,1,0,0,1,d,1,1) |
| M23 | (1,2,0,0,1,d,1,1) |
| M67 | (1,1,1,0,0,d+1,1,1) |
| M89 | (1,1,1,0,0,1,d,2) |

一般固定 d 仍须另保留中央 C_d=(1,1,1,0,0,1,d-1,1,1)!=2，共七项点态条件。d=3 的中央项可回复真实 O1=2，故剩六项；更大 d 只有在已证明 O_(d-2)=2 后才能消去中央项。

“所有奇 d>=3 上 O_d=2”与“这六项在所有奇 d>=3 上都排二”等价；这不意味着任一边已证明。

原父 X_d(6,2)：奇 d>=5 仍为 13/18 闭合，D3、D4、D5、M23、M45 开放；d=3 另加 D7，仍为 12/18。O=2、原父=2、一般 Q 排二、精确 Q=3 和阶梯公式均未证明。

## 5. 本轮排除的候选与保留的边界

- 奇参数 K^O6_d=(1,1,1,0,0,0,d,1) 有 M23 到 (1,2,0,0,0,d,1)=2，故它不等于二。不能把这个奇参数障碍误读成偶 K 定理失败。
- U 的 D1 子 Y=(1,1,0,0,0,d,1,1) 末减到 T=(1,1,0,0,0,d,1,0)=2，故 Y!=2。
- U 的 D2 子 P=(1,0,1,0,0,0,d,1,1) 末合到新 J=(1,0,1,0,0,0,d,2)=2，故 P!=2。
- U 的 D3 子 Z=(1,1,0,0,0,0,d,1,1) 末合到新 B=(1,1,0,0,0,0,d,2)=2，故 Z!=2。

这些候选障碍各自不关闭 U；真正关闭 U 的是本轮主定理给出的 U --M78--> K_(d+1)。U 内部的另一个 W 支线仅留作者断点，未纳入接受的定理，仍有 c=2 边界和合零行，不必为了 U 重做它。

既有 Kshort=2、W/S=2、R=2、H=1、L^M45=2 失败路线不重试。已有原 M12/M34/D6/D8 与奇 d>=5 的原 D7 结论保留。R/S 与五左 I 仍属条件归约，不能抹掉其 d=3、c=2 例外。

## 6. 审计、邮箱与下一步

个人 Gmail 可访问且已检查。最新公开 Claude issues 仍为 #16/#17，均无新增评论；PR #5 会话、inline、review timeline 为空。其外部有限 SG 报告仍未重新求值，也未当作新无界证明的前提。旧 #12/#15 及三个 L 的修正已在分支，不重复提交。

截至 2026-12-01 03:59:03（UTC+8），研究分支仍为起始 72d33fcc，main 不变。本轮 03:23:46、03:46:12、03:59:03 三次 Gmail 增量检查均为零，零不可读消息、无下一页。详细查询和时间见本轮审计证据。

五份新稿均由独立 Reviewer 和未共享作者/Reviewer 对话的新会话 Verifier 分别重建符号后继、全域碰撞、DFA 恒等式、合法回复、实际基例和参数域。没有 SG 求值器、递归游戏树、参数扫表、旧数学测试重跑或 CI 执行。旧 CI 成功不等于本轮正 nimber 证明的验证。

下一步继续六项 O 义务，优先 O-M67=(1,1,1,0,0,d+1,1,1)，先利用新偶 K_c=2 和 J_c=(2,1,0,0,c,1)=2 检查实际一步回复。不要预设该候选值，也不要回到已关闭的 O-D6/M78。

下一窗短指令：`先读研究分支 HANDOFF.md，核对 PR #5 的实际 HEAD 与 GitHub/个人邮箱增量，确认本轮偶 K 包是否已发布，不重复提交。只攻 Q 的 O 六项残差，优先 M67；奇偶 K 必须分开，c>=4 不可套 c=2。中央条件按真实 O1 和严格降二归纳保留。PR #5 保持 Draft，不合并、不改 main。`

下方历史尾段原字节保留：17,004 字节，SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`。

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


