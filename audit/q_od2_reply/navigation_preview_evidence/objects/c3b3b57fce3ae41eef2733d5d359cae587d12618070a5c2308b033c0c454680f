# Q / O-D2：fresh 独立 Verifier 数学接受报告

## 1. 结论与角色边界

**结论：接受本报告绑定的六份冻结数学稿，在各自明确的元组、参数域与依赖范围内成立。当前六稿没有 P0、P1 或未解决的 P2。** 这是独立数学验证结论；最终装配路径的同字节复跑是另一个发布前门，由发布记录保存，不修改本包或本报告。

本 Verifier 从 fresh 任务上下文开始，先读 `adversarial-spec-verification` skill。没有读取作者 checker、作者运行输出、任何 Reviewer 意见或其他代理的数学判断。旧合同的唯一输入为

`ad41ccec394051a4014da064dd8f3180041d728f`。

所有旧合同均经 `git show PIN:research/FILE` 取得并记录 SHA-256。当前数学稿先核交接 SHA-256，再读正文。检查逻辑由本 Verifier 独立编写，未复用旧 checker 或作者代码。没有运行 SG 求值器、递归局面树、有限参数 sweep、旧数学 checker/certificate 或 CI；没有修改研究仓库、操作 PR、发消息或合并。

本次结论相对于 pin 处已接受的正值合同成立；没有声称重新证明其全部传递依赖，也不是 Lean 形式化验收。

## 2. 冻结输入与逐稿判定

| 冻结文件 | SHA-256 | 判定及精确范围 |
|---|---|---|
| `CRIM4_Q_O_D2_SHORT_SUPPORT.md` | `010a6b0f083f142b83b39054c09d0133a617c84b51c1d75964efdbf08ade5255` | 接受；P0=0、P1=0、P2=0。L=(1,0,0,0,0,1,d)=1，正奇 d；K=(1,0,1,0,0,1,d)=2，奇 d>=3；H/J 的实际回复排除成立。 |
| `CRIM4_Q_O_D2_D3_REPLY_OBSTRUCTION.md` | `559f9a6d2c9c91f379cb48b38581c58a8b1b7b63e0e8e6128012b3601ffe0391` | 接受；P0=0、P1=0、P2=0。J=(1,0,0,0,0,1,d,2)=2，奇 d>=3；A-D3 候选 (1,0,0,0,0,1,d,1,1) 不为二。候选完整表只是 inventory，不另算 mex。 |
| `CRIM4_Q_O_D2_EVEN_CENTRAL_SUPPORT.md` | `4524fce4387efacec804437093eaf8b45012af2f8389ed60ebb807b3ed27c9be` | 接受；P0=0、P1=0、P2=0。Z=(1,0,1,0,0,0,c,0,0)=1、T=(1,0,1,0,0,0,c,0,1)=2，偶 c>=2；固定 E2=(1,0,1,0,0,0,2)=2。T2 有真实独立基例。 |
| `CRIM4_Q_O_D2_EVEN_ZERO_REPLY.md` | `9372f88dfb1516cec7349852c307e02362d61035a25fa73fbd771ee4819d8622` | 接受；P0=0、P1=0、P2=0。N=(1,0,1,0,c)=2、T=(1,0,1,0,c,0,0)=1、P=(1,0,1,0,c,0,1)=2，仅偶 c>=4；应用参数 d+1>=4。 |
| `CRIM4_Q_O_D2_C_TERMINAL_SUPPORTS.md` | `ed8c80556cfb3ccb4a1163ad4457cb6c964fc349ec29ea0469248e17d1b96d15` | 接受；P0=0、P1=0、P2=0。T1=(1,0,1,0,0,1,d,0,0)=1、J0=(1,0,0,1,d,0)=2、J4=(1,0,0,0,0,1,d,0)=2，奇 d>=3；只有 J4 调用新 L。 |
| `CRIM4_Q_O_D2_REPLY_TWO.md` | `1a9a1a23a74ad23bdc236e14f5f195ec6804eb0b337b092e7caa54ddd72d3d16` | 接受；P0=0、P1=0、P2=0。C=(1,0,1,0,0,1,d,0,1)=2，奇 d>=3；A=(1,0,1,0,0,1,d,1,1) 的 D8 回复证明 A!=2，闭合 O-local D2。 |

### 已解决的历史 P2

最初主稿 SHA-256 `4fa23877d3405fcb92d570249d731620e629b687fd238e6df83daa32afb12696` 的 Section 1 旁注写成 “its J4 ending in 2”，而独立 D3 稿的实际名字是 J_d。本 Verifier 独立注意到这个命名问题；它不在主证明依赖内，不改变结论。修订后全文只将该短语更正为 `its J_d=(1,0,0,0,0,1,d,2)`。新旧 hash 均已核对，旧稿保留在 `received_versions/CRIM4_Q_O_D2_REPLY_TWO_initial_4fa23877.md`。最终接受只绑定新主稿 `1a9a…`。

