# Narayanan 0/1 模块最新交接 — 第四轮，2026-12-02（UTC+8）

**固定原目标仍为任意 n>=1、任意简单无向图 G 的 per(I+Adj(G)) >= H(G)，目前未完。**
H 计数有向 Hamilton 顶点全排列，反向分别计数；n=1 时为1；永久式允许固定点和二环。
本轮得到新的无界源并集 Hall，不是整个参数图类的 Narayanan 定理。没有把全图目标改成带度数假设的命题。
下方 main 历史总交接仅为原样保留的快照，不是恢复 CRIM 的指令。

## 1. 固定版本与入口

- 继续同一研究分支 `narayanan-01-20261201`。
- 本轮先读远端最新 HANDOFF；远端和本地头都为第三轮已核验提交 `1fe7efee57076d13514481855fd788df165677ed`，没有更晚断点漏接。本地原有工作区干净；没有重做前三轮。
- 保护状态仍为 main=`f82d7321cad795548e12c22adcfe503092250e91`；PR #5 Open、Draft、未合并，头 `e9800af1bcff47dffb8afcf181f580f859370f96`。本轮不改 main、CRIM 或 PR #5。
- [当前精确状态](research/NARAYANAN_01_STATUS.md)。
- [用户五环 A/B 候选的独立核验与证明](research/NARAYANAN_01_PENTAGON_AB.md)。
- [S3/S5/S34 共享输出的同一容量证书](research/NARAYANAN_01_MIXED_34_HALL.md)。
- [任意既有偶环谱的统一负载及全偶目标障碍](research/NARAYANAN_01_EVEN_SKELETON_HALL.md)。
- [本轮证据、复核与复现入口](audit/narayanan01/round4/README.md)。

## 2. 本轮已经闭合的数学义务

所有辅助环在 F=补图G 中；有向环模旋转、反向不同，二环计一次。以下取 n=2k+1、Δ(G)≤Δ。
源都满覆盖且残路径为空，目标残路径为单点，所以它们确为原符号恒等式中的负项/正项子族。
分数权仅用于辅助二部关系的Hall证书；原图及原永久式的权重始终为0/1。

### 2.1 用户五环候选成立，且 q=0/q>0 的混合容量已核

固定外部二环，A 释放五环顶点并连续插入二环，B 释放二环一端、把另一端插入五环边；保持所用五环方向。
固定五环的十点标记图是 C10 的平方，循环间隙和四正则补集恒等式给出 e(S)≥2|S|−7。

设 q=|E(G[Q])|。q>0 保留原五环，每条实际边基础权1；q=0 允许同五点集全部24个有向 Hamilton 五环重排，每条实际边基础权1/24。
“24”包含改变循环次序，绝不是固定无向五环的正反两种方向。
固定外部二环，后者去重输出恰为 6[s(s−1)−2|A∩B|]，由此得到边界源基础出权：

    q>0：至少3Δ+4q；q=0：至少4Δ。

六环目标有6个连续二点块逆槽和6个插入点逆槽。每槽先唯一确定原五点集U，因此其q_U固定：
q_U>0至多一个权1源；q_U=0至多24个各权1/24源；两类不能在同槽相加成2。
整个混合源族的目标基础总入权≤12。

所以 Δ≥3、k=Δ+2 时 S5→T6 的联合 Hall 成立；S3仍可使用T4。
一般 m=k−2≥Δ 时同一计算给出 q>0 出权≥13m−10Δ+4q、q=0 出权≥14m−10Δ，逆槽仍12，
故结论同时覆盖全部 Δ≥3、k≥Δ+2。Δ≤2 的原边界未由这份证明解决。

用户带 Hamilton 路的压力族对所有 d≥8 成立：最大度d、指定外部二环合法，旧A为零、新B恰5d个保方向输出。
完整稿给出显式 Hamilton 顶点序列；此结论不依赖有限d样本。

### 2.2 本轮核心：三种源共享 T4/T6 的容量已经一起证明

