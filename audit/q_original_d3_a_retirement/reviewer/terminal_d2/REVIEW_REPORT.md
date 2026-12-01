# 终端候选 D2：H=1 与 U 的两条件归约独立审查

## 接受决定

**ACCEPT。未发现未解决的 P0/P1/P2 数学缺口。**

冻结输入 `CRIM4_Q_ORIGINAL_D3_TERMINAL_D2_ONE_REDUCTION.md` 为 11,158 bytes，SHA-256 `90938081c567fd7e56dc7a329d634bb79154fb6f6cecd4256b75351198abf05f`。先重算哈希再读正文；所有旧数学源固定于 `afde3ffa4f9a7a2ece4b8443ca409950665c5148`。

接受范围恰为奇 d>=3 上：

- H_d=(1,0,0,1,0,0,d,1,0)=1。
- 对 U_d=(1,0,0,1,1,1,d,1,0)，有逐点精确等价 **U_d=1 iff J_d!=1 且 E_d!=1**。
- J_d=(1,0,0,2,1,d,1,0)，E_d=(1,0,0,1,1,d+1,1,0)；两个条件都未证明。等价负式 U_d!=1 iff J_d=1 或 E_d=1 也成立。

不接受 U=1、U!=2、终端候选 R=2 或原父 D3 闭合。这里 R 仅指九坐标 (1,1,0,1,1,1,d,1,0)，不能与另一稿的六坐标 R 支持按名称合并。U 也不是之前 A-D2/F 稿的同名族。

Reviewer 未起草或修改正文，未打开作者程序/执行文件、fresh 程序/结果、R2/Z3 或六候选探索。重新构建一个独立窄数学程序；通用执行记录器只保存实际运行。前两个独立数学包及其原运行保持冻结，本稿没有被混入其接受范围。

## 1. 四份固定源和真实正值调用

已实际读取规则、字面 DFA、`CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` 与 `CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md`。四份源的实际 SHA-256 与正文绑定完全一致，保存在 observations.json。采用旧 P/N 定理与精确旧值，不重新证明其完整传递依赖，也不执行旧源程序。

BareY=(d,1,0)=1 来自 Positive Auxiliary Lemma 2 的真实 n=1，奇 d>=3；S2Y=(1,1,d,1,0)=1 来自 Theorem 3，只取精确 prefix (1,1) 与同一 suffix。该 prefix 的 top-to-bottom rows 和 column heights 都独立算得 (2,1)，奇索引项为偶，word 是 ENEN；确为完整左侧 OAE prefix。没有一般正值 prefix 保持原则。

旧 V=(1,0,1,0,d,1,0)=1 来自 D6 Terminal Supports §3 和 (1)，原文明确域是全部奇 d>=3，不只较大的参数。三种旧调用均保留原 d，包含实际 d=3，没有 lower-bound 外推、c=2 正值猜测或参数一基例。

## 2. 两张完整表与全域零证书

独立由规则生成源的全部正坐标递减、所有邻接合并与 drop，元组及分组逐行与正文相符：

| 表 | Raw | 表内不同子 | 唯一重复组 | 表内仿射对 |
|---|---:|---:|---|---:|
| H | 13 | 8 | M12=M23=M34；M45=M56=M67；M89=drop | 28 |
| U | 15 | 12 | M12=M23=M34；M89=drop | 66 |

全部 94 个不同表行的仿射方程系统在奇 d>=3 无额外碰撞，包括 d=3。内部及末尾零保留，initial decrement 只去掉实际新 leading 零块。

程序只用 AST 读取旧字面 TRANSITIONS/ACCEPTING，独立从每个生成元组提取 u E^(d+b) v。以 d=3+2n 的真实最小指数核对 q、r、EE(r)=r 和尾状态；**20 个全域 profiles** 与正文完全一致。所有中心 d-1 的 seed 实际为 2；未通过有限参数取样作外推。

H 的六个零行为 D4、D7、D8、M12/M23/M34、M78、M89/drop。U 的八个零行为 D4、D6、D7、D8、M12/M23/M34、M56、M78、M89/drop。状态 9/12 的拒绝不被用来赋精确正值。

## 3. 五条实际边与 H 完整 mex

以下实际边均独立逐坐标验证：

