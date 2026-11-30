# Q v4 的十八孩子 reduction：独立 Verifier 报告

## 裁决与边界

**本 reduction 的新身份、完整性、无界参数域和进度归属核验通过。P0=0，P1=0，P2=0。** 14 项已闭合的数学结论使用新 C 条带为输入；该条带的证明由另一个全新上下文 Verifier 单独核验，本记录不代替那份核验，也不根据 Reviewer 的裁决推断 C 定理成立。

本报告只作如下精确结论：对每个奇数 d>=5，`X_d(4,4)` 的 18 个不同孩子中，旧输入及新 Z/C 输入分别排除 11、1、2 项的 SG2；剩余恰为 M1,2、M2,3、M6,7、M7,8 四项。母项的零、一见证已经存在，因此其值为二当且仅当这四项都非二。候选 R/J/E 回复目标的值没有被赋定。

核验者未参与数学稿起草或 Reviewer 阶段。只读取数学稿、固定旧研究输入，以及自己写出的核验记录；未读取 Reviewer 报告或作者 checker。这里的 proof checks 与外部账号、PR、仓库发布操作完全分离，本记录不包含或认证任何外部账号操作。

## 先 hash 后读取；定稿只改 Status

| 交付 | SHA-256 |
|---|---|
| reduction 草稿 | `474d8003a19084a4c085280eeb2a7c15a882de5525234118b949fdca4be00ace` |
| reduction 定稿 | `813a86f610cd37b8ef7ecb968beb4ba39832e982ebba06f8c17486bf4453d6fd` |
| D/C 草稿输入 | `182a26140078df35ba7648e0c8328ac866fd55532a2ba1ae1cfa61c715c54753` |
| D/C 定稿输入 | `e9971dfa4d6a519c3337f92ab5ca858f82d3c5a66ef0d40566271a808ce27ccf` |
| 已独立核验的 Z 定稿 | `123ec6148083ada4af4b1b15d160027b31175b3b7eeca7fcdd7c4456d9e55a96` |

两份后续定稿均独立重算 SHA，并对冻结草稿作完整字节比较。D/C 仅将 Status 改为 `proved by complete symbolic mex arguments on the stated domains.`；reduction 仅将 Status 改为 `proved symbolic reduction on the stated domain; the full X_d(4,4) value remains open.`。检查器同时锁定 final SHA，并将唯一 Status 行恢复后要求原 draft SHA 相同。详见 `status_deltas.json`。

旧输入一律由 `git show ab45922aec042178ac06f29c9feb0e1c6838ca04:research/<name>` 读取并核 SHA，不使用变化中的工作树版本。新 checker 自身记录七个旧对象的路径、Git blob ID 和 SHA；未重跑任何旧证明或旧测试。静态 17 状态 DFA 表仅通过 AST 读取常量，未导入或执行其所属旧脚本。

## 1. 完整性与所有参数的互异性

中央增量使用 affine 对象 `d=5+2h`，其中 h 是任意非负整数。母项是九个显式正坐标，独立原始规则生成：九种正坐标减量、八处相邻合并、一次末尾删除。生成出的 18 个符号孩子与定稿表逐项相等。

没有扫描若干 d 值来检查它们互异。程序对 18 个孩子的全部 153 个无序对，求解逐坐标线性等式是否能对同一个非负整数 h 成立。每对都得到不相等证明：

| 互异理由 | 对数 |
|---|---:|
| 坐标数不同 | 80 |
| 某坐标存在非零常数差 | 63 |
| 某坐标相等强迫 h 不在非负整数域 | 10 |
| 未排除的碰撞 | 0 |

这覆盖 d=5 以及所有更大的奇数。153 是有限语法对的数量，不是被测试的参数数量。

## 2. 任意偶数 n>=4 的八个前缀回复

单独将尾部 `1^(4+2k)` 作为不展开的块，其中 k 独立地遍历所有非负整数。首手和回复只操作有限左侧坐标，保持整个尾块原样。这验证了：

| 首手字母 | 一手回复后的前缀/中央 | 使用的值 |
|---|---|---|
| E1、E2 | S，中央 d | 旧 S2 条带的 2 |
| E3、E4 | C，中央 d | 新 C 条带的 2 |
| N1、N2 | R，中央 d | 未建立；保持候选标记 |
| N3、N4 | S，中央 d+2 | 旧 S2 条带的 2 |

两次涉及首坐标减量的回复实际执行了 leading-zero trimming。E2 行确实将两个起始零一起删掉；E3 行减的是孤立的第四个左一；E4 行减的是第三个左一。两界面回复得到中央 d+2，符合 odd >=5。

checker 检查 n=4+2k 为偶数且至少四，也检查 E1 孩子的外侧总数 3+n 为奇数。未将 n>=4 隐藏为任意 n。定稿关于 n=2 的反例域警告，确实对应固定旧 `CRIM4_Q_FIRST_LEFT_MERGE.md` 第 5 节的 `C meld(d,1,1)!=2`，与新 C 条带的下界不冲突。

## 3. 十八行的来源与真正新增项

每条回复都从对应首手孩子执行一次减量、一次相邻合并或一次末项删除，再比较实际目标。没有将两手回复误记成一手。

