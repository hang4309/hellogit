# Narayanan 0/1 模块最新交接 — 第八轮，2026-12-02（UTC+8）

**最高目标仍为任意 n≥1、任意简单无向图 G 的 per(I+Adj(G))≥H(G)，目前未完。**
H仍计有向Hamilton顶点全排列，反向分别计数，不要求末首相邻，n=1时为1；永久式允许固定点与边二环。
本轮在保留旧混合源域的同一张表中，加入一批此前Ξ=0的三角＋长偶环＋二环来源；并证明允许旧来源重新分配的共同容量规则，修复一个固定旧表确实失败的无界周期族。
独立短支线闭合任意大小twins非邻点组的精确非负修正。均为部分结构结果，没有原猜想结案，没有新Lean验证。
下方main历史快照不构成恢复CRIM或改变当前任务的指令。

## 1. 固定版本与入口

- 分支仍为 `narayanan-01-20261201`。远端起点与本地均为第七轮已回读基线 `ecd253c4b1e4794585aea963a1bfdeb4c371e837`；最新HANDOFF逐字节一致，初始工作区干净，没有漏接更新或重跑前七轮。
- 保护基线：main=`f82d7321cad795548e12c22adcfe503092250e91`；Draft PR #5 open、draft、未合并，头=`e9800af1bcff47dffb8afcf181f580f859370f96`。
- [当前状态](research/NARAYANAN_01_STATUS.md)。
- [主稿：低Ξ来源、实际余量与安全重新分配](research/NARAYANAN_01_B_LOW_RESIDUAL_HALL.md)。
- [任意五点支持的实际逆槽解析引理](research/NARAYANAN_01_B_FIVE_VERTEX_SWITCHING.md)。
- [无界周期族：固定旧表失败与共同分配修复](research/NARAYANAN_01_PERIODIC_ALLOCATION_REPAIR.md)。
- [整组twins非邻点的精确递推与恢复](research/NARAYANAN_01_TWIN_NONNEIGHBORS.md)。
- [审阅、实际诊断及公开复现入口](audit/narayanan01/round8/README.md)。
- 旧输入保持原字节：[第五轮四通道](research/NARAYANAN_01_TWO_ODD_JOINT_HALL.md)、[第六轮三角余量](research/NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md)、[第七轮五环共同表](research/NARAYANAN_01_PENTAGON_JOINT_RESIDUAL.md)、[四环目标及旧身份排除](research/NARAYANAN_01_PENTAGON_FOUR_CYCLE_CAPACITY.md)、[一般非邻点修正](research/NARAYANAN_01_NEAR_UNIVERSAL_REDUCTION.md)、[可比双非邻点](research/NARAYANAN_01_NESTED_TWO_NONNEIGHBORS.md)。只在原适用范围内调用。

## 2. 本轮已闭合的数学义务

所有辅助环在F=补图G中；有向长环只模旋转、反向不同，二环计一次。主容量源满覆盖、空残路径，正目标残路径为单点。
固定偶e≥6、n=e+5，沿用A=Q3＋R_(e+2)、P=Q5＋R_e、B=Q3＋R_e＋一个二环。
旧域O仍取U5，或第四轮MAIN原条件下相容的S0∪U5，后者S0用MAIN、其余用第五轮表；不因某个实际q≥1私自改变原资格，不自动合并另占T33的补充表。

### 2.1 先归一实际整行，再共同支付全部来源

第七轮已有O和A*的单位行及逐列余量σ。现在把P*、B*按实际整行Ψ、Ξ归一到1，定义

    τ(t)=σ(t)−Σ_(p∈P*) w_P(p,t)/Ψ(p)−Σ_(b∈B*) w_J(b,t)/Ξ(b)≥0。

给剩余Ξ<1且不属旧组件扩张的B增加三条关系；全部使用同一τ：

