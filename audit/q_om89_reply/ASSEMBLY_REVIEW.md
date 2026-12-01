# O-M89 最终装配窄审查

## 决定

**ACCEPT 当前已装配内容。未发现实际 P0/P1 阻塞；无需重开数学审查或追加程序执行。**

审查仓库：`/workspace/scratch/41e6a1a96562/open-math-research`。固定旧输入为 `714b1451054e5e84dd2c3aa5712091d54ca929b8`。

本次仅核对最终审计入口、接受门禁、README、冻结字节、原 manifest、已经发生的执行回执和有限链接集合。Reviewer 自己的数学报告与导航报告均已在读取 fresh 报告之前冻结；此次读取 fresh 报告仅为装配核对，没有重新检查数学，没有读取其程序实现或重跑程序，也没有读取作者检查结果。未修改仓库或远端。

全局 `audit/q_om89_reply/SHA256SUMS.txt` 在本审查时尚待生成，是所检审计入口/README 链接中唯一计划目标。生成并核对全局清单仍是发布装配最后一步。本报告不宣称 O-M89 已创建提交、更新分支或远端回读成功。

## 1. 当前审查入口的精确身份

以下 SHA-256 为本次实际读取字节：

| 路径（仓库相对） | SHA-256 |
|---|---|
| audit/CRIM4_Q_O_M89_REVIEW.md | df42fb9dcb269a0c51177a7ef0ec8ba04d21903438fb39742eb516a4f5a00da7 |
| audit/q_om89_reply/acceptance_gate.json | 847645b48d3ecab7bc351ebab94c211dade219715ba4ccec492d1a3eab2e1ed2 |
| audit/q_om89_reply/README.md | ea9526b5cf3f917b97e0fecf0c66f4f54ddc5e64c95304c8f7cc153035532bfa |
| audit/q_om89_reply/reviewer/MATH_SHA256SUMS.txt | 3bdbab6755ed1d7095ebcde3d29e3105b3d3a80ceb7d2fb6424bc083baaedc9f |
| audit/q_om89_reply/verifier/MANIFEST.sha256 | d08963ddcf707879d941d201c528940691fd7f882260d35ff93a8dce5b6c6e0e |
| audit/q_om89_reply/verifier/VERIFICATION_REPORT.md | 627d8fd7aa89375b66cbad8cbae3ac5ac940eea35ea115bb2a90a29ce16fd4ae |
| audit/q_om89_reply/publication_replay/execution.json | a7f95ecc74407c8b2bfaa52c96b885e12fea203edbe5c22e535d49c11cca941d |
| audit/q_om89_reply/recovery/OD2_RECOVERY_REVIEW.md | cc92fa5be31f908c82ff9f953d112d7709ae71fc11c0d652ce88113e0d7122c3 |
| audit/q_om89_reply/recovery/od2_postpublication_confirmation.json | 7b348019de89e02a7403fb06e4339a4f554a81d29af354bd224118a641738286 |

## 2. 冻结数学与导航已原样装入

逐项重算实际文件的 byte count 和 SHA-256，与接受门禁及先前冻结身份比较，全部一致：

| 仓库路径 | Bytes | SHA-256 |
|---|---:|---|
| research/CRIM4_Q_O_M89_FIXED_ENDPOINTS.md | 5369 | e9950546eed561a6ff9838c2d78a4953838003666ec15dc7029f351d50e3ae8b |
| research/CRIM4_Q_O_M89_EVEN_SUPPORT.md | 12760 | c8a7961843868d179741bf0babf7267cf0da5e8b30c50125defb3a97b8918be0 |
| research/CRIM4_Q_O_M89_REPLY_TWO.md | 19517 | e1226d68188656651ff6f6c11dfb147c45410340b1533a86d041a72cecfe210c |
| HANDOFF.md | 31560 | a2da35a419ae4ca6f5f06887ece9cc33a78ab4d3c3c0d94f6c71e7782416411c |
| research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md | 16350 | 1e5a9169c98385088cdedf651f6a9f82e7c06cad54f5d8545f980c4783f3f467 |
| research/CRIM4_Q_D4_O_TWO_REDUCTION.md | 26582 | 5c86682ea0ab5c12b884b858e981e4e3fc378772f1f30ba9f290cc9862925f8e |
| research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md | 170213 | ad7e3bbffedcf92abb2fdb7be92fbe1bdf2e857aef3511c289d1fe28b16b669a |
| research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md | 7547 | 75a0fd27aed04f1a5e29475d3c447eb7737306546963f5161821dfd39c3730e2 |

