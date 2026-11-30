# D/C 完整奇峰条带：新鲜上下文独立 Verifier 报告

## 结论与分级

**结论：批准所声明的 D/C 条带结果，条件为本轮指定的旧事实与独立新 Z 输入。P0=0，P1=0，P2=0。**

本次独立核验支持以下精确结论：

本执行者是父独立核验任务下的新鲜上下文子 Verifier，不是稿件作者或 Reviewer。

\[
G(P\diamond(d,1^n))=2,
\qquad P\in\{D=(2,0),C=(1,1,0,0)\},\quad d\ge5\text{ 奇},\ n\ge4\text{ 偶}.
\]

同时支持第 8 节两个左零孩子通过一次合法减量到达 C 条带、因而不为 2 的推论。没有发现使这些句子为假的反例、缺失的移动类型、域外调用或循环归纳。未把正文的 Status 或任何作者 PASS 当作证据。

本报告不为 R=(3,1)、A=(1,1,1,1) 的 X 条带赋值，不把 D/C 的 X(d,2) 下界升级成等式，也不证明 X_d(4,4)=2。18 孩子 reduction 的机械核验由父 Verifier 独立承担；本报告提供其中 C 输入的核验结论。

## 1. 文件锁定与角色隔离

先核对 hash，再读取交付正文。所有旧依赖只从下列固定 commit 通过 `git show` 取得，并在阅读前记录 SHA：

`ab45922aec042178ac06f29c9feb0e1c6838ca04`

| 输入 | SHA-256 | 处理方式 |
|---|---|---|
| DC 初稿 | `182a26140078df35ba7648e0c8328ac866fd55532a2ba1ae1cfa61c715c54753` | 独立阅读与核验的初始交付 |
| DC final | `e9971dfa4d6a519c3337f92ab5ca858f82d3c5a66ef0d40566271a808ce27ccf` | 独立先核 hash，再作精确 delta |
| 新 Z final | `123ec6148083ada4af4b1b15d160027b31175b3b7eeca7fcdd7c4456d9e55a96` | 指定由另一独立 Verifier 锁定的新输入，本脚本不重测 |
| DC 去除唯一 Status 行后的字节 | `f5a69478e6d90dc42463b59c808b8b187a6ccf21f2f706de9b3a507de53772ab` | 初稿与 final 完全一致 |

`status_delta.json` 给出实际 unified diff。唯一变化是：

- 初稿：`symbolic proof draft for independent review.`
- final：`proved by complete symbolic mex arguments on the stated domains.`

没有读取 Reviewer 报告、作者 checker 或工作树中的新稿来充当旧事实。没有修改数学稿。旧 Python 文件只解析静态 DFA transition/accepting 常量；不导入、不执行其中任何函数。旧研究 Markdown 的证明内容仅用于辨认所引定理及其适用域，没有重新运行旧证明的测试。

## 2. 实际执行的独立核验

公开脚本：`crim4_q_v4_dc_fresh_verifier_check.py`。最终实际运行产生：

```text
status: PASS within stated conditional input boundary
prefix_first_deletions: 10
symbolic_cases: 89
DFA_language_prefix_closures: 12
domain_observations: 20
P0: 0
P1: 0
P2: 0
```

完整逐项源位置、第一步、回复、规范化目标、引用依据、归纳量、DFA 状态闭包均保存在 `crim4_q_v4_dc_fresh_verifier_observations.json`。这些数字描述核验对象数量，不是抽样通过率或证明完整性的替代指标。

### 2.1 任意长度的符号块

参数 k,a,b,p,q,h 始终为任意非负整数。中央增量写作 c=4+2k、d=5+2k；1 段保存为具有精确仿射重数的块，没有实例化为几个数值。每条操作检查：正减量的合法性、被合并坐标的实际相邻性、末坐标删除的位置、规范化后的整个坐标串恒等式。

对任意内部 1 的减量，按“它是该段最后一个 1／其后仍有 1”分支；对零长度参数，按 0／正分支；X 的内部位置按其右侧余段长 0／1／至少 2 分支。偶 n 的内部位置另外使用两个完整奇偶类，故不会漏掉 p=0 或右段最短的情形。

