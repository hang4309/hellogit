# 第十轮短支线：随机注入 LLL 独立技术核验

日期：2026-12-02（UTC）。作者角色：独立核验用户提供的 LLL 候选；不承担整篇近完全图论证的认证。

## 0. 结论与边界

**本支线通过：** 若简单无向图 \(K\) 有 \(N\) 个顶点，其补图 \(F'\) 满足 \(\Delta(F')\le d\)，其中整数 \(d\ge1\)、\(N\ge24d+2\)，则按有向顶点全排列计数的 Hamilton 路满足

\[
 \boxed{H(K)\ge e^{-4d}N!}.
\tag{L}
\]

由此，若 \(G\) 有 \(n\ge24d+4\) 个顶点、\(F=\overline G\)、\(\Delta(F)=d\ge1\)、\(m=|E(F)|\)，则

\[
 \boxed{
 T:=\frac1{n!}\sum_{\{a,b\}\in E(F)}
 H(G-\{a,b\})
 \ge \frac{e^{-4d}m}{n(n-1)}.
 }
\tag{T}
\]

这里每条**无向**补图边在和式中只出现一次。结论没有除以 2；Hamilton 顶点序列及其反向分别计数。

**没有认证的内容：** 本文不审 signed-cycle 恒等式、插入估计、正负项比较或其余尾项，也不单独推出 \(C(G)>H(G)\)。整个原始任意图命题仍需总报告明确其状态。本局部审核未发现使 (L)/(T) 为假的 P0 问题；没有以有限数值检查替代全参数证明。

只读仓库：/workspace/scratch/narayanan-round3-20261201/open-math-research。

读取时 HEAD 已核为 3364154a936ea237b5edb4309e5bc7293f2cc3a7。

## 1. 真正使用的外部定理

原始来源：

- Linyuan Lu、László Székely, *Using Lovász Local Lemma in the Space of Random Injections*, Electronic Journal of Combinatorics 14(1), R63 (2007).
- 作者 PDF：<https://people.math.sc.edu/lu/papers/randinj.pdf>。
- 期刊页面与 DOI：<https://www.combinatorics.org/ojs/index.php/eljc/article/view/v14i1r63>，<https://doi.org/10.37236/981>。

核对的是 PDF **第 2 页 Lemma 3、式 (1)–(4)**，以及 **第 4 页 canonical event/冲突定义和 Theorem 1**。两页均以页面图像复核，防止文字提取漏掉补事件上划线。

**Source statement, compressed:** In the uniform injection space \(I(U,V)\), a canonical event prescribes a partial injection. Two such events conflict precisely when their prescribed partial matchings have a union that is not a matching. Theorem 1 makes this conflict graph a negative dependency graph. Lemma 3 says that, if
\(P(A_i)\le x_i\prod_{j\sim i}(1-x_j)\), with \(0\le x_i<1\), then
\(P(\bigcap_i\overline{A_i})\ge\prod_i(1-x_i)>0\).
Its negative-dependency hypothesis concerns conditioning on avoidance of any set of nonneighbors, not ordinary mutual independence.

因此原文确实支持**乘积概率下界**，不限于“存在一个避开坏事件的排列”。

准确的负依赖条件为：对每个事件 \(A\) 及真非邻点集合 \(J\)，只要条件事件概率为正，就有
\[
 P\!\left(A\;\middle|\;\bigcap_{B\in J}\overline B\right)\le P(A).
\]
这不是仅对单个非邻事件的两两条件，也不是把 \(\overline B\) 改成 \(B\) 的条件。

补记：期刊页面确认卷号为 14；作者 PDF 页脚显示 13，不据页脚改写书目信息。PDF 首页载明 2007-09-07 发表；不采用搜索引擎为旧文件附加的“若干月前”抓取标签作为出版年份。

## 2. 概率空间与事件：方向因子和位置数

令 \([N]=\{1,\ldots,N\}\)，均匀随机双射

\[
 \sigma:[N]\longrightarrow V(K).
\]

它就是一个有 \(N!\) 种等可能结果的**线性顶点排列**。不要求首尾相邻，也不对反转或旋转取商。

