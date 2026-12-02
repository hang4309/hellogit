# Narayanan 0/1 模块最新交接 — 第六轮，2026-12-02（UTC+8）

**固定最高目标仍为任意 n≥1、任意简单无向图 G 的 per(I+Adj(G))≥H(G)，目前未完。**
H 计数有向 Hamilton 顶点全排列，反向分别计数；n=1 时为1；永久式允许固定点和二环。
本轮给三角＋长偶环建立与旧源共用真实列容量的无界 Hall 证书，并证明补图0/1度顶点的精确降阶。
这些是原问题的部分结构结果，源域和度数条件不加入原数学目标或 Lean 陈述。下方 main 历史快照不构成恢复 CRIM 的指令。

## 1. 固定版本与入口

- 同一研究分支 `narayanan-01-20261201`；先读远端最新 HANDOFF，实际头仍为第五轮已回读基线 `be77b0319971dd60082dd3390b81e31191ef9334`，本地同头、工作区干净。没有漏接更新或重跑前五轮证明。
- 保护基线：main=`f82d7321cad795548e12c22adcfe503092250e91`；PR #5 Open、Draft、未合并，头 `e9800af1bcff47dffb8afcf181f580f859370f96`。不改 main、CRIM 或 PR #5，不评论或关闭 issue。
- [精确当前状态](research/NARAYANAN_01_STATUS.md)。
- [主结果：三角＋长偶环的实际剩余容量联合 Hall](research/NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md)。
- [保方向合环、匹配恢复负担及无弦奇分量兼容性](research/NARAYANAN_01_MERGE_AND_MATCHING.md)。
- [独立结果：全邻接与仅缺一个邻点的精确递推](research/NARAYANAN_01_NEAR_UNIVERSAL_REDUCTION.md)。
- [本轮独立复核、实际执行及文件哈希](audit/narayanan01/round6/README.md)。
- 旧输入保持原稿：第五轮 [共同四通道](research/NARAYANAN_01_TWO_ODD_JOINT_HALL.md)、[奇环拆分](research/NARAYANAN_01_ODD_SPLIT.md)、[全规模总容量与层数障碍](research/NARAYANAN_01_TWO_ODD_TOTAL_CAPACITY.md)，以及第四轮 [MAIN](research/NARAYANAN_01_MIXED_34_HALL.md)。本轮只在其原适用范围内调用。

## 2. 本轮已闭合的数学义务

辅助环均在 F=补图G 中；有向环仅模旋转，反向不同，二环计一次。分数权只用于辅助 Hall 关系，原问题始终是对称0/1。
先记旧源域 O=U5；第四轮 MAIN 的原条件 Δ≥5、k≥Δ+2 成立时，也可用第五轮已合并的 O=S0∪U5。
S0=S3∪S5∪S34 用 MAIN，U5\S0 用第五轮权重，不能同源重复计数；不顺带合并另占 T33 的 Δ=4,k=6 补充证书。

### 2.1 一个共同预算：先规范旧行，再分实际列余量

对旧证书 w0 的每个旧源 s，取实际整行 q_s=Σ_t w0(s,t)≥1，改为 w0(s,t)/q_s。
旧行恰为1，每条旧边只减不增。对每个**实际**目标定义

    λ(t)=Σ_(s∈O) w0(s,t)/q_s，ρ(t)=1−λ(t)≥0。

新源 A_e 为 n=e+3、e=2r≥6 时的全部“一个有向三角Q＋一个有向e偶环R、零二环、空残路径”对象。
它们旧行 h(R)/(7e−1)<1，且不属于 S0，因此此前确实未覆盖。

| 新操作 | 实际正目标：单点根之外 | 新源的实际逆度 |
|---|---|---|
| D：释放三角一点，对边改成二环 | 一个e环＋一个二环 | 恰2，原三角两个方向 |
| C：收缩R，原三角不动 | 一个三角＋一个e−1奇环 | a(t)，在长奇环中合法插根的边数，≤e−1 |
| M：释放原两环之一的顶点，沿原方向串接两段 | 一个e+2偶环 | b(t)，合法连续二点/三点逆块槽，≤2(e+2) |

