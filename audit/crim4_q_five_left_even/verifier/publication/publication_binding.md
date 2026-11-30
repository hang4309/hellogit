# Fresh-context Verifier — publication-only 绑定报告

## 裁决与绑定对象

**ACCEPT：指定候选核心与 HANDOFF 模板通过独立 publication-only 核验。**
没有发现发布阻断或需要修改候选的 P0/P1/P2 缺陷。本阶段未重新证明或运行
任何新旧数学，亦未修改仓库、候选、作者材料或此前数学封存文件。

唯一核心输入 manifest：

`/workspace/scratch/261f044369bd/even5_publication_inputs.json`

SHA-256：
`b4a6371b4e22c40993a13b9c2c1af6cbcaf06b659400e0298da48848c849b988`

该哈希在读取 JSON 正文前已匹配。其绑定的候选根为
`/workspace/scratch/261f044369bd/even5_candidates/`，包含 **78 个 core 文件**及
单独绑定的根 `HANDOFF.template.md`。所有条目均匹配 manifest 的完整 SHA-256
及所列字节数；路径无重复、无越界，实际文件集合符合绑定。

固定 accepted 输入提交为
`afe4b9966ab4cc5b2ae1cc478ef231bd405a7205`，对应 git tree 为
`dde220f768b717173269001afb4a360e2593fb7d`，与 manifest 一致。

## 实际独立执行

本角色新写 `check_publication_v1.py` 并实际执行一次，**真实 exit=0**。
保留的 `publication_v1.rawlog.txt` 记录 **596 个 publication 断言，0 失败**；
数量包含逐文件哈希、大小、路径、字节映射和摘要检查，不能当作数学定理数。
没有失败运行、失败断言或 stderr 被隐藏或移除。

`publication_v1.exit.txt` 保留真实返回码；
`publication_v1.execution.txt` 保留实际命令、UTC 起止时间、新程序哈希及完整
原始输出哈希。程序仅使用标准库进行字节、哈希、文本、路径和 git 对象读取，
没有导入或运行数学 checker、作者自测、旧证明程序或 DFA 程序。

## 四份数学正文的准确发布映射

四个冻结原件均与本角色此前接受的原始作者文件逐字节相等，其固定哈希为：

| 冻结对象 | 原数学 SHA-256 | 发布版 SHA-256 |
|---|---|---|
| M45 短支持 | `eed24c7f2ce4812103af46b92f90937056da87d7edac00edbf09e996f4ff7fdb` | `efbb3d31c5ada176213d2c65f53b73344b2cbe34c61ea1f6f4e44db640a584e4` |
| 奇终零 Z | `f141326d85cb4af9cffe3cbee56d89050c46fc8f7248bed1fc393ffee136d7b3` | `6c67668167c390e86075a00db03baf96cb8e2870e65e71e51b4d558eaa7f70b3` |
| 偶接口 | `fc1f2a5282fc91439dd2714c42fc068c653ef1637fd01a61c35007a86333f06c` | `89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58` |
| 中央应用 | `66d5e15d77e59de15301e439119119ac0eb523fe40c3d271f84b4b8c1e9ce278` | `d7c151e4c3b4609c8bd061206fbf10c6faf2cc4c450c0b754f3f1babcdbc44a4` |

检查不是只删掉若干“看似不重要”的行后比较，而是对每个原件仅替换正文顶部
唯一指定的原状态块，要求其余全部字节与发布文件完全相等。四项均成立。
新状态块说明独立审阅和审计导航，并明确父 X5(6,2)=2 仍未证明。归档的
`proof_publication.diff` 与独立重建的四份精确差异逐字节一致。

## 两路数学封存及作者来源保留

本角色原数学 seal 保持不变：

`cdd34d9028791c22b180589498886e30f8efe8aa1ae71978dddb032f6a2c4b7a`

候选 verifier 包的 manifest 与原件相同，其 23 个成员逐一匹配原目录及
封存哈希。另一角色原 seal 为：

`36026b3d15c1a6d44579aeec18b19f7d0b862532e2d399f7d7932e6213f5ade0`

候选 reviewer 包的 manifest 及 17 个成员亦逐一匹配原目录。对另一角色只
读取 manifest 的路径/哈希元数据，并对文件作不解读内容的字节比较；未阅读
其数学报告、程序或观察日志的语义，未借其证据补充本角色数学结论。