程序从固定坐标／任意 1 段语法独立生成所有移动位置类别，再与已核验分支比较。中间的任意段可以为零时，语法同时生成跨越该空段的相邻合并。

| 族 | 独立生成的位置类别 | 已核验符号分支 |
|---|---:|---:|
| B | 9 | 9 |
| M | 9 | 12 |
| E | 10 | 12 |
| J | 15 | 20 |
| X | 5 | 12 |
| T_d(1) | 6 | 6 |
| T_d(2) | 8 | 8 |

其余 10 个符号分支为偶峰排除、M 的末 3 推论、独立 T 下界与警戒回复、两个 C 目标推论。T 的枚举是 t 明确限制为 1 或 2 的固定完整位置列表；d 仍为任意奇数至少 5。

### 2.2 完整前缀首删与回复

对 D=EENN 的 4 个字母、C=ENENNN 的 6 个字母逐一删除，实际执行首删后的前导 N 规范化，确认指定的搭档字母仍存在，然后执行第二次合法删除。

实得：D 的 E 对收缩为空，N 对留下 EE spill；C 的 E 对收缩为空，N1/N2 对收缩为 D，N3/N4 对收缩为 S。最后一个前缀 N 的删除也被包含，所以边界合并没有另外遗漏。D 的 spill 为 2，保留中央参数的奇偶与下界。

### 2.3 NN 结尾的 W 辅助引理

这是本稿特别需要确认的局部步骤。W_c(p)=(c,1^p,2,0) 的正规语言为：

\[
E^4(EE)^*N(EN)^*EENN.
\]

把固定 17 态 P/N 自动机与“已删 0 或 1 个字母”的预算组成至多 34 个状态的乘积。每个星号用有限状态可达闭包求出任意重复次数的效果；一个字母删除可以发生在任何固定片段或任意次循环中。

分别核验 W、中央增加 2 的 W、删除两个末 N 中任一个所得的 (c,1^p,2)，并分别加 bare、S、D、C 四种前缀。12 个闭包最终接受状态集合都实际等于 `{2}`。由于初始至少四个 E、结尾 NN，任一后缀字母删除仍为规范字，没有忽略前导 N 或尾随 E 的清理。

这项检查只为 P/N（即 SG 0）给出有限自动机证据。W=1 的完整 mex 仍需已验证的前缀配对：先 bare/S，再 D，再 C。没有把自动机状态 2 当成 nimber 2，也没有把仅适用于 NNN 的正值引理用于 NN 的 W。

## 3. 引用域与敏感边界

详细引用域记录在 JSON 的 `input_domain_audit`。旧引用对应上面固定 commit 的同名研究 Markdown。

缩写对应：Old 为 `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`，S2 为 `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`，Four 为 `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`，Support 为 `CRIM4_Q_TERMINAL_TWO_SUPPORT.md`，First 为 `CRIM4_Q_FIRST_LEFT_MERGE.md`。各文件的固定 commit 与 SHA 同时写入最终 observations。

| 调用 | 实际域与最低边界 | 固定来源 |
|---|---|---|
| OAE 前缀保持 P/N | 只用于规范且初始 EE 的后缀；本稿最短初始增量至少 3 | Old 3.1；Four I 的前缀 OAE 声明 |
| Y_d(r)=1 的 OAE lift | d 奇≥3，r 奇≥1；实际使用 r=1 或 n−1≥3 | Old Theorem 3 |
| 保护端点正值 lift | 只用于 J 末 1 减量后的初始 EEE、末尾 NNN、奇长后缀 | Four I.1 |
| bare/S 的 B、M、E | c 偶≥4，所有段长非负；c+2 仍在域中 | Old 6.1–6.2；S2 4 |
| bare/S 的 J | d 奇≥5，p,s≥0；d+2 保持域 | Old 6.4；S2 5.2 |
| bare/S 的 T(1)、T(2) | d 奇≥5；没有包括 t=0 | Old 7；S2 6 |
| bare/S 的 X 条带 | d 奇≥5，n 偶≥4 | Old 8；S2 7 |
| D/C 偶行、奇矩形 | 行为正偶；矩形中央为奇数≥3 | Four I.2 / I.6 |
| D/C 奇终端 2 | 奇数≥3，所以 E 基例 c−1=3 被覆盖 | Support 4 / First 5 第 1 项 |
| D/C F 一零 | c 偶≥4，q≥0；用到 d−1≥4、d+1≥6 | Four I.2 / I.7 |
| D/C F 两零 | d 奇≥5，q≥0；J 中 q=p+s | Four I.2 / I.7 |
| 新 D/C Z | d 奇≥5，p,q≥0；X 中 q=r−2≥0 | 指定 hash 的新 Z final |

