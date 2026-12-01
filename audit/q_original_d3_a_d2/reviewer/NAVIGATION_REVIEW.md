# A-D2：导航与预备汇总正文独立审查

## 决定与边界

**ACCEPT 以下冻结内容。未发现新增 P0/P1/P2 内容缺口。**

接受对象是导航与汇总正文的内容及范围，不是本次远端发布成功。汇总中两名独立读者、实际执行、最终 Verifier 复放的叙述，发布时须由对同一冻结稿的真实 fresh 接受及执行记录支持；实际报告哈希和文件链接表须据实追加。本审查未读取本轮 fresh 程序/结果，也不代替这些门禁。

本轮数学报告已先行冻结：`REVIEW_REPORT.md` SHA-256 `a4611bd78e05f6c46f976d6009f4cef53be570e7f4c67a6977c8a0b1295f839e`，八项数学 manifest SHA-256 `21519fde1ff34737736942761d7a2fe43ce522f82878a93576ea0579e2e5e311`。本文件与数学包分离，不改其接受范围。

## 精确输入及旧交接保留

| 文件 | Bytes | SHA-256 |
|---|---:|---|
| /workspace/scratch/bd9537b63cd9/u2_navigation_preview/manifest.json | 422 | 3e65878024c278b99c617ec3015ec94e7d348962bebce49f98cf72e5b54df5b3 |
| /workspace/scratch/bd9537b63cd9/u2_navigation_preview/HANDOFF.md | 38245 | 386982a088c707e76aadafebcf5d56259d1dd31b9dfd0b213f085770d4f65173 |
| /workspace/scratch/bd9537b63cd9/u2_audit_body.md | 6165 | c10908f01f78c6e2cc81146798041a35a0cb6329b78f50fb0a84a65409f00e96 |

实际 HANDOFF 字节数及哈希与 manifest 一致。对固定输入 `6154612f14970fc488489487e0212fc006cff3ec` 作 `git show ...:HANDOFF.md`，所得 **34,909 bytes** 与新文件后缀逐字节相同，SHA-256 `fab5ade71e86e1915f616f36bd2e4ab8f24070b5650c8881b55a26e10de28377`。新顶部明确覆盖旧历史快照的 A-D2 下一步，改为当前 A-D6 义务；没有删除旧内容。

## 数学范围与计数

两份正文准确陈述正奇 d>=1 的 F_d=(1,0,0,0,1,1,d,1)=2，以及奇 d>=3 的 U_d=(1,0,0,0,1,1,d,1,1)!=2。U 的实际 drop 回复属于 U，未将 A -> U -> F 当作 A 的一步值二选项。

实际 F1 共轭、Four Part II 未编号 Statement 在 c=4 的调用、旧 E(1) 固定回复和 d=3 中央递减到 F1 都准确。归纳秩 (d-1)/2 严格下降；没有 F0、未证 A1 或 U/A 等式的循环假设。

正文中的一张 F 表、13 操作、10 行、45 仿射对、10 EE profiles、四条指定边、一个固定共轭，与数学接受一致。F1 没有另算作新完整表或固定 mex；旧 U 探索没有混入。

A-local D2 关闭后，点态残余确为 D6、D7、D8、M12、M56、M67、M78、M89，共八项。全域条件为七个非中央族加真实 C2=(1,1,0,0,1,1,2,1,1)!=2；九坐标 C2 与八坐标 F 中央子明确区分，没有借 F1 消去 A 边界。

原父增量为零，继续 15/18（奇 d>=5）及 14/18（d=3）。D3/M23/M45 与额外 d=3 D7 仍开放；U 精确值、A=2、原父等式、一般 Q、阶梯及 Lean 均未被宣称。下一 A-D6 完整子 `(1,1,0,0,1,0,d,1,1)` 的排二义务准确，并明确未展开其表或赋值。

## 新链接及实际前次发布

仅检查新 HANDOFF 顶部和汇总正文的 Markdown 链接：共 8 处，其中 2 处重复指向已发生的 6154612f 提交，6 处对应以下四个计划发布目标。相对路径正确，没有新增锚点。

| 计划目标 | 发布时应装入的内容 |
|---|---|
| research/CRIM4_Q_ORIGINAL_D3_A_D2_REPLY_TWO.md | 冻结稿，SHA-256 47116e5f112176bca88926ba468ab972e66340105c1f9c7c4caf4bf795e97f49 |
| audit/CRIM4_Q_ORIGINAL_D3_A_D2_REVIEW.md | 已审汇总正文，后附实际证据身份与链接表 |
| audit/q_original_d3_a_d2/provenance/d3_a_postpublication_confirmation.json | 实际前次 A 条件稿发布确认 |
| audit/q_original_d3_a_d2/provenance/external_snapshot.json | 00:42:04 UTC 的实际外部状态回执 |

本次读取的实际回执如下，未重复请求外部服务：

- `/workspace/scratch/bd9537b63cd9/d3_a_postpublication_confirmation.json`：1,929 bytes，SHA-256 `a5b2df5a7b6dc7204092d5a8f4582c7d64bff64ecd4846d6290a8389fe5adb47`。确认 commit 6154612f、唯一父 ee122279、50 blobs / 613,362 bytes 全部回读一致，以及选定 HANDOFF/主稿/审计 raw 文件一致。
- `/workspace/scratch/bd9537b63cd9/u2_initial_external_snapshot.json`：3,200 bytes，SHA-256 `110966a104124cc780d8afc78729e0faa2a668634290a1c10f05f5a5ef4b62b0`。实际时间 2026-12-01 00:42:04 UTC；branch/PR HEAD 为 6154612f，PR Open/Draft/未合并，main 为 f82d7321cad795548e12c22adcfe503092250e91；#17/#16 评论数为 0；邮箱已检查，只有已知 #11 通知，unavailable_count 为 0。

正文据此把前次真实发布与本次准备区分清楚，没有预填本次 commit SHA，没有声称本次已回读。保持 Draft、不合并、不改 main、不更新 base、跳过 CI 的范围一致。

在真实 fresh 接受和所述实际执行记录齐备、四个计划目标装入后，可原样使用这些已审正文。按既定流程只追加真实证据身份/链接表，无需重开内容或数学审查；本记录不把尚未发生的执行或发布视为完成。