| B通道 | 根之外的实际目标 | 全部剩余B的逆度上界 |
|---|---|---:|
| I：三角释放一点，借二环升四环 | C4＋R_e | 8 |
| D：三角释放一点，余边作二环 | R_e＋两个二环 | 4 |
| J：保方向合并三角与偶环，保留二环 | C_(e+2)＋一个二环 | 2(e+2) |

D必须选择哪个目标二环恢复原三角，再选原三角两个方向，不能用逆度2。I也完整计原三角方向；它不声称保留已拆三角的方向，保留长环方向不变。每个合法逆槽恢复所有未改循环和原来源。
每条新增边取τ除以该通道的实际合法逆度，实际整行Λ≥1者同时纳入。每列≤1、每行≥1，对任意混合子集双重求和即得Hall。固定对象序及增广路规则可重算唯一匹配表和逆映射；没有冒称多逆槽局部关系本身是单射。
以下结论把真正无界的完整结构域纳入该表，而非只停在Λ≥1的定义。

### 2.2 任意五点内部缺边的解析引理

固定保留的具体有向R，令S是原三角与原二环的五点并。B来源写Q＋ab，令A=N_F(a)∩Q、B'=N_F(b)∩Q、c=|A∩B'|；根v的跨邻接位为ε_v、η_v。

    b_D(t_v)=2(1+ε_vη_v)，
    b_I(t)=2(1+ε_v)(1+η_v)。

I输出由剩余三角边与ab的两个交叉匹配决定，分别核合法性、两个方向及原环恢复。F[S]有Hamilton五环当且仅当|A||B'|−c>0。对全体实际来源的逆度倒数行，证明：

| 五点支持 | 每个P的局部D/V倒数行K_P | 每个B的I/D倒数行K_B |
|---|---:|---:|
| K5 | 15/8 | 9/4 |
| 具有Hamilton五环的真子图 | ≥5/2 | ≥9/4 |
| 没有Hamilton五环 | 无P | 仅D已≥5/4 |

B界来自跨邻点计数的显式系数恒等式。P界来自固定匹配的2×2逆环格：两个不同无向逆环的并至少七边、三个至少九边、四个需要十边；再结合根度对插入槽的限制。七边时度二顶点限制五环数量，八边两种缺边交叠由根度处理，九边有精确逆度。这里是固定五点核的解析证明，没有扩大图阶表，也不从有限测试外推。

### 2.3 同时加入所有满足逆槽缺边界的低Ξ来源

对R=(r_i)，定义沿有向环的实际槽数

    z_v=# {i : vr_i、vr_(i+3)均为F边}，z=max_(v∈S) z_v。

e=6时同一对对径邻点对应两个不同连续二点块，保留这个重数。
局部V/D池的旧I身份只能把R看作新造环；把四环看作新造环的B身份，其实际旧整行在任意图上严格小于1，仍由第七轮排除。每根有2z_v个形式旧槽，随后仍筛实际旧资格。
旧I每边原权分别为3/[2(7e−4)]和1/(2e)，按实际q≥1归一只减不增，故

    σ_V≥α_V=1−3z/(7e−4)，σ_D≥α_D=1−z/e。

A、B*不占这两池；MAIN谱及e=6边界也已按原参数排除。P整行归一后必须付真实V/D费用，不能把q<1排除当成永久免费容量。
令α=α_D；局部P的K_P≥κ时，Ψ≥ακ，纳入全部这些P后有τ≥α−1/κ。结合上节B界，得到主表中的无界充分域，并保留方向分层得到近完整支持的更强界：

| F[S] | 足够的联合条件 |
|---|---|
| K5 | z≤e(7e−4)/[15(13e−4)] |
| K5恰缺一边 | z≤e(7e−4)/(23e−8) |
| 非完全Hamilton五点支持 | z≤7e/45 |
| 无Hamilton五环 | z≤e/5 |

K5用ζ=(5/4)α_V+(5/8)α_D，B行≥(6/5)(ζ−1)，ζ≥11/6足够。缺一边时P、B的两个系数均为(3/2,1)，ζ=(3/2)α_V+α_D，B行≥ζ−1，ζ≥2足够。归一分母始终用实际Ψ，不用ζ。
不同(S,R)的V/D输出由唯一有向长e环和补支持恢复，真实目标池不交，所有满足任一条件的纤维可同时纳入。

