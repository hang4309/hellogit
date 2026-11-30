# O-D8 四稿独立 fresh-context Verifier 报告

## 1. 结论

**判定：ACCEPT，限于本报告绑定的四份冻结数学稿、明确参数域和固定已接受输入。P0 = 0，P1 = 0，P2 = 0。**

本角色独立确认：

\[
\begin{aligned}
G(2,1,0,0,d,0,0)&=1,\\
G(2,1,0,0,d,0,1)&=2,\\
G(3,0,0,0,d,0,1)&=2,\\
G(2,1,0,0,1,d,0,1)&=2
\end{aligned}
\qquad(d\ge3\text{ 为奇数}),
\]

以及

\[
G(2,0,0,0,c,0,1)=2\quad(c\ge4\text{ 为偶数}),
\qquad G(2,0,0,0,2,0,1)=2.
\]

因此，对

\[
O_d=(1,1,1,0,0,1,d,1,1),\quad
S_d=(1,1,1,0,0,1,d,0,1),\quad
E_d=(2,1,0,0,1,d,0,1),
\]

实际的一步边为 \(O_d\xrightarrow{D8}S_d\xrightarrow{M12}E_d\)。由 \(G(E_d)=2\) 得 \(G(S_d)\ne2\)，**新增闭合的恰为 O 的局部 D8 排除项**。

这不是 S 的精确正值，也不是 O=2。O 的余项、原 X 父层余项以及一般 Q 和 staircase 范围见第 8 节。

实际独立程序已运行一次，退出码 0。程序输出中的 1039 条逐项检查全部成功；其意义由完整 observations 中的元组、方程、词、域检查和 mex 证据界定，不把检查条数作为独立数学样本数。本结论同时来自对固定源合同、依赖和逻辑范围的独立阅读与审查，不引用作者或 Reviewer 的代码、输出、PASS 或审计材料。

## 2. 输入字节与隔离边界

固定旧源 pin：

`e223fab2ac62853f5fba48fcc040e4f5ea14294a`

四稿在第一次阅读前分别实算 SHA-256。独立程序执行时再次在解码、解析前核 hash，运行目录保留核过的原字节。

| 冻结稿 | SHA-256 |
|---|---|
| CRIM4_Q_O_D8_ODD_MIDDLE_SUPPORT.md | c814b13cd399d19d1f3e060ef6b2e1f550eac75857be837801fab0d0b1e06405 |
| CRIM4_Q_O_D8_EVEN_LEFT_REPLY.md | a9c49488915c42e3d66319e1fc3bff1be0420aa71d73347bc853daf48eb0cbb4 |
| CRIM4_Q_O_D8_THREE_ZERO_REPLY.md | 742657471d4409ef2ef7f6284030e8d9b20270d0cbbb51de87df48aa74e825bd |
| CRIM4_Q_O_D8_REPLY_TWO.md | 07d662aa4e973596554fe9011ad242e8074813f9da1aab58115c99d7d719b5db |

以下十四份直接旧源均通过 `git show <固定 pin>:research/<文件名>` 取原字节，核对四稿声明的 hash 后再读。没有从旧工作树或当前 HEAD 取代这些字节。

| 已接受源 | SHA-256 |
|---|---|
| CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| crim4_family_automaton_check.py | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |
| CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md | ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9 |
| CRIM4_Q_D4_CGAP_OBSTRUCTION.md | b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1 |
| CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md | 1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973 |
| CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | 9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415 |
| CRIM4_Q_O_M67_EVEN_REPLY.md | 11c0e70a7e360f92a2c1b205c3940a149fb2dd3d3deb2c0a37fcf9dc248b3c64 |
| CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md | 55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c |
| CRIM4_Q_O_EVEN_GAP_REPLY.md | c62f4451e8ac4c433fd30b945264b3b877ffc04c55fd32c23f17a481606dcd15 |
| CRIM4_Q_O_M12_RIGHT_SUPPORT.md | 2f4b251fc9b079013973df963b32f37c3a8da6894d59528adf9608e74194ff8b |
| CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md | 75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a |
| CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md | a5feb8fb8bda0430d16691b55c647acb8cfed3d672ab5167230314cf0469df48 |
| CRIM4_Q_D4_O_TWO_REDUCTION.md | 22529a8fb9a068e00abbfc627f1a94ecb937ccc71ad8cf4b076b770ac32c9836 |