| 源或所列子 | 操作 | 实际目标 |
|---|---|---|
| H 的 D1 子 (1,0,0,d,1,0) | D1 加 leading trim | BareY=(d,1,0)=1 |
| H 的 M45/M56/M67 公共子 (1,0,0,1,0,d,1,0) | M12 | 旧 V=(1,0,1,0,d,1,0)=1 |
| U 的 D1 子 (1,1,1,d,1,0) | D1 加 leading trim | S2Y=(1,1,d,1,0)=1 |
| U 的 D5 子 (1,0,0,1,0,1,d,1,0) | D6 | H_d=(1,0,0,1,0,0,d,1,0)=1 |
| 终端候选 R=(1,1,0,1,1,1,d,1,0) | D2 | U_d=(1,0,0,1,1,1,d,1,0) |

两条 H 回复只用已经接受的旧一值。H 有实际零子，其余两个非零行都有一值选项，故不能为一；完整八行排一，mex=1。H 在 U 之前独立成立，不假设 U 或终端候选的值。

U 的两条回复从其实际孩子开始。一值 H 不是 U 的直接选项；不能把 U -> D5 子 -> H 两步误算成 U 的一值选项。所有 positive targets 均沿原奇 d>=3，依赖是旧 BareY/V -> H -> U-D5 排一，另旧 S2Y -> U-D1 排一。没有归纳或相互假设。

## 4. 条件等价的两个方向

除 J 与 E 外，U 的十个不同孩子已全部排一：八个零和两个有一值回复的子。U 同时有一个不依赖任何条件的实际零选项。

若 U=1，则没有任何选项可等于一，所以 J!=1 和 E!=1 都必要。反之，若两个条件同时成立，完整 12 行均排一而零存在，mex 恰为一。故逐点 iff 方向完整。

负式同样成立：J 或 E 有值一就阻止 U=1；若 U!=1，由实际零选项可知 mex>=2，必有一值选项，而其他十行已排一，故该一值必来自 J 或 E。

量词是每个固定任意奇 d>=3。要得到全域 U=1，须同时证明 J 与 E 在整个相同参数域排一；这里没有消去其中一项的归纳。E 的坐标 d+1 虽为偶且 >=4，不能仅凭这点调用未给出的 even positive theorem。

所以本稿没有证明 U!=2。若将来两个条件完成，U=1 可排除终端候选的这一 D2 选项值二，但仍不直接证明整个候选=2。对原父的新增闭合数仍为零。下一精确缺口是 J_d!=1，并保留 E_d!=1；给 J 或 E 赋值一会否定 U=1 路线，找到它的一值回复才可证明该项排一。

## 5. 实际独立执行证据

本包唯一数学执行 `run_001` 开始于 `2026-12-01T01:51:47.117972+00:00`，结束于 `2026-12-01T01:51:47.199163+00:00`；实际 **exit 0、stderr 0 bytes**。执行前保留完整 `script.before.py`；脚本和稿件前后哈希相同。没有丢弃、覆盖或追溯重标运行。

| 对象 | SHA-256 |
|---|---|
| verify_terminal_d2.py / script.before.py | a0fb141e294a1a9a57101f3b7869581817bdc86f4ddf3d39dcf191b22bddcbdf |
| record_run.py | 3d7ba1e9eaa9b4cb7351d5b722df2e7751079f707a9f2d0f0c9dd9eb94716a78 |
| run_001/observations.json | c6c1ff2d59ececfde23d86930bcb68929cb50723afa59a48a532a0b49d7be0a2 |
| run_001/stdout.txt | 3e8a8a672ac0dca35f13cc579b9d8765e4e23643696b363d34a9eafe666b5c43 |
| run_001/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |

真实 argv、时刻与退出码在 execution.json。解释器为 `/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python`，脚本为本包 verify_terminal_d2.py；实际参数：

```text
--repo /workspace/scratch/41e6a1a96562/open-math-research
--proof /workspace/scratch/bd9537b63cd9/y_reply_draft/CRIM4_Q_ORIGINAL_D3_TERMINAL_D2_ONE_REDUCTION.md
--output /workspace/scratch/bd9537b63cd9/a_retirement_review/terminal_d2/run_001/observations.json
```

复现使用本包 record_run.py 对同一脚本及源输入另指定新 run 目录，不覆盖原证据。数学 manifest 绑定报告、脚本、快照、执行回执与 stdout/stderr/结果。程序提供精确结构证据，两个 iff 方向与用途边界由本报告独立审查。

范围为 **2 表、28 raw、20 表内行、94 pairs、20 EE、4 回复+1 方向边、1 个新 H 完整 mex、1 个 U 条件归约、0 原父增量**。无完整 R/Y 表、其他候选探索、SG 求值、递归树、参数扫表、旧 checker 或 CI。本报告与前两数学包及后续导航独立冻结。
