# Narayanan 0/1 模块最新交接 — 第七轮，2026-12-02（UTC+8）

**最高目标仍为任意 n≥1、任意简单无向图 G 的 per(I+Adj(G))≥H(G)，目前未完。**
H仍计有向Hamilton顶点全排列，反向分别计数，不要求末首相邻，n=1时为1；永久式允许固定点与二环。
本轮把五环＋长偶环加入已有真实列预算，并在更强无界范围同时补入三角＋长偶环＋一个二环的竞争者。
独立短支线证明了两个非邻点邻集可比时的精确非负修正及可逆残余消去。均非原猜想结案，均无新Lean验证。
下方main历史快照不构成恢复CRIM或改变当前任务的指令。

## 1. 固定版本与入口

- 分支仍为 `narayanan-01-20261201`。远端最新头与本地均为第六轮已回读基线 `5f9b536e552348c1f17a76c5ef75c8cc7a8edfaa`，最新HANDOFF逐字节一致，初始工作区干净；没有漏接更新或重跑前六轮。
- 保护基线：main=`f82d7321cad795548e12c22adcfe503092250e91`；Draft PR #5 open、draft、未合并，头=`e9800af1bcff47dffb8afcf181f580f859370f96`。
- [当前状态](research/NARAYANAN_01_STATUS.md)。
- [主共同容量稿：五环与同阶竞争者](research/NARAYANAN_01_PENTAGON_JOINT_RESIDUAL.md)。
- [新四环目标谱、全域低行排除及结构强化](research/NARAYANAN_01_PENTAGON_FOUR_CYCLE_CAPACITY.md)。
- [可比邻集的两个非邻点：精确余量与残余单射](research/NARAYANAN_01_NESTED_TWO_NONNEIGHBORS.md)。
- [本轮审阅、实际执行及公开复现入口](audit/narayanan01/round7/README.md)。
- 旧输入保持原字节：[第五轮四通道](research/NARAYANAN_01_TWO_ODD_JOINT_HALL.md)、[第六轮三角余量](research/NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md)、[合环/匹配恢复](research/NARAYANAN_01_MERGE_AND_MATCHING.md)、[一般非邻点修正](research/NARAYANAN_01_NEAR_UNIVERSAL_REDUCTION.md)。只在原适用范围内调用。

## 2. 本轮已闭合的数学义务

所有辅助环在F=补图G中；有向长环只模旋转、反向不同，二环计一次。源均满覆盖、空残路径，正目标残路径为单点。
分数权只用于辅助Hall关系，原问题仍是对称0/1。取偶e≥6、n=e+5：

- A_(e+2)：三角＋(e+2)偶环，零二环；第六轮已覆盖其中实际行Θ≥1的A*。
- P_e：五环＋e偶环，零二环；本轮主攻。
- B_e：三角＋e偶环＋一个二环；是本轮新四环池中的真实竞争者。

旧域O仍取U5，或第四轮MAIN原条件下已证明相容的S0∪U5。后者在S0用MAIN、U5\S0用第五轮表；不自动合并另占T33的Δ=4,k=6补充表。

### 2.1 两次实际整行归一化和一次列预算

先把旧实际q_s=Σ_t w0(s,t)≥1归一到1，定义ρ(t)=1−Σ_(s∈O)w0(s,t)/q_s。
第六轮三角表w_A以ρ分配；再把每个已纳入三角的实际整行Θ(a)≥1归一到1，定义

    σ(t)=1−Σ_(s∈O)w0(s,t)/q_s−Σ_(a∈A*)w_A(a,t)/Θ(a)≥0。

q和Θ都是实际整行，包含全部原通道；后述粗下界只用于证明余量，不替代归一化分母。

| 新来源及通道 | 根之外的真实目标谱 | 实际新逆度 |
|---|---|---|
| P的D：五环余路径连续配对 | e环＋两个二环 | 至多8；缺边时可更小 |
| P的V：五环删点、以实际弦闭四环 | 四环＋e环 | 合法四环插根边数，至多4 |
| P的M：保方向合并两原环 | 单(e+4)偶环 | 连续四点/五点逆块，共至多2(e+4) |
| P的C：收缩原偶环、保留五环 | 五环＋(e−1)奇环 | e=6时两侧五环身份相加，至多10；e≥8时至多e−1 |
| B的J：合并三角与e环、保留原二环 | (e+2)偶环＋一个二环 | 连续二点/三点逆块，共至多2(e+2) |

