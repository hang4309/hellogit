# 六左二右材料：独立发布字节与范围绑定

**结论：接受本报告指定 manifest 的发布候选。** 本次只检查字节、差异、归档一致性和摘要 scope，没有执行任何旧/新数学检查器，也没有作外部写入。

## 1. 唯一绑定对象

候选目录：/workspace/scratch/261f044369bd/six2_candidates。

发布 manifest 的完整 SHA-256：

**c2d733301494a7ec6aa0be5025414f04a08efdc9618d90ddb8d27a3ce775b815**

其原始字节保存在本目录的 bound_publication_manifest.json。manifest 绑定 111 个文件，并单列根 HANDOFF.template.md；模板哈希为：

**4b8a9dd34d6b0eb414033469f6f39aa7ea7eeddba4e9ad61d614b676048b8479**

固定源 HEAD 为 5275716774783ba7434176e07e4f6d64d6062fac；实际固定 tree 为 ba591606d5a04b2e5ab88d547b242a4ff7981800，两者与 manifest 一致。候选实际文件清单恰为 111 条目加单列模板，没有额外未列文件。

原数学封存清单在本次前后均保持：

**6b80d604d290180c7c5e33eaf38c75a68c46831516077031b8291a52a6e4323d**

本次所有新文件都位于 publication/；没有修改原数学包、作者材料或仓库。

## 2. 实际执行与完整性

新 bytes-only 检查器 check_publication_bytes.py 首次执行，实际子进程退出码 **0**；681 项检查，失败 0，stderr 为空。准确命令、原始 stdout/stderr 和退出码分别见 bytes_run_01.command.json、bytes_run_01.stdout.txt、bytes_run_01.stderr.txt、bytes_run_01.exit_code.txt。publication_bytes_evidence.json 保留逐项结果。

| 绑定项 | 实际结果 |
|---|---|
| 111 个 manifest 文件的哈希、字节数、路径唯一性 | 全部匹配 |
| 根 HANDOFF 模板与归档模板 | 完全同字节 |
| 五份冻结正文到发布证明的 proof_bindings | 全部匹配独立接受的冻结对象 |
| 五份数学 body | 从固定输入标题起，逐字节完全不变 |
| 允许的发布变化 | 仅统一状态说明、审计导航与已审 provenance |
| proof_publication.diff | 与实际五份文件的 diff 精确相等 |
| 两路原数学封存包 | Reviewer 62 个封存文件、Verifier 9 个封存文件及各自 seal 均原样复制 |
| 原 Verifier 数学包 | 所有 9 个封存条目重新核字节，seal 不变 |
| summary_publication.diff | 与固定源 Q、plan、HANDOFF 的实际差异精确相等 |

这里的重新核字节没有调用被归档的数学 checker。

## 3. 历史内容与单列数学修订

Q 第 1–21 节共 **79,437 字节**，与固定提交逐字节相同，SHA-256 为：

6dbd6d91ba2f1cc6700ec7e8763d229f4a9c170bbb9afb9427e057667050bb2b

Research hygiene 的正文保持不变，只从第 22 节编号为第 23 节；新增内容为新的第 22 节和当前 checkpoint 摘要。proof plan 的旧 current checkpoint 之前全部字节不变。

HANDOFF 历史尾部恰为 **17,004 字节**，与固定提交逐字节相同，SHA-256 为：

a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45

模板只含两个完整提交 SHA 占位符和一个短 SHA 占位符，均留给后续真实提交绑定；本报告没有声称最终提交已经完成。

中央 R1→R2 不是发布状态编辑。已接受的 R1、R2 两个对象都保留，central_revision_note.json 的哈希与两文件相符；central_r1_to_r2.diff 精确反映既有“恰缩短二字母”到“至少二字母，允许额外 leading-N trimming”的唯一修订。发布证明绑定的是 **R2**。此处只绑定已完成数学修订的字节，没有重跑严格下降或有限表。

## 4. 摘要没有升级未证结论

逐段核读新 Q 第 22 节、当前 plan、HANDOFF 当前段和审计入口，并将相应否定/条件表述锁定在已验哈希下：

- 主父项仍只有八项既有排二，十项未闭；没有声明 \(X_5(6,2)=2\)。
- 中央结果仍是偶 c≥4 的值一 iff；X4(5,2)≠1 是充分路线，未偷换为主 child 排二的必要条件，也未扩大到 c=2。
- M12 仍是关于末删除 child 的条件 iff；七个 child 的实际 0/1 下界没有升级为精确值 2。
- I/E5 仍是未证的充分候选，十四子中六闭八未闭，未成为支持引理输入或强制绕路。
- M45 terminal candidate 与 D8/even six-left F 仍开放；失败证书只否定具体回复。
- general Q 排二、exact Q=3 与 staircase 结论仍未证明。

摘要、审计入口与五份已接受正文 scope 一致。

## 5. 失败执行记录与隐私

审计入口对真实执行故障的描述与归档字节一致：Reviewer 初次 prefix 运行有 exit 1、原 checker、raw traceback、receipt 和修复 diff；错误确为 grouped support 行被当作 parent key 导致 KeyError。修复仅将该表读取界限从前六组改为前五组并改注释；实际 diff 与保存的修复 diff 相同。最终 Reviewer 四个执行 receipt 与相应 program/core/raw 哈希及 exit 0 文件一致。

Verifier 的首次完整数学运行 exit 0 与原包一致；其前置 literal-reader 的 frozenset Call 提取失败转录仍保留，未冒充通过断言或数学反例。两类执行错误和中央证明措辞修订分开披露。

个人邮件记录只含已核身份的泛化状态、查询范围、计数、分页/是否变化布尔值和新读取数；没有实际邮箱地址、个人邮件 ID 或正文。全部 112 个候选文件的邮箱地址字符串扫描为零命中。审计入口明确说明不归档个人地址、邮件 ID 或内容；记录无工作邮箱访问、无对外发信。

本发布绑定没有重新访问邮箱、GitHub 或其它外部服务。external_status.json 在此仅作为已提供的脱敏快照核对字节及摘要一致性；最终 live 状态和外部提交由 root 负责。

## 6. 交接边界

本报告接受的对象严格限于第 1 节 manifest 完整哈希。后续可追加两路发布证据并将真实数学提交 SHA 代入已核 HANDOFF token；其它候选内容变化须另作字节/diff 绑定。原数学证据包保持封存，不因发布再次执行数学。

本目录 SHA256SUMS.txt 封存 checker、manifest 副本、实际执行记录、完整 bytes evidence 及本报告；它不改变上级数学 SHA256SUMS.txt。
