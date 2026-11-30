# 发布入口逻辑补充验证：R 的值一见证集合删去 A

## 判词与有限范围

**接受 Q_SECTION_29.md §29.4 与 HANDOFF_PREFIX.md §4 的所列直接逻辑收缩。P0：0；P1：0；P2：0。**

此检查发生于两份数学判词分别封存以后：U1/U2 报告 SHA256 `f93c151977fa5ecc7df9842ab0a19177d24f0f90cad6acafdef33ce966867134`，Cgap 报告 SHA256 `abd5c02a9c8fd05650567649ff3cbd276d4cc42bdd2d12cf52da5d2aad9d32e8`。没有倒过来以入口稿支持这些数学判词。

本补充只核指定两个小节的推论和在那里列出的实际边；不认证入口全文、PLAN 内容、发布/合并/远端状态。域为旧完整 R 归约与新 A 下界共同的奇数 d>=3。没有重跑任何已完成的数学核验，也没有新增 SG 求值、游戏树、参数扫表或旧代码运行。

## 冻结交接绑定

三文件均先核完整 SHA256，再读取指定小节：

| 文件 | SHA256 | 本次内容读取范围 |
|---|---|---|
| Q_SECTION_29.md | a27b8a42343ac27f2b648634bad0a639296b4011407b7491dfc57def08482530 | §29.4 |
| HANDOFF_PREFIX.md | fd2b90ad2a2148346dfba1bd5dd16147a305963d4ebf632da800debd8af63c55 | §4 |
| PLAN_CURRENT.md | a959be3dc1d8cabedfa3cb2026a8cedbabfdaaf7b0f73a4d4e69c1d70bbbaebd | 只字节/哈希绑定，未做内容判词 |

抽出的两个精确小节分别为 `Q_SECTION_29_4_EXCERPT.md`（SHA256 `d3a6453f8c4b5681183458c4ff8060b439242cc5f4725124954025f4d6eda275`）与 `HANDOFF_SECTION_4_EXCERPT.md`（SHA256 `f2738c102701fb204de733ece8b0e1b29fda2d442ae1f7e3ddd9da544ed6ac74`）。

旧来源为冻结 `CRIM4_Q_ORIGINAL_D4_REDUCTION.md`，SHA256 `c0890f4f98208aaee82b2afd04bd9435401bd747928b0ea0aa153c17d5e7ed75`，§2 的完整表及 §3 的精确逻辑归约；只阅读其既有正文，不运行旧程序或报告。

## 精确推理

旧归约已经给出

`R=2 <=> Q AND (A=1 OR C^R=1 OR M^R=1 OR E^R=1 OR T=1)`，

其中 Q 是四个独立条件 `C^R!=2 AND M^R!=2 AND I!=2 AND E^R!=2`。这里旧表已确保零出现，已知 A!=2、T!=2、I!=1，其余零行也不能提供一或二。

本轮已证明 A>=3，因此 A=1 为假。把这一已证明命题代入原等价式，正好得到

`R=2 <=> Q AND (C^R=1 OR M^R=1 OR E^R=1 OR T=1)`。

这是一项等价式的逻辑代入，不引入新游戏值。Q 四项没有少掉任何一项；其中 I 的 no-two 仍然待证。新的 witness 条件也没有因 Q 而自动成立，仍须独立满足。

T 必须保留。旧合法边 `T --D1并首零裁剪--> (1,1,0,1,1,d)` 的目标是 2，只排除 T=2；没有理由排除 T=1。I 则相反：其旧实际 terminal-zero 回复的目标值 1，已排除 I=1，所以 I 本来就不在 one-witness 析取中。入口两稿准确区分这两种情况。

新名称没有混同两个短 gap：`C^R=(1,1,1,0,1,1,d-1,1)` 与本轮 `Cgap=(1,1,0,0,1,d,1)` 是不同 tuple。M^R、E^R、T 与旧 R 表的相应精确子项一致。

## HANDOFF §4 的其它相邻叙述

所列 A 的 M23→零、D2→Bgap=1、D4→Cgap=1、drop→旧值 2 已由前两份封存数学报告覆盖；当前只核它们被正确复用，未重复计算。它们给 A>=3，没有给 A=3。

`S_end=(1,1,0,1,1,d,1,1)` 的 drop 到 A，以及 `R=(1,1,1,0,1,1,d,1)` 的 D1 首零裁剪到 A，均为所写的实际边。既然目标 A>=3，这两条边不再是值一回复；也不能只凭这个未定的至少三目标值去排除 S_end 或 R 的值一/值二。两稿没有作这种越界推论。

若日后独立证明 R=2，旧 H 的实际 final deletion 到 R 可推出 H!=2。入口仅把它写成未完成的充分路线，没有宣称 R=2、H!=2 或原始 D4 已闭合。

## 真实记录与结论

`integration/capture_logic_inputs.py` 只作哈希绑定和指定小节截取；实际 `05_integration_capture` exit 0、stderr 空。实际源码 SHA256 `8541bd1c7df9a36ff46e57136b988d145ad935539754f01a9c43d1429a5af1ba`；stdout SHA256 `618d6fa774042c9d788a48347b4a75996741e6cf77d63e166fc72146f517e8e8`。此次无失败执行、无数学重跑。

**结论：A 可以从旧 R 的值一候选集合真正删除，四个 no-two 义务原样保留，T 仍在候选集合内，I 的旧 no-one 信息不解决 I 的 no-two 义务。两处指定入口文本准确表达了这些边界。**