## 3. 独立机械方法与分母

对每一个明确命名的源元组，程序从三条游戏规则独立生成全部正坐标递减、全部相邻合并及 drop。只裁去新产生的前导零，保留内零与终零。然后读取数学稿的完整选项表，将每一个原始操作逐项对照其完整子元组，并核对操作分组的覆盖和互斥。

所有不同表行的碰撞均按元组长度及全部仿射坐标等式求解，使用精确有理数；候选根必须同时满足全域下界、整数性与奇偶性。没有以有限参数测试代替这一判定。

DFA 只从 pin 处 `crim4_family_automaton_check.py` 的字面 AST 赋值提取 17 个状态的 E/N 转移及接受集。每个可变子局面从完整元组独立产生 `u E^(x+b) v`，计算真实最小指数、prefix state、seed、EE 固定点及 suffix state，并与稿件逐格比较。固定子词另外计数。拒绝状态不供应任何正 nimber。

每个 mex 证书对完整表的每一行指定一种合法理由：DFA 的精确零、处于正确域的精确旧/新值，或从该行出发的一步回复到目标值。程序检查所有子局面都排除待证值，并检查全部更小非负值都有真实选项见证。没有把两步路径当成父局面的一个选项。

| 稿件简称 | 完整表 | raw operations | 表内行数之和 | 全域仿射行对 | 固定行对 | EE profiles | 固定子词 | 完整 mex |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Short | 2 | 21 | 14 | 43 | 0 | 12 | 2 | 2 |
| D3 obstruction | 2 | 26 | 18 | 73 | 0 | 18 | 0 | 1 |
| Even central | 3 | 35 | 20 | 43 | 15 | 14 | 6 | 3 |
| Even zero | 3 | 29 | 20 | 58 | 0 | 19 | 1 | 3 |
| C terminal | 3 | 33 | 20 | 58 | 0 | 20 | 0 | 3 |
| Main C | 1 | 14 | 10 | 45 | 0 | 10 | 0 | 1 |
| **总计** | **14** | **158** | **102** | **320** | **15** | **93** | **9** | **13** |

13 个 mex 包含 12 个全域族证明和固定 E2 证明。T2 是同一完整 T 表的真实边界特化，不重计表、族或 mex。D3 候选完整表没有被计为额外 mex。102 行是各表内部之和，不宣称全局唯一位置数；335 行对明确分为 320 个仿射对和 15 个固定对。

另有 **52 个按稿件分开的字面边记录**：Short 9、D3 5、Even central 14、Even zero 9、C terminal 4、Main 11。不同稿件中重复应用的边不宣称全局不同。中央 T 的边界与一般域合同若使用同一实际操作，记录为同一边的两个已核域；实际操作不同的边界回复单列。

新增固定共轭应用只有 **2 个**：H1=(1,0,0,0,0,0,2,0) 与 (2,0,6)，H2=(1,0,1,0,0,0,1,0) 与 (2,4,2)。另行复核 **4 个已接受固定共轭**：L1、Q-star、S2、O1；这四个不冒充新证明数量。

## 4. 源合同、参数边界和严格下降

本包从固定 pin 读取 21 个源文件。`verification.json` 的 `pinned_sources` 逐项保存 SHA-256 和真实 `git show` argv；`old_positive_contracts` 保存 32 个具体合同/特化、节号、完整元组、值、域和实际文字锚点。69 个具体合同调用分别记录来源域、参数映射及最小调用参数。关键核对如下。