完整源 ledger 位于 `runs/run_001/result/source_hash_ledger.json`，含实际 git argv、字节长度、声明 hash 和实算 hash。初次阅读的源获取记录另存 `initial_source_access_ledger.json`。固定源本身及在本核验中用到的原文片段也被保存。

本角色只读取指定四稿、它们直接指向的上述固定旧数学源，以及 adversarial-spec-verification 的程序性角色说明。没有读取作者 checker、作者结果、Reviewer 材料、其他代理目录或先前对话。所有本角色写入均在 `verifier_od8_fresh/` 内；未修改 repo、数学稿或远端。

## 3. 独立方法与完整检查范围

实现为 `verify_od8.py`，仅依赖 Python 标准库。数学数值采用整数系数仿射式及 `fractions.Fraction`，没有浮点近似。

### 3.1 合法操作与零的保留

对明确命名的六个新根对象 T、F、R、R2、V、E 独立重造全部操作：每个全域为正的坐标一次 D、每个相邻坐标对一次 M、以及 drop。这里的原始操作数是增量规则的操作标签数，不是重复的物理列选择数。

每条操作以第二种表示核对：从边界词中删除对应一个 E 或 N，再按 canonical 规则修剪前导 N 和末尾 E，所得词须等于增量操作所得完整元组的词。第二种表示不调用增量操作函数。

特别核实：

- R 的 D1 子项 `(1,0,0,0,c,0,1)` 再作 D1，初始 1 变成 0 后四个首零全部消去，恰到 `(c,0,1)`。
- 内部零不会删除；E 的两个 D4 回复保留被减成 0 的坐标。
- 末尾 1 的 decrement 与 drop 区分：前者保留末零，后者删坐标。
- T 中 `M56=M67=drop`，F 中 `M56=M67`，E 中 `M67=M78`；每个重复组来自完整元组恒等，不凭图形相似合并。

回复验证只应用正文指定的一步，不为回复源另展开全部后继。除六个新根外，只另命名 O 与原 X 的一层作为已接受父层上下文，分母完全单列。没有 SG 求值器、递归游戏树、参数扫表、旧模块执行、旧证书或 CI。

### 3.2 DFA 与正值的职责

旧 Python 文件只经 AST 提取 `TRANSITIONS` 和 `ACCEPTING` 的 literal 数据；若接受集由 `frozenset` 包装，提取的是其 literal 参数，不运行旧表达式或旧模块。

核得 17×2 转移表，起点 0，列顺序 E/N，接受集 `{0,1,2,4,10,14,16}`。程序只有在接受时赋值 0。拒绝状态 5、12 等只记录，绝不用来赋值 1、2 或更高值。所有正值或排除均指向精确旧合同、新完成的 mex 或实际一步回复。

### 3.3 全域碰撞

先按完全相同的仿射元组合并恒等重复。对每个不同组之间的无序对，先比长度，再解所有坐标方程 `(a_i-a'_i)p+(b_i-b'_i)=0`。记录常数矛盾、不一致根，或唯一同时根及它是否在指定奇偶与下界内。

六个新表共核 118 个参数族行对和 15 个 R2 固定行对，全部无额外碰撞。新参数族中出现的唯一一致候选根均为 0，位于所用域之外；其余对由长度或方程矛盾分开。没有把 d=3 单点检查当作全域证明。

### 3.4 实际最小 seed 与固定词

每个参数行从完整元组重新推导 `u E^(p+b) v`，计算实际最小指数、prefix 状态 q、该最小指数后的 r、EE(r)、suffix 后终态。每行均满足 EE(r)=r，因此在 `d=3+2n` 或 `c=4+2n` 上成立。

按正文行次序，实算最小指数为：

| 表 | 实际最小 seed 指数 |
|---|---|
| T | 3, 3, 2, 3, 3, 3 |
| F | 3, 3, 2, 3, 3, 3, 3, 3 |
| R | 4, 3, 4, 4, 4, 4 |
| V | 3, 2, 3, 3, 3, 3 |
| E | 3, 3, 3, 2, 3, 3, 3, 4, 3, 3 |

