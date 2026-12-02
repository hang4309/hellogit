# 第十轮近完全图支线：定向公开先例检索

日期：2026-12-02（UTC）。全部操作只读；未联系作者或任何外部人，未评论/修改 issue、PR 或仓库。

## 1. 可支持的结论

1. **方法先例明确存在。** Lu–Székely 2007 的随机注入冲突图定理、乘积下界和 packing 事件构造直接适用于本条 Hamilton 路计数支线。将位置图取为路径，禁图取为补图即可。不能把 LLL 构造称为新的方法。
2. **未在本轮有限检索与实读材料中定位** \(d=\Delta(\overline G)\ge1,\ n\ge24d+4\Rightarrow\operatorname{per}(I+\operatorname{Adj}G)>H(G)\) 的公开精确先例。
3. 第 2 点不是“无人解决”、全球优先权、最先证明、最新开放状态或整题结果的证据。题目的原始来源和第一轮广搜不在本轮重做。

此前材料复用：audit/priority/NARAYANAN_01_PRIOR_ART.md，来自只读基线
3364154a936ea237b5edb4309e5bc7293f2cc3a7。其中已核原题是简单无向对称 0/1 专化、Hamilton 路反向分别计数。旧材料只作历史记录，不把其 2026-12-01 未检出结果转述成今天的全面开放状态。

## 2. 原始与相邻来源：实际读到了什么