记 S34 为一个有向三角Q、一个有向四环R、k−3个二环、空残路径。
已证明：

    Δ≥5，k≥Δ+2 ⇒ 对每个混合 X⊆S3 ⊔ S5 ⊔ S34，|N(X)|≥|X|。

这是包含原密度边界的无界源并集结论。目标为真实的 T4、T6、T44，没有复制目标或添加源类型标签。

- T4：令h为唯一四环中两端均邻接目标根的边数，a为目标匹配中两端均邻接根的边数。
  S3每边权1/12，入权≤h/6；S34直接释放三角点每边权(1−h/6)/(2a)，入权≤1−h/6。
  a=0时没有此类S34入边。两类在同一目标合计≤1。
- T6：令δ5=min(4Δ,3Δ+4)，S5基础权除以δ5，入权≤12/δ5；
  S34保两个原环方向合3与4，逆度≤12，每边权 bΔ=(1−12/δ5)/12，使用剩余容量。
- T44：S34三角与外部二环做A/B，保留旧四环。两个四环的身份歧义计入逆度16，每边权1/16。

设u=e_G(Q,V(M))、r=e_G(Q,R)，则u+r≤3Δ。新的实际源度与直接释放权下界是

    d44≥8(k−3)−2u；d6≥max(0,24−4r)；
    W_D≥3/[6(k−2)−u]。

每个外部二环的d44精确计数为 binom(f_a+f_b,2)−c ≥2(f_a+f_b)−4，正向不重计。
Δ≥6时前两个通道已给行权≥(Δ+2)/8≥1。
Δ=5,k=7时，三通道同算并利用实际D分母，得到统一最小值

    W≥57/56>1。

该最小值来自一个有理函数的单调性，无需缺边图分类或规模枚举。
目标负载逐点合计≤1、每源出权≥1，直接对任意混合X求和给Hall，不能改述成三次互不相容的单族匹配。

附加范围：Δ=4、k≥7可覆盖完整三族。Δ=4、k=6时，额外预约T33，
可共同覆盖全部S3/S5及原四环至少有一条F对角线的S34；四环两条对角线均为G边的S34仍未闭。
T33收缩关系源度4−2q_R、逆度≤6。该附加结果不代替主定理，也没有处理所有低Δ边界。

### 2.3 任意多个既有长偶环：统一谱负载，而非猜哪个环是新造的

源有一个2j+1奇环、长偶环族E、m个二环。令

    Φ(E)=Σ_{C∈E} |C|/[2(|C|−1)]。

同时纳入所有满足 m−Δ≥Φ(E)+(j+1)/(2j+1) 的源，
仅释放奇环一点并借二环升环，保留E。对目标的所有可能“新环”身份一次相加：
若目标有t个二环、a_r个2r长偶环，总入权≤

    [Σ_{r≥2} a_r·r/(2r−1)] / (t+1−Δ) ≤1。

源资格恰化为目标同一个不等式；因此这是所有合格源谱并集的Hall，包括同长环的乘数。
例如同一个4+6目标可来自3+6或5+4源，两者总负载为19/[15(t+1−Δ)]，没有分别预约同一目标。
此一般谱方案和2.2是各自完整的容量证书，不能把两张匹配表再无条件拼接。

任一有限Hall证书可用固定标签/顺序的增广路算法确定匹配，反向重建同表唯一恢复原源。
这是全局恢复，不是已经构造出一步局部解码器，也未声称关于n的多项式算法。

## 3. 严格障碍、独立基准与首个未闭合义务

- 第三轮S5旧A零度缺口已由本轮B在上述源域中补上；不能再把旧A失败当作本轮A/B失败。
  第三轮均匀共同基点预算的无界反例依然有效；本轮使用的是实际目标状态分配，不复活旧预算。
- 保留偶骨架只用一个目标谱时，在G为空有精确源/目标比 Φ(a)/(t+1)。
  例如n=9的S34只用T44，比例4/3>1，单靠“标记哪个四环是新环”不能增加实际容量。
