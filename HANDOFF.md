# Q 模块最新交接 — 2026-12-01（UTC+8）

**本轮推进：证明 A_c=(1,2,0,0,c,1,1) 在全部偶 c>=4 时恰为二，关闭 O 的局部 M23 和 M67。六项全域非中央排二义务减为四项：D2、D8、M12、M89。**

另有独立依赖链证明 Y_c=(1,1,0,0,0,c,1,1)=2（偶 c>=4），给 O-M67 子局面第二条实际回复。它不再额外计一次闭合。O=2 和原父 D4 仍未证明；只继续 Q。

## 1. 已核实断点与发布约束

- 本轮起始实际研究分支、PR #5 HEAD 均为 [40ef6b9a](https://github.com/hang4309/open-math-research/commit/40ef6b9aef3663d4e1efbb1dd70541d7291ef0de)。上一轮偶 K 包已在远端，本轮不重复提交。
- 研究分支 `crim4-staircase-sg-20261129`；[PR #5](https://github.com/hang4309/open-math-research/pull/5) 保持 Open、Draft、未合并。
- 实时 main ref 仍为 `f82d7321cad795548e12c22adcfe503092250e91`。不合并、不改 main、不做基线同步；不把 PR 的旧 base.sha 当作实时 main。
- 本页、四份冻结数学稿、独立审查、全新上下文验证与证据同次发布。下一窗先读实际远端 HEAD 确认是否已有本包，不预填本提交自身的 SHA。

## 2. 当前直接入口

| 用途 | 文件 |
|---|---|
| 当前四项残差与准确量词 | [Q Section 33](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#33-shared-even-replies-close-o-m23-and-o-m67-1-december-2026) |
| 一族同时关闭 O-M23/M67 | [共享 A 回复](research/CRIM4_Q_O_M23_M67_SHARED_REPLY.md) |
| O-M67 的另一条 D3 回复 | [偶 Y 回复](research/CRIM4_Q_O_M67_EVEN_REPLY.md) |
| 两条主证明的共同短支持 | [偶 T2/T3 支持](research/CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md) |
| 两条末端候选的严格障碍 | [候选障碍](research/CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md) |
| 审查、全域符号执行与冻结哈希 | [本轮审计](audit/CRIM4_Q_O_M23_M67_REVIEW.md) |
| 原始完整 O 表、实际 O1 与中央归纳 | [O 条件归约](research/CRIM4_Q_D4_O_TWO_REDUCTION.md) |
| 原父完整十八行台账 | [原父归约](research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md) |

四份数学稿保留受审原字节。稿内 author/pending 记录冻结前的作者阶段；当前接受结论以本轮审计为准。每稿 A/B/R 等字母都是局部别名，跨稿引用必须带完整元组。

## 3. 本轮真正的一步值二回复

对全部奇 d>=3，令 c=d+1>=4。

| O 局部行 | O 的完整子局面 | 该子局面的实际一步回复 |
|---|---|---|
| M23 | (1,2,0,0,1,d,1,1) | M56 -> A_c=(1,2,0,0,c,1,1)=2 |
| M67 | V_c=(1,1,1,0,0,c,1,1) | M23 -> A_c=2 |
| M67，同一行的第二条证明 | 同一个 V_c | D3 -> Y_c=(1,1,0,0,0,c,1,1)=2 |

因此两项 O 子局面均不等于二。三条回复只关闭两个不同 O 行。共享 A 稿自身足以完成这两项；偶 Y 稿不依赖共享 A，共享 A 也不依赖偶 Y。

两条证明分别使用共同支持中的 G(1,0,0,c,2)=1 与 G(1,0,0,0,c,2)=2（均覆盖全部偶 c>=2）。共享 A 的关键端点另立真实固定基例 G(2,0,0,2,1)=1：其中央子 (2,0,0,1,1) 实际共轭为 (1,1,3,0)=2。由此 B2 -> B3 -> A4 的链合法。旧 EvenL 的原合同仍是 c>=4，不能把新基例当作旧文原已覆盖。

本轮两个主要值二族 A、Y 只声称偶 c>=4，没有声称它们在 c=2 也为二。旧奇 Y_d!=2（奇 d>=3）与新偶 Y_c=2 相容。

## 4. 当前四项全域非中央 O 义务

O_d=(1,1,1,0,0,1,d,1,1) 已有实际零、一后继。旧 O-D3、上一轮 O-D6/M78 与本轮 O-M23/M67 已排二。剩余为：

| O 局部操作 | 仍需证明不等于二的完整子局面 |
|---|---|
| D2 | (1,0,1,0,0,1,d,1,1) |
| D8 | (1,1,1,0,0,1,d,0,1) |
| M12 | (2,1,0,0,1,d,1,1) |
| M89 | (1,1,1,0,0,1,d,2) |

一般固定 d 还须保留中央 C_d=(1,1,1,0,0,1,d-1,1,1)!=2，共五项点态条件。d=3 时中央可回复实际 O1=2，故剩四项；更大 d 只有在 O_(d-2)=2 已证明后才能消去中央项。

“所有奇 d>=3 上 O_d=2”与“这四项在所有奇 d>=3 上都排二”等价。这是条件等价，不是 O 已闭合。

原父 X_d(6,2)：奇 d>=5 仍为 13/18，D3、D4、D5、M23、M45 开放；d=3 另留 D7，仍为 12/18。O=2、原父 D4、原父精确值、一般 Q=3 和阶梯公式均未证明。所有编号须先说明相对于 O、V、A、Y 还是原父。

## 5. 已排除路线与保留的旧成果

本轮候选障碍另证 G(1,0,1,0,0,t,1)=2（正奇 t）和 G(1,0,1,0,0,c,2)=2（偶 c>=2）。V 的末端 M67/M78 候选各自 D2 到这些值二族，因此候选自身不等于二。它们是 V 出发的两步路径，不能冒充 V 的一步值二回复。V 真正的值二回复是上表 M23 和 D3。

上一轮偶 K_c=(1,1,1,0,0,0,c,1)=2（偶 c>=4）及其 O-D6/M78 两个闭合保留。原父已完成的 M12/M34/D6/D8 及奇 d>=5 的 D7 保留。旧 Kshort、W/S、R=2、H=1、L^M45=2 失败路线不重试；R/S 与五左 I 的条件范围和 d=3、c=2 例外不抹掉。

## 6. 审计与下一步

个人 Gmail 可访问且已检查。04:21:45（UTC+8）的增量核对确认：Claude #16/#17 未更新，无新增 issue/评论/PR review；邮箱查询返回零项、零不可读消息、无下一页。查询起点与前次重叠 63 秒。发布前后进一步回读以审计文件内的实际时间为准。没有发送邮件或 GitHub 评论。

四份数学稿分别经过作者之外的独立 Reviewer 与未共享作者/Reviewer 对话和实现的全新上下文 Verifier。每次交接先核对 SHA-256，再重建一步后继、全域碰撞、DFA 恒等式、真实共轭、合法回复和参数域。全域表的对象计数不是 SG 样本覆盖率。没有执行 SG 求值器、递归游戏树、数值扫表、旧数学检查器或 CI；没有声称 Lean 形式化。

下一步只攻上述四项，优先 O-M12=(2,1,0,0,1,d,1,1)，从其完整一步表检查能否直接排二或证明其他精确值。现有 P/N 身份只用于零值，不给拒绝态指派正 nimber。不要重开已完成的 O-M23/M67，也不要预设下一个候选值。

下一窗短指令：`先读研究分支 HANDOFF.md，核对 PR #5 实际 HEAD 与 GitHub/个人邮箱增量，确认共享 A 与偶 Y 包是否已发布，不重复提交。继续 Q 的 O 四项 D2/D8/M12/M89，优先 M12；各稿同名字母须用完整元组区分。A/Y 的 c>=4 不套 c=2，中央条件保留真实 O1 与严格降二前提。PR #5 保持 Draft，不合并、不改 main。`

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


