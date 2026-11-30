# 五份六左、二右冻结材料的独立数学核验

**Verifier:** /root/six2_fresh_verifier，fresh-context，与作者及 Reviewer 分离。  
**固定 accepted HEAD:** 5275716774783ba7434176e07e4f6d64d6062fac。  
**结论:** 接受下列五份材料的实际 scope，中央稿接受 R2。**没有证明 \(G(X_5(6,2))=2\)，也没有关闭该主目标。**

## 1. 接受范围

| 稿件 | 独立接受内容 | 保留的开放条件 |
|---|---|---|
| A：主父项 | 奇 d≥3 的完整十八子表、八项既有排除、精确十项 no-two 剩余条件及 P/N | 十项条件未证明 |
| B：M56/M45 | M56 实际既有 SG=2 回复；M45 terminal candidate 的完整十四子表与条件 mex；失败 S2 shortcut | M45 与候选 L=2 未闭 |
| C-R2：中央 | 指定新 SG=1 支持与八个 extended even rows；偶 c≥4 的 \(G(X_c(6,2))=1\iff G(X_c(5,2))\ne1\)；右接口回复与 K 表 | 五左条件、c=4 中央 child、K 的 even-F 回复均未闭；不扩到 c=2 |
| D：zero-reply obstruction | 奇 d≥3 的 \(G(2,0,1,1,d,0)=1\)、\(G(1,1,0,1,1,d,0)\ne1\) 及实际失败回复 | 不赋 E5、其 D3 child 或主父项精确值 |
| E：M12/E5 | 指定 terminal-zero 支持、七个实际 0/1 下界；M12 子项 L 的 \(G(L)=1\iff G(T)\ne1\)；E5 六闭八未闭表；三项失败证书及被拒绝 P 猜测 | I/E5、T、M12 的前提仍未证明 |

同名 L、T、H 按稿件区分，检查器使用 A 至 E 命名空间。

## 2. 独立性与输入绑定

每份交接正文均先验 SHA-256，再阅读。未读取作者 checker、作者 JSON、作者日志或任何 Reviewer 文件/结果。仅复用固定 accepted 数学源；旧 Python 文件只经 AST 读取字面转移常量与接受集合，从未 import 或执行。

12 个 accepted 输入的工作区字节逐一等于固定 HEAD 的 git-show 字节。其哈希、字节数和提交绑定见 INPUT_HASH_MANIFEST.json。已接受的旧证明、测试、证书和 CI 均未重跑。

| 冻结对象 | SHA-256 |
|---|---|
| A | 8c505c73dd2cd9f411cd2b1a5db2598c34bf90e7ed9644c077af7c83ca02bd8c |
| B | 8696f01d11c7a778e0d9bb2ee601af0cd52fd7c401a14a5fe3bf57d30c7adf4b |
| C 原 R1，保留 | 87a6b927b991a388f986a58dd428273a9e5f01991828e6ca57fc7907189e5381 |
| C 接受 R2 | fea226a348761d6acffeed8a9efbbbb30c37bf187f4cb2f423194dad0c72e26a |
| D | 4eb8d10a9c5c063d340acbc156072cd59254ad3680afbe87b48f1d0a622f5310 |
| E | 4e9b338fff29837cdc060a91d292b93739adcda763f827ab25b1ed69e2e5169f |

## 3. 实际执行

独立 checker 完整执行一次，实际子进程退出码 **0**。标准输出 750 行，标准错误为空。命令及真实返回分别保存在 RUN_01.command.txt、RUN_01.stdout.txt、RUN_01.stderr.txt、RUN_01.exit_code.txt。第五份稿在首次完整执行之前加入；没有为新增稿、R2 或发布重跑已完成表。

| 分组 | 完整符号族 | 原始操作数 | 各族内部去重 child 数之和 |
|---|---:|---:|---:|
| A | 1 | 18 | 18 |
| B | 1 | 14 | 14 |
| C | 28 | 339 | 298 |
| D | 2 | 22 | 18 |
| E | 11 | 143 | 130 |
| 合计 | 43 | 536 | 478 |

共检查 3229 组两两仿射相等方程、89 条实际回复、26 条旧正值输入记录、81 个依赖节点。1453 项断言，失败 0。478 是按族去重后再求和，并非跨族全局不同位置数。

增量表示为 ax+b，完整一步表只对白名单内的 43 个指定 family 生成。回复只应用明确指定的单个操作，不枚举回复后的树。碰撞以精确有理数联立所有坐标方程，包含 d=3、c=4、E 支持 c=2 端点；没有额外域内碰撞。

DFA 证明把变量指数写成最小合法指数加 2k，再求 seed 的有限 EE 轨道并读固定 suffix。本次每个变量行的 EE 轨道实际都是单点固定轨道。全部公开 seed/suffix/终态与独立结果一致。P 只表示零、N 只表示非零；未由拒绝态推导特定正值。

检查器没有 SG 求值器、SG 递归、游戏树展开/搜索、参数抽样扫表或旧程序执行。条件逻辑仅核对 mex 的 0/1/2 存在及排除条件，不对 unknown child 求值。

## 4. 正值、回复和条件逻辑

**A：**十八项完整且不同。D1/末删除为零，D9 为 Old 指定 OAE-terminal-zero 的一见证。D2、M56、M67、M78、M89 的五个实际 SG=2 回复全部合法，目标参数 d 或 d+2 在既有域内。因此精确剩余行为 D3、D4、D5、D6、D7、D8、M12、M23、M34、M45，未因其它条件稿而删除。