五种实际目标谱互不相交；每条新边取σ(t)/该通道实际合法逆度。
旧I、三角M对单(e+4)偶环的占用，以及旧I、三角D对(e+2)环＋二环的占用，均已计入σ。
P、B的新行分别记Ψ、Ξ，取P*={Ψ≥1}、B*={Ξ≥1}。**任意图上，O∪A*∪P*∪B*对任意混合源子集满足同一个Hall界。**
每列新增权≤σ、旧/三角行恰1、新合格行≥1，双重求和即证。各逆槽恢复原环、方向和未改循环；固定规范序的增广路表给全局单射及反向恢复，未冒称无槽局部单射。

### 2.2 五环全族的无界主结论，包括没有可收缩弦的五环

若Δ(G)≤Δ，则

    e≥8Δ+6 ⇒ O∪整个A_(e+2)∪整个P_e有共同Hall。

此范围内，令a=e+2，第六轮三角D行下界≥1、M行下界≥3/4，所以每个实际Θ≥7/4。
在单(e+4)偶环列，旧I原像只能是(e+3)奇环＋一个二环，旧归一后ρ≥(e+2−4Δ)/[2(e+3−2Δ)]。
再扣三角M归一后的入权，σ_M≥3ρ/7。五环合环出度≥10(e−2Δ)，逆度≤2(e+4)，故

    W_M≥15(e−2Δ)(e+2−4Δ)/[14(e+4)(e+3−2Δ)]。

五环D列没有三角占用，旧I只来自(e−1)奇环＋三个二环；旧实际q≥6(e−1−2Δ)/e，所以

    W_D≥(5/8)[1−e/(6(e−1−2Δ))]。

W_D+W_M−1乘正分母336(e+4)(e+3−2Δ)(e−1−2Δ)，置e=8Δ+6+x，得到

    199x³+(2470Δ+2941)x²+(8008Δ²+21464Δ+12030)x
      +2112Δ³+21648Δ²+29160Δ+10800>0。

这证明全参数范围，V、C保持在同一表中，只增加行权。G为空时覆盖全部偶e≥6；最小边界粗行15/14不是无界结论的依据。

### 2.3 新四环谱中的低行来源排除和更强结构条件

V列根＋C4＋C_e的旧I有两种原环身份：Q3＋R_e＋一个二环，或Q_(e−1)＋R4＋一个二环。
共同目标Φ=(7e−4)/[6(e−1)]。第一类的实际旧整行在任何图中至多

    6(e−1)/(7e−4)+e/(7e−1)
      =1−(17e−2)/[(7e−4)(7e−1)]<1。

所以它不在旧U5或S0；这是旧资格排除，不是说该负源已经消去。
第二类全部原I列份额≤3e/(7e−4)，按资格限制及实际q归一后只减不增。三角A*不占V谱，因此

    σ_V≥4(e−1)/(7e−4)，W_V≥h(Q)(e−1)/(7e−4)。

结合D并用正系数二次多项式，得到同一共同表的强化源域：

- h(Q)=5、e≥max(6,3Δ+3)；分子平移后为79x²+(246Δ+212)x+27Δ²+288Δ+93。
- h(Q)≥4、e≥max(6,5Δ+5)；分子为31x²+(178Δ+144)x+115Δ²+300Δ+65。

两项均加入全部满足该条件的P源、保留O和所有已合格A*。第一项本身不保证整个A族；若要整个A还需e≥5Δ或其它Θ资格证明。第二项自动满足该要求。

### 2.4 不把被排除的竞争者当成永久免费容量：B族也有无界联合域

对B_e新增上表J通道，保留唯一旧二环。该谱不与P四谱相交，但确实已被旧I和三角D使用。
其旧I原像为(e+1)奇环＋两个二环，旧q≥4(e+1−2Δ)/(e+2)，故ρ≥(3e+2−8Δ)/[4(e+1−2Δ)]。
三角实际Θ≥2时，扣除归一三角后σ≥ρ/2，B合环出度≥6(e−2Δ)，得到

    Ξ≥3(e−2Δ)(3e+2−8Δ)/[8(e+2)(e+1−2Δ)]。

在e≥24Δ+20范围，Θ≥2由三角D≥1及M>1保证；后一比较置a=12Δ+7+y给分子y²+(10Δ+8)y+6Δ+3。
B行减一的分子置e=24Δ+20+x为x²+(22Δ+22)x+28Δ+24>0。因此

    e≥24Δ+20 ⇒ O∪整个A_(e+2)∪整个P_e∪整个B_e有共同Hall。

