# Round 4 独立发布证据核验

## 判定

**通过，限于本次冻结发布材料的证据一致性与公开命令复现。** 未发现新 P0、P1 或 P2。三份数学稿及两份审阅报告并非本核验者所写；本次没有重新开展数学研究，也不是外部同行评审或形式化核验。原目标仍是全 n≥1、全简单无向图 G 的 `per(I+Adj(G))≥H(G)`，仍未完成。

| 严重性 | 新发现 | 既有限制 |
|---|---:|---|
| P0 | 0 | 无发布声明被本次证据核验否定 |
| P1 | 0 | 无需先修复的发布证据缺口 |
| P2 | 0 | 保留下述三类已声明范围限制，不视作新增缺陷 |

## 1. 输入、仓库与历史字节

先核 `REVIEW_INPUT_SHA256SUMS.txt` 自身 SHA256：

`84308bf4a428533538a452a1518caa94b85eb39ca203568ee117c5a2a9d8a3ca`

匹配后才读取清单并核验全部 **18/18** 输入，再阅读材料。两次公开运行结束后，18 个输入和 manifest 的哈希全部不变。逐项前后哈希在 [results.json](results.json)。

- HEAD：`1fe7efee57076d13514481855fd788df165677ed`；分支：`narayanan-01-20261201`；仓库为 shallow，不以缺少 local main 判失败。
- 相对 HEAD 的跟踪文件差异仅有 HANDOFF 和 STATUS；未跟踪项仅为三份新稿及 round4 证据，均在允许范围。运行前后变更清单相同。其余跟踪文件，包括 Lean、Main、Lake/CI、CRIM 和前三轮材料，均未改动。
- HANDOFF 最后一个 `## Current live state — 30 November 2026 (UTC+8)` 至 EOF 为 **16619 字节**，SHA256 为 `1791c4e6d0f0ef09ceffb5e297e3a596acf4c97ae1da5e2e76565fcfc43641b4`，与 `git show HEAD:HANDOFF.md` 对应原段逐字节一致。
- 当前发布面共核 30 个本地 Markdown 链接，无意外缺失。README 明示待生成的 `PUBLICATION_SHA256SUMS.txt` 和 `verify_bundle/` 按交接要求排除。旧 manifest 没有用于验证本轮 HANDOFF/STATUS。

## 2. 公开命令实际复现

从仓库根目录各运行一次：

```bash
python3 audit/narayanan01/round4/review_spectra/check.py --pentagon-note research/NARAYANAN_01_PENTAGON_AB.md --even-note research/NARAYANAN_01_EVEN_SKELETON_HALL.md
python3 audit/narayanan01/round4/review_joint/check.py
```

| 命令 | exit | stdout | stderr | 与原归档 stdout |
|---|---:|---:|---:|---|
| review_spectra | 0 | 2455 字节 | 0 字节 | SHA256 相同 |
| review_joint | 0 | 5186 字节 | 0 字节 | SHA256 相同 |

完整 stdout、stderr、退出码与时间均只存于 [raw_run.log](raw_run.log)。实际输出含逐项计数，不只是 PASS 字样；README 的十项观察均与本次输出一致，包括混合五环总权 12/11、4+6 谱负载 19/30、共同 T4/T44/T6 负载、a=0 无入边及旧桥各类度数。没有再运行候选 `check_local.py`、前三轮程序、Lean/Lake、CI、`git diff --check` 或任何可选新增数学测试。

## 3. 发布口径交叉核对

核对对象：HANDOFF 当前前缀、STATUS、round4 README、两份 review 及三份新稿的结论/范围。

| 项目 | 一致的准确口径 |
|---|---|
| 用户 L5 | Δ≥3、k≥Δ+2；同一逆槽先确定五点集 U，q=0/q>0 在该槽互斥；24 指全部有向 Hamilton 五环，含不同循环次序 |
| 三族共同容量 | Δ≥5、k≥Δ+2 的 S3∪S5∪S34，真实 T4 上合计 S3/S34，真实 T6 上合计 S5/S34；没有复制目标或分族拼接 |
| Δ=4 扩展 | k≥7 覆盖完整三族；k=6 只额外覆盖有至少一条 F 对角线的 S34，并保留全部 S3/S5；两条对角线均为 G 边的 S34 未闭 |
| 一般谱 | 满足 Φ 阈值的所有合格源谱使用同一目标负载；它是另一完整证书，不可与三族证书直接叠加 |
| 全偶单点目标 | G 为空、每个奇数 n≥7 的受限目标容量不足，源/目标比无界；这不是 Narayanan 反例 |
| 旧桥例 | 仍未通过；部分 S34 有 D/T33 输出，不等于九个 A_D 与非空残路 B 的共同容量已解决 |
| 原目标与验证状态 | 全 n、全 G 目标未完；新证明没有 Lean/CI；只保留历史已编译范围；不作外部同行评审或原创性认证 |

## 4. 保留的 P2 范围限制与责任边界

1. 原目标、低 Δ 混合边界、不合格谱、其它长环组合、多个奇环负源、非空残路及目标竞争仍未完成，旧桥碰撞仍未修复。
2. 两个完整证书各受自己的源域约束；后续并表仍需重新证明共同目标负载。
3. 本次仅为内部发布证据核验；新数学结果未形式化，#20 仍作为证据缺口记录。冻结材料记载其未关闭、无评论；本核验者未进行 issue 操作。远端状态核对由协调者承担。

本核验只写指定输出目录；校验清单见 [SHA256SUMS.txt](SHA256SUMS.txt)，其中按惯例不包含清单自身。