三种目标谱互不相交。各新边分别赋权 ρ/2、ρ/a(t)、ρ/b(t)；不存在边时不使用分母。
同一目标上的新族总入权≤ρ，旧负载＋新负载≤1，目标没有复制、标记或重新预约。
T_(3,e−1) 的旧拆e+3奇环、旧四环收缩、旧双二环造三角来源，只要合法且属于O，均以自己的实际 w0/q_s 计入λ。
新源精确行权 Θ 是三个通道的上述和；**对任意图，O∪{s∈A_e:Θ(s)≥1} 有一次共同 Hall**，包括任意混合源子集。
固定顶点序、来源序和增广路选择可确定一张匹配表，反向重算同表恢复唯一源；不把“给定逆槽可恢复”冒称无槽局部单射。

### 2.2 真正无界、无需逐源筛选的联合源域

若 Δ(G)≤Δ，Δ≥0为整数，则

    e≥max(6,5Δ+2)  ⇒  O∪A_e 满足共同 Hall。

D 目标的旧I原像只能是(e−1)奇环＋两个二环，其旧整行至少4(e−1−2Δ)/e；
M 目标的旧I原像只能是(e+1)奇环＋一个二环，其旧整行至少2(e+1−2Δ)/(e+2)。
其它旧通道或 MAIN 不占这两种实际谱。每条缺失Q–R边破坏至多四个合环候选，所以新M出度≥6(e−2Δ)。
由归一化剩余容量及完整逆槽得到

    W_D≥3(3e−4−8Δ)/[8(e−1−2Δ)]；
    W_M≥3(e−2Δ)(e−4Δ)/[2(e+2)(e+1−2Δ)]。

令e=5Δ+2+x，x≥0。W_D+W_M−1的共同正分母对应分子为

    13x³+(89Δ+65)x²+(171Δ²+278Δ+94)x
      +63Δ³+213Δ²+150Δ+24 > 0。

所以 D+M 已使每个新行严格超过1，C 的非均匀分配保留并可进一步扩大域。
**G为空时涵盖全部r≥3**；不是扩大有限图阶表，也不是只给新族一份独立匹配。

另一个不要求度数界的保证：若F不含长度e−1的奇环，D目标没有旧I原像，ρ_D=1，新D行恰为3/2。
这包括 F=C3⊔H、H为e顶点二部图且含所需Hamilton偶环的无限族，允许H为无弦C_e，无需跨环边。

当 e−1≥17(2⌈Δ/2⌉+3) 时，第五轮拆环定理保证其余三个完整竞争族全部在U5：
单e+3奇环、e−1奇环＋四环、e−1奇环＋两个二环。
此界也蕴含本轮条件，故四个完整源族连同O一起联合覆盖。完整F可用旧较强界，所有偶e≥24成立。
较小e只保留原来已经合格的旧源，不能说三种旧低行来源也自动覆盖。

### 2.3 合环和匹配恢复的严格信息负担

一般原奇长度a≥3、所选原长偶长度b≥4，合并后c=a+b−1。
根原在奇环或偶环的两个操作各保持原路径方向，正向不重复；缺跨边数z时出度≥max(0,2ab−4z)。
固定a,b、指定目标c环时，连续a−1块或a块各至多c槽，每槽唯一恢复原环及方向。
**若全部原奇长度一起加入，逆槽应累加为c(c−4)，不能每族重复使用2c。**
完整F中全部一奇一长偶源对根＋单c环目标的精确数目比是

    c/(c+1) · Σ_(j=3)^(c−2) 1/j。

c=10时为31/28，此后随偶c严格增加且无界；因此所有偶c≥10都排除“全部原长度只塞进单一全偶谱”的终点。

