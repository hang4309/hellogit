# 发布稿限量回读补记

日期：2026-12-01（UTC）。审阅者为原 join 审阅的同一新上下文实例；本补记不是新增数学审阅或形式化验证。

## 哈希绑定

已在读取差异前核对：

- 发布稿：open-math-research/research/NARAYANAN_01_JOIN_CLOSURE.md
  - SHA256：b8cca445e4a4f7aeeb2a2853840a42a66b2f06ab44455ac5fa1ee0bce5afda24
- 冻结原稿：open-math-research/audit/narayanan01/frozen/NARAYANAN_01_JOIN_CLOSURE.author.md
  - SHA256：b075d67342089e5994b1aa19cc6c472c53516a7e9be497000a664eb5aef23cf8
- 随附差异文件：open-math-research/audit/narayanan01/join_notation_clarification.diff
  - SHA256：6de0c00bee91275eab961c0903647c099e2e8a544eba708fad2bb1ada16ac729

发布稿及冻结原稿均与给定哈希一致。独立执行两文件的完整 `diff -u`，并与随附差异文件核对：正文唯一变化是在空图约定之后新增以下一行，无删除或其他修改。

> In scalar formulas below, write `D(G)=C(G)-H(G)`; the subset series `D_G` is defined separately in Section 1.

## 处置

**原报告的 P2 记号清晰度问题已处理。** 新增行明确区分标量缺陷与子集级数，没有改变原论证、假设或结论。

原报告 review.md（SHA256：b2c3e48d80ca18b5074ceb30e586552dd5f15fa9c94fee659adaf6aeef096ea8）的数学接受范围原样绑定到上述发布稿：接受所列局部命题及其明确使用域；一般图结论、一般图等号分类及新颖性仍不在接受范围内。本次仅做哈希与文本差异回读，没有新增数学测试，也没有重跑旧测试。