全部 36 个参数 profile 的 u/q/seed/r/EE/v/final 均与冻结稿相符。R2 的 6 个子词是固定完整词，逐字计算终态，单独计数；没有作为 6 个 EE profile 或 SG 参数样本计算。

## 4. 六个完整 mex 的逐项结论

### 4.1 T 与 F

T 有 10 个操作、6 行，所有六行的终态都是接受状态 2，故完整选项值集为 `{0}`，mex=1。

F 有 11 个操作、8 行。其精确排除链为：

| F 行 | 独立核得的依据 |
|---|---|
| D1 | drop 到 `(1,1,0,0,d,0)=2`，Crect，奇 d≥3 |
| D2 | drop 到 `(2,0,0,0,d,0)=2`，Kold，奇 d≥3 |
| D5 | D1 到 `(1,1,0,0,d-1,0,1)=2`；d=3 用固定 CF2，奇 d≥5 用 CF 的偶参数 d−1≥4 |
| D7 | 恰为已完整证明的 T，值 1 |
| M12 | M23 到 `(3,0,d,0,1)=2`，W |
| M23/M34/M45 | M12 到同一 W |
| M56/M67 | `(2,1,0,0,d,1)=1`，Wj |
| drop | 接受状态 2，值 0 |

五个仅有排除证据的行都实际一步到值 2，因而自身不等于 2；另三行精确为 1、1、0。零与一出现、二在完整表中不出现，mex=2。没有对 F 作参数归纳。

### 4.2 偶参数 R

R 有 10 个操作、6 行。四个非精确行依次回复到 Bare F、Kold、Old F、Old A；D7 由旧 S 得 1；drop 由 DFA 得 0。所用参数为：

- Bare F：a=c≥4，q=0，k=1，a+k 为奇数，满足旧定理 a≥3。
- Kold：t=c−1，为奇数且 t≥3。
- Old S、Old F：原偶 c≥4。
- Old A：旧定理参数 t=c−1≥3，目标 `(2,0,0,0,t+1)` 完整等于 `(2,0,0,0,c)`。

四个回复目标均为精确 2，完整零/一见证俱在，mex=2。此证明没有调用 R2，也没有把 c≥4 结论外推至 c=2。

### 4.3 R2 的实际固定边界

三次共轭既逐字反转并交换 E/N，又以固定分拆的转置独立交叉核对。结果为：

| 名称 | 实际源 | 实际共轭 | 精确旧输入 |
|---|---|---|---|
| K1 | `(2,0,0,0,1,0)` | `(2,4,0)` | Four I.4.2，偶 c=4，值 2 |
| A2 | `(2,0,0,0,2)` | `(1,0,4,0)` | Four III.2，正偶 c=4，值 2 |
| S2 | `(2,0,0,0,2,0,0)` | `(3,0,4,0)` | Four I.4.1，偶 c=4，值 1 |

三个 c=4 均在旧合同域内。共轭保持 G 是固定已接受数学输入，不从共轭的 P/N 状态推正值。

R2 的 10 个操作给 6 个不同固定子项：

- D1 的 drop 到 Closure 3.5 的 `(1,0,0,0,2,0)=2`。
- D5 的 drop 到上述 K1=2。
- D7 恰为上述 S2=1。
- 四个零块 merge 的公共子项作 M12 到 Closure 3.2 的 `(2,0,2,0,1)=2`。
- M56/M67 的公共子项 drop 到上述 A2=2。
- drop 子项为 DFA 状态 2，值 0。

固定词核得前五行终态 5、drop 终态 2。前五行的正值或二排除来自上述数学证据。完整 mex=2，无 R 偶族端点外推。

### 4.4 奇参数 V

V 有 10 个操作、6 行。D1 的 drop 到 Kold；D5 的 D1 到 R_(d−1)，在 d=3 用刚完成的 R2，在奇 d≥5 用已完成的偶 R；零块 merge 子项的 M23 到 W。三行均排除 2。

D7 子项完整词为 `EEE NNNN E^d NNN`，总长 d+10 为奇数，确以 EEE 开始、NNN 结束，故旧 Positive Corollary 1.1 给精确 1。M56/M67 子项 `(3,0,0,0,d,1)` 由旧 Bold 得精确 1。drop 为接受状态 2，值 0。完整 mex=2，无较小 V 假设。

### 4.5 主对象 E

