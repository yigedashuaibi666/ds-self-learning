# UC Berkeley — B.A. in Data Science 官方培养方案深度调研报告

> **学校全称**：University of California, Berkeley（加州大学伯克利分校）  
> **学位名称**：Bachelor of Arts in Data Science (B.A. in Data Science)  
> **所属学院**：College of Computing, Data Science, and Society (CDSS，计算、数据科学与社会学院)  
> **官方溯源基准**：UC Berkeley Academic Guide (`guide.berkeley.edu`) & CDSS Undergraduate Studies (`cdss.berkeley.edu`)

---

## 一、所属学院与建设背景（学科基因剖析）

加州大学伯克利分校的数据科学本科项目（B.A. in Data Science）是**全球高等教育界最具现象级影响力的数据科学标杆方案**。其制度演化直接折射了北美顶尖研究型大学将“数据科学”从交叉方向升格为独立一级学科门类的历史进程：

1. **从跨院系学部到半个世纪以来首个新学院（CDSS）**：
   - 该专业最初由电子工程与计算机科学系（EECS，隶属工程学院与文理学院）、统计系（Statistics，隶属文理学院）及信息学院（School of Information）联合发起，于 2018 年正式获批设立本科主修专业，隶属于当时的计算、数据科学与社会学部（Division of Computing, Data Science, and Society）。
   - **2023 年 5 月**，UC 系统董事会正式批准将 CDSS 升格为独立学院（**College of Computing, Data Science, and Society**）——这是伯克利逾 50 年来新建的第一个学院。统计系、计算机科学专业（文理方向）、计算生物学中心等整体并入或共建于 CDSS 麾下。
2. **“计算思维 + 推断思维 + 人类情境与领域问题”的三位一体基因**：
   - 以 Michael I. Jordan、David Wagner、John DeNero、Ani Adhikari、Deborah Nolan 等计算机与统计学泰斗为核心的课程设计团队，摒弃了传统“先上两年微积分和 C++ 再碰真实数据”的滞后模式，从大一第一学期的旗舰课 **`DATA C8`** 开始，直接用 Python 与重抽样/自助法（Bootstrap）融合**计算思维（Computational Thinking）**与**统计推断（Inferential Thinking）**。
   - 同时，伯克利在培养方案顶层强制嵌入了 **Human Contexts and Ethics（HCE，人类情境与伦理）** 与 **Domain Emphasis（DE，领域聚焦）**，主张“脱离真实领域与社会伦理的数据科学只是空洞的算力技巧”。

---

## 二、官方原始模块划分与修读架构

> **重要说明**：以下严格还原 UC Berkeley Academic Guide 官方原始模块划分（严禁套用外部模板改写）。伯克利将整个专业划分为两大纵向阶段——**Lower-Division Requirements（低年级基础必修，7 门课）**与 **Upper-Division Requirements（高年级核心与深度模块，约 8 门课 / 至少 28 学分）**，外加横跨高/低年级的 **Domain Emphasis（领域聚焦，3 门课，含 1 门低年级 + 2 门高年级）**。

### 2.1 官方全局架构总览表

