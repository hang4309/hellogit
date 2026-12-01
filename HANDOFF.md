# Narayanan 0/1 模块最新交接 — 第二轮，2026-12-01（UTC+8）

**固定目标：任意 n>=1、任意简单无向图 G，per(I+Adj(G)) >= H(G)。本分支仍未得到全体图证明。**
H 计数有向 Hamilton 顶点全排列，反向分别计数，n=1 时为 1；永久式允许固定点与 2-循环。
只研究同一对称 0/1 权重目标。本轮从相交奇环的恢复断点继续，没有重做首轮。
下方旧总交接是历史快照，不是恢复 CRIM 或修改 PR #5 的指令。

## 1. 固定版本与入口

- 仍在独立研究分支 `narayanan-01-20261201`。
- 本轮开始核对远端与本地，最新头均为用户指定已验证基线 `62f27e2956b7d030751cbc0ae9c78a2b880706aa`，没有漏接更晚提交。后续进展记录在这个分支上。
- 受保护快照：main=`f82d7321cad795548e12c22adcfe503092250e91`；Draft PR #5 为 Open、Draft、未合并，头 `e9800af1bcff47dffb8afcf181f580f859370f96`。本轮不修改它们。
- [当前状态与边界](research/NARAYANAN_01_STATUS.md)。
- [父块恢复的完整证明](research/NARAYANAN_01_BLOCK_RECOVERY.md)。
- [单 K4 非二分块的无界计数证书](research/NARAYANAN_01_K4_BLOCK_CERTIFICATE.md)。
- [K4 局部恢复及拼接反例](research/NARAYANAN_01_LOCAL_SWITCHING_OBSTRUCTIONS.md)。
- [第二轮复核、哈希与实际执行记录](audit/narayanan01/round2/README.md)。

## 2. 本轮已经闭合的部分结果

### 2.1 割点相交奇环：有完整恢复算法

若补图 F 的每个块都是二分图或单个简单奇环，则目标对任意 n 成立。
这覆盖任意 cactus 补图、任意多个奇环共享割点、任意块树深度，并允许任意二分块。

对负配置 (C,P)，所选奇环 Q 是整个奇环块。若原余路 P 的首点为 r，
以 r 给其 F 分量的全顶点—块关联树定根；其他分量用最小顶点定根，P 空时全用固定根。
排除 Q 的唯一父顶点，其余至少两个顶点均可接在 r 前面；用前两个顶点编码 Q 的方向。
释放所选 v，把 Q-v 的唯一完美匹配改作 2-循环，并把 v 前置于 P。

**恢复次序不可交换：**先从输出路径删首点 v，精确恢复原有序 P；再按 P 重建根；
v 的唯一父块就是原 Q；候选排名恢复方向；删除匹配并还原 Q。
v 可以是连接任意多个子块的割点，但仍只有一个父块。覆盖数减一且至少保留一个 2-循环，
所以是负配置到非空正配置的单射，不占用已经减掉的 H(G) 项。

最低门槛已过：三角形 012、034 共顶点 0，空 P 时根为 0，分别只释放 1/2 与 3/4。
旧碰撞 `((12),(34);[0])` 不再是这四个输入的像。旧“所有奇环两两顶点不交”类包含于新类。

### 2.2 K4 无可释放点：另一个无界部分定理，尚未统一恢复

父块奇环定理本身**不覆盖 K4**。另已给出分组计数证明：若 F 唯一非二分块是 K3 或 K4，
其余块任意二分，则目标成立；借助首轮已证的遗传 join 闭包，还可允许每个 F 连通分量各有至多一个这样的非二分块。

固定块外偶环族 D 与删掉块内路径顶点后的字 sigma，允许 sigma 有坏相邻间隙。
令 t<=4 为可用块内顶点数，R_j 为把 j 个不同顶点放进不同合法槽、填满所有坏槽的方案数。
块内非空环族的差值为
`L2=R0`、`L3=R1-2R0`、`L4=9R0+R2-2R1`。
利用块外顶点至多一个 F 邻点在该块内，证明这些量对任意长 sigma 均非负。
K4 的 9 个满覆盖是 6 个有向四环加 3 个双匹配，解决单独 K4 的 8 个负态容量问题。
这是无界分组计数证明，不是已经构造的统一释放/吸收逆映射。

另有局部恢复引理：选中三角形在 K4 块 B 内、P 空或首点在 B 外时，可用父块恢复 B，
再由输出中 B 内唯一的 2-循环恢复原三角形。它不是任意 K4 块树的定理。

## 3. 失败路线与首个未闭合义务

1. **单偶环吸收容量不足，无界反例族。** F=K_m，偶 m>=4，
   “一个有向 (m-1)-环加余下单点路”有 `m(m-2)!` 个输入，但有向 m-环只有 `(m-1)!` 个。
   首例 K4 是 8>6。原目标在这些图上成立；不可能的是指定单射机制。
2. **全部九种 K4 码仍会与别处释放碰撞。** F 为 K4 块 0123、三角块 456、桥 3–4。
   对 0123 的任意偶满覆盖 D，负输入 `A_D=(D,(456);empty)` 均按父块法释放 5，
   得到 `Y_D=(D,(46);[5])`。另一个负输入 `B_in=((123),(46);[0,5])`
   若保持外部环 (46) 与后缀 [5]，仅把 0123 吸收为满覆盖，其像必为这九个 Y_D 之一，全部已被占用。
   两输入各只有一个奇环，改奇环优先顺序无效。要延伸就必须重分配一些已有释放像、改变外部状态，或做链式切换。
