# R51 独立实现记录

## 结果

新模块 `Narayanan51ShiftedRoot.lean` 已由实际 Lean 4.36.0 编译成功；实现者状态为通过，独立 verifier 的结论另行给出。

- 批准公共规格 SHA256：`8e31cd0c226523ef7458d358eeaba61a7a6d676bb95b6f0ad68445255a0f5e1d`。
- 最终模块 SHA256：`c32e7e37bcfebb070dbbabbf6624df4e3a65a483f7d0805fc54e64da397be28d`。
- 未修改的 R50 基线 SHA256：`33f9219e738025636eef088a2c17fbb5e99e22ce9401c6d1afef6b6bf7522c19`。
- mathlib 当前 manifest 与实际缓存 revision 均为 `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。
- 编译器：`Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`。
- 最终模块实际编译退出码为 0，stdout 与 stderr 均为空；最终机械打印退出码也为 0。
- 恰好实现七个公开定义、七个公开定理；源码未出现 `sorry`、`admit`、`axiom`、`native_decide`。
- 十四个公开声明的公理闭包全部仅含 `propext`、`Classical.choice`、`Quot.sound`。

## 全部实际尝试

每个目录都保留当次源文件、精确命令、stdout、stderr、exit_code.txt 和 receipt.json。

| 尝试 | 退出码 | 当次源码 SHA256 |
|---|---:|---|
| baseline_001 | 0 | `33f9219e738025636eef088a2c17fbb5e99e22ce9401c6d1afef6b6bf7522c19` |
| module_001 | 1 | `a7a3bb816a3f126e00e22d3d519a2da7250adb0d27866c3ba4d628f45e94c339` |
| module_002 | 1 | `8c04ee5aa5f4d01bff56fe7f725242c594d695c52ff9180ff13bf5e455f97d3f` |
| module_003 | 0 | `c32e7e37bcfebb070dbbabbf6624df4e3a65a483f7d0805fc54e64da397be28d` |
| inspection_001 | 1 | `6f1a295a59ffb35119bde099da9d41ed92f7744b5489fe1d755c2137a9d300b0` |
| inspection_002 | 0 | `d89c39163e8df85c913c800bfbcf01f1a43aa80d89d73a99ea57d7638a2be3d8` |

失败记录没有删除：`module_001` 包含加法不等式项顺序错误和参数恒等式尚未消去的分母；`module_002` 仍有分母非零证明问题；`inspection_001` 使用了 Lean 4.36.0 不接受的 `pp.width` 打印选项。`module_003` 修复上述证明问题，`inspection_002` 删除无效打印选项后通过。

## 最终模块实际编译命令

```sh
cd /workspace/scratch/7ffff341b2aa/open-math-research
LEAN_PATH=/workspace/scratch/7ffff341b2aa/open-math-research/audit/narayanan01/round51_resumed/lean_implementation/.compiled:/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages/LeanSearchClient/.lake/build/lib/lean:/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages/Qq/.lake/build/lib/lean:/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages/aesop/.lake/build/lib/lean:/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages/batteries/.lake/build/lib/lean:/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages/importGraph/.lake/build/lib/lean:/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages/mathlib/.lake/build/lib/lean:/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages/plausible/.lake/build/lib/lean:/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages/proofwidgets/.lake/build/lib/lean /workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean --root=/workspace/scratch/7ffff341b2aa/open-math-research -o /workspace/scratch/7ffff341b2aa/open-math-research/audit/narayanan01/round51_resumed/lean_implementation/.compiled/Narayanan51ShiftedRoot.olean /workspace/scratch/7ffff341b2aa/open-math-research/Narayanan51ShiftedRoot.lean
```

最终模块的完整机器可读编译记录位于 `module_003/receipt.json`；本目录的 `final_receipt.json` 同时汇总全部尝试和最终哈希。

## 公开接口与公理记录

`InspectPublicInterface.lean` 依次执行全部七个公开定理的 `#check`、全部七个公开定义的 `#print`，以及十四个声明各自的 `#print axioms`。成功运行的完整未裁剪输出位于 `inspection_002/stdout.txt`。

本实现使用 R50 的原始 `totalLoss` 和 `uniformIncrement`。循环计数以三个实际平移坏集合覆盖不良位置，并使用有限并集计数。加权列允许不同的权重和归一化因子，保留空集合与零权重。参数证明量化于所有实数 L≥128，没有上界或数值实例替代。

## 边界

本模块只证明批准规格中的有限计数和实不等式。F、合法 I 操作、诱导支撑、物理 source/column 身份、图上的 matching-cross/圈长前提及 Narayanan01.Conjecture 均不在本模块的机械结论内。分析应用的解释由主任务另行审查。

实现者未读取 reviewer 拒绝草稿、独立测试、评分、`candidate_review/`、`formal_audit/new_contract/` 或旧停机 R51 实现。没有修改其他基线 Lean 源码、lakefile、HANDOFF 或研究稿，没有执行 git commit、push 或外部消息。
