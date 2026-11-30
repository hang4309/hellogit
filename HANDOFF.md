# Q 模块最新交接 — 2026-12-01（UTC+8）

**本轮 O-D2 已完成。六份冻结数学稿的主结果是：C_d=(1,0,1,0,0,1,d,0,1) 在全部奇 d>=3 时恰为二；O 的局部 D2 子 A_d=(1,0,1,0,0,1,d,1,1) 经 D8 到 C_d，故 A_d!=2。这只关闭 O-local D2；全域非中央 O 排二义务只剩 M89。** 六稿已完成独立 Reviewer 与 fresh-context Verifier 的接受；实际接受范围以[本轮审计](audit/CRIM4_Q_O_D2_REVIEW.md)及 [acceptance_gate.json](audit/q_od2_reply/acceptance_gate.json) 为准。作者检查与本导航自身不替代独立接受。

这里 O_d=(1,1,1,0,0,1,d,1,1)。新值二回复 C_d 与旧中央子 (1,1,1,0,0,1,d-1,1,1) 是不同局面；本页把后者写成 B_d，旧文中仍保留其历史 C_d 名称。O=2、原父 D4、原父精确值、一般 Q=3 和阶梯公式仍未证明；继续只攻 Q。

## 1. 已核实的远端与审计断点

