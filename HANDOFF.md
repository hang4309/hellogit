# CRIM 阶梯 Grundy 猜想：阶段收尾，暂停（2026-12-01，北京时间）

**状态：暂停，未解决。** 本段是当前入口，优先于下方全部历史记录；历史中的“继续只做 Q”、启动词和 Q→U→V→T 顺序均不再是执行指令。自动接力已暂停，不扩大有限表、不添分情况讨论、不切换模块。仅在用户明确要求时恢复。本次只更新 PR #5 的研究分支交接，不合并、不改 main、不改 PR Draft 状态。数学状态以已确认的 [e727e730](https://github.com/hang4309/open-math-research/commit/e727e730dff082aebbe8941ba16d16b429247efe) 为界。

## 已证明（含来源边界）

- **结构与零值分类。** [增量编码](research/CRIM4_COMPOSITION_GAME.md) 把合法操作化为减一、相邻合并和末项删除；[自动机归约](research/CRIM4_AUTOMATON_FAMILY_REDUCTION.md) 用既有公开 P/N 定理推出零间隔、双 2、单 3 各族的无界 P/N 分类。这里不主张公开自动机本身是原创，也不把非 P 读成某个精确正值。
- **正值局部结果。** 原父 `X_d(6,2)` 排二账本：奇 `d ≥ 5` 为 **15/18**，`d = 3` 为 **14/18**。[O 定理](research/CRIM4_Q_O_M89_REPLY_TWO.md) 证奇 `d ≥ 3` 的 `G(O_d) = 2`，闭合原父 D4、D5；较早独立结果按各自参数域保留。账本不是原父精确 SG 值。
- **D3 两条路线中可复用的结果。** [F 定理](research/CRIM4_Q_ORIGINAL_D3_A_D2_REPLY_TWO.md) 仍成立，不依赖 A=2；[终端 M12 支持](research/CRIM4_Q_ORIGINAL_D3_TERMINAL_M12_SUPPORT.md) 证明了 Z 有值一后继；[终端 D2 归约](research/CRIM4_Q_ORIGINAL_D3_TERMINAL_D2_ONE_REDUCTION.md) 只证明 `G(U_d) = 1` 当且仅当 J、E 均不取一，未证明该合取。此处 U 指局部后继，不是待攻的 U 模块。

## 未证明、计算证据与失败路线

