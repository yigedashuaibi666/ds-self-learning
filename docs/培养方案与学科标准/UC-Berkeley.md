# UC Berkeley — B.A. in Data Science（CDSS）

> **学校与学位**：University of California, Berkeley（加州大学伯克利分校）· Bachelor of Arts in Data Science  
> **样本池与口径**：`Pool A（独立数据科学主修）` ｜ **核对基准**：CDSS 现行本科主修要求（2026-12 复核）  
> **所属学院**：College of Computing, Data Science, and Society（CDSS，计算、数据科学与社会学院）  
> **官方直达**：[CDSS 主修要求总表](https://cdss.berkeley.edu/dsus/academics/majorrequirements) ｜ [Domain Emphasis 官方目录](https://cdss.berkeley.edu/dsus/academics/domain-emphasis) ｜ [`DATA` 课程目录](https://guide.berkeley.edu/courses/data/)

---

## 学科沿革与学术定位

加州大学伯克利分校的本科数据科学专业（B.A. in Data Science）是全球高等教育界最早系统成建制、公开课程资源影响范围最广的数据科学本科方案之一。该项目的院系演化，直观记录了北美研究型大学将数据科学从跨系交叉方向发展为独立学院的历程。

这一专业最初由电子工程与计算机科学系（EECS，横跨工程学院与文理学院）、统计系（Statistics）以及信息学院（School of Information）联合发起，于 2018 年获批设立本科主修，隶属计算、数据科学与社会学部（Division of CDSS）。2023 年 5 月，加州大学校董会正式批准将其升格为独立学院 **CDSS（College of Computing, Data Science, and Society）**——这是伯克利逾半个世纪以来新建的第一个学院，统计系、文理方向的计算机科学专业以及计算生物学中心等均纳入或共建于学院框架之下。

在课程设计上，由 Michael I. Jordan、David Wagner、John DeNero、Ani Adhikari、Deborah Nolan 等学者主导的团队采取了**自顶向下的数据驱动范式**，试图改变“前两年只修抽象微积分与系统编程、高年级才接触真实数据”的传统排课节奏。大一第一学期便开设原生导论课 [DATA C8](../数据科学导论/Data8.md)，在零微积分前置条件下借助 Python 与计算重抽样（置换检验、Bootstrap）同步建立计算思维与统计推断直觉；同时在顶层学位要求中制度化嵌入 **Human Contexts and Ethics（HCE，人类情境与伦理）** 与 **Domain Emphasis（DE，领域聚焦）**，要求学生将定量工具置于具体的学科问题与社会语境中审视。这一理念直接决定了伯克利“低年级低门槛入门、高年级强分支纵深、跨年级绑定应用域”的模块结构。

---

## 培养架构与修读脉络

伯克利官方将主修要求划分为两大纵向阶段——**Lower-Division Requirements（低年级基础必修，共 7 门）**与 **Upper-Division Requirements（高年级核心与纵深模块，约 8 门、合计至少 28 学分）**，并由 **Domain Emphasis（1 门低年级 + 2 门高年级）** 贯穿其间。下图概括了各官方模块的先修递进关系（点击节点可直达本站对应代表课程）：

```mermaid
%%{init: {'flowchart': {'curve': 'basis', 'nodeSpacing': 26, 'rankSpacing': 40, 'padding': 10}}}%%
flowchart LR
    subgraph LD["Lower-Division 低年级基础"]
        B1("数据科学导论<br/>DATA C8"):::core
        B2("数学与程序基础<br/>微积分 · 线代 · CS 61A/B"):::base
    end

    subgraph UD["Upper-Division 高年级核心与纵深"]
        B3("数据生命周期主干<br/>DATA C100"):::core
        B4("高年级概率论<br/>DATA C140 / STAT 134"):::base
        B5("计算与推断纵深 CID<br/>DATA 101 · CS 186 · STAT"):::depth
        B6("建模学习与决策 MLDM<br/>DATA C102 · CS 189 · C182"):::depth
    end

    B7("伦理与领域聚焦<br/>HCE (DATA C104) · DE 3 门"):::domain

    B1 --> B3
    B2 --> B3
    B2 --> B4
    B3 --> B5
    B3 --> B6
    B4 --> B6
    B5 --> B7
    B6 --> B7

    classDef base fill:#1e293b,stroke:#64748b,color:#f8fafc,stroke-width:1.2px
    classDef core fill:#0f766e,stroke:#2dd4bf,color:#f0fdfa,stroke-width:1.5px
    classDef depth fill:#312e81,stroke:#818cf8,color:#eef2ff,stroke-width:1.2px
    classDef domain fill:#78350f,stroke:#fbbf24,color:#fefce8,stroke-width:1.2px

    style LD fill:transparent,stroke:#64748b,stroke-dasharray:4 3,stroke-width:1px
    style UD fill:transparent,stroke:#0f766e,stroke-dasharray:4 3,stroke-width:1px

    click B1 "../../数据科学导论/Data8/" "查看 UCB Data 8"
    click B2 "../../编程入门/CS61A/" "查看 UCB CS 61A"
    click B3 "../../数据科学导论/Data100/" "查看 UCB Data 100"
    click B4 "../../概率论/Data140/" "查看 UCB Data 140"
    click B5 "../../数据工程与集成/Data101/" "查看 UCB Data 101"
    click B6 "../../统计决策与运筹/Data102/" "查看 UCB Data 102"
    click B7 "#domain-emphasis" "跳转至 22 个官方 Domain Emphasis"
```

按照 UC Berkeley Academic Guide 原始分类，各一级阶段与子模块的学分要求和前置约束如下：

| 官方一级阶段 | 官方原始模块名称（Original Bucket） | 修读门数 / 学分要求 | 模块定位与先修约束 |
| :--- | :--- | :--- | :--- |
| **Lower-Division**<br>（低年级基础层） | **Foundations of Data Science** | 1 门（4 units） | 专业入门导论课（[DATA C8](../数据科学导论/Data8.md)） |
| | **Calculus** | 2 门（8 units） | 单变量微积分 I & II |
| | **Linear Algebra** | 1 门（4 units，或组合路径） | 线性代数（进入 [DATA C100](../数据科学导论/Data100.md) 及高阶机器学习的核心前置） |
| | **Program Structures** | 1 门（3–4 units） | 程序抽象与软件构造（[COMPSCI 61A](../编程入门/CS61A.md) 或 `DATA C88C`） |
| | **Data Structures** | 1 门（4 units） | 数据结构与算法基础（[COMPSCI 61B](../数据结构与算法/CS61B.md) 或 `CS 61BL`） |
| | **Domain Emphasis — Lower-Division** | 1 门（3–4 units） | 所选应用领域的低年级导论或先修课 |
| **Upper-Division**<br>（高年级核心层，合计须 $\ge 28$ units） | **Core Upper-Division Data Science** | 1 门（4 units） | 数据生命周期核心必修课（[DATA C100](../数据科学导论/Data100.md)） |
| | **Probability** | 1 门（4 units） | 高年级概率论（修读 MLDM 模块的**强制前置**） |
| | **Computational and Inferential Depth (CID)** | 至少 2 门（合计 $\ge 7$ units） | 计算系统、数据工程与统计推断纵深选修池 |
| | **Modeling, Learning, and Decision-Making (MLDM)** | 1 门（4 units） | 机器学习、统计预测与决策建模核心课 |
| | **Human Contexts and Ethics (HCE)** | 1 门（3–4 units） | 数据历史、技术社会学（STS）与算法伦理 |
| | **Domain Emphasis — Upper-Division** | 2 门（合计 6–8 units） | 所选应用领域的高年级专业深化课 |

!!! info "关键学籍与课程计分规则（No Double-Counting 与 `DATA C88S` 说明）"

    * **禁止重复计分（No Double-Counting Rule）**：在主修内部，**任何一门课程不得同时计入两个不同的模块**。例如某门经济学高阶课不能同时充抵 CID 与 Economics Domain Emphasis；另按 2026 年 12 月复核的 [CDSS 主修要求总表](https://cdss.berkeley.edu/dsus/academics/majorrequirements)，[DATA C102](../统计决策与运筹/Data102.md) 现行主要列于 MLDM 选修池（历史学年亦曾兼列 CID，具体须以入学届别主修表为准，且同样适用不可重复计分规则）。
    * **`DATA C88S` 的衔接定位**：`DATA C88S`（原 `STAT 88`，3 units）是一门低年级衔接课（Connector Course），用于满足 **Data Science Minor（辅修）** 的概率要求，或供数学基础较弱的低年级学生在修读高年级概率课前打底。**B.A. 主修的 Probability 模块必须通过 `DATA C140`、`STAT 134`、`EECS 126` 等 100+ 号段高年级概率课完成**，且修完 `STAT 134` / `DATA C140` 后再修 `DATA C88S` 不计学分。

---

## 核心课表与站内映射

以下按伯克利官方模块列出核心必修与代表性选修课号；凡本站已收录对应课程卡片（或高匹配度自学替代课），均已附站内链接。

### 1. Lower-Division Requirements（低年级基础模块）

| 官方子模块 | 课号（Course Number） | 英文原名 | 中文译名 | 核心教学内容与培养定位 |
| :--- | :--- | :--- | :--- | :--- |
| **Foundations** | **[DATA C8](../数据科学导论/Data8.md)** 或 **`STAT 20`**<br>*(跨列 `CS C8` / `INFO C8` / `STAT C8`)* | Foundations of Data Science | 数据科学基础 | 配套开源教材 *Computational and Inferential Thinking*。以 Python（`datascience` 库）为载体，在零微积分假设下讲授表格操作、可视化、随机模拟、置换检验、Bootstrap 置信区间、中心极限定理直觉、线性回归与 k-NN 分类（现行要求亦接受 `STAT 20`）。 |
| **Calculus** | **`MATH 51` + `MATH 52`**（或 **`DATA 89`** 替代微积分 II）<br>*(原课号 `MATH 1A`+`1B` 及 `16A/16B` 等序列仍兼容)* | Calculus I & II | 微积分 I & II | 单变量微分、积分、级数与常微分方程初步，是后续连续型概率分布与梯度优化的前置基础；`DATA 89` 为面向数据科学定制的微积分 II 路径。站内自学可参考 [MIT 18.01 / 18.02](../数学基础/MIT-Calculus.md)。 |
| **Linear Algebra** | **`MATH 54`** 或 **`MATH 56`**<br>*(替代路径：`EECS 16A`+`16B`、`PHYSICS 89` 或 `MATH 110`；`STAT 89A` 为已停开的历史替代课)* | Linear Algebra and Differential Equations / Linear Algebra | 线性代数与微分方程 / 线性代数 | 矩阵运算、向量空间、正交投影与最小二乘、特征值分解与奇异值分解（SVD）。其中 `MATH 56` 侧重数据科学场景下的矩阵分解与数值应用视角。站内基础与进阶分别见 [MIT 18.06](../数学基础/MIT1806.md) 与 [MIT 18.065](../数学进阶/MIT18065.md)。 |
| **Program Structures** | **[COMPSCI 61A](../编程入门/CS61A.md)**<br>或 **`DATA C88C`** | The Structure and Interpretation of Computer Programs / Computational Structures in Data Science | 计算机程序的构造和解释 / 数据科学中的计算结构 | `CS 61A` 涵盖 Python、Scheme 与 SQL，训练高阶函数、递归、面向对象与解释器原理；`DATA C88C`（原 `CS 88`）为紧接 `DATA C8` 设计的等位抽象编程课。 |
| **Data Structures** | **[COMPSCI 61B](../数据结构与算法/CS61B.md)**<br>*(或实验强化版 `CS 61BL`)* | Data Structures | 数据结构 | 以 Java 为载体，系统训练渐近复杂度分析、链表、哈希表、平衡搜索树、堆、图算法（最短路、最小生成树）、排序及大型软件项目测试（如 Gitlet）。 |
| *衔接拓展（选修/辅修）* | *`DATA C88S`（原 `STAT 88`）* | *Probability and Mathematical Statistics in Data Science* | *数据科学中的概率与数理统计基础* | *连接 `DATA C8` 与高年级概率统计的桥梁课：引入条件概率、离散与连续随机变量、期望方差、尾部不等式、贝叶斯先验/后验及偏差-方差权衡。* |

### 2. Upper-Division Core & Probability（高年级主干与概率模块）

**Core Upper-Division Data Science（1 门必修）**

* **[DATA C100](../数据科学导论/Data100.md)** *(跨列 `COMPSCI C100` / `STAT C100`)* — **Principles and Techniques of Data Science（数据科学原理与技术，4 units）**：配套开源教材 *Learning Data Science*，是衔接低年级基础与高年级纵深的核心必修课。课程完整串起数据科学生命周期（Data Science Lifecycle），涵盖 Pandas/SQL 数据清洗与关系代数、正则表达式文本处理、探索性数据分析（EDA）与可视化准则、抽样偏差与调查设计、特征工程、损失函数与正则化（$L_1$/$L_2$）、梯度下降与交叉验证、逻辑回归、PCA 降维与聚类。

**Probability Requirement（5 选 1，4 units，MLDM 模块强制前置）**

| 课号 | 英文原名 | 中文译名 | 课程风格与适配人群 |
| :--- | :--- | :--- | :--- |
| **[DATA C140](../概率论/Data140.md)** *(跨列 `STAT C140`)* | Probability for Data Science | 面向数据科学的概率论 | 由 Ani Adhikari 主创的本专业首选课。结合微积分、矩阵与 Python（SymPy/SciPy）计算，覆盖联合分布、条件期望、马尔可夫链（MCMC 基础）、泊松过程、多元高斯分布与条件正态回归。 |
| **`STAT 134`** | Concepts of Probability | 概率论概念 | 统计系传统手算概率课，习题推导技巧要求高，覆盖组合概率、连续分布变换与极限定理（站内同类可对照 [Harvard Stat 110](../概率论/Stat110.md)）。 |
| **`EECS 126`** | Probability and Random Processes | 概率与随机过程 | 理论与随机过程深度最高的选项，涵盖测度直觉、连续时间马尔可夫链、希尔伯特空间投影、卡尔曼滤波与信息论基础，适合后续修读 [COMPSCI 189](../机器学习/CS189.md) 等偏理论课程的学生（可参考 [随机过程与信息论](../概率论/Stochastic-Information.md)）。 |
| **`IND ENG 172`** | Probability and Risk Analysis for Engineers | 工程师概率与风险分析 | 工业工程与运筹系开设，侧重工程可靠性、随机风险建模与仿真。 |
| **`MATH 106`** | Mathematical Probability Theory | 数学概率论 | 数学系开设，强调严格数学分析与证明视角下的概率理论。 |

### 3. Computational and Inferential Depth — CID（计算与推断纵深模块）

CID 要求从官方批准课程池中修读 **至少 2 门课，且总学分 $\ge 7$ units**。设置该模块的目的，是避免高年级课程停留在浅层 API 调用，促使学生在底层数据系统、算法优化或高阶数理统计推断上形成实质专业深度。

| 纵深方向 | 代表性课号 | 英文原名 | 中文译名 | 核心教学内容 |
| :--- | :--- | :--- | :--- | :--- |
| **数据工程与数据库系统** | **[DATA 101](../数据工程与集成/Data101.md)** | Data Engineering | 数据工程 | 大规模数据管道构建、关系型与非关系型（NoSQL/文档/图）数据模型、查询优化、分布式处理（Spark）、数据质量治理与 ETL 架构。 |
| | **[COMPSCI 186](../数据库系统/CS186.md)** | Introduction to Database Systems | 数据库系统导论 | 关系数据库内部实现：磁盘与缓冲池管理、B+ 树索引、关系算子物理实现、外部排序、基于代价的查询优化器（Selinger）、并发控制（2PL/MVCC）与崩溃恢复（ARIES）。 |
| **因果、决策与实验推断** | **[DATA C102](../统计决策与运筹/Data102.md)** *(跨列 `STAT C102`)* | Data, Inference, and Decisions | 数据、推断与决策 | *（现行 CDSS 主修表主要列于下方 MLDM 池，历史学年兼列 CID，不可重复计分）* 涵盖多重假设检验与 FDR 控制、分层贝叶斯建模与近似推断、多臂老虎机（Bandits）与在线决策，部分学期另涵盖观测因果推断。 |
| **高阶统计理论与专项模型** | **[STAT 135](../数理统计/Stat135.md)** | Concepts of Statistics | 统计学概念 | 参数点估计（矩估计、MLE、充分统计量、Cramér-Rao 下界）、假设检验理论（Neyman-Pearson 引理、似然比检验）、非参数检验与方差分析。 |
| | **`STAT 151A`** | Linear Modelling: Theory and Applications | 线性模型：理论与应用 | 矩阵视角下的多元线性回归理论、高斯-马尔可夫定理、残差与杠杆值诊断、广义线性模型（GLM）、Lasso 与岭回归模型选择（站内可对照 [Stanford STATS 191](../回归与统计建模/STATS191.md) 或 [CMU 36-402](../回归与统计建模/CMU36401-402.md)）。 |
| | **[STAT 153](../回归与统计建模/Time-Series.md)** | Introduction to Time Series | 时间序列导论 | 时域与频域分析、平稳性、趋势与季节分解、ARIMA 模型、谱密度估计、状态空间与卡尔曼滤波预测。 |
| | **[STAT 156](../因果推断与实验设计/Causal-Inference.md)** | Causal Inference | 因果推断 | 随机对照试验（RCT）理论、观测数据倾向得分匹配、面板数据双重差分（DiD）、合成控制法与敏感性分析。 |
| | *`STAT 150` / `152` / `158`* | *Stochastic Processes / Sampling Surveys / Experimental Design* | *随机过程 / 抽样调查 / 实验设计* | *马尔可夫链、鞅与布朗运动（150）；复杂分层与整群抽样估计（152）；因子试验与响应曲面设计（158）。* |
| **算法、AI、优化与安全** | **[COMPSCI 170](../数据结构与算法/CS170-BigDataAlgo.md)** | Efficient Algorithms and Intractable Problems | 高效算法与难解问题 | 分治、图论、动态规划、线性规划与对偶、网络流、NP 完全性、近似算法与随机算法（前置离散数学可参考 [UCB CS 70](../数据结构与算法/CS70.md)）。 |
| | **`COMPSCI 188`** | Introduction to Artificial Intelligence | 人工智能导论 | 状态空间搜索、约束满足问题（CSP）、博弈树、马尔可夫决策过程（MDP）、强化学习、贝叶斯网络与隐马尔可夫模型（HMM）。 |
| | **`EECS 127`** | Optimization Models in Engineering | 工程中的最优化模型 | 向量与矩阵范数、凸集与凸函数、最小二乘与正则化、线性规划（LP）、二次规划（QP）、半定规划与对偶理论（站内同类见 [Stanford EE364A](../最优化与运筹/EE364A.md) 与 [MIT 15.053（对标 MS&E 111）](../统计决策与运筹/MSE111-15053.md)）。 |
| | **`COMPSCI 161`** / **`INFO 159`** | Computer Security / Natural Language Processing | 计算机安全 / 自然语言处理 | 系统与密码学安全基础（`CS 161`）；计算语言学、词表示、序列建模与预训练语言模型（`INFO 159`）。 |

### 4. Modeling, Learning, and Decision-Making — MLDM（建模、学习与决策模块）

MLDM 要求修读 **1 门课（4 units）**，通常须先完成高年级 Probability 模块以及线性代数和微积分前置。

| 课号 | 英文原名 | 中文译名 | 核心教学内容与侧重差异 |
| :--- | :--- | :--- | :--- |
| **[COMPSCI 189](../机器学习/CS189.md)** | Introduction to Machine Learning | 机器学习导论 | 偏重数学推导与算法实现的 EECS 机器学习课，覆盖贝叶斯决策与高斯判别分析（LDA/QDA）、SVM 与核方法、矩阵微积分与反向传播、决策树与集成学习、PCA/CCA、谱聚类与学习理论。 |
| **[DATA C182](../深度学习/CS182.md)** *(跨列 `COMPSCI C182`)* | Designing, Visualizing and Understanding Deep Neural Networks | 深度神经网络的设计、可视化与理解 | 深度学习专项核心课：CNN、RNN/LSTM、Transformer 与自注意力机制、生成模型（VAE/GAN/Diffusion）、模型可解释性与训练动力学。 |
| **[DATA C102](../统计决策与运筹/Data102.md)** *(跨列 `STAT C102`)* | Data, Inference, and Decisions | 数据、推断与决策 | 若未用于充抵 CID，可作为本系核心决策课修读，将频率学派与贝叶斯不确定性量化、因果推断与在线序列决策（[多臂老虎机](../强化学习与序列决策/Bandits.md) / RL）衔接在一起。 |
| **`STAT 154`** | Modern Statistical Prediction and Machine Learning | 现代统计预测与机器学习 | 侧重统计学习理论：再生核希尔伯特空间（RKHS）、经验风险最小化、高维正则化、广义可加模型（GAM）、树集成与交叉验证统计性质（入门参考 [ISLP](../机器学习/ISLP.md)）。 |
| **`IND ENG 142`** *(或 `142A`)* | Introduction to Machine Learning and Data Analytics | 机器学习与数据分析导论 | 工业工程与运筹商业分析视角，面向运营、供应链、金融与医疗决策场景的回归、分类、聚类及时间序列预测应用。 |

### 5. Human Contexts and Ethics — HCE（人类情境与伦理模块）

HCE 要求修读 **1 门课（3–4 units）**，把数据生产背后的历史脉络、制度偏见与治理问责纳入必修视野：

* **`DATA C104`** *(跨列 `HISTORY C184D` / `STS C104`)* — **Human Contexts and Ethics of Data（数据的人类情境与伦理，4 units）**：CDSS 原生设计的代表必修课，由科技史与 STS（科学、技术与社会）学者主讲，系统分析人口普查与统计分类史、知情同意与隐私法演进、预测性警务与信贷评分中的结构性偏见、平台劳动与算法问责制。
* **其他官方获批替代课程**：`INFO 188` (*Behind the Data: Humans and Values*)、`COMPSCI 195` (*Social Implications of Computer Technology*)、`AMERSTD C134` / `AFRICAM C134` (*Information Technology and Society*)、`BIO ENG 100` (*Ethics in Science and Engineering*)、`ISFS C100` 等。

### 6. Domain Emphasis — DE（领域聚焦机制与 22 个官方方向） {#domain-emphasis}

为避免数据科学脱离具体研究问题，伯克利要求每位本科生从官方维护的跨学科集群中选定 **1 个 Domain Emphasis**，修读 **1 门低年级领域导论课 + 2 门高年级领域深化课**（共 3 门）。相比修读双学位，这一机制以较低学分成本把领域知识嵌入了主修结构，也避免了零散选修带来的碎片化。

??? note "展开查看 22 个官方 Domain Emphasis 完整列表"

    | 学科大类 | 官方原始 Domain Emphasis 名称 | 核心交叉主题与课程来源院系举例 |
    | :--- | :--- | :--- |
    | **数理、物理与工程类** | 1. **Applied Mathematics and Modeling**（应用数学与建模） | 数值分析、偏微分方程、连续优化与科学计算（Math） |
    | | 2. **Physical Science Analytics**（物质科学分析） | 天体物理观测数据、地球与行星科学、实验物理数据分析（Physics / Astro / EPS） |
    | | 3. **Robotics**（机器人学） | 运动学、反馈控制、传感器融合与机器人感知（EECS / MecEng） |
    | **商业、经济与组织类** | 4. **Business and Industrial Analytics**（商业与工业分析） | 风险决策、运筹优化、供应链与商业智能（IEOR / UGBA / Econ） |
    | | 5. **Economics**（经济学） | 微宏观理论、计量经济学、金融市场与产业组织（Econ） |
    | | 6. **Organizations and the Economy**（组织与经济） | 经济社会学、组织行为、劳动力市场与制度分析（Sociology / Econ / UGBA） |
    | **生命、健康与环境类** | 7. **Computational Methods in Molecular and Genomic Biology**（分子与基因组生物学计算方法） | 生物信息学、基因组测序算法、分子进化（MCB / CMPBIO / BioE）*（注：原 Human Biology 方向已于 2022 春后停招并整合至此方向及健康方向）* |
    | | 8. **Human and Population Health**（人类与人群健康） | 流行病学、生物统计、公共卫生监测与传染病建模（PBHLTH / Demog） |
    | | 9. **Neurosciences**（神经科学） | 计算神经科学、神经信号解码、脑成像分析（MCB / Psych / CogSci） |
    | | 10. **Ecology and the Environment**（生态与环境） | 生态系统建模、气候变化监测、环境遥感（ESPM / IntegBi） |
    | | 11. **Evolution and Biodiversity**（进化与生物多样性） | 系统发育树重构、群体遗传学、古生物与生物多样性数据库（IntegBi / ESPM） |
    | | 12. **Environment, Resource Management, and Society**（环境、资源管理与社会） | 环境经济学、能源转型政策、自然资源可持续治理（EEP / ESPM / ERG） |
    | **认知、心理与语言类** | 13. **Cognition**（认知科学） | 人类与机器认知建模、贝叶斯心智理论、感知与学习（CogSci / Psych） |
    | | 14. **Human Behavior and Psychology**（人类行为与心理学） | 心理测量学、行为实验设计、发展与临床心理学统计（Psych） |
    | | 15. **Linguistic Sciences**（语言科学） | 语音学、句法语义定量分析、语料库语言学与计算语言学（Ling） |
    | **社会、城市与空间类** | 16. **Quantitative Social Science**（定量社会科学） | 民意调查、政治行为计量、人口统计学与社会网络分析（PoliSci / Soc / Demog） |
    | | 17. **Inequalities in Society**（社会不平等） | 种族、阶层、教育与财富分配不平等的实证测量与公共政策评估（Soc / PubPol） |
    | | 18. **Urban Science**（城市科学） | 城市规划、交通网络模拟、住房市场与智慧城市治理（CYPLAN / CivEng） |
    | | 19. **Geospatial Information and Technology**（地理空间信息与技术） | GIS 地理信息系统、卫星遥感影像处理、空间统计学（Geog / ESPM） |
    | **人文、哲学与科技社会类** | 20. **Data Arts and Humanities**（数据艺术与数字人文） | 数字文献学、计算历史学、新媒体艺术与文化数据分析（DIGHUM / History / Art） |
    | | 21. **Philosophical Foundations: Evidence and Inference**（哲学基础：证据与推断） | 归纳逻辑、科学哲学、概率哲学与形式认识论（Philos） |
    | | 22. **Philosophical Foundations: Minds, Morals, and Machines**（哲学基础：心智、道德与机器） | 心智哲学、人工智能伦理学、规范伦理与道德判断（Philos） |
    | | *(附) **Science, Technology, and Society (STS)*** | *技术史、科学社会学与算法治理制度研究（History / STS，随年度目录维护）* |

---

## 对自学者的参考与取舍

### 值得借鉴的设计

* **原生融合主干替代“CS + 统计拼盘”**：许多高校早期的数据科学方案只是把计算机系与统计系既有课程拼在一张表里，容易出现语言割裂（统计用 R、系统用 C++/Java）和概念断层。伯克利自主研发的 `DATA` 核心课链——[DATA C8](../数据科学导论/Data8.md) → [DATA C100](../数据科学导论/Data100.md) → [DATA C140](../概率论/Data140.md) → [DATA 101](../数据工程与集成/Data101.md) / [DATA C102](../统计决策与运筹/Data102.md)——开源教材、讲义与作业高度齐备，是自学者最容易成体系跟读的公开主干之一。
* **统计推断与在线决策的现代化衔接**：从大一即用随机置换检验和 Bootstrap 建立抽样分布直觉，到高年级在 [DATA C102](../统计决策与运筹/Data102.md) 将多重检验（FDR）、分层贝叶斯、因果推断与多臂老虎机汇合，跳出了只讲经典小样本查表检验的窠臼。
* **数据工程下限与分层可选**：低年级由 [CS 61A](../编程入门/CS61A.md) 与 [CS 61B](../数据结构与算法/CS61B.md) 保证程序抽象与数据结构基本功，高年级同时提供面向工程管道的 [DATA 101](../数据工程与集成/Data101.md) 与面向关系数据库内核的 [CS 186](../数据库系统/CS186.md)，贴合现实项目中大量精力耗费在数据清洗、查询性能与管道治理的现状。

### 局限性与自学可裁剪之处

* **最优化与二阶矩阵理论未列入全员必修**：与 [Stanford B.S.](./Stanford.md) 和 [MIT Course 6-14](./MIT.md) 将最优化单列为独立核心模块不同，伯克利仅将无约束经验风险最小化与梯度下降嵌入 `DATA C100` 和 MLDM 课程，凸优化则放在 CID 选修课 `EECS 127` 中。若自学者面向算法研究、运筹决策或科学计算，建议在伯克利主干外主动补修 [MIT 18.065](../数学进阶/MIT18065.md) 与 [Stanford EE364A](../最优化与运筹/EE364A.md)（或 [MIT 15.053（对标 MS&E 111）](../统计决策与运筹/MSE111-15053.md)）。
* **按前置背景跳过过渡环节，灵活组合应用领域**：已具备基础编程与大学微积分背景的读者，不必机械拉长低年级节奏，可直接从 [CS 61A](../编程入门/CS61A.md)/[CS 61B](../数据结构与算法/CS61B.md) 与 [DATA C100](../数据科学导论/Data100.md) 起步；至于校内的 3 门 Domain Emphasis 与通识学分要求，自学者可以借用其“1 门领域导论 + 2 门定量专题”的思路，结合本站的[计算社科](../领域数据科学/MIT14310x.md)、[科学计算](../领域数据科学/MIT18S191.md)、[量化金融](../领域数据科学/MIT18S096.md)或[计算生物学](../领域数据科学/CompBio.md)按兴趣定制。

---

## 官方开源教材与课程门户

* **`DATA C8`（*Computational and Inferential Thinking*）**：[data8.org](https://www.data8.org/)
* **`DATA C100`（*Learning Data Science*）**：[ds100.org](https://ds100.org/)
* **`DATA C140`（*Probability for Data Science*）**：[data140.org](https://data140.org/)
* **`DATA 101`（*Data Engineering*）**：[data101.org](https://data101.org/)
* **`DATA C102`（*Data, Inference, and Decisions*）**：[data102.org](https://data102.org/)
