# terminal-D2：Fresh Verifier 独立核验报告

## 结论和接受边界

**结论：接受冻结稿的两个数学结果，严格限定在固定旧源合同之上。**

对每个固定而任意的奇数 \(d\ge3\)，接受

\[
G(1,0,0,1,0,0,d,1,0)=1,
\]

以及

\[
G(1,0,0,1,1,1,d,1,0)=1
\iff
G(1,0,0,2,1,d,1,0)\ne1
\ \text{且}\ 
G(1,0,0,1,1,d+1,1,0)\ne1.
\]

本报告**没有**证明任何一个残差不等式；没有证明 U=1、U!=2、
R=(1,1,0,1,1,1,d,1,0)=2 或原父 D3 闭合。稿内的 R 与任务中所指
相同完整九元组的上层位置仅是命名差异。允许接受的唯一上层事实是
该完整元组的 D2 操作确实得到 U。

这是一个在全新上下文完成的独立核验。没有读取作者 checker、运行
目录或探索记录，没有读取 Reviewer 的程序或报告，没有读取当前
root 的数学讨论。只读冻结稿与下面四个固定源；旧 Python 仅通过 AST
提取 `TRANSITIONS` 和 `ACCEPTING` 的字面量。源文档自身包含的历史
执行陈述不作为本报告证据。没有执行 SG 求值器、递归游戏树、数值
参数扫表、旧 checker、证书或 CI，也没有写入源仓库。

## 严重性分级

| 类别 | 发现 | 处置 |
|---|---|---|
| P0：稿件数学主张被反例或逻辑错误推翻 | 0 | 无阻断项 |
| P1：冻结稿范围内仍有需修正的可靠绕过或遗漏 | 0 | 无阻断项 |
| P2-MATH-01 | J、E 的值一可能性尚未排除；这是稿件明示的边界 | 接受等价归约，不提升为 U=1 或 U!=2 |
| P2-PROV-01 | 最早一次准备性源读取在 `frozenset` 字面量解析处失败；该调用没有捕获 UTC start/end 或原生 stdout/stderr 分流 | 原命令和工具回执保留，未知字段为 null；不把它冒充后续完整记录的运行 |
| P2-SCOPE-01 | 作者运行号及作者 payload 哈希未被读取核实 | 不认证其历史执行；以本 fresh verifier 的真实独立运行作为本结论依据 |

P2-PROV-01 不影响后续数学 checker 的完整执行证据，但意味着不能宣称
本包对所有准备性工具调用都有完整进程级记录。该边界已向 root
协调者报告，并得到按 P2 保留、不重启的明确处理意见。

## 1. 冻结输入与旧合同

冻结稿：`CRIM4_Q_ORIGINAL_D3_TERMINAL_D2_ONE_REDUCTION.md`。

SHA-256：`90938081c567fd7e56dc7a329d634bb79154fb6f6cecd4256b75351198abf05f`。

首先实际执行 sha256sum，结果匹配后才读取稿件。保存的平铺副本与此
哈希相同。后续每个独立程序也在解析前重新核验该哈希。

唯一旧源 pin：`afde3ffa4f9a7a2ece4b8443ca409950665c5148`。
每个源通过 `git show <pin>:<path>` 取得，先核验整个 blob 的 SHA-256，
再读取允许内容。没有依赖工作树当前文件。

| 固定源 | SHA-256 | 实际用途 |
|---|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 | §§1–2 完整操作及边界字编码 |
| research/crim4_family_automaton_check.py | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 | 仅 TRANSITIONS、ACCEPTING 字面量 |
| research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | 9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415 | Lemma 2 与 Theorem 3 的准确值一合同 |
| research/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md | 0b17e2660d89c2273a60a7b4dcda1410dc9707442ef96568c3658e851c992583 | equation (1)、§3 的准确 V=1 合同 |

本报告把上述旧合同的已接受地位作为固定输入；没有重新声称证明其
全部历史来源，也没有由作者的当前勾选清单创造额外数学假设。