| 合同来源与精确节 | 使用及边界核对 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` §§1–2 | 完整 E/N 编码及三类合法操作；只能裁前导零。 |
| `CRIM4_Q_D4_U1_OBSTRUCTION.md` §2 实际基例表、§3 (2)(3) | L1=(1,0,0,0,0,1,1)=1 为实际固定基例；R3=(1,0,0,0,c,0)=2、R4=(1,0,0,0,0,c,0)=1 均允许正偶 c，故 R3(2) 合法。 |
| `CRIM4_Q_D4_U2_OBSTRUCTION.md` §2 (3) | E=(1,0,0,0,1,t)=2，正奇 t；使用 t=d 或 d+2，最小 3 或 5。 |
| Four=`CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` Part III Inputs | Hook (1,0^k,t) 的正值 3 只在 k+t 偶使用；本次 (k,t)=(5,d),(4,d+1)，宽、高均>1。 |
| Four Part II §2 (2.2) | (1,0,0,1,t)=1，正奇 t；本次 t=d>=3。 |
| `CRIM4_Q_D4_CGAP_OBSTRUCTION.md` §3 (6)；`CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md` §2 (2) | (1,1,0,0,0,t)=2 的奇域确实含 t=1；偶族在 c>=2 等于 1。固定 E2 的调用分别在真实 1 和 2。 |
| `CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md` §2 (3) | Q-star=(1,0,1,0,0)=2 是实际固定 drop 目标，实际共轭为 (3,2)。 |
| S2=`CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` §2.4 | (t,2)=2，奇 t>=3；D3 支持使用 t=d，Q-star 固定复核使用 t=3。 |
| `CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md` §3 (3) | (1,0,0,0,0,c,2)=1，偶 c>=2；本次使用 c=d+1>=4。 |
| `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` Theorem 4 | (a,1^q,0^k,1)=2 要求 a>=3、k>=1、q>=0、a+k 奇；中央 T 的实际调用是 a=c>=4 偶、q=0、k=1。未在 c=2 使用。 |
| Four Part I §7；`CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md` §3.6 | CF=(1,1,0,0,c,0,1)=2 的参数族只用于 c>=4 偶；实际 CF2=(1,1,0,0,2,0,1)=2 独立调用。 |
| `CRIM4_Q_O_EVEN_GAP_REPLY.md` §2.1 (3) | (1,0,1,0,0,0,c)=2 仅用于 c>=4；c=2 使用本轮固定 E2 完整 mex。 |
| `CRIM4_Q_O_M67_EVEN_REPLY.md` §2 (2)；`CRIM4_Q_O_D8_THREE_ZERO_REPLY.md` §2 | (2,0,0,0,c,0,0)=1 的一般公式 c>=4；真实 S2=(2,0,0,0,2,0,0)=1 取自独立旧固定共轭 (3,0,4,0)。没有越域扩展。 |
| Four Part I §2；`CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md` §3.1 | H1 共轭目标 (2,0,6)=2；H2 共轭目标 (2,4,2)=2。调用参数 6、4 均在偶数>=2 的域内。 |
| Four Part I §6，Part III §2 (2.3) 及 A_c 段 | (1,1,0,t) 的奇偶值 2/1；(1,0,c,0)=2、(1,0,0,c,0)=1 在正偶域成立。实际 c>=4，c-1>=3。 |
| `CRIM4_Q_LEFT_ZERO_C_REPLY.md` §2 (3) | (1,0,1,0,t,0)=2 只在奇 t>=3；Even zero 使用 t=c-1，最小恰为 3。 |
| S2 §3 (3.1) 及 q=0 base 前的终端递减见证 | (1,1,c,0,1)=2 与 (1,1,c,0,0)=1，偶 c>=4、q=0、k=1；保留完整 (1,1) 前缀与两个终零，不引申任意 OAE 正值保持。 |
| `CRIM4_Q_O_M12_RIGHT_SUPPORT.md` §2 (4)；S2 §2.1 (2.1) | (2,0,0,1,d,0,0)=1，奇 d>=3；(1,d,0)=3，正奇 d。本次支持调用均 d>=3。 |
| `CRIM4_Q_D4_O_TWO_REDUCTION.md` §§2,5–6；Q reduction §35.3 | 旧完整 O 表、真实 O1=2、中央 D7 到 O_(d-2) 的边，以及当前残余 D2/M89 和原父计数。 |

L 的归纳从实际 L1 起，奇 d>=3 的中央回复 D7 到 L_(d-2)，参数秩 (d-1)/2 严格减一，首次恰达 L1。K 无 K1 假设，无归纳。

中央 T 的基例在真实 c=2 完整表上核对：零由 drop 给出，一由 Z2 给出，另六行分别用 R3(2)、H1、H2、CF2、CF2、E2 排除二。其一般步骤 c>=4 只在中央回复调用 T_(c-2)，秩 (c-2)/2 严格减一；没有 T0 调用。主 C 在 d=3 的两个中央支持调用都恰为已证明的 T2。

## 5. 依赖图与主结论的量词

独立构造的依赖图无环。正值证明可按以下顺序组织：

1. 旧合同；分别证明 L、固定 E2、Z、H1/H2、J0、Jterminal2、N-even、T-even、T1。
2. L 支持 K 和 J4；N-even/T-even 支持 P-even；Z/E2/H1/H2 与严格归纳支持 T-central。
3. 主 C 调用 K、T-central、P-even、T1、J0、J4，以及旧 CF。主稿四份直接伴稿的 SHA-256 均核对；J4→L 的间接依赖也核对。
4. A --D8--> C 排除 A 的值二；O --D2--> A 标识恰当的局部义务。

独立 D3-obstruction 的 Jterminal2 没有进入主 C 的依赖图。

旧 Q §35.3 的两项全域非中央残余实际是 D2、M89。本次只移除 D2。令

`B_d=(1,1,1,0,0,1,d-1,1,1)`，

`V_d=(1,1,1,0,0,1,d,2)`。

对任一固定奇 d>=3，准确结论仍为

`G(O_d)=2 iff [G(B_d)!=2 and G(V_d)!=2]`。

在 d=3，真实 B3 --D7--> O1=2 消去中央条件；更大 d 不能无条件借用未证明的 O_(d-2)=2。对全域则有条件等价：所有奇 d>=3 的 O_d=2，当且仅当所有奇 d>=3 的 V_d!=2。反向方向在假定整域 V 排除后，从实际 O1 起严格归纳；这没有证明等价式的任一侧。

原父 X_d(6,2) 仍为奇 d>=5 的 13/18，未闭合 D3,D4,D5,M23,M45；d=3 另有 D7，仍为 12/18。没有得到 O3 或其他 d>=3 的 O 等式、原 D4、原父等式、一般 Q=3 或 staircase 公式。

## 6. 真实执行、失败保留和复现

| 记录 | 内容 | 实际 exit | 结果 |
|---|---|---:|---|
| `runs/001_intake/` | 五份初始数学稿及 pin 源读取、hash 核验 | 0 | 保留实际输入、脚本快照、UTC、argv 与流。 |
| `runs/002_main_intake/` | 原主稿 `4fa…` 加入的六稿 intake | 0 | 原主稿另存完整字节；此历史记录不改写成新稿结果。 |
| `runs/003_independent_math/` | 首次独立完整数学程序 | 1 | 14 张表、13 个 mex 已逐项完成后，在额外旧 S2 共轭核对的文字锚点处停止。下面说明原因。 |
| `runs/004_independent_math/` | 修正文献文字锚点及范围检索后完整运行 | 0 | 六份最终冻结稿、全部合同/边界/共轭/依赖和精确范围检查完成。 |

003 的真实失败为 `ThreeZeroTerminalOne` 的旧文字锚点缺失。本 Verifier 最初为 Four Part I §4.1 预设了原文不存在的合并句 `G(3,0,c,0)=1 for even c>=2`。该节实际先声明偶 c>=2，再在 U 的终端递减段写明 `(3,0,c,0) of SG 1`。修正为该实际段落的字面锚点；没有修改数学输入、删除失败、补写旧 stdout，或将失败标成通过。003 的 pre-execution source、traceback、stdout、stderr、exit 和 UTC 全部原样保留。

最终程序 `verify_od2.py` SHA-256：

`554b2f4e903690ea00d36774c89787564129066c43a33e3a7d3cc6b88975ea20`。

采集程序 `record_run.py` SHA-256：

`1c4aa2f835be81a5a9173727e8bd59eabcbdf163605fe37402185eada1967c25`。

004 的 `script_sha256_before == script_sha256_after`，等于上述最终程序 hash。其 UTC 起止为 `2026-11-30T23:08:34.620616+00:00` 与 `2026-11-30T23:08:34.790650+00:00`，实际 exit 0，stderr 为空。

完整结果文件 `runs/004_independent_math/results/verification.json` SHA-256：

`ce1af98a34d89941591858e6025defc7106dd39808f291c0bb569a3f1905d38e`。

最终装配复跑只改 CLI 路径，不改脚本字节。采集目录必须不存在；`--output-dir` 也不能含已有 `verification.json`。在当前 workspace 中可用：

```bash
python /workspace/scratch/41e6a1a96562/verifier_od2/record_run.py /workspace/scratch/41e6a1a96562/od2_publication_replay -- /workspace/scratch/41e6a1a96562/verifier_od2/verify_od2.py --repo /workspace/scratch/41e6a1a96562/open-math-research --proof-dir /workspace/scratch/41e6a1a96562/open-math-research/research --output-dir /workspace/scratch/41e6a1a96562/od2_publication_replay/results
```

`SHA256SUMS.txt` 覆盖本独立包内全部其余普通文件，包括报告、当前脚本、所有执行前快照、真实失败记录、最终输出、旧合同和冻结输入；不包含自身，以避免循环 hash。其 hash 与覆盖数由封存命令实际输出并单独交接。

## 7. 导航与发布状态单列

本包核验的是固定 pin 和六份冻结数学稿的正确性及范围。没有以文件导航更新、PR 描述、页面当前内容或作者 PASS 作为数学接受依据。当前研究仓库工作树的导航更新不在本包接受声明内。

发布方可在本包保持字节不变的前提下完成装配，再将同字节复跑、导航检查、最终发布输入绑定写入独立的 publication checks。本报告本身不宣布仓库已发布、PR 已更新或任何更大的数学目标已完成。