| 官方一级阶段                                                  | 官方原始模块名称（Original Bucket Name）                     | 修读门数 / 学分要求              | 模块定位与先修约束                         |
| :------------------------------------------------------ | :------------------------------------------------- | :----------------------- | :-------------------------------- |
| **Lower-Division**<br>（低年级基础层）                          | **Foundations of Data Science**                    | 1 门（4 units）             | 专业基石导论课（`DATA C8`）                |
|                                                         | **Calculus**                                       | 2 门（8 units）             | 单变量微积分 I & II                     |
|                                                         | **Linear Algebra**                                 | 1 门（4 units，或组合路径）       | 线性代数（进入 `DATA C100` 及高阶机器学习的核心前置） |
|                                                         | **Program Structures**                             | 1 门（3–4 units）           | 程序抽象与软件构造（`CS 61A` 或 `DATA C88C`） |
|                                                         | **Data Structures**                                | 1 门（4 units）             | 数据结构与算法基础（`CS 61B` 或 `CS 61BL`）   |
|                                                         | **Domain Emphasis — Lower-Division**               | 1 门（3–4 units）           | 所选应用领域的低年级导论/先修课                  |
| **Upper-Division**<br>（高年级核心层，高年级专业课总计须 $\ge 28$ units） | **Core Upper-Division Data Science**               | 1 门（4 units）             | 中枢桥梁必修课 **`DATA C100`**           |
|                                                         | **Probability**                                    | 1 门（4 units）             | 严格概率论（修读 MLDM 板块的**强制前置**）        |
|                                                         | **Computational and Inferential Depth (CID)**      | 至少 2 门（合计 $\ge 7$ units） | 计算系统与统计推断纵深选修池                    |
|                                                         | **Modeling, Learning, and Decision-Making (MLDM)** | 1 门（4 units）             | 机器学习、统计预测与决策建模核心课                 |
|                                                         | **Human Contexts and Ethics (HCE)**                | 1 门（3–4 units）           | 数据历史、技术社会学（STS）与算法伦理              |
|                                                         | **Domain Emphasis — Upper-Division**               | 2 门（合计 6–8 units）        | 所选应用领域的高年级专业深化课                   |

> **关键学籍与交叉规则（No Double-Counting Rule）**：
> - 在本专业内部，**任何一门课程不得重复计入两个不同的模块**（例如：`DATA C102` 既在 CID 选修池也在 MLDM 选修池中，但同一名学生只能将其计入其中一个模块；同理，某门经济学高阶课不能同时充抵 CID 与 Economics Domain Emphasis）。
> - **低年级概率衔接课 `DATA C88S` 的特殊定位说明**：`DATA C88S`（原 `STAT 88`）是一门 3 学分的低年级衔接课（Connector Course），主要用于满足 **Data Science Minor（辅修）** 的概率要求，或供数学基础尚浅的大一/大二学生在进入高年级 `DATA C140` / `STAT 134` 前打底；**主修专业（B.A. Major）的高年级 Probability 模块必须通过 `DATA C140`、`STAT 134`、`EECS 126` 等高年级 100+ 号段概率课完成**，且修过 `STAT 134`/`140` 后再修 `DATA C88S` 不计学分。

---

## 三、核心必修与代表性选修课号详单

### 3.1 Lower-Division Requirements（低年级基础模块）