特别确认了四处容易产生假闭合的边界：

1. **M 的 q=0。** 另外的后缀孩子仅为 (c−1,0,3) 与 (c,3)，删末 3 分别到旧奇矩形和偶行；c=4 给出旧矩形参数 3，没有使用 R/A 的失败类比。
2. **E 的 p=0。** 中央减量孩子删末 1 到 (c−1,2)，旧 D/C 输入确实包含奇参数 3。其余三个非终端类型进入已先证的偶峰排除或末 3 排除。
3. **J 的 p=s=0。** 所有实际适用的非见证分支都到 F 或 E，不调用不存在的负段长 J。其余 J 回复把 p+s 精确减少 1。
4. **X 的 n=4。** 末两 1 合并的孩子是 T_d(2)，使用独立的值 1 结论。仅 n≥6 时才删末 2 调用 n−2≥4 的 X 归纳。X(d,2) 仅有独立的 ≥2 下界；脚本另外核验其合并末两 1 到旧值 2 的 (d,2)，所以没有误称 X(d,2)=2。

## 4. 实际依赖顺序与 mex 完整性

新 Z 本身为指定的独立输入；它并非从本文 D/C 链导出。实际方向是：

\[
\text{固定旧输入及新 Z}\ \longrightarrow\ \text{D 辅助链与 D-X}\ \longrightarrow\ \text{C 辅助链与 C-X}.
\]

每个前缀内部的顺序为偶峰排除；B；M 及末 3 排除；W；E；J；独立 X(d,2) 下界与 T(1)、T(2)；最后 X 的偶 n 归纳。C 的对应族可以调用已经完成的整个 D 对应族。所有局部依赖在程序生成的拓扑顺序中都向前指；M、E、J、X 的族内回复分别精确减少 q、p、p+s、n。

新 Z 与 D/C 的“独立”应理解为都不依赖目标 A 前缀的 X_d(4,4)；**D/C-X 确实依赖新 Z**。脚本在 `new_Z_dependency_edges` 中明确记录 D.X→new_Z.D 与 C.X→new_Z.C。

值 2 的各族均有实际 0、1 见证，其他后缀孩子有先证值排除或合法值 2 回复，所有前缀孩子均有较低前缀的同值回复。值 1 的 B、W、T 具有零见证，所有孩子排除 1。结合穷尽的移动类别和良基归纳，所需 mex 条件成立。

## 5. 复现与交付边界

发布到仓库后，在仓库根运行：

```bash
python audit/crim4_q_v4_dc_fresh_verifier_check.py --repo . --out /tmp/q_v4_dc_fresh_observations.json
```

默认读取 `research/CRIM4_Q_DC_PREFIX_X_STRIPS.md` 与 `research/CRIM4_Q_FOUR_LEFT_TWO_GAPS.md`。旧输入永远通过固定 commit 的 `git show` 取得，不会跟随工作树变化。脚本仅使用 Python 标准库。实际预发布运行通过 `--dc` 和 `--z` 指定本轮 final 文件；这些路径只决定读入位置，不改变数学核验。

本次核验没有新增 SG 求值器、游戏树递归、参数扫表、旧测试重跑或外部自动机定理。所给结果是相对于指定旧定理与独立新 Z 输入的完整符号核验；它不声称已重新证明这些输入的来源，也不扩展本稿的研究边界。
