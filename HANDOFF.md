# Q 模块最新交接 — 2026-12-01（UTC+8）

**本轮推进：完整证明 E_d=(2,1,0,0,1,d,0,1) 在全部奇 d>=3 时恰为二。O 的局部 D8 子 S_d=(1,1,1,0,0,1,d,0,1) 经 M12 到 E_d，故 S_d!=2。这只关闭 O-local D8；全域非中央 O 排二义务由三项减为两项：D2、M89。**

这里的 D8 是 O_d=(1,1,1,0,0,1,d,1,1) 的局部操作，原父 X_d(6,2) 的同号操作早已关闭。O=2、原父 D4、原父精确值和一般 Q 仍未证明；继续只攻 Q。

## 1. 已核实远端断点

- 本轮起始研究分支及 [PR #5](https://github.com/hang4309/open-math-research/pull/5) HEAD 均为 [e223fab2](https://github.com/hang4309/open-math-research/commit/e223fab2ac62853f5fba48fcc040e4f5ea14294a)，tree 为 b1ceb57b3eff7cbb459dce288dce5fc89cdf35d2。上一轮 O-M12 值一包已经实际发布，不重复提交。
- 研究分支为 crim4-staircase-sg-20261129。PR #5 保持 Open、Draft、未合并；不改 main、不合并、不做基线同步。
- 下一窗必须先核对实际远端 HEAD。本页不预填本次提交自己的 SHA；发布前最终审计及发布后回读以本轮审计的实际记录为准。

## 2. 当前入口

| 用途 | 文件 |
|---|---|
| 两项残差与准确量词 | [Q Section 35](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#35-a-value-two-reply-closes-the-local-o-d8-row-1-december-2026) |
| E=2 与 O-local D8 闭合 | [主证明](research/CRIM4_Q_O_D8_REPLY_TWO.md) |
| T=1、奇 F=2 与实际 CF2 端点 | [奇中段支持](research/CRIM4_Q_O_D8_ODD_MIDDLE_SUPPORT.md) |
| 偶 R=2，仅 c>=4 | [偶左回复](research/CRIM4_Q_O_D8_EVEN_LEFT_REPLY.md) |
| 实际 R2 边界与奇 V=2 | [三零回复](research/CRIM4_Q_O_D8_THREE_ZERO_REPLY.md) |
| 独立审查、实际执行与哈希接受范围 | [本轮审计](audit/CRIM4_Q_O_D8_REVIEW.md) |
| 原始完整 O 表、真实 O1 与中央归纳 | [O 条件归约](research/CRIM4_Q_D4_O_TWO_REDUCTION.md) |
| 原父十八行台账 | [原父归约](research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md) |

四份数学稿保留冻结原字节；稿内 author/pending 标记属于作者冻结阶段，接受范围以本轮审计为准。发布必须通过独立 Reviewer 与全新上下文 Verifier 的门，文档预览及作者自查不构成接受。各稿 T/F/R/V 等短名只指各自完整元组，跨稿必须写完整元组和参数域。

## 3. 本轮完整 mex 与真实边界

E_d 的完整表含 13 个原始操作、10 个不同后继。drop 到 (2,1,0,0,1,d,0) 是 P0；D8 到旧 U_d=(2,1,0,0,1,d,0,0)=1；其他八行各有一个实际值二回复，因此全部排二，完整 mex 为二。先前只知道 E!=1，本轮用完整表补成 E=2，没有把排一直接当成值二。

三份支持稿给出以下精确族：

| 完整局面 | 精确值与域 |
|---|---|
| (2,1,0,0,d,0,0) | 1，奇 d>=3 |
| (2,1,0,0,d,0,1) | 2，奇 d>=3；d=3 使用旧实际 CF2 边界 |
| (2,0,0,0,c,0,1) | 2，偶 c>=4 |
| (2,0,0,0,2,0,1) | 2，单独完整固定边界 R2 |
| (3,0,0,0,d,0,1) | 2，奇 d>=3；d=3 使用 R2，d>=5 使用偶 R_(d-1) |

R2 的三个必要固定输入使用真实共轭：

| 实际源 | 实际共轭及旧值 |
|---|---|
| (2,0,0,0,1,0) | (2,4,0)=2 |
| (2,0,0,0,2) | (1,0,4,0)=2 |
| (2,0,0,0,2,0,0) | (3,0,4,0)=1 |

这三个目标都在旧合同的 c=4 域内。R2 自己有完整六行 mex；没有将偶 c>=4 定理外推到 c=2。新证明没有 E/O 归纳，也没有较小 E 前提。O_D8 的实际单步回复是 S_d --M12--> E_d=2；两步 O -> S -> E 不能当成 O 自己的值二选项。

## 4. 当前两项全域非中央 O 义务

| O 局部操作 | 仍需证明不等于二的完整子局面 |
|---|---|
| D2 | (1,0,1,0,0,1,d,1,1) |
| M89 | (1,1,1,0,0,1,d,2) |

一般固定奇 d>=3 仍须保留中央 C_d=(1,1,1,0,0,1,d-1,1,1)!=2，共三项点态条件。d=3 时 C3 的实际 D7 回复到已证明 O1=2，故只剩上面两项；更大 d 只有先证明较小 O_(d-2)=2，才能利用同一回复消去中央项。

利用真实 O1 基例与严格下降的秩 n=(d-3)/2，“全部奇 d>=3 上 O_d=2”等价于“上面两项在全部奇 d>=3 上都排二”。这是条件等价，尚未证明其中任何一侧。

原父 X_d(6,2) 仍是奇 d>=5 时 13/18：D3、D4、D5、M23、M45 开放；d=3 另留原父 D7，仍为 12/18。O=2、原父 D4、原父精确值、一般 Q=3 及阶梯公式均未证明。

## 5. 保留的既有成果与路线边界

O-M12 已由 (2,1,0,0,1,d,1,1)=1 关闭。共享 A_c=(1,2,0,0,c,1,1)=2、偶 Y_c=(1,1,0,0,0,c,1,1)=2 和偶 K_c=(1,1,1,0,0,0,c,1)=2 都保留各自偶 c>=4 的范围；O-M23/M67/D6/M78 与更早 O-D3 的闭合保留。Y 是 M67 的第二条证明，不多计闭合。原父已完成的 M12/M34/D6/D8，以及奇 d>=5 的 D7，均不重做。

旧 Kshort、W/S、R=2、H=1、L^M45=2 的失败路线不重试；旧 R/S 与五左 I 的条件、d=3/c=2 例外继续保留。这些旧 R/S 是其原稿完整元组，不能与本轮 R_c=(2,0,0,0,c,0,1) 混同。未采用的 L=1 五表探索仅留作作者历史，不进入新证明依赖、表数或接受范围。

## 6. 审计与下一断点

本轮 remote_incremental 的 05:40:34（UTC+8）检查确认个人 Gmail 可访问，重叠查询零增量；Claude #16/#17 无新意见。本轮初始远端是上述 e223fab2，上一包已发布。之后的发布前最终增量与发布后回读另有实际记录，不能由这次初始检查代替；不预填本次提交 SHA。没有发送邮件或 GitHub 评论。

四稿合计六张完整表、64 个原始操作、42 个表内不同后继、118 对全域仿射比较加 15 对固定比较、36 项 EE seed/后缀身份加 6 个固定子词、3 个真实共轭及 6 个完整 mex。这里的行数是表内累计，既非全局不同局面数，也非 SG 样本数；未采用 L=1 五表不计入。没有运行 SG 求值器、递归树、参数扫表、旧数学检查器或 CI，没有声称 Lean 形式化。

下一步只攻 Q 的 O-D2=(1,0,1,0,0,1,d,1,1)，从这个明确命名族的完整一步表继续；M89 是另一尚未解决的非中央项。不重开已关闭 O-D8/M12，保留中央 O1 基例和较小 O 的真实前提。

下一窗短提示：先读研究分支 HANDOFF.md，核对 PR #5 实际 HEAD、GitHub（含 Claude Duet issue）及个人邮箱增量；邮箱不可访问则标未检查。先确认本轮 O-D8 值二回复包是否已在远端，不重复提交。继续 Q 的两项 O 残差，优先 O-D2 完整一步表。PR #5 保持 Draft，不合并、不改 main。

历史尾段原字节保留：17,004 字节，SHA-256
a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45。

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


