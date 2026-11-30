# Q30 暂存空白警告：一次窄范围只读复核

**结论：所请求的三项窄复核通过，没有发现需要改变冻结字节的装配缺陷。** 检查对象是本附件加入前的 **1,278 个暂存路径**；不是后续扩大清单、tree、commit 或远端状态。本次未修改仓库，没有重跑完整 publication 检查或任何数学。

## 1. 实际诊断与 exit

实际重新执行一次 `git diff --cached --check`，返回 **exit 2**。完整 stdout/stderr 保存于 `commands/01_diff_cached_check.*`，分类明细保存于 `diagnostics.json`。

| 实际诊断类别 | 数量 |
|---|---:|
| trailing whitespace. | 380 |
| new blank line at EOF. | 26 |
| 合计 | 406，涉及 60 个路径 |

没有其它诊断类别，没有 conflict-marker 诊断。另一次只读 `git ls-files --unmerged -z` 实际 exit 0，输出 0 字节，未发现未合并 index 条目。因此该 exit 2 对应上列两种空白警告，不是冲突标记或未合并 index。

没有执行 whitespace 修剪、EOF 归一化或任何修复写入。根代理先前 `stage_and_plan.py` exit 1 是其交接说明中的行政失败；本验证者没有重跑该脚本，也不将其误写为本方执行结果。

## 2. Publication seal 副本一致

源目录 `/workspace/scratch/e844b1884790/q30_publication_verify/` 的原 seal 先匹配已交接 SHA256：

`1202bdc273c36217d0620fe5a6c168c4950838b05419d4453bffc5ff2d8b1fd2`。

源集合为 48 个 seal 条目加清单自身，共 **49 个文件**。仓库 `audit/crim4_q_d4_o_and_routes/publication/final_check/` 的工作区文件集合、暂存文件集合均恰好是这 49 个文件，无额外或缺失项。

每个文件都核对了源 seal 哈希、源实际字节、工作区副本字节、`git show :<path>` 的实际 index blob 字节，以及 provisional final 清单条目：**49 项全部相同**。明细见 `copy_bindings.json`。为避免再次重复保存已有整套 seal 内容，index blob 的原始 stdout 不另存副本；每条实际命令的 exit、stdout 字节数/SHA256、stderr 字节与哈希均在 `result.json` 中记录，原内容已存在于逐字节相同的封存源及仓库副本。

## 3. 附件加入前的 provisional final inventory

当前暂存与工作区的 `audit/crim4_q_d4_o_and_routes/FINAL_PUBLICATION_SHA256SUMS.txt` 逐字节相同：

- SHA256：`9e5a5a881dbc1b893abe8e610717ca8e50794352cc5f22e11d8646b9fcfa65be`。
- 长度：189,582 字节。
- 条目：1,277。
- 暂存路径：1,278。
- 唯一自排除：该 final inventory 自身。
- 缺失或多余路径：均为 0。

原始 provisional inventory 的实际 index stdout 保存在 `commands/04_staged_final_inventory.stdout`。本项检查的是清单路径覆盖关系及 publication seal 的 49 项字节，不是重新散列完整 1,277 项输入包。

根代理之后附加本窄报告、行政失败记录并重写 final inventory，会产生新的路径集合和清单；本报告不预先认证该后续集合，也不认证随后生成的 tree/commit 或远端发布。

## 4. 本次全部实际退出结果与封存

本次新窄检查脚本实际 **exit 0**，56 项记录没有失败。它发出的 53 条只读 git 命令中，唯一 `git diff --cached --check` exit 2，其余 **52 条全部 exit 0**。每条实际命令及 exit 都在 `result.json` 和 `commands/` 中留存；没有把非零 exit 改写为零。

| 实际证据 | SHA256 |
|---|---|
| check_staging_warning.py / executed_source.py | `caaf53e8d58f34a606cf9b422e18a36223edc12a2263981e37bccb511066fa24` |
| stdout.txt | `7b0b01a509fda63ec64a79f8c5db680413c35bc7a3dde6fc284f02f5be4e495e` |
| stderr.txt，实际为空 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

检查只读暂存诊断、文件字节和清单。没有 SG、递归、DFA、数学程序、旧测试/证书或 CI；没有改 repo、重新 stage、创建 tree/commit、更新远端或修改既有 publication seal。