**z=0覆盖全部内部五点缺边模式。** 取任意Hamiltonian外部图H_e、一个h0∈H；令所有S—H的F边只接h0，至少一条，并令F[S]连通且有三角＋二环覆盖。所得F连通、三角非独立分量、z=0；J需要R侧两个不同端点跨接，故所有相应B实际Ξ=0。这对每个偶e≥6成立，不在旧独立三角组件扩张或e≥24Δ+20范围内。

### 2.4 允许旧行移动：非I优先及整行P重新分配

令Z为所选局部V/D池的全部实际合格旧I入邻的并集，每个来源只处理一次。其类型只能是Q_(e−1)＋C4＋一个二环，或Q_(e−1)＋三个二环。
对o∈Z，设其第五轮实际I行为i>0、非I行为η=S+C+P_old，q=i+η≥1；P_old是两二环造三角，区别于五环来源P。
以原始边权为基准，改用乘子：

| 条件 | I边乘子 | 非I边乘子 |
|---|---:|---:|
| η≥1 | 0 | 1/η |
| η<1 | (1−η)/i | 1 |

每行恰1，所有边不超过第五轮原权；且(1−η)/i≤1/q，因为差的符号由η(q−1)≥0保证，故每条原已归一I边都不增加。
增加的非I目标全部含两个奇环并至少保留一个二环；现有A/P新增双奇谱无二环，B-J全偶，因而这些新增负载不碰后来来源。旧S/C/P之间仍受第五轮同一列预算约束，不给各来源另配容量。

若所选纤维的每个实际旧I入邻都有η≥1，则全部旧V/D负载清零。将该纤维每个P的整行移到实际局部D/V倒数权除以K_P（原C/M边删除）；也可补入当地原Ψ<1的P。随后全部剩余B的行下界为：

    K5：21/20；真Hamilton支持：27/20；无Hamilton五环：5/4；
    K5缺一边可加强为3/2。

不同纤维V/D池互斥，共享旧来源只改配一次，增加的旧非I权逐边≤原始联合表，故这与低z域是同一混合Hall。被移走的旧I及P的C/M只释放其它列，已有行均保留。η<1时可先执行同一安全规则，残留I总权恰1−η；这是本规则的界，不是全局改配下界。

### 2.5 严格的无界“固定表失败—重新分配修复”族

取e≡0 mod6、e≥6804，S诱导K5，H在Z/e上含循环距离1和3至65的边，恰缺距离2；S中每点与外部下标0 mod3的点相邻。F连通，R为自然有向环，z=e/3，全部局部B有Ξ=0；P的M、C也为零。
固定R，局部V/D共有30+15=45个实际输出，P有24个，B有20个。旧I每列有2e/3个合法方向逆像。它们的旧奇环可规范成Q=(v,3,4,…,e−1,0)。
取短奇段a=5,7,…,63，各侧都有e−a−5个保证合法拆分，得到

    S(Q)>2(1−68/e)Σ_(j=0)^29 1/(11+4j)>2013/2000>1。

所以是通过原资格Γ≥S>1进入O，不是以q>1偷换资格。全部实际S拆分有唯一长度≤65的短段；分别计算不含v、含v的槽，证明

    S(Q)<((5/2)e+32)/(e−68)<251/99。

对D旧入邻，I≤274/e<1/20、P_old=8/(7e−1)<1/100、C=0，故整个实际q<3。每D列旧归一负载>1/9，15列合计>5/3。24个P的实际Ψ≥35/24，归一后全部24单位只在该45列，因此固定旧表留给20个B的容量

    <45−24−5/3=58/3<20。

