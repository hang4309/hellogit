# Narayanan 0/1 模块最新交接 — 第九轮，2026-12-02（UTC+8）

**最高目标仍为任意 n≥1、任意简单无向图 G 的 per(I+Adj(G))≥H(G)，目前未完。**
H仍计有向Hamilton顶点全排列，反向分别计数，不要求末首相邻，n=1时为1；永久式允许固定点与边二环。
本轮证明共同计入全部旧S/C/P实际逆槽后，可以超过旧原始边权而安全转移整行；给出一个原资格Γ≥1、原非I行η<2/3的无界转移域，并完整保留已有单位行。另给出η=0、整个原非I邻集为空的真实旧I来源，明确这种转移策略的边界。
**未证明构造中的B在第八轮全部实际Λ判据后仍不足；不能把新的η<1转移域写成已严格扩大最终B覆盖域。** 独立短支线将twins降阶推广到内部任意的模非邻点集，给出直接恢复。原猜想未结案，没有新Lean/CI验证。
下方main历史快照不构成恢复CRIM或改变当前任务的指令。

## 1. 固定版本与入口

- 分支仍为 `narayanan-01-20261201`。远端起点、本地HEAD和上游均为第八轮基线 `5bfe060ba72d72768568b8346b54cbfa8b2e35f0`；最新HANDOFF逐字节一致，初始工作区干净，没有漏接更新或重跑前八轮。
- 起始远端核验：2026-12-02 03:51:51 UTC。保护基线main=`f82d7321cad795548e12c22adcfe503092250e91`；Draft PR #5 open、draft、未合并，头=`e9800af1bcff47dffb8afcf181f580f859370f96`。
- [当前状态](research/NARAYANAN_01_STATUS.md)。
- [主稿：真实双奇逆槽放大、当前全表与交替流](research/NARAYANAN_01_ACTUAL_T2_AMPLIFICATION.md)。
- [无界近二部载体：真实Γ资格、η<2/3与共同清池](research/NARAYANAN_01_HUB_BIPARTITE_TRANSPORT.md)。
- [模非邻点集：有向块层、直接取消与精确递推](research/NARAYANAN_01_MODULE_NONNEIGHBORS.md)。
- [本轮审阅、实际诊断与公开复现入口](audit/narayanan01/round9/README.md)。
- 旧输入原字节保留：[第八轮主表](research/NARAYANAN_01_B_LOW_RESIDUAL_HALL.md)、[五点实际逆槽](research/NARAYANAN_01_B_FIVE_VERTEX_SWITCHING.md)、[已修复周期族](research/NARAYANAN_01_PERIODIC_ALLOCATION_REPAIR.md)、[twins递推](research/NARAYANAN_01_TWIN_NONNEIGHBORS.md)、[第五轮共同表](research/NARAYANAN_01_TWO_ODD_JOINT_HALL.md)、[一般切点递推](research/NARAYANAN_01_NEAR_UNIVERSAL_REDUCTION.md)。仅调用所需定义与已证陈述。

## 2. 本轮已闭合的数学义务

主容量仍固定偶e≥6、n=e+5，F=补图G；空残路、满覆盖单奇源，有向长环只模旋转，反向不同，二环计一次。保留O∪A*∪P*∪B*和第八轮全部新增来源。O的原Γ资格不变，不能把实际q≥1代替资格。已覆盖新旧来源均先按实际整行归一至1。

### 2.1 全部当前单位行上的残量网络与精确割

设当前表f每源行1、每真实目标列≤1；新来源集合N，允许关系R必须是真实合法关系且含f的支持。网络使用：总源到每个新来源容量1，来源到合法目标无穷容量，目标到旧来源的反向容量f(s,t)，目标到汇的容量1−Σ_s f(s,t)。这里的“旧”包括全部已覆盖现代P/B行，不只O。
满流恰等价于共同改配；从另一个可行表取正负差并分解路径给必要性，沿路径加减则给充分性。有限割的源侧来源X、目标Y必须满足N_R(X)⊆Y，其精确容量为

    |N\X| + Σ_(t∈Y,s∈U\X) f(s,t) + Σ_(t∈Y)(1−Σ_s f(s,t))
    = |N\X|+|Y|−|U∩X|。