Reviewer manifest 与 `/workspace/scratch/bd9537b63cd9/om89_review/MATH_SHA256SUMS.txt` 原字节一致，所列 8 项均校验通过。Fresh manifest 与 `/workspace/scratch/bd9537b63cd9/om89_fresh/MANIFEST.sha256` 原字节一致，所列 10 项均校验通过。两份 manifest 均保留原相对路径语义；在各自包目录运行 `sha256sum -c MATH_SHA256SUMS.txt` 或 `sha256sum -c MANIFEST.sha256` 可复核这些结果。

装入后的 Reviewer 数学报告仍为 `9cf345613c594f91697e3608151b3f4ca21a394b2db8e6b381b113fd6e508513`，独立导航报告仍为 `75474571cdc0c4f8d061efecb88c2427bebf171463cf8b039ca5433cc40ed5e2`，导航 manifest 仍为 `19eba27a9fee79073dfdbd1a12250f93a93157667b7b4c584ead98ba77a85ab1`。导航报告没有被纳入数学 manifest，接受边界没有因装配发生变化。

## 3. Fresh 接受和复放证据

Fresh 报告实际给出 PASS，绑定同三稿、同固定旧输入和最终 run_02。原包 manifest 验证通过，其最终脚本 SHA-256 为 `a311aa5924810684c0e59ecfb55a564c92c9f79aec085b43892c290f4a933757`，最终结果 SHA-256 为 `27a8f31131357c1c81029fd2fd6fdce67229ece5e551dd2dc02d60ac1066b8c1`。

最终路径复放的已有执行回执记录 exit 0、前后脚本哈希相同。实际归档 stderr 为零字节；stdout 与 accepted run_02.stdout 字节一致；results/verification.json 与原包 verification.json 字节一致。各文件重算哈希均与执行回执和 acceptance_gate 一致。本次只核对已有事实，没有再次执行脚本。

run_01 未保留其当时脚本字节的限制在 fresh 原报告、汇总审计和 README 中均明确披露；未把最终脚本或最终结果追溯归属于 run_01。最终路径复放也没有被计为第三个独立数学审查。

## 4. 链接、计数与未证明范围

导航审查所列五个预定目标现在全部实际存在：三份数学稿、汇总审计，以及明确未接受的 `audit/q_om89_reply/author/next_d3/CRIM4_Q_ORIGINAL_D3_MINIMAL_NEXT.md`。探索文件的当前 SHA-256 为 `74a0d20764f396bfab07633c219822a611821fb19abb8f75055b96da04483fa7`；此次只核对其安装，不接受其数学主张。

汇总审计与 README 的相对 Markdown 链接全部解析到实际文件，唯一例外是约定在本审查完成后生成的全局 SHA256SUMS。五份导航本身与已接受预览完全相同，因此此前已核对的锚点和旧正文保留结论仍适用。

汇总审计、gate、两个独立报告的已接受计数相符：7 张新表、73 个原始操作、56 个表内累计行、182 个仿射对加 30 个固定对、44 个 EE profiles 加 12 个固定词、6 个直接 mex、29 个指定回复/应用/上下文边。继承的 O 表、原父表和作者下一 D3 探索不混入新增计数。

O=2、原父 D4/D5 两个新增闭合、奇 d>=5 的 15/18 与 d=3 的 14/18 均表述准确。剩余 D3/M23/M45 及 d=3 的 D7 保持开放；未赋予 V 精确值，未宣称原父等式、X5(6,2)=2、一般 Q=3、阶梯或 Lean 形式化。A 候选明确未接受。

## 5. 历史 finding 与本次发布措辞

历史恢复报告的 P1 是当时缺少真实 commit/ref/readback 的发布完成门禁。它仍按原字节保留，汇总审计明确指出该门禁后来已由 O-D2 的实际 714b 回执解决。对应回执的 commit、唯一父 ad41、remote HEAD 匹配、474 blobs / 7,520,131 bytes 回读一致均有明确字段；不存在把尚未解决的旧 finding 静默删去的问题。

历史 staging exit 2 的已披露 whitespace 限制、历史 HANDOFF 的两个缺失链接仍保留为历史状态，不被误说成新数学失败，也不被宣称本轮已经修复。

汇总审计开头明确本文件记录接受和准备，实际远端发布须在 expected-head 更新后由 readback 证明。gate 同样明确是 prepublication gate，expected_parent 为实际 714b，未预填本次 commit SHA；README 明确审查文件不是远端发布回执。旧 O-D2 的已发布事实与本次 O-M89 的待发布状态区分清楚。

本次窄审查到此完成。后续只需按既定装配步骤生成/核对全局清单并保留实际发布回执；本报告未增加新的数学或广泛测试门禁。