释放(2j+1)奇环一点、按原路径连续两点改成j个二环总是合法，但目标有t个二环时逆槽为至多2^j t!/(t−j)!，完整F取等。
源/目标比为2^j t!/[(2j+1)(t−j)!]；t=j≥2从8/5开始递增。
这严格排除用一个根自动编码任意长奇环循环次序的路线，不影响本轮j=t=1的三角逆度2。

### 2.4 无弦奇分量压力与不受固定层数限制的兼容性

固定F的一个连通分量Q0恰为无弦奇环。满覆盖、空残路径负源在Q0上只能使用整个环的两个方向。
第一轮已有“两个固定根编码方向、余下路径交替配对”的恢复机制；本轮新增的是它与当前实际预算的兼容性证明，不重宣称旧图类结果。
旧U5的输出根均在Q0外；若|Q0|≥5，本轮A_e为空；若|Q0|=3，A_e的直接释放根在Q0且外部恰为单个长偶环，全部已纳入本轮证书。
从组件映射源域移除已覆盖O及A_e后，剩余像的外部循环数据不同，不争其D输出；C根在外部，M无跨分量边而为空。
MAIN在此不能满足其密度条件。因此可以把该图上其余全部空残路径负源再加入同一证书。
外部可保留任意偶数个奇环，实际正输出可含0、2、4、6、……个奇环。
这通过F=C_L的零双奇目标压力，并在这个可识别组件域中使用无界奇环层；不处理一般重叠奇环或非空残路径。

### 2.5 独立降阶：补图0/1度顶点与最小反例的2-core

定义D=C−H，内部空图C=H=1、D=0。若v在G中只不连一个其它点x，B=G−v、W=V(B)，
c(S)为B[S]中两端均非x的有向Hamilton路径数，c(∅)=1；x可以在路径内部，c({x})=0。
精确恒等式成立：

    D(G)=Σ_(S⊆W) c(S)D(B[W\S])+H(B[W\{x}])。

永久式切开含v的唯一置换环；Hamilton顺序切为(P,v,Q)，仅当P从x开始时交换两段。
逆向仅当第二段从x开始且长度≥2时交换；唯一未覆盖的目标对是第二段恰[x]，第一段任意计H(B−x)。
空段、单点、二环及方向均在稿中逐一核验，x不是从所有c(S)支持中删除。
若v全邻接，则精确公式为 D(G)=Σ_S H(B[S])D(B[W\S])，没有修正项。

故任意**最小诱导反例**必须满足 δ(补图G)≥2。
更强地，令P(G)表示G的每个诱导子图都满足原不等式，K为补图不断剥离0/1度顶点后留下的2-core顶点集，则P(G)当且仅当P(G[K])。
这里需要每个诱导子图的归纳性质，不能只用单个D(B)≥0替代。
试图推广到两个非邻点的同类非负修正失败：对P5=x−a−v−b−y，修正项为−2；C=8、H=2、D=6，卷积部分为8。
这只否定该非负修正捷径，不是否定原不等式；补图最小度2的核仍未解决。

## 3. 失败路线、独立压力与首个未闭合条件

- **原猜想仍未完。**一般图中Θ<1且不满足本轮充分条件的三角源、其它奇环长度、多个奇环负源、非空残路径仍未统一覆盖。
- **T35单谱超载不撤销。**此前完整F的S9、S36、S54对同一T35比为5/3、5/6、3/4，总和13/4；本轮以真实D/C/M谱及实际余量绕开单池限制，没有宣称小参数全部四族均已进入旧O。
- **下一个明确无界缺口：五环＋一个e长偶环，e≥6，零二环。**完整F时旧行仍为e/(11e−6)<1，且不属于本轮三角族。
  只释放五环点、交替改成两个二环的目标数不足，精确源/目标比8/5；新合环会与本轮三角族的单长偶环输出争列，不能再当空池。