| 官方子模块 | 课号（Course Number） | 英文原名 | 中文译名 | 核心教学内容与培养定位 |
| :--- | :--- | :--- | :--- | :--- |
| **Foundations** | **`DATA C8`**<br>*(跨列 CS C8 / INFO C8 / STAT C8)* | Foundations of Data Science | 数据科学基础 | 伯克利传奇入门课（配套开源教材 *Inferential Thinking*）。以 Python（`datascience` 库）为载体，零微积分假设下讲授表格操作、可视化、随机模拟、假设检验（Permutation Test）、Bootstrap 置信区间、中心极限定理直觉、线性回归与 k-NN 分类。 |
| **Calculus** | **`MATH 1A` + `MATH 1B`**<br>*(或 `MATH 16A`+`16B` 等官方认可微积分序列，注：欲选高阶数理统计/ML 强烈要求 `1A/1B`)* | Calculus I & II | 微积分 I & II | 单变量微分、积分、级数与常微分方程初步。是后续多元微积分、连续型概率分布与梯度优化的基础。 |
| **Linear Algebra** | **`MATH 54`** 或 **`MATH 56`**<br>*(替代路径：`EECS 16A`+`16B`；或 `STAT 89A` / `DATA C89` / `MATH 110`)* | Linear Algebra and Differential Equations / Linear Algebra (for DS) | 线性代数与微分方程 / 线性代数 | 矩阵运算、向量空间、正交投影与最小二乘、特征值分解、奇异值分解（SVD）。其中 `MATH 56` / `STAT 89A` 专门强化面向数据科学的矩阵分解与数值视角。 |
| **Program Structures** | **`COMPSCI 61A`**<br>或 **`DATA C88C`** | The Structure and Interpretation of Computer Programs / Computational Structures in Data Science | 计算机程序的构造和解释 / 数据科学中的计算结构 | `CS 61A` 涵盖 Python、Scheme 与 SQL，深入高阶函数、递归、面向对象、解释器原理；`DATA C88C`（原 `CS 88`）为紧接 `DATA C8` 设计的等位高阶编程抽象课，补齐函数式与 OOP 工程抽象能力。 |
| **Data Structures** | **`COMPSCI 61B`**<br>*(或实验强化版 `CS 61BL`)* | Data Structures | 数据结构 | 以 Java 为核心语言，系统训练渐近复杂度分析、链表、哈希表、平衡搜索树、堆、图算法（最短路、最小生成树）、排序及大型软件项目工程测试（如 Gitlet）。 |
| *衔接拓展（选修/辅修）* | *`DATA C88S`*<br>*(原 `STAT 88`)* | *Probability and Mathematical Statistics in Data Science* | *数据科学中的概率与数理统计基础* | *衔接 `DATA C8` 与高年级概率统计的桥梁课：严格引入条件概率、离散与连续随机变量、期望方差、尾部不等式、贝叶斯先验/后验及偏差-方差权衡。* |

---

### 3.2 Upper-Division Core & Probability（高年级核心与概率模块）

#### （1）Core Upper-Division Data Science（1 门必修）
* **`DATA C100`** *(跨列 `COMPSCI C100` / `STAT C100`)* — **Principles and Techniques of Data Science（数据科学原理与技术，4 units）**
  * **地位**：整个伯克利 DS 本科知识图谱的“枢纽脊椎课”（配套开源教材 *Learning Data Science*）。
  * **核心内容**：完整走通真实数据科学生命周期（Data Science Lifecycle）——Pandas/SQL 数据清洗与关系代数、正则表达式文本处理、探索性数据分析（EDA）与核密度/可视化设计准则、抽样偏差与调查设计、特征工程、损失函数构建与正则化（$L_1$/$L_2$）、梯度下降与交叉验证、广义线性模型（逻辑回归）、PCA 降维与聚类。

#### （2）Probability Requirement（5 选 1，4 units，MLDM 模块强制前置）

| 课号 | 英文原名 | 中文译名 | 风格梯度与适配人群 |
| :--- | :--- | :--- | :--- |
| **`DATA C140`** *(跨列 `STAT C140`)* | Probability for Data Science | 面向数据科学的概率论 | **DS 旗舰首选**（Ani Adhikari 主创）。结合微积分、矩阵与 Python SymPy/SciPy 计算，深度覆盖联合分布、条件期望、马尔可夫链（MCMC 基础）、泊松过程、多元高斯分布与条件正态回归。 |
| **`STAT 134`** | Concepts of Probability | 概率论概念 | 统计系经典纯手算概率课，习题技巧性强，覆盖组合概率、连续分布变换、极限定理。 |
| **`EECS 126`** | Probability and Random Processes | 概率与随机过程 | **硬核上限选择**。涵盖测度直觉、连续时间马尔可夫链、希尔伯特空间投影、卡尔曼滤波、信息论基础，是冲刺 `CS 189` 理论机器学习的黄金跳板。 |
| **`IND ENG 172`** | Probability and Risk Analysis for Engineers | 工程师概率与风险分析 | 工业工程与运筹系开设，偏向工程可靠性、随机风险建模与仿真。 |
| **`MATH 106`** | Mathematical Probability Theory | 数学概率论 | 数学系开设，强调严格的数学分析与证明视角下的概率论。 |