3. **单块正证书不能不带符号地逐块相乘。** 两 K4 共割点时，固定另一块的有向三角形为 D、sigma 空。
   第一块的局部 9-8=1 被外部奇号翻转，固定组实际是 9 个负态对 8 个正态。
   这不是总猜想反例，但严格否定无条件的无符号块树提升。

**下一个硬义务：**构造可从输出识别操作块的带符号边界不变量或可逆链式重分配，
同时恢复原环、方向、原路径和其他环，并证明不落入空覆盖项、无冲突且过程终止。
至少应处理上述七顶点全九码冲突与外部奇环族的符号翻转。当前没有这个一般证明。
普通非二分二连通块内部的奇环重叠仍未闭合；diamond 的一候选点障碍也没有被父块定理覆盖。

## 4. Lean 与复核的准确范围

- `Narayanan01.Conjecture` 仍是精确全域目标的 `def ... : Prop`，无目标 axiom、无 sorry，不是已经证明的定理。
- 本轮未改动、未重编该 Lean 文件；SHA256 仍为 `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`，与首轮实际编译源码一致。
- 首轮实际编译范围保留：矩阵为 I+Adj、两权重的指示函数解释、永久式等于合法置换数、计数/权重等价、n=1。Lean 4.36.0，Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。
- 父块单射、K4 证书、局部 no-go，以及首轮结构部分定理均未形式化；不能称为 Lean 通过。
- 本轮证明稿先冻结哈希，再交未参与写作的新上下文审阅者检查；实际针对性程序与日志单独保存。同模型的角色分离检查不是外部同行评审。
- 程序只检查具体恢复/方向/槽位/碰撞义务，没有扩大图阶枚举表，不作为任意 n 证明。
- 首轮 `audit/narayanan01/PUBLICATION_SHA256SUMS.txt` 是 `62f27e2` 的历史清单；本轮改变了 HANDOFF/状态文件，不应把旧清单当成当前整树清单。当前绑定见第二轮清单。

## 5. 新 issue 与本轮范围

开始时精确查询仓库 issue 的 `Narayanan`（updated 降序、topn 30）无返回；另读
`issues?state=all&sort=updated&direction=desc&per_page=30` 的全部 19 条 issue/PR 记录。
没有发现新的 Narayanan 条目；最新 #19 是既有另一 Lean 目标的 comparator 建议，本轮未执行或改动其 CI。
查询、返回编号及时间见第二轮 `initial_state.json`。没有发 issue/comment 或联系作者。

首轮原文、平方权重区分与公开检索记录沿用，不重做；仍不把“未找到公开解答”写成“证明无人解”。
本轮只解决上述相交奇环恢复硬点及其直接 K4 边界，不恢复 CRIM，不转其他问题。

## 6. 下一窗短提示

> 读本分支最新 HANDOFF、新 issue 和第二轮三份研究稿。全图目标仍未证明。
> 割点相交奇环已由“原余路定根—子顶点释放—父块恢复”闭合，不要重做蝴蝶或扩大有限扫表。
> K4 单块加任意二分附着有分组证书，但未与父块规则统一；从 K4—桥—三角形七顶点全九码冲突继续。
> 需要全局可恢复的块选择/带符号边界/链式重分配，并给出无冲突及终止证明。
> 保留 main、Draft PR #5、旧 Lean 模块与 CI 不动。只有确实编译的 Lean 才标验证，只在同一研究分支记录。

---

## 以下逐字节保留 main 基线的历史总交接

来源 `main@f82d7321cad795548e12c22adcfe503092250e91/HANDOFF.md`。
历史字节数 16619；SHA-256 `1791c4e6d0f0ef09ceffb5e297e3a596acf4c97ae1da5e2e76565fcfc43641b4`。
其中“Current”“active”“下一步”均是旧快照，当前任务以上文为准。

---

## Current live state — 30 November 2026 (UTC+8)

- Canonical repository: https://github.com/hang4309/open-math-research
- Current `main` head before this handoff refresh: `7872fb0b96208be63af4bac4bd038449e1f76a18`. Latest main Lean CI [run 46285903989](https://github.com/hang4309/open-math-research/actions/runs/46285903989) passed.
- Active research branch `crim4-staircase-sg-20261129` head: `9172061b1785705cc4b5d95355b536c7925c61a0`.
- Draft PR #5: open, Draft, unmerged. GitHub reports `mergeable=false` / `mergeable_state=dirty` against base SHA `719e5f86e362dec284885ec2377d2d35e4d380e6`; do not merge. It needs a separate base-sync/conflict-resolution pass before any future merge, and user approval is required.
- Latest completed CRIM finite-check CI [run 46286349753](https://github.com/hang4309/open-math-research/actions/runs/46286349753) passed at Q-note commit `8a30d5989fa347b06efb16dadc485fef5f6ae835). It ran the C finite verifier, independent Python recursion, 17-state automaton transcription, exact odd one-domino base checker (totals 1, 3, 5), and Q total-five/cross-axis boundary checker. The one-domino checker assertion was corrected after the first run exposed an overly strong witness-key assertion; the failed development run [46286014849](https://github.com/hang4309/open-math-research/actions/runs/46286014849) is retained transparently.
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
- `Z_L(u,v,w)=(1^u,0,1^v,2,1^w)), with `u>=1`;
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
2. Prove the `Q) family (single increment 4) first; finite data show SG 3 in all 72 T-child instances.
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

