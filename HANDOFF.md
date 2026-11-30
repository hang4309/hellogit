# Q 模块最新交接 — 2026-11-30（UTC+8）

**本轮只继续原 D4；D4 排二尚未闭合，原父开放项计数不变。**
已核验十个窄 SG-1 支持及两个失败候选，给出 D4、短接口 A、删末接口 R 的完整合法表和精确 mex 条件。
原 D4 的 SG=1 路线现只剩本局面的 D1、D5、删末三个后继排一；
短接口中 Bgap 的嵌套测试进一步由五项、三项缩到两项。
这些是已证明的支持与条件归约，不是 D4=1、R=2 或父局面=2 的证明。

## 1. 固定输入与当前入口

- 研究分支：`crim4-staircase-sg-20261129`。
- [PR #5](https://github.com/hang4309/open-math-research/pull/5)：Open、Draft、未合并；不改 main，不同步基线。
- 本轮固定数学输入：[b7084d4](https://github.com/hang4309/open-math-research/commit/b7084d4cd0c3bdc12126109f3278a7b51a7d896c)，其中原 M34 已证到全部奇 d>=3。
- 本条实际根目录交接与新证明、审计记录同次提交；实际最新 HEAD 以读取 PR/分支为准。

| 用途 | 文件 |
|---|---|
| 当前 D4 状态、十个支持和剩余义务 | [Q Section 28](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#28-original-d4-complete-reductions-and-two-short-gap-conditions-30-november-2026) |
| D4、A、R 完整表；E、Y、L 的新证明；X 失败候选 | [D4 主归约](research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md) |
| 两个主末零回复和两个短支持 | [D4 末零支持](research/CRIM4_Q_D4_TERMINAL_SUPPORTS.md) |
| 偶 S 的实际 S0 归纳、Z 排一、原五条件账 | [偶 S 与 gap 账](research/CRIM4_Q_D4_GAP_S_SUPPORT.md) |
| J、W 的完整 mex，最新 Bgap 两条件 | [奇参数补充](research/CRIM4_Q_D4_ODD_GAP_REPLIES.md) |
| 独立数学复核、失败记录及发布绑定 | [D4 审计](audit/CRIM4_Q_D4_REDUCTION_REVIEW.md) |
| 原父完整十八子账 | [父局面历史账](research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md) |

主稿中的“三条件”和偶 S 稿中的“五条件”是保留的冻结阶段；它们的等价式仍有效。
当前 Bgap 断点以奇参数补充的两条件式为准。不要把保留正文中的“current”当作更晚进度。

## 2. 原 D4 的完整 SG-1 路线只剩三行

对所有奇 d>=3，原 D4 为

$$H_d=(1,1,1,0,1,1,d,1,1).$$

H 有 17 个合法操作、16 个不同后继；唯一合并碰撞是 M34=M45。
六个 P 行为 D7、D9、M23、M34=M45、M67、M89。
十个非 P 行中七行已有实际 SG-1 回复：

| H 的行 | 一步回复及依据 |
|---|---|
| D2 | D9 减末项到新 T2=(1,0,1,0,1,1,d,1,0)=1 |
| D3 | D9 到 (1,1,0,0,1,1,d,1,0)=1；精确 OAE 前缀 ENEN\|NN\|ENEN 后接 (d,1,0) |
| D6 | D9 到旧 D6 T2=(1,1,1,0,1,0,d,1,0)=1 |
| D8 | D9 到旧 D8 B=(1,1,1,0,1,1,d,0,0)=1，含 d=3 |
| M12 | D8 到旧指定 P1 前缀支持 (2,1,0,1,1,d,1,0)=1 |
| M56 | D8 到新 T56=(1,1,1,0,2,d,1,0)=1 |
| M78 | M34 合并掉内部零，到旧 (1^5,d+1,1)=1；c=d+1>=4 |

尚未排一的三个后继恰为

$$S^{end}_d=(1,1,0,1,1,d,1,1),\quad
O_d=(1,1,1,0,0,1,d,1,1),\quad
R_d=(1,1,1,0,1,1,d,1).$$

完整 mex 给出 G(H_d)=1 当且仅当这三项都不等于 1。
其中 S_end 删末、R 首减修剪都到 A_d=(1,1,0,1,1,d,1)。
O 的末减候选 (1,1,1,0,0,1,d,1,0) 仍未证明为 1，不能按末零外形填补。

## 3. A 与 Bgap：需要的方向不能倒置

A 的 13 个操作合成 12 个不同后继，4 P、8 非 P。
新 Y_d=(2,0,2,d,1)=1 通过实际 M12 回复闭合 A 的 M45 行。
其余已完成行复用旧三左接口、D6 Wv、Delta 排一、偶 V 和旧 B=2。
准确地，

$$G(A_d)=1\iff G(B^{gap}_d)\ne1\ \text{且}\ G(C^{gap}_d)\ne1,$$

其中 Bgap=(1,0,0,1,1,d,1)，Cgap=(1,1,0,0,1,d,1)。
两者均未赋值，A=1 既未证明也未否定。

Bgap 的完整表是 12 个操作、10 个后继、2 P、8 非 P。
偶 S、旧回复和最后的奇 W 补充逐步排除其六条非 P 行后，精确剩余为

$$U_1(d)=(1,0,0,1,0,d,1),\qquad
U_2(d)=(1,0,0,1,1,d-1,1),$$

$$\boxed{G(B^{gap}_d)=1\iff G(U_1(d))\ne1\ \text{且}\ G(U_2(d))\ne1.}$$

因此要为 A 证明所需的 Bgap!=1，必须证明 U1、U2 中至少一项等于 1；
证明两者都不等于 1 反而会得到 Bgap=1，进而否定 A=1。
另一缺口 Cgap 仍需独立排一。以下两个回复候选不能充当其值一见证：

- X=(2,0,0,1,d,1) 经 M45 到新 L_(d+1)=(2,0,0,d+1,1)=1，故 X!=1。
- Cgap 合并两个零到 (1,1,0,1,d,1)，旧定理给出的值是 2。

Bgap 的自然合并子 Z=(1,0,0,2,d,1) 同样不是值一：M56 到新 S_(d+1)=(1,0,0,2,d+1)=1。
这些只否定指定回复，不决定 Cgap、Bgap、A 或原 D4 的值。

## 4. 新支持的准确域与 d=3

| 新证 SG-1 家族 | 完整适用域 |
|---|---|
| (2,0,2,c,0) | 偶 c>=2，完整 all-P 表含 c=2 |
| (2,0,2,d,1) | 奇 d>=3，中心回复使用上一行的 c=d-1 |
| (2,0,0,c,1) | **偶 c>=4**；不声称 c=2 |
| (1,0,2,d,1,0)、(3,0,2,d,1,0) | 奇 d>=3 |
| (1,0,1,0,1,1,d,1,0)、(1,1,1,0,2,d,1,0) | 奇 d>=3 |
| (1,0,0,2,c) | 偶 c>=0；使用实际末零 S0 基例 |
| (1,0,2,d)、(1,0,0,2,d,0) | 奇 d>=3 |

最后两行先证 J=(1,0,2,d)=1，再用独立偶 S 证 W=(1,0,0,2,d,0)=1。
实际边 (1,0,0,1,1,d,0) 经 M45 到 W，闭合 Bgap 的旧 U3 条件。
d=3 使用新 E2、新 S2；旧偶五左接口与 L 只在 c=d+1=4 调用。
没有把 c>=4 的旧结论套到 c=2，没有从拒绝 DFA 状态推断正 nimber。

## 5. 另一路 R=2 仍缺排二和见证

H 可删末到 R，但 R=2 尚未证明。R 有 15 个操作、14 个后继，8 P、6 非 P。
其 D1 子 A 和删末子 (1,1,1,0,1,1,d) 都有实际旧 SG-2 回复，故这两行已排二。
仍需 R 的 D7、M23、M34=M45、M67 四行排二，并另有一个 SG-1 后继。
旧 I=(1^5,d,1)!=1，只能从见证集合移去 I；不能据两个已排二的子项有 SG-2 回复而排除它们值为 1。
完整必要充分条件在主稿第 3 节；这是不同于 H=1 路线的备选归约。

## 6. 原父准确进度与下一步

奇 d>=5 时，X_d(6,2) 的十三项排二仍为
D1、D2、D6、D7、D8、D9、M12、M34、M56、M67、M78、M89、删末。
**五项仍开放：D3、D4、D5、M23、M45。**
d=3 为十二项闭合、六项开放：这五项再加原 D7=(1^6,2,1,1)。
本轮没有把任何原父义务从开放表移出。
父 SG=2、一般 Q 排二、精确 Q=3 和阶梯结论仍未证明。

下一窗先读最新 HEAD、实际 HANDOFF、Q 第 28 节及本轮审计。
若继续 D4 短接口路线，应从 U1、U2 的实际 SG-1 可能性或 Cgap 的实际排一回复选择一项，
先列完整合法表再决定候选；O 的末零支持亦保持单列缺口。
不要重做已接受的 M34/D6/D8/M12，亦不要假定旧 I=1、一般 OAE 正值保持或 D5/D6 共用候选的值。

## 7. 审计、证据和外部状态

本轮先核最新远端及公开 #9/#12/#15 与 #11 建议，未见新增相关 Q P0/P1 继承缺口。
#11 属于 main/MNS 的 Lean CI 加固建议，未据此改本轮 Q 证明范围或改 main。
四份冻结数学稿分别交独立 Reviewer 与无历史上下文启动的 Verifier。
两路在判断前只读数学正文与固定接受源，独立重建完整表、全域碰撞、DFA 恒等式、回复、域和 mex；
作者程序与作者“通过”输出不作为独立判断。判断封存后再做发布字节和范围核对，不重跑数学。

保留 gap 作者在偶 B 的 c=2 固定点断言失败；该偶 B 没有被修补后偷换成已证结论。
保留此前不充分的 B=1 猜想更正、R 的见证集合逻辑修正、被否定的 X/Z 以及未推进的 M45 探索。
独立核验工具的解析失败也按真实退出码留档。没有以外层记录器成功掩盖内层失败。
不跑 SG 求值/递归、游戏树展开、参数扫表、旧数学程序/测试/证书或 CI。
这是模型分工核验的符号数学，不是 CRIM Lean 形式化。

邮件仅查询已授权个人 Gmail 的本仓库 GitHub 通知，仍只有已知公开 #11 通知作为对应事项；
未访问工作邮箱、未重新授权、未发邮件或评论。公开记录不包含个人邮箱资料或邮件正文。
实际 main 仍为 `f82d7321cad795548e12c22adcfe503092250e91`。
经核验的成果与本条根目录交接提交同一研究分支，PR #5 保持 Draft。

下方历史总交接逐字节保留：17,004 字节，SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`。
其中两个既有失效导航链接仍只是已披露的历史文档事项，不是新证明输入。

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


