# Narayanan01 Lean 陈述与编译独立验收

核验日期：2026-12-01 UTC。角色：新上下文的独立验证者；没有修改作者文件。

## 结论与验收边界

**通过：精确陈述、全部现有形式化引理、计数／矩阵／0-1 权重等价，以及作者的 n=1 结果。**

**未证明：任意 n≥1 的总猜想。** `Narayanan01.Conjecture` 只是一个 `def … : Prop`。作者源文件没有提供它的证明；两个等价性定理也没有提供其中任一命题的证明。其他纸笔结构定理不在该 Lean 文件和本次验收范围内。

在本次既定范围内没有发现 P0、P1 或 P2 缺陷，没有发现偷偷增加假设或减弱目标的情形。

受验源文件：

`/workspace/scratch/3db789d8a59e/open-math-research/Narayanan01.lean`

交付 SHA256 与执行前、执行后的实测值均为：

`7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`

## 陈述逐项对应

| 要求 | 实际编码与核验结论 |
| --- | --- |
| 所有 n≥1 | `∀ n : ℕ, 1 ≤ n → …`；没有上界，没有额外连通性、Hamilton 性或存在边的假设。 |
| 所有简单无向图 | `∀ G : SimpleGraph (Fin n)`。核对固定版本 Mathlib 定义：`SimpleGraph` 的关系同时具有 `Std.Symm` 与 `Std.Irrefl`。`Fin n` 是 n 个顶点的标准标号方式。 |
| A=I+Adj(G) | `loopedAdjacency` 是 `if i=j ∨ G.Adj i j then 1 else 0`，值域为自然数；`loopedAdjacency_eq_one_add_adjMatrix` 已编译，结论正是 `loopedAdjacency G = 1 + G.adjMatrix ℕ`。图无自环保证对角不会出现 2。 |
| 对角全 1 | `loopedAdjacency_diagonal` 对每个顶点成立，且已审计公理依赖。 |
| Hamilton 顶点排列 | 对 `Equiv.Perm (Fin n)` 全集过滤。排列是位置到顶点的双射，因而每顶点出现恰一次。 |
| 仅检查相邻位置 | 位置索引为 `Fin (n-1)`，检查 `σ(i)` 与 `σ(i+1)`；没有最后一个顶点到第一个顶点的条件。 |
| 反向分计 | `Finset` 中元素是完整排列，没有反向等价类、无除以 2 或其它权重。不同排列各计一次。n=1 的排列恰好等于自身反向，因此计数为 1，符合任务约定。 |
| 固定点合法，含孤立点 | `IsLegalPermutation G π := ∀ v, v = π v ∨ G.Adj v (π v)`；任何顶点固定时都合法，与是否孤立无关。 |
| 边上的 2-循环合法 | 两端分别满足相邻关系；对称性提供另一个方向。独立辅助检查进一步证明了任意图上一条边的 `Equiv.swap u v` 都合法。 |
| permanent 方向 | 固定版本 Mathlib 定义为 `∑ σ, ∏ i, M (σ i) i`。作者的 `cycleWeight` 使用 `M i (σ i)`；已编译的 `permanent_eq_legalCount` 对每项应用矩阵对称性，方向转换正确。 |
| 权重与重复 | `orderWeight_eq_indicator` 和 `cycleWeight_eq_indicator` 证明各排列贡献恰为 0 或 1。两个求和定理证明权重和等于相应过滤集合的基数；没有重复排列或额外系数。 |

独立文件 `ScopeChecks.lean` 的 `expanded_target` 还实际证明了原 `Conjecture` 与以下完全展开目标的等价性：对全部 n≥1 和全部 `SimpleGraph (Fin n)`，满足连续 n−1 个邻接条件的排列集合基数，不超过 `(1 + G.adjMatrix ℕ).permanent`。该检查以集合外延相等处理不同的判定实例，不依赖排列枚举。

## 0 与 1 的边界

`n-1` 是自然数截断减法。n=0 或 n=1 时，边位置类型均为空；`leftPosition`、`rightPosition` 的类型证明不会产生非法实际位置。

n=0 不在 `Conjecture` 的目标量词域内。独立编译检查确认当前定义仍给出空图 `hamiltonCount = 1` 和空矩阵 permanent 为 1；这不是额外加入原目标的边界。