固定实际对象次序与增广规则后，可从最终目标重算共同匹配并恢复唯一来源；不假装多逆槽本身已有未标记局部单射。**流/Hall等价只是精确接口，不单独记为新的无界域证明。**

### 2.2 可以突破原始非I权的共同逆槽界

选旧来源并集Z，删除它们的整行，保持其余当前行。精确余量和选中逆度为

    c_Z(t)=1−Σ_(u∉Z) f(u,t)，d_Z(t)=#{o∈Z:(o,t)为选中替代边}。

若每个来源Σ_t c_Z(t)/d_Z(t)≥1，将这些边权除以各自实际整行即可同时移走全部Z，任何共同列只支付一次。已经发生过其它增权时必须用这个完整当前表，或把受影响来源合并进同一次Z。

对第八轮表中至少保留一个二环的双奇列，现代A/P新增双奇目标无二环、B目标全偶，因此这些列无现代占用。设根v、两个具体有向奇环A、B长a、b；d_A、d_B为v在两环上的邻点数，c_A、c_B为两端均邻v的有向环边数。全部实际旧S/C/P身份一起满足

    m_O(t)≤2d_A d_B+c_A+c_B+1_(a=3)d_A+1_(b=3)d_B。

S逆向选择两个环的先后及根的首末邻点，切口唯一；中间接边另核合法，故≤2d_A d_B。C要计两个原奇环身份，合计c_A+c_B。旧P要计哪个三角点与根构成原二环，方向已在输出中，不再乘2。
令κ(t)为上界与旧D_*=2ab+a+b+3·1_(a=3)+3·1_(b=3)的较小值。选中边先取1/κ、每源整行W(o)≥1后归一；未选旧边仍≤1/D_*≤1/κ，故所有来源共同列和≤m_O/κ≤1。允许选中边严格超过旧原权，不能分别给S、C、P三份容量。
取整数d≥1。两个输出奇环均≥5且d_A+d_B≤d时，m_O≤⌊d²/2⌋+d；每源有这么多个不同真实S输出即足够，无环长上界。d=0不能纳入该充分性陈述，否则输出数门槛为0，空输出族会被错误接纳。

### 2.3 原资格真实、η<2/3的无界整行转移域

取6|e、e≥432。F中S诱导K5；H=Z/e包含自然奇偶分部间全部边、循环距离2与4的边，另使1、2在H中成为通用hub。每个S顶点恰连接N={0,3,…,e−3}，R是自然有向e环。F连通，z=e/3；B的J及P的M为零，**P的C并非零**。本轮没有把它当成第八轮M65周期族重跑。
取进入本地V/D列的全部实际合格旧I来源并集。它们的奇环来自R删除连续二点块并插入S根，长度e−1。对每个这样的来源，避开hub作释放根，沿原方向取短奇段3、5，分别至少有2(e−10)、2(e−12)个不同合法S输出。短段闭合用距离2/4边，长段闭合用奇距离跨部边；两个方向及原来源均由实际逆槽恢复。
非hub根同侧邻点≤5；长目标环除至多一个S点外每条环边跨部，因此其合法C插入槽≤12，而非O(e)。全部旧S/C/P实际逆度分别≤3e+54、5e+77。因此

    W(o)≥2(e−10)/(3e+54)+2(e−12)/(5e+77)
        =1+(e²−411e−6994)/[(3e+54)(5e+77)]>1。

e=432时分子2078，之后严格增加。这同时处理所有合格旧祖先与共享双奇列，无须逐个假定其它删块有资格。
删掉hub二点块时Q=(v,3,…,e−1,0)给出明确资格锚点。D型Q＋三个二环有K_D=2/3+6/e；V型Q＋C4＋二环有K_V=6(e−3)/(7e−4)。原S行严格大于36/77−316/(77e)，故两型均有原Γ>1。又有

    η_D=S+8/(7e−1)<2/3，η_V=S+4/(7e−1)<2/3。

因此第八轮原权优先规则确实留下超过1/3的整行I负载，本次全部可移入真实S目标。**这严格说明1−η不是全局改配下界。** 没有用实际q代替原资格。
旧V/D负载清零后，整行重配全部本地P/B；K5每个P的D/V边权1/15、2/15，每个B的I/D边权1/18、1/9。所有行恰1，每个本地真实列总负载8/15+4/9=44/45。删除原P的C/M及被改配B的旧边；未选行原样保留。不同本地V/D纤维不交，旧祖先和双奇列允许共享并已一次计费。

