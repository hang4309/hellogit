# Q 模块最新交接 — 2026-11-30（北京时间，UTC+8）

**当前成果：完整正偶右侧条带已闭合，G(X_d(4,n))=2，全部奇 d>=5、正偶 n>=2。**
本轮新增任意偶 n>=6 的归纳；既有 n=2、n=4 证明直接复用。
原断点 X5(4,6) 已证明。下一选定父局面为 X5(6,0)，其 SG-1 见证仍未证明。

## 1. 固定版本与当前入口

- 研究分支：crim4-staircase-sg-20261129。
- [PR #5](https://github.com/hang4309/open-math-research/pull/5)：Open、Draft、未合并；不改 main，不同步基线。
- 本轮起点：[51e8d15](https://github.com/hang4309/open-math-research/commit/51e8d15167099ac50de40762d6ab717c0592960a)。
- 本轮证明提交：[1636054](https://github.com/hang4309/open-math-research/commit/16360543bf3ba506d9549025d670a916aa8d45aa)；完整 SHA：16360543bf3ba506d9549025d670a916aa8d45aa。
- 本交接另作后续提交；最新 HEAD 以读取 PR 为准。

| 用途 | 文件 |
|---|---|
| 当前结论与下一断点 | [Q 总笔记 Section 18](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#18-the-complete-four-left-one-positive-even-strip-30-november-2026) |
| R 的短基底回复 | [L/V 短证明](research/CRIM4_Q_R_ZERO_THREE_REPLACEMENT.md) |
| 两个左合并的共同目标 | [完整 R 条带](research/CRIM4_Q_R_GENERAL_STRIP.md) |
| A 的短基底回复 | [C^(3) 十后继证明](research/CRIM4_Q_A_ZERO_THREE_REPLACEMENT.md) |
| 完整新归纳与 Q 推论 | [完整 A 条带](research/CRIM4_Q_FOUR_LEFT_GENERAL_STRIP.md) |
| 独立审阅与实际符号核验 | [本轮审计](audit/CRIM4_Q_GENERAL_STRIP_REVIEW.md) |
| 当前计划 | [正值证明计划](research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md#current-q-checkpoint-the-full-positive-even-u4-strip-is-closed) |

## 2. 本轮精确结果与参数域

记 R=(3,1)、A=(1,1,1,1)，X_d(a,b)=(1^a,d,1^b)，meld 为边界词连接。
令 B_c(q)=(c,1^q,0,2)、M_c(q)=(c,1^q,0,3)、E_c(p)=(c,1^p,2,1)，
J_d(p,s)=(d,1^p,2,1^s,0,1)。所有所示段长均非负。

| 族 | 精确参数域 | SG |
|---|---|---:|
| (3,0,d,0,2) | 奇 d>=3 | 1 |
| L_d=(3,0,d,0,3) | 奇 d>=3 | 2 |
| C^(3)_d=(1,1,1,0,d,0,3) | 奇 d>=5 | 2 |
| R meld B_c(q) | 偶 c>=4 | 1 |
| R meld M_c(q)、R meld E_c(p) | 偶 c>=4 | 2 |
| R meld J_d(p,s) | 奇 d>=5 | 2 |
| R meld(d,1^n) | 奇 d>=5、偶 n>=4，含旧 n=4 | 2 |
| A meld B_c(q) | 偶 c>=6 | 1 |
| A meld M_c(q)、A meld E_c(p) | 偶 c>=6 | 2 |
| A meld J_d(p,s) | 奇 d>=5 | 2 |
| X_d(4,n) | 奇 d>=5、正偶 n>=2，含旧 n=2、4 | 2 |

两个前缀的 M 基底不能互相照搬：R 使用新 L 和旧 K 回复；A 的中央递减孩子
(1^4,c-1,0,3) 递减第四个左 1，到 C^(3)_(c-1)=2，要求偶 c>=6。
R 的偶参数行和奇参数矩形均为 1；A 的奇参数矩形至少为 3，均不充当 SG-2 回复。

A E 只扩到偶 c>=6。固定 A E_c(0)=2 仍覆盖偶 c>=4，但不声称 E_4(p>0)。
这一区别通过 J 的边界回复保留：s=0,p=0 时递减 d 到固定 E_(d-1)(0)；
s=0,p>0 时合并 d 与后继 1，到新 E_(d+1)(p-1)，其偶参数至少为 6。

## 3. 完整条带如何闭合

对偶 n 从固定 n=4 出发归纳，同时覆盖所有奇 d>=5。
右合并孩子 A meld(d,1^p,2,1^r)，其中 p+r=n-2，分成四类：

| 情形 | 一步 SG-2 回复 |
|---|---|
| p=0 | 合并相邻 d 与 2，到 X_(d+2)(4,n-2) |
| r=0 | 删除最后 2，到 X_d(4,n-2) |
| r=1 | 合并 d 与第一个后继 1，到 A E_(d+1)(p-1) |
| p>=1、r>=2 | 递减倒数第二个右 1，到 A J_d(p,r-2) |

前两类严格减少 n；n=6 时只调用既有 n=4 定理。p=0 类保留用户指定的直接
中央合并思路，无需先借助 J。任意内部右合并才使用本轮新证 E/J。
两个首部左合并回复到新 R 条带，其他前缀、零孩子和接口排除复用固定输入。
末项删除给 SG 0，末项递减给既有 SG 1，所有后继排除 2，故完整 mex 为 2。

一步推论：偶 c>=4、正偶 n>=2 时，X_c(5,n) 左界合并到 X_(c+1)(4,n)=2，
所以 G(X_c(5,n))!=2。特别得到全部正偶 n 的 Q(5,n) 排除 2；不指定其精确值。

## 4. 已证输入与严格保留的边界

继续复用，不重做证明：

- [v=2 基础](research/CRIM4_Q_FOUR_LEFT_BASE_D3.md)：奇 d>=3 时 G(X_d(4,2))=2。
- [v=4 定理](research/CRIM4_Q_FOUR_LEFT_V4_CLOSURE.md)：奇 d>=5 时 G(X_d(4,4))=2。
- [双零间隔族](research/CRIM4_Q_FOUR_LEFT_TWO_GAPS.md)：D/R/C/A 前缀，奇 d>=5，任意两个非负段长。
- [D/C X 条带](research/CRIM4_Q_DC_PREFIX_X_STRIPS.md)：奇 d>=5、偶 n>=4；C meld(d,1,1) 仍不取 2。
- [用户指定的旧 C_d 回复](research/CRIM4_Q_LEFT_ZERO_C_REPLY.md)：G(1,1,1,0,d,0,1)=2，奇 d>=3；与本轮末项为 3 的 C^(3) 区分。
- [原 M6,7 直接回复](research/CRIM4_Q_V4_CENTRAL_MERGE_REPLY.md)：合并相邻 d 与 2 到旧 X_(d+2)(4,2)=2。

新条带的下界仍是奇 d>=5；只有旧 n=2 定理包含 d=3。没有 R n=2 新定理，
没有 A M_4(q) 或 A E_4(p>0) 新定理，也没有一般 OAE 正值保持定理。
依赖顺序为固定输入、L/V、相互独立的 R 与 C^(3)、A B/M/W/E/J、最后 A X；无循环。

## 5. 下一选定断点

只继续 Q。取 X5(6,0)=(1,1,1,1,1,1,5)。旧 Q Section 7.2 已提供精确零后继分类，
但偶 u>=6、v=0 的 SG-1 见证仍未证明。先列完整一步后继并寻找实际 SG-1 见证。
自然候选 X4(6,0)=1 仍未证明，只是可能的充分路线；不能把整个父局面问题
等价缩成这个候选等式。正右侧的终端零见证要求 v>=2，不能移用到 v=0。

一般偶偶 X5（超出已证 u=0、2、4 的相应稳定域）、一般 Q 排二、精确 Q=3、
阶梯结论均仍开放。本轮没有启动其他主族或扩大成一般 X3 问题。

## 6. 审计与外部状态

本轮复查 PR #5、公开 Claude issue 及已确认的个人 Gmail GitHub 通知。
最新公开审计仍为 [#15](https://github.com/hang4309/open-math-research/issues/15)，
其历史交接反引号问题已在研究分支修复。个人邮箱仍只有旧 run 46286014849 通知；
没有新增属实证明缺口，没有访问工作邮箱，没有发送邮件、issue 或 PR 评论。
实际 main ref 仍为 f82d7321cad795548e12c22adcfe503092250e91。

四篇新证明分开经过 Reviewer 与全新上下文 Verifier，先核对文件和来源摘要，
再核验完整一步分类、符号回复、任意段长、有限 DFA 闭合、最小参数与归纳顺序。
这是对新证明的符号核验；没有 SG 求值/递归、游戏树展开、参数扫表、旧测试或 CI 重跑。
终稿另绑定状态和链接变更；原作者稿与独立核验记录按原字节归档。

Q Sections 7--17 是历史断点，当前结论看 Section 18。下方历史总交接逐字节保留，
摘要为 a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45。
提交使用 [skip ci]；PR #5 保持 Draft，不合并、不改 main。

## 7. 下一窗短提示

> 读 PR #5 最新 HANDOFF.md 和 Q Section 18，只继续 Q。
> 已证 G(X_d(4,n))=2，奇 d>=5、正偶 n>=2；本轮新增 n>=6，旧 n=2/4 直接复用。
> R M/E 的偶参数域为 c>=4；新 A M/E 只有 c>=6，E_4(0) 单独来自旧证明。
> 新 C^(3)_d=(1,1,1,0,d,0,3)=2 只要求奇 d>=5；不要混同旧末项为 1 的 C_d。
> 下一父局面 X5(6,0) 未证明，优先处理 SG-1 见证；X4(6,0)=1 只是未证候选。
> 先核对新增公开审计和个人邮箱 GitHub 通知，不访问工作邮箱；只修属实缺口。
> 不重做旧证明，不跑 SG 扫表或旧测试，不全文搬运旧聊天。独立核验后提交现有研究分支。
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


