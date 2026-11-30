# Q v4 两零族与 d=3 端点：独立 Verifier 记录

## 结论

**批准这两份定稿在其明确写出的范围内作为新数学结果发布。P0=0，P1=0，P2=0。**

这是对新论证、全部新回复身份、引用域和依赖顺序的独立复核。旧命题作为固定提交中的已证明输入使用，没有重做旧证明；本记录不把代码执行等同于 Lean 形式化认证，也不把 P/N 自动机输出当作正 SG 值。

核验者未参与这两稿起草或 Reviewer 阶段，未读取 Reviewer 报告、作者 checker 或其他当轮审查输出。首次接收即核验两份草稿哈希，随后核验定稿哈希与精确字节差异。新增 D/C 条带与 18 项 reduction 表不属于本记录；它们另有独立证据。

## 冻结交付

| 文件 | SHA-256 |
|---|---|
| 原 suffix draft | `a5c4c360e2573be0544bcc82fa0403466b859d9e97e53ef78ded2adda26f54a4` |
| suffix final / `research/CRIM4_Q_FOUR_LEFT_TWO_GAPS.md` | `123ec6148083ada4af4b1b15d160027b31175b3b7eeca7fcdd7c4456d9e55a96` |
| 原 endpoint draft | `a81dfe6d67fb6b764cd582eb06b3e5ae118537277e77fb9b8e317c9a799505ec` |
| endpoint final / `research/CRIM4_Q_FOUR_LEFT_BASE_D3.md` | `d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd` |

两份定稿相对于各自冻结草稿均只有一处变化：

```diff
-**Status:** symbolic proof draft for independent review.
+**Status:** proved by complete symbolic mex arguments on the stated domains.
```

checker 对定稿回换该唯一行后，要求恢复字节的 SHA 等于原草稿 SHA。因此其数学内容不会因发布路径或 Status 变化而逃过本次核验。

所有旧输入均来自 `git show ab45922aec042178ac06f29c9feb0e1c6838ca04:research/...`；逐个记录 Git blob ID、SHA-256、字节数。公开 checker 每次重新读取固定 Git 对象并与硬编码 SHA 比较，不读取这些旧文件的工作树版本。完整输入记录见 `input_manifest.json` 和 `observations.json` 的 `input_hashes`。

## 两零族：全域而非样例

审查命题是

\[
G(P\diamond(d,1^p,0,1^q,0,1))=2,
\quad P\in\{D,R,C,A\},\ d\ge5\text{ 为奇数},\ p,q\ge0.
\]

新 checker 使用整数 affine 表达式和压缩的 `1^n` 块。所有块变量独立量化于非负整数；任何一步都没有先将它们赋为一小组数值。

参数域分割如下。

| 块边界 | 核验方式 | 新的全域单步 schema 数 |
|---|---|---:|
| p=0,q=0 | 精确等于旧同前缀 F_(d,2)(0)，验证引用域 | 旧基例直接输入 |
| p=0,q=1+v | 任意 v>=0 | 9 |
| p=1+u,q=0 | 任意 u>=0 | 9 |
| p=1+u,q=1+v | 任意 u,v>=0 | 12 |

每个非空块内的任意减量位置写成 `1^a,1,1^b`，因此块长为 a+b+1。给定实际块长 m 和位置 j，取 a=j、b=m-j-1；这是整个位置域的表达式分解。每个任意内部合并位置写成 `1^a,1,1,1^b`，块长为 a+b+2，位置域由 a=j、b=m-j-2 覆盖。a 或 b 等于零都在同一符号恒等式中。

生成器逐个覆盖：所有正的显式坐标减量、每个变量块内任意减量、每个变量块内任意相邻合并、全部相邻非空块边界、最终删除。零坐标不生成非法减量。

新零回复与后继合并采用恒等式 `0+x=x`，同时证明该零之后的坐标数至少为一，故无论后续可空块是否为空，实际回复总是一次合法相邻合并。这尤其覆盖 q=0 的相邻旧零以及新零落在变量块末端的情形。

30 个 schema 均生成了实际一手孩子与下一手回复，然后以规范化的符号块表达式比较目标。所有递归 Z 回复都验证了目标参数非负、d 仍为奇数且至少五，并且

\[
(p+q)-(p'+q')=1
\]

作为 affine 恒等式成立。唯一离开 Z 的后缀回复为同前缀 `F_(d-1,1)(q)`；d=5+2h 给出 d-1=4+2h，恰好处于旧定理的正偶数至少四域。

### 前缀与零/一见证

四个新前缀共有 24 个标记字母删除位置。checker 删除每个首手字母、实际检查其配对字母仍存在，再删除后者并规范化前缀。得到的前缀和 spill 全部与稿件表一致：

| 来源 | E 配对结果 | N 配对结果 |
|---|---|---|
| D | 空 | 空，d 增加 2 |
| R | S 或 D | 空，d 增加 4 |
| C | 空 | D 或 S |
| A | S 或 C | R 或 S，后者 d 增加 2 |

每个目标的前缀秩严格降低，spill 仅为 0、2、4。后缀作为任意以 E 开头、以 N 结尾的非空规范字保留；不存在通过取某个 p、q 样例来代替配对合法性的做法。首删位于前缀/后缀界面 N 时同样包括在内。

checker 还核验六个支持前缀（含空和 S）均由 EE、NN、ENEN tile 组成；其后读 EE 都到状态 2。新零见证后缀长度为 d+2p+2q+3，偶数、初始至少 EEE、终端至少 NN；新一见证后缀长度为 d+2p+2q+4，奇数、初始至少 EEE、终端至少 NNN。正值 1 来自 Four I.1 已证明的特定有限前缀 lift，而非任意 OAE 前缀的正值保持。