**贡献边界：** 这是新的、非空且无界的η<1整行转移域。虽然超出旧低z及η≥1充分条件，尚未证明该族的B在旧全部实际Λ判据后仍未覆盖，故不声称严格扩大最终B覆盖集。

### 2.4 整个非邻点集为模时的精确非负修正

令B=G−v、Y=V(B)、X为v的全部非邻点，W=Y\X。只要求每个w∈W对X全邻或全不邻；B[X]内部任意。c_X(S)计首末在W的有向路径，c_X(∅)=1；p_X(T)计B[X∪T]中首末在X的非空有向Hamilton路径，p_∅=0。沿用C(∅)=H(∅)=1，得到

    D(G)=Σ_(S⊆Y)c_X(S)D(B[Y\S])
         +Σ_(T⊆W)H(B[W\T])p_X(T)。

修正项是原图真实路径对：第一段避开X、第二段包含全部X且首末在X，没有额外方向因子。
关键提升按路径对中**最大有向X块的无序集合**分层。块内部顺序固定；逐块压成有标号independent false twins。块间无边保证展开后仍最大，外接边由模性质保证。辅助图仅用于路径对恒等式，从未拿其永久式代替原图永久式。反转的是原子次序，块内部方向不反转，否则会离开固定层。
旧坏输入先映到带内部标记的单块第二段输出。令第一段的首个块为锚：标记恰是锚则去标记；否则把锚之后到标记为止的完整原子区间移到单块之后。逆向总在余下第一段首块后接回第二段除首块外的区间，并标记末块。输出自身重建最大块层，故跨层、方向和原路径均唯一恢复。
块数0、1单列：无异常输入，单块输出完整保留为余量；不能因第二段只有一个块便错误取消。空段、单点、W为空/单点、X内部缺边均已核对。
若P(K)表示所有诱导子图满足原目标，则P(G) iff P(G−v)，因为模性质限制到诱导子图仍成立。故最小诱导反例F=补图G必须满足：对每个v，完整N_F(v)在F−v中不能是模；等价地必须有外部点区分其中两个邻点。此条件包含旧δ(F)≥2限制，但不等同F没有任何非平凡模。twins特例及已覆盖的cographs/叶二部块不重复记新图类。

## 3. 失败路线、严格阻塞与未闭合义务

- 仅把η<1当不可移动负载已被本轮真实锚点否定。只看粗D_*也会遗漏实际双奇列容量；但W(o)<1仍只表示该充分构造失败，不是实际Hall反例。
- 更强的“所有真实旧I行都能仅沿原S/C/P非I边完全清走”是假的。任意奇L≥5，令F[Q]=无弦C_L，另六点仅有二环ab、cd、fg；两组间跨边全有，唯缺q0a。旧源o=(Q,{ab,cd,fg})的S=C=P_old=0，而原K=(6L−2)/(L+1)>1，故真实属于O、η=0。其整个原非I邻集为空。
- 上述o确为某B局部D列的真实旧I入邻：释放q0、借ab合成R_(L+1)，目标[q0]＋R＋cd＋fg；B=(三角q0cd,R,fg)直接释放q0到同列。G两块间有唯一桥，整图连通。这个例子只阻塞“完全离开I且只用原非I通道”的策略；**未证该B有Ξ<1或旧实际Λ<1，也未否定其它I列、全偶列或完整交替路。**
- 纯二部外环加间隔邻集虽有大形式z，但相应旧来源原Γ<1，不能据形式逆槽制造实际旧负载。只有hub却无距离2/4弦时，原K_D、K_V仍不足且S为零；实际I行大不等于原资格。最终构造加入短闭合弦以真正满足Γ。
- 第八轮M65、e≥6804周期族已经修复，继续保留，不重跑，不再列作最终未解反例。
- 首个主容量缺口仍是：执行旧表和本轮适用转移后，实际新行仍<1的剩余B；须在包含所有当前行的真实关系上闭合残量割，允许经过其它全偶列、双奇列与现代来源。当前无界域不等于这些剩余B均已覆盖。
- 一般低Ψ五环、低Θ三角、其它奇长、多奇负源、非空残路仍未统一；五环D单池8/5、T35单谱13/4、所有奇长度挤单偶池的调和超载保留。完整F在奇n≥13需四奇正层，任何固定正奇层上限最终失败。
- K4在0123、三角456、桥34，竞争者循环(123),(46)、残路[0,5]的混合碰撞仍未通过。模递推不被冒称为该辅助源恢复。
- 普通不可比双非邻点及一般非模X仍无删除定理；P5负修正−2不满足已证假设。模支线不替代容量主攻。

