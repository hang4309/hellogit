# 父块恢复证明：发布绑定附录

审阅者：`/root/round2_review_block`。日期：2026-12-01 UTC。

**结论：既有接受报告可绑定到本次发布稿。没有数学正文变更，发布状态没有超出已接受范围。** 另有一项 P2 发布资料缺项：审计 README 的链接目标在检查时尚不存在，见下文；不影响数学接受结论。本附录仅核查版本绑定，不是重新研究或扩大审查范围。

## 哈希核对

先计算并核对哈希，随后才比较文本：

| 文件 | SHA256 |
| --- | --- |
| `research/NARAYANAN_01_BLOCK_RECOVERY.md` | `0807694c79c71ffac0ab21ea8eb7234b42fe07c1d8db8366b57c4773d7c17e08` |
| `audit/narayanan01/round2/frozen/block_recovery.author.md` | `ae463c30741fa49f427baeae58511419ffd51591ebc3c64eac58957e5e3ea563` |
| `audit/narayanan01/round2/review_block/REVIEW.md` | `b0554587487a5012fcf200c3a8543e64e98be853f198d34475f4d5404a09486c` |
| `audit/narayanan01/round2/review_block/independent_checks.py` | `3ef9e55144ec4bc303bd81a13601b847be2ea518a1919b0b661258509c526ba6` |
| `audit/narayanan01/round2/review_block/run.log` | `c1a202456a6f68a12acf8440d522cae08343b905a2aff318c4677a3715b6712f` |

发布稿匹配委托给定的哈希；冻结原稿匹配此前实际审阅版本；复制入仓库的报告、独立程序和日志均匹配本审阅者原产物哈希。

## 差异核查

直接对冻结原稿和发布稿执行 `diff -u`，只观察到两个差异区块：

1. 标题和状态段更新，增加审计链接、先前轮次引用及基线恒等式链接。
2. 末尾作者脚本及结果文件的原裸文件名改为同仓库相对链接。

另以字节比较确认，从 `## Result` 到 `## Targeted checks and boundary review` 之前的全部数学正文完全相同。其后的边界说明也没有文本变化；仅上述脚本和结果路径改变。

**P2／发布资料缺项：** 四个相对链接中，`../audit/narayanan01/round2/README.md` 在本次检查时尚不存在；基线恒等式文件、作者脚本及作者结果文件三个目标均存在。应在发布前生成该 README。这是资料路径完整性问题，不是证明内容或接受范围问题；已通知整合者。

发布状态称其为任意顶点数的完整**部分**数学证明，并把 reviewer 结论限定为“在所述范围内未发现 P0/P1”，同时明确非全图证明、未 Lean 形式化、不主张原创性。这与原接受报告一致。支持范围仍严格限定为：补图的每个块为二分图或单个简单奇环；diamond、K4 以及一般非二分块内的奇环重叠不因发布而取得接受。

本附录没有重跑或重新认可作者测试，没有审查另两份发布文件或新 K4 稿，也没有核定新颖性或一般 Narayanan 命题。本审阅者未修改仓库文件。