| 来源 | URL 与版本 | 实读范围 | 对本支线的含义 |
|---|---|---|---|
| Lu–Székely, *Using Lovász Local Lemma in the Space of Random Injections* | [作者 PDF](https://people.math.sc.edu/lu/papers/randinj.pdf)；[期刊页面](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v14i1r63)，DOI 10.37236/981；2007 | PDF 页 2 Lemma 3/式 (1)–(4)、页 4 定义/Theorem 1，页面图像复核；页 9 Theorem 2 packing 构造；并读引言与相关枚举段落 | 直接支撑真冲突图的负依赖性和乘积概率下界；packing 事件是本构造的明确先例。有限常数推导在本轮独立给出 |
| Lu–Székely, *A new asymptotic enumeration technique: the Lovasz Local Lemma* | [arXiv 摘要](https://arxiv.org/abs/0905.3983)，首次 2009-05-25、所显示 v4 修订 2014-02-23；[作者 PDF](https://people.math.sc.edu/lu/papers/matchings.pdf)是 **v2**，页头 2011-07-01、文内 2011-07-04 | 摘要、作者 PDF 引言、Lemma 1、Theorem 1 的下界，未通读 28 页 | LLL 用于枚举/避事件概率有成熟先例；不把读到的渐近理论当作本有限近完全图严格比较。没有把作者 v2 文件冒称为 v4 |
| Ferber–Krivelevich–Sudakov, *Counting and packing Hamilton cycles in dense graphs and oriented graphs* | [arXiv 摘要](https://arxiv.org/abs/1212.4667)，[PDF v4](https://arxiv.org/pdf/1212.4667)；2012-12-19 提交、2015-11-12 修订 | 摘要、引言的计数/packing 定理，以及检索返回的 permanent 比较相关证明片段；未逐页审核全文 | 研究 Hamilton **环**的计数与 packing，并使用永久式估计。不能把关于环或 \(\operatorname{per}A\) 的陈述转成开放 Hamilton 排列与 \(\operatorname{per}(I+A)\) 的有限严格不等式 |
| Harvey–Liaw, *Rainbow Hamilton cycles and lopsidependency* | [作者所在大学 PDF](https://www.cs.ubc.ca/~nickhar/papers/LLLHamilton/LLLHamilton.pdf) | 摘要、引言、Theorem 1（引述 Albert–Frieze–Reed）及有关段落；未通读 14 页 | LLL 与 Hamilton 环/彩虹约束的相邻先例；不是所求永久式—Hamilton 路比较。其历史“尚未证明”措辞只属于该文的特定 Hamilton 环概率空间，不影响 Lu–Székely 的均匀排列空间 |
| Byrne–Tait, *Improved upper bounds on even-cycle creating Hamilton paths* | [期刊页面](https://www.sciencedirect.com/science/article/abs/pii/S0012365X24002383)，DOI 10.1016/j.disc.2024.114107 | 搜索返回的期刊摘要与定理/证明片段；没有取得并通读完整正文 | 研究路径族的并图含圈问题及相关 Hamilton 环计数；返回片段没有给出本目标的精确结论 |
| Philip Pham, *Hamiltonian Paths in Nearly Complete Graphs* | [作者文章](https://www.phillypham.com/Hamiltonian%20Paths%20in%20Nearly%20Complete%20Graphs) | 搜索返回片段；未打开全文 | 标题接近，但片段讨论 Code Jam Pylons 的构造算法。仅据片段分类为算法方向，不声称审核过全文 |

本轮只以原始论文/期刊/作者机构页面作为数学定理依据。搜索返回的聚合站、教学页、博客和 GitHub 自报“PROVED”均未当作本目标的已证定理。

**可读性限制：** 主要作者 PDF 和期刊页面均可打开；未遇到要求登录的主证据。部分检索候选只读到搜索片段，已逐项标明。文字提取会漏补事件上划线，所以关键两页以截图核对。工具的 find("Hamilton") 对某 PDF 返回未匹配，而该 PDF 的参考文献可见相关词，故没有据此断言全文不存在该词或该主题。

## 3. 本轮精确 Web 查询

全部使用 system1_search_query，日期均为 2026-12-02 UTC，不设 recency 过滤。共有 16 个提交的查询字符串。工具对同批多个查询给出合并结果；下表如实记为批结果，没有虚构逐命中—逐查询的归属。工具没有暴露实际搜索引擎的查询 URL，故保存输入 query 和返回 URL，而不编造“实际访问”的搜索地址。

完整逐条结果 URL/title/ref 索引在 web_search_log.json。

| ID | 精确 query（同一格内按提交顺序） | 观察结果 |
|---|---|---|
| W0 | site:people.math.sc.edu/lu/papers/randinj.pdf Lu Szekely random injections negative dependency graph | 定位并打开指定作者原文 |
| W1 | Narayanan permanent Hamiltonian paths nearly complete graph complement degree inequality；"permanent" "Hamiltonian paths" "complement" Narayanan；"Hamiltonian paths" "Lu" "Székely" lower bound dense graph；site:github.com "Narayanan" "Hamiltonian" permanent | 合并结果包括 dense Hamilton-cycle/permanent 论文、路径恒等式、Narayanan 的 long-cycle 论文和 tournament 仓库；没有定位所求特例 |
| W2 | "Narayanan" "permanent" "nearly complete" | 返回同姓人物/新闻等无关内容；没有可用数学匹配 |
| W3 | "Narayanan" "Hamiltonian paths" "complement degree" | 返回课程、相关 Hamiltonicity 主题和 long-cycle 论文；没有定位所求计数不等式 |
| W4 | "Hamiltonian paths" "local lemma" "complement" | Hamiltonicity、标号和 LLL 教材材料；没有定位精确有限计数界/目标比较 |
| W5 | "Lu" "Szekely" "Hamilton" "lower bound" | 定位 Harvey–Liaw 原 PDF、Lu–Székely 来源及相邻超图/染色论文 |
| W6 | "permanent" "Hamiltonian paths" "minimum degree" inequality；"Hamiltonian paths" "bounded" "complement"；"Hamiltonian paths" "Lovasz local lemma" lower bound | 合并结果包括 Byrne–Tait 及谱/度条件下的 Hamiltonicity 材料；没有定位目标特例 |
| W7 | "Lu" "Székely" "A new asymptotic enumeration technique" Hamilton；"Hamiltonian paths" "nearly complete" counting lower bound；"Narayanan" "cycle-weight" "dense"；site:github.com "Hamiltonian" "complement degree" | 找到 Lu–Székely 后续枚举论文和近完全图算法文章；没有定位目标特例 |

此外执行了上述已定位来源的 open、find 和关键页 screenshot。原题 MFO 文本、REU 日志与第一轮广搜来源没有重新做整套检索。

## 4. GitHub 公开代码检索

全部为只读、日期 2026-12-02 UTC。完整输入与返回文件 URL 在 github_search_log.json。

### 4.1 Connector keyword search

每次 topn=6；不限定仓库/组织。返回数只是本次结果条数，不是全球匹配总数。

| ID | query | 返回条数 | 处理 |
|---|---|---:|---|
| G1 | "Narayanan" "complement" "permanent" | 6 | 摘录是无关技术/目录内容，无精确目标 |
| G2 | "Hamiltonian" "Lu" "Szekely" | 6 | 大部分无关；OssaBellator/no-three-in-line-research 的摘录引用 Lu–Székely 2009，作为定位原文线索，不认作 Narayanan 结果 |
| G3 | "permanent" "Hamiltonian" "dense" | 6 | 返回物理/软件/词表等无关材料，无精确目标 |
| G4 | "bounded complement degree" "Hamiltonian" | 0 | 未返回命中 |
| G5 | "24d+4" Narayanan | 0 | 未返回命中 |
| G6 | "cycle-weight" "near complete" | 0 | 未返回命中 |

### 4.2 GitHub REST code-search GET

| ID | 实际请求 URL | 服务端 total_count / 本次读取条数 |
|---|---|---|
| G7 | <https://api.github.com/search/code?q=%22Hamiltonian%22+%22complement+degree%22&per_page=10> | 39 / 10；incomplete_results=false |
| G8 | <https://api.github.com/search/code?q=%22Narayanan%22+%22nearly+complete%22&per_page=10> | 306 / 10；incomplete_results=false |

incomplete_results=false 只描述服务端检索状态，**不表示本轮读过全部匹配**。没有翻读 G7 剩余 29 条或 G8 剩余 296 条；故其余命中明确未核。G8 首屏多为同名人物、文献目录、技术或非目标材料，未以其数量形成任何数学结论。

G7 中取了三个最相关的 tournament/path-complement 文件阅读全文，版本均固定在
eliottcassidy2000/math commit a9d627d5e9e3cd141a87317c68ca61beeaa1c786：

1. [graph_audit.md](https://github.com/eliottcassidy2000/math/blob/a9d627d5e9e3cd141a87317c68ca61beeaa1c786/05-knowledge/results/trijection_reset_20261020/graph_audit.md)，返回 10,287 字符，讨论带指定路径的 tournament 对象及有序图编码。
2. [session190 NOTE.md](https://github.com/eliottcassidy2000/math/blob/a9d627d5e9e3cd141a87317c68ca61beeaa1c786/05-knowledge/results/session190_constructive_links_20261104/bijection/session190-bijection/NOTE.md)，返回 18,209 字符，讨论 tournament/even-graph/Walsh/path-complement 对应。
3. [suspension THEOREM.md](https://github.com/eliottcassidy2000/math/blob/a9d627d5e9e3cd141a87317c68ca61beeaa1c786/05-knowledge/results/session47_resilient_native_wiring_20261024/suspension-obstruction/THEOREM.md)，返回 5,616 字符，讨论 tournament 路径补操作和 suspension 的记录依赖。

这三份实读文件的数学对象与对称图 \(C\)–\(H\) 比较不同；没有从中定位本候选近完全图定理。它们自称的其他定理与数值验证**未被本轮审核**，不能转录为经本轮认证的事实。其余首屏文件只有路径/元数据或摘录检查，没有声称逐一阅读全文。

## 5. 应如何表述先例状态

可用表述：

> 随机注入和坏边 packing 的方法来自 Lu–Székely；本轮核出了所需的显式有限参数下界。在已列出的定向论文与 GitHub 检索范围内，尚未定位到候选近完全图 Narayanan 严格不等式的现成精确先例。

不能改写成“新的 LLL 方法”“全世界首次”“文献已经证明该问题仍开放”或“网上没有人解决”。不同术语、等价改写、未索引分支、未翻到的结果页、不可检索 PDF、非英文内容和非公开工作都可能遗漏。

