# R49 fresh-context Lean 独立验证报告

## 结论与范围

对批准公共规范所指定的两个定义和四个 public theorems，独立 fresh-object 验证 **通过**。复制后的 R44 源、复制后的 R49 源、独立自写接口 wrapper 均在第一轮实际编译中 exit 0；所有 stderr 为空。四个 public closures 和四个 wrapper closures 实际打印均为 `[propext, Classical.choice, Quot.sound]`。

本报告只绑定已经发生的实际执行；撰写本报告及新增便携入口时没有重新运行构建、controls、图枚举或额外测试。原 `run_fresh_build.py`、`source_freeze.json`、`build_receipt.json`、`build_manifest.json` 和全部原日志保持字节不变。

形式化范围是实际循环字的缺失方向槽和有限集合并集预算。图上的原 K、完整 W、实际 I 合法性、selector、整行 restoration、全局 common flow 和任意 n 的 permanent 主猜想不在这次 Lean 证明范围内。有限 controls 也不构成 all-q 证明。

## 独立输入顺序

先核验批准公共 spec 的 SHA256，再全文阅读。在读取新实现之前，依公共规范独立写出 `FreshR49Interface.lean`：其中有两个定义的 `rfl` 检查，以及四个带完整规范前提与结论的接口定理。其 pre-read hash 与实际编译 hash 相同，首次编译后没有修改 wrapper。

随后核验新实现给定 hash，全文阅读源码，将 R44/R49 源复制到新的 scratch 项目，只从这些源码独立生成项目对象。未读取实现者执行日志或预计结果。

| 输入或证据 | SHA256 |
|---|---|
| 批准公共 spec | `a72b06172bb62d487d2d32d476d7ea5b36e07a41c6f2b7a46f181f7de4d56ece` |
| `Narayanan44RootWord.lean` | `8add3c2e212541d4a206eacb403c00dee5d9bd16ee964d9f08f989fcc7df7de8` |
| `Narayanan49MissingSlotUnion.lean` | `9561fe1f886b3f5ca69e4e0c2c6137904386c588770c87ace95e8d77255aa07e` |
| 独立 `FreshR49Interface.lean` | `bde56e37d5a4c1a287e51fdd1815e47754ad94060f1eeb3ae40c139b43d97f5d` |
| `lean-toolchain` | `582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a` |
| `lake-manifest.json` | `3837846c821d2c9c1497a26a6c047801c314e6e41ff255e1c1858c27f7092249` |
| 原执行 runner | `2543cc695d59750072ade507bfd5c55589772d39dca2e1fb8a3560be83dbf175` |
| 原 `source_freeze.json` | `f52ef5ed98ee203ee5b00f14c61d150959840e9ffb84302a1cee6bfa844f3189` |
| 原 `build_receipt.json` | `58512137bb9294ad23315d70c08a9e9128726b16c4d4ffcfe45acb053aaf3fb8` |
| 原 `build_manifest.json`，23 项 | `f8b9ae9db9e74be84dc446ed2dacf61a3391bb4b03d135f940665a44d932974e` |
| 实际接口/definitions/closures stdout | `894326dc906dde8895bb25283d1356732ba5dd2113880ace358e99dc2b9d299c` |

## 实际对象隔离

实际 cwd 为：

```text
/workspace/scratch/b2c15bdc70ea/r49_fresh_lean
```

`objects/` 在首次编译前为空。实际 `LEAN_PATH` 按以下顺序设置：

```text
/workspace/scratch/b2c15bdc70ea/r49_fresh_lean/objects
/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages/LeanSearchClient/.lake/build/lib/lean
/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages/Qq/.lake/build/lib/lean
/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages/aesop/.lake/build/lib/lean
/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages/batteries/.lake/build/lib/lean
/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages/importGraph/.lake/build/lib/lean
/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages/mathlib/.lake/build/lib/lean
/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages/plausible/.lake/build/lib/lean
/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages/proofwidgets/.lake/build/lib/lean
```

上列路径在实际环境变量中用冒号连接。`LEAN_SRC_PATH`、`LEAN_OPTS` 被移除。仓库项目对象目录 `/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/build/lib/lean` 没有进入搜索路径。依赖 package 库根中没有 R44/R49 项目对象。标准 Lean 库来自明确指定的工具链，mathlib 及其依赖对象可复用；R44、R49 和 wrapper 项目对象全部新建。

## 完整实际命令、时间和结果

原源冻结时间：`2026-12-04T09:10:26.467355+00:00`。构建开始：`2026-12-04T09:10:26.719844+00:00`。构建结束：`2026-12-04T09:10:31.687003+00:00`。

以下命令均由 `subprocess.run` 的参数数组直接执行，cwd 和环境如上，完整数组保存在原 `build_receipt.json` 中：

```sh
/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean --version
/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean -o objects/Narayanan44RootWord.olean -i objects/Narayanan44RootWord.ilean Narayanan44RootWord.lean
/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean -o objects/Narayanan49MissingSlotUnion.olean -i objects/Narayanan49MissingSlotUnion.ilean Narayanan49MissingSlotUnion.lean
/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean -o objects/FreshR49Interface.olean -i objects/FreshR49Interface.ilean FreshR49Interface.lean
```

