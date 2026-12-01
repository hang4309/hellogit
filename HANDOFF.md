# Narayanan 0/1 模块最新交接 — 第五轮，2026-12-02（UTC+8）

**固定最高目标仍为任意 n≥1、任意简单无向图 G 的 per(I+Adj(G))≥H(G)，目前未完。**
H 计数有向 Hamilton 顶点全排列，反向分别计数；n=1 时为1；永久式允许固定点和二环。
本轮把恰两个奇环的正目标纳入统一容量，证明新的无界源并集 Hall，并完成空图单奇源压力的全规模容量分析。
这些不是原猜想的完整证明；源域条件不加入原数学目标或 Lean 陈述。下方 main 历史快照不构成恢复 CRIM 的指令。

## 1. 固定版本与入口

- 同一研究分支 `narayanan-01-20261201`；先读远端最新 HANDOFF，实际头仍为第四轮已回读基线 `f0b4e7074e90e1d1d0e66e43ea56c4e147850555`，本地同头、工作区干净。没有漏接更新或重跑前四轮证明。
- 保护基线：main=`f82d7321cad795548e12c22adcfe503092250e91`；PR #5 Open、Draft、未合并，头 `e9800af1bcff47dffb8afcf181f580f859370f96`。不改 main、CRIM 或 PR #5，不评论或关闭 issue。
- [精确当前状态](research/NARAYANAN_01_STATUS.md)。
- [保方向拆奇环、缺弦预算与无界行权](research/NARAYANAN_01_ODD_SPLIT.md)。
- [双奇目标统一逆槽与联合 Hall](research/NARAYANAN_01_TWO_ODD_JOINT_HALL.md)。
- [空图全规模容量、全局恢复及正目标层数障碍](research/NARAYANAN_01_TWO_ODD_TOTAL_CAPACITY.md)。
- [本轮复核、执行与证据入口](audit/narayanan01/round5/README.md)。

## 2. 本轮已闭合的数学义务

辅助环全部在 F=补图G 中；有向环仅模旋转，反向不同，二环计一次。
本节源为奇数阶满覆盖、空残路径、恰一个奇环 Q，长 L≥3，另有长偶环族 E 与 m 个二环 M。
目标为单点残路径，另有全偶覆盖 T0，或恰两个奇环加其它偶环 T2；均为原符号恒等式中的真实正对象。
分数权只用于辅助 Hall 关系；原图和原永久式始终为对称0/1。

### 2.1 两奇环的身份歧义：所有来源放进同一个逆槽预算

释放 Q 上一点 v，沿 Q 的原方向把 Q−v 切成两段，点数 a、b 都为奇数且至少三；仅当两条闭合弦实际在 F 中时输出两个有向奇环。
固定源的输出根确定 v，包含原路径首点的那一段确定 a，因此正向不重计，包括 a=b。
逆向对两个实际奇环选次序、各切一条有向边，再把两条路径接在 v 后，唯一恢复候选原 Q、方向和其它原环；至多2ab槽。

同一实际目标还可来自：

- 收缩一个已有偶环，保留原奇环：向两个目标奇环之一插回根，共 a+b 个逆槽。
- 两个原二环改成三角、保留原奇环：每个可作为新环的目标三角有3个原配对槽，三角方向已在目标中，不能再乘二。

所以共同分母是

    D*(a,b)=2ab+a+b+3·1_(a=3)+3·1_(b=3)。

上述三通道每条实际关系边均取权1/D*，一个目标的所有源类型、方向及两环身份合计入权≤1。
每个逆槽有完整恢复，目标本身没有额外槽标签；最终单射由同一 Hall 关系上的确定增广路表给出，反向重算同表恢复原源。
没有把“各个逆槽能恢复”误写成“无槽的局部输出已有唯一原像”。

### 2.2 共同源域：纳入旧谱失败的源，并保留旧目标容量

记

    A_s=Φ(E)+(L+1)/(2L)，Φ(E)=Σ_R |R|/[2(|R|−1)]；
    r_s=e_G(Q,V(M))，u_s=e_G(V(M))；
    h(R)=R 上前驱与后继在F相邻的顶点数。

定义四通道源行权下界

    K=max(0,m−r_s/L)/A_s；
    S=所有合法保方向拆环输出的 Σ1/D*(a,b)；
    C=Σ_(R∈E) h(R)/D*(L,|R|−1)；
    P=max(0,4m(m−1)−4u_s)/D*(L,3)。

