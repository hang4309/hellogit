# Q 模块最新交接 — 2026-12-01（UTC+8）

**本轮推进：证明 V12_d=(2,1,0,0,1,d,1,1) 在全部奇 d>=3 时恰为一，关闭 O 的局部 M12。全域非中央 O 排二义务由四项减为三项：D2、D8、M89。**

这里的 M12 是 O_d=(1,1,1,0,0,1,d,1,1) 的首合并，不是原父 X_d(6,2) 的同号操作。O=2、原父 D4 和一般 Q 仍未证明；继续只攻 Q。

## 1. 已核实远端断点

- 本轮起始研究分支及 [PR #5](https://github.com/hang4309/open-math-research/pull/5) HEAD 均为 [30f25b37](https://github.com/hang4309/open-math-research/commit/30f25b37b1f39a9080e8f2e5ce915bb01853c821)。上一轮共享 A/偶 Y 包已实际发布，不重复提交。
- 研究分支为 crim4-staircase-sg-20261129。PR #5 保持 Open、Draft、未合并。
- 实际 main ref 仍为 f82d7321cad795548e12c22adcfe503092250e91。不合并、不改 main、不做基线同步；PR 的旧 base.sha 不是实时 main ref。
- 本页、三份冻结数学稿及独立审查证据同次发布。下一窗先查实际远端 HEAD；本页不预填本次提交自己的 SHA。

## 2. 当前入口

| 用途 | 文件 |
|---|---|
| 三项残差与准确量词 | [Q Section 34](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#34-the-local-o-m12-child-has-value-one-1-december-2026) |
| V12=1 与 O-M12 闭合 | [主证明](research/CRIM4_Q_O_M12_VALUE_ONE.md) |
| D5 子的值一回复 | [左支持](research/CRIM4_Q_O_M12_LEFT_SUPPORT.md) |
| D7 与 M67 子的值一回复 | [右支持](research/CRIM4_Q_O_M12_RIGHT_SUPPORT.md) |
| 独立审查、执行和哈希 | [本轮审计](audit/CRIM4_Q_O_M12_REVIEW.md) |
| 原始完整 O 表和中央归纳 | [O 条件归约](research/CRIM4_Q_D4_O_TWO_REDUCTION.md) |
| 原父十八行台账 | [原父归约](research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md) |

三稿保留独立审查所绑定的原字节，稿内 author/pending 标记属于作者冻结阶段；接受范围以本轮审计为准。各稿 Z/R/U 等短名都是局部别名，跨稿必须写完整元组。

## 3. 本轮完整 mex 的关键内容

V12_d=(2,1,0,0,1,d,1,1) 有 14 个原始操作、12 个不同后继。八行是全域 P，值零；其余四行各有实际值一回复：

| V12 的局部行 | 完整子局面 | 该子局面的实际回复及值一目标 |
|---|---|---|
| D5 | (2,1,0,0,0,d,1,1) | D8 -> (2,1,0,0,0,d,1,0)=1，新左支持 |
| D7 | (2,1,0,0,1,d,0,1) | D8 -> (2,1,0,0,1,d,0,0)=1，新右支持 |
| M67 | (2,1,0,0,1,d+1,1) | M56 -> (2,1,0,0,d+2,1)=1，旧 Wj |
| drop | (2,1,0,0,1,d,1) | D1 -> (1,1,0,0,1,d,1)=1，旧 Cgap |

因此所有 V12 后继都排一，而零确实出现，完整 mex 等于一。四条回复来自 V12 的后继，不能把它们当成 V12 自己的值一选项。O 的实际 M12 后继就是 V12=1，所以这一 O 行排二。

左支持 (2,1,0,0,0,d,1,0) 的完整选项值集为 {0,2}，唯一值二来自旧 (1,1,0,0,0,d,1,0)=2。
右支持先证明 (2,0,0,1,d,0,0)=1；再处理 (2,1,0,0,1,d,0,0) 的唯一非 P 首减子 (1,1,0,0,1,d,0,0)，用其 M12 到前一值一族排一。不能把后一支持误写成 all-P。

所有新值一族只声称奇 d>=3，端点直接覆盖 d=3。主稿的最小旧源调用为 Cgap_3 与 Wj_5；中央 d-1=2 仅作零值 DFA 身份。没有新归纳、d=1 假设或正值合同下界外推。

## 4. 当前三项全域非中央 O 义务

| O 局部操作 | 仍需证明不等于二的完整子局面 |
|---|---|
| D2 | (1,0,1,0,0,1,d,1,1) |
| D8 | (1,1,1,0,0,1,d,0,1) |
| M89 | (1,1,1,0,0,1,d,2) |

一般固定奇 d>=3 还须保留中央 C_d=(1,1,1,0,0,1,d-1,1,1)!=2，共四项点态条件。d=3 时中央可回复实际 O1=2，故剩三项；更大 d 只有在较小 O_(d-2)=2 已证明后才能消去中央项。

“全部奇 d>=3 上 O_d=2”与“这三项在全部奇 d>=3 上都排二”等价。这是条件等价，尚未证明其中任一侧。

原父 X_d(6,2) 仍是奇 d>=5 时 13/18：D3、D4、D5、M23、M45 开放；d=3 另留 D7，仍为 12/18。O=2、原父 D4、原父精确值、一般 Q=3 及阶梯公式均未证明。

## 5. 保留的既有成果与路线边界

上一轮共享 A_c=(1,2,0,0,c,1,1)=2 与偶 Y_c=(1,1,0,0,0,c,1,1)=2，均只覆盖偶 c>=4；它们关闭 O-M23/M67，其中 Y 是 M67 的第二条证明，不多计闭合。偶 K_c=(1,1,1,0,0,0,c,1)=2 的偶 c>=4 域及 O-D6/M78 闭合保留。O-D3 和原父已完成的 M12/M34/D6/D8、奇 d>=5 的 D7 也保留。

旧 Kshort、W/S、R=2、H=1、L^M45=2 路线已被排除，不重试；旧 R/S、五左 I 的条件与 d=3/c=2 例外不抹掉。新的右支持只证明 (2,1,0,0,1,d,0,1)!=1，没有证明它恰为二，不能据此直接关闭 O-D8。

## 6. 审计与下一断点

个人 Gmail 可访问且已检查。05:01:54（UTC+8）的增量审计确认：上一包在远端，Claude #16/#17 正文及更新时间不变，无新增非 PR issue、评论或 review；PR #5 的更新时间仅反映上一包发布。邮箱重叠查询返回零项、零不可读消息、无下一页。发布前最终增量与发布后回读，以本轮审计文件的实际观察为准；没有发送邮件或 GitHub 评论。

三份数学稿分别由独立 Reviewer 和全新上下文 Verifier 检查；四张完整表共 48 个原始操作、34 个表内不同后继、137 项全域仿射行对检查。这些是符号证明对象计数，不是 SG 样本。没有运行 SG 求值器、递归树、参数扫表、旧数学检查器或 CI，没有声称 Lean 形式化。

下一步仍只攻 O 的 D2、D8、M89，优先 D8=(1,1,1,0,0,1,d,0,1)。从它的完整一步表继续寻找实际值二回复，或完整证明其其他精确值。现有右支持的排一结论不能当作值二结论。已完成 O-M12 不再重开。

下一窗短提示：先读研究分支 HANDOFF.md，核对 PR #5 实际 HEAD 与 GitHub/个人邮箱增量，确认 O-M12 值一包是否已经发布，不重复提交。继续 Q 的 O 三项 D2/D8/M89，优先 D8；保留中央项真实 O1 基例与严格降二前提，不把排一当值二。PR #5 保持 Draft，不合并、不改 main。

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