P和B使用同一σ、互斥新谱，故无需为这个特定扩张先归P行；以后B若增加I或直接释放、进入P的V/D列，则必须重新计算P占用。

### 2.5 无弦独立奇分量和无界正奇层仍兼容

若固定独立分量Q0为无弦C5，P源必须以Q0为五环、外部为单个偶环。旧O根在外部，A为空，P的V/M零度，C根在外部。
D根在Q0且旧负载零，实际逆像只有Q0两方向，故D行5/2，全部P已纳入，无度数条件。
沿用旧“两个固定根编码方向”的组件注入时移除已覆盖P，余下像的外部环数据不同，不会撞新D。
Q0=C3时P为空，新增B的合环需要不存在的跨分量边而零度；|Q0|≥5时B无法满覆盖该分量。因此旧组件扩张可继续保留。
外部任意偶数个奇环仍原样留下，正输出可有0、2、4、6、……个奇环。这是新旧预算兼容性，未重宣称旧组件机制或已解图类；一般相交奇环及非空残路不在此论证内。

### 2.6 独立短支线：两个非邻点邻集可比时的精确非负修正

v恰不连x,y，B=G−v，W=V(G)\{v,x,y}。c_X(S)计首末均在W的路径，空路径计1，x/y可在内部。
非空T⊆W时g_z(T)计B[T∪{z}]以z结尾的Hamilton路径；仅辅助函数另定义g_z(∅)=0，H(∅)=H({z})=1不变。
令d(T)=g_x(T)−g_y(T)，h_xy(T)计B[T∪{x,y}]从x到y的Hamilton路径，h_xy(∅)=1_(xy为G边)。精确式为

    D(G)=Σ_(S⊆V(B))c_X(S)D(B[V(B)\S])
         +Σ_(T⊆W)d(T)d(W\T)
         +2Σ_(T⊆W)h_xy(T)H(B[W\T])。

旧保持/交换双射之外的坏输入，两外端只能分别x,y，数量是两类交叉乘积和；未用输出第二段为[x]/[y]时数量是两类同类乘积和，净差恰为候选卷积。
其余未用输出第二段两端为不同x,y，给最后一项；xy边只影响这个异常修正中T=∅的2·1_(xy边)H(B[W])，不会造成负项。这不声称整个D(G)对添加xy单调，第一行诱导缺额和也可能改变。
若N_G(x)∩W⊆N_G(y)∩W，以y替换终点x给逐支持单射，故全部d≤0；反向包含则全部d≥0，卷积逐项非负。

还给出保持普通子路径方向的残余单射。设小邻集属于x，坏输入普通段P',Q'均非空，a为P'首点：

| 输入 | 条件 | 输出 |
|---|---|---|
| ((x,P'),(Q',y)) | 总是 | ((Q',y,P'),[x]) |
| ((y,P'),(Q',x)) | a邻x | ((Q',x,P'),[y]) |
| ((y,P'),(Q',x)) | a不邻x | ((Q',y,P'),[x]) |

输出第二段[y]只来自第二行；第二段[x]时按内部y之后首点是否邻x区分第一/三行，第三行还需y之前末点邻x。
特殊内部顶点确定切口，各分支互斥，原P',Q'及方向唯一恢复；未用单点输出正好计卷积。它与旧双射像不交，不用xy边或额外标签。
W=∅和|W|=1时卷积为0，额外项正确计直接xy路径、xwy路径及其反向。P5的两邻集{a}、{b}不可比，旧−2不反驳此条件。

由条件对诱导子图保持，得到遗传删除P(G) iff P(G−v)；P指每个诱导子图都满足原不等式。
最小诱导反例除δ(F)≥2外，还要求每个F度二顶点的两个邻点在其余点上的邻集不可比（用G或F表达等价、包含方向相反）。不宣称新删除终点唯一。
叶四环a−x−v−y−a中，远离附着点a的v满足N_F(x)∩W=N_F(y)∩W={a}，删v后x,y成为叶。桥叶、孤点用旧规则，因此桥/C4块类可全部剥离且诱导遗传。
**该图类早被首轮补图二部及第二轮更强cactus定理覆盖，本轮只记为新递推的一致性应用。**新结果是精确修正、残余单射、遗传删除及最小反例限制。

## 3. 失败路线与未闭合义务