独立 DFA 核验使用固定旧对象中 17 状态表的静态常量；通过 AST 提取文字常量，没有导入或执行旧代码。对每个支持前缀，精确闭包检查语言

\[
P\ E^5(EE)^h N(EN)^pN(EN)^q,
\qquad h,p,q\ge0.
\]

状态图闭包而非参数循环给出 EE 重复的固定边 4→4、第一 EN 重复的 2↔8、第二 EN 重复的 5→5。追加不同终段后，对全部参数有：最终删除见证状态 2（P）、最终减量见证状态 5（N）、Z 母项状态 8（N）。后两项只做一致性检查；不从 N 推断 SG1 或 SG2。

### 全部内部右零排除

`Y_(d,p,r)=(1^4,d,1^p,0,1^r)` 分为 r=1 与 r=2+k 两个完备域。前者一次减 d 到旧 F1；后者一次减倒数第二个尾部一到新 Z_d(p,k)。符号 checker 实际构造了两类一手目标并检查目标域。因此 d 为奇数至少五、p>=0、r>=1 时全部这些内部右零孩子非 2，无需 p+r 奇偶限制。

这不把末尾右一减量后的终端零混入 r>=1 族，也不把 Z 的 d 下界降为三。

## d=3 端点：固定 C_* 没有被扩大成一般 c=2 定理

从 `(1,1,1,1,3,1,1)` 按三种原始增量规则独立生成恰好七次正坐标减量、六次相邻合并和一次末尾删除；全部 14 个孩子互异，与旧表代入 d=3 后逐项一致。

关键新回复为：

| 旧表行 | 孩子 | 实际单步 | 目标 |
|---|---|---|---|
| 5 | (1,1,1,1,2,1,1) | 减倒数第二个 1 | C_*=(1,1,1,1,2,0,1) |
| 6 | (1,1,1,1,3,0,1) | 减中央 3 | 同一固定 C_* |

固定基线 Closure 的定义与第 5 节明确给出该具体 C_* 的 SG2。它没有被误当成 `G(1^4,2,1^q,0,1)=2` 对任意 q 成立。

其余 12 行逐项核验旧引用的真实下界：两个零见证在 d=3 符合 odd-spike odd-total 域，DFA 实际终态分别为 14 和 2；两类一见证分别使用 OAE 终端零 lift 的 d=3,n=1 及 first-left-merge 的 odd d>=3；三个终端回复、C 回复与 terminal-two 回复均已在旧源中包含 d=3。两界面行代入的是 c=d+1=4，分别落在 even c>=2 和 even c>=4 域。

因此完整孩子列表含 SG0、SG1，且全部排除 SG2，mex 为 2。再与旧 odd d>=5 基例取并集，恰好得到所有 odd d>=3 的 `X_d(4,2)=2`。这里没有调用新 Z，也没有调用 E/J 或 X_d(4,4)。

新后果用 c=2+2h、d=3+2h 的符号身份独立核验：第五个左一与 c 合并到 `X_(c+1)(4,2)`；`(1^4,d,2,1)` 将 2 减至 1 亦到新基例。两个域均含端点、没有有限参数上限。

负向引用门检查还明确拒绝了四个不允许的外推：一般 A-F1 在 c=2；Z 在 d=3；旧 d>=5 基例直接调用 d=3；旧 Closure 排除直接调用 c=2。四项均被拒绝。

## 执行证据与复现

本轮新程序实际执行完成，exit code 为 0。保存的 `observations.json` 包括每个符号 schema 的源式、首手孩子、回复式、引用域、归纳量，24 个配对首删，六个 DFA 闭包边，完整 14 行端点分类、域负向控制和全部输入哈希。它不是仅打印 PASS 的摘要。

实际执行命令：

```bash
python /workspace/scratch/261f044369bd/q_v4_fresh_verifier/verify_q_v4_fresh.py \
  --repo /workspace/scratch/261f044369bd/open-math-research \
  --suffix /workspace/scratch/261f044369bd/q_v4_suffix_final.md \
  --endpoint /workspace/scratch/261f044369bd/q_v4_endpoint_final.md \
  --out /workspace/scratch/261f044369bd/q_v4_fresh_verifier/observations.json
```

发布 checker 后，在仓库根目录可用下列命令；输出写到临时文件，不覆盖封存观测：

```bash
python audit/crim4_q_v4_fresh_verifier_check.py --repo . --out /tmp/q_v4_fresh_observations.json
```

`--suffix` 与 `--endpoint` 可覆盖路径；省略时读取上表确定的两个 `research/` 发布路径。该 CLI 默认值是在数学执行后加入的路径包装，核心核验逻辑未变。

| 新证据 | SHA-256 |
|---|---|
| `verify_q_v4_fresh.py` | `87516e84e798c16257fd9135759bf0be424e19e7867fb54b43547e84e7893598` |
| `observations.json` | `5b266ddd818155100dad9b1e455a6212829b54dbcdede6f232c5879f6e644e3f` |
| `input_manifest.json` | `0e4ec5d59a5d5879b242d12261977cdde6fc83d297c377eca962bf2ec2aed3d2` |

禁止的方法全部未用：SG 递归、游戏树展开、参数扫表、旧测试重跑、作者 checker、自评报告。既有 P/N 定理的真实性和旧正值定理的证明本身仍是明确列出的输入。本记录不证明全 u=4 条带、一般 even-even X5、一般 Q 排除、exact Q=3 或原 staircase 结论。
