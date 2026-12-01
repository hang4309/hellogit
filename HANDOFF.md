# Narayanan 0/1 模块最新交接 — 第三轮，2026-12-01（UTC+8）

**固定目标：任意 n>=1、任意简单无向图 G，per(I+Adj(G)) >= H(G)。本分支仍未得到全图证明。**
H 计数有向 Hamilton 顶点全排列，反向分别计数，n=1 时为 1；永久式允许固定点与 2-循环。
只研究同一对称 0/1 权重。本轮闭合的是明确负源子族的联合 Hall，不是整个参数图类的 Narayanan 不等式。
下方旧总交接是历史快照，不是恢复 CRIM 或修改 PR #5 的指令。

## 1. 固定版本与入口

- 仍在独立研究分支 `narayanan-01-20261201`。
- 本轮开始远端最新头与重新检出的本地头均为已核验基线 `bf3eb6569ac547a6edd97c0913a21c1c2dc9cc8a`；没有漏接更晚更新。此前临时工作目录已不存在，先读远端交接再检出此分支，没有重做前两轮。
- 受保护状态：main=`f82d7321cad795548e12c22adcfe503092250e91`；PR #5 Open、Draft、未合并，头 `e9800af1bcff47dffb8afcf181f580f859370f96`。本轮不修改它们。
- [当前状态与精确范围](research/NARAYANAN_01_STATUS.md)。
- [共享四环目标的联合加权 Hall](research/NARAYANAN_01_JOINT_SHARED_HALL.md)。
- [无界奇环类型的分层联合 Hall](research/NARAYANAN_01_JOINT_LAYER_HALL.md)。
- [共同匹配基点均匀预算的无界反例](research/NARAYANAN_01_COMMON_BASE_OBSTRUCTION.md)。
- [第三轮复核、实际日志与哈希](audit/narayanan01/round3/README.md)。

## 2. 本轮已经证明的统一分配

以下设 `n=2k+1`、`Δ(G)≤Δ`、`k≥Δ+2`，`F=complement(G)`。
所有环在 F 中，有向环只模旋转、不模反向；2-cycle 只计一次。
`S3=(一个3环)+(k−1)个2环`、`S5=(一个5环)+(k−2)个2环`，残余路径均为空。
`T4` 是单点残余路径加唯一4环和其余2环；`T2` 是单点残余路径加完美匹配。
这些目标覆盖非空偶数个顶点，属于原符号恒等式允许的正项。

### 2.1 同一个 T4 上的竞争已经有联合证书

S3 释放一个三角顶点，把其余边与外部2环合成保留两边的4环。
实际源度至少 `12(k−1−Δ)`；目标逆度至多 **8**，比基准的12更尖锐。

S5 使用两种关系：D 保持原方向删除一个顶点、沿弦闭成4环；E 删除顶点后取残余路径的两端匹配，
选一条边与外部2环合成4环，另一条留作2环。给 D 边权16、E 边权1。
若五环内部 G 弦数为 q、与外界的 G 边数为 r，则 `2q+r≤5Δ`，
源加权度至少 `16(5−q)+40(k−2)−8r≥40(k−Δ)`，目标加权逆度至多 `16·4+32(k−2)=32k`。

因此同一个目标收到的两类归一化负载之和不超过

    2/[3(k−Δ−1)] + 4k/[5(k−Δ)]。

只要此和≤1，每个源出权≥1、每个共同目标总入权≤1，故**任意混合子集** X 都满足 `|N(X)|≥|X|`。
这个证书的整数门槛是：`Δ=0` 时 `k≥5`；`Δ≥1` 时 `k≥5Δ+4`。
它不是注入存在性的已证最优门槛。另已证明 `Δ=0` 加入 T2 后对所有 `k≥2` 有共同证书。

### 2.2 更弱参数下，对无界多个奇环类型统一预约目标层

令 `𝒮_j` 是一个 `(2j+1)` 奇环加 `k−j` 个2环、空残余路径。
对所有 `1≤j≤k−Δ−1` 同时定义操作：释放 v，保留 Q−v 的整条路径，
用一个外部2环把它闭合为 `(2j+2)` 偶环，取两种接法和两个方向。
输出层 `𝒯_j` 有单点路径、唯一 `(2j+2)` 长偶环与其余2环。

正向实际度数至少 `4(2j+1)(k−j−Δ)`；逆度至多 `4j+4`。
目标唯一长偶环的长度识别 j，所以不同目标层确实互不相交。
对任意混合源集 `X⊆⊔_j 𝒮_j`，已经统一证明

    |N(X)| ≥ Σ_j [(2j+1)/(j+1)](k−j−Δ)|X∩𝒮_j| ≥ (3/2)|X|。

因此这是整个并集的 Hall，非两个未预约目标的单族匹配。
特别地 **k≥Δ+3** 时，S3 与 S5 同时分配到已明确预约的 T4、T6 两层。
源类型数量与奇环长度可以随 n 增长；没有固定规模枚举外推。

Hall 给出的匹配可用固定标签、固定顺序的增广路算法确定：每次增加一个已匹配源，有限次终止；
逆向重建同一匹配表后唯一查回原源。此为全局匹配及恢复，不能称为单步局部解码器。
层预约和共享容量证书目前只对各自明确声明的源并集成立，尚未排除并集之外的源再次占用这些目标。

前两轮图类定理及原恒等式继续保留，见旧证明稿；本轮未重跑它们，也未修改其数学内容。

## 3. 失败路线、旧障碍与首个未闭合义务

