# 原父 D3 终端路线的 B/T 支持：独立审查

## 决定

**ACCEPT：B_d=(2,0,1,1,1,d,0)=1 与 T_d=(2,0,1,1,1,d,1,0)=1，均为奇 d>=3。未发现未解决的 P0/P1/P2 数学缺口。**

冻结稿 `CRIM4_Q_ORIGINAL_D3_TERMINAL_M12_SUPPORT.md` 为 9,530 bytes，SHA-256 `57547ae68363096547abf7863a68acbce818ecedbcdbc942b1e43e045a13bd7e`。先核对哈希，再阅读正文。唯一旧数学输入是 afde3ffa4f9a7a2ece4b8443ca409950665c5148 的游戏规则及接受的 P/N 自动机；实际源 SHA-256 分别为 `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` 与 `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66`。

Reviewer 未参与起草，未修改正文，未打开作者程序、执行文件、其他研究者程序或 R2/Z3 探索。正文所列作者执行摘要不作为接受依据。本次独立新写数学检查器；仅复用自己的通用执行记录器，其用途只是保存实际 argv、快照、时间、退出码及输出。

## 完整表和全域分类

独立从规则生成全部正坐标递减、所有邻接合并和 drop：

| 表 | 原始操作 | 表内不同子 | 唯一重复组 | 表内仿射对 |
|---|---:|---:|---|---:|
| B | 12 | 10 | M12=M23；M67=drop | 45 |
| T | 14 | 12 | M12=M23；M78=drop | 66 |

所有生成元组与稿件逐行一致。两表第一坐标为 2，D1 只变为 1，无 leading trim；第二坐标零与末零不可递减；合法 merge/drop 保留或删除零的位置正确。111 个表内仿射方程系统在整个奇 d>=3 域无未列碰撞，包括 d=3；行数为各表内累加，不主张跨表全局不同。

检查器从实际元组重建 u E^(d+b) v，在 d=3+2n 的最小指数验证种子状态和 EE(r)=r，全部 **22 个 profiles** 与正文一致。正文嵌入的转移元组也与固定旧程序的字面 TRANSITIONS 完全相同；仅 AST 读取数据，没有导入或执行旧函数。

B 的全部 10 行都到接受态 2，故所有实际选项的值为零，mex=1。特别是 D1 首增量只剩 1 的子，以及去掉末零、不再以 NN 结尾的子，均有自己的全域接受证书，没有被漏掉。

T 的 11 行为零，唯一剩余行是共同 M78/drop 子 H_d=(2,0,1,1,1,d,1)，其状态 8 只说明非零，不用于赋正值。H 的真实 D7 将末尾 1 变为保留的末零，恰到 B_d=1，所以 H!=1。T 因而有零选项且全部选项排一，mex=1。依赖顺序是 B 完整 mex 后供给 T；没有相互假设。

两表中央最小参数 d-1=2 均直接由本表的 EE 固定种子得到零。没有 B1/T1、归纳、旧正值调用或一般正值 prefix-preservation 假设。

## 三条实际边及应用边界

独立重建并核对的边为：

1. H_d=(2,0,1,1,1,d,1) --D7--> B_d=(2,0,1,1,1,d,0)，一条支持回复。
2. Y_d=(1,1,0,1,1,1,d,1,1) --D9--> R_d=(1,1,0,1,1,1,d,1,0)。
3. 这个九坐标 R_d --M12--> T_d=(2,0,1,1,1,d,1,0)。

后两条只是两条明确方向边；未展开完整 R 表。T=1 意味着 **R 的 M12 选项本身排除二**，并提供 R 的一值选项。它不意味着 R!=2，更不意味着 R=2。Y 的 D9 因此尚未成为已证值二回复；本报告不赋 R 或 Y 精确值，不关闭原父 D3，原父台账不增。

这里的 R 仅指所写九坐标终端候选，不能与其他稿件的同名短族混用。任何 R2/Z3、完整 Y/R 探索及其他候选都不在本包接受范围。

## 实际独立执行

唯一数学执行为 `run_001`，开始 `2026-12-01T01:40:40.413391+00:00`，结束 `2026-12-01T01:40:40.470739+00:00`，实际 **exit 0、stderr 0 bytes**。脚本与冻结稿前后哈希一致，完整执行前脚本存于 `run_001/script.before.py`；未覆写或丢弃历史执行。

| 对象 | SHA-256 |
|---|---|
| verify_terminal_support.py / script.before.py | ac75684d4e406f23580294dfddf37de205e6d041857023fd1d33656e593eb8d4 |
| record_run.py | 3d7ba1e9eaa9b4cb7351d5b722df2e7751079f707a9f2d0f0c9dd9eb94716a78 |
| run_001/observations.json | bee19493a568f7afc6a7a650371ed6fe034ea6c5147d4e02bfe23fc42f068397 |
| run_001/stdout.txt | 1c7e83744e2120a8c7f489ed654ad12d271239e8641496a19e8ad2d8eb8a2591 |
| run_001/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |

真实完整 argv 在 execution.json；解释器为 `/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python`，脚本为本包 `verify_terminal_support.py`，参数为：

```text
--repo /workspace/scratch/41e6a1a96562/open-math-research
--proof /workspace/scratch/bd9537b63cd9/y_reply_draft/CRIM4_Q_ORIGINAL_D3_TERMINAL_M12_SUPPORT.md
--output /workspace/scratch/bd9537b63cd9/a_retirement_review/terminal_support/run_001/observations.json
```

复现使用本包 record_run.py 指向此脚本与同一 repo/proof，并选择全新 run 目录；程序拒绝覆盖。执行回执及所有原始输出由数学 manifest 绑定。

最终范围为 **2 表、2 个完整 mex 论证、26 raw、22 表内行、111 pairs、22 EE、1 支持边+2 方向边、0 原父新增闭合**。没有 SG 求值、递归树、数值扫表、旧 checker 或 CI。本报告独立于同批 V/A 路线否定主稿及后续导航。
