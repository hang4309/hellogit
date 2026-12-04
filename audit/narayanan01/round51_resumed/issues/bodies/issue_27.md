基于 `narayanan-01-20261201` @ `9a88bb9`（ROUND43）。下面行号都按这个提交。

本次把 ROUND38–43 的关键数值重算过，数学结论都对。问题有两类：一处推导式写错，另外是大量"="和空格被吃掉，导致数值读错。**不要改任何数学结论或数值。**

（之前基于 `c8f9375`、`3cbca09`、`fa73944` 攒的三份草稿合在这里，已按 `9a88bb9` 重新核过，都还在。）

---

## 一、ROUND40 (40.14) 后一行把 A 写成了 Φ

`research/NARAYANAN_01_ROUND40.md` 第 269 行：

```
r_J<=4(q-1)-(q-1)Phi=q/2-4.
```

§4.1 的 J 逆像里，偶圈是 R* 加另外五个纯 C_q，共六个长度 q 的偶圈，所以 Φ(E_s)=6·q/(2(q−1))=3q/(q−1)。按字面算 4(q−1)−(q−1)Φ = **q−4**，不是 q/2−4。这样 (40.14) 的 r_J ≥ q−10 就大不过它，论证按字面是断的。

正确的是 (40.1) 里的 A：原 K≥1 ⇔ r_J ≤ L·m − L·A，其中 L=q−1，m=4，
A = Φ(E_s) + (L+1)/(2L) = 3q/(q−1) + q/(2(q−1)) = 7q/(2(q−1))，
所以 r_J ≤ 4(q−1) − 7q/2 = **q/2 − 4**。这和 (40.12) 的 k_0(q)=(8q−16)/(7q) 一致（代入 r_J=4 即得）。

改法：把这一行的 `Phi` 换成 `A`（或写成 `Phi+q/(2(q-1))`），并在同一处写明 Φ(E_s)=3q/(q−1)、A=7q/(2(q−1))。HANDOFF / STATUS / round40 README 里如有转述同一式子，一起改。
验收：q=28 代入，两边都是 10（108−98=10）；按原来 Phi 的写法会得到 24。

---

## 二、"="和空格被吃掉（ROUND38 起每轮都有，ROUND42/43 正文也中了）

现象：字母或冒号与数字之间的 `=` 或空格被删掉，偶尔两个单词之间的空格也被删。读出来要么是另一个数，要么是另一个记号：`h2/7` 读成 h·2/7，`r26` 分不清是 r=26 还是 r≤26，`K=W1` 分不清是 K=W=1 还是 K=W_1。ROUND42 第 473 行同一行里既有 `K=W=109076/107533` 又有 `r4,D64`，说明不是有意的简写。

已确认的样例（不是全部，改的时候要全文扫）：

1. `HANDOFF.md`
   - 第 26 行 `bridge to0`；第 35 行 `m4`；第 36 行 `at least39>20`；第 37 行 `degree0`
   - 第 133 行 `r14,D16N-72`；第 136 行 `at most4/(49N)`；第 139 行 `N40,q278,n307`；第 165 行 `r15,D26,K5/3,W13/6`；第 167 行 `issues20–26`；第 186 行 `r26`；第 196 行 `k3`
   - 第 292 行 `r4,D64,K=W16/(5Phi) … weight1/64`；第 305 行 `r0,D592,K=W4/Phi`；第 332 行 `q128,n923 … about1.11769666`
   - 第 496 行 `q36,n279 … 480usable/452qualified`；第 498 行 `residual219933819689620207/…`；第 499 行 `hasr10,D520,K=W65/63`；第 505 行 `K=W1652/1647`；第 512 行 `r7 has14globalports`；第 515 行 `forr6/r7, every qeven>=28`
   - 第 617、694、842 行 `K=W1`；第 628、890 行 `h2/7`；第 651 行 `q28,n223 global-port column:392`；第 652–653 行 `has4qualified`、`(including2unchanged)`、`has56`、`baseline7153/8820`；第 666、701 行 `originalK`；第 701 行 `e8`（按原意改成 e≥8 或 e=8）
   - 第 809 行 `m5,q6,a11`；第 842–846 行 `n53`、`D_C44,D_Q4`、`loss1/54`、`cap1/6`、`residual215/24>2`、`n39`、`by1/753`
   - 第 882 行 `exactly1 at q28 … degree0`；第 890–891 行 `at most1/7`、`at most9/49`；第 895 行 `exactlyfour`；第 897–898 行 `remain1`、`entries1/7`、`allR25`；第 901 行 `q28,n223`；第 906 行 `baseline1/98`
   - 第 1120 行 `residual1241/903 and deficit565/903`