## 4. Lean与证据的准确范围

- 三份新稿均未形式化；本轮未运行Lean、Lake或CI。`Narayanan01.Conjecture`仍是任意n≥1、任意简单无向图的精确Prop定义，不是已证定理。
- `Narayanan01.lean` SHA256仍为 `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`；实际编译范围仅为首轮计数/矩阵/权重对应及n=1，Lean4.36.0、Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。#20配置与CI证据缺口照旧保留。
- 数学稿先冻结，再由不同上下文审阅；另有发布核验者按冻结清单执行两个本轮公开命令并比较原始stdout。均为同模型内部检查，不是外部同行评审、独立模型认证、原创性认证或Lean验证。
- 主稿初次审阅发现一项P1：根度充分判据遗漏d=0边界，会使零输出来源真空满足门槛。作者将条件明确为整数d≥1；原冻结稿、差异及新哈希另存，随后按新稿限定复审。e≥432载体定理和模定理不受影响，不把初稿记为无缺陷。
- 技术稿随后只澄清两处F/G术语：八条hub—S对是缺失F边、即实际G边；所有资格公式一直计这些G边。主稿同步依赖文件名与哈希。三个实际诊断版本及前后差异均保留，最终复现未扩案例或参数。
- 作者仅执行新的有理式代数自检，另存原始输出，不把作者自检算独立审阅。审阅诊断只针对新逆槽、资格公式、块层恢复与反例控制；不重跑旧证明或扩大图阶表。每项实际命令、exit、stderr及范围见本轮README和审阅报告。
- 模审阅一次工具启动遇到transport disconnected，未创建诊断进程或stdout；实际成功进程的原始输出另存，不隐藏为数学通过。数学结论的无界性来自证明，少量诊断仅核对实现和局部风险。

## 5. 新issue与执行边界

起始查询 `issues?state=all&sort=updated&direction=desc&per_page=30` 返回20条issue/PR，无比第八轮更新的相关项；#20仍最新、评论为空。精确URL与保护基线见round9/initial_state.json。
只写同一研究分支的HANDOFF、Narayanan状态、三份新稿和round9证据；不改main、CRIM、Draft PR #5、Lean、Lake、工作流及前八轮证明/证据，不联系外部人，不评论或关闭issue。
首轮原文、平方权重区分、公开论文/GitHub精确检索沿用，不重复广搜，不以未发现解答推断无人解。历史manifest绑定历史提交；本轮manifest绑定此次发布。
本文件记录起始父提交；发布后实际远端SHA和文件回读由调用者报告，不自引尚不存在的提交哈希。

## 6. 下一轮可直接执行的一步

> 从同一分支远端最新HANDOFF和相关新issue续接，不重复前九轮。
> 保留全部已覆盖O/A/P/B，含低z、清池、已修复M65周期族和本轮适用的实际T2转移；每条新旧行先归一为1。对重复增权的列用完整c_Z，不再假定所有外部旧边≤原权。
> 先定位一个在这些操作后**实际**新行仍<1的B，再取其真实旧I祖先；不要用z超阈值、η<1或W<1替代这个条件。
> 首个可执行义务：在主稿§2的残量网络中，从这些B出发允许进入其它全偶I列及现代P/B行，证明每个闭合有限割 |N\X|+|Y|−|U∩X|≥|N|，或给出可恢复满流；目标与共享祖先只记一次。可先追踪η=0构造的其它I出口，但必须先核它关联B是否真剩余，不能预设。
> 原S/C/P完全为空的真实旧来源排除了“单靠增大非I权即普遍清池”；下一步需新增实际关系或经过其它I/全偶列的长交替链。新的η<1转移域不再作为缺口重做。
> 一般低Ψ/Θ、其它奇长、多奇源、非空残路和K4＋桥＋三角仍独立开放；一般非模非邻点是短支线，不取代主攻。
> 原猜想未完。本轮交接是继续研究的断点，只写同一研究分支。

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