| 合同 | 准确目标 | 准确适用范围及理由 |
|---|---|---|
| BareY | (d,1,0) | Lemma 2 的 n=1，奇 d>=3 |
| S2Y | (1,1,d,1,0) | Theorem 3；准确前缀增量 (1,1)，准确后缀 Y_d(1) |
| V | (1,0,1,0,d,1,0) | SIX_LEFT_D6_TERMINAL_SUPPORTS §3；奇 d>=3 |

独立由累计行长构造 S2Y 前缀：从上到下行长为 (2,1)，从左到右列高
为 (2,1)，所有奇数索引条目均偶，因此满足源文档 OAE 定义；边界字
为 ENEN。三次旧值一调用都保留原 d，没有替换成 d-1，没有在 d=3
调用参数 1，也没有借用“任意 OAE 前缀保留任意正 Grundy 值”的命题。

## 2. 独立完整操作重建与碰撞

新 checker 从 H 与 U 的完整元组出发，按规则生成所有正坐标减一、
所有相邻合并与最后坐标删除。只有减首坐标时新生的首零块被裁掉；
内部零和末零均保留。先以仿射坐标 (a,b) 表示 ad+b 精确分组，再对
不同组的所有两两组合解完整等式系统。因此没有用稿件提供的分组
数量作为生成边界。

| 表 | 正坐标减一 | 相邻合并 | drop | raw 总数 | 不同孩子 | 两两方程系统 | 零值行 | 回复排除一 | 开放残差 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| H | 4 | 8 | 1 | 13 | 8 | 28 | 6 | 2 | 0 |
| U | 6 | 8 | 1 | 15 | 12 | 66 | 8 | 2 | 2 |
| 合计 | 10 | 16 | 2 | 28 | 20 | 94 | 14 | 4 | 2 |

H 的重复操作组恰为 M12=M23=M34、M45=M56=M67、M89=drop。
U 的重复操作组恰为 M12=M23=M34、M89=drop。

全部 94 个“比较”是 94 个两元组相等的方程系统，不能误读成只有 94
条标量坐标方程。完整 JSON 保存了每一系统。H 中 19 对长度不同，
8 对有非零常数矛盾，1 对唯一候选为 d=0；U 中相应为 41、24、1。
两项 d=0 均不在奇 d>=3 域。因此没有漏记 d=3 或任何其他允许参数
处发生的碰撞。生成的每一组、完整元组、每一 DFA profile 都再与
冻结稿逐行比对，结果一致。

## 3. 回复确实从孩子出发

程序直接在下表“回复起点”上施加一项操作。它不从祖父位置执行
同名索引，也不搜索回复或展开孩子的下一层完整游戏树。

| 首步 | 回复起点：完整孩子 | 该孩子的操作 | 实际目标 | 值一依据 |
|---|---|---|---|---|
| H D1 | (1,0,0,d,1,0) | D1，裁首零块 | (d,1,0) | BareY |
| H M45/M56/M67 | (1,0,0,1,0,d,1,0) | M12 | (1,0,1,0,d,1,0) | V |
| U D1 | (1,1,1,d,1,0) | D1，裁首零 | (1,1,d,1,0) | S2Y |
| U D5 | (1,0,0,1,0,1,d,1,0) | D6 | (1,0,0,1,0,0,d,1,0) | 已先证明的 H |

最后一行第六坐标确实为 1；减后保留零，d 之前的两个零都存在。
依赖方向为旧 BareY/V → H → U D5 排除；U D1 独立使用旧 S2Y。
这没有循环、没有 U 或上层 R 的精确值前提。

另独立核验了 R=(1,1,0,1,1,1,d,1,0) 的 D2 精确到 U。
这是方向边，不是 R 的完整孩子表或 R=2 证明。

## 4. DFA 全域恒等式与真实中央 2

