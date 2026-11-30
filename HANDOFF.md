# Q 模块最新交接 — 2026-11-30（UTC+8）

**本轮只处理 D6，已证 G(1^5,0,d,1,1)=1，覆盖所有奇 d>=3。**
完整账有七个 P 后继、九个非 P 后继；后者均有实际 SG-1 回复。
关键新支持 A4=(1^4,0,d,1) 先独立证明，再用于 D6 的首减与删末两行。
选择 d=5 时，X5(6,2) 的十八后继已有十二项排二闭合、六项待证。
父局面的 SG=2、一般 Q 排二、精确 Q=3 和阶梯结论仍未证明。
原父 d=3 的 D7 继续开放；本轮没有假设 D5/D6 共用候选的值。

## 1. 固定版本与入口

- 研究分支：`crim4-staircase-sg-20261129`。
- [PR #5](https://github.com/hang4309/open-math-research/pull/5)：Open、Draft、未合并；不改 main，不同步基线。
- 本轮固定数学输入：[6eacee8](https://github.com/hang4309/open-math-research/commit/6eacee8f915d56d170e84354bb65e81f395f6e90)，其中 D8 已证到全部奇 d>=3。
- 本条根目录交接与下列新证明、审计记录在同次提交发布。最新 HEAD 以读取 PR/分支为准；相对链接定位到本文件所在版本。

| 用途 | 文件 |
|---|---|
| 当前结论、九条回复与剩余义务 | [Q Section 26](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#26-complete-zero-gap-replies-close-original-d6-30-november-2026) |
| D6 完整 mex、A4 与新短支持 | [D6 奇参数证明](research/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md) |
| 八个新末零支持及其完整账 | [D6 末零支持](research/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md) |
| 两路独立核验及发布绑定 | [D6 审计](audit/CRIM4_Q_D6_REVIEW.md) |
| 复用 C=(1^5,0,d,0,0)=1 | [D8 支持 §5](research/CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md) |
| 复用偶 c>=4 接口 | [五左偶数接口](research/CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md) |
| 复用精确 OAE 末零提升 | [旧正值辅助定理](research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md) |
| 原父完整十八子账 | [父局面历史账](research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md) |

## 2. D6 的完整 mex 与九条回复

记 H_d=(1^5,0,d,1,1)，d 为任意奇数且 d>=3。17 个合法操作产生 16 个不同后继；
唯一重复是 M56=M67，两种合并都去掉内部零并得到 P 局面 X_d(5,2)。
七个 P 后继恰为 D3、D7、D9、M23、M45、M56=M67、M89。
下列标签属于 H 自身，不要与原父 X_d(6,2) 的标签混同。

| H 的非 P 后继 | 实际 SG-1 回复及依据 |
|---|---|
| D1 | 删末项到新证 A4_d=(1^4,0,d,1) |
| D2 | 减末项到新证 T1_d=(1,0,1,1,1,0,d,1,0) |
| D4 | 减末项到新证 T2_d=(1,1,1,0,1,0,d,1,0) |
| D5 | 减末项到 (1^4,0,0,d,1,0)，精确 OAE 前缀 (1^4,0,0) 与后缀 (d,1,0) |
| D8 | 减末项到已证 D8 支持 C_d=(1^5,0,d,0,0) |
| M12 | 减末项到新证 T3_d=(2,1,1,1,0,d,1,0) |
| M34 | 减末项到新证 T4_d=(1,1,2,1,0,d,1,0) |
| M78 | 合并去零到旧 (1^5,d+1,1)=1，c=d+1>=4 |
| 删末项 | 减首项并裁去首零到新证 A4_d |

七个 P 后继提供值 0；每个非 P 后继都有值 1 的选项，因此自身不能取值 1。
完整 mex 为 1。此论证不猜定九个非 P 后继各自的精确正值。
共同子局面 (1^4,0,0,d,1,1) 只通过其实际末减回复排除 1，未被指定某个候选 SG 值。

## 3. A4 先证明；c=2 的新支持明确覆盖端点

A4_d=(1^4,0,d,1) 的三个难行分别首合并到
Wv=(2,0,1,0,d,1)、Wj=(2,1,0,0,d,1)、Wp=(3,1,0,d,1)。
三者均有独立完整 mex 证明。新 B=(2,0,1,d,0) 及下列三个偶数支持由完整全 P 表证明 SG=1：
(2,0,1,0,c,0)、(2,1,0,0,c,0)、(3,1,0,c,0)，域为所有偶 c>=2。

因而 W 支持中的 c=d-1 在 d=3 时实际等于 2，仍有本轮新证明支持。
旧五左偶数接口仅在 c=d+1>=4 调用；旧一般 OAE 偶数保护后缀的 c>=4 域没有被扩大。
末零辅助证明只调用旧定理明确允许的 OAE 前缀和 (d,1,0) 后缀。
依赖顺序无环，不以 D6、D5 或原父候选值为前提。

## 4. 原父准确进度与下一断点

对所有奇 d>=5，十二项排二已闭合：
D1、D2、D6、D7、D8、D9、M12、M56、M67、M78、M89 和末项删除。

**仍需排二的六项恰为：D3、D4、D5、M23、M34、M45。**
这就是所选 X5(6,2) 的当前断点。旧零、一见证继续有效；父 SG=2 尚未证明。
d=3 有十一项闭合、七项待证：上述六项再加原父 D7=(1^6,2,1,1)。
不要把该原父 D7 与 D8 的固定双零支持或本轮三个新偶数支持混同。

下一窗从上述六项选择一项。复用 D6、D8、M12、已证域内的 D7、六左零右边界和四左条带。
已否定的 I_d=(1^5,d,1)=1 不可再用。本轮候选 A2=(1,1,0,d,1) 也不能取值 1：
它末减到旧 N_d=(1,1,0,d,0)=1。旧 M45、B 后接 11、失效 S2 移位输入与 Delta 障碍仍保留原范围。

## 5. 审计、证据与外部状态

先读最新 HEAD、实际根目录交接和公开审计。与 6eacee8 相比未见新增相关 Q 审计缺口；
#9 的 Q 排版、#12 的平衡方块条件、#15 的本分支历史反引号修复均保留。
继承范围审查未发现新的 P0/P1 缺陷。没有修改或认证这些 issue 的 main 或其它研究线部分，未全局关闭 issue。

两个冻结稿分别交独立 Reviewer 与无历史上下文 Verifier 核验。各角色先核哈希，再检查完整账、
全参数碰撞、P/N 恒等式、实际回复、旧源域和无环依赖。作者不自评为通过。
辅助稿附录内嵌作者输出声明；两份独立报告明确披露已见该声明，并仅以各自实际新运行和证明审查为依据。
起草中的错误 OAE 前缀、被排除的 A2 路线及未完成的 R/S/U 终零路线按真实范围留档。
发布绑定另作字节与范围核查，不重跑数学。

这是模型分工核验的符号证明，不是 CRIM Lean 形式化。
不跑 SG 求值/递归、游戏树展开、参数扫表、旧数学测试/证书或 CI。
邮件只查询已授权个人 Gmail 的本仓库 GitHub 通知；未访问工作邮箱、未重新授权、未发送邮件或评论。
公开 PR 评论为空；最近相关通知仍是公开 #11 建议和历史提交失败通知。
实际 main 保持 `f82d7321cad795548e12c22adcfe503092250e91`。
最近列出的分支工作流仍是历史 6316eec 的 run 46291772192，不能作为本轮无界证明的 CI 认证。

> 下一窗先读 PR #5 最新 HEAD、根目录 HANDOFF、Q Section 26 和 D6 审计。
> D6 已证 SG=1，覆盖所有奇 d>=3；A4 和 c=2 新支持有独立完整证明。
> X5(6,2) 尚有 D3、D4、D5、M23、M34、M45 六项排二；d=3 另加原父 D7。
> 只攻 Q，先核相关公开审计；邮件只看已授权个人 Gmail 的 GitHub 通知。
> 经独立核验的成果与根目录交接提交同一研究分支；保持 PR #5 Draft，不合并、不改 main。

下方历史总交接逐字节保留：17,004 字节，SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`。
其中旧快照的两个缺失相对导航目标仍是既有历史文档事项，不是本轮证明依赖。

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


