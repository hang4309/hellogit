# Q Section 30：独立 publication 字节 gate

## 1. 最终判词与范围

**接受本地冻结输入包的发布装配。未发现需要修改输入包的 P0、P1 或 P2 装配缺陷。**

本判词只覆盖文件字节、允许路径、哈希、封存清单副本、旧正文保留和当前发布状态记录。它不重审数学，不为五份数学稿增加第二层数学认可，不认证外部 SG 数值，也不预认证尚未进行的远端提交、ref 更新、PR/main 状态读回。

唯一完整包运行保留了真实 **exit 1**：6,872 个字节检查记录中 6,871 个通过，唯一失败是验证者把 Q30 分节切片误要求为与冻结 fragment 全长相等，未计入声明的两个 LF 节间分隔符。经独立定位，差异严格是 `0a0a`；根代理确认实际装配规则后，仅修正该断言，并作一次必要的 Q30 边界窄补验，真实 **exit 0**。冻结输入包没有被修改；初次失败和前后源码全部保留。详见第 8 节。

因此最终没有未解决的装配失败。这里的 6,872 只是文件哈希、清单和边界守卫记录数，不是数学测试覆盖率。

## 2. 冻结输入、分支与完整路径集合

| 项 | 固定值 / 观测结果 |
|---|---|
| 仓库 | `/workspace/scratch/ed9e1de5dec9/open-math-research` |
| 基线与实际 HEAD | `629f24039300527772a9952a8ee9517f85623701` |
| 实际分支 | `crim4-staircase-sg-20261129` |
| 最终输入清单 | `audit/crim4_q_d4_o_and_routes/PUBLICATION_INPUT_SHA256SUMS.txt` |
| 清单交接 SHA256 | `4d8b6be09981d0fc5731bd3fea3e2a25a7d3c0fc1b26cac63e6df4762b104084` |
| 清单条目数 | 1,227，全部实际文件哈希匹配 |
| 改动路径集合 | 8 个已跟踪修改 + 1,220 个未跟踪文件 = 1,228 |
| 清单唯一自排除 | 上述输入清单自身 |
| 未覆盖改动 / 多绑非改动文件 | 0 / 0 |
| 检查时 staged 路径 | 0；根代理最终 staging 在本审查之后 |

先验证交接清单本身的 SHA256，再读取其条目。每条路径均为安全的仓库相对路径，唯一、存在、普通文件、非符号链接；未发现删除或越出仓库的解析路径。全部改动只在以下明确允许范围内：五份新 research 稿、五份旧稿的状态头、HANDOFF/plan/Q 三个入口文件、单独 review record，以及 `audit/crim4_q_d4_o_and_routes/` 证据目录。无其它变更路径。

完整运行结束时再次检查清单哈希及全部 1,227 个条目字节，均保持冻结。窄补验又绑定同一清单及 Q/冻结 Q30 两个实际文件；根代理在此期间保持输入包不变。

## 3. 五个新 frozen/body/published 绑定

`PUBLICATION_BINDING.json`、`ASSEMBLY_SCOPE.json`、`FRONTIER_ASSEMBLY_SCOPE.json` 均位于最终清单并哈希匹配。PUBLICATION_BINDING 列出的五稿与实际五稿集合完全一致。

| 新数学对象 | Frozen SHA256 | Published 全文件 SHA256 |
|---|---|---|
| O terminal | `50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206` | `ed14a885ddf22fa95110ae30090cef35efcd51c7f27f572bf36b67375d7f85be` |
| R one-witness | `31fc70bcdf3715d59ae6064bca540094f108018d278af239318b38541548ef48` | `5bad1ab02f0423c23f350cec18f2a863b31de4704314882eda4e8ce62c3623ac` |
| S endpoint | `b2761e65787497dd3c0c58d7995338abe0670c71c07603dee1ccb2622c86a2e5` | `8ea0d07de4630adeba9d590aa41be79076d515c7e8e9b85333d0e184db55fb75` |
| O value-two reduction revision 1 | `7d143218eb5c3f2fd56990aa2af5cfcb38b758885d70f39b3345204433831ebe` | `3f3768d2f7392e527ef5ba705f405fc30ba43aa238d9e5716b8742433072715d` |
| Five-left I value-two reduction | `0073c2bfdf848d87b86acd8457d68aea7e986896b5a0dafd3dff3a3546402fd9` | `e6877709bc1a9375f060bace5948c084d076a6ff908dcd7494ab291996b0e86b` |

五个 central frozen 副本均与指定作者交接哈希匹配。从各自固定输入 marker 开始直到文件尾，published 与 frozen **逐字节相等**，并与 body_sha256 同时匹配；差异只在 marker 之前的标题/状态头。O value-two 使用 `**Fixed repository input:**`，其余四稿使用 `**Fixed accepted input:**`。