E 的 13 个原始操作与 10 个不同子项完整一致。八个回复全部从本行子项出发，不能误计作 E 的直接值二选项。

| E 操作 | 完整子项 | 核得的精确依据 |
|---|---|---|
| D1 | `(1,1,0,0,1,d,0,1)` | M56 到 CF_(d+1)=2 |
| D2 | `(2,0,0,0,1,d,0,1)` | M56 到 R_(d+1)=2 |
| D5 | `(2,1,0,0,0,d,0,1)` | M12 到 V_d=2 |
| D6 | `(2,1,0,0,1,d-1,0,1)` | M56 合并 1 与 d−1，恰到 F_d=2 |
| D8 | `(2,1,0,0,1,d,0,0)` | 旧 U_d=1 |
| M12 | `(3,0,0,1,d,0,1)` | D4 到 V_d=2 |
| M23/M34/M45 | `(2,1,0,1,d,0,1)` | D4 到 F_d=2 |
| M56 | `(2,1,0,0,d+1,0,1)` | D1 到 CF_(d+1)=2 |
| M67/M78 | `(2,1,0,0,1,d,1)` | drop 到旧 B_d=2 |
| drop | `(2,1,0,0,1,d,0)` | DFA 接受状态 2，值 0 |

CF/R 的新参数 d+1 为偶数且至少 4；F/V/U/B 保留奇参数 d≥3。D8 的值一有旧 U 的完整合同支撑，不能由拒绝状态 5 得出。零与一均出现、所有十行避开二，故完整 mex=2。

## 5. 旧合同与边界的审查

每次应用均存储：旧源原文片段、完整目标元组、参数映射、实际最小参数、奇偶、要求的域、精确值。代码核元组替换与整个域的映射，人工核合同确实由被引用旧源的相应段落给出。旧接受性是本次输入边界，不递归重证这些旧定理。

独立核读的直接正值输入共包括 Crect、Kold、CF、CF2、W、Wj、Bare F、Old S、Old F、Old A、Rectangle、ZeroGap、TerminalZero、GapBase、DBase、Bold、U、B，以及 protected-terminal Corollary 1.1。三个固定共轭得到 K1/A2/S2，再进入 R2 的六行证明。

两个必要的端点分拆都实际成立：

| 需要的目标 | d=3 | 奇 d≥5 |
|---|---|---|
| F 的 D5 回复 | 实际 CF2，旧固定 base-closure 3.6 | 偶参数 d−1≥4 的旧 CF |
| V 的 D5 回复 | 实际 R2，新固定六行 mex | 偶参数 d−1≥4 的新 R |

两处均验证 `odd d≥3 = {d=3} ∪ {odd d≥5}` 的完整域分拆，没有参数缺口。主 E 的 d+1 调用最小是 CF4/R4，不需要另添 CF2/R2；F3/V3 可用的原因则是上表中的真实端点证明。

所见依赖有向无环：旧输入 → T/F 与独立偶 R；旧输入及实际固定共轭 → R2；R2/R → V；F/R/V 与旧 CF/U/B → E；E → S≠2。不存在 E、S、O、原 X 的前置等式，也不存在任意 OAE 前缀保持正 nimber 的假设。

## 6. 全部证据分母

| 新对象 | 原始操作 | 表内不同行 | 仿射行对 | 固定行对 | EE profiles | 固定子词 | 完整 mex |
|---|---:|---:|---:|---:|---:|---:|---:|
| T | 10 | 6 | 15 | 0 | 6 | 0 | 1 |
| F | 11 | 8 | 28 | 0 | 8 | 0 | 1 |
| R | 10 | 6 | 15 | 0 | 6 | 0 | 1 |
| R2 | 10 | 6 | 0 | 15 | 0 | 6 | 1 |
| V | 10 | 6 | 15 | 0 | 6 | 0 | 1 |
| E | 13 | 10 | 45 | 0 | 10 | 0 | 1 |
| 合计 | 64 | 42 | 118 | 15 | 36 | 6 | 6 |

另有三次新固定共轭；证明表内的一步回复出现 24 次，四稿的应用/定位边另出现 8 次。这里按文稿中的出现次数计，部分与其他稿的证明边重复，不声称全局不同位置或全局不同边。

独立核验范围还含两个明确命名的已接受父层上下文：

