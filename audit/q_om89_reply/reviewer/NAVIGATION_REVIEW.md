# O-M89 导航预览独立审查

## 决定与边界

**ACCEPT：以下精确哈希对应的五份导航预览内容。新增未解决的 P0/P1/P2 缺口均为 0。**

这是导航内容接受，不是发布成功回执。预览中“已接受”“独立 Reviewer 和空上下文 Verifier 检查”等措辞，只有在独立 fresh-context Verifier 对同一三份冻结数学稿实际通过、接受记录落盘，并把所列预定链接目标装入最终发布树后，才可随发布生效。本审查没有读取该 Verifier 的程序或结果，也没有代替这一门禁。

审查身份为 Reviewer；作者修改预览，本审查未改数学正文、导航正文、仓库或 GitHub。只检查本轮新增导航区域、旧正文保留情况及本地已落盘的实际外部状态回执；未重跑数学验证、SG 求值、递归游戏树、参数扫表或 CI。

本文件与已经冻结的数学接受记录分离。`REVIEW_REPORT.md` 的 SHA-256 为 `9cf345613c594f91697e3608151b3f4ca21a394b2db8e6b381b113fd6e508513`；`MATH_SHA256SUMS.txt` 仍为 `3bdbab6755ed1d7095ebcde3d29e3105b3d3a80ceb7d2fb6424bc083baaedc9f`。本导航文件不进入该数学清单，也不改变其接受范围。

## 1. 精确输入

源合同 pin：`714b1451054e5e84dd2c3aa5712091d54ca929b8`。

预览目录：`/workspace/scratch/bd9537b63cd9/om89_navigation_preview/`。

`manifest.json` 的 SHA-256 为 `19eba27a9fee79073dfdbd1a12250f93a93157667b7b4c584ead98ba77a85ab1`。其 fixed_input、五份 byte count 和 SHA-256 均与实际文件一致：

| 文件 | Bytes | SHA-256 |
|---|---:|---|
| HANDOFF.md | 31560 | a2da35a419ae4ca6f5f06887ece9cc33a78ab4d3c3c0d94f6c71e7782416411c |
| research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md | 16350 | 1e5a9169c98385088cdedf651f6a9f82e7c06cad54f5d8545f980c4783f3f467 |
| research/CRIM4_Q_D4_O_TWO_REDUCTION.md | 26582 | 5c86682ea0ab5c12b884b858e981e4e3fc378772f1f30ba9f290cc9862925f8e |
| research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md | 170213 | ad7e3bbffedcf92abb2fdb7be92fbe1bdf2e857aef3511c289d1fe28b16b669a |
| research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md | 7547 | 75a0fd27aed04f1a5e29475d3c447eb7737306546963f5161821dfd39c3730e2 |

## 2. 旧正文保留

从本地仓库逐个 `git show 714b1451054e5e84dd2c3aa5712091d54ca929b8:<path>` 读取源字节，与预览进行直接 bytes 比较，结果全部一致：

| 保留区域 | Bytes | 区域 SHA-256 | 结果 |
|---|---:|---|---|
| 整份旧 HANDOFF，作为明确标注的历史快照后缀 | 25484 | 56381572fe6bb6939eb1390c00ee7a354efd35cb571a8f5d0787f43de2a18504 | 完整保留 |
| proof-plan 第一行标题后的全部旧 body，含旧 §7 的 proved ingredients 与 logic cautions | 13783 | f79fb441b6bb208e9a1f35030dd61ba9371c8ca323f43426e16b9c1ede2a7bd2 | 完整保留；随后追加 §8 |
| O 笔记第一行标题后的全部旧 body | 25193 | c05bfd0da182d1fdc2a2e6fa370b82ba48e0b9936d20679790e4c95c9520aa92 | 完整保留 |
| Q 笔记从 `## 1. Single-spike` 到旧文件末尾，覆盖 §1–37 | 166531 | 34e50af7eb157a8d2d13aadb912427d49f36503ea245cdd7fd7d2b1ff1e996cc | 完整保留；随后追加 §38 |
| 原父笔记从 `**Status:**` 到旧文件末尾 | 6239 | ebd65970fa43f16937a0878857ceb96028f2c4ccdec18cfb0457ba93ac60d02d | 完整保留 |

初版 proof-plan 替换旧 §7 会删除仍有价值的证明材料和逻辑告诫；Reviewer 指出后，作者已改为保留整个旧 body 并追加 §8。上表绑定修正后的最终预览，故该问题已解决，不是开放缺口。旧段落的历史“当前/下一步”由新顶部状态明确覆盖。

## 3. 数学状态与下一步导航

新增文字与已独立接受的三稿范围一致：