五份发布头均记录已完成的独立 review，未残留 active awaiting/pending/not-certified 状态。FRONTIER 元数据明确把旧 pending 文案标为 `status_at_initial_assembly`，另以 `final_status` 记录接受精确条件范围、未建立目标等式。历史 pending 值没有被冒充为当前状态。当前头部的本地链接均解析到实际文件；没有为了本次发布改写 HANDOFF 历史尾中的旧链接。

## 4. 五份旧数学正文没有变化

每份旧正文先通过 `git show 629f240...:<path>` 读取基线字节，再和当前从指定 marker 开始的全部字节比较。

| 旧对象 | marker | 基线与当前共同的 body SHA256 |
|---|---|---|
| Original D4 | `**Fixed accepted input:**` | `74f7d73eb59b84dfcfd4fed97f98bc6011f79b9f982f5a330206f99e7382d6c0` |
| M45 interface | `**Fixed repository input:**` | `8a82112d6c9e8b9959de4f705ddc64cbda7ddd7202c7f1494c1a93d5adef2423` |
| M12 first merge | `**Fixed accepted-source checkpoint:**` | `c161a2885ee339a88bde902f19b001f0406aecd39a72c5ce2c07db4c1ca43b54` |
| M34 support | `**Fixed accepted input:**` | `ef6ed14ccff08ad0e4bd67426dd2c10e01eab19da1ae78fa0aee74d227b0a6cd` |
| Original parent ledger | `**Status:**` | `ebd65970fa43f16937a0878857ceb96028f2c4ccdec18cfb0457ba93ac60d02d` |

五项均完全相等。元数据中声明的 prior 全文件哈希也逐项匹配所取基线。这里只核对 old body 没有被发布装配改变，不重新执行或评判其数学证明。

## 5. HANDOFF、plan 与 Q 的允许改动

### HANDOFF

当前文件精确等于冻结 `HANDOFF_CURRENT.md` 的 **7,295 字节**，后接基线文件最后 **17,004 字节**。拼接中没有额外中间内容；历史尾 SHA256 为

`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`。

当前与基线历史尾均匹配该哈希。冻结新前缀 SHA256 为 `2e0c82f28c52ac8cdb1e1a16b7fe20e0e85d605b148bc10df07d5550e299c9bc`。已披露的历史相对链接未被检查器擅自修复或重写。

### Plan

当前文件精确等于基线的前 **9,699 字节**加冻结 `PLAN_CURRENT.md` 的 **3,887 字节**；旧前缀 SHA256 为 `65ac6bae527b00811be50a6f466c2baf0f2bfd2aa800557821974c5d4905e99c`，冻结新后缀 SHA256 为 `e70d94dcf53de59ca27b2b9100cffa344ba56600df4aa2fdb6127936d9b6f774`。

### Q master

逐节字节核对得到：

- 标题和 header 的原 Target 行保持原字节；current checkpoint/status 区更新。
- Sections 1–21、23、25、26 完全不变。
- Section 22 的变更只在指定 M45 导航段落；该段保留同一 literal tuple 并改为限定名 `L^{M45}`，其它 Section 22 字节不变。
- Section 24 恰好三个 `L_d` 替换为 `L^{M12}_d`，无其它变化。
- Section 27 恰好五个 `L_d` 替换为 `L^{M34}_d`，无其它变化。
- Section 28 仅新增当前状态段、历史 route 标签及替换结尾导航段；扣除这三处明确窗口后与旧节逐字节相等。
- Section 29 仅在 29.4/29.5 增加或替换明确的 route/current-continuation 状态文字；扣除这些窗口后与旧节逐字节相等。
- 新 Section 30 使用冻结 `Q30.md` 的 **10,403 字节**，仅后接两个 LF 作为节间分隔；冻结 fragment 只出现一次。
- 原 Section 30 Research hygiene 仅改编号为 31，其余字节不变。

冻结 Q30 SHA256 为 `65c57a11a27b091315a07d4a48b14e00fcd591d49b598476c5f72d8fa47f45ad`。上述检查只证明指定装配变更范围和原字节保留；新导航逻辑已经由独立封存的导航判词承担，本 gate 不另行重审。

## 6. 封存证据副本、报告声明与邮件边界

最终包包含 **20 份内层 SHA256SUMS 类封存清单**。检查器逐条解析并重新散列其中 **592 条记录**；所有路径均在相应副本目录内、无重复或越界，所有实际副本均匹配内层哈希，也被顶层 1,227 项清单绑定。没有执行这些副本中的任何 `.py`。