| 已接受上下文 | 原始操作 | 表内不同行 | 全域仿射对 | EE profiles |
|---|---:|---:|---:|---:|
| O_d | 16 | 14 | 91 | 14 |
| X_d(6,2) | 18 | 18 | 153 | 18 |
| 单列合计 | 34 | 32 | 244 | 32 |

再单列实际旧 O1 的一次固定共轭和两条上下文定位/下降边。O 的唯一一致候选碰撞参数 0 在域外；X 的一致候选参数 0、1 也在奇 d≥3 域外。上下文分母不混入六个新 mex、36 个新 EE profiles 或三个新共轭中。

所有数字都是被明确命名的符号证明对象数。没有 SG 样本、数值扫表成功率、对全部历史源的覆盖率，亦不声称 42 行为全局不同位置。

## 7. 程序与人工判断相互对应

`observations.json` 包含：

- 每个原始 D/M/drop、完整结果元组及独立边界字母删除核对。
- 全部重复组、每对行的所有坐标差方程和根结论。
- 各参数行的 prefix/实际 seed/EE/suffix 记录，以及固定 R2 子词。
- 每次合同的全元组、参数替换、奇偶、下界与来源原文。
- 三个新固定共轭和单列旧 O1 共轭的两种核验。
- 逐行正值/排除依据、完整 lower-value witnesses 和 mex 结论。
- 依赖 DAG、实际应用边、独立父层表及余项范围。

1039 条成功记录含解析、hash、结构、字母删除、域与逻辑等多种检查，互相有依赖。报告不把它们称为 1039 个独立定理或测试样本。阅读这些实际观测后未发现程序结果与冻结稿正文不一致之处。

## 8. 严格父层范围

接受输入的 Q 第 34 节留下 O 的非中心行 D2、D8、M89，另有中心 D7 行。新结论只删除 D8。

令

\[
C_d=(1,1,1,0,0,1,d-1,1,1),
\]

则任意固定奇 d≥3 时，完整 O 表、已有零/一见证与旧排除给出：

\[
G(O_d)=2\quad\Longleftrightarrow\quad
\begin{cases}
G(C_d)\ne2,\\
G(1,0,1,0,0,1,d,1,1)\ne2,\\
G(1,1,1,0,0,1,d,2)\ne2.
\end{cases}
\]

中心的实际 D7 回复为 O_(d−2)。在 d=3，它恰为旧已接受 O1，实际共轭到 `(1,1,1,1,3,1,1)`；因此 d=3 只剩 D2、M89 两个条件。对于 d≥5，必须已有较小 O_(d−2)=2 才能删去中心条件。

以 n=(d−3)/2 为秩，d≥5 的下降使秩减 1；d=3 的首步调用外部已接受 O1 基值。于是全体奇 d≥3 的 O=2 与两条全域非中心排除等价，但等价两边本次均未证明。

原父层 `X_d(6,2)=(1,1,1,1,1,1,d,1,1)` 仍是：

- 奇 d≥5：13/18 闭合，D3、D4、D5、M23、M45 未闭合。
- d=3：12/18 闭合，上述五行再加 D7 未闭合。

独立验证原 D4 子项 `(1,1,1,0,1,1,d,1,1)` 的局部 D5 才到 O；本次没有 O=2，故不能提升原 D4。原 X 的 D8 子项与 O 的局部 D8 子项完整元组不同，全域不能相等。没有重新打开旧已闭合行，也没有把本次局部进展增加到原父层闭合数。

仍未证明：O=2、原 D4、原 X 父层等式、一般 Q=3、staircase 公式。本次四稿在这些边界上的声明准确。

## 9. 严重性与接受理由

| 严重性 | 结果 | 理由 |
|---|---|---|
| P0 | 0 | 未发现任何冻结数学断言被实际合法操作、全域方程、来源合同、边界或完整 mex 否定 |
| P1 | 0 | 未发现完整表遗漏、便宜的域外合同替换、隐藏未证基值、循环依赖或父层范围绕过 |
| P2 | 0 | 未发现需作为本次缺陷记录的文字/计数问题；稿件已准确限定证据含义与剩余范围 |

接受以固定旧分类和旧正值定理为数学输入，未重证其传递依赖。这是任务明确指定的可信输入边界，并非本次新证明中的缺口。作者未用的 L=1 探索、其他候选或历史代码均未进入本核验。