- **只改三角环的基线失败。** S3→T2 每个源3个候选，而目标逆度至少 `2(k−Δ)≥4`。
  指定 C9 复核为 `|S3|=462, |T2|=324`。另算得 `|S5|=1206, |T4|=1944`；
  `1668<1944` 只说明共同 T4 总量足够，不能替代 Hall，也不能把462/324误写成T4容量反例。
- **原参数范围不能一律只用 T4。** G 为空、k=2,3,4 时，`(|S3|+|S5|)/|T4|`
  分别为22/15、17/15、46/45。一般公式为 `2/[3(k−1)]+4/5`。
- **分层规则在原边界真实零度。** 对任意 `Δ≥5`，取 `G=K_(5,Δ)` 再添Δ个孤点；
  五环用5点侧，外部2环把Δ点侧与孤点配对。此时 `k=Δ+2`，所有候选6环都缺少接到非孤点端的 F 边，
  所选 S5 源在升环关系中度数为0。这个关系不能直接把≥Δ+3降为≥Δ+2。
- **共同 T2 基点均匀分配也不成立。** 有无界构造 `k=4m+1, Δ=k−2`，指定基点的
  `t=k,p=2k²,q=2k`，均匀源负载 `2t/3+p/5` 大于预约容量 `1+q/2`，且比值无界。
  它只否定该逐点预算，不提供全关系中的亏缺源集，不能说全局 Hall 被反驳。
- **第二轮 K4—桥—三角形没有通过。** 旧图 `k=3,Δ=4`，不满足密度假设。
  九个 A_D 中六个为3+4型；另外三个双匹配型**确实属于S3**，且新合环关系对它们实际零度，
  因为新4环须跨桥34，而简单环不能跨桥。旧 B 输入有二点残余路径，也不在当前源域。
  不得说九个 A_D 全都不属于 S3，或新 Hall 已经腾空旧的九个冲突目标。

**首个未闭合义务：**在 `k=Δ+2` 的边界，给 S3∪S5 联合选择更充分的实际切换边和统一容量，
允许 T2/T4/T6 等层自适应分配，并处理已经明确的零度源与均匀基点预算反例。
之后仍须把其他环型（包括3+4、较长奇环、多个奇环）及非空残余路径的源加入同一个目标容量证明。
单族 Hall、单个基点总量、或分别计算每层够大，均不能替代对整个声明源并集的混合子集 Hall。

## 4. Lean、复核和证据链的准确范围

- 新三份结构稿均未形式化，不能称为 Lean 已验证。本轮未运行 Lean 编译，也未运行或改动 CI。
- `Narayanan01.Conjecture` 仍是精确全域目标的 Prop 定义，不是已证定理；没有把 k、Δ 或源族限制加入原目标。
- 原 Lean 文件 SHA256 仍为 `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`。
  保留的实际编译范围仅为首轮矩阵/计数/权重对应和n=1，环境Lean4.36.0、Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。
- **目前保留的是本地编译日志，没有本轮 Narayanan CI 成功记录。** 新 issue #20 所指配置缺口已核实：
  lakefile只有Main目标，现有workflow不在本分支push触发，构建及公理检查也只针对Main/miller定理。
  本轮记录该证据界限，未把CI改造混入数学硬点；#20未关闭。
- 两个未参与写稿的新上下文审阅者分别核查共同目标证明、分层证明及无界反例，配合独立的局部检查。
  同模型角色分离检查不是外部同行评审；没有原创性认证。
- 共同目标初稿§10曾误排除全部A_D，作为P1修正。初稿、精确diff与修订稿哈希均保存；最终研究稿绑定修订版。
- 前两轮 publication manifests 分别绑定62f27e2、bf3eb65历史版本；其旧HANDOFF/STATUS哈希不应拿来验证当前文件。
  本轮使用round3内的新清单；原编译源码和此前证明稿保持字节不变。

## 5. 新 issue 与本轮执行边界

先读取最新远端 HANDOFF，再查询
`issues?state=all&sort=updated&direction=desc&per_page=30`，返回20条issue/PR记录。
新增相关条目为 [#20](https://github.com/hang4309/open-math-research/issues/20)，其评论列表为空。
已读正文，并直接核对lakefile和workflow确认上述证据问题。精确查询与状态在round3/initial_state.json。
没有发issue/comment、没有联系作者或重连邮箱。

前两轮原文、平方权重区分、公开论文和GitHub检索记录沿用，未重做。
本轮只攻并集目标分配；有限代码只核查方向常数、重复输出、点名C9和两个结构反例族的小型实例，
没有扩大图阶表。未找到公开解答不等于证明无人解；新部分结果也不主张原创性。

## 6. 下一窗短提示

> 先读本分支最新HANDOFF及新issue，从实际远端头接续，不重复前三轮。
> 全图目标仍未证明。本轮已证共享T4的联合负载证书，以及 j≤k−Δ−1 的整个单奇环源并集分层Hall。
> 接着处理原边界k=Δ+2：五环升六环有真实零度源，共同T2基点的均匀预算也有无界反例。
> 需要把不同源对T2/T4/T6的竞争放进同一个状态相关的流/Hall或可逆增广证明；不给单族结果冒充并集结果。
> 旧七点桥障碍仍未通过，三个匹配型A_D在新关系中零度；非空残路和3+4等源尚未纳入。
> 只在narayanan-01-20261201记录。保留main、CRIM、PR#5；仅实际编译过的Lean才标验证。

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