| 行 | 结论依据 | 归属 |
|---|---|---|
| D1 | 奇 spike、奇外侧总数，SG0；独立 DFA 闭包终态 14 | 旧 |
| D2 | 一手减首一并规范化到 X_d(2,4)=2 | 旧 |
| D3、D4 | 一手到 C meld X_d(0,4)=2 | 新 C，两项 |
| D5 | X_(d-1)(4,4)!=2，d-1 为偶数至少四 | 旧 |
| D6 | 一手到 A meld Z_d(0,1)=2 | 新 Z，一项 |
| D7 | 一手到 A meld F_(d,2)(1)=2 | 旧，未计入新进展 |
| D8 | 一手到 A meld F_(d-1,1)(2)=2 | 旧 |
| D9 | 特定 OAE-prefix Y_d(3) lift，SG1 | 旧 |
| M1,2、M2,3 | 一手到 R meld X_d(0,4)，目标值二仍未建立 | 两项待证 |
| M3,4、M4,5 | 一手到 X_(d+2)(2,4)=2 | 旧 |
| M5,6 | X_(d+1)(4,3)!=2，d+1 为偶数至少六 | 旧 |
| M6,7 | 一手到 A meld J_d(0,0)，目标值二仍未建立 | 待证 |
| M7,8 | 一手到 A meld E_(d-1)(1)，目标值二仍未建立 | 待证 |
| M8,9 | 删除整个最终 2 到 X_d(4,2)=2 | 旧 |
| 末项删除 | 奇 spike、奇外侧总数，SG0；独立 DFA 闭包终态 2 | 旧 |

汇总严格为 **11 项旧输入 + 1 项新 Z + 2 项新 C = 14 项闭合，4 项待证**。D7 原本已经由旧 F 双零族解决，因此没有把它包装为本轮新进展。

所有中央参数替换均符合实际来源下界：d=5+2h；d-1=4+2h；d+1=6+2h；d+2=7+2h。尾部参数分别是明确的 q=0、1、2，或 n=4；没有借端点补充降低 Z/C/旧 Closure 的一般域。

## 4. 精确 mex 等价与依赖无环

D1 或末项删除给零，D9 给一。14 行都已在写出的输入契约下排除二，剩余四行只保留非二义务。因此

\[
G(X_d(4,4))=2
\quad\Longleftrightarrow\quad
\text{M1,2、M2,3、M6,7、M7,8 这四个孩子全部非二}
\]

对每个奇数 d>=5 成立。该等价不意味着候选 R、J、E 目标必须恰为二；这些目标只是可能的充分回复路线。

真实依赖次序为：固定旧输入 → 新 Z；固定旧输入与新 Z → 新 D/C 辅助链及 C 条带；这些输入 → 本 reduction。D/C 依赖 Z，因此“independent”在本稿的明确解释是独立于母目标 X_d(4,4)，并不是说两个新输入彼此没有依赖。本 reduction 未把 X_d(4,4)、R-prefixed X、A-prefixed E/J 作为输入；d=3 端点也未使用。

对两项新 C 回复的数学认证需连同独立 D/C Verifier 的结果阅读。此分工不会将尚未核验的 C 定理偷偷当成已完成的自评结论。

## 执行与可复现交付

最终固定哈希版本已实际执行，exit code 0。`observations.json` 包含全部输入 SHA/Git blob、八行 prefix 实际身份、18 行首手孩子与回复、153 对互异证明、域与来源、四个待证目标及无界 DFA 闭包。

实际运行命令：

```bash
python /workspace/scratch/261f044369bd/q_v4_reduction_fresh_verifier/verify_q_v4_reduction_fresh.py \
  --repo /workspace/scratch/261f044369bd/open-math-research \
  --reduction /workspace/scratch/261f044369bd/q_v4_reduction_final.md \
  --dc /workspace/scratch/261f044369bd/q_v4_dc_strip_final.md \
  --z /workspace/scratch/261f044369bd/q_v4_suffix_final.md \
  --out /workspace/scratch/261f044369bd/q_v4_reduction_fresh_verifier/observations.json
```

发布后在仓库根目录的公开命令：

```bash
python audit/crim4_q_v4_reduction_fresh_verifier_check.py --repo . --out /tmp/q_v4_reduction_fresh_observations.json
```

默认数学输入路径为 `research/CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md`、`research/CRIM4_Q_DC_PREFIX_X_STRIPS.md`、`research/CRIM4_Q_FOUR_LEFT_TWO_GAPS.md`。路径可由 `--reduction`、`--dc`、`--z` 覆盖；输出到 `/tmp` 避免覆盖封存观察。

| 交付 | SHA-256 |
|---|---|
| `verify_q_v4_reduction_fresh.py` | `a46eb87f5884e67f5694c9358a89883fe9727a6aa7f1307db97941f6a52bebd1` |
| `observations.json` | `1c3fc6ede650790d17640af9ce61373a60af3364e5b8a7b93b17b5bcc8d9bfbd` |
| `status_deltas.json` | `6ec26ae7b41f34a28d34ebd413b169eb33f5dfc4b4053b362222f26894dd3f47` |

本次没有 SG 递归、参数扫表、旧测试运行、作者 checker、Reviewer 报告、外部账号证据或完整 Q 定理声明。有限状态闭包只给 P/N 结论；正 nimber 使用明确的旧输入或另行核验的新输入。