- W_d=(1,2,0,0,1,d,2)=2、V_d=(1,1,1,0,0,1,d,2)!=2 的域为奇 d>=3。W 的证明不假设 W1 或较小 W。
- 最小 d=3 的中央回复使用真实 c=2 支持：新 Q2、R1 与旧合同已包含的真实 M1；旧 c>=4、t>=3 合同没有外推。
- O_d=(1,1,1,0,0,1,d,1,1)=2 的归纳从旧实际 O1 开始；中央 B_d 经 D7 到 O_(d-2)，秩 (d-1)/2 严格下降。
- 原父 D4 子经局部 D5、原父 D5 子经局部 D4 分别到 O_d。这是两个不同源义务，因此原父增量为两行。
- 奇 d>=5 为 15/18，剩 D3、M23、M45；d=3 为 14/18，额外保留 D7。四个剩余完整元组均正确，未把一般域的 D7 结论外推到 d=3。
- 原父精确值、X5(6,2)=2、一般 Q=3 和阶梯结论继续开放。七张新表、73 个原始操作、56 个表内累计行、六个直接 mex 与数学接受范围一致；旧 O 表和原父表未重复算作新表。

新增下一步候选 A_d=(1,1,0,0,1,1,d,1,1) 确为原父 D3 子 (1,1,0,1,1,1,d,1,1) 的局部 D4 后继。导航明确说 A_d=2 未证明，所链接作者记录属于探索、不在三稿接受范围、不增加闭合计数。审查只核对这一字面一步关系及状态措辞，不接受候选值或探索稿的证明。

## 4. 新链接与发布边界

仅提取上述旧保留区域之外的新增 Markdown 链接，按各文件目录解析相对路径：共 28 处，其中 7 处目标及锚点已在当前预览/源仓库存在，2 处为已发生的外部 commit/CI 链接，19 处指向以下五个预定发布目标。新增区域没有其他缺失目标或错误锚点。

| 预定目标 | 发布时应有的身份 |
|---|---|
| research/CRIM4_Q_O_M89_FIXED_ENDPOINTS.md | 三稿之一；冻结哈希 e9950546eed561a6ff9838c2d78a4953838003666ec15dc7029f351d50e3ae8b |
| research/CRIM4_Q_O_M89_EVEN_SUPPORT.md | 三稿之一；冻结哈希 c8a7961843868d179741bf0babf7267cf0da5e8b30c50125defb3a97b8918be0 |
| research/CRIM4_Q_O_M89_REPLY_TWO.md | 三稿之一；冻结哈希 e1226d68188656651ff6f6c11dfb147c45410340b1533a86d041a72cecfe210c |
| audit/CRIM4_Q_O_M89_REVIEW.md | 实际 Reviewer 与 fresh-context Verifier 接受范围及证据入口 |
| audit/q_om89_reply/author/next_d3/CRIM4_Q_ORIGINAL_D3_MINIMAL_NEXT.md | 明确未接受的作者探索记录 |

Q §38 和 plan §8 的新锚点均匹配实际标题。预览未预填包含它自己的新提交 SHA；引用的 714b 是已经发布的 O-D2 提交。最终 assembly 仍须安装五个目标并核验链接，这是预览与发布树的正常边界。

完整保留的旧 HANDOFF 内，两个已知历史缺失链接 `research/CRIM4_AUTOMATON_FAMILY_REDUCTION.md` 和 `research/CRIM4_PROVED_SUBFAMILIES.md` 不属于本轮新增链接，也未在本审查中改写；该继承状态不应被报告为本轮新增导航缺口或已修复。

## 5. 外部状态的记录来源

本审查读取以下已实际落盘的回执以核对 HANDOFF 叙述，未重新请求外部服务，也未把创建意图当成发布成功：

| 本地回执 | SHA-256 | 支持内容 |
|---|---|---|
| /workspace/scratch/bd9537b63cd9/recovery_remote_audit.json | 278895910bc25d9e11d0f824c14685752138300f328f9a354bc8a49ae057c87a | 恢复前远端 ad41、O-D2 tree 已上传但未接入分支；旧 issue/mail 重叠检查 |
| /workspace/scratch/41e6a1a96562/od2_postpublication_confirmation.json | 7b348019de89e02a7403fb06e4339a4f554a81d29af354bd224118a641738286 | 实际 714b，唯一父 ad41，全部 474 blobs 回读一致，main 未改、Draft 未合并 |
| /workspace/scratch/bd9537b63cd9/om89_remote_prepublication.json | 0aec57424f946bafc4df0ae0fae448be04f5811806857648a73083b5b5c2930e | 2026-12-01 00:02:22 UTC 的当前 PR/main/issue/mail/CI 快照 |

最后一份记录的 PR #5 HEAD 为 714b1451054e5e84dd2c3aa5712091d54ca929b8，Open、Draft、未合并；main 为 f82d7321cad795548e12c22adcfe503092250e91。issue 最新仍为 #17，#16/#17 评论数均为 0；个人邮箱增量查询为 0 条。最新所列 CI 为旧 head 6316eec00f5549f25352acb47615f04d34289a6a 的成功 run 46291772192。HANDOFF 明确旧 CI 不证明新三稿，且本批跳过 CI。

因此，五份导航可在上述真实 fresh 接受与最终目标安装门禁满足后原样用于发布；本记录本身不宣称 O-M89 已经提交、推送或回读。