2. `research/NARAYANAN_01_STATUS.md`：第 12 行 `to0`；第 38 行 `Thus6h`；第 58 行 `r26`；第 94 行 `ell5/m3 type1`；第 98 行 `adds21(q-8)^2`；第 100 行 `in14/5`；第 103 行 `r4,D64,K=W16/(5Phi)`；第 155 行 `atmost2/(21Phi)`；第 170 行 `hasK=W1652/1647`；第 210 行 `originalK`；第 216 行 `haveK=W1`；第 217 行 `fullbaseline7153/8820 and340qualified`；第 228 行 `two-channelbaseline151/9996`；第 271 行 `residual7(1−H)`；第 274 行 `atq28 they haveK=W1`；第 282 行 `n223`；第 285 行 `baseline1/98`；第 332 行 `residual1241/903`
3. `research/NARAYANAN_01_ROUND43.md`（正文）：第 100 行 `at least39>20`；第 152 行 `is0,2 or4`；第 183 行 `equal to3 at0,4 and2 at2`；第 191 行 `have16 operations`；第 420 行 `r6,D56,K=W14/3`；第 440–441 行 `r4,D=16(N-2)`、`has2N`；第 454 行 `at least2N-8`；第 488 行 `N40,q278,n307`；第 500–501 行 `has72`、`channel80`、`are58479/468704`、`of20/153`；第 548 行 `K=W71/70,D568`
4. `research/NARAYANAN_01_ROUND42.md`（正文）：第 404–405 行 `D64`、`length37, r4, D576`；第 411–420 行 `at most24`、`At most28`、`At least2j-52`、`at most14`、`at most16(j-1)`；第 473 行 `r4,D64`
5. `research/NARAYANAN_01_ROUND40.md`：第 196、298、569 行 `at q28`；第 330、509 行 `q28,n223`
6. `research/NARAYANAN_01_ROUND39.md` §9 证据表第 737–739 行：`column:368`、`column:56`、`control:368`、`loss1/54`、`capacity1/6`、`load11/216`、`residual215/24>2`、`all28`、`deficit1/753`
7. 审计 README：`audit/narayanan01/round38/README.md` 第 48 行 `residual1241/903, deficit565/903`；`round39/README.md` 第 22 行 `q28,n223`、第 42 行 `baseline1/98`；`round40/README.md` 第 37、53、57 行 `q28,n223`、`4115 edges (108 new),2518`；`round41/README.md` 第 55 行 `q36,n279`；`round43/README.md` 第 16 行 `to0`、第 28 行 `Thus6h`、第 40 行 `r26`、第 76–81 行 `exit0`、`exit1`、`q4`、`q14`、第 166 行 `is71/70 on58`、第 181 行 `to122,468,647 bytes`

规模：我这边用下面的正则在 `9a88bb9` 粗扫，HANDOFF 约 110 行、STATUS 约 45 行、ROUND43 约 30 行、ROUND42 约 15 行、round38–43 六个 README 约 70 行有疑似命中（含少量误报，比如 h0、u0、a0 这类下标和 C4/K4 这类图记号）。

```
K=W[0-9]
(?<[A-Za-z_\\])(?:r|D|q|n|m|h|k|N|e|j)[0-9]+(?:/[0-9]+)?(?=[,;.)\s]|$)
\b(?:at ?most|at ?least|exactly|has|have|baseline|residual|loss|cap|capacity|load|deficit|weight|degree|length|to|is|are|at|in|of|by|adds|uses|about|remain|entries|exit)[0-9]
\b(?:column|control):[0-9]
\b(?:originalK|selectorU|haveK|hasK|hasr|forr|exactlyfour|allR25|qeven|restoredonce)\b
```

改法：
- 每一处按原意恢复。`=` 还是 `≤`、`≥` 要对着正文公式和审计脚本的输出判断，不能猜；判断不了的在 PR 里列出来。
- 同一个数在 HANDOFF、STATUS、ROUND 正文、README 里写法要一致（比如 9/49、1/753、1241/903、7153/8820）。

---

## 三、查根因，不要只改字面

这个问题 ROUND38 起每轮都出现，而且已经从摘要扩散到 ROUND42/43 正文。请找出是哪一步删的（生成摘要、换行重排、写文件前的规范化或转义脚本，或者你自己的输出流程），修掉。然后在 CI 或提交前检查里加一个 lint：对 `research/**/*.md`、`HANDOFF.md`、`audit/**/README.md` 跑上面的正则，新命中要么修掉，要么写进白名单并说明（图记号 C4/K4/C_q、下标 a0/u0/h0、哈希、文件名）。

---

## 验收

1. 第一部分：q=28 代入两边都是 10。
2. 第二部分列出的每一处都恢复；上面的正则在这些文件里清零，剩下的命中逐条写白名单理由。
3. 扫描脚本和结果放进下一轮的审计目录（例如 `audit/narayanan01/round44/`）。
4. 根因和修法写进下一轮 HANDOFF。
5. 不改任何数学结论或数值。旧轮次的 `SHA256SUMS` 不要覆盖，这次改动记在新一轮的清单或勘误里。


---
_Generated by [Claude Code](https://claude.ai/code)_