---

### 3.3 Computational and Inferential Depth — CID（计算与推断纵深模块）

* **官方修读规则**：从官方批准的 CID 课程池中修读 **至少 2 门课，且总学分 $\ge 7$ units**。
* **模块设计意图**：防止数据科学沦为“浅尝辄止的调包专业”，强制学生在**底层计算系统/算法优化**或**高阶数理统计推断/随机建模**上挖出至少两门硬核专业纵深。

| 纵深维度 | 代表性课号 | 英文原名 | 中文译名 | 核心教学内容 |
| :--- | :--- | :--- | :--- | :--- |
| **数据工程与数据库系统** | **`DATA 101`** | Data Engineering | 数据工程 | 大规模数据管道构建、关系型与非关系型（NoSQL/文档/图）数据模型、查询优化、分布式处理（Spark）、数据质量治理与ETL工程架构。 |
| | **`COMPSCI 186`** | Introduction to Database Systems | 数据库系统导论 | 底层数据库内核课：磁盘与缓冲池管理、B+ 树索引、关系运算物理实现、外部排序、基于代价的查询优化器（Selinger）、并发控制（2PL/MVCC）与崩溃恢复（ARIES）。 |
| **因果、决策与实验推断** | **`DATA C102`** *(跨列 `STAT C102`)* | Data, Inference, and Decisions | 数据、推断与决策 | *（可计入 CID 或 MLDM 二选一）* 现代统计决策的核心名课：多重假设检验与 FDR（错误发现率控制）、分层贝叶斯建模与近似推断、因果推断（潜在结果框架、工具变量、断点回归）、强化学习与多臂老虎机（Bandits）在线决策。 |
| **高阶统计理论与专项模型** | **`STAT 135`** | Concepts of Statistics | 统计学概念 | 参数点估计（矩估计、MLE、充分统计量、Cramér-Rao 下界）、假设检验理论（Neyman-Pearson 引理、似然比检验）、非参数检验与方差分析。 |
| | **`STAT 151A`** | Linear Modelling: Theory and Applications | 线性模型：理论与应用 | 矩阵视角下的多元线性回归严格理论、高斯-马尔可夫定理、诊断与杠杆值、广义线性模型（GLM）、套索（Lasso）与岭回归模型选择。 |
| | **`STAT 153`** | Introduction to Time Series | 时间序列导论 | 时域与频域分析、平稳性、趋势与季节分解、ARIMA 模型、谱密度估计、状态空间与卡尔曼滤波预测（结合 R/Python）。 |
| | **`STAT 156`** | Causal Inference | 因果推断 | 随机对照试验（RCT）理论、观测数据倾向得分匹配、面板数据双重差分（DiD）、合成控制法与敏感性分析。 |
| | *`STAT 150` / `152` / `158`* | *Stochastic Processes / Sampling Surveys / Experimental Design* | *随机过程 / 抽样调查 / 实验设计* | *马尔可夫链、鞅与布朗运动（150）；复杂分层与整群抽样估计（152）；因子试验与响应曲面设计（158）。* |
| **算法、AI、优化与安全** | **`COMPSCI 170`** | Efficient Algorithms and Intractable Problems | 高效算法与难解问题 | 分治、图论、动态规划、线性规划与对偶、网络流、NP 完全性、近似算法与随机算法。 |
| | **`COMPSCI 188`** | Introduction to Artificial Intelligence | 人工智能导论 | 状态空间搜索、CSP、博弈树、马尔可夫决策过程（MDP）、强化学习、贝叶斯网络与隐马尔可夫模型（HMM）。 |
| | **`EECS 127`** | Optimization Models in Engineering | 工程中的最优化模型 | 向量与矩阵范数、凸集与凸函数、最小二乘与正则化、线性规划（LP）、二次规划（QP）、半定规划与对偶理论。 |
| | **`COMPSCI 161`** / **`INFO 159`** | Computer Security / Natural Language Processing | 计算机安全 / 自然语言处理 | 系统与密码学安全基础（CS 161）；计算语言学、词表示、序列建模与预训练语言模型（INFO 159）。 |

