# 数学研究核验摘要
## 2026 年 11 月 29 日（北京时间）

**结果：Miller–Nikolakopoulos–Srinivasan 论文中 Conjecture 4.2 的完整命题，已经获得实际编译通过的 Lean 证明。原创性与全球优先权仍未确认。**

设正整数 a,b 和整数 k 满足
`(a+2)/b + (b+2)/a = k`，其中除法按有理数解释。令
`T = 2(a+b)/gcd(a,b)^2`。本次机器核验覆盖：

| k | T 的可能值 | 达到这两个值的 (a,b) |
| --- | --- | --- |
| 3 | 1、5 | (4,4)、(4,6) |
| 4 | 2、3 | (2,2)、(2,4) |
| 6 | 4、8 | (1,1)、(1,3) |

从原始方程到归一化恒等式、gcd 互素性、T 的正性、Vieta 下降、
k 的分类、三个余数分支，以及原文的附加结论和六个构造，都已接入证明。
最终定理没有额外假设归一化方程、奇偶条件或 k 的分类。
独立的 Audit.lean 直接使用原始有理数表达式调用最终定理。

## 可核查证据

- 实际测试提交：`45d4267cf037dbed18a3b62f72c5bdcc9b6f708f`。
- [成功运行记录](https://github.com/hang4309/hellogit/actions/runs/46170355328)。
- `lake build Main` 与 `lake env lean Audit.lean` 均成功。
- Lean 4.36.0，Mathlib v4.36.0；依赖版本完整锁定。
- 四个最终定理的公理依赖都是
  `[propext, Classical.choice, Quot.sound]`；
  没有 `sorryAx` 或新增公理。
- [证明源码](Main.lean)、[英文核验报告](FORMALIZATION.md)、
  [独立审计](audit/full_statement/REVIEW.md)、
  [原创性复查](audit/priority/PRIORITY_REFRESH.md)。

## 结果边界

这确认的是形式化命题的正确性。独立 AI 审查另外核对了原文与形式化声明，
并检查实际 CI 日志；它不等同于人类同行评审。

截至本次有界检索，读到的原始论文版本仍将该命题列为猜想，
未找到独立的后续完整解答。原作者网页把原论文列为
《Fibonacci Quarterly》待发表文章。检索未发现先例不能证明不存在先例，
因此不宣布“全球首次解决”，也不把原论文的发表状态算作本成果的发表状态。

前两次完整构建失败的记录已保留；只有上述成功提交计入完整 Lean 核验。
成功后的代码保持冻结，后续只整理文档和审计证据。