作者 provenance manifest 的 17 项文件均映射到准确原作者目录，字节、哈希
和大小一致。作者程序及输出只作为原样归档的来源材料处理，未执行、未用于
本角色的数学接受。中央应用交接前修订的旧稿、修订说明与 diff 全部保留；
独立字节比较确认唯一改动是解释句由“第六坐标 c 与 c+1”改为“第五坐标
1 与 c+1”，其余字节没有改变。归档 diff 准确重现该修订。

## 旧正文、计划前缀与历史尾

| 保留对象 | 独立字节检查结果 |
|---|---|
| Q 的旧 Sections 1–22 | 85,654 字节逐字节不变；SHA-256 `b4d4e9510f6aa195898a585a2c7c656c88e8b301cdd7356462115bb368739b7b` |
| Research hygiene 正文 | 原 Section 23 仅换为 Section 24 标号，正文完全相同 |
| Q 原始总目标 | 原 target 文字不变 |
| plan 旧前缀 | 9,699 字节逐字节不变；SHA-256 `65ac6bae527b00811be50a6f466c2baf0f2bfd2aa800557821974c5d4905e99c` |
| HANDOFF 历史尾 | 17,004 字节逐字节不变；SHA-256 `a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45` |

上述比较直接以固定 git 提交的原文件字节为基准。归档的
`summary_publication.diff` 与独立重建的 Q、plan 和 HANDOFF 三项差异
逐字节一致。

## 当前摘要的 scope 与参数域

Q 新 Section 23、plan 当前入口、HANDOFF 当前部分和审计正文均与本角色
先前已封存的准确结论一致：

- 奇 d>=3：终零 Z_d=(1^5,d,0) 的值为 1，I_d=(1^5,d,1) 被排除值 1。
- 偶 c>=4：X_c(5,1)=1、X_c(5,2)>=3、X_c(6,2)=1。
- 原父 D7 新关闭域为奇 d>=5；d=3 对应 c=2，未越域扩展。
- X_c(5,2) 的下界没有升级成精确值 3，父 X5(6,2)=2 没有被宣称完成。
- 旧 I_d=1 充分候选已被新终零结果否定，旧条件归约仍在其准确范围内有效；
  第一合并残余及 M12 仍未关闭。
- 一般 Q、精确 Q=3 和 staircase 结论仍开放，PR #5 保持 Draft 的要求保留。

四处当前摘要一致列出闭合标签：

**D1、D2、D7、D9、M56、M67、M78、M89、末项删除。**

一致列出的剩余九项为：

**D3、D4、D5、D6、D8、M12、M23、M34、M45。**

新 Z 到偶接口的依赖保持单向且只用于对应的 D6 行。下一断点 D8 的现有
17 操作/16 子项说明仅与固定 R2 的已接受文字核对，没有重新生成其表或证明。

发布中的外部状态描述与绑定的 `external_status.json` 固定版本快照一致。
本 publication-only 角色没有再次访问 GitHub、邮箱或执行外部状态刷新；
没有将该来源快照当作本角色另行获取的实时结果。

## 链接、未来追加项与 HANDOFF 合约

新发布区域的相对 Markdown 链接指向候选文件或固定提交中存在的文件，
所用 Section 23 锚点可解析。当前两个未落地链接仅是已声明的
`publication_inputs.json` 与 `publication_roles.json` 后续证据绑定，
不属于缺失的核心或数学输入。

未来只允许追加已声明的四类证据：

1. 两路独立 publication 封存包。
2. `publication_roles.json`。
3. 已核核心 manifest 的原样副本 `publication_inputs.json`。
4. 从最终归档派生的 `archive_manifest.json`。

本次接受绑定当前核心字节与上述 append-only 合约，不为尚未生成的未来
证据文件预先认证其内容，也不允许未来证据改写已绑定核心。

根 HANDOFF 模板与归档模板逐字节一致。模板准确含
`__EVEN5_SHA__` **两处**、`__EVEN5_SHORT__` **一处**，均位于当前部分，
历史尾不含这些 token。未来 HANDOFF-only 提交只能替换这三处：完整 token
替换为同一个数学/审计提交 SHA，短 token 替换为其对应短 SHA。检查器在内存
中验证了仅这三处替换仍完整保持历史尾；未写入实际 HANDOFF 或候选文件。

## 本阶段封存与边界

本目录的 `SHA256SUMS.txt` 封存此报告、新 publication 程序、完整原始输出、
实际 exit 和执行记录。其 manifest 哈希另行交接。
此前数学 seal 在本阶段开始及结束时均保持原哈希。数学不因发布而重跑。

本 publication gate 已完成所需字节与 scope 门槛，后续不追加可选数学检查。