---

### 3.4 Modeling, Learning, and Decision-Making — MLDM（建模、学习与决策模块）

* **官方修读规则**：修读 **1 门课（4 units）**；修读前通常须完成高年级 Probability 模块及线性代数、微积分前置。

| 课号 | 英文原名 | 中文译名 | 核心教学内容与侧重差异 |
| :--- | :--- | :--- | :--- |
| **`COMPSCI 189`** | Introduction to Machine Learning | 机器学习导论 | **EECS 硬核数学推导版 ML**。覆盖贝叶斯决策与高斯判别分析（LDA/QDA）、SVM 与核方法、矩阵微积分与反向传播、决策树与随机森林/Boosting、PCA/CCA、谱聚类与学习理论。 |
| **`DATA C182`** *(跨列 `COMPSCI C182`)* | Designing, Visualizing and Understanding Deep Neural Networks | 深度神经网络的设计、可视化与理解 | 深度学习专项核心课：CNN、RNN/LSTM、Transformer 与自注意力机制、生成模型（VAE/GAN/Diffusion）、模型可解释性与训练动力学。 |
| **`DATA C102`** *(跨列 `STAT C102`)* | Data, Inference, and Decisions | 数据、推断与决策 | **DS 本系原生旗舰课**（若未用于充抵 CID）。将频繁学派/贝叶斯不确定性量化、因果推断与闭环算法决策（Bandits/RL）融为一体，极贴合互联网大厂实验科学与策略算法岗位。 |
| **`STAT 154`** | Modern Statistical Prediction and Machine Learning | 现代统计预测与机器学习 | **统计学习（Statistical Learning）视角**。深入再生核希尔伯特空间（RKHS）、经验风险最小化、高维正则化、广义可加模型（GAM）、树集成与交叉验证统计性质。 |
| **`IND ENG 142`** *(或 `142A`)* | Introduction to Machine Learning and Data Analytics | 机器学习与数据分析导论 | **工业工程与运筹商业分析视角**。面向真实运营、供应链、金融与医疗决策场景的回归、分类、聚类及时间序列预测落地。 |

---

### 3.5 Human Contexts and Ethics — HCE（人类情境与伦理模块）

* **官方修读规则**：修读 **1 门课（3–4 units）**。
* **核心代表课程**：
  * **`DATA C104`** *(跨列 `HISTORY C184D` / `STS C104`)* — **Human Contexts and Ethics of Data（数据的人类情境与伦理，4 units）**：CDSS 原生设计的旗舰必修首选。由科技史与 STS（科学、技术与社会）学者主讲，系统剖析人口普查与统计分类权力史、知情同意与隐私法律演进、预测性警务与信贷评分中的结构性偏见、平台劳动与数据治理问责制。
  * **其他获批替代课程举例**：`INFO 188` (*Behind the Data: Humans and Values*)、`COMPSCI 195` (*Social Implications of Computer Technology*)、`AMERSTD C134` / `AFRICAM C134` (*Information Technology and Society*)、`BIO ENG 100` (*Ethics in Science and Engineering*)、`ISFS C100` 等。

---

### 3.6 Domain Emphasis — DE（领域聚焦机制与 22 个官方方向全景）

* **机制精髓**：伯克利拒绝让数据科学变成“悬空的纯工具学科”，要求每位本科生必须从官方策划的 **20+ 个跨学科领域集群**中选定 1 个 **Domain Emphasis**，完成 **1 门低年级领域导论课（Lower-Division）+ 2 门高年级领域纵深课（Upper-Division）**。
* **官方完整领域聚焦（Domain Emphases）分类总览（共 22 个现行常规方向）**：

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

