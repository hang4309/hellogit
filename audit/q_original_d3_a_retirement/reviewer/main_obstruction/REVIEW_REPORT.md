# V89 值二与 A 路线退役：独立数学审查

## 接受结论

**ACCEPT。未发现未解决的 P0、P1 或 P2 数学缺口。**

冻结稿 `CRIM4_Q_ORIGINAL_D3_A_M89_OBSTRUCTION.md` 为 20,229 bytes，SHA-256 `5aad37e2ef36bcbd9b7bdb6ba6a0f5bdec3b7208c6a7fd4afd1a84745176203e`。收到哈希之前未读未冻结稿，收到后先重算核对哈希再读正文。旧源固定于 `afde3ffa4f9a7a2ece4b8443ca409950665c5148`。

接受的完整元组与域为：

| 结论 | 域 |
|---|---|
| R_d=(2,0,0,1,0,d)=1 | 奇 d>=3；实际基例 R3，归纳表仅奇 d>=5 |
| S_d=(1,1,0,0,1,1,d)=1 | 全部正奇 d；实际基例 S1，归纳表奇 d>=3 |
| V_d=(1,1,0,0,1,1,d,2)=2 | 奇 d>=3 |
| A_d=(1,1,0,0,1,1,d,1,1)>=3 | 奇 d>=3；因此 A=2 作为原父 D3 回复的路线全域失败 |

接受相对于固定旧正值合同及采用的 P/N 自动机定理，不重新证明其全部传递历史。Reviewer 未参与起草，未修改正文或仓库，没有打开作者脚本/执行文件、fresh Verifier 代码/结果，亦未以另一研究者的探索为输入。独立新写本稿专用符号检查器；自己的通用记录器只负责保存实际执行证据。

issue #18 是调查线索。其本地收到记录 SHA-256 为 `bfb6620cf3eb848c024ba3a17a2b3b87a9fc30b0d3127b2d1c900158f8f96ce1`，原文明示是有限 SG 观察。本接受不以这些观察为前提，不接受 exact A=4、exact U、原父 D3 的值、A1=2、C2=1 或六条替代回复的值二主张。

## 1. 旧合同逐项核对

程序以 git show 读取十一份固定源，其实际字节 SHA-256 均与正文 Appendix 一致。以下精确声明、上下文和域已经直接阅读；并以完整元组识别，不靠短名字作族合并。

| 本次目标 | 旧来源及适用域 | 本次实际调用 |
|---|---|---|
| (1,0,0,2,t,0)=1 | `CRIM4_Q_D4_ODD_GAP_REPLIES.md` (1)、§4，奇 t>=3 | 固定 t=3，供 R3 共轭 |
| (1,0,0,1,t)=1 | `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` Part II §2 (2.2)，正奇 t | R 表 t=d>=5 |
| (2,0,0,0,t)=1 | `CRIM4_Q_D4_CGAP_OBSTRUCTION.md` §2 (5)，正奇 t | R 表 t=d>=5 |
| (1,1,0,0,1,1,1)=1 | 同源 §6 明确证明的固定 C1 | 真实 S1，非把主 Cgap 域外推 |
| (1,1,t)=1 | `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` §2.2 (2.2)，正奇 t | S 中 t=d>=3 |
| (1,1,0,0,0,c)=1 | `CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md` §2 (2)，偶 c>=2 | S 中 c=d+1>=4 |
| (1,1,0,0,t)=1 | Four Part I §6 C-prefix row，正奇 t | S 中 t=d+2>=5 |
| (1,1,0,1,1,t)=2 | `CRIM4_Q_SIX_LEFT_D4_ODD_B.md` (1)、§3，奇 t>=3，含实际 t=3 | S 的直接二子；V 的实际回复，t=d |
| (1,1,t,2)=2 | Two-left §2.4 (2.4)，奇 t>=3 | V 中 t=d |
| (1,1,0,0,0,1,t,1)=2 | `CRIM4_Q_D4_O_D3_REPLY.md` (1)、§5，奇 t>=3 | V 中 t=d |
| (1,1,0,0,t,2)=2 | `CRIM4_Q_LEFT_ZERO_BOUNDARY.md` §5 (6)，奇 t>=3 | V 中 t=d+2>=5；原文独立证明明确不依赖更长未决边界 |

旧 A 稿的完整元组与 G(A)>=2、非中央集包含 V89 的合同亦按固定哈希读取。无正值来自 DFA 拒绝态；无旧 c>=4 合同调用到 c=2；无 R1 正值调用。