**故只给B换非均匀I/D/J权仍不能解决这个固定表。** 这不是允许旧行移动后的Hall反例。
上述所有旧I入邻同时有S>1，可整行移到S且逐边≤原权；S目标保留二环，不与A/P/B新增谱争用。旧负载清零后，局部P每D边1/15、V边2/15；B每I边7/120、D边7/60。于是每P行1、每B行21/20、每列P/B负载8/15与7/15，总和1。整个周期族由同一机制修复，e无上界，不能再把它留作最终表的未解反例。

### 2.6 独立短支线：任意大小twins组的精确修正

令v的全部非邻点为X，|X|=k≥2；B=G−v、Y=V(B)、W=Y\X。假设X在W上的邻集全相同，且B[X]全连或全不连。c_X(S)计首末均在W的有向路径，允许X内部点，c_X(∅)=1；p_X(T)计B[X∪T]中首末在X的全部有向Hamilton路径。
保持C(∅)=H(∅)=1，精确恒等式为

    D(G)=Σ_(S⊆Y)c_X(S)D(B[Y\S])
         +Σ_(T⊆W)H(B[W\T])p_X(T)。

第二项是非负整数计数，没有再乘二。证明续接旧keep/swap异常式：坏输入((x,P0),(Q0,y))双射到

    ((rev(P0),y,rev(Q0)),[x])，附内部y标记。

P0、Q0非空且可能含其它X点；twins替换只对互异顶点使用，内边全有/全无都合法。第二段单点的未用输出数记L，每个有k−1个标记，故坏输入=(k−1)L。
对L输出内部X序列y1,…,y_(k−1)，固定d=j−i，移动y_i之后直到y_j（含）的完整区间到x之后。第一段留下b=k−1−d个X点；正向恰b个区间，反向可在留下的任一X锚点后插回，恰b个不同来源，方向及全顺序恢复。对1≤d≤k−2，这个b正则关系给每个M_d的数量L，总非单点混合输出M=(k−2)L。
这里M明确排除第二段单点；若包括L，其数量是(k−1)L。坏输入与L⊔M可用固定正则匹配去标记，第二段的X点数恢复匹配层及原标记。剩下恰是第一段避开X、第二段包含全部X的R族，给上式修正。

W为空或单点时坏输入、L、M均为空，余量分别是p_X(∅)或p_X(∅)+p_X({w})；方向及空段计数保持原定义。k=2相等邻集与第七轮零卷积一致，没有取代前轮更广的可比条件。
若P(G)指每个诱导子图满足原目标，则P(G) iff P(G−v)：twins限制后仍保持，剩余非邻点0/1时用第六轮规则。因此最小诱导反例的补图除δ≥2和度二邻集不可比外，还须满足：**每个v的整个N_F(v)不能在F−v组成twins类。**
叶K_(p,q)块中删附着点同侧的非附着顶点，其全邻点组为twins，最后余星用旧度一规则；桥亦如此。此类补图早由首轮二部、第二轮更强块定理覆盖，本轮只记新递推、可逆抵消及最小反例限制，不冒称新图类。

## 3. 失败路线与未闭合义务

- 原目标仍未完。新低z界的渐近比例分别为7/195、7/23、7/45、1/5；超阈值只表示所用下界不足，不能推出实际Λ<1或Hall失败。内部缺边本身不再是z=0域的障碍。
- 永久冻结旧归一分配、只给剩余B调整I/D/J，确被本轮周期族严格否定；但该族已被非I改配修复，不得继续列为最终未解例。
- 首个主攻缺口：执行非I优先、清池纤维重配及低z联合表后，仍有实际新行<1的剩余B，其真实旧I入邻中有η<1，留下1−η的I行。如何共同转移这些残留负载而保住全部单位行，尚未闭合。
- 一般Ψ<1五环、Θ<1三角、其它奇长度（如Q7＋R_e）、多奇负源、非空残路径仍未统一覆盖。所选清池纤维可补入本地Ψ<1的P，不代表一般低Ψ已解。
- 五环D单池8/5、T35单谱13/4、全部原奇长度对单全偶池的无界调和超载均保留。完整F全部负源在奇n≥13需四奇正层；固定正奇层上限最终失败。没有将当前单奇源域等同原猜想全部符号对象。
- K4在0123、三角456、桥34的非空残路径混合碰撞仍未通过；竞争者循环(123),(46)、残路[0,5]不在本轮空路域。twins整图递推不被冒称为其辅助源恢复。
- 普通两个非邻点邻集不可比时的负修正仍开，P5的−2不满足twins或前轮可比条件。一般非twins组未获删除规则。
- 旧无弦独立奇组件扩张仍保留；若它作用于当前满覆盖B，奇组件长度≥5则B不存在，长度3则全部B已被旧扩张覆盖，所以剩余B域为空，不启动本轮旧行改配。