四稿分别接受：Odd Middle 的 T/F；Even Left 的偶 R 及其局部应用；Three Zero 的实际 R2/V 及应用；Reply Two 的 E=2、S≠2 与准确剩余准则。无需修改数学稿后再接受。

## 10. 实际执行记录

本角色的独立核验实现实际执行记录只有 `runs/run_001/` 一次，未发生失败执行。源阅读与结果检查不是 SG 求值或额外数学对象展开。

| 字段 | 实际记录 |
|---|---|
| UTC 开始 | 2026-11-30T22:03:38.192312+00:00 |
| UTC 结束 | 2026-11-30T22:03:38.411472+00:00 |
| cwd | /workspace/scratch/41e6a1a96562 |
| Python | 3.12.14；实际 executable 见 execution.json |
| exit code | 0 |
| 独立结果 | ACCEPT；1039 条记录、0 条失败 |
| stderr | 空原字节文件 |

执行前已保存 `pre_execution_snapshot/verify_od8.py` 和 `pre_execution_snapshot/capture_run.py` 的当时原字节。调用实际运行的是该快照中的 verifier。`invocation.json` 在子进程启动前写入；`execution.json` 在结束后记录实际结束时间、退出码、stdout/stderr hash。原始 stdout/stderr 没有截取或改写。

实际 verifier argv：

```text
/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python
/workspace/scratch/41e6a1a96562/verifier_od8_fresh/runs/run_001/pre_execution_snapshot/verify_od8.py
--repo /workspace/scratch/41e6a1a96562/open-math-research
--proof-dir /workspace/scratch/41e6a1a96562/od8_frozen_inputs
--output-dir /workspace/scratch/41e6a1a96562/verifier_od8_fresh/runs/run_001/result
```

关键证据 SHA-256：

| 相对路径 | SHA-256 |
|---|---|
| verify_od8.py | 4c22c5153e300c18d0ec0a125ea784dee74181d375e5136007c9490efe4cd05b |
| capture_run.py | 8bab493867256ee59702a571706b54ad0d93e01e64ae3a9d98a16520b049e7ad |
| runs/run_001/result/observations.json | 04de19fbbbac3a48459c9b74fa28849fe33a191a0d34a8676fedf752b25a63a8 |
| runs/run_001/result/source_hash_ledger.json | 5c8fb3f7fb54383bad901d6e7d0cd34a71792831afed88855e1e66945f1c2281 |
| runs/run_001/result/summary.json | 050f9055fd4422062fe7f771ff333fa8122e189e12f0f08eeae5e98a7f232b66 |
| runs/run_001/invocation.json | 27c4541846c2c71056deac30e20c054c69b5c766feb23a901124d7ff68b43b16 |
| runs/run_001/execution.json | 108d9612389272901a3f450efa27a90c539c843b4f27e6195b9a6fa094719d08 |
| runs/run_001/stdout.raw | c074fcc2438e221fc0b61ced5a998241692211b91c9878cde73f605f66978f89 |
| runs/run_001/stderr.raw | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |

## 11. 可重放接口与封存

`verify_od8.py` 与 `capture_run.py` 均支持 `--repo --proof-dir --output-dir`。推荐用 capture 入口保存新一次执行的完整证据：

```bash
python /absolute/path/to/verifier_od8_fresh/capture_run.py \
  --repo /absolute/path/to/repository \
  --proof-dir /absolute/path/to/four_frozen_manuscripts \
  --output-dir /absolute/path/to/a_new_capture_directory
```

输出目录必须不存在；已有 run 不会被覆盖。实现始终从固定 pin 获取旧源，不要求 HEAD 等于 pin，不依赖导航文档后来修改后的工作树字节。搬移后的代码可使用新的 repo/proof/output 实际路径重放。

封存后历史记录中的旧绝对 argv/cwd 必须保持原字节，因为它们是已经发生的执行事实。后续新路径执行应新增独立 run，不能编辑旧记录来伪装为新路径执行。

交付包含本报告、独立实现、capture 入口、逐项 observations、源 hash ledger、原输入字节、真实快照和运行证据。`SHA256SUMS` 使用相对路径，覆盖包内所有文件并排除它自身；报告自身的 hash 由该 manifest 和最终交付消息给出。完成封存后本角色不再改动这些文件。