- **更强的终点障碍：**G为空时，把全部“恰一个奇环、其余任意偶环”源全部分给“单点加全偶环”目标不可能。
  其精确比R_k满足 R_0=0、R_k=[4k²R_(k−1)+2k]/(4k²−1)；R_3=206/175>1，
  以后严格递增且无界。因此每个奇数n≥7均容量不足。这不是原不等式反例。
  由于G为空不能有长于单点的合法残路，必须允许含两个奇环等正构型；七点时单点+双三角恰提供额外280个目标。
- **旧K4—桥—三角形仍未通过。**F=K4(0123)+triangle456+bridge34，k=3、Δ=4不在密度范围。
  D的九个偶覆盖给A_D=(D∪{(456)},空路径)：六个S34、三个S3。
  三个S3升四环仍零度；六个S34的T44通道无外部二环、T6通道跨桥失败。
  S34直接释放及T33收缩可以有输出，但不等于九个A_D与非空残路B=({(123),(46)},[0,5])的共同容量已经解决。

当前最先未闭合的三族边界是 Δ=4,k=6、四环无F对角线的S34，以及Δ≤3的三族原边界。
更一般的无界义务是把不满足2.3谱条件的源纳入同一正目标预算，尤其不能继续排除两个奇环的正目标。
其它长环组合、多个奇环负源、非空残余路径，以及它们对已使用目标的竞争均未完成。
原命题 per(I+Adj(G))≥H(G) 保持“未完”，完成第四轮不是停止研究。

## 4. Lean 与本轮证据的准确范围

- 本轮三份结构稿均未形式化，未运行Lean/Lake编译或CI，不能标记“Lean已验证”。
- Narayanan01.Conjecture仍是精确全域目标的Prop定义，不是已证定理；没有加入Δ、k或源族限制。
- Narayanan01.lean保持 SHA256 `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`；
  实编译范围仍仅首轮计数/矩阵/权重对应及n=1，Lean4.36.0、Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。
- #20仍为证据缺口：只有历史本地编译记录，没有本轮Narayanan CI成功记录。未以CI改造代替数学推进，未关闭或评论issue。
- 本轮采用作者与审阅者分离的内部核查，精确稿件哈希、独立固定模板检查和实际日志见round4。
  这些不等于外部同行评审、原创性认证或形式化证明。
- 前三轮manifest均绑定各自历史提交；不能用其中旧HANDOFF/STATUS哈希验证本轮文件。
  本轮新清单绑定当前交接、三份新稿和证据；此前证明稿和Lean源不变。

## 5. 新 issue 核对与执行边界

精确查询 `issues?state=all&sort=updated&direction=desc&per_page=30` 返回20条issue/PR，未出现比第三轮检查更新的条目。
#20仍是最新相关项，评论列表仍为空。查询、基线SHA和保护状态存入round4/initial_state.json。
没有发issue/comment、关闭issue、联系作者、重连邮箱或恢复CRIM。
前三轮原文核对、平方权重区分及检索记录继续沿用，本轮未重做文献/GitHub广搜，未主张未找到解答等于无人解。

本轮有限代码仅核固定局部模板的方向、去重、逆槽和解析式；未扩大图阶枚举表。
无界主张由结构计数、同一目标负载和形式生成函数证明承担。

## 6. 下一窗可直接执行的一步

> 先读本分支远端最新HANDOFF及新issue，核验实际头后接续，不重复前四轮。
> 原全图目标未完。已闭合Δ≥5,k≥Δ+2的S3∪S5∪S34共同Hall，以及源条件满足Φ阈值的任意偶环骨架并集。
> 全偶单点目标作为最终目标空间已被无界总容量反例排除；继续时必须把含两个奇环的正目标纳入。
> 下一项无界结构尝试：联合研究3+6与5+4源（其余二环、空残路）向同一个T35目标的收缩，
> 两种来源分别对应向5环/3环插回根的逆槽；把它们与T46、T8及现有目标占用一起计算，不分族各证Hall。
> 同时保留Δ4,k6、四环无F对角线的S34，以及Δ≤3原边界为未闭；旧七点桥例仍未通过。
> 只写narayanan-01-20261201，不改main、CRIM、Draft PR#5；仅实编译Lean才标已验证。交接后继续研究。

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