- 起始研究分支及 [PR #5](https://github.com/hang4309/open-math-research/pull/5) 的实际远端为 [ad41ccec](https://github.com/hang4309/open-math-research/commit/ad41ccec394051a4014da064dd8f3180041d728f)。上一轮 O-D8 值二回复包已经在该远端，不重复提交。
- 研究分支 crim4-staircase-sg-20261129；PR #5 保持 Open、Draft、未合并。不改 main、不合并、不作基线同步。
- 本轮发布前最终增量刷新已于 2026-12-01 07:09:48（UTC+8）完成：GitHub 的 17 条 issue/PR 记录相对 06:41:04 基线均无变化；Claude Duet #16/#17 的正文及评论无新增；个人 Gmail 可访问，GitHub 审计邮件重叠查询为零增量。14 次只读调用全部成功，邮箱状态为“已检查”。实际来源为 `od2_remote_prepublication.json`，SHA-256 `9aaa60b1fd3d44d95cfa298bcb0a54fcc370c975f63964417f1028d46cdebdeb`；归档定位见[本轮审计](audit/CRIM4_Q_O_D2_REVIEW.md)。
- 发布前刷新记录上述时点的远端状态；发布后远端回读仍须使用实际记录。本页不预填本次提交自己的 SHA，也不预先假定本包已上传；下一窗先核 PR #5 的实际 HEAD，再判断是否需要提交。

## 2. 当前入口

| 用途 | 文件 |
|---|---|
| 唯一非中央残差、点态与全域量词 | [Q Section 36](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#36-a-complete-value-two-reply-closes-the-local-o-d2-row-1-december-2026) |
| 新 C=2、A 经 D8 排二、O-local D2 闭合 | [主证明](research/CRIM4_Q_O_D2_REPLY_TWO.md) |
| L 的真实 d=1 基例、K=2、终端候选排除 | [短支持](research/CRIM4_Q_O_D2_SHORT_SUPPORT.md) |
| A 的 D3 候选失败与末尾 2 的 J_d | [D3 回复障碍](research/CRIM4_Q_O_D2_D3_REPLY_OBSTRUCTION.md) |
| 偶 T 从真实 T2 起归纳、固定 E2 与两个共轭 | [偶中央支持](research/CRIM4_Q_O_D2_EVEN_CENTRAL_SUPPORT.md) |
| 偶 P=2，关闭 C 的共同零合并子 | [偶零隙回复](research/CRIM4_Q_O_D2_EVEN_ZERO_REPLY.md) |
| T1=1、J0=2、末尾 0 的 J4=2 | [终端支持](research/CRIM4_Q_O_D2_C_TERMINAL_SUPPORTS.md) |
| 独立审查、fresh 验证、实际运行与冻结接受范围 | [本轮审计](audit/CRIM4_Q_O_D2_REVIEW.md)、[证据目录](audit/q_od2_reply/) |
| 原始完整 O 表、真实 O1 与中央回复 | [O 条件归约](research/CRIM4_Q_D4_O_TWO_REDUCTION.md) |
| 原父十八行台账 | [原父归约](research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md) |

六份数学稿保持冻结字节。短名只指所在稿的完整元组：D3 障碍稿的 J_d=(1,0,0,0,0,1,d,2) 与终端支持稿的 J4_d=(1,0,0,0,0,1,d,0) 不同，前者不是主 C 证明的输入。D3 候选障碍本身没有另关一条 O 义务。

## 3. 主 C 的完整 mex 与必要边界

C_d 的完整表有 14 个原始操作、10 个不同后继。drop 到 (1,0,1,0,0,1,d,0) 是 P0；D9 到 T1_d=(1,0,1,0,0,1,d,0,0)=1；其余八行各有实际值二回复，因此完整 mex 为二。回复从相应的 C 子出发，不能把两步 C -> 子 -> 值二目标当成 C 自己的值二选项。

关键支持的精确域如下：

| 完整局面 | 结果和端点 |
|---|---|
| L_d=(1,0,0,0,0,1,d) | 1，正奇 d>=1；实际 L1 正是旧 F4(1)=(1,0,0,0,0,1,1)=1，从真实基例严格下降归纳 |
| K_d=(1,0,1,0,0,1,d) | 2，奇 d>=3；不声称 K1 |
| Z_c=(1,0,1,0,0,0,c,0,0) | 1，偶 c>=2；c=2 使用已接受的实际旧 S2 输入 |
| T_c=(1,0,1,0,0,0,c,0,1) | 2，偶 c>=2；先证明实际 T2，再按 (c-2)/2 归纳 |
| E2=(1,0,1,0,0,0,2) | 2，单独六行固定证明，不是把旧偶 c>=4 的 E 定理代入 2 |
| P_c=(1,0,1,0,c,0,1) | 2，仅偶 c>=4；主证明调用 c=d+1>=4 |
| T1_d=(1,0,1,0,0,1,d,0,0) | 1，奇 d>=3 |
| J0_d=(1,0,0,1,d,0)、J4_d=(1,0,0,0,0,1,d,0) | 各为 2，奇 d>=3；J4 使用上述 L_d=1 |

实际 T2 使用 Z2=1、固定 E2=2、旧实际 CF2、R3(2)，以及两个真实值二共轭目标：

| T2 所需实际回复目标 | 实际共轭及旧值 |
|---|---|
| (1,0,0,0,0,0,2,0) | (2,0,6)=2 |
| (1,0,1,0,0,0,1,0) | (2,4,2)=2 |

两条共轭是边界词反转并交换 E/N 的真实等式，分别调用旧偶参数 6、4；不是移动零块的原则。T2 是同一完整 T 表的真实最小实例，不重复计作第四张表。主 C 的 d=3 两条中央回复调用的正是 T2；d+1 和其他 c>=4 合同保持各自下界。主 C 无较小 C 假设，也不预设 O=2。

## 4. 唯一全域非中央 O 义务与仍保留的中央条件

唯一尚未证明的非中央项是 O-M89：

$$V_d=(1,1,1,0,0,1,d,2),\qquad G(V_d)\ne2\quad(d\ge3\text{ 奇}).$$

一般固定奇 d>=3 仍须保留旧中央 B_d=(1,1,1,0,0,1,d-1,1,1)，故点态等价为

$$G(O_d)=2\iff\bigl(G(B_d)\ne2\ \text{且}\ G(V_d)\ne2\bigr).$$

一般有两项点态条件。d=3 时 B3 的实际 D7 回复到已证明的 O1=2，只剩 V3 一项；更大 d 只有先证明较小 O_(d-2)=2，才能用同一回复消去中央项。

以真实 O1 为基例、秩 n=(d-1)/2 严格下降，“全部奇 d>=3 上 O_d=2”等价于“全部奇 d>=3 上 V_d!=2”。这只是条件等价，两侧均未证明，不能据此宣布 O3 或其他 d>=3 的 O 已解。

原父 X_d(6,2) 的台账不变：奇 d>=5 为 13/18，D3、D4、D5、M23、M45 仍开；d=3 还保留原父 D7，故为 12/18。本轮只关 O-local D2，不关闭原父同号操作或原父 D4。

## 5. 证明对象计数与接受边界

| 数学稿 | 完整表 | 原始操作 | 表内累计行 | 仿射对 | 固定对 | EE 项 | 固定子词 | 完整 mex |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 短支持 | 2 | 21 | 14 | 43 | 0 | 12 | 2 | 2 |
| D3 候选障碍 | 2 | 26 | 18 | 73 | 0 | 18 | 0 | 1 |
| 偶中央支持 | 3 | 35 | 20 | 43 | 15 | 14 | 6 | 3 |
| 偶零隙回复 | 3 | 29 | 20 | 58 | 0 | 19 | 1 | 3 |
| 终端支持 | 3 | 33 | 20 | 58 | 0 | 20 | 0 | 3 |
| 主 C | 1 | 14 | 10 | 45 | 0 | 10 | 0 | 1 |
| 合计 | 14 | 158 | 102 | 320 | 15 | 93 | 9 | 13 |

另有两个新的固定共轭。102 是表内行数累计，335 对比较由 320 仿射对和 15 固定对组成；均非全局不同局面数或 SG 样本。D3 障碍的候选表没有精确 mex，不能把它计成第十四个 mex；实际 T2 不重复计数。旧 O1 和旧 S2 的已接受共轭不算本轮新共轭，未采用探索不计入。

独立 Reviewer 与 fresh-context Verifier 均已封存六稿 ACCEPT，P0/P1/P2 均为零；精确接受哈希与范围以本轮[审计记录](audit/CRIM4_Q_O_D2_REVIEW.md)及 [acceptance_gate.json](audit/q_od2_reply/acceptance_gate.json) 为准。作者检查与本导航自身不构成独立接受。没有运行 SG 求值器、递归树、数值参数扫表、旧数学 checker/证书或 CI，也不声称 Lean 形式化。

## 6. 下一断点

下一步只攻 Q 的 O-M89=(1,1,1,0,0,1,d,2)，从这个明确命名族的完整一步表继续。保留旧中央回复的真实前提；不重新打开已完成 O-D2、O-D8、O-M12，也不重试已否定的 Kshort/W/S/R/H/L^M45 路线。更早 O-M23/M67/D6/M78/D3 的闭合和原父既有成果继续保留，旧偶族 A/Y/K 的 c>=4 范围不外推。

下一窗短提示：先读研究分支 HANDOFF.md，再核 PR #5 实际 HEAD、GitHub（含 Claude Duet issues）及个人邮箱 GitHub 审计邮件；邮箱不可访问才标未检查。先确认本轮 O-D2 包是否已在远端，不假定已上传、不重复提交。继续唯一非中央残差 O-M89，不切模块。PR #5 保持 Draft，不合并、不改 main。

历史尾段从以下 marker 起原字节保留：17,004 字节，SHA-256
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