- **正奇环层数不能固定。**第五轮已证完整F的全部负源在n≥13时不能只用0/2奇正层，任意固定2r层上限在所有奇n≥6r+7失败。
  本轮组件兼容性确实可保留无界偶数奇环，但没有解决一般F的全层共同取消。
- **K4＋桥＋三角形仍未通过。**三角不是独立分量，原竞争者有非空残路径；本轮组件恢复、三角长偶族和降阶式都不宣称已经处理该混合碰撞。
- 全长度单全偶谱的调和超载、长奇环匹配的阶乘恢复负担、两个非邻点的负修正项均是严格失败路线；不是有限测试推测，也不是原目标反例。

## 4. Lean 与证据的准确范围

- 三份新结构稿没有形式化，本轮没有运行Lean/Lake编译或CI；不得标为“Lean已验证”。
- `Narayanan01.Conjecture`仍为任意n≥1、任意简单无向图的精确Prop定义，不是已证定理，未加入密度或源域限制。
- `Narayanan01.lean` SHA256仍为 `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`。
  实编译范围仍仅首轮计数/矩阵/权重对应及n=1；Lean4.36.0，Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。
- #20继续按证据缺口记录；没有Narayanan新CI成功记录，也没有用配置工作替代数学推进。
- 新稿按作者、fresh-context审阅者、发布核验者分工，先核冻结哈希再读；复核代码、实际输出和公开复现命令均在round6证据目录。
  这些是同模型内部角色分离检查，不是外部同行评审、原创性认证或Lean证明。
- 计算只作固定局部操作的恢复/负载核对、精确多项式与递推边界诊断；没有扩大图阶枚举表，也没有重跑前五轮证明。
  无界结论依靠正文的共同列预算、逆槽恢复、正系数多项式、精确双射及诱导归纳。

## 5. 新issue与执行边界

先查 `issues?state=all&sort=updated&direction=desc&per_page=30`，返回20条issue/PR，没有比第五轮检查更新的相关条目。
#20仍为最新相关项，评论列表为空；精确查询URL与保护基线见round6/initial_state.json。
本轮未评论、关闭issue或联系任何人；只写同一研究分支的HANDOFF、Narayanan状态、三份新稿及round6证据。
main、CRIM、Draft PR #5、Lean源、Lake、CI和前五轮证明/证据均保持不动。
首轮原文核对、平方权重区分和精确检索记录沿用；没有重复广搜，也不以未发现解答断言无人解。
历史manifest绑定各自历史版本；本轮manifest绑定本次交接与发布文件。提交后由调用者回读远端SHA和文件，不能在本文件自引尚不存在的提交哈希。

## 6. 下一轮可直接执行的一步

> 先读研究分支远端最新HANDOFF及相关新issue，以实际头续接，不重复前六轮。
> 从五环Q5＋单个e长偶环、e≥6、零二环、空残路开始，保留本轮所有已覆盖O∪A_(e+2)。
> 第一步把本轮新增三角源的实际整行也归一到1，逐列计算余量；五环交替配对的精确逆度为8而不是2，单池源/目标比8/5。
> 五环＋e环合并的目标是单(e+4)偶环；它与同阶三角＋(e+2)环的M目标相同，必须把两种原奇长度、旧I来源和实际行盈余一起计入。
> 要证明任意混合子集Hall或带恢复的交替路；不能只按奇长度逐族预约2c槽。全部原长度只用单一全偶谱已被无界调和超载排除。
> 同时保留任意图的Θ<1三角缺口、非空残路径与旧桥例；完整源域必须允许无界正奇层，独立奇分量只是已闭合的结构压力域。
> 降阶另把最小诱导反例限制到补图最小度≥2；两个非邻点的修正项可负，不能直接延续正递推，亦不把这条支线替代主容量义务。
> 只写同一研究分支，不动main、CRIM或PR#5，不评论/关闭issue；原数学目标未完，交接后继续研究，不将本轮完成等同于原题结案。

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