## 2. 两个实际基例

**R3。** 独立累加的 bottom-to-top rows 为 (2,2,2,3,3,6)，实际共轭 rows 为 (1,1,1,3,6,6)，相邻差是 (1,0,0,2,3,0)。canonical words `EENNNENNEEEN` 与 `ENNNEENEEENN` 满足 reverse 后 E/N exchange。旧 W 定理在真实 t=3 给一，因此 R3=1。

R 的归纳表不在 d=3 使用，尤其没有从 R3 中央子调用未经证明的 R1。其首个表参数是 d=5，中央回复到实际 R3。

**S1。** 其完整元组 (1,1,0,0,1,1,1) 与旧 Cgap §6 的固定 C1 完全一致。独立复核的 words 是 `ENENNNENENEN` 与 `ENENENEEENEN`，共轭 tuple 为 (1,1,1,3,1)，与旧固定基例相符。这个七坐标 S1 不等于九坐标 A1。S 表首次在 d=3 调用真实 S1。

两次共轭均由实际 rows/columns 与 canonical words 两种表示核对；没有新增固定 mex 表。

## 3. 完整合法表、碰撞与 P/N

由正坐标递减、全部邻接合并、drop 独立重建三表，生成元组及重复操作组与正文逐行一致：

| 表 | 使用域 | Raw | 表内行 | 仿射对 | Variable EE | 固定子词 |
|---|---|---:|---:|---:|---:|---:|
| R | 奇 d>=5 | 9 | 6 | 15 | 5 | 1 |
| S | 奇 d>=3 | 12 | 10 | 45 | 9 | 1 |
| V | 奇 d>=3 | 14 | 12 | 66 | 12 | 0 |
| 合计 | 分域如上 | 35 | 28 | 126 | 26 | 2 |

R 唯一重复组为 M12=M23=M34、M45=M56；S/V 各自唯一重复组是 M23=M34=M45。全部 126 个表内仿射方程系统在对应域无未列碰撞。没有将 R 的域误改为 d>=3，也不靠参数扫表确认端点。

每个变量子从实际元组重建 u E^(d+b) v，并采用该表真实最小参数 m：R 的 m=5，S/V 的 m=3。逐行计算 q、最小指数、r、EE(r)、尾状态，26 个 seed 均 EE-fixed，正文 profiles 全符。R 的固定 drop word `EENNNENN` 到接受态 2；S 的固定 drop word `ENENNNENEN` 到接受态 10。旧 DFA 只被 AST 读取字面数据，没有导入或运行旧函数。

所得真实零行恰为：R 的 drop；S 的 D1/drop；V 的 D2、D6、D7、D8、M12、M56。其他状态拒绝本身不决定正值。

## 4. 十七条实际边及三个完整 mex

程序独立重建并按完整目标、值、参数仿射像核对 **五条 R 回复、七条 S 回复、四条 V 回复及 A--M89-->V**。域包含由最小值与 parity 的精确仿射像证明，不是有限试值。

### R 的五条回复与归纳

D1 子经 M45 到旧 (1,0,0,1,d)=1；D4 子经 M12 到旧 (2,0,0,0,d)=1；两个合并组的子分别经局部 D3、D4 到同一旧 J_d=1。中央 D6 子经 D6 到 R_(d-2)。这些步都从所列实际子出发，零的数目与位置正确。

以 (d-3)/2 归纳，基例是已证 R3。表域 d>=5 保证中央 d-1>=4，目标 d-2>=3；rank 仿射差恒为一。其余旧奇调用参数均 d>=5。R 有实际零子，另外五行有一值回复，故全部排一、mex=1。

### S 的七条回复与归纳

D2 子的 D1 删除新 leading 零块后到 (1,1,d)=1；D5 子的 M67 到 (1,1,0,0,0,d+1)=1。D6 子 M12、M12 子 D5 都准确到已经证明的 R_d=1。中央 D7 子的 D7 到 S_(d-2)。M56、M67 子的局部 M56 都到旧 (1,1,0,0,d+2)=1。

公共 M23/M34/M45 子另由旧 (1,1,0,1,1,d)=2 排一。S 的两个零行加上以上完整排一覆盖全部 10 行，因此 mex=1。归纳秩 (d-1)/2 从真实 S1 开始，首步 d=3 的中央子到 S1；同一步两个 R 调用都到已由共轭证明的 R3，其余参数是 c=4、t=5，不需要 R1。