## 四、培养方案结构特征深度点评

1. **“原生融合课（Native DS Courses）”取代“计算机+统计拼盘”**：
   许多高校的数据科学专业只是把 CS 系和统计系现成的课拼凑在一张清单上，导致语言割裂（统计用 R 讲公式、CS 用 C++ 讲系统，中间缺乏胶水）。伯克利 CDSS 最大的创举是**重金自主研发了一整套 `DATA` 字头原生核心课链**：`DATA C8`（导论）$\rightarrow$ `DATA C100`（生命周期与工程特征建模）$\rightarrow$ `DATA C140`（面向 DS 的计算概率论）$\rightarrow$ `DATA C101`（数据工程）+ `DATA C102`（推断、因果与在线决策）+ `DATA C104`（数据伦理）。这套原生主干课在全球范围内定义了现代数据科学教科书的标准范式。
2. **统计学颗粒度极细且高度现代化（Inference + Causality + Decisions）**：
   在伯克利体系中，统计学绝非停留在传统的 t 检验和教科书式方差分析。从大一 `DATA C8` 引入随机置换检验与 Bootstrap，到高年级 `DATA C102` 将 **FDR 多重检验控制、分层贝叶斯、因果推断与多臂老虎机/强化学习** 合炉冶炼，清晰传递了一个前沿学术判断：**现代统计学的终极出口是在不确定性下做闭环最优决策**。
3. **最优化（Optimization）的隐式与显式分布**：
   与斯坦福和 MIT 将“最优化”单列为必修一级支柱不同，伯克利并未将独立的最优化课设为全员强制必修，而是把**无约束经验风险最小化与梯度下降**内化进 `DATA C100` 和 MLDM 课程中；对于追求数理上限的学生，则通过 CID 选修池中的 **`EECS 127`（工程最优化模型）** 与 Applied Math Domain Emphasis 提供凸优化纵深。
4. **系统与数据库比重（极度重视 Data Engineering）**：
   下限由 `CS 61A` + `CS 61B` 锁死（全员具备扎实的软件抽象与 Java 数据结构功底，远超传统统计学专业）；高年级专门增设原生 **`DATA 101`（数据工程）** 并与 **`CS 186`（数据库系统）** 并列放入 CID，直接回应了工业界“80% 瓶颈在数据管道、查询性能与脏数据治理”的痛点。
5. **交叉应用与伦理设计的制度化样本**：
   **3 门课阶梯式 Domain Emphasis（1 低 + 2 高）** 既避免了双学位的高昂学分负担，又防止了通识选修课的碎片化，使自学指南设计“核心技术栈 + X 领域知识包”时拥有极佳的模块化参考原型。

---

## 五、官方参考资料与溯源线索

1. **UC Berkeley Academic Guide — Data Science B.A. Major Requirements**:  
   https://guide.berkeley.edu/undergraduate/degree-programs/data-science/#majorrequirementstext
2. **UC Berkeley CDSS — Data Science Major Overview & Upper-Division Requirements**:  
   https://cdss.berkeley.edu/academics/data-science-undergraduate-studies/data-science-major
3. **UC Berkeley CDSS — Official Domain Emphases Directory**:  
   https://cdss.berkeley.edu/academics/data-science-undergraduate-studies/data-science-major/domain-emphases
4. **Berkeley Academic Guide — Data Science (`DATA`) Course Catalog**:  
   https://guide.berkeley.edu/courses/data/
5. **Flagship Open Textbooks & Course Portals**:  
   - `DATA C8`: https://www.data8.org/ (*Computational and Inferential Thinking*)  
   - `DATA C100`: https://ds100.org/ (*Learning Data Science*)  
   - `DATA C140`: https://prob140.org/ (*Probability for Data Science*)  
   - `DATA C102`: https://ds102.org/ (*Data, Inference, and Decisions*)