读取的 DFA 有 17 个状态，起态 0，E/N 两列，接受集
{0,1,2,4,10,14,16}。对每个实际孩子重新构造
u E^(d+b) v，计算 q=delta(0,u)、e=3+b、r=delta(q,E^e)、
delta(r,EE)、s=delta(r,v)。全部 20 行满足 delta(r,EE)=r。
因为 d=3+2n、n>=0，这些是整个无限域的精确转移证明，没有参数抽样。

| 表与中央减一行 | q | 实际种子指数 | r | delta(r,EE) | v | 终态 |
|---|---:|---:|---:|---:|---|---:|
| H D7：(1,0,0,1,0,0,d-1,1,0) | 10 | 2 | 2 | 2 | NENN | 2 |
| U D7：(1,0,0,1,1,1,d-1,1,0) | 10 | 2 | 2 | 2 | NENN | 2 |

所以 d=3 的中央 2 由其自身 DFA 种子证明为零。没有把某个 c>=4 的
正值定理向下外推。稿件中全部 14 个“0”行均终止在接受态 2。
其余行终态为 9 或 12，只提供非零信息，不能从拒绝态推出“不是一”。

J 的前缀增量 (1,0,0,2,1) 的行长为 (4,3,1,1,1)，列高为
(5,2,2,1)，不是 OAE。E 的前缀 (1,0,0,1,1) 同样不是 OAE，而且
它的中央 d+1 为偶数。源 Theorem 3 不能这样套用来删除任何一个残差。
本报告没有把这些不适用事实提升为 J 或 E 的精确正值判断。

## 5. 两个 mex 论证及 iff 的两个方向

H 的完整孩子集合包含零；另外两行各有合法值一回复，所以它们
本身不能是值一。所有孩子均避开一，因此 mex 恰为一。

U 的完整孩子集合已有八个零值行。D1、D5 两行由上节回复避开一。
剩下恰好 J 与 E。于是：

1. 若 J、E 都不为一，则 U 的所有孩子都不为一，而且零已出现，故 U=1。
2. 若 U=1，则任何直接孩子都不能为一；J 与 E 都是实际直接孩子，
   因而二者都不为一。

等价地，U!=1 当且仅当 J=1 或 E=1。一个残差等于一的可能性不会
损伤条件等价式，却会阻断“由这个归约得到 U=1”的路线。程序额外
保存了 J_is_one/E_is_one 四种布尔赋值下的逻辑真值表；这是 mex
条件的命题逻辑验证，不是给 J、E 求 SG 值，也不是数值参数扫表。

## 6. 真实版本与实际运行

| 版本 / 动作 | 真实执行 | 退出码 | 证据 |
|---|---|---:|---|
| acquire_sources_failed_v1.py（从原 stdin 命令准确保存） | 最初源读取；遇到 frozenset 包装后中止 | 1 | preinstrumentation/tool_result.json；未伪造 UTC 或原生分流 |
| inspect_sources_v2.py | 2026-12-01T01:50:19.773186+00:00 至 01:50:19.839641+00:00 | 0 | runs/20261201T015019.772484Z-87981897/ |
| verify_terminal_d2_v1.py | 2026-12-01T01:52:51.794866+00:00 至 01:52:51.862626+00:00 | 0 | runs/20261201T015251.794108Z-c043b6c2/ |

没有覆盖失败记录；没有将一次旧 run 改名为新 run。数学 checker
v1 只有上述一次本地实际运行；source inspection 是准备性读取，
不是第二次数学核验。后续 root 的最终路径复放须生成独立的新 run
记录，并标明它是同一冻结程序的复放。

两个完整记录的 run 目录均有 `program.before.py`、`program.after.py`、
`runner.before.py`、`runner.after.py`、`stdout.txt`、`stderr.txt`、
`run.json`。对应源码前后哈希相等；stderr 为空。输入 pin、四个源
blob 哈希、稿件哈希在结果 JSON 中保存。