- **未证明。** 原父 D3、M23、M45，且 `d = 3` 另有 D7；原父精确值、`X_5(6,2) = 2`、一般 Q 的精确值、其余 U/V/T 正值闭合和阶梯总猜想均未完成。Z=2 未证，上述 J/E 在已发布截止点都是开放条件。暂停前对话提到 J/E 支持候选，但未完成该轮复核或落库，不计作证明。
- **计算证据。** 历史 CI 中的有限核验只覆盖所列范围；不会推出无界正值公式。CRIM 尚未 Lean 形式化；仓库其他 Lean 目标的绿灯不是 CRIM 的形式证明。
- **失败路线。** [#18](https://github.com/hang4309/open-math-research/issues/18) 的有限计算线索已在 [A-M89 障碍证明](research/CRIM4_Q_ORIGINAL_D3_A_M89_OBSTRUCTION.md) 中升级为全域结论：奇 `d ≥ 3` 的 A 实际有值二后继 M89，故 `G(A_d) ≥ 3`，A=2 不能作为原父 D3 的回复。这不反驳 Q 或阶梯猜想，也不撤销 F=2。旧 [#16](https://github.com/hang4309/open-math-research/issues/16)/[#17](https://github.com/hang4309/open-math-research/issues/17) 指出的 R=2、H=1、L^M45=2 等旧候选按各自元组记载，维持退役；与同字母的新支撑族无关。[本轮审计与证据边界](audit/CRIM4_Q_ORIGINAL_D3_A_RETIREMENT_REVIEW.md)。

---

以下保留原 HANDOFF 作为**历史快照**。其中“当前”“下一步”和启动提示均已被上方暂停状态取代；其他研究线的历史交接保留。

# 当前断点：A=2 路线已被全域否定，回到原父 D3（2026-12-01，北京时间）

**新增严格结论：** 对所有奇 d>=3，A 的实际 M89 子

`V_d=(1,1,0,0,1,1,d,2)`

满足 **G(V_d)=2**。因此 `A_d=(1,1,0,0,1,1,d,1,1)` 的选项包含零、一、二，得到 **G(A_d)>=3**。A=2 作为原父 D3 的值二回复路线已否定，撤掉 A-D6 及其余 A 排二任务作为这条路线的下一步。

完整全域证明见 [A-M89 障碍](research/CRIM4_Q_ORIGINAL_D3_A_M89_OBSTRUCTION.md)，独立接受范围见 [审计入口](audit/CRIM4_Q_ORIGINAL_D3_A_RETIREMENT_REVIEW.md)。结论来自符号证明，不把 issue 的有限 SG 观察当作全域证据。

## 支持链、真实基例与保留结论

- 新 `R_t=(2,0,0,1,0,t)` 在奇 t>=3 上为一。实际 R3 共轭于旧 `(1,0,0,2,3,0)=1`；仅在奇 t>=5 展开归纳步，中央回复到 t-2>=3，不调用 R1。
- 新 `S_t=(1,1,0,0,1,1,t)` 在全部正奇 t 上为一。真实 S1 就是旧 Cgap 的实际值一基例；其中央归纳从 t=3 到该 S1。R 提供两条必要的一值回复。
- V 的完整表中六个孩子为零，drop 与 M78 分别是新 S_d、S_(d+2) 的值一孩子，其余四行有实际旧值二回复。因此 mex=2，无 V 自身参数归纳。

A 退役稿的三张必要完整表共 **35 原始操作、28 个表内不同后继、126 对仿射比较**；有 **26 个变量 EE 恒等式和 2 个固定子词**，不能写成 28 个 EE。另核 17 条指定边、一项新 R3 共轭和一项旧 S1 共轭复核。

旧 [A 条件归约](research/CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md) 的两个 iff 仍然成立，其右侧合取因 M89=2 而为假。旧 A>=2 加强为当前 A>=3。上一批 [F=2 与 A-D2 排二](research/CRIM4_Q_ORIGINAL_D3_A_D2_REPLY_TWO.md) 完全保留：独立 F 定理没有依赖 A=2。两份旧研究稿已有明确当前状态前言，原数学全文另以原字节保存，历史目标不再作为活跃任务。

**没有证明：** A=4、精确 Y=3、C2=1、A1=2。终端 D2 后继 U 的精确值也仍未定，见下文。这些数值没有从 issue 的有限观察一般化，也没有作为正值合同使用。

## 继续只做 Q：原父 D3 的另一实际回复

原父 D3 子仍是

`Y_d=(1,1,0,1,1,1,d,1,1)`，奇 d>=3。

其局部 D4 到 A 的旧路线已经失效。当前改查它的实际 **D9** 回复

`Z_d=(1,1,0,1,1,1,d,1,0)`。

新的具体目标是证明 G(Z_d)=2，这个目标尚未完成。已在独立的 [终端 M12 支持稿](research/CRIM4_Q_ORIGINAL_D3_TERMINAL_M12_SUPPORT.md) 证明

`B_d=(2,0,1,1,1,d,0)=1`，以及
`T_d=(2,0,1,1,1,d,1,0)=1`，奇 d>=3。

B 的完整表全部为零；T 除共同末删孩子外均为零，该例外有真实 D7 到 B=1。因此 Z 的实际 M12 选项是 T=1，提供一个已证的一值选项并完成该行排二。两表共 26 原始操作、22 个表内不同后继、111 对仿射比较、22 个 EE 恒等式、3 条指定边；没有纳入六候选选路表或 Z 的完整条件表。

对 Z 的实际 D2 子，第三份独立的 [D2 一值条件归约](research/CRIM4_Q_ORIGINAL_D3_TERMINAL_D2_ONE_REDUCTION.md) 继续推进到

`U_d=(1,0,0,1,1,1,d,1,0)`。

它先证明短支持 `H_d=(1,0,0,1,0,0,d,1,0)=1`（奇 d>=3），再从 U 的完整合法后继得到精确的逐点条件：

**G(U_d)=1 当且仅当 G(J_d)!=1 且 G(E_d)!=1**，其中

- `J_d=(1,0,0,2,1,d,1,0)`，是 U 的实际 M45 子；
- `E_d=(1,0,0,1,1,d+1,1,0)`，是 U 的实际 M67 子。

H 的八个不同后继中六个为零、两个有实际旧一值回复；U 的十二个不同后继中八个为零，D1/D5 两行也有实际一值回复，余下恰是 J/E。两表共 **28 原始操作、20 个表内不同后继、94 对仿射比较、20 个变量 EE 恒等式、5 条指定边**，无参数归纳或未证基例。

**J!=1 与 E!=1 都仍未证明。** 条件归约没有证明 U=1，也没有证明 U!=2，更没有证明 Z=2 或原父 D3 闭合。下一具体义务先查 J 的完整合法后继能否全域排一，E 保留为第二条件；这是一条尝试证明 U=1 的充分路线，不宣称排二只能经由 U=1。继续只做 Q 和原父 D3。不能把 issue 的小参数观察当作全域定理，也不能假设精确 Y=3。

本轮三稿的公开对象总数为 **7 张完整表、89 原始操作、70 个表内不同后继、331 对仿射比较、68 个变量 EE 恒等式和 2 个固定子词、25 条指定边、2 项固定共轭**。接受六个新精确正值族及一个条件归约；这些对象计数不等于原父新增闭合数。第一位 fresh Verifier 只核前两稿，第三稿由另一位 fresh Verifier 独立核验；两套程序各作一次最终路径复放，原始运行与复放分开保存。

原父账本仍为奇 d>=5 的 **15/18**、d=3 的 **14/18**，新增原父闭合数为零。原父未决仍为 D3、M23、M45，d=3 另有 D7。原父精确值、X5(6,2)=2、一般 Q、阶梯结论与 Lean 形式化均未证明。

## 外部证据与实际前次发布

本轮在 2026-12-01 **09:20:46（北京时间）** 实际核对：研究分支与 PR #5 HEAD 均为 [afde3ffa4f9a7a2ece4b8443ca409950665c5148](https://github.com/hang4309/open-math-research/commit/afde3ffa4f9a7a2ece4b8443ca409950665c5148)，PR Open/Draft/未合并；main 仍为 f82d7321cad795548e12c22adcfe503092250e91。上一批 F 发布的 49 个变更 blob / 609,502 bytes 已全部回读一致，其 [真实回执](audit/q_original_d3_a_retirement/provenance/u2_postpublication_confirmation.json) 随本轮保留。

新增 [Claude 审计 issue #18](https://github.com/hang4309/open-math-research/issues/18) 于 08:49:38（北京时间）创建，在上一批 08:42:04 外部检查之后。它明确把所报奇 d=3..21 的值标作有限计算。本轮从它提示的真实 M89 后继出发完成独立全域证明；没有运行该求解器。相关旧 #16/#17 无新增评论。个人邮箱可访问，查询仍只有此前已读的 #11 通知，没有新增审计邮件；GitHub 的新增 issue 不依赖邮箱通知才能发现。

保持 PR #5 Draft，不合并、不更新 base、不改 main。原始程序运行记录与独立审查保存于审计入口；本节不预填包含自身的新提交 SHA。以下 38,245 bytes 是 afde3ffa 的旧 HANDOFF 完整历史快照，其中 A=2 与 A-D6 的旧任务已被本节撤销。

---

<!-- 以下是 afde3ffa 的完整历史 HANDOFF，原字节保留。 -->

# 当前断点：A-D2 已关闭，A 剩八项点态条件（2026-12-01，北京时间）

本节记录 Q 内的一个新局部闭合。其完整证明和独立接受范围分别见 [A-D2 值二回复](research/CRIM4_Q_ORIGINAL_D3_A_D2_REPLY_TWO.md) 与 [审计入口](audit/CRIM4_Q_ORIGINAL_D3_A_D2_REVIEW.md)。原父 D3 仍未关闭；原父账本继续为奇 d>=5 的 **15/18**、d=3 的 **14/18**。

## 新已证结论与真实基例

对全部正奇数 d，短族

`F_d=(1,0,0,0,1,1,d,1)`

满足 **G(F_d)=2**。d>=3 的完整 F 表有 13 个原始操作、10 个不同后继；其中六个零子、两个由旧合同给出的值一子，其余两个分别由固定值二回复与严格下降归纳排除二。

实际 F1 的共轭是 `(1,1,1,1,4)`，由旧四左偶行定理在真实 c=4 得值二。F 的中央子 `(1,0,0,0,1,1,d-1,1)` 通过 D7 到 F_(d-2)，从 d=3 到真实 F1，归纳秩 (d-1)/2 每次下降一。F 的末删孩子再 drop 到旧 E(1)=(1,0,0,0,1,1)=2。新证明没有假设 F0，也没有把未证 A1 当作基例。

因此对奇 d>=3，A 的 D2 子

`U_d=(1,0,0,0,1,1,d,1,1)`

有实际 **drop 到 F_d=2**，故 U_d!=2，A-D2 关闭。这里的 A 仍为 `(1,1,0,0,1,1,d,1,1)`；这是其一个后继排二，没有指定 U 的精确值，也没有得到 A=2。

## 精确残余及下一步

在旧完整 A 表及新 U 排二下，对每个奇 d>=3，A_d=2 当且仅当下面八个后继全部避免二：

`D6, D7, D8, M12, M56, M67, M78, M89`。

全域 A=2 则等价于七个非中央族 D6、D8、M12、M56、M67、M78、M89 全域排二，加上实际固定边界

`C2=(1,1,0,0,1,1,2,1,1)!=2`。

这个 C2 属于 A 的中央条件，仍未证明；它不是 F 的偶中央子。旧 A1 仍只通过其共轭 I3 得到 >=2，未因新 F1 定理而变成精确值二。

**下一明确义务：** A 的 D6 子 `(1,1,0,0,1,0,d,1,1)` 在奇 d>=3 上避免二。该子尚未展开完整表或赋精确值。继续只做 Q，不开启其他模块。

原父未决仍为 D3、M23、M45，d=3 另有 D7；原父等式、X5(6,2)=2、一般 Q=3、阶梯公式与 Lean 形式化均未证明。不要把 A 内新增的一行闭合计成原父新增行。

## 实际前次发布与外部核对

上一批 A 九条件归约已实际发布为 [6154612f14970fc488489487e0212fc006cff3ec](https://github.com/hang4309/open-math-research/commit/6154612f14970fc488489487e0212fc006cff3ec)，唯一父提交为 O 定理的 ee122279；50 个变更 blob 全部回读一致。其 [真实确认记录](audit/q_original_d3_a_d2/provenance/d3_a_postpublication_confirmation.json) 随本轮保存。本节不预填包含它自己的新提交 SHA。

2026-12-01 08:42:04（北京时间）实际核对：研究分支与 PR #5 HEAD 均为 6154612f，PR Open/Draft/未合并；main 仍为 f82d7321cad795548e12c22adcfe503092250e91。Claude 相关 issue 仍为 #16/#17，未有新增评论；个人邮箱可访问，查询仍只有已读 #11 通知，没有新增 Q 审计邮件。

保持 PR #5 Draft，不合并、不更新 base、不改 main。本轮仅作数学与全域符号核验，未运行 SG 求值器、递归树、参数扫表或 CI。以下 34,909 bytes 旧 HANDOFF 全文作为历史快照保留，其 A-D2 下一步由本节 A-D6 覆盖。

---

<!-- 以下是 6154612f 的完整历史 HANDOFF，原字节保留。 -->

# 当前断点：原父 D3 的 A 候选，九项精确残余（2026-12-01，北京时间）

## 已实际发布的 O 定理

O-M89 三稿已提交并回读为
[`ee122279bf7c7bce1fcaefb3719df269100e0562`](https://github.com/hang4309/open-math-research/commit/ee122279bf7c7bce1fcaefb3719df269100e0562)，唯一父提交是已恢复的 O-D2 `714b1451054e5e84dd2c3aa5712091d54ca929b8`。全部 61 个变更 blob（1,004,564 bytes）与准备记录一致；HANDOFF、主稿和审计入口也逐字节回读一致。实际回执保存在本轮证据包的 [O 发布确认](audit/q_original_d3_a/provenance/om89_postpublication_confirmation.json)。这是真实已发生的前一提交，不是对本节未来提交 SHA 的预填。

**已证明：** 对所有奇 d>=3，O_d=(1,1,1,0,0,1,d,1,1) 的值为二；原父 D4、D5 已关闭。原父 X_d(6,2) 仍为奇 d>=5 的 **15/18**，d=3 的 **14/18**。一般域剩 D3、M23、M45；d=3 额外剩 D7。原父精确值、X5(6,2)=2、一般 Q=3、阶梯结论与 Lean 形式化仍未证明。

## 本轮 A 条件归约的接受边界

从原父 D3 子

`Y_d=(1,1,0,1,1,1,d,1,1)`

的实际局部 D4 到达

`A_d=(1,1,0,0,1,1,d,1,1)`，奇 d>=3。

完整一步表及两个精确条件等价见 [A 归约稿](research/CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md)，接受范围与原始记录见 [独立审查入口](audit/CRIM4_Q_ORIGINAL_D3_A_REVIEW.md)。A 的 16 个原始操作给出 14 个不同后继，唯一重复组是 M23=M34=M45。D1/drop 为零，D9 的精确 OAE 终端为一，D5 和共同零合并子各有合法值二回复。因此 A>=2，而 A=2 仍需以下九个子全部避免二：

`D2, D6, D7, D8, M12, M56, M67, M78, M89`。

全域目标“所有奇 d>=3 均有 A_d=2”等价于：八个非中央行 D2、D6、D8、M12、M56、M67、M78、M89 在整个域上避免二，并且实际固定中央边界

`C2=(1,1,0,0,1,1,2,1,1)`

避免二。对 d>=5，中央子通过真实 D7 到 A_(d-2)，归纳从 A3 开始；A3 的中央条件就是 C2，未用未证明的 A1=2。

**边界警示：** 实际 A1 共轭于 X3(5,1)=(1,1,1,1,1,3,1)。它是旧五左 I3，旧合同只给出 I3>=2 及条件归约，不能替换成 O1 的 X3(4,2) 基例。本轮不解决 I3，也不展开其四项旧残差。

**下一具体义务：** 先处理 A 的 D2 子 `(1,0,0,0,1,1,d,1,1)` 避免二，寻找一个合法的已证值二回复或完整的其他排二证明。它没有被指定精确值，也尚未展开子表。A=2 和原父 D3 都仍开放，本轮条件归约不增加原父闭合数。

## 外部状态及继续约束

截至 2026-12-01 08:21:12（北京时间），GitHub 最新相关 Claude 审计仍是 #16/#17，二者没有新增评论；其指出的错误旧路线已退出当前证明。个人 Gmail 可访问且已检查，重复查询仍只返回此前已读的 #11 通知，没有新增 Q 审计邮件。当前轮未执行 SG 求值、递归树、参数扫表或 CI。此前旧 CI 不作为本轮证明凭据。

继续仅在 Q 工作。PR #5 保持 Open/Draft，不合并、不更新 base、不改 main；前次实际回读 main 为 `f82d7321cad795548e12c22adcfe503092250e91`。下面原 HANDOFF 的 31,560 bytes 全文保留为历史快照；其“下一步”由本节更细的 A-D2 义务覆盖。

---

<!-- 以下为 ee122279 的完整历史 HANDOFF，原字节保留。 -->

# Q 模块最新交接 — 2026-12-01（北京时间，UTC+8）

**本轮结论：O-M89 已由实际值二回复关闭；完成全部奇 d>=3 的 O_d=(1,1,1,0,0,1,d,1,1) 值二证明，并同时关闭原父 X_d(6,2) 的 D4、D5 两行。原父台账为 15/18（奇 d>=5）、14/18（d=3）。一般 Q 尚未完成，继续只攻 Q。**

## 1. 发布断点与远端约束

- 本窗起始实际远端为 ad41ccec394051a4014da064dd8f3180041d728f。上一窗只上传了 O-D2 的 tree，没有把 O-D2 接入研究分支。
- 六份 O-D2 冻结数学稿、独立接受记录和最终发布包经恢复审查后原样复用；O-D2 已实际发布为 [714b1451](https://github.com/hang4309/open-math-research/commit/714b1451054e5e84dd2c3aa5712091d54ca929b8)，唯一父提交为 ad41ccec。474 个变更 blob、HANDOFF、主证明和审计文件均已回读核对，没有重复发布已有提交。
- 当前研究分支仍为 `crim4-staircase-sg-20261129`，PR #5 保持 Open、Draft、未合并。main 保持 f82d7321cad795548e12c22adcfe503092250e91；不做基线同步。
- 本页不预填包含本页的新提交自己的 SHA。下一窗先核对远端 HEAD；实际发布回执另存，不能把创建意图当作成功。

## 2. 当前证明入口

| 用途 | 文件 |
|---|---|
| 最新数学范围与原父剩余义务 | [Q Section 38](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#38-the-o-m89-reply-closes-o-and-two-original-parent-rows-1-december-2026) |
| W=2、O-M89 排二、O 归纳、原父两行闭合 | [O-M89 主证明](research/CRIM4_Q_O_M89_REPLY_TWO.md) |
| 偶 c>=2 的 H=1、L=2 直接支持 | [偶支持](research/CRIM4_Q_O_M89_EVEN_SUPPORT.md) |
| 实际 Q2=2 与 R1=2 | [固定端点](research/CRIM4_Q_O_M89_FIXED_ENDPOINTS.md) |
| 独立接受范围与执行证据 | [本轮审计](audit/CRIM4_Q_O_M89_REVIEW.md) |
| 原父完整十八行 | [原父归约](research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md) |

三份数学稿保持冻结字节；其 author/draft 标记是冻结阶段身份。最终独立接受范围由本轮审计和精确哈希绑定，不由作者自查决定。所有短名字均限于本稿完整元组，不能与历史同名族混用。

## 3. 新证明的核心链

对奇 d>=3，W_d=(1,2,0,0,1,d,2) 的完整表有 12 个原始操作、10 个不同后继。D1 子为零，M12 子 S_d=(3,0,0,1,d,2) 为一；其他八行均有实际值二回复，因此 W_d 的完整 mex 为二。

中央行的实际回复为

`(1,2,0,0,1,d-1,2) --D5--> (1,2,0,0,0,d-1,2)=2`。

偶支持覆盖全部偶 c>=2。最小 d=3 用真实 c=2 证明：新固定 Q2=(2,0,0,2,2)=2、新固定 R1=(2,0,0,0,1,2)=2，以及旧定理已含的真实 (1,2,0,0,0,1,1)=2。旧 c>=4、t>=3 合同没有被越界使用。W 的证明不使用 W1、较小 W 或 O 的值。

O-M89 子 V_d=(1,1,1,0,0,1,d,2) 经实际 M23 到 W_d=2，故 V_d!=2。随后才从旧实际 O1=2 开始，按 n=(d-1)/2 归纳：中央子 B_d=(1,1,1,0,0,1,d-1,1,1) 经 D7 到 O_(d-2)=2，因此 B_d!=2。旧完整 O 表的两个剩余条件逐一满足，得全部奇 d>=3 的 O_d=2。

原父两个不同孩子分别为

| 原父操作 | 完整子局面 | 子局面的实际值二回复 |
|---|---|---|
| D4 | (1,1,1,0,1,1,d,1,1) | D5 到 O_d=2 |
| D5 | (1,1,1,1,0,1,d,1,1) | D4 到 O_d=2 |

所以本轮关闭两个原父义务。O 的局部闭合与原父的闭合分别计数。

## 4. 原父仍未解决的部分

| 参数域 | 已闭合 | 仍开放 |
|---|---:|---|
| 奇 d>=5 | 15/18 | D3、M23、M45 |
| d=3 | 14/18 | D3、D7、M23、M45 |

完整残差：D3=(1,1,0,1,1,1,d,1,1)，M23=(1,2,1,1,1,d,1,1)，M45=(1,1,1,2,1,d,1,1)；另保留 d=3 的原父 D7=(1,1,1,1,1,1,2,1,1)。目标都是证明不等于二，尚未关闭。

原父精确值、X5(6,2)=2、一般 Q=3、阶梯猜想均未证明。先前原父已完成的 M12、M34、D6、D8 和奇 d>=5 的 D7 保留原域；不把 d>=5 的结论外推到 d=3。

## 5. 审计与验证范围

已检查 GitHub issue 列表、PR #5 讨论和个人 Gmail。最新 Claude issue 仍为 #16/#17，没有新意见；其中 R=2、H=1、L^M45=2 的失败路线已在当前导航退役。个人邮箱可访问，重叠检索只见已知 #11 的 Lean comparator 建议，后续增量查询为空；本轮不切换到该任务。没有发送邮件或 GitHub 评论。

本轮三稿含七张新完整一步表、73 个原始操作、56 个表内累计行和六个新直接 mex。旧 O 表用于严格归纳，不重复算作新表；旧原父十八行表用于源识别，也不重算。独立 Reviewer 和空上下文 Verifier 检查完整操作、域、实际回复、依赖顺序及端点。证据是符号证明和窄结构复核，没有 SG 求值器、递归游戏树或数值参数扫表，没有声称 Lean 形式化。

最新已核实 CRIM CI 仍是旧提交 6316eec 的 [run 46291772192](https://github.com/hang4309/open-math-research/actions/runs/46291772192)。本批笔记发布跳过 CI；旧 CI 成功不证明本批数学稿。

## 6. 下一断点

只攻 Q，优先从原父 D3=(1,1,0,1,1,1,d,1,1) 的完整合法一步表继续，再处理 M23/M45，并保留 d=3 的 D7 例外。已证明 O=2 后不重开 O 的 D2、D8、M12、M89，也不重试旧失败的 Kshort/W/S/R/H/L^M45 路线。

可先核验作者续接候选 A_d=(1,1,0,0,1,1,d,1,1)，它是原父 D3 子的局部 D4 后继；A_d=2 尚未证明。[作者最小续接记录](audit/q_om89_reply/author/next_d3/CRIM4_Q_ORIGINAL_D3_MINIMAL_NEXT.md)属于探索，不在本轮三稿的独立接受范围，也不增加上述闭合计数。

下一窗提示：先读研究分支 HANDOFF.md；核对 PR #5 实际 HEAD、Claude Duet issue 与个人邮箱增量，邮箱不可访问则标未检查；确认本轮 O-M89/O 值二包是否已发布，避免重复提交。继续 Q 的原父三项全域残差及 d=3 单独边界。保持 PR #5 Draft，不合并、不改 main。

---

## 以下完整保留 714b1451 时的交接（历史快照）

以下全部旧文本保持原字节；其“当前”“下一步”等状态由本页最新部分明确覆盖。

---

# Q 模块最新交接 — 2026-12-01（UTC+8）

**本轮 O-D2 已完成。六份冻结数学稿的主结果是：C_d=(1,0,1,0,0,1,d,0,1) 在全部奇 d>=3 时恰为二；O 的局部 D2 子 A_d=(1,0,1,0,0,1,d,1,1) 经 D8 到 C_d，故 A_d!=2。这只关闭 O-local D2；全域非中央 O 排二义务只剩 M89。** 六稿已完成独立 Reviewer 与 fresh-context Verifier 的接受；实际接受范围以[本轮审计](audit/CRIM4_Q_O_D2_REVIEW.md)及 [acceptance_gate.json](audit/q_od2_reply/acceptance_gate.json) 为准。作者检查与本导航自身不替代独立接受。

这里 O_d=(1,1,1,0,0,1,d,1,1)。新值二回复 C_d 与旧中央子 (1,1,1,0,0,1,d-1,1,1) 是不同局面；本页把后者写成 B_d，旧文中仍保留其历史 C_d 名称。O=2、原父 D4、原父精确值、一般 Q=3 和阶梯公式仍未证明；继续只攻 Q。

## 1. 已核实的远端与审计断点

- 起始研究分支及 [PR #5](https://github.com/hang4309/open-math-research/pull/5) 的实际远端为 [ad41ccec](https://github.com/hang4309/open-math-research/commit/ad41ccec394051a4014da064dd8f3180041d728f)。上一轮 O-D8 值二回复包已经在该远端，不重复提交。
- 研究分支 crim4-staircase-sg-20261129；PR #5 保持 Open、Draft、未合并。不改 main、不合并、不作基线同步。
- 本轮发布前最终增量刷新已于 2026-12-01 07:09:48（UTC+8）完成：GitHub 的 17 条 issue/PR 记录相对 06:41:04 基线均无变化；Claude Duet #16/#17 的正文及评论无新增；个人 Gmail 可访问，GitHub 审计邮件重叠查询为零增量。14 次只读调用全部成功，邮箱状态为“已检查”。实际来源为 `od2_remote_prepublication.json`，SHA-256 `9aaa60b1fd3d44d95cfa298bcb0a54fcc370c975f63964417f1028d46cdebdeb`；归档定位见[本轮审计](audit/CRIM4_Q_O_D2_REVIEW.md)。
- 发布前刷新记录上述时点的远端状态；发布后远端回读仍须使用实际记录。本页不预填本次提交自己的 SHA，也不预先假定本包已上传；下一窗先核 PR #5 的实际 HEAD，再判断是否需要提交。

## 2. 当前入口

| 用途 | 文件 |
|---|---|
| 唯一非中央残差、点态与全域量词 | [Q Section 36](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#36-a-complete-value-two-reply-closes-the-local-o-d2-row-1-december-2026) |
| 新 C=2、A 经 D8 排二、O-local D2 闭合 | [主证明](research/CRIM4_Q_O_D2_REPLY_TWO.md) |
| L 的真实 d=1 基例、K=2、终端候选排除 | [短支持](research/CRIM4_Q_O_D2_SHORT_SUPPORT.md) |
| A 的 D3 候选失败与末尾 2 的 J_d | [D3 回复障碍](research/CRIM4_Q_O_D2_D3_REPLY_OBSTRUCTION.md) |
| 偶 T 从真实 T2 起归纳、固定 E2 与两个共轭 | [偶中央支持](research/CRIM4_Q_O_D2_EVEN_CENTRAL_SUPPORT.md) |
| 偶 P=2，关闭 C 的共同零合并子 | [偶零隙回复](research/CRIM4_Q_O_D2_EVEN_ZERO_REPLY.md) |
| T1=1、J0=2、末尾 0 的 J4=2 | [终端支持](research/CRIM4_Q_O_D2_C_TERMINAL_SUPPORTS.md) |
| 独立审查、fresh 验证、实际运行与冻结接受范围 | [本轮审计](audit/CRIM4_Q_O_D2_REVIEW.md)、[证据目录](audit/q_od2_reply/) |
| 原始完整 O 表、真实 O1 与中央回复 | [O 条件归约](research/CRIM4_Q_D4_O_TWO_REDUCTION.md) |
| 原父十八行台账 | [原父归约](research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md) |

六份数学稿保持冻结字节。短名只指所在稿的完整元组：D3 障碍稿的 J_d=(1,0,0,0,0,1,d,2) 与终端支持稿的 J4_d=(1,0,0,0,0,1,d,0) 不同，前者不是主 C 证明的输入。D3 候选障碍本身没有另关一条 O 义务。

## 3. 主 C 的完整 mex 与必要边界

C_d 的完整表有 14 个原始操作、10 个不同后继。drop 到 (1,0,1,0,0,1,d,0) 是 P0；D9 到 T1_d=(1,0,1,0,0,1,d,0,0)=1；其余八行各有实际值二回复，因此完整 mex 为二。回复从相应的 C 子出发，不能把两步 C -> 子 -> 值二目标当成 C 自己的值二选项。

关键支持的精确域如下：

| 完整局面 | 结果和端点 |
|---|---|
| L_d=(1,0,0,0,0,1,d) | 1，正奇 d>=1；实际 L1 正是旧 F4(1)=(1,0,0,0,0,1,1)=1，从真实基例严格下降归纳 |
| K_d=(1,0,1,0,0,1,d) | 2，奇 d>=3；不声称 K1 |
| Z_c=(1,0,1,0,0,0,c,0,0) | 1，偶 c>=2；c=2 使用已接受的实际旧 S2 输入 |
| T_c=(1,0,1,0,0,0,c,0,1) | 2，偶 c>=2；先证明实际 T2，再按 (c-2)/2 归纳 |
| E2=(1,0,1,0,0,0,2) | 2，单独六行固定证明，不是把旧偶 c>=4 的 E 定理代入 2 |
| P_c=(1,0,1,0,c,0,1) | 2，仅偶 c>=4；主证明调用 c=d+1>=4 |
| T1_d=(1,0,1,0,0,1,d,0,0) | 1，奇 d>=3 |
| J0_d=(1,0,0,1,d,0)、J4_d=(1,0,0,0,0,1,d,0) | 各为 2，奇 d>=3；J4 使用上述 L_d=1 |

实际 T2 使用 Z2=1、固定 E2=2、旧实际 CF2、R3(2)，以及两个真实值二共轭目标：

| T2 所需实际回复目标 | 实际共轭及旧值 |
|---|---|
| (1,0,0,0,0,0,2,0) | (2,0,6)=2 |
| (1,0,1,0,0,0,1,0) | (2,4,2)=2 |

两条共轭是边界词反转并交换 E/N 的真实等式，分别调用旧偶参数 6、4；不是移动零块的原则。T2 是同一完整 T 表的真实最小实例，不重复计作第四张表。主 C 的 d=3 两条中央回复调用的正是 T2；d+1 和其他 c>=4 合同保持各自下界。主 C 无较小 C 假设，也不预设 O=2。

## 4. 唯一全域非中央 O 义务与仍保留的中央条件

唯一尚未证明的非中央项是 O-M89：

$$V_d=(1,1,1,0,0,1,d,2),\qquad G(V_d)\ne2\quad(d\ge3\text{ 奇}).$$

一般固定奇 d>=3 仍须保留旧中央 B_d=(1,1,1,0,0,1,d-1,1,1)，故点态等价为

$$G(O_d)=2\iff\bigl(G(B_d)\ne2\ \text{且}\ G(V_d)\ne2\bigr).$$

一般有两项点态条件。d=3 时 B3 的实际 D7 回复到已证明的 O1=2，只剩 V3 一项；更大 d 只有先证明较小 O_(d-2)=2，才能用同一回复消去中央项。

以真实 O1 为基例、秩 n=(d-1)/2 严格下降，“全部奇 d>=3 上 O_d=2”等价于“全部奇 d>=3 上 V_d!=2”。这只是条件等价，两侧均未证明，不能据此宣布 O3 或其他 d>=3 的 O 已解。

原父 X_d(6,2) 的台账不变：奇 d>=5 为 13/18，D3、D4、D5、M23、M45 仍开；d=3 还保留原父 D7，故为 12/18。本轮只关 O-local D2，不关闭原父同号操作或原父 D4。

## 5. 证明对象计数与接受边界

| 数学稿 | 完整表 | 原始操作 | 表内累计行 | 仿射对 | 固定对 | EE 项 | 固定子词 | 完整 mex |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 短支持 | 2 | 21 | 14 | 43 | 0 | 12 | 2 | 2 |
| D3 候选障碍 | 2 | 26 | 18 | 73 | 0 | 18 | 0 | 1 |
| 偶中央支持 | 3 | 35 | 20 | 43 | 15 | 14 | 6 | 3 |
| 偶零隙回复 | 3 | 29 | 20 | 58 | 0 | 19 | 1 | 3 |
| 终端支持 | 3 | 33 | 20 | 58 | 0 | 20 | 0 | 3 |
| 主 C | 1 | 14 | 10 | 45 | 0 | 10 | 0 | 1 |
| 合计 | 14 | 158 | 102 | 320 | 15 | 93 | 9 | 13 |

另有两个新的固定共轭。102 是表内行数累计，335 对比较由 320 仿射对和 15 固定对组成；均非全局不同局面数或 SG 样本。D3 障碍的候选表没有精确 mex，不能把它计成第十四个 mex；实际 T2 不重复计数。旧 O1 和旧 S2 的已接受共轭不算本轮新共轭，未采用探索不计入。

独立 Reviewer 与 fresh-context Verifier 均已封存六稿 ACCEPT，P0/P1/P2 均为零；精确接受哈希与范围以本轮[审计记录](audit/CRIM4_Q_O_D2_REVIEW.md)及 [acceptance_gate.json](audit/q_od2_reply/acceptance_gate.json) 为准。作者检查与本导航自身不构成独立接受。没有运行 SG 求值器、递归树、数值参数扫表、旧数学 checker/证书或 CI，也不声称 Lean 形式化。

## 6. 下一断点

下一步只攻 Q 的 O-M89=(1,1,1,0,0,1,d,2)，从这个明确命名族的完整一步表继续。保留旧中央回复的真实前提；不重新打开已完成 O-D2、O-D8、O-M12，也不重试已否定的 Kshort/W/S/R/H/L^M45 路线。更早 O-M23/M67/D6/M78/D3 的闭合和原父既有成果继续保留，旧偶族 A/Y/K 的 c>=4 范围不外推。

下一窗短提示：先读研究分支 HANDOFF.md，再核 PR #5 实际 HEAD、GitHub（含 Claude Duet issues）及个人邮箱 GitHub 审计邮件；邮箱不可访问才标未检查。先确认本轮 O-D2 包是否已在远端，不假定已上传、不重复提交。继续唯一非中央残差 O-M89，不切模块。PR #5 保持 Draft，不合并、不改 main。

历史尾段从以下 marker 起原字节保留：17,004 字节，SHA-256
a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45。

---

## 以下完整保留原有总交接（历史快照）

原文来源：[main@f82d732/HANDOFF.md](https://github.com/hang4309/open-math-research/blob/f82d7321cad795548e12c22adcfe503092250e91/HANDOFF.md)。下方内容除修正 3 处反引号排版外逐字保留；其中“Current”“latest”“下一步”等措辞属于该旧快照，当前 Q 续接请以上文为准。

---

## Current live state — 30 November 2026 (UTC+8)

- Canonical repository: https://github.com/hang4309/open-math-research
- Current `main` head before this handoff refresh: `7872fb0b96208be63af4bac4bd038449e1f76a18`. Latest main Lean CI [run 46285903989](https://github.com/hang4309/open-math-research/actions/runs/46285903989) passed.
- Active research branch `crim4-staircase-sg-20261129` head: `9172061b1785705cc4b5d95355b536c7925c61a0`.
- Draft PR #5: open, Draft, unmerged. GitHub reports `mergeable=false` / `mergeable_state=dirty` against base SHA `719e5f86e362dec284885ec2377d2d35e4d380e6`; do not merge. It needs a separate base-sync/conflict-resolution pass before any future merge, and user approval is required.
- Latest completed CRIM finite-check CI [run 46286349753](https://github.com/hang4309/open-math-research/actions/runs/46286349753) passed at Q-note commit `8a30d5989fa347b06efb16dadc485fef5f6ae835`). It ran the C finite verifier, independent Python recursion, 17-state automaton transcription, exact odd one-domino base checker (totals 1, 3, 5), and Q total-five/cross-axis boundary checker. The one-domino checker assertion was corrected after the first run exposed an overly strong witness-key assertion; the failed development run [46286014849](https://github.com/hang4309/open-math-research/actions/runs/46286014849) is retained transparently.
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
- `Z_L(u,v,w)=(1^u,0,1^v,2,1^w)`, with `u>=1`;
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
2. Prove the `Q` family (single increment 4) first; finite data show SG 3 in all 72 T-child instances.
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