**B：**六个 P 行 D3、D6、M23、M34、M45、M56 与两个额外 no-two 排除正确。M67 有三个实际 0/1/2 回复，故至少 3；末删除 child 有 SG=2 回复。剩余六行 D1、D2、D4、D5、D7、M12 必须避 2，一见证只能在这六行或末删除行中。正文 iff 完整。W 的 shifted suffix 实际为零，不满足旧 S2 引理的相同正值前提。

**C-R2：**五个 V/U/R/W/R0 的 A/B terminal families 以及 T/J 的 B/C families 的完整表全为 P。S 的 A/B families 的两个非 P child 有实际到先前 R0/W family 的 SG=1 回复。八个 extended even rows 的非 P 名单和全部回复吻合；均有零、无一，确实为 1，未使用五左接口。

一般 OAE prefix 的特定 (c,0,0) lift 通过独立裸 suffix 全表、EE 初始保护、偶 spill 保持 c≥4、Old 3.1 与 Old 3.2 配对/存活结论成立。行配对使全词长减 2；列配对减 2+t，其中前导 N 裁切数 t≥0 为偶数，故强归纳严格下降。S6 和使用到的 S 的 OAE tile 分解已核。

中央 H 的十八项是十个 P、七个有已证 SG=1 回复、唯一未闭 D1。因此其 iff 严格成立。c=4 对应所选 d=5 父项的中央 child；不声称 c=2。K 的 17 操作/16 child 与唯一零旁碰撞正确；even six-left F 的精确 2 没有被当作输入。

**D：**V* 的十操作/八 child 中，七个不同 child 为 P，另一项有 accepted even-V=1 回复，故完整 mex=1。参数 d-1 是偶数且至少 2，包括 d=3 端点。Delta 的十二操作/十 child、两组重复与 M12→V* 实际回复正确。它只否定指定的 E5-D3 terminal decrement 证书。

**E：**四个 P_i 支持、两个 odd double-zero 支持、两个 even terminal-zero 支持及 shifted H 均有完整 SG=1 证明；even 支持覆盖 c=2，无参数零归纳。M12 的十六项恰为八个 P、七个具有实际 0/1 选项的 child、一个未闭 T。七个下界仅为至少 2，未冒充精确 2。

E5/I 的十四项中，D1 与末删除为零，D2、M45、M56、M67 有四个实际旧 SG=1 回复。八个未闭行恰为 D3、D4、D5、D6、D7、M12、M23、M34。三项失败证书的实际 moves 均正确：B 的 two-right 版本有 SG=2 option；I1=S7 有固定 K=1 option；shifted J 有新 H=1 option。D4、M12、M34 三个 P 猜测均被统一最终状态 5 否定，未推导其正值。

## 5. 旧正值定义域与依赖

| 输入 | accepted 域与实际调用 |
|---|---|
| FourBase SG=2、OddSix SG=2 | 奇参数≥3；本次 d≥3 或 d+2≥5 |
| Old Theorem 3 | OAE prefix、奇 spike≥3、奇 tail length≥1；本次 tail 恰为1，spike 为 d 或 c-1≥3；S4/S6/固定 R 均核 OAE |
| Evenrow V/U/R/W、S | 偶参数≥0；本次 c≥4、d+1≥4 或 d-1≥2 |
| Evenrow T/J、six-left even row；Four (3,1,c) | 偶参数≥2；本次 c≥4 |
| Interface | 正奇参数值1，正偶参数值2；本次 d、d+2 或固定2 |
| Four odd row | 正奇参数；本次 d+2≥5 |
| Four S5、SixLeftEvenBase K | 精确固定 tuple，未扩展到其它 staircase |
| TerminalTwo | 奇 d≥3，同一 d |

E 的新 even0 支持以 c=d+1 显式实例化，检查下界与奇偶后复用，没有重跑该表。81 个登记证明节点完成拓扑排序；主父项、B.L、C.H、E.L/T/I 或 open F 的精确值均未作为支持前提。一般 OAE lift 的合法严格归纳单独处理，无同参数循环。

## 6. 原 R1 发现与 R2 绑定

**F1，P2 证明措辞精度：**原 C-R1 §2.1 的 “The total word is shorter by two letters” 作为精确长度陈述不成立。取 mu=S2，有两个指定合法递减：
\[
(1,1,c,0,0)\longrightarrow(1,c,0,0)\longrightarrow(c,0,0).
\]
全词长从 c+7 变为 c+3，实际减 4。这不否定严格下降或 theorem，但否定“恰减2”的措辞。

R2 改为 “shorter by at least two letters”，并说明 trimming 可额外删除 leading Ns。实际哈希和精确字符串替换等式证明 R2 除该处外没有改动。正确下降为行 -2、列 -2-t（t≥0），足够强归纳。接受 R2，保留 R1 哈希、反例和发现记录；没有把数学措辞修订冒充发布编辑。

## 7. 失败记录与证据封存

完整新数学 checker 首次执行即退出 0，没有隐藏失败运行。此前一次 AST 常量提取尝试退出 1：旧第二 DFA 源用 frozenset 包装字面接受集，直接 literal_eval 整个 Call 节点被拒绝；后续只读其字面参数，并读 TRANSITIONS 字面 tuple，没有执行 Call。真实返回转录见 PRELIMINARY_AST_LITERAL_FAILURE.txt。该读取适配失败不是数学反例，也不计入通过断言。

完整证据由独立 checker、输入 hashmanifest、independent_evidence.json、RUN_01 的命令/raw/退出码、本报告和前置失败转录组成。SHA256SUMS.txt 封存这些数学证据，排除自身、__pycache__ 及未来 publication/。

后续发布只在 publication/ 内检查已接受冻结字节、允许 diff 与 scope，不改本数学包，不重跑已完成数学。本 Verifier 未修改作者材料或仓库。
