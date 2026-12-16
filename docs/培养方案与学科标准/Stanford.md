# Stanford University — Data Science（B.S. & B.A. 双轨）

> **学校与学位**：Stanford University（斯坦福大学）· B.S. in Data Science ／ B.A. in Data Science（含 *Social Systems* 与 *Artistic and Cultural Analysis* 方向）  
> **样本池与口径**：`Pool A（独立数据科学主修）` ｜ **核对基准**：2025–2026 学年（2026-12 复核）  
> **所属架构**：Program in Data Science（隶属 School of Humanities and Sciences 文理学院，由 Statistics、Mathematics、Computer Science 与 Management Science & Engineering [MS&E] 四系联合共建）  
> **官方直达**：[Data Science Major 官网](https://datasciencemajor.stanford.edu/) ｜ [B.S. 方案总览](https://datasciencemajor.stanford.edu/academics/data-science-bs)（[2025–2026 学位要求](https://datasciencemajor.stanford.edu/academics/undergraduate-data-science-bs-program/degree-requirements-2025-2026-data-science-bs)）｜ [B.A. Social Systems](https://datasciencemajor.stanford.edu/academics/data-science-social-systems-ba) ｜ [B.A. Artistic & Cultural Analysis](https://datasciencemajor.stanford.edu/academics/data-science-artistic-and-cultural-analysis-ba) ｜ [ExploreCourses `DATASCI` 目录](https://explorecourses.stanford.edu/search?q=DATASCI)

---

## 学科沿革与学术定位

2022 年秋季，斯坦福大学正式推出本科数据科学主修体系（Program in Data Science），对自 1970 年代延续半个世纪的跨学科专业 **MCS（Mathematical and Computational Science，数学与计算科学）** 进行了系统重构。原 MCS 专业由 Bradley Efron、Gene Golub、Donald Knuth 等学者奠基，长期以统计学、数值计算与计算机科学的交叉训练著称；升级后的项目保留了这一学术脉络，同时回应了现代数据科学在算法优化与社会系统应用两个方向的分化。

与 [UC Berkeley](./UC-Berkeley.md) 将所有本科生纳入同一 B.A. 学位框架的做法不同，斯坦福在设立之初便明确采用**双学位平行轨道**，依据方法论纵深与研究场域区分两套培养方案：

* **B.S. in Data Science（理科学士）**：承袭原 MCS 的数理与计算传统，由统计系（Statistics）、数学系（Mathematics）、工程学院计算机科学系（CS）与管理科学与工程系（MS&E）四系共同支撑。其最鲜明的架构特征，是将**最优化（Optimization）**单列为与数学、计算、统计推断并列的必修模块，并在初等线代之后强制要求二阶矩阵理论（`MATH 104` 或 `MATH 113`）。
* **B.A. in Data Science and Social Systems（文科学士主轨，另新设 *Artistic and Cultural Analysis* 方向）**：由数据科学核心团队联合经济学、政治学、社会学、心理学与传播学等社会科学系共建，以 **“Triple Fluency（三重流利度）”** 为培养目标——兼顾量化技术方法、行为与社会科学核心理论，以及面向司法公正、气候环境、民主与媒体、医疗不平等这类具体社会系统议题的实证政策分析能力。斯坦福官网现已进一步在 B.A. 体系下增设面向艺术与文化分析的 [B.A. in Data Science & Artistic and Cultural Analysis](https://datasciencemajor.stanford.edu/academics/data-science-artistic-and-cultural-analysis-ba) 方向（下文课表以代表性的 *Social Systems* 轨为主展开）。

---

## 培养架构与修读脉络

斯坦福实行学季制（Quarter System，每门课通常为 3–5 units）。两套学位在低年级共享数据科学导论、多元微积分与线代、C++ 编程抽象及基础概率统计底座，随后在高年级分流进入各自的专业化子计划（Subplans）或社会主题路径（Pathways），最终汇合于数据伦理、专业写作（WIM）与毕业顶点项目（Capstone）。下图概括了双轨架构的模块递进（点击节点可跳转至站内对应课程或对照说明）：

```mermaid
%%{init: {'flowchart': {'curve': 'basis', 'nodeSpacing': 24, 'rankSpacing': 38, 'padding': 10}}}%%
flowchart LR
    S1("共享门户与基础<br/>DATASCI 112 · MATH 51 · CS 106B"):::base
    S2("概率与统计推断<br/>STATS 117 · 118/200 · 191"):::core

    subgraph BS["B.S. in Data Science"]
        S3("矩阵论与最优化支柱<br/>MATH 104 · MS&E 111DS / EE 364A"):::depth
        S4("四大专业 Subplan<br/>数理计算 · 生医 · 量化 · 神经"):::domain
    end

    subgraph BA["B.A. in Data Science & Social Systems"]
        S5("社科导论与核心理论<br/>DATASCI 154 · Econ/PoliSci/Soc"):::core
        S6("因果推断与主题 Pathway<br/>跨两系实证 · 10+ 社会主题"):::depth
    end

    S7("伦理、写作与 Capstone<br/>DATASCI 120 · 190 / 192A-B"):::domain

    S1 --> S2
    S1 --> S3 --> S4 --> S7
    S2 --> S4
    S1 --> S5 --> S6 --> S7
    S2 --> S6

    classDef base fill:#1e293b,stroke:#64748b,color:#f8fafc,stroke-width:1.2px
    classDef core fill:#0f766e,stroke:#2dd4bf,color:#f0fdfa,stroke-width:1.5px
    classDef depth fill:#312e81,stroke:#818cf8,color:#eef2ff,stroke-width:1.2px
    classDef domain fill:#78350f,stroke:#fbbf24,color:#fefce8,stroke-width:1.2px

    style BS fill:transparent,stroke:#6366f1,stroke-dasharray:4 3,stroke-width:1px
    style BA fill:transparent,stroke:#0f766e,stroke-dasharray:4 3,stroke-width:1px

    click S1 "../../数学基础/MIT1806/" "查看线代基础参考：MIT 18.06"
    click S2 "../../回归与统计建模/STATS191/" "查看 Stanford STATS 191"
    click S3 "../../最优化与运筹/EE364A/" "查看 Stanford EE 364A"
    click S4 "../../机器学习/CS229/" "查看 Stanford CS 229"
    click S5 "../../领域数据科学/MIT14310x/" "查看计算社科参考：MIT 14.310x"
    click S6 "../../因果推断与实验设计/Causal-Inference/" "查看因果推断专题"
    click S7 "#dual-track-detail" "切换查看 B.S. 与 B.A. 模块详情"
```

### B.S. 与 B.A. 官方模块详情 {#dual-track-detail}

切换下方选项卡，对照 Stanford Bulletin 对 B.S. 与 B.A. 各自设定的原始模块划分及横向异同：

=== "B.S. in Data Science（78–87 学季学分）"

    **B.S. in Data Science** 由六大核心板块（含伦理、WIM 与 Capstone）及 1 个必选专业子计划（Mandatory Subplan）构成：

    | 官方原始板块名称（Original Core Category） | 课程门数 / 学季学分（Units） | 核心课程配置要求 |
    | :--- | :--- | :--- |
    | **1. Data (Gateway)** | 1 门（5 units） | 门户导论必修 **`DATASCI 112`** (*Principles of Data Science*) |
    | **2. Mathematical Foundations** | 2–4 门（10–18 units） | 微积分基础 + 多元微积分与线代整合课 **`MATH 51`**（或 `61CM`/`61DM`）+ 矩阵理论 **`MATH 104`**（应用矩阵论）或 **`MATH 113`**（抽象线代） |
    | **3. Core Computation** | 2–3 门（8–15 units） | 编程方法论 `CS 106A`（具备基础或直接通过 `DATASCI 112` 可豁免）+ 编程抽象与数据结构 **`CS 106B`** |
    | **4. Probability & Statistical Inference** | 3 门（11–13 units） | 概率论 **`STATS 117`**（或呈请 [CS 109](../概率论/CS109.md) / `MS&E 120` / `EE 178`）+ 理论统计推断 **`STATS 118`** / **`STATS 200`** + 应用回归建模 [STATS 191](../回归与统计建模/STATS191.md)（或高阶版 **`STATS 203`**） |
    | **5. Optimization（最优化核心支柱）** | 1 门（3–4 units） | 运筹与数据最优化：[MS&E 111 / 211](../统计决策与运筹/MSE111-15053.md)、数据科学专版 **`MS&E 111DS` / `211DS`**、加速版 `MS&E 111X/211X` 或凸优化 [EE 364A](../最优化与运筹/EE364A.md) |
    | **6. Ethics, WIM & Senior Capstone** | 3 门（约 9–12 units） | 数据与科技伦理课（1 门）+ 专业写作 WIM（如 **`DATASCI 120`** *Data Narratives*）+ 毕业顶点项目 Capstone（`DATASCI 190` / `DATASCI 192A+192B` / 导师指导独立科研） |
    | **7. Subplan（必选专业子计划，4 选 1）** | 约 4–6 门（15–25 units） | 每位 B.S. 学生必须正式申报以下 4 个官方 Subplan 之一：<br>① **Mathematics and Computation**（数学与计算）<br>② **Biology and Medicine**（生物与医学）<br>③ **Quantitative Finance**（量化金融）<br>④ **Computational Neuroscience**（计算神经科学） |

=== "B.A. in Data Science & Social Systems（82–90 学季学分）"

    **B.A. in Data Science and Social Systems** 保留了多元微积分、线性代数与 C++ 数据结构的技术门槛，同时用行为与社会科学核心课、因果计量推断及跨院系主题路径替代了纯矩阵理论证明与理工子计划：

    | 官方原始板块名称（Original Core Category） | 课程门数 / 要求 | 核心课程配置要求 |
    | :--- | :--- | :--- |
    | **1. Gateway Courses（双导论门户）** | 2 门（8–10 units） | **`DATASCI 112`** (*Principles of Data Science*) + **`DATASCI 154`** (*Solving Social Problems with Data*) |
    | **2. Quantitative & Technical Core**<br>*(Math, Computation, Stats, Inference/Causal, Optimization/Modeling)* | 约 7–8 门 | 数学：微积分 + `MATH 51` + 应用矩阵与建模（如 `MATH 104` 或指定定量课）；<br>计算：`CS 106A` + **`CS 106B`**；<br>概率、统计与因果推断：概率基础（`STATS 117` / [CS 109](../概率论/CS109.md) / `MS&E 120`）、应用统计与因果/计量推断（[STATS 191](../回归与统计建模/STATS191.md)、`ECON 102B/102C`、`POLISCI 150B/C` 等社会科学因果与机器学习序列） |
    | **3. Behavioral & Social Science Core** | 3–4 门 | 横跨经济学（`ECON 1`）、政治学（`POLISCI`）、心理学（`PSYCH 1`）、社会学（`SOC 1`）等社会科学核心基础课 |
    | **4. Ethics Requirement** | 1 门 | 算法伦理、数字民主、隐私法或科技公共政策专课（如 `CS 181`/`182`、`COMM 120W`、`ETHICSOC` 系列） |
    | **5. Thematic Pathway（社会系统主题路径）** | 4–7 门（跨至少 2 个社科院系） | 按官方 **Foundation（社科基础）+ Intersection（数据与社科交叉方法）+ Context（制度与政策纵深）** 三层结构选修，从 **10+ 个预定义主题路径**中择一，或提交 **Individualized Pathway（个性化路径提案）** |
    | **6. WIM & Practicum Capstone** | 2–3 门 | 专业写作 WIM + 跨学季真实机构实战项目 **`DATASCI 192A & 192B`** (*Data Science Practicum*，对接政府部门、非营利组织或公共政策实验室) |

=== "双轨核心异同对比"

    | 对比维度 | **B.S. in Data Science** | **B.A. in Data Science & Social Systems** |
    | :--- | :--- | :--- |
    | **历史渊源与出口定位** | 承袭原 MCS（数学与计算科学），面向算法与机器学习工程、统计建模、量化研究、生物统计与运筹优化方向 | 面向计算社会科学、公共政策实证分析、产品实验策略与科技治理研究方向 |
    | **共享技术底座** | 共同要求 `DATASCI 112`、`MATH 51`、`CS 106A/106B`、概率统计推断、数据伦理与 Capstone | 完整保留相同的编程与数理基础门槛（同样必须修完 `CS 106B` 与 `MATH 51`，并非低代码或纯文科项目） |
    | **数理与方法论侧重** | 强制要求 `MATH 104/113` 矩阵理论、独立 **Optimization 板块（`MS&E 111DS` / [EE 364A](../最优化与运筹/EE364A.md)）**与理论统计推断 `STATS 118/200`；*Math & Computation* 子计划进一步衔接 `CS 161`、[CS 229](../机器学习/CS229.md)、实分析与随机过程 | 弱化抽象纯数证明，强化**观测数据因果推断、计量经济学、调查实验、文本与社会网络分析** |
    | **高阶专业化组织形态** | **Subplans（4 个专业子方向）**：数学与计算、生物与医学、量化金融、计算神经科学 | **Pathways（10+ 社会挑战主题路径）**：司法与法律、媒体与民主、教育、健康、气候与环境、经济机会与不平等、科技与社会、城市发展等（须跨 $\ge 2$ 个社科院系） |
    | **专属标志性课程** | `MS&E 111DS/211DS`、`MATH 104`、`STATS 200`、[EE 364A](../最优化与运筹/EE364A.md) | **`DATASCI 154`** (*Solving Social Problems with Data*)、社科交叉实证课群、`DATASCI 192A/B` 政策与公益实战 |

---

## 核心课表与站内映射

### 1. 数据科学本系核心课群（`DATASCI` 字头）

| 课号 | 英文原名 | 中文译名 | 学分 | 核心教学内容 |
| :--- | :--- | :--- | :--- | :--- |
| **`DATASCI 112`** | Principles of Data Science | 数据科学原理 | 5 | 全校数据科学门户核心课，以 Python（Pandas、Scikit-Learn）为主线，覆盖表格数据分析与常见统计陷阱、网页抓取与 REST API 数据采集、监督与无监督学习（训练/测试误差、超参数调优、集成方法）、文本/图像/地理空间异构数据处理及综合项目（站内开源自学可对标 [UCB Data 100](../数据科学导论/Data100.md)）。 |
| **`DATASCI 154`** | Solving Social Problems with Data | 用数据解决社会问题 | 3–5 | B.A. 专属导论课。结合贫困测度、算法量刑评估、选区划分、传染病干预与虚假信息传播等案例，训练将模糊的社会政策问题转化为可检验的数据分析、实验评估与决策支持问题（站内可参考 [MIT 14.310x](../领域数据科学/MIT14310x.md)）。 |
| **`DATASCI 120`** | Data Narratives | 数据叙事（WIM） | 3 | 专业写作（WIM）核心课，训练将统计推断结果、不确定性边界与可视化图表转化为面向技术同行、决策者与公众的严谨分析报告。 |
| **`DATASCI 190`** | The Data Science Experience | 数据科学综合体验 | 1–3 | B.S. Capstone 选项之一，通过学术研讨、技术工作坊、同行咨询完成个人作品集与年度答辩。 |
| **`DATASCI 192A & 192B`** | Data Science Practicum I & II | 数据科学实战专题 I & II | 6–8 | 跨两个学季的团队顶点项目（B.A. 主力 Capstone，B.S. 亦可选），直接承接政府部门、NGO、医院或科研实验室的原始数据与实际问题，交付可复现代码库与决策建议。 |

### 2. 四大院系支撑核心课群（Math / CS / Stats / MS&E & EE）

| 支撑支柱 | 课号 | 英文原名 | 中文译名 | 核心教学内容与站内映射 |
| :--- | :--- | :--- | :--- | :--- |
| **Mathematics**<br>（数学系） | **`MATH 51`**<br>*(或荣誉课 `61CM`/`61DM`)* | Linear Algebra, Multivariable Calculus, and Modern Applications | 线性代数、多元微积分与现代应用 | 将线性代数与多元微积分整合在同一门课内讲授，较早贯通偏导数、梯度、雅可比矩阵、海森矩阵（Hessian）、特征值分解与 PCA/梯度下降直觉（站内分科基础见 [MIT 18.01 / 18.02](../数学基础/MIT-Calculus.md) 与 [MIT 18.06](../数学基础/MIT1806.md)）。 |
| | **`MATH 104`**<br>*(或抽象线代 `MATH 113`)* | Applied Matrix Theory | 应用矩阵理论 | 面向高维数据与数值计算的二阶线性代数：QR 分解、SVD 奇异值分解与低秩近似、谱定理、PageRank 马尔可夫矩阵、最小二乘与条件数分析（站内高度对标 [MIT 18.065](../数学进阶/MIT18065.md)）。 |
| **Computer Science**<br>（计算机系） | **`CS 106A`** + **`CS 106B`** | Programming Methodology / Programming Abstractions | 编程方法论（Python）/ 编程抽象（C++） | `106A` 训练 Python 编程与软件规范；`106B` 用 C++ 讲授递归回溯、指针与内存管理、抽象数据类型（ADT）、哈希表、树、图搜索与算法复杂度（站内可对照 [UCB CS 61A](../编程入门/CS61A.md) 与 [CS 61B](../数据结构与算法/CS61B.md)）。 |
| | *`CS 103` / `CS 161`* | *Mathematical Foundations of Computing / Design and Analysis of Algorithms* | *计算的数学基础 / 算法设计与分析* | *`Math & Computation` 子计划核心课：离散数学、自动机与可计算性（`103`，可参考 [UCB CS 70](../数据结构与算法/CS70.md)）；分治、动态规划、图算法、随机算法与摊还分析（`161`，可参考 [UCB CS 170](../数据结构与算法/CS170-BigDataAlgo.md)）。* |
| | *[CS 229](../机器学习/CS229.md) / `CS 221` / `CS 145`* | *Machine Learning / Artificial Intelligence / Data Management and Data Systems* | *机器学习 / 人工智能 / 数据管理与数据系统* | *高阶技术选修池代表课：涵盖 [CS 229](../机器学习/CS229.md) 机器学习理论、`CS 221` 人工智能，以及 `CS 145` 关系数据库、云数据仓库与分布式数据系统（站内数据库对照 [UCB CS 186](../数据库系统/CS186.md)）。* |
| **Statistics**<br>（统计系） | **`STATS 117`**<br>*(或 [CS 109](../概率论/CS109.md) / `MS&E 120`)* | Introduction to Probability Theory | 概率论导论 | 面向数据科学与统计主修的概率核心课：概率空间、多元联合分布、矩母函数、大数定律、中心极限定理与随机模拟基础（计算机视角概率见站内 [Stanford CS 109](../概率论/CS109.md)）。 |
| | **`STATS 118`** / **`STATS 200`** | Probability Theory for Statistical Inference / Introduction to Theoretical Statistics | 面向统计推断的概率论 / 理论统计学导论 | 涵盖极大似然估计（MLE）渐近性质、充分性与指数族分布、假设检验功效分析、贝叶斯估计与 Bootstrap 理论基础（站内可对照 [MIT 18.650](../数理统计/MIT18650.md) 与 [UCB Stat 135](../数理统计/Stat135.md)）。 |
| | **[STATS 191](../回归与统计建模/STATS191.md)**<br>*(或高阶版 **`STATS 203`**)* | Introduction to Applied Statistics / Introduction to Regression Models and Analysis of Variance | 应用统计学导论 / 回归模型与方差分析导论 | 以 R/Python 展开多元线性回归、方差分析（ANOVA）、残差诊断、多重共线性、广义线性模型（Logistic/Poisson 回归）、Lasso/弹性网变量选择与加权最小二乘（统计学习延伸见 [Stanford STATS 202 / ISLP](../机器学习/ISLP.md)）。 |
| **Optimization**<br>（MS&E / EE） | **[MS&E 111DS / 211DS](../统计决策与运筹/MSE111-15053.md)**<br>*(或 `MS&E 111/211`)* | Introduction to Optimization (Data Science) | 最优化导论（数据科学专版） | B.S. 独立必修支柱：线性规划（LP）、单纯形法与对偶理论、网络流优化、整数规划、无约束与约束非线性优化（梯度法、牛顿法、KKT 条件），结合机器学习训练与资源分配决策案例。 |
| | **[EE 364A](../最优化与运筹/EE364A.md)** | Convex Optimization I | 凸优化 I | 由 Stephen Boyd 主创（配套开源教材 *Convex Optimization*），向数学基础扎实的本科生开放充抵最优化核心：凸集、凸函数、LP/QP/SOCP/SDP 标准型、拉格朗日对偶与内点法求解器（CVXPY）。 |

---

## 对自学者的参考与取舍

### 值得借鉴的设计

* **将最优化确立为独立核心模块**：相比仅把梯度下降穿插在机器学习课里的做法，斯坦福 B.S. 把运筹与最优化（[MS&E 111](../统计决策与运筹/MSE111-15053.md) 至 [EE 364A](../最优化与运筹/EE364A.md)）提升为与数学、计算、统计并列的必修支柱。这一设计切中了两个现实环节：模型训练本质上依赖损失函数求解，而推荐分配、定价、供应链与流量调度等业务落地依赖运筹优化。
* **两轮线性代数明确分层（`MATH 51` → `MATH 104`）**：单靠一门初等线性代数往往难以支撑高维降维、病态矩阵条件数与谱方法。斯坦福在 `MATH 51` 之后强制补上一门应用矩阵理论课 `MATH 104`，把数值线代和矩阵分解明确前置。自学者在学完 [MIT 18.06](../数学基础/MIT1806.md) 后顺接 [MIT 18.065](../数学进阶/MIT18065.md)，可以直接复现这一结构。
* **统计理论与回归应用并重，且文理分轨清晰**：依托 Efron（Bootstrap）、Tibshirani（Lasso）、Hastie（*ESL/ISLP*）与 Emmanuel Candès 等学者的教学传统，统计必修由 `STATS 117` → `STATS 118/200` + [STATS 191](../回归与统计建模/STATS191.md) 构成；同时 B.A. 方案清楚划定了面向公共政策与社会科学的数据科学底线——同样必须跨过 `MATH 51` 与 `CS 106B` 门槛，再把高年级学分集中投向因果识别、计量实证与跨院系主题研究。

### 局限性与自学可裁剪之处

* **全员必修层对数据工程与数据库覆盖较浅**：与 [UC Berkeley](./UC-Berkeley.md) 在核心与纵深中强化 `Data 101` / `CS 186` 相比，斯坦福 B.S. 全员必修的计算机课只到 `CS 106B`，数据库（`CS 145`）、算法（`CS 161`）与机器学习（[CS 229](../机器学习/CS229.md)）均放在 *Mathematics and Computation* 子计划或高阶选修池里，以便为生物医学（可对照 [计算生物学](../领域数据科学/CompBio.md)）和量化金融（可对照 [MIT 18.S096](../领域数据科学/MIT18S096.md)）方向留出学分空间。若自学者侧重数据工程或系统落地，建议额外补修 [UCB Data 101](../数据工程与集成/Data101.md) 或 [UCB CS 186](../数据库系统/CS186.md)。
* **跨校替换非公开原生课**：斯坦福的 [CS 109](../概率论/CS109.md)、[STATS 191](../回归与统计建模/STATS191.md)、[EE 364A](../最优化与运筹/EE364A.md) 与 [CS 229](../机器学习/CS229.md) 公开资料非常完善，但 `DATASCI 112`、`DATASCI 154`、`DATASCI 120` 与 `DATASCI 192A/B` 的作业和项目辅导高度依赖校内环境。自学者可保留斯坦福的四支柱框架，用 [UCB Data 100](../数据科学导论/Data100.md) 替代 `DATASCI 112`，用 [MIT 14.310x](../领域数据科学/MIT14310x.md) 与 [因果推断](../因果推断与实验设计/Causal-Inference.md) 替代 B.A. 的社科因果模块，最后以独立端到端开源项目替代校内 Practicum。