记 \(q=|E(F')|\)，将每条无向禁边 \(\{u,v\}\) 拆成两个有序对 \((u,v),(v,u)\)。对每个 \(i\in\{1,\ldots,N-1\}\) 及每个这样的有序对，定义

\[
 A_{i;u,v}=\{\sigma(i)=u,\ \sigma(i+1)=v\}.
\]

每个事件固定两个不同的位置到两个不同的像，恰好是一个 canonical event，且

\[
 p:=P(A_{i;u,v})=\frac{(N-2)!}{N!}
  =\frac1{N(N-1)}.
\tag{1}
\]

总事件数为

\[
 M=2q(N-1)\le Nd(N-1)=N(N-1)d,
\tag{2}
\]

因为握手引理给出 \(2q\le Nd\)。这里：

- 位置有 \(N-1\) 个，不能换成环的 \(N\) 个；
- 每条禁边必须列出两个方向，不能漏掉因子 2；
- 本文使用的是**指定两点映射的事件**。若先把两个方向合并成“某无向边占据相邻位置”的事件，其概率与 canonical 性质都不能直接沿用 (1)。

避开全部事件等价于每对相邻排列顶点都是 \(K\) 的边。因此

\[
 \frac{H(K)}{N!}=P\!\left(\bigcap_A\overline A\right).
\tag{3}
\]

若 \(F'\) 没有边，则事件族为空，(3) 的右边等于 1，(L) 立即成立。以下可假设至少存在一个坏事件。

## 3. 负依赖图：一致共享映射不自动造成冲突

把事件 \(A_{i;u,v}\) 看成部分映射
\(i\mapsto u,\ i+1\mapsto v\)。事件 \(A,B\) 冲突，当且仅当至少发生以下之一：

1. 某个共同域点被规定为两个不同的像；
2. 某个共同像点被规定有两个不同的原像。

所以“域相交”或“像相交”本身不是精确的冲突定义。例如

\[
 A:\ i\mapsto u,\ i+1\mapsto v,\qquad
 B:\ i+1\mapsto v,\ i+2\mapsto w
\]

在 \(u,v,w\) 各异时相容，虽然共享映射 \(i+1\mapsto v\)。

另一个必须保留的检查是

\[
 A:\ i\mapsto u,\ i+1\mapsto v,\qquad
 B:\ i+1\mapsto v,\ i+2\mapsto u.
\]

共同域上的规定完全一致，但像 \(u\) 被分配了两个原像，故仍然冲突。只检查共同域上的不一致会漏掉这个例子。

依 Lu–Székely Theorem 1，按上述**双向条件**建立的真冲突图是负依赖图。也可以加边形成更大的图；增加边只减少需要验证的非邻点条件集合，所以仍是负依赖图。

### 3.1 真冲突度的安全上界

固定 \(A=A_{i;u,v}\)。任一冲突事件 \(B=A_{j;s,t}\)，必然满足域相交或像相交，故可按这两个较大的集合求并集上界。

**域重叠：** \(\{j,j+1\}\) 与 \(\{i,i+1\}\) 相交，故
\(j\in\{i-1,i,i+1\}\cap[N-1]\)。至多 3 个位置，每个位置有 \(2q\le Nd\) 个事件，所以至多 \(3Nd\)。端点位置只有 2 个可能起点，上式仍有效。

**像重叠：** 禁边有序对 \((s,t)\) 含 \(u\) 或 \(v\)。包含指定顶点 \(u\) 的有序禁边数为 \(2\deg_{F'}(u)\le2d\)；对 \(v\) 同理。允许把含 \(\{u,v\}\) 的有序边重复计算，合计至多 \(4d\) 个有序对。每个有序对可占 \(N-1\) 个位置，因此至多 \(4d(N-1)\)。

于是

\[
 \deg_{\rm conflict}(A)
 \le3Nd+4d(N-1)\le7Nd=:D.
\tag{4}
\]

此上界故意允许重复计算、自身事件和相容的重叠事件；它是一个**上界**，所以这些多算都安全。不能反过来把它说成冲突度的精确值。论证不依赖原文 §4 packing 证明中简写的两类文字分类，直接使用 §2 的双向冲突定义。

## 4. 全参数验证 \(p\le x(1-x)^D\)

取

\[
 x=3p=\frac3{N(N-1)}.
\]

由 \(d\ge1,\ N\ge24d+2\) 得到 \(N\ge26\)，故

\[
 0<x\le\frac3{650}<\frac14.
\tag{5}
\]

对 \(0<x<1\)，有

\[
 \log(1-x)\ge-\frac{x}{1-x}.
\tag{6}
\]

例如把 \(1/(1-t)\le1/(1-x)\) 在 \(0\le t\le x\) 上积分即可得到 (6)。

利用 (4)，

\[
 \frac{Dx}{1-x}
 =\frac{21Nd}{N(N-1)-3}
 =\frac{21d}{N-1-3/N}.
\]

因为 \(N>3\)，有 \(3/N<1\)，从而

\[
 N-1-\frac3N>N-2\ge24d.
\]

故

\[
 \frac{Dx}{1-x}<\frac{21}{24}=\frac78.
\tag{7}
\]

由 (6)–(7)，

\[
 (1-x)^D
 \ge\exp\!\left(-\frac{Dx}{1-x}\right)
 >e^{-7/8}>\frac13.
\tag{8}
\]

最后一步只需 \(e^{7/8}<e<3\)，没有使用小数近似。因此

\[
 x(1-x)^D>\frac x3=p.
\]

真冲突度不大于 \(D\)，且 \(0<1-x<1\)，所以对每个事件，

\[
 P(A)=p\le x\!\!\prod_{B\sim A}(1-x).
\]

这正是原文 Lemma 3 的充分条件。

## 5. 乘积界到 \(e^{-4d}\)

原文 Lemma 3 和 (2) 给出

\[
 P(\text{无坏事件})\ge(1-x)^M.
\]

使用 (6) 及 \(Mx\le3d\)，

\[
 \begin{aligned}
 \log (1-x)^M
 &\ge-\frac{Mx}{1-x}\\
 &\ge-\frac{3d}{1-x}\\
 &\ge-4d,
 \end{aligned}
\tag{9}
\]

最后一步由 \(x\le1/4\) 得出。结合 (3)，即得 (L)。

这里 \(M\) 替换为上界时的方向不能弄反：因 \(\log(1-x)<0\)，用更大的事件数只会给出更小、因而仍有效的概率下界。本证明通过 \(Mx\le3d\) 直接避免了符号歧义。

## 6. 删除两点后的 \(T\) 下界

对每条 \(\{a,b\}\in E(F)\)，令 \(K=G-\{a,b\}\)。它有

\[
 N=n-2\ge24d+2
\]

个顶点；其补图恰是 \(F-\{a,b\}\)，最大度不大于原来的 \(d\)。因此 (L) 逐项适用：

\[
 H(G-\{a,b\})\ge e^{-4d}(n-2)!.
\]

对 \(m\) 条无向边求和并除以 \(n!\)，得到 (T)。即使删去端点后禁边全无，仍然适用第 2 节的空事件情形。这里统一使用原图的 \(d\) 只会把下界变弱，不要求每个删点图的最大度仍恰为 \(d\)。

## 7. 机械诊断及其有限范围

脚本：check_lll_events.py。实测输出：check_lll_events_output.json。运行命令：

python /workspace/scratch/narayanan-round10-20261202/lll/check_lll_events.py

检查没有计算永久式，没有运行原命题图枚举，没有运行 Lean、Lake 或 CI，没有改动仓库或访问远端写接口。

| 检查对象 | 实际检查内容与结果 |
|---|---|
| 6 个定向小模型 | 单禁边、两边禁路、匹配、五环、星、无禁边；共 1,014 个顶点排列；逐事件确认概率 \(1/(N)_2\)，逐对确认相容恰有共同延拓，确认避事件恰为好 Hamilton 顶点序列 |
| 相容重叠 | \((0\mapsto0,1\mapsto1)\) 与 \((1\mapsto1,2\mapsto2)\) 被判相容 |
| 共享映射仍有像冲突 | \((0\mapsto0,1\mapsto1)\) 与 \((1\mapsto1,2\mapsto0)\) 被判冲突 |
| 一组小负依赖诊断 | \(N=4\)，两条禁边构成长度 2 的路；对每个事件遍历所有真非邻点子集；20 个非零条件概率满足所需上界 |
| 最小参数边界图 | \(N=26\)，禁图是完美匹配；\(M=650\)，最大真冲突度 \(121\le182=7Nd\) |
| 第二个边界图 | \(N=50\)，禁图是环；\(M=4900\)，最大真冲突度 \(573\le700=7Nd\)；重叠超图度为 575，证明“重叠”与“冲突”确有差别 |
| 精确有理数参数诊断 | \(d=1,2,3,10,100,1000,10^6\) 的 \(N=24d+2\)，以及 \((d,N)=(1,27),(3,100)\)；断言 \(Dx/(1-x)<7/8\) 与 \(3/(1-x)<4\) |

最小边界 \(N=26,d=1\) 的精确值：

\[
 p=\frac1{650},\quad x=\frac3{650},\quad
 \frac{Dx}{1-x}=\frac{546}{647}<\frac78,\quad
 \frac3{1-x}=\frac{1950}{647}<4.
\]

展示用浮点值为
\(\log[3(1-x)^{182}]\approx0.2566678419>0\)。
浮点数没有承担全参数证明，也没有用作任何关键不等式的唯一依据。

有限检查仅用于发现方向因子、像冲突和边界实现错误；全 \(N,d\) 的结论来自第 2–6 节的解析证明。

## 8. 先例定位

LLL 事件构造并非空白方法：Lu–Székely 原文 §4 用“第一张图/超图的一条边经指定双射映到第二张禁图的一条边”的 canonical 事件处理 packing。将第一张图取为位置路径 \(P_N\)、第二张图取为 \(F'\)，即得到本事件族。因此本引理宜写为 **Lu–Székely 框架的显式定量应用**。

本轮定向检索未定位到本近完全图 Narayanan 严格不等式的现成精确结论，但这只是有界未检出，绝不构成原创性或“无人解决”的声明。检索式、结果 URL、实读范围和版本区别见 TARGETED_PRIOR_ART.md、web_search_log.json、github_search_log.json。

## 9. 原文留存与核对记录

指定作者 PDF 已于本轮通过其原始 HTTPS URL 取得，存为 randinj_source.pdf，156,418 字节、13 页。
SHA256 为 6eeeb99cf58024be35706e63dc5afa617f9d09a283c100fa5df5e98b56331c59。
以 Poppler 的 pdftoppm 在 120 dpi 渲染第 2、4、9 页并实际查看；对应 randinj_p02.png、randinj_p04.png、randinj_p09.png。
第 2 页可见负依赖定义和结论中的补事件上划线；第 4 页可见原像/像两类不一致的正式定义；第 9 页可见 packing 的指定边映射事件。
本地 PDF 和页图是来源证据，不是本轮撰写的新论文。