review record 所列的 **10 份数学报告及 2 份最终导航报告**，声明的路径和哈希均与实际副本、顶层清单、相应内层 seal 一致。这里只认证报告被正确复制、引用和封存，不重新给报告的数学内容打分。

三份最终 current-entry fragment 与 INTEGRATION_INPUTS/PUBLICATION_BINDING 的哈希和字节数一致。公共 issues 快照与最终外部状态快照也在包中找到其匹配字节；没有重新查询外部服务或复算其 SG 报告。

全部发布改动及清单条目均没有 `__pycache__` 或 `.pyc`。邮件检查只针对本次输入包：未发现 `.eml/.mbox/.pst/.msg` 或邮件/profile dump 路径，未发现 Gmail 消息/profile 或 RFC raw-message 的具体字段/头部组合，也没有任何电子邮件地址字节。保留的是已披露的零结果/可访问性状态摘要；没有在报告中输出私人标识。此项是对所列具体导出结构和实际字节的检查，不声称通用地识别任意改写的私人信息。

## 7. 供根代理后续读回的当前入口哈希

| 当前文件 | 冻结装配 SHA256 |
|---|---|
| HANDOFF.md | `be23ed9a91ca6086a28225625fbfac6875bdeb7bb0bd8e2c5875bbe41bc4500b` |
| research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md | `0cd3395f62f9153cfde4dcf52fa0bc7d81bc94fd9318ada8dc61c46a11a1688c` |
| research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md | `65c56144235989da2a869f3ca881eb0cc67219712932a1d264f00e8c65a401e4` |
| audit/CRIM4_Q_D4_O_AND_ROUTES_REVIEW.md | `9a1d1be15a7e3126a1e2f091c0fd02a02c1c81f8a669e4c200f659d607022dfa` |

本 report 和自身 seal 在输入清单冻结时尚不在仓库，因此不可能被该输入清单预先包含。根代理在本完整 seal 交付后复制本目录，并把它纳入最终 publication 清单，是另一个后续装配动作；本报告不假称已认证那一尚未发生的复制或远端发布。

## 8. 真实执行、失败与窄修正

完整运行 `run_01` 使用独立新 validator，只调用 Python 标准库及 **13 条只读 git 命令**。每条 git 命令的 stdout/stderr/exit 均保存；完整 validator 的实际源码、完整 stdout、stderr 和 exit 也分别保存。

| 运行 | 实际 exit | 实际结果 |
|---|---:|---|
| run_01，唯一完整发布包运行 | 1 | 6,871 项通过；1 项 Q30 分节边界断言失败；stderr 空 |
| run_02_q30_boundary，必要窄补验 | 0 | 确认 Section30=frozen 原字节+严格两个 LF；确认源码只改一个断言；同一冻结包；stderr 空 |

初版断言是 `section30 == frozen_fragment`。实际且已明确授权的装配是 `section30 == frozen_fragment + b'\n\n'`。10,405 字节的切片前 10,403 字节与 frozen 逐字节相同，余下仅 `0a0a`。修正版没有使用 `strip()`、任意 whitespace 归一化或放宽其它字节。原源码与失败输出没有覆写；仓库文件没有为修正检查器而改变。窄补验还检查了修正版源码与首轮实际执行源码恰好只有这一断言变化。

| 证据 | SHA256 |
|---|---|
| run_01/executed_source.py | `f0fbcea9a9050c14f923c3660f9c0d4bcc2b449225513c90edb0626a0b9d73a3` |
| run_01/stdout.txt | `02cb453dfae387e1f1eb17a7d5f2633e843bdbc6d846ed667371220f5e81814d` |
| 修正版 validate_publication.py | `9c65e3b8314d07e9bb0b622af6f328daa2bd78c8cf44fae3f8d61af8638d10e5` |
| run_02_q30_boundary/executed_source.py | `7ce80ef15b30203b442b891b56a3842ca94553db7eaae4db233a0bc2d97e90b0` |
| run_02_q30_boundary/stdout.txt | `bc7a59521c72d453dfb14cb9a5b7689b904c62a8d1284206423e3183f85fed0d` |
| 两次 stderr（均为空） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

没有第二次全包重跑，没有数学重审或数学执行，没有 SG/递归/DFA/旧程序/测试/证书/CI。本验证者没有修改仓库文件，没有 stage、commit、push、merge、同步 base 或发送任何外部消息。

**最终决定：当前固定输入清单所绑定的本地装配通过 publication 字节 gate。后续最终 staging、完整发布清单、远端 expected-ref 更新及读回仍由根代理另行执行和据实报告。**