| 稳定对象 | SHA-256 |
|---|---|
| verify_terminal_d2_v1.py | 57caf88b740a7ee62d7a5b22c1db7212ef4ab0cacd3ab058a8784eef92d8b90e |
| run_recorded.py | 291cc62071d86f174f4a0549a3a4759bb0f4965309b7f7a46932813a2e3e5a1a |
| inspect_sources_v2.py | 8b58c3e2908710b96549bbc349817aad4a33941bfd0f327ea572e975ec2aa988 |
| 本次数学 payload | b960df716424654f5c5b2dc924890c7124a4d2f590a0fca9625b9bae4aa2932a |
| 本次 verifier_v1.json 整文件 | b762e71c5553ee4ec99679f62c38348eeb0f174b4360f5505a083d2eb56fab48 |

稿件声称的作者 payload 哈希不属于本 verifier 的同一序列化格式，
不拿它与本 payload 机械比较，也不以作者成功输出代替本次独立运行。

## 7. 复放接口、冻结约定及允许变化项

checker 是纯标准库单文件。接口：

```bash
python3 verify_terminal_d2_v1.py \
  --repo /absolute/path/to/open-math-research \
  --proof-dir /absolute/path/to/directory-containing-frozen-manuscript \
  --output /absolute/path/to/new-result.json
```

**--output 是一个新的 JSON 文件路径，不是目录。** 已存在则拒绝
覆盖。`--proof-dir` 只需包含冻结稿的原始文件名；checker 本身只读
这一稿件及 Git pin 上四个固定 blob。输入不要求位于最初路径。

如使用随包 `run_recorded.py`，接口为：

```bash
python3 run_recorded.py \
  --run-root /absolute/path/to/new-run-root \
  --script /absolute/path/to/verify_terminal_d2_v1.py \
  --repo /absolute/path/to/open-math-research \
  --proof-dir /absolute/path/to/clean-flat-proof-directory \
  --output /absolute/path/to/new-result.json
```

该准备性 runner 会对 proof-dir 内所有平铺文件计算输入哈希；因此
使用此 runner 时请给一个只含允许输入的干净目录。也可由 root 的
等价记录器直接调用 checker；不要把有其他研究文件的整个 research
目录交给本 runner 去遍历哈希。此限制不影响 checker 自身严格限定的
读取范围。

最终路径复放时要求以下稳定对象逐字节或逐结构相同：冻结稿哈希、
数学 checker 源码哈希、固定 pin、四源哈希、`mathematics` 整个对象，
以及 `mathematical_payload_sha256`。payload 的定义是对 `mathematics`
做 UTF-8 JSON 序列化：`sort_keys=True`、`separators=(',', ':')`、
`ensure_ascii=False`，然后 SHA-256。

允许变化的字段只涉及实际环境和运行证据：

- 结果 JSON 的 `execution_metadata.repo_path`、`proof_dir`、`output_path`。
- run.json 的实际 argv 中路径、runner_argv、cwd、UTC start/end、run_directory、
  input_files 的路径、output_file；若平铺目录仅保留稿件，输入清单中
  冗余规则副本可缺席，四个 pin blob 的数学输入不变。
- 路径变化引起的结果 JSON 整文件 SHA、run.json SHA、manifest SHA。
- 新运行自身的可执行文件绝对路径和随机 run 目录后缀。

不能允许数学字段、源哈希、源程序内容或退出状态悄然变化。
不要求路径依赖 JSON 整文件哈希相同。新运行 stdout 不含路径与时间，
在同一冻结程序下应相同；实际 stdout/stderr 仍须各自原样保存。

## 8. 文件清单与封存

`MANIFEST.json` 列出本目录全部交付文件的相对路径、字节数、SHA-256，
其中只排除 manifest 自身及其单独哈希文件以避免自引用。完整 manifest
自身的哈希保存在 `MANIFEST.sha256.txt`。报告、源码、冻结稿、失败
回执、每个实际完整 run 的前后快照及 stdout/stderr 均纳入清单。

本报告以 `verifier_v1.json` 的逐行和逐对原始数学记录、上述唯一数学
实际运行，以及四份准确固定源合同为依据。独立结论到此封口。