**对全部满足 K+S+C+P≥1 的源之并集 U，一次性证明任意混合 X⊆U 的 Hall。**
旧升环通道重新赋权1/(4L A_s)。同一全偶目标的所有可能新环身份都具有 A_s=Φ(该目标的长偶环族)，逆槽逐环相加总负载≤1。
S/C/P 使用上节同一 D*。每源出权≥1、每实际目标合计入权≤1，直接对混合X求和，未分族各自占用同一目标。
若旧谱条件 m−Δ≥A_s 成立，则 r_s≤LΔ 给 K≥1；所以旧谱合格源完整保留。

与第四轮主证书的合并也已闭合：在 Δ≥5、k≥Δ+2、n=2k+1 时，令 S0=S3∪S5∪S34。
保留旧主证书给 S0，新证书只给 U\S0。新升环输出若为 T4/T6/T44，原源必分别属于 S3/S5/S34，已经移除；
其余新目标要么为其它全偶谱，要么为旧主证书未使用的 T2。
因此 **S0∪U** 有共同 Hall，保留了第四轮主三族、旧谱域和本轮新源。
没有顺带合并 Δ=4,k=6 已预约 T33 的补充证书；该补充证书仍需另核实际余量。

### 2.3 三类真正无界的新源保证

1. 若 δ≥Δ(G[V(Q)])，则

       L≥17(2⌈δ/2⌉+3) ⇒ S>1。

   缺弦按其在奇环上的唯一偶数有向距离分类，总预算≤Lδ/2；成对分段的加权损失从两端向中心递减。
   把预算放到最重的外侧分段给出中心调和和下界，包含等长双奇环的半容量情况，不枚举缺边模式。
   若 F[V(Q)] 完全，所有奇数 L≥23 已有 S>1。E 任意，允许 m=0；因此明确覆盖旧谱条件失败的源。
2. 固定 L，若 E 中至少2L+2个偶环的每个顶点都能沿原方向收缩，即 h(R)=|R|，则 C≥1。
   不要求跨环边或全部弦，只要求相应前驱—后继边。偶环长度及个数无界，m可以为零。
3. 若 F=C_L⊔K_(2m)，L≥7为奇数，Q取无弦C_L，M取团内任意完美匹配，且

       4m(m−1)≥7L+6，

   则 P≥1。拆环、收缩和旧升环均零度，但两二环造三角恰有4m(m−1)个输出。
   原Q方向保留，三角由已有二环产生，不假设原奇环有弦。该族 Δ(G)=L+2m−3，旧谱条件必失败。

这些均是同一逆槽证书的源域推论，不是分族匹配后再拼接。

### 2.4 必过空图压力：单奇源足够；扩大源域后必须继续增加奇环层

G为空、F完全，令 S1 为全部恰一个奇环的负满覆盖，T0/T2为完整的零/双奇单点目标全集。
形式生成函数 E=(1−z²)^(-1/2)、O=atanh(z)−z 给

    S1: EO；T0: zE；T2: zEO²/2。

令 a_k=[z^(2k)]E、r_k=[z^(2k+1)]EO/a_k、t_k=[z^(2k)]EO²/(2a_k)、D_k=1+t_k−r_k。
由 (1−z²)(EO^j/j!)'=zEO^j/j!+z²EO^(j−1)/(j−1)! 得精确递推。
D_3=1/1575>0，且对全部 k≥4，D_k−D_(k−1) 是正系数乘以 r_(k−1)−h_k；
h_k≤26/25<r_3=206/175≤r_(k−1)。故所有奇数 n≥7 都有 |T0|+|T2|>|S1|。
七点差恰为1；这是解析递推的起点，不是有限阶外推。

配套稿还给出以最小剩余顶点所在环为分块的精确秩/逆秩，实现该完全图全集的确定全局单射和恢复。
它不保方向、不证明当前局部关系覆盖所有S1，也不能移植到任意缺弦图；此处解决的是完整压力全集的容量和全局恢复。

若源扩大为全部奇数个奇环的负覆盖 S_odd，则

    zE cosh O−E sinh O=sinh z。

全部正对象只比全部负对象多1。若仅保留至多2r个奇环的正目标，精确差为1减去所省略的正对象数；
所以该截断在每个奇数 n≥6r+7 都不足。
特别零/双奇目标对全部负源在每个奇数 n≥13 失效，四奇正目标成为必要新容量；任意固定有限奇环层数都不是全域终点。
这与“零/双奇对全部单奇源总数足够”是两个不同源域，不得混写。

## 3. 严格障碍、首个未闭合条件与独立基准

- 当前统一证书是充分条件，**没有证明所有单奇源满足 K+S+C+P≥1**。
  即使 F 完全，源为三角加一个2r偶环、m=0、r≥3时，当前行权仅2r/(14r−1)<1。
  这是任意长偶环的无界缺口；不证明其它权重或更多输出不可能。