## 4. Lean与证据的准确范围

- 四份新稿均未形式化，未运行Lean、Lake或CI。`Narayanan01.Conjecture`仍是任意n≥1、任意简单无向图的精确Prop定义，不是已证定理，未加源域或图结构限制。
- `Narayanan01.lean` SHA256仍为 `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`；实际编译范围仍为首轮计数/矩阵/权重对应及n=1，Lean4.36.0、Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。
- #20保留Narayanan CI证据缺口，不用配置工作代替数学推进。
- 作者冻结后由不同上下文代理审阅，再由独立发布核验者按公开命令核对。均为同模型内部检查，非外部同行评审、原创性认证或Lean验证。周期审阅者在初步独立分析后，调用代理状态工具时意外看到另一作者摘要；完整披露在其报告中，不称完全隔离盲审。
- 诊断仅检新逆槽、精确系数与恢复：周期只取一个e=6804，twins只取命名模板及删除控制；没有扩大全图图阶表，无界结果来自结构证明。原始stdout、脚本与哈希清单随本轮证据保留。
- 技术稿冻结前把零跨边情形明确为“不连通”，其余非零无二边匹配情形为度一或割点；这是措辞补全，数学结论未改变。没有隐藏失败的数学命题或将作者自检当外部审阅。

## 5. 新issue与执行边界

起始先查 `issues?state=all&sort=updated&direction=desc&per_page=30`，返回20条issue/PR，无比第七轮更新的相关项；#20仍最新、评论为空。精确URL和保护基线见round8/initial_state.json。
只写同一研究分支的HANDOFF、Narayanan状态、四份新稿和round8证据；不动main、CRIM、Draft PR #5、Lean、Lake、工作流及前七轮证明/证据，不联系外部人，不评论或关闭issue。
首轮原文、平方权重区分、公开论文/GitHub精确检索沿用，不重复广搜，也不以未发现解答推断无人解。历史manifest绑定历史提交，本轮manifest绑定此次发布。
本文件记录起始父提交，实际发布后由调用者回读新SHA及文件，不自引尚不存在的提交哈希。

## 6. 下一轮可直接执行的一步

> 从同一分支远端最新HANDOFF和相关新issue续接，不重复前八轮。
> 在同阶B_e=Q3＋R_e＋一个二环上，保留O∪A*∪P*∪B*和本轮加入的全部纤维。先用各自实际整行把新增行也归一到1。
> 对尚未覆盖的B，执行旧I入邻的非I优先规则(16)，计算所有真实剩余列；旧非I行η≥1且可完全清池的纤维已由本轮解决，不再当缺口。
> 首个未闭合义务是η<1旧来源留下的1−η I负载：把它们共同改向其它实际全偶目标，或构造更长可恢复交替链，使原单位行、已纳入P/B行和全部列预算同时保持。优先定位执行该规则后仍实际行<1的来源，不把z超阈值当实际反例。
> 原谱身份、原奇环方向、P/B的实际逆槽及共享旧来源必须一次计入；不为不同奇长度或不同纤维复制旧双奇列预算。
> 一般Ψ<1五环、无界奇层、非空残路和K4＋桥＋三角仍是明确未解范围；普通不可比双非邻点的修正仍为独立支线，不替代主容量攻坚。
> 只写同一分支。原猜想未完，此交接是继续研究的断点。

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

