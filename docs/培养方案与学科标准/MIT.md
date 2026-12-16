# MIT — Course 6-14 与 IDSS 数据科学培养体系

> **学校与项目**：Massachusetts Institute of Technology（麻省理工学院，MIT）· Course 6-14（B.S. in Computer Science, Economics, and Data Science）／ IDSS 本科辅修（Minor in Statistics and Data Science）与 MITx MicroMasters  
> **样本池与口径**：`Pool A（领域与计算联合主修）` ｜ **核对基准**：2025–2026 MIT Catalog 及本地网页快照（2026-12 复核）  
> **所属架构**：Schwarzman College of Computing（EECS 系 + IDSS 跨学科研究院）× School of Humanities, Arts, and Social Sciences（Economics 经济学系）× Sloan School of Management & Department of Mathematics  
> **官方直达**：[Course 6-14 官方目录](https://catalog.mit.edu/degree-charts/computer-science-economics-data-science-course-6-14/)（[本地网页快照](./official_catalogs_html/MIT_Course_6-14_CS_Econ_Data_Science_Catalog.html)）｜ [IDSS 本科辅修目录](https://catalog.mit.edu/interdisciplinary/undergraduate-programs/minors/statistics-data-science/)（[本地网页快照](./official_catalogs_html/MIT_IDSS_Minor_Statistics_Data_Science_Catalog.html)）｜ [MIT IDSS 官网](https://idss.mit.edu/academics/) ｜ [MITx MicroMasters](https://micromasters.mit.edu/ds/)

---

## 学科沿革与学术定位

在北美主要研究型大学中，MIT 设立数据科学项目的院系背景颇为特殊。历史上，MIT 长期未设立独立的传统统计系（Department of Statistics），统计学相关的教学与科研力量分散在四个院系之中：数学系（Course 18）、电子工程与计算机系（Course 6，侧重信息论与随机系统）、经济学系（Course 14，在计量经济学与因果推断领域长期处于前沿，汇聚了 Joshua Angrist、Esther Duflo、Daron Acemoglu 等多位诺贝尔经济学奖得主）以及斯隆管理学院（Course 15，侧重运筹学与最优化）。

2015 年，MIT 跨院成立 **IDSS（Institute for Data, Systems, and Society，数据、系统与社会研究院）**，随后并入 2018 年投资 10 亿美元组建的 Schwarzman 计算学院，并在其下设立 Statistics and Data Science Center（SDSC）。研究院命名把“Data”“Systems”“Society”并列，背后有着明确的学科判断：当代高价值数据大多并非静态独立同分布（i.i.d.）的物理采样，而是产生于金融市场、能源电网、城市交通、医疗卫生与双边互联网平台等复杂社会技术系统之中。在这些系统里，数据受人类激励机制、博弈策略、网络反馈与制度规则共同驱动；如果脱离系统优化与经济激励分析，单纯提高样本内预测准确率，在施加政策或业务干预时往往会失效。

基于这一认识，MIT 并未在本科层面设立泛化的“B.S. in Data Science”，而是由 EECS 系（Course 6）与经济学系（Course 14）联合推出本科主修 **Course 6-14（Computer Science, Economics, and Data Science）**，将计算机算法与机器学习、最优化方法、计量因果推断、博弈论和市场机制设计组合在同一主干框架内；与此同时，IDSS 面向全校本科生开设统一的 **Minor in Statistics and Data Science**，并面向全球学习者推出研究生难度的 **MITx MicroMasters in Statistics and Data Science**。

!!! note "MIT Course 6 新旧课号对照说明"

    MIT EECS 系近年全面启用了 **4 位新课号体系**（例如原 `6.0001`/`6.0002` 调整为 `6.100A`/`6.100B`，原 `6.042J` 调整为 `6.1200[J]`，原 `6.006` 调整为 `6.1210`，原 `6.046J` 调整为 `6.1220[J]`，原 `6.036` 调整为 `6.3900`，原 `6.041` 调整为 `6.3700`，原 `6.008` 调整为 `6.3800`，原 `6.207[J]` 调整为 `6.3260[J]`，原 `6.830` 调整为 `6.5830`）。由于大量 MIT OpenCourseWare（OCW）公开资料仍沿用旧课号，下文均同步标注“现行新课号（旧课号）”以便检索。

---

## 培养架构与修读脉络

下图概括了本科主修 `Course 6-14` 的修读脉络：以计算编程和线性代数为共同起点，一条主线沿 EECS 展开离散数学、算法设计与分析及机器学习（并配 4 选 1 的 CS 选修），另一条主线沿经济学系延伸至微观经济、计量经济实验与 Data Science / Theory 两组选修，最终汇合于两门 Project-based CI-M 研究与沟通课（点击节点可跳转至站内对应或高度匹配的公开课）：

```mermaid
%%{init: {'flowchart': {'curve': 'basis', 'nodeSpacing': 24, 'rankSpacing': 38, 'padding': 10}}}%%
flowchart LR
    M1("计算与线代基础<br/>6.1000 / 6.100A+B · 18.06"):::base

    subgraph CS["Course 6 · 离散、算法与机器学习"]
        M2("离散与算法必修<br/>6.1200 · 6.1210 · 6.1220"):::base
        M3("概率统计基础 (3 选 1)<br/>14.30 / 18.600 / 6.3700"):::core
        M4("机器学习与 CS 选修<br/>6.3900 · 15.053 / 6.C571"):::depth
    end

    subgraph EC["Course 14 · 经济学与计量因果"]
        M5("微观经济与计量实验<br/>14.01/03 · 14.32 (Lab)"):::core
        M6("经济选修 (DS + Theory 3 门)<br/>14.36/38 · 14.12 · 14.15 · 14.19"):::domain
    end

    M7("Project-based (两门 CI-M)<br/>6.UAR/UAT/15.276 + 14.33 等"):::domain

    M1 --> M2 --> M4 --> M7
    M1 --> M3 --> M4
    M3 --> M5
    M1 --> M5 --> M6 --> M7

    classDef base fill:#1e293b,stroke:#64748b,color:#f8fafc,stroke-width:1.2px
    classDef core fill:#0f766e,stroke:#2dd4bf,color:#f0fdfa,stroke-width:1.5px
    classDef depth fill:#312e81,stroke:#818cf8,color:#eef2ff,stroke-width:1.2px
    classDef domain fill:#78350f,stroke:#fbbf24,color:#fefce8,stroke-width:1.2px

    style CS fill:transparent,stroke:#6366f1,stroke-dasharray:4 3,stroke-width:1px
    style EC fill:transparent,stroke:#0f766e,stroke-dasharray:4 3,stroke-width:1px

    click M1 "../../数学基础/MIT1806/" "查看 MIT 18.06"
    click M2 "../../数据结构与算法/CS170-BigDataAlgo/" "查看算法参考：UCB CS 170"
    click M3 "../../概率论/Stat110/" "查看概率参考：Harvard Stat 110"
    click M4 "../../统计决策与运筹/MSE111-15053/" "查看 MIT 15.053 最优化"
    click M5 "../../因果推断与实验设计/Causal-Inference/" "查看因果推断专题"
    click M6 "../../图数据科学与网络分析/Network-Science/" "查看复杂网络科学"
    click M7 "../../领域数据科学/MIT14310x/" "查看 MIT 14.310x 实证数据分析"
```

切换下方选项卡，分别查看 **Course 6-14 本科主修**、**IDSS 本科辅修（Minor）** 以及 **MITx MicroMasters** 的官方原始模块要求：

=== "Course 6-14（本科主修）"

    除 MIT 全校通识要求（GIRs，共 17 门：含科学基础 [18.01 / 18.02](../数学基础/MIT-Calculus.md) 等 6 门、人文社科 HASS 8 门、REST 2 门（可由 `6.1200[J]` 与 `18.06` 满足）以及 Laboratory 1 门（可由 `14.32` 满足））外，`Course 6-14` 的 **Departmental Program（177–180 MIT Units，含专业内两门 CI-M）** 按官方 Degree Chart 划分如下：

    | 官方原始模块分类（MIT Catalog Degree Chart） | 学分 / 门数 | 官方课程要求与结构逻辑 |
    | :--- | :--- | :--- |
    | **1. Required — Mathematics（数学必修）** | 1 门（12 units） | 线性代数（2 选 1）：[18.06](../数学基础/MIT1806.md) (*Linear Algebra*) 或 **`18.C06[J]`** (*Linear Algebra and Optimization*) |
    | **2. Required — Computation / Algorithms（计算与算法必修）** | 4 项（48 units） | 入门编程（12 units）：`6.1000` (*Intro to Programming and CS*) 或 **`6.100A` + `6.100B`**；<br>计算机离散数学：**`6.1200[J]`** (*Mathematics for Computer Science*，原 `6.042J`)；<br>算法导论：**`6.1210`** (*Introduction to Algorithms*，原 `6.006`)；<br>算法设计与分析：**`6.1220[J]`** (*Design and Analysis of Algorithms*，原 `6.046J`) |
    | **3. Required — Economics（经济学必修）** | 2 门（24 units） | 微观经济学：**`14.01`** (*Principles of Microeconomics*，亦可用 **`14.03`** *Microeconomic Theory and Public Policy* 替代)；<br>计量经济数据科学：**`14.32`** (*Econometric Data Science*，同时满足全校 Laboratory Requirement) |
    | **4. Required — Introductory Probability and Statistics（概率统计必修）** | 1 门（12 units，3 选 1） | **`14.30`** (*Intro to Statistical Methods in Economics*)、**`18.600`** (*Probability and Random Variables*) 或 **`6.3700`** (*Introduction to Probability*，原 `6.041`) |
    | **5. Required — Data Science（数据科学必修）** | 1 门（12 units） | 机器学习导论：**`6.3900`** (*Introduction to Machine Learning*，原 `6.036`) |
    | **6. Required — Project-based（两门 CI-M 沟通与研究必修）** | 2 门（21–24 units） | • **工科/数据沟通组（3 选 1，9–12 units，CI-M）**：**`6.UAR[J]`** (*Seminar in Undergraduate Advanced Research*)、**`6.UAT`** (*Oral Communication*) 或 **`15.276`** (*Communicating with Data*)；<br>• **经济学研究与沟通组（4 选 1，12 units，CI-M）**：**`14.05`** (*Intermediate Macroeconomics*，亦可按目录注释选用 `14.03`)、**`14.18`** (*Mathematical Economic Modeling*)、**`14.33`** (*Research and Communication in Economics*) 或 **`14.35`** (*Why Markets Fail*) |
    | **7. Electives — Computer Science Elective（CS 选修）** | 1 门（12 units，4 选 1） | **`6.3260[J]`** (*Networks*，原 `6.207[J]`)、**`6.C395[J]`** (*Algorithmic and Human Decision-Making*)、**`6.C571[J]`** (*Optimization Methods*) 或 [15.053](../统计决策与运筹/MSE111-15053.md) (*Optimization Methods in Business Analytics*) |
    | **8. Electives — Economics Electives（经济学选修）** | 3 门（36 units） | 从 **Data Science** 与 **Theory** 两组中共选 3 门，且**每组至少选 1 门**：<br>• *Data Science 组*（14 门）：如 **`14.20`**（产业组织）、**`14.27`**（数字经济）、**`14.36`**（高级计量）、**`14.38`**（ML/AI 因果与结构参数推断）、**`14.39`**（大规模决策与推断）、`14.41`/`14.64`/`14.75`/`15.780` 等；<br>• *Theory 组*（8 门）：如 `14.04`（中级微观理论）、**`14.12`**（博弈论应用）、`14.13`（行为经济学）、**`14.15[J]`**（网络）、`14.16`（策略与信息）、**`14.19`**（市场设计）、`14.26[J]`、`14.54` |

=== "IDSS 本科辅修（Minor）"

    为覆盖全校各理工与社科专业本科生，IDSS 设立了全校统一的 **Minor in Statistics and Data Science**（共 **6 组模块、7 门课，合计 84 units**，规定**至少 4 门课不得与主修专业或其他辅修重复计分**）：

    | 官方原始模块名称 | 选课数量与学分 | 官方核准课程池（Approved Subjects） |
    | :--- | :--- | :--- |
    | **1. Foundation 1** | 1 项（12 units） | `6.1000` (*Intro to Programming and CS*)；或 **`6.100A` + `6.100B`**（Python 编程 + 计算思维与数据科学导论） |
    | **2. Foundation 2** | 1 门（12 units） | [18.06](../数学基础/MIT1806.md) (*Linear Algebra*)、`18.03` (*Differential Equations*) 或 `2.087` (*Engineering Mathematics: Linear Algebra and ODEs*) |
    | **3. Statistics 1** | 1 门（12 units） | **`6.3700`**（原 `6.041` *Intro to Probability*）、**`18.600`** (*Probability and Random Variables*)、**`14.30`** (*Intro to Statistical Methods in Economics*)、`1.010`、`9.07`、`15.069`、`16.09` |
    | **4. Statistics 2** | 1 门（12 units） | [18.650](../数理统计/MIT18650.md)`[J]` (*Fundamentals of Statistics*)、**`14.32`** (*Econometric Data Science*) 或 **`15.075[J]`** (*Statistical Thinking and Data Analysis*) |
    | **5. Computation & Data Analysis** | 2 门（24 units） | 11 选 2，代表课包括：**`6.3900`** (*Intro to Machine Learning*)、**`6.3800`** (*Intro to Inference*)、[18.065](../数学进阶/MIT18065.md) (*Matrix Methods in Data Analysis, Signal Processing, and Machine Learning*)、[15.053](../统计决策与运筹/MSE111-15053.md) (*Optimization Methods in Business Analytics*)、**`14.36`** (*Advanced Econometrics*)、`6.8301` (*Advances in Computer Vision*)、`6.8711[J]`、`1.00`、`2.086`、`16.90`、`18.642` |
    | **6. Capstone Subject** | 1 项（12 units） | **`IDS.012[J]`** (*Statistics, Computation and Applications*)；或 **`6.C01`** (*Modeling with Machine Learning: from Algorithms to Applications*) 搭配任一 6-unit 学科模块（`6.C011`、`1.C01`、`2.C01`、`3.C01[J]`、`7.C01`、`22.C01`，须同步修读方可获学分） |

=== "MITx MicroMasters（全球在线）"

    由 MIT IDSS 设计并托管于 edX / MIT Learn 的 **MicroMasters in Statistics and Data Science (MM SDS)** 对标 MIT 校内本研过渡难度；修完四门核心课并通过综合监考大考（Capstone Exam）后，可用于申请抵扣 MIT IDSS 社会工程系统博士项目及多所合作院校硕士学分：

    | 序号 | MITx 课号（对应校内原课） | 英文原名 | 中文译名 | 课程定位与核心内容 |
    | :--- | :--- | :--- | :--- | :--- |
    | **1** | **`6.431x`**<br>*(校内 `6.3700` / `6.431`)* | Probability — The Science of Uncertainty and Data | 概率论：不确定性与数据的科学 | 概率必修课（John Tsitsiklis & Patrick Jaillet 讲授），覆盖贝叶斯推断直觉、离散与连续分布、条件期望、大数定律、泊松过程与马尔可夫链。 |
    | **2** | **[18.6501x](../数理统计/MIT18650.md)**<br>*(校内 `18.650` / `IDS.014`)* | Fundamentals of Statistics | 统计学基础 | 数理统计必修课（Philippe Rigollet 讲授），结合现代学习理论系统讲授参数估计一致性与渐近正态性、Fisher 信息与 Cramér-Rao 下界、MLE、矩估计、假设检验（Wald / 似然比 / 卡方检验）、贝叶斯统计、线性与广义线性模型（GLM）及 PCA 理论。 |
    | **3** | **`6.86x`**<br>*(校内 `6.3900` / `6.867`)* | Machine Learning with Python: from Linear Models to Deep Learning | Python 机器学习：从线性模型到深度学习 | 机器学习必修课（Regina Barzilay & Tommi Jaakkola 讲授），从感知机、大间隔分类器（SVM/核方法）与协同过滤推荐系统出发，要求推导并实现神经网络（CNN/RNN）、EM 算法与混合高斯模型、马尔可夫决策过程（MDP）与强化学习。 |
    | **4** | **Track Elective（赛道选修）**：<br>• [14.310x](../领域数据科学/MIT14310x.md) / `14.310Fx` *(Methods/Social Science Track)*<br>• **`6.419x`** *(General Track)*<br>• *(拓展)* `IDS.S24x` (*Time Series*) | • Data Analysis in Social Science — Assessing Your Knowledge<br>• Data Analysis: Statistical Modeling and Computation in Applications | • 社会科学中的数据分析（Esther Duflo & Sara Ellison 主讲）<br>• 数据分析：应用中的统计建模与计算 | 实证与领域建模必修：<br>• [14.310x](../领域数据科学/MIT14310x.md) 聚焦随机对照试验（RCT）、观测数据回归与因果识别（工具变量 IV、断点回归 RDD、双重差分 DiD）；<br>• `6.419x` 覆盖高维基因组网络、时空数据、小波与图谱聚类、时间序列与空间统计分析。 |
    | **5** | **`CFx`** | Capstone Exam in Statistics and Data Science | 统计与数据科学综合顶点监考大考 | 连续 4 场、每场 2 小时的严格在线监考综合考核，综合检验前四门课的数学推导与编程掌握程度。 |

---

## 核心课表与站内映射

下表汇总 Course 6-14 与 IDSS 校内最具代表性的核心与选修课号，并标出本站收录或高度匹配的公开课入口：

| 学科维度 | 课号（旧课号对照） | 英文原名 | 中文译名 | 核心教学内容与站内映射 |
| :--- | :--- | :--- | :--- | :--- |
| **计算与数据科学启蒙** | **`6.100A` + `6.100B`**<br>*(原 `6.0001` + `6.0002`)* | Intro to CS Programming in Python / Intro to Computational Thinking and Data Science | Python 计算机科学编程导论 / 计算思维与数据科学导论 | John Guttag 主创。`6.100B` 在大一即引入背包与图最优化建模、动态规划、随机游走、蒙特卡洛模拟、置信区间实验与曲线拟合过拟合分析（站内 Python 入门可对照 [CS50P](../编程入门/CS50P.md) / [UCB CS 61A](../编程入门/CS61A.md)）。 |
| **数学与最优化** | **[18.06](../数学基础/MIT1806.md)** / **`18.C06`** | Linear Algebra / Linear Algebra and Optimization | 线性代数 / 线性代数与最优化 | Gilbert Strang 创立的线性代数经典课（四个基本子空间、投影与最小二乘、特征值、SVD，进阶矩阵见 [MIT 18.065](../数学进阶/MIT18065.md)）；新版 `18.C06` 直接在线代课程内融合梯度下降、凸性与线性/二次规划对偶。 |
| | **[15.053](../统计决策与运筹/MSE111-15053.md)** / **`6.C571[J]`** | Optimization Methods in Business Analytics / Optimization Methods | 商业分析中的最优化方法 / 最优化方法 | 均为 `Course 6-14` CS 选修池代表课：涵盖线性规划（LP）、灵敏度与影子价格、网络优化模型、整数规划（分支定界）、非线性规划与不确定性优化（高阶凸优化见 [Stanford EE364A](../最优化与运筹/EE364A.md)）。 |
| **算法与机器学习** | **`6.1210`** *(原 `6.006`)*<br>**`6.1220[J]`** *(原 `6.046J`)* | Introduction to Algorithms / Design and Analysis of Algorithms | 算法导论 / 算法设计与分析 | 《算法导论》（CLRS）发源地课程，`Course 6-14` 双必修：数据结构、哈希、最短路与动态规划；`6.1220[J]` 深入网络流、线性规划归约、随机算法、密码学算法与摊还/近似复杂度分析（站内算法对照 [UCB CS 170](../数据结构与算法/CS170-BigDataAlgo.md)，前置离散对照 [UCB CS 70](../数据结构与算法/CS70.md)）。 |
| | **`6.3900`** *(原 `6.036`)* | Introduction to Machine Learning | 机器学习导论 | EECS 本科机器学习主力课：线性分类与回归、正则化、梯度下降、神经网络与卷积网络、状态机与循环网络、强化学习（MDP/Q-Learning）、决策树与聚类（站内对照 [Stanford CS 229](../机器学习/CS229.md) 或 [UCB CS 189](../机器学习/CS189.md)）。 |
| | **`6.3800`** *(原 `6.008`)* | Introduction to Inference | 推断导论 | IDSS 本科辅修 Computation & Data Analysis 选修课，融合信息论与概率图模型：有向/无向图模型、消息传递算法、隐马尔可夫模型（HMM 维特比解码）、卡尔曼滤波、EM 算法与变分/MCMC 推断。 |
| **概率与现代数理统计** | **`18.600`** / **`6.3700`** *(原 `6.041`)* | Probability and Random Variables / Introduction to Probability | 概率与随机变量 / 概率论导论 | 基于微积分的概率空间、多维随机变量变换、条件分布与条件期望、特征函数、中心极限定理与随机过程导引（站内概率主干见 [Harvard Stat 110](../概率论/Stat110.md) / [UCB Data 140](../概率论/Data140.md)）。 |
| | **[18.650](../数理统计/MIT18650.md)`[J]`** *(跨列 `IDS.014[J]`)* | Fundamentals of Statistics | 统计学基础 | 数学系与 IDSS 合开的现代数理统计核心课（IDSS 本科辅修 Statistics 2 选修与 MicroMasters 核心必修），将经典参数统计（MLE / 假设检验 / GLM）与高维统计学习理论衔接起来。 |
| **经济学、因果推断与网络博弈** | **`14.30`** | Introduction to Statistical Methods in Economics | 经济学统计方法导论 | 面向实证经济学的概率论与数理统计推断，强调实验设计、核密度非参数估计与渐近回归推导。 |
| | **`14.32`** | Econometric Data Science | 计量经济数据科学 | `Course 6-14` 的核心实证必修课（满足全校 Laboratory Requirement，亦列于 IDSS 辅修 Statistics 2；延续 Angrist & Pischke *Mastering 'Metrics* 传统），系统训练观测数据下的因果识别方法：随机实验、多元回归与遗漏变量偏误、工具变量（IV）、断点回归（RDD）与双重差分（DiD），结合 R/Stata 论文复现（站内参考 [MIT 14.310x](../领域数据科学/MIT14310x.md)、[因果推断](../因果推断与实验设计/Causal-Inference.md) 与 [A/B Testing](../因果推断与实验设计/AB-Testing.md)）。 |
| | **`14.12`** / **`14.19`** | Economic Applications of Game Theory / Market Design | 博弈论的经济应用 / 市场设计 | 纳什均衡、子博弈精炼均衡、不完全信息贝叶斯博弈、拍卖机制设计（VCG 拍卖、广告竞价）与双边匹配算法（Gale-Shapley 稳定匹配）。 |
| | **`14.15[J]`** *(跨列 `6.3260[J]`，原 `6.207[J]`)* | Networks | 网络科学 | 图论与博弈论在社交网络、金融传染网络、供应链韧性、舆论扩散与平台网络效应建模中的交叉应用（站内参考 [Network Science](../图数据科学与网络分析/Network-Science.md)）。 |

---

## 对自学者的参考与取舍

### 值得借鉴的设计

* **打通“预测模型 → 因果效应 → 机制设计”的决策链条**：在双边市场定价、广告竞价、推荐策略与公共政策评估中，预测相关性和评估干预效果是两个不同层次的问题。MIT 将计量因果推断（`14.32`）和博弈与市场设计（`14.12`/`14.19`）写入本科主修主干，清楚标明了算法工程之外的另一条重要纵深。
* **线性代数、最优化与现代数理统计紧密耦合**：无论是新设立的 `18.C06[J]`（线性代数与最优化融合课），还是 `6-14` CS 选修池中的 [15.053](../统计决策与运筹/MSE111-15053.md) / `6.C571[J]`，都强调优化方法的底层位置；而 IDSS 体系中的 [18.650](../数理统计/MIT18650.md) 跳过了繁琐的传统查表套路，直接用渐近分析、集中不等式、Fisher 信息下界与广义线性模型串联统计推断，与机器学习理论过渡顺畅。
* **公开度高、结构严谨的 MicroMasters 路线**：对于希望在有限时间内完成高强度理论与编程训练的自学者，IDSS MicroMasters 的 `6.431x`（概率）→ [18.6501x](../数理统计/MIT18650.md)（数理统计）→ `6.86x`（机器学习）→ [14.310x](../领域数据科学/MIT14310x.md)（社会科学实证与因果）四课序列公开资料齐备、难度递进明确。

### 局限性与自学可裁剪之处

* **数据工程与关系数据库比重让位于算法与数学理论**：在 `Course 6-14` 和 IDSS Minor 中，关系数据库系统（`6.5830`，原 `6.830`）与分布式工程系统并非必修，`6-14` 的计算机学分高度集中在编程导论（`6.1000` / `6.100A+B`）、离散数学（`6.1200[J]`）、算法分析（`6.1210`/`6.1220[J]`）与机器学习（`6.3900`）。面向工业界数据平台或工程岗位的自学者，宜对照 [UC Berkeley](./UC-Berkeley.md) 补齐 [Data 100](../数据科学导论/Data100.md) 与 [Data 101](../数据工程与集成/Data101.md) / [CS 186](../数据库系统/CS186.md)。
* **按个人目标裁剪经济学深度与理工通识**：完整修读 `Course 6-14` 需要同时负担 MIT 的物理/化学/生物通识课（GIRs）以及多门中高级经济学理论课，跨度较大。如果不以计量经济或机制设计为主要方向，自学者完全可以以 IDSS Minor 的 6 组模块（7 门课）或 MicroMasters 四课为主线，再按兴趣叠加 MIT 公开度很高的交叉领域课，例如 [MIT 18.S191 科学计算](../领域数据科学/MIT18S191.md)、[MIT 18.S096 量化金融](../领域数据科学/MIT18S096.md) 或 [MIT 6.047 计算生物学](../领域数据科学/CompBio.md)。