- 固定 n=9+2m，只固定二环个数、不固定实际匹配时，完全F中 S9/S36/S54 只用同一T35谱的源/目标比合计13/4；
  再加S5和m+2个二环的来源，比例再加3/[4(m+1)(m+2)]。
  这排除T35单池终点，不能逐源类型各证Hall后复用它。
- F为无弦奇环C_L（L≥7），没有其它环时，本轮四通道全零，且整个T2空间为空。
  全偶目标仍存在：释放一点后把余下路径交替配成二环。必须增加真正改写为多个偶成分的关系，再核其共同T0负载。
  更一般，F为一个无弦奇环与若干无弦偶环/边的不交并时，也没有两个顶点不交奇环，不能靠虚构双奇目标补容量。
- **第二轮 K4+桥+三角形仍未通过。**它含非空残路竞争者，既不在本轮全部源域内，也不满足第四轮主证书的参数。
  某些偶环收缩有输出，不等于原十个混合输入已共同分配。没有将旧碰撞标为解决。
- 多奇环负源、非空残路径、低Δ三族边界及其对已用目标的竞争仍未完成。最高目标保持“未完”。

## 4. Lean 与证据的准确范围

- 本轮三份结构稿没有形式化，没有运行 Lean/Lake 编译或 CI；不得标为“Lean已验证”。
- `Narayanan01.Conjecture` 仍是任意 n≥1、任意简单无向图的精确 Prop 定义，不是已证定理，未加入源域或度数限制。
- `Narayanan01.lean` SHA256 仍为 `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`。
  实编译范围仍仅首轮计数/矩阵/权重对应及n=1；Lean4.36.0，Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。
- #20继续按证据缺口记录：无本轮 Narayanan CI 成功记录，没有以配置工作替代数学推进。
- 新稿按作者、独立审阅者、发布核验者分工，并冻结输入哈希；实际检查、原始输出、命令及公开清单见round5证据。
  这些是内部角色分离核查，不是外部同行评审、原创性认证或形式化证明。
- 检查只核新的固定局部恢复关系、精确代数与秩/逆秩实现；没有扩大图阶枚举表，也没有重跑前四轮证明。
  无界结论由正文的结构计数、共同负载、预算不等式及生成函数递推承担。

## 5. 新 issue 与执行边界

先查 `issues?state=all&sort=updated&direction=desc&per_page=30`，返回20条issue/PR，没有比第四轮检查更新的条目。
#20仍为最新相关项，评论列表为空；查询与保护基线记录在round5/initial_state.json。
本轮未评论、关闭issue或联系任何人，未改变 main、CRIM、Draft PR #5、Lean源、Lake或CI。
前四轮原文核对、平方权重区分、精确检索记录继续沿用；未重复广搜，也未主张未找到解答等于无人解。
历史manifest只绑定各自历史版本；本轮清单绑定新交接、状态、三份新稿与证据。

## 6. 下一轮可直接执行的一步

> 先读研究分支远端最新HANDOFF及相关新issue，以实际头续接，不重复前五轮。
> 第一项无界配额问题：Q为三角、R为2r长偶环、m=0、r≥3；当前行权2r/(14r−1)不到1，即使F完全。
> 从同一 T_(3,2r−1) 的全部逆槽开始，把“收缩R保留三角”的来源，与“拆2r+3奇环”、
> “收缩四环保留2r−1奇环”及双二环来源共同重分配；同时允许保方向合并Q与R产生全偶输出。
> 必须一起核算这些全偶输出在旧主证书和本轮I通道中的真实占用，或用交替路给出统一恢复，不能重新分别匹配。
> 另一独立缺弦义务是无弦奇环及偶骨架：T2根本不存在时，研究释放一点后交替配成二环的恢复与共同T0预算。
> 全部单奇源的空图总容量已闭合，但局部关系全域Hall未闭；扩大到多奇负源时必须允许不受固定上限的偶数奇环正层。
> 旧桥例、非空残路和低Δ边界保持独立未解。只写同一研究分支，不动main、CRIM或PR#5，不评论或关闭issue。
> 原数学目标仍未完；本轮交接不等于结案，交接后由用户决定下一轮续接。

---

## 以下逐字节保留 main 基线的历史总交接

来源 `main@f82d7321cad795548e12c22adcfe503092250e91/HANDOFF.md`。
历史字节数16619；SHA256 `1791c4e6d0f0ef09ceffb5e297e3a596acf4c97ae1da5e2e76565fcfc43641b4`。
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

