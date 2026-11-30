# Q 模块最新交接 — 2026-11-30（UTC+8）

**D4 的短接口路线已被严格否定：对全部奇 d>=3，Bgap=Cgap=1，而 G(A)>=3。**
这里 A=(1,1,0,1,1,d,1)，不是上一轮 M34 的另一个短接口。
新结果封死了用 A=1 同时处理原 D4 两个端点的捷径；它没有给原 D4、R 或父局面赋值。
原父 X_d(6,2) 仍是奇 d>=5 时十三项排二闭合、五项开放；d=3 另有 D7。

## 1. 远端续接与本轮入口

- 研究分支：`crim4-staircase-sg-20261129`。
- [PR #5](https://github.com/hang4309/open-math-research/pull/5)：保持 Open、Draft、未合并；不改 main、不同步基线。
- 本窗起始远端确为 [b7084d4](https://github.com/hang4309/open-math-research/commit/b7084d4cd0c3bdc12126109f3278a7b51a7d896c)。上一窗虽记录“开始提交”，D4 四稿和审计包仍只在本地。
- 已恢复并首次公开上一窗整包：[e4f01b6](https://github.com/hang4309/open-math-research/commit/e4f01b60ba7d5db1d141c203be992667b8ca277f)。父提交、文件树、全部变更 blob 和实际根目录 HANDOFF 均已远端回读。未重复提交已发布的 M34 或历史审计修复。
- 本条交接与以下新证明同次发布。实际最新 HEAD 以 PR/分支回读为准；相对链接定位本文件所在版本。

| 用途 | 文件 |
|---|---|
| 最新数学结论与下一断点 | [Q Section 29](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#29-both-short-gaps-equal-one-the-a1-shortcut-is-refuted-30-november-2026) |
| U1 排一、四个短族奇偶公式 | [U1 障碍](research/CRIM4_Q_D4_U1_OBSTRUCTION.md) |
| U2 排一、Bgap=1、A>=3 | [U2 与 Bgap](research/CRIM4_Q_D4_U2_OBSTRUCTION.md) |
| Cgap=1、末零候选排一、另一条 A 下界证明 | [Cgap 反向结论](research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md) |
| 独立数学审查、恢复发布和本轮范围 | [本轮审计](audit/CRIM4_Q_D4_SHORT_INTERFACE_REVIEW.md) |
| 仍有效的 H/A/R 完整条件归约 | [原 D4 归约](research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md) |
| 上一窗四稿及十个窄支持的审计 | [D4 原包审计](audit/CRIM4_Q_D4_REDUCTION_REVIEW.md) |
| 原父完整十八子账 | [原父账](research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md) |

旧 Q Section 28、原 D4 四稿和冻结审计保留其历史阶段。那里“Bgap/Cgap 未赋值”的措辞只描述当时状态；本轮新结论以 Section 29 为准。

## 2. 两个所谓候选见证都不能取值一

定义

$$U_1(d)=(1,0,0,1,0,d,1),\qquad U_2(d)=(1,0,0,1,1,d-1,1).$$

第一稿从真实 c=1 共轭基例证明四个短族的奇偶公式，其中

$$G(1,0,0,0,0,c,1)=1\quad(c\ge1\text{ 奇}).$$

U1 的 D4 操作恰到该族的 c=d，故 G(U1)!=1。
第二稿证明

$$G(V_c)=1,\qquad V_c=(1,0,0,0,1,c,1),\quad c\ge2\text{ 偶}.$$

U2 的 D4 操作恰到 V_(d-1)，故 G(U2)!=1。d=3 使用实际 V2，所有基础公式包含对应的小参数。
上一窗已证的完整 mex 等价式是

$$G(B^{gap}_d)=1\iff G(U_1(d))\ne1\ \text{且}\ G(U_2(d))\ne1,$$

因此本轮结论是

$$\boxed{G(B^{gap}_d)=1,\qquad B^{gap}_d=(1,0,0,1,1,d,1).}$$

不能把“两项都排一”误读为 Bgap 排一；它恰好给 Bgap 的值一。

## 3. Cgap 也恰为一；末零候选同样失败

第三稿独立证明

$$\boxed{G(C^{gap}_d)=1,\quad C^{gap}_d=(1,1,0,0,1,d,1),\quad d\ge3\text{ 奇}.}$$

其实际归纳基例为

$$C^{gap}_1\cong(1,1,1,3,1)=1,$$

右边是旧三左接口的 t=3 调用。中央偶参数后继再减一次，回复到 Cgap_(d-2)；在 d=3 时恰到上述实际基例。
其余行由完整十后继表及已证短支持排一。旧 EvenL 只在 c=d+1>=4 调用。

同时新证 N_d=(1,1,0,0,0,d,0)=1。候选末零目标满足

$$(1,1,0,0,1,d,0)\xrightarrow{D5}N_d,$$

故该末零目标不是 SG 1，不能当作 Cgap 的值一回复。
第三稿只依赖第一稿的 R4/F3 短公式，不依赖第二稿或 Bgap 的精确值。

## 4. A=1 已被反证；R 的见证集合可以真正删去 A

A=(1,1,0,1,1,d,1) 有以下实际后继：

| A 的操作 | 目标 | 值 |
|---|---|---:|
| M23 | (1,1,1,1,d,1) | 0，完整奇参数 DFA 恒等式 |
| D2 | Bgap_d | 1，本轮第二稿 |
| D4 | Cgap_d | 1，本轮第三稿 |
| 删末 | (1,1,0,1,1,d) | 2，旧 odd-B 定理 |

所以 G(A)>=3；没有声称 A 恰为 3。
S_end=(1,1,0,1,1,d,1,1) 删末、R=(1,1,1,0,1,1,d,1) 首减修剪都到 A。
这些边已不能用作 SG-1 回复，也不能仅凭目标值至少三排除 S_end/R 的值一或值二。

R=2 仍是一条未完成的独立路线。其四个排二义务未变：

| R 的行 | 待排二后继 |
|---|---|
| D7 | C^R=(1,1,1,0,1,1,d-1,1) |
| M23 | M^R=(1,2,0,1,1,d,1) |
| M34=M45 | I=(1^5,d,1) |
| M67 | E^R=(1,1,1,0,1,d+1,1) |

还须有一个值一后继。由本轮 A>=3 与旧 I!=1，这个见证只能从 C^R、M^R、E^R 以及 T=(1,1,1,0,1,1,d) 中寻找。
删去 A 的理由现在是严格下界，不是其已有值二回复；T 仍不能因已有值二回复而被删去。

## 5. 原父义务和下一步

对全部奇 d>=5，X_d(6,2) 已闭合排二的十三项仍为：
D1、D2、D6、D7、D8、D9、M12、M34、M56、M67、M78、M89、删末。

**仍开放：D3、D4、D5、M23、M45。**
d=3 另有原 D7=(1^6,2,1,1)，所以仍为十二项闭合、六项开放。
本轮没有把任何原父义务从开放表移出。父 SG=2、一般 Q 排二、精确 Q=3 和阶梯结论仍未证明。

下一窗只沿 Q：先读本交接、Q Section 29 和本轮审计，复用 Bgap=Cgap=1 与全部短支持。
原 D4 可继续直接处理 H 的 S_end、O、R 三项，或核验 R=2 的四个排二条件及缩小后的值一见证集合。
不要继续尝试 A=1、Bgap!=1、Cgap!=1；这些命题已在全部奇 d>=3 上被否定。
O 的末零候选 (1,1,1,0,0,1,d,1,0) 仍未证明，不能因外形相似填值。

## 6. 外部反馈与核验范围

本轮已检查相关公开 Claude 标记审计 issue 及 PR 评论。#6/#7 已关闭；#9 的 Q 排版、#12 的方块条件、#15 的研究分支反引号修复均已存在，未重复提交。
未发现新的 Q 外部证明缺口。其它研究线、main 的文档和 #11 的 MNS Lean 加固建议不在本轮修改范围，未全局关闭相关 issue。

已授权个人 Gmail 的本仓库 GitHub 通知实际已检索并读取；最新相关审计通知仍对应公开 #11 建议，不是 Q 数学反例。
未检查工作邮箱、未重新授权、未发邮件或评论；公开记录不复制个人资料和邮件正文。
本轮起始和恢复发布后的实际 main 都是 `f82d7321cad795548e12c22adcfe503092250e91`。

三份新数学稿分别绑定冻结 SHA，经过独立 Reviewer 与无历史上下文启动的 Verifier。
所用方法为完整命名后继表、实际共轭基例、严格下降归纳、精确 DFA 种子/EE 恒等式及合法回复。
没有运行 SG 求值、递归游戏树、参数扫表、旧数学测试或 CI；没有把旧 CI 成功写成本轮无界证明认证。
旧失败的 U2 c=2 状态外推记录保留，新证明完全不依赖它。新的核验器解析失败也按真实退出码保留。
这是经模型分工复核的符号证明，不是 CRIM Lean 形式化。

下方历史总交接逐字节保留：17,004 字节，SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`。
其中两个既有失效导航链接仍是已披露的历史文档事项，不是新证明输入。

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