### V 的四条回复及直接 mex

V 的 D1 子再次 D1、leading trim 后到旧 (1,1,d,2)=2；D5 子 D8 将末 2 变 1，准确到旧八坐标 K^(O3)=2；公共零合并子 drop 到旧 (1,1,0,1,1,d)=2；M67 子 M56 到旧 (1,1,0,0,d+2,2)=2。

六行由本表 profiles 为零，M78 与 drop 分别是 S_(d+2)、S_d，均为已证一。余四行有实际二值回复，因而排二。完整 12 行同时包含零与一而无二，直接 mex 为二，不在 V 上作归纳。d=3 的中央子保留真实 entry 2，由其自身 EE profile 为零；三条原参数旧二值调用包含 d=3，移位调用为 t=5，一值子是 S3/S5，全部在域内。

依赖顺序严格为旧 R3 -> R；旧 S1 与已证 R -> S；S 与旧二值合同 -> V；最后实际 A 边 -> A 下界。没有用 V 或想要的 A 值反推任何支持。

## 5. A 路线的确被全域否定

A 的末两个 1 的真实 M89 合并得到 V，故有二值选项。旧 A 合同已经供应零与一，完整 option-value 集于是含 0、1、2，得到 A>=3，涵盖实际 d=3。

原父 D3 的局部 D4 确实到 A，但 A 不能在任何奇 d>=3 充当值二回复。应撤掉 exact A=2 目标与继续补齐其所有剩余排二条件的路线，包括当前 A-D6 下一步。

旧 A>=2 与 pointwise/global iff 仍有效：其合取条件现在因真实 V89=2 而失败。已证 F=2 与 U!=2、其他独立支持及个别 A-row 排二也不受影响。本次不赋 A 精确值、不赋原父 D3 值、不排除其他可行的值二回复。原父新增闭合 **0**，继续 15/18（奇 d>=5）与 14/18（d=3）。

同批另稿的终端候选及 B/T 支持是独立小包，不是本证明前提。本报告没有审查完整原父 D3/终端候选表，也没有纳入 issue 建议的六条回复探索。

## 6. 实际独立执行

唯一数学执行 `run_001` 开始于 `2026-12-01T01:46:03.121357+00:00`，结束于 `2026-12-01T01:46:03.191113+00:00`；实际 **exit 0，stderr 0 bytes**。完整脚本已在执行前保存为 `script.before.py`，脚本与稿件执行前后哈希一致。没有失败后丢弃、覆盖或重标的运行。

| 文件 | SHA-256 |
|---|---|
| verify_obstruction.py / script.before.py | ec0e00e318ff0e457b7927d95bfc527b5379691cd572b8d18098d0be096dd8a3 |
| record_run.py | 3d7ba1e9eaa9b4cb7351d5b722df2e7751079f707a9f2d0f0c9dd9eb94716a78 |
| run_001/execution.json | c9ff2b0d0b16def09f92ef30f791f9e4151dd09966d6ed2410ee35a4de3ca902 |
| run_001/observations.json | 82667d1eb14d1eec9294d848edc09ca170d873e1d16a65b84efcda9bd5116526 |
| run_001/stdout.txt | 927539d58ca613effa9f4d2be04a7166e25e19e4a1c17831d8c8ed379df50cef |
| run_001/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |

execution.json 保存真实完整 argv；解释器为 `/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python`，运行本包 verify_obstruction.py，参数为：

```text
--repo /workspace/scratch/41e6a1a96562/open-math-research
--proof /workspace/scratch/bd9537b63cd9/a_retirement_draft/CRIM4_Q_ORIGINAL_D3_A_M89_OBSTRUCTION.md
--output /workspace/scratch/bd9537b63cd9/a_retirement_review/main_obstruction/run_001/observations.json
```

复现可用本包 record_run.py 对同一脚本和输入指定一个全新 run 目录，既有记录拒绝覆盖。程序只核对本文列出的符号结构、字面状态、精确域与实际边；本报告直接审查两个归纳、三个 mex 与 A 退役逻辑，不能用程序 PASS 替代。

范围严格为 **3 表、35 raw、28 表内行、126 pairs、26 variable EE + 2 fixed words、17 edges、2 fixed conjugacies、3 完整 mex、0 原父增量**。无 SG 求值、递归树、参数扫表、旧 checker、CI 或 proof-assistant 形式化。本数学报告与 manifest 冻结，导航/汇总另作独立内容记录。
