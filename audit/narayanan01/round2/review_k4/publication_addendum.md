# Publication binding：K4 证书与局部交换

本附录将 `REVIEW.md` 的范围内无 P0/P1 结论绑定到下列两个发布版本；没有增加数学主张或进行新的图枚举。

## 1. 哈希绑定

读取发布差异前，重新执行 `sha256sum`，均与交接哈希相符：

| 发布文件 | SHA256 |
|---|---|
| `research/NARAYANAN_01_K4_BLOCK_CERTIFICATE.md` | `2903cd90653287fdcf8eb3d19884e8bc30ea0c752de9ed5f7bf541a05ae65d7a` |
| `research/NARAYANAN_01_LOCAL_SWITCHING_OBSTRUCTIONS.md` | `015331ee8bec35709fcd7b034f3b8b934e20a0dd756c8a57cb6633e895dba81e` |

冻结原稿亦重新核对：

| 冻结文件 | SHA256 |
|---|---|
| `audit/narayanan01/round2/frozen/k4_certificate.author.md` | `be517e9a051fe75602c5b4a9628940753c1f82779822fa218e6996e856d8147c` |
| `audit/narayanan01/round2/frozen/local_switching.author.md` | `b08be0bc6a270201dab28070a068099c9399d15148f85b8aacaada9ff69408ae` |

冻结原稿与此前实际审阅的两份作者稿完全一致。

## 2. 实际 diff 与状态范围

分别直接执行冻结原稿到发布文件的 `diff -u`，并逐项与 `audit/narayanan01/round2/publication_edits.diff` 中这两份稿件的区段比较。实际改动限于：

- K4 证书：状态由数学提案改为已给出指定子类的完整分组计数证明，并记载新上下文审阅未发现范围内 P0/P1；补图恒等式、join closure 和审计记录改为相对链接。
- 局部交换：状态记载局部恢复引理与路线反例已完成范围内审阅，保留未作 Lean 形式化、非外部同行评审、一般猜想与一般含 K4 块情形均未证明的限定；加入审计记录链接。

定理假设、量词、环计数约定、R_j/L_t 公式、证明步骤、七顶点配置、九码阻塞条件和未解决边界均未改变。K4 证书仍明确排除一般图与非二分块树的自动组合；局部交换仍是指定机制的条件性结论。发布状态与本轮实际结论相符。

因此 `REVIEW.md` 的数学审阅结论适用于上表两个发布哈希。此结论仍是角色分离的内部数学审阅，不是形式化验证或外部同行评审。

## 3. 最后机械核对的唯一待办

本附录检查时，`audit/narayanan01/round2/README.md` 尚不存在；已知该文件正并行生成。没有因此扩大检查或重跑数学测试。最终机械核对应确认 README 已生成、两个发布页的审计相对链接可解析，并正确记录本审阅及哈希。

## 4. 所绑定的审阅证据

| 文件 | SHA256 |
|---|---|
| `round2_review_k4/REVIEW.md` | `a5b3dd083ebc1caa164303e75785f41b2fdff5759bf2a336488d86c1039b3abe` |
| `round2_review_k4/targeted_review.py` | `900a3b4b2a27ad280e0e172581d8969fd70d9abceb3e4a533afbe09bb40232fc` |
| `round2_review_k4/targeted_review.log` | `2a6f56cf4369b0ae6ca895981185aaf7d4f46e83deb5ebd069cfc8487a6b4709` |

原程序保留作者稿绝对路径作为原始证据。本附录没有修改程序或日志；如由另一个执行者提供 portable wrapper，其重绑定和实际执行应在最终机械验证中单独记录。
