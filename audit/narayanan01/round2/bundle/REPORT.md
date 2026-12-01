# Narayanan 0/1 第二轮：最终交付机械核验

核验者：`/root/round2_verify_bundle`；日期：2026-12-01 UTC。

**结果：所委托的冻结输入、公开复跑、路径绑定、相对链接、历史字节保留及本地改动范围核验均完成；未发现阻塞交付的机械缺陷。** 另记录一项非阻塞 Markdown 行尾空格提示。本文不是新的数学审阅、盲测、Lean 编译、全技能安全审计或外部同行评审。

## 1. 冻结输入与实际执行

仓库：`/workspace/scratch/3db789d8a59e/open-math-research`。
核验时分支为 `narayanan-01-20261201`，HEAD 为
`62f27e2956b7d030751cbc0ae9c78a2b880706aa`。

读取发布内容前，先核对
`audit/narayanan01/round2/VERIFY_INPUT_SHA256SUMS.txt` 本体 SHA256：

```text
dd6544684bf6e367257af016886be067f88fde5aec2936541dfb022dc0de6f94
```

随后实际执行以下命令；结束时再次核对冻结输入，25 项仍全部匹配。

| 实际命令（仓库根目录） | 退出码 | 观察结果 |
|---|---:|---|
| `sha256sum audit/narayanan01/round2/VERIFY_INPUT_SHA256SUMS.txt` | 0 | 与委托 SHA256 完全相同 |
| `sha256sum -c audit/narayanan01/round2/VERIFY_INPUT_SHA256SUMS.txt` | 0 | 25 项全部 OK |
| `python3 audit/narayanan01/round2/reproduce.py` | 0 | 三个公开套件全部结束；stderr 为空 |

公开程序复跑于 `2026-12-01T05:13:56.548943+00:00` 开始，
`2026-12-01T05:13:56.622683+00:00` 结束。保留完整命令、退出码、
stdout、stderr 和元数据于本目录 `reproduce.*`；组合记录为 `reproduce.log`。

实际观察到作者的 14 个指定配置、父块审阅的六个构造／16 个指定配置，以及
K4 审阅的 12 个指定分组及其既定恢复、碰撞和容量控制均执行完成。
这是复跑已经公开的针对性程序；没有新增图枚举、没有把其成功作为任意 n 证明。

## 2. wrapper 与发布绑定

检查 wrapper 真实生成的内存源码，并与原脚本作精确文本及归一化 AST 比较：

| 套件 | 原脚本 SHA256 | 内存改动 |
|---|---|---|
| `author_block` | `ffacaf9f75d7448c13585670ce1e50578acef60af12da2457428fa657c54128e` | 无 |
| `review_block` | `3ef9e55144ec4bc303bd81a13601b847be2ea518a1919b0b661258509c526ba6` | 一个源稿绝对路径改为冻结稿 |
| `review_k4` | `900a3b4b2a27ad280e0e172581d8969fd70d9abceb3e4a533afbe09bb40232fc` | ROOT 定位器及三份冻结稿路径 |

除这些路径字符串外，源码完全相同；输入稿哈希和数学断言未变。原脚本哈希均在 wrapper 内锁定，原文件未被修改。证据见 `wrapper_binding.diff`、`wrapper_capture.log` 和 `verification_results.json`。捕获阶段没有再次执行套件。

README 和两份 publication addendum 中的 21 个 SHA256 引用均对应已核对的冻结／发布文件。

## 3. 对外状态与链接

已阅读新 HANDOFF 前六节、STATUS、round2/README 和两份发布绑定附录。所述范围一致：

- 全图目标仍未证明。
- 父块奇环类声称完整负配置到非空正配置单射及显式恢复，假设仍为每个补图块是二分图或单个简单奇环。
- 唯一 K3/K4 非二分块配任意二分附着是分组计数证书；已有 join 闭包的表述限于每个补图分量至多一个此类非二分块。
- 没有声称已统一任意多个 K4 块，也没有把局部恢复引理提升为一般块树定理。
- 新结构证明未形式化，本轮未新增 Lean 编译；同模型角色分离检查未表述成外部同行评审。

13 份相关 Markdown（HANDOFF 仅新前言）共发现 45 个相对 Markdown 链接：
44 个目标存在，1 个是事先明确待核验结果生成的 `BUNDLE_VERIFICATION.md`。
`round2/README.md` 已存在，三份研究发布页通向它的相对链接全部可解析；
两份附录此前记录的 README 缺项已解除。`PUBLICATION_SHA256SUMS.txt` 和
`bundle/` 随本核验产物生成，按委托不计当前缺陷。逐项结果在 `relative_links.json`。
没有访问或重新核查外部来源链接。

## 4. 历史字节与本地受保护范围

- 从 `main@f82d7321cad795548e12c22adcfe503092250e91:HANDOFF.md` 读取历史原文：精确为 **16619 字节**，SHA256 为 `1791c4e6d0f0ef09ceffb5e297e3a596acf4c97ae1da5e2e76565fcfc43641b4`，当前 HANDOFF 以其完整字节串结尾。
- `Narayanan01.lean` SHA256 为 `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`，与基线相同；未执行 Lean。
- 全部 15 个已跟踪 `.lean` 文件和两个 CI workflow 均与 `62f27e2` 对应字节相同；含 Main、旧 Lean 模块及历史冻结文件。
- 本地 main 引用仍为 `f82d7321cad795548e12c22adcfe503092250e91`。
- `git diff --name-only 62f27e2` 只有 HANDOFF 和 STATUS；未跟踪新文件只在三份新 Narayanan 研究稿及 `audit/narayanan01/round2/` 范围内。
- 本核验者未修改仓库、未提交、未发布。远端 main、PR #5 和远端 readback 由整合者另行核对，不属于本报告的观察结论。

## 5. 非阻塞观察与记录

额外执行 `git diff --check 62f27e2956b7d030751cbc0ae9c78a2b880706aa` 返回 **2**：
STATUS 第 5 行末尾两个空格被标为 trailing whitespace。这与其上方元数据行的
Markdown 硬换行写法一致，未影响源码绑定或复跑，未改动冻结文件。

机械脚本首次把这个提示当作必须零退出的条件，因而退出 1；原始失败输出保留为
`verification_initial.*`。随后只将机械脚本改为记录该非阻塞退出，未改仓库或数学程序。
最终 `verify_bundle.py` 退出 0，stderr 为空；所有实际命令和结果见
`verification_commands.json`、`verification.log` 及 `verification_results.json`。

所有本核验者产物仅写入 `/workspace/scratch/3db789d8a59e/round2_verify_bundle/`。
本报告对数学结论只核对发布范围与已有审阅绑定，不重新证明这些结论。