| 步骤 | UTC 开始 | UTC 结束 | Exit | stderr bytes |
|---|---|---|---:|---:|
| compiler version | 09:10:26.719911 | 09:10:26.770738 | 0 | 0 |
| R44 新对象 | 09:10:26.770991 | 09:10:28.133968 | 0 | 0 |
| R49 新对象 | 09:10:28.134132 | 09:10:30.090611 | 0 | 0 |
| 独立接口新对象及 public checker | 09:10:30.090850 | 09:10:31.686233 | 0 | 0 |

以上时间均属于 `2026-12-04`。R44/R49 编译 stdout 为空。接口 checker 的完整 stdout 是 `03_independent_interface.stdout.txt`，共 4,165 bytes。原 version stdout 实际为：

```text
Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
```

## Definitions、接口及证明范围核对

`zeroWitnessDirections` 的实际定义是 `{z+1,z-2} ×ˢ Finset.univ`，方向类型是 `Fin 2`，没有 epsilon 参数或支持标签；独立 `rfl` 检查通过。`clusterSlots blocks witnesses c` 的实际定义是 `(blocks c).biUnion witnesses`，独立 `rfl` 检查通过。

| Public theorem | 独立完整接口核对 |
|---|---|
| `zero_witness_subset` | 只有 `epsilon z=false`，没有新增 `4≤n` 前提；结论进入 R44 的实际 unavailable directions。 |
| `zero_witness_card` | 由 `4≤n` 得 cardinality 4；源证明使用 R44 的实际 ZMod distinct-start lemma，没有调用者提供的 distinctness 假设。 |
| `two_blocks_shared_zero_budget` | 输入是两个实际 incident starts 与逐方向非负/上界；`claims.card≤4` 是导出的结论。四项结论和规范一致。 |
| `cluster_union_budget` | 使用实际 blocks 的 partition 与不同 cluster slot unions 的 disjointness；没有要求簇内 individual witnesses 两两不交；采用真实 biUnion cardinality，局部 union-cardinality 条件是明确前提，没有 ambient Fintype 要求。 |

实际 `#check @...` 打印保留全部前提和结论。四个 public theorem 的 `#print axioms` 分别得到：

```text
'Narayanan49MissingSlotUnion.zero_witness_subset' depends on axioms: [propext, Classical.choice, Quot.sound]
'Narayanan49MissingSlotUnion.zero_witness_card' depends on axioms: [propext, Classical.choice, Quot.sound]
'Narayanan49MissingSlotUnion.two_blocks_shared_zero_budget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Narayanan49MissingSlotUnion.cluster_union_budget' depends on axioms: [propext, Classical.choice, Quot.sound]
```

四个独立 wrapper 定理也各自实际打印同一 closure。没有 `sorryAx`、额外 axiom 或 caller 提供的最终预算结论。

## 六个可重建对象的原始 hash

这六项已经由原实际构建产生，并由原 23 项 manifest 绑定。归档时可以只保存其原 hash，不必把可重建对象放入 Git；这不更改原 manifest 或原执行结论。

| 对象 | Bytes | SHA256 |
|---|---:|---|
| `objects/Narayanan44RootWord.olean` | 230536 | `69479e0647f3305a716ecf5615aac38cc828c7bd5da36980ce0ed05b189ad314` |
| `objects/Narayanan44RootWord.ilean` | 16949 | `e339e86a623eff64a40894c6e252bc83bc602373fd0d6dd8110f8b37e9fa470f` |
| `objects/Narayanan49MissingSlotUnion.olean` | 209392 | `74ef5de024065a593b1452419772993fe4141b76241852733fc10107c380b12a` |
| `objects/Narayanan49MissingSlotUnion.ilean` | 19181 | `d33894fabdd246e7168cc90d9b57aaed668015f6f7906ed269d2ba839e904b99` |
| `objects/FreshR49Interface.olean` | 39648 | `8ab00514f69e035f628ad17c3ad4829c4347b5bcea178a03e2a44f0ced10d4d5` |
| `objects/FreshR49Interface.ilean` | 9135 | `4dc6b76f51abf458a2428720a23c18ed74d0126fafacfcaf56845e007b1c64a5` |

## 从任意 repo 和新 scratch 目录复现

新增 `reproduce_fresh_lean.py` 是准备入口：核验固定源/原 wrapper/原 runner 的 hash，复制到指定的新目录，构造新的 `source_freeze.json` 和包依赖路径，然后执行原 runner 的逐字节副本。它不修改历史 evidence。原 runner 的执行内容不变；新 freeze 中的路径根据参数生成。

将入口与原 `run_fresh_build.py`、`FreshR49Interface.lean` 一起保留，或通过 `--evidence-root` 指定它们所在目录。运行方式：

```sh
python3 reproduce_fresh_lean.py \
  --repo /absolute/path/to/open-math-research \
  --lean /absolute/path/to/lean-4.36.0/bin/lean \
  --output /absolute/path/to/new-empty-scratch-directory \
  --evidence-root /absolute/path/to/fresh-lean-evidence
```

输出目录必须尚不存在。repo 需要保留上表固定源码和配置，并已有 `.lake/packages/*/.lake/build/lib/lean` 依赖对象。仓库项目对象不会被使用。可选 `--spec /path/to/public-spec.md` 会核验其批准 hash 并复制；不提供时仍在新 freeze 中记录批准 spec hash。新编译、definitions/types/closures 的完整原输出与新的 exit/time receipts 由原 runner 保存。入口在返回成功前还确认实际 version stdout 报告 Lean 4.36.0。

该新增便携入口在准备本报告时 **未执行**，不能将其未执行状态表述为另一次成功构建。上述已通过结论仅来自本报告绑定的原 fresh-object 实际执行。
