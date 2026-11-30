# Q 模块最新交接 — 2026-11-30（北京时间，UTC+8）

**当前断点：已证明 G(X_d(4,4))=2，全部奇 d>=5；十八个不同后继全部排除 SG 2。**
两个左合并孩子到同一个 R 前缀 SG-2 目标；最后的右合并孩子改用中央 d 与后继 1 合并，
到短 E(0) 族。下一选定父局面是 X5(4,6)，其值尚未证明。

## 1. 固定版本与当前入口

- 研究分支：crim4-staircase-sg-20261129。
- [PR #5](https://github.com/hang4309/open-math-research/pull/5)：Open、Draft、未合并；不改 main，不同步基线。
- 本轮起点：[064d7b7](https://github.com/hang4309/open-math-research/commit/064d7b7d2f1e389a07e329b8e4357ba1e5895bed)。
- 本轮证明提交：[MATH_COMMIT_SHORT](https://github.com/hang4309/open-math-research/commit/MATH_COMMIT_SHA)；完整 SHA：MATH_COMMIT_SHA。
- 本交接另作后续提交；最新 HEAD 以读取 PR 为准。

| 用途 | 文件 |
|---|---|
| 当前结论与下一断点 | [Q 总笔记 Section 17](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#17-the-four-left-one-v4-theorem-is-closed-30-november-2026) |
| 两条底层替代回复 | [H/K 短引理](research/CRIM4_Q_R_SHORT_REPLACEMENTS.md) |
| 两个左合并的共同目标 | [R 前缀四个右 1](research/CRIM4_Q_R_FOUR_RIGHT_ONES.md) |
| A E(0)、M7,8 与完整 v=4 结论 | [v=4 闭合证明](research/CRIM4_Q_FOUR_LEFT_V4_CLOSURE.md) |
| 已更新的十八后继表 | [v=4 完整台账](research/CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md) |
| 独立审阅与实际符号核验 | [本轮审计](audit/CRIM4_Q_V4_CLOSURE_REVIEW.md) |
| 当前计划 | [正值证明计划](research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md#current-q-checkpoint-the-v4-theorem-is-closed) |

## 2. 本轮已证明的精确结果

记 R=(3,1)、A=(1,1,1,1)，X_d(a,b)=(1^a,d,1^b)，meld 为边界词连接。

| 族 | 精确参数域 | SG |
|---|---|---:|
| K_c=(3,0,c,3) | 偶 c>=2 | 2 |
| H_d=(3,0,d,2,1) | 奇 d>=3 | 2 |
| R meld(c,2,1) | 偶 c>=4 | 2 |
| R meld(d,2,0,1) | 奇 d>=5 | 2 |
| R meld(d,1,1,1,1) | 奇 d>=5 | 2 |
| A meld(c,2,1) | 偶 c>=4 | 2 |
| X_d(4,4) | 奇 d>=5 | 2 |

两个左合并孩子分别合并开头的 2、1 或 1、2，到共同目标 R meld(d,1^4)=2。
最后的 M7,8 孩子使用新的短回复：

$$
(1^4,d,1,2,1)\longrightarrow(1^4,d+1,2,1),
$$

合并的是中央 d 与紧邻的 1。目标中央参数 d+1 为偶数且至少 6，已在 A E(0) 的证明域内。
这关闭上一断点剩余三项；与既有十五项和 0、1 见证合并，完整 mex 等于 2。
先前选定的 G(3,1,5,1,1,1,1)=2 和 G(X5(4,4))=2 均已成立。

一步推论：偶 c>=4 时，X_c(5,4) 的左界合并到 X_(c+1)(4,4)=2，故
G(X_c(5,4))!=2。特别得到 Q(5,4) 排除 2；不指定其精确 SG 值。

## 3. 本轮证明边界与旧结果

H/K 的证明先闭合短基底与 K 的二步参数归纳，再证 H，不使用新的 R E/J/X 或 A E/X。
R 的完整十四后继证明只需要短 E(0)、短 J(0,0) 以及两个 terminal-two 值，
没有先证明整个 R 条带。A E(0) 的十四操作表以既有 v=2 为输入，再关闭 M7,8；
所证 v=4 从未作为其自身的前提。

参数域必须保留：v=4 仍要求奇 d>=5；A E(0) 覆盖偶 c>=4，其中 c=4 使用既有
X_3(4,2)=2 端点。这不把 v=4 下界降低到 d=3。R X 结论只有四个右 1，
A E 结论只有 p=0。不要按前缀相似性扩成一般 E/J/X 定理。

继续复用以下已证输入，不重做证明：

- [v=2 基础](research/CRIM4_Q_FOUR_LEFT_BASE_D3.md)：奇 d>=3 时 G(X_d(4,2))=2。
- [双零间隔族](research/CRIM4_Q_FOUR_LEFT_TWO_GAPS.md)：D/R/C/A 前缀，奇 d>=5，任意两个非负段长。
- [D/C X 条带](research/CRIM4_Q_DC_PREFIX_X_STRIPS.md)：奇 d>=5、偶 n>=4；C meld(d,1,1) 仍不取 2。
- [用户指定的 C_d 回复](research/CRIM4_Q_LEFT_ZERO_C_REPLY.md)：G(1,1,1,0,d,0,1)=2，奇 d>=3。
- [M6,7 直接回复](research/CRIM4_Q_V4_CENTRAL_MERGE_REPLY.md)：合并相邻 d 与 2 到旧 X_(d+2)(4,2)=2，无需 A-prefixed J。

较早的 A E_(d-1)(1) 候选和一般 A-prefixed J 仍未赋值；关闭本轮孩子不需要它们。
一般 OAE 正值保持不是输入。

## 4. 下一选定断点

只继续 Q。下一选定父局面为 X5(4,6)，先复用 v=2/v=4、零孩子和前缀结果，
找出剩余合并行再选最短的合法 SG-2 回复。不得把新 R 的 n=4 或 A E 的 p=0
擅自推广到这个新断点。

完整 u=4 条带、一般偶偶 X5、一般 Q 排二、精确 Q=3、阶梯结论，以及
偶 u>=6、v=0 的 SG-1 见证缺口仍开放。本轮没有声称解决其中任一一般命题。

## 5. 审计与外部状态

本轮复查 PR #5、公开 Claude issue 及已连接的个人 Gmail GitHub 通知。
最新公开审计仍为 [#15](https://github.com/hang4309/open-math-research/issues/15)，
其历史交接反引号问题已在研究分支修复。个人邮箱仍只有旧 run 46286014849 通知；
没有新增属实证明缺口，也没有访问工作邮箱或发送消息。

本轮新证明由作者、独立 Reviewer 与全新上下文 Verifier 分开承担。
核验覆盖新后继表、一步回复、任意长度 E 偶块的有限 DFA 闭合、最小参数和依赖顺序。
旧十八后继分类及既有十五项作为固定输入复用；没有 SG 递归、游戏树展开、参数扫表、
旧测试或 CI 重跑。审计中保留实际执行记录与原始摘要，终稿另绑定状态和链接变更。

Q Sections 15、16 及旧审计现明确属于历史断点；当前结论看 Section 17。
旧原始审阅文件、脚本和观察保持原字节。下方历史总交接也逐字节保留，摘要为
a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45。
提交使用 [skip ci]；PR #5 保持 Draft，不合并、不改 main。

## 6. 下一窗短提示

> 读 PR #5 最新 HANDOFF.md 和 Q Section 17，只继续 Q。
> v=4 已闭合：G(X_d(4,4))=2，奇 d>=5；R meld(d,1^4)=2 和 A meld(c,2,1)=2 的精确域见新三篇短证明。
> M7,8 使用中央 d 与后继 1 合并到 A E_(d+1)(0)=2；M6,7 继续用用户指出的 d 与 2 合并到旧 v=2 基例。
> 下一选定父局面 X5(4,6) 未证明；先复用已证结果找剩余合并行，不能假设一般 R 条带或一般 A E/J。
> 先核对新增公开审计和个人邮箱 GitHub 通知，不访问工作邮箱；只修属实缺口。
> 不重做旧证明、不跑 SG 扫表或旧测试、不全文搬运旧聊天。成果独立核验后提交现有研究分支。
> PR #5 保持 Draft，不合并、不改 main。

---