n=1 在目标域内。作者的 `hamiltonCount_one`、`permanent_one_vertex`、`target_one_vertex` 均已重新编译，并且公理依赖均仅为标准 Lean 公理。第一项没有要求单顶点图自环：连续邻接条件为空。

## 实际执行证据

环境已从本地实测，而非转录作者日志：

- Lean 4.36.0，commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`。
- Mathlib commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。
- Mathlib 工作树 `git status --short` 为空。
- 源仓库 `lean-toolchain` 与 `lake-manifest.json` 所固定版本与上列环境相符。

最终完整成功执行的原始日志：

`actual_compile_20261201T042717265573Z.log`

日志 SHA256：

`e906a58ee742650f6d68e2b657a183d5b7d9f29b1812bd933e1d7eed6c9292b0`

| 执行项目 | 观测结果 |
| --- | --- |
| 原作者源文件重新编译 | exit 0；stdout 与 stderr 均为空。 |
| 作者 `lean_axioms.lean` | exit 0；stderr 为空。实际展开三种猜想定义并输出指定定理公理依赖。 |
| 所有作者声明扩展审计 | 14 个定义、13 个定理，共 27 个声明；exit 0。 |
| 独立精确陈述／少量边界辅助文件 | 15 个定理全部编译；exit 0；没有警告或错误。 |

原源文件通过如下方式重新编译：从 Mathlib 工作目录执行 `lake env lean -R <作者仓库> -o <独立目录>/modules/Narayanan01.olean <作者源文件>`。随后的导入把该**刚生成的模块目录置于 LEAN_PATH 首位**，没有依赖作者已有的 `Narayanan01.olean`。作者 shell 检查脚本的两个实质步骤分别执行在这个固定版本环境中，输出位置移到了独立目录；没有调用旧项目默认 Main 构建。

## 公理与逃生口检查

对所有 27 个作者声明执行了 `#print axioms`，每个依赖集合均为以下集合的子集：

`{propext, Classical.choice, Quot.sound}`

最终独立辅助文件的 15 个定理也通过相同限制。没有 `sorryAx`、自定义目标公理、`Lean.ofReduceBool` 等额外信任公理。对源文本的检查没有发现 `sorry`、`axiom` 声明、`unsafe`、`native_decide`、自定义 elaborator 或运行外部判定结果的证明入口；文档中提到 “axiom” 是说明文字。

这是在所用 Lean 内核、二进制与固定版本 Mathlib 依赖为可信基础的通常形式验证范围内作出的结论；没有进行编译器二进制的供应链或重现构建审计。

## 独立边界辅助检查的实际内容

- n=0：Hamilton 计数与 permanent 均为 1，且不进入总猜想的量词域。
- n=2 无边图：Hamilton 计数为 0，permanent 为 1。
- n=2 完全图：Hamilton 计数为 2，permanent 为 2。
- 任意 n、任意图：恒等排列合法，故固定孤立顶点没有被排除。
- 任意 n、任意图的一条边：相应换位合法，直接检查 2-循环的含义。
- 三顶点路径 0—1—2：正向排列合法、首尾无边、反向排列合法且与正向不同；两个排列的 `orderWeight` 都是 1。

这些检查用于暴露编码错误，没有展开大规模图枚举，也没有把有限边界结果当作任意 n 的证明。

## 验证器开发记录与文件完整性

保留了全部四轮实际日志与对应 JSON。前三轮中作者源文件与作者公理检查都成功；第一轮失败来自本验证器将注释中的 “theorem or …” 误识别为声明，第二、三轮来自本验证器的展开等价辅助证明尚未处理过滤集合的不同判定实例。这些均在独立目录内修正，最终完整轮次通过。失败轮次不计作通过证据；其错误产生的临时 `sorryAx` 只出现在失败的独立辅助定理输出中，不在作者源文件或最终成功轮次中。

本次没有修改作者源文件、既有证明、仓库配置、CI 文件；没有发布任何内容。所有脚本、辅助 Lean 文件、生成模块与执行记录都位于：

`/workspace/scratch/3db789d8a59e/verify_lean_scope/`

可复现入口为 `python3 run_verify.py`。`SHA256SUMS.txt` 给出最终验证器、辅助文件、日志、结果文件及受验输入的散列值。