- 原最高目标仍未完；任意图上Θ<1的旧三角来源、Ψ<1的五环源、Ξ<1的B来源且不在旧组件扩张中者，仍未统一覆盖。少弦、跨环连接不足、非独立分量是主容量内部的缺口，不以新族掩盖。
- B的I要进入本轮V池{4,e}；B直接释放三角要进入本轮五环D的e环＋两个二环池，实际逆度至多4（选择恢复哪一二环、再选三角方向），不能仍用2。它的现有J池也已支付旧I和三角D。没有再次独占这些列。
- Q7＋R_e、e≥6、零二环仍是明确无界完整F来源，旧行7/30+e/(15e−8)<1，不属于本轮P/B或第六轮A。它是另一后续断点，不取代当前低余量P/B义务。
- 五环D单池8/5超载、T35旧13/4超载、全原奇长度单全偶谱调和超载均保留。完整F全负源从n≥13需四奇正层，任意固定正奇层上限最终失败；没有把当前单奇源域当成全部负源的全层取消。
- K4＋桥＋三角形的非空残路径混合碰撞仍未通过。新递推也不被冒称为那组辅助源的共同输出恢复。
- 短支线首个缺口是两个外部邻集不可比时，负卷积能否由额外E_xy或其它诱导缺额补偿；P5说明卷积确实可能为负。没有推广到三个非邻点。

## 4. Lean与证据的准确范围

- 本轮三稿没有形式化，未运行Lean、Lake或CI，不能标“Lean已验证”。`Narayanan01.Conjecture`仍是任意n≥1、任意简单无向图的精确Prop定义，不是已证定理，未加度数/源域限制。
- `Narayanan01.lean` SHA256仍为 `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`；实编译范围仍为首轮计数/矩阵/权重对应及n=1，Lean4.36.0、Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。
- #20继续保留Narayanan CI证据缺口；没有用配置工作替代数学推进。
- 作者与fresh-context审阅者、发布核验者分离；先核冻结哈希，再独立推导和运行固定局部诊断。代码、实际stdout和公开命令在round7证据目录。均为同模型内部检查，非外部同行评审、原创性认证或形式化证明。
- 无界结论靠共同列预算、可逆计数、正系数多项式及遗传归纳。计算只针对新操作恢复和精确代数，不扩图阶表，不重跑旧轮。
- 作者符号自检曾因把SymPy展开式与未展开式作结构相等比较而断言失败；改为展开两式之差后恒等式通过，数学公式没有变动。它不是独立审阅或Lean证据，发布记录不隐去这一检查方式修正。

## 5. 新issue与执行边界

先查 `issues?state=all&sort=updated&direction=desc&per_page=30`，返回20条issue/PR，无比第六轮检查更新的相关项；#20仍最新，评论为空。精确URL与初始保护状态见round7/initial_state.json。
只写同一研究分支的HANDOFF、Narayanan状态、三份新稿和round7证据；不动main、CRIM、Draft PR #5、Lean、Lake、工作流及前六轮证明/证据，不联系外部人，不评论或关闭issue。
首轮原文、平方权重区分、公开检索记录沿用，不重复广搜，也不以未发现解答推断无人解。历史manifest仅绑定历史提交，本轮manifest绑定本次发布。
本文件记录起始父提交，实际发布后由调用者回读新SHA及文件，不在本文件自引尚不存在的提交哈希。

## 6. 下一轮可直接执行的一步

> 从同一分支远端最新HANDOFF和相关新issue续接，不重复前七轮。
> 先取同阶剩余B_e=Q3＋R_e＋一个二环、Ξ<1且不属旧组件扩张的来源；保留本轮全部O∪A*∪P*∪B*。
> 把已覆盖P*、B*的实际Ψ、Ξ也归一到1，再逐列计算余量；给剩余B加入旧I和直接三角释放，分别进入已占的{4,e}和e环＋两个二环池。
> 必须将P的V/D逆槽、B的I/直接释放逆槽（后者至多4）及旧I全部一起支付，用混合Hall或可恢复交替路闭合；不能把此前q<1排除当成永久空池。
> 同时保留一般Ψ<1五环的原缺口。若需要另一明确无界源域，可考察Q7＋R_e，但要核算它与已覆盖五环、三角对单长偶环和双奇目标的竞争，不按原奇长度各自预约。
> 原问题全域仍需无界正奇层与非空残路径的统一机制；旧桥混合碰撞继续是独立未解基准。
> 独立支线只剩邻集不可比时的负卷积补偿，不以这条支线代替主容量攻坚。只写同一分支，原猜想未完，交接后继续研究。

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

