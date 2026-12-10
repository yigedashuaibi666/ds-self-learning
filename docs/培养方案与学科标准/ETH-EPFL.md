# 欧洲大陆联邦理工培养方案（ETH Zürich · EPFL）

> **覆盖院校与学位**：ETH Zürich `MSc ETH in Data Science`（120 ECTS）｜ EPFL `MSc in Data Science`（120 ECTS）  
> **官方直达**：
>
> - **ETH Zürich**：[MSc in Data Science 主页](https://inf.ethz.ch/studies/master/master-ds.html) ｜ [课程目录 VVZ](https://www.vvz.ethz.ch/) ｜ [跨学科选修目录](https://inf.ethz.ch/studies/master/master-ds/interdisciplinary-electives.html) ｜ [Data Science Lab](https://dslab.ethz.ch/) ｜ [本地网页快照](./official_catalogs_html/ETH_Zurich_MSc_Data_Science_Overview.html)
> - **EPFL**：[MSc in Data Science 主页](https://www.epfl.ch/education/master/programs/en/data-science/) ｜ [官方 Study Plan](https://edu.epfl.ch/studyplan/en/master/data-science) ｜ [课程手册 Coursebook](https://edu.epfl.ch/coursebook/en/) ｜ [本地网页快照](./official_catalogs_html/EPFL_MSc_Data_Science_StudyPlan.html)

---

## 一、 区域脉络、本硕分工与双校横向对比

与北美（如 [UC Berkeley](./UC-Berkeley.md)、[CMU](./CMU.md)、[UMich](./UMich-UW-Waterloo.md)）和英联邦高校广泛开设本科数据科学专业不同，欧洲大陆最具代表性的两所联邦理工学院——**苏黎世联邦理工学院（ETH Zürich）**与**洛桑联邦理工学院（EPFL）**至今均不在本科阶段设立独立的数据科学学士学位，而是将其置于博洛尼亚体系（Bologna Process）的两年制硕士阶段（120 ECTS）。

这一安排体现了典型的**自底向上的基础先修范式**：两校默认学生在本科三年（180 ECTS）已经完成完整的数学分析、线性代数、数值方法、概率统计、数据结构算法与计算机系统训练（ETH 通过 76 ECTS 入学先修表进行硬性量化审查；EPFL 则依托 IC 学院的计算机 `IN` 与通信系统 `SC` 双本科通道及严格的大一基础淘汰学年 *Propédeutique* 输送生源）。此外，相比北美多数项目以“CS + 统计”为二元格局，ETH 与 EPFL 均引入了电子工程与通信系统系科，在课表中高度重视**连续最优化**、**香农信息论与信号处理**以及**底层数据管理系统**。

| 高校与代表学位 | 主导院系 | 核心培养特色 | 对自学者最有价值的环节 |
| :--- | :--- | :--- | :--- |
| **ETH Zürich**<br>`MSc ETH in Data Science`（120 ECTS） | D-INFK（计算机，主导）+ D-MATH（数学）+ D-ITET（电子信息）三系联办 | 设 76 ECTS 量化入学门槛；核心课均分“数据分析”与“数据管理/算法/优化”两大支柱（各 ≥16 ECTS）；跨学科选修须锁定同一领域 ≥2 门课 + 10 ECTS 团队实战 Lab | 76 ECTS 本科自检清单、10 ECTS 连续优化（`261-5110-00L`）、高维概率/信息论与现代硬件数据库内核课 |
| **EPFL**<br>`MSc in Data Science`（120 ECTS） | IC 学院（计算机 `CS-` + 通信系统 `COM-`）联合 SB 数学系、STI 电子工程系 | 8 ECTS 重课为主干，兼具通信信息论底色与 `CS-401` 真实脏数据因果分析；制度化强制 **8 周或 6 个月工业界实习** + 12 ECTS 实验室科研项目 | `COM-406`（信息论与高维几何）、`CS-401`（脏数据与观测性因果）、`CS-439` / `EE-556`（机器学习连续优化） |

下图概括了瑞士两校从本科先修基础进入 120 ECTS 硕士核心支柱、实践项目与毕业研究的递进结构（点击节点可跳转至站内对应的开源代表课程）：

```mermaid
%%{init: {'flowchart': {'curve': 'basis', 'nodeSpacing': 28, 'rankSpacing': 42, 'padding': 12}}}%%
flowchart LR
    subgraph Pre["本科底座 (ETH 76 ECTS 基准)"]
        M1("数学与统计 30 ECTS<br/>分析 · 线代 · 数值 · 概统"):::base
        C1("计算机基础 30 ECTS<br/>算法 · 数据库 · 复杂度"):::base
        A1("交叉进阶 16 ECTS<br/>ML · 推断 · 优化/系统"):::base
    end

    subgraph Core["硕士双支柱核心 (min. 32 ECTS)"]
        P1("数据分析与信息论<br/>高维统计 · 概率 AI · ML"):::core
        P2("系统、算法与最优化<br/>连续优化 · 分布式 · DB内核"):::core
    end

    subgraph Practice["专精选修与毕业研究"]
        PR("专精选修与产学实战<br/>领域选修 · DS Lab / 实习"):::depth
        TH("硕士毕业论文 PDM<br/>30 ECTS 全职研究"):::domain
    end

    M1 --> A1
    C1 --> A1
    A1 --> P1
    A1 --> P2
    P1 --> PR
    P2 --> PR
    PR --> TH

    classDef base fill:#1e293b,stroke:#64748b,color:#f8fafc,stroke-width:1.2px
    classDef core fill:#0f766e,stroke:#2dd4bf,color:#f0fdfa,stroke-width:1.5px
    classDef depth fill:#312e81,stroke:#818cf8,color:#eef2ff,stroke-width:1.2px
    classDef domain fill:#78350f,stroke:#fbbf24,color:#fefce8,stroke-width:1.2px

    style Pre fill:transparent,stroke:#64748b,stroke-dasharray:4 3,stroke-width:1px
    style Core fill:transparent,stroke:#0f766e,stroke-dasharray:4 3,stroke-width:1px
    style Practice fill:transparent,stroke:#6366f1,stroke-dasharray:4 3,stroke-width:1px

    click M1 "../../数学进阶/MIT18065/" "查看站内对应：MIT 18.065 矩阵方法"
    click C1 "../../数据结构与算法/CS170-BigDataAlgo/" "查看站内对应：算法与海量数据算法"
    click A1 "../../数理统计/MIT18650/" "查看站内对应：MIT 18.650 数理统计"
    click P1 "../../机器学习/CS229/" "查看站内对应：Stanford CS229"
    click P2 "../../最优化与运筹/EE364A/" "查看站内对应：Stanford EE364A 凸优化"
    click PR "../../软件工程/Data-SWE-Reproducibility/" "查看站内对应：可复现数据科学软件工程"
```

---

## 二、 双校培养方案详单

切换下方选项卡查看 ETH Zürich 与 EPFL 的完整学分规则、真实官方课号与站内课程映射：

=== "ETH Zürich"

    **学科沿革与定位**

    ETH Zürich 的 `Master of Science ETH in Data Science` 由三个系科按照明确权责共同治理，而非挂靠单一院系：

    * **D-INFK（计算机科学系，Leading House 主导院系，课号前缀 `252-` / `263-` / `261-`）**：主导机器学习、概率人工智能、算法理论、大数据平台、数据库内核与数据科学最优化。
    * **D-MATH（数学系，课号前缀 `401-`）**：负责数理统计、计算统计、高维统计、经验过程、凸优化与时间序列。
    * **D-ITET（信息技术与电子工程系，课号前缀 `227-`）**：提供香农信息论、统计信号处理、神经网络数学理论与片上机器学习硬件（SoC）课程。

    **1. 入学先修门槛：76 ECTS 量化标准（*Studienreglement Anhang 1: Anforderungsprofil*）**

    申请者除须持有至少 180 ECTS 的相关理工科学士学位外，本科成绩单须覆盖总计 **76 ECTS** 的先修知识结构：

    | 先修板块（ETH *Anforderungsprofil*） | 最低先修学分 | 必须覆盖的底层课程内容 |
    | :--- | :---: | :--- |
    | **Part 1A：数学与概率统计基础（Mathematics）** | **30 ECTS** | 数学分析（实变与多变量微积分）、线性代数、数值计算方法（Numerical Methods）、概率论与数理统计 |
    | **Part 1B：计算机科学基础（Computer Science）** | **30 ECTS** | 程序设计、数据结构与算法、数据库与数据建模（Data Modeling & Databases）、计算理论与复杂度理论 |
    | **Part 2：专业进阶知识（Subject-Specific Advanced）** | **16 ECTS** | 机器学习导论、统计推断进阶、高性能/分布式系统、信号处理或最优化基础 |
    | **先修门槛总计** | **76 ECTS** | **硬性规则**：缺失学分超过 **30 ECTS** 者原则上不予录取；缺失在 30 ECTS 以内者可附条件录取，但须在硕士期间额外补修（*Auflagen* / Additional Requirements），且不计入毕业所需的 120 ECTS |

    **2. 硕士 120 ECTS 模块架构（依据 *Studienreglement 2023*）**

    学生入学初期须与学术导师（Mentor）共同签署个人《学习协议（*Learning Agreement*）》，在标准 4 学期（最长 4 年）内修满 **120 ECTS**：

    | 官方一级模块（英文 / 德文原名） | 二级子模块 | 最低学分（ECTS） | 修读规则与结构说明 |
    | :--- | :--- | :---: | :--- |
    | **1. Core Courses**<br>（核心课程 / *Kernfächer*） | **1A. Data Analysis**<br>（含 *Information & Learning* 与 *Statistics*） | **min. 16** | 核心课合计至少 **32 ECTS**；单门核心课多为 8–10 ECTS，两大支柱通常各精修 2 门重课 |
    | ↳ *Core Courses 续* | **1B. Data Management and Processing**<br>（系统、算法与最优化） | **min. 16** | 将数据库/大数据系统、高级算法与数据科学最优化设为与统计/ML 并列的必修支柱 |
    | **2. Electives**<br>（专业与跨学科选修 / *Wahlfächer*） | **2A. Subject-specific Electives**<br>（*Fachspezifische Wahlfächer*） | **min. 20** | 选修合计至少 **28 ECTS**；从三系高阶研究生课表选取，可包含 1 个可选的 Semester Project（8 ECTS） |
    | ↳ *Electives 续* | **2B. Interdisciplinary Electives**<br>（*Interdisziplinäre Wahlfächer*） | **min. 8** | **锁定领域规则**：须从官方指定的 **11 个交叉应用领域**中选定同一领域，至少修读 **2 门课** |
    | **3. Data Science Lab**<br>（*Data Science Projektkurs*） | 跨学科端到端团队实战（联合 ETH AI Center） | **10** | 课号 `263-3300-00L`，无传统纸笔考试，3–4 人团队对接医院、气象局、实验室或企业的真实非结构化/多模态数据完成整学期交付 |
    | **4. Seminar** | 前沿文献精读、报告与同行评议 | **2** | 训练阅读 NeurIPS、ICML、AoS、VLDB 等顶会顶刊论文并进行批判性报告 |
    | **5. Science in Perspective**<br>（*Wissenschaft im Kontext*） | D-GESS 人文、伦理、法律与社会科学 | **2** | 数据伦理、科技政策、哲学或历史通识学分 |
    | **6. Flexible Coursework Buffer** | 从 Core / Subject-specific / Interdisciplinary 或 Additional Electives 补足 | **16** | 非论文模块下限之和为 `32 + 28 + 10 + 2 + 2 = 74 ECTS`，须补足至 **90 ECTS**（开启论文前须修满 ≥82 ECTS 且完成 Core、Electives 与 Lab 门槛） |
    | **7. Master's Thesis**<br>（*Master-Arbeit*） | 独立科研课题（6 个月全职） | **30** | 在 ETH 教授督导下完成原创理论或系统研究 |
    | **总计（Master Degree Total）** | — | **120 ECTS** | 90 ECTS 课程与实验 + 30 ECTS 硕士学位论文 |

    **3. 官方 VVZ 核心与代表选修课号详单**

    *Core Pillar A — Data Analysis（至少 16 ECTS）：*

    | 官方课号 | 课程名称 | 学分 | 开设院系 | 核心教学内容与站内映射 |
    | :--- | :--- | :---: | :---: | :--- |
    | `252-0535-00L` | **Advanced Machine Learning** | 10 | D-INFK | 统计学习理论、核方法、结构化预测、序列学习、深度表征、模型选择及大规模团队实战项目（站内对应：[Stanford CS229](../机器学习/CS229.md) / [UCB CS189](../机器学习/CS189.md)） |
    | `263-5210-00L` | **Probabilistic Artificial Intelligence** | 8 | D-INFK | 不确定性量化与序列决策：高斯过程、贝叶斯优化、变分推断、MDP 与强化学习（Andreas Krause 等讲授；站内参考：[UCB CS285](../强化学习与序列决策/CS285.md)、[多臂老虎机](../强化学习与序列决策/Bandits.md)） |
    | `401-4944-20L` | **Mathematics of Data Science** | 8 | D-MATH | 高维概率与集中不等式、随机矩阵谱分析、谱聚类与图拉普拉斯算子、压缩感知、SDP 松弛与矩阵补全 |
    | `401-3632-00L` | **Computational Statistics** | 8 | D-MATH | 基于 R 的计算统计：非参数密度估计、核回归、Bootstrap 与置换检验、交叉验证理论、Lasso 与 GAM（站内对应：[统计计算](../数理统计/Statistical-Computing.md)） |
    | `401-3621-00L` | **Fundamentals of Mathematical Statistics** | 10 | D-MATH | 测度论数理统计：充分性、指数族、最优无偏估计、Cramér-Rao 下界、Neyman-Pearson 理论、MLE 渐近与极小极大（Minimax）风险界（站内基础对照：[MIT 18.650](../数理统计/MIT18650.md)） |
    | `227-0434-00L` | **Mathematics of Information** | 8–9 | D-ITET | Helmut Bölcskei 经典课：泛函分析、逼近论、率失真理论、最小描述长度（MDL）、深度神经网络逼近极限与稀疏恢复（站内参考：[随机过程与信息论](../数学进阶/Stochastic-Information.md)） |

    *Core Pillar B — Data Management and Processing（至少 16 ECTS）：*

    | 官方课号 | 课程名称 | 学分 | 开设院系 | 核心教学内容与站内映射 |
    | :--- | :--- | :---: | :---: | :--- |
    | `261-5110-00L` | **Optimization for Data Science** | 10 | D-INFK / D-MATH | 凸集与凸函数、对偶理论、次梯度与近端梯度法、Nesterov 加速、SGD 与方差缩减、Frank-Wolfe、二阶方法及非凸/极小极大优化（站内对应：[PKU 最优化方法](../最优化与运筹/PKU-Optimization.md) / [Stanford EE364A](../最优化与运筹/EE364A.md)） |
    | `263-3010-00L` | **Big Data** | 10 | D-INFK | 对象存储（S3/HDFS）、MapReduce 与 Apache Spark、半结构化查询（JSONiq）、文档/宽列存储与云原生大规模数据处理（站内对应：[现代大规模数据栈](../并行与分布式数据系统/Modern-Data-Systems.md)） |
    | `263-3845-00L` | **Data Management Systems** | 8 | D-INFK | Gustavo Alonso 团队现代硬件数据库内核：CPU/内存层次/NVMe/RDMA 下的存储引擎、列式执行、向量化查询编译、并发控制与分布式事务（站内对应：[CMU 15-445](../数据库系统/CMU15445.md) / [MIT 6.5840](../并行与分布式数据系统/MIT65840.md)） |
    | `263-4508-00L` | **Algorithmic Foundations of Data Science** | 10 | D-INFK | 面向高维海量数据的理论算法（David Steurer 等）：流算法（Streaming）、Sketching、Johnson-Lindenstrauss 降维、和平方（SoS）层次优化与高维鲁棒估计（站内参考：[UCB CS170 / 海量数据算法](../数据结构与算法/CS170-BigDataAlgo.md)） |
    | `263-4500-00L` | **Advanced Algorithms** | 9 | D-INFK | 随机化算法、近似算法、在线算法、网络流、线性规划舍入与参数化复杂度 |

    *Subject-specific Electives（跨三系代表选修）与 11 个跨学科领域：*

    | 纵深方向 | 官方课号 | 课程名称 | 学分 | 院系 | 核心要点 |
    | :--- | :--- | :--- | :---: | :---: | :--- |
    | 统计理论与高维推断 | `401-3627-00L` / `401-4627-00L` | **High-Dimensional Statistics** / **Empirical Process Theory** | 4 / 5 | D-MATH | $p \gg n$ 稀疏恢复（Peter Bühlmann 学派）、图模型、去偏 Lasso；覆盖数、度量熵与 ERM 收敛证明 |
    | 时间序列与凸优化 | `401-4623-00L` / `401-3904-00L` | **Time Series Analysis** / **Convex Optimization** | 4 / 6–8 | D-MATH | ARMA/GARCH、谱分析与状态空间（另有 `Causality` 课）；锥规划（SOCP/SDP）、内点法与 ADMM（站内对应：[时间序列](../回归与统计建模/Time-Series.md)、[EE364A](../最优化与运筹/EE364A.md)） |
    | 深度学习与可信 AI | `263-3210-00L` / `263-2400-00L` | **Deep Learning** / **Reliable and Trustworthy AI** | 8 / 6 | D-INFK | 深度生成模型与训练动力学；Martin Vechev 团队对抗鲁棒性形式化验证、差分隐私与公平性 |
    | 学习理论与 NLP | `263-5300-00L` / `252-3005-00L` | **Guarantees for ML** / **Natural Language Processing** | 7 / 7 | D-INFK | 在线遗憾界与分布鲁棒优化（DRO）；Ryan Cotterell 以形式语言与概率图解构现代 NLP/LLM（站内参考：[Stanford CS224N](../自然语言处理与大模型/CS224N.md)） |
    | 信息论与硬件加速 | `227-0417-00L` (`0420`) / `227-0423-00L` / `227-0150-00L` | **Information Theory I & II** / **Neural Network Theory** / **SoC for Data Analytics & ML** | 6 / 4 / 6 | D-ITET | 熵、信道容量与 Fano/Assouad 极小极大下界；逼近论与信息瓶颈；AI 芯片加速与低比特量化（站内参考：[CMU 10-414](../机器学习系统/CMU10414.md)） |

    *11 个官方 Interdisciplinary Electives 方向*（须锁定同一方向修满 ≥2 门 / 8 ECTS）：① 计算生物学与生物医学；② 计算机网络（如 `263-4640-00L`、`263-4509-00L`）；③ 金融与保险；④ 地理信息系统（GIS）；⑤ 法律、政策与创新；⑥ 神经信息处理（如 `227-0395-00L`、`227-1032-00L`）；⑦ 量子信息与计算；⑧ 机器人学；⑨ 社交网络；⑩ 交通规划与系统；⑪ 天气与气候系统。

=== "EPFL (洛桑联邦理工)"

    **学科沿革与定位**

    洛桑联邦理工学院（EPFL）的 `Master of Science in Data Science` 由 **IC 学院（School of Computer and Communication Sciences）** 牵头，联合基础科学学院数学系（**SB / Mathematics**, `MATH-`，含统计学家 Anthony Davison 等）与工程学院电子工程系（**STI / Electrical Engineering**, `EE-`，含 Volkan Cevher、Pierre Vandergheynst、François Fleuret 等）三院协同共建。

    由于 IC 学院本身将计算机科学（`CS-`）与通信系统（`COM-`）置于同一学院下，EPFL 的数据科学课表天然带有深厚的香农信息论、随机图与网络科学、压缩感知与统计学习极限视角，同时在制度上把**实验室学期科研**与**工业界强制实习**直接写入毕业要求。

    **1. 官方 120 ECTS 模块架构（90 ECTS Master's Cycle + 30 ECTS Master's Project）**

    | 官方模块划分（EPFL Study Plan） | 学分权重（ECTS） | 修读规则与结构说明 |
    | :--- | :---: | :--- |
    | **Group 1: Core Courses** | **min. 32** | 2026–27 培养计划共列 7 门核心课，全部为 8 ECTS，须至少修读 4 门；超出 32 ECTS 的核心课自动计入 Group 2 |
    | **Group 2: Optional Courses** | **min. 40** | 横跨 `CS-`、`COM-`、`MATH-`、`EE-`、`BIO-`、`MGT-`、`FIN-`；可用其中 30 ECTS 修读跨学科 **Minor**（如计算生物学、网络安全、金融工程），不修 Minor 时最多允许 15 ECTS 计划外研究生课 |
    | **Semester Research Project in Data Science** | **12** | 必修实验室科研项目（`COM-412`），进入 MLBio、MLO、LIONS、LTS2、Idiap 等实验室开展一学期科研课题 |
    | **SHS: Social and Human Sciences** | **6** | 秋季导论（3 ECTS）+ 春季团队研究报告（3 ECTS） |
    | **Mandatory Industry Internship** | *Pass / Fail 刚性门槛* | 毕业前必须完成 **8 周暑期实习** 或 **6 个月全职学期企业研发实习**（亦可选择在企业完成为期 26 周的联合 Master's Project） |
    | **Master's Project（Projet de Master / PDM）** | **30** | 校内实验室 18 周（约 4.5 个月）或企业/合作高校 26 周（6 个月）全职独立课题（`COM-598`） |
    | **总计（MSc Total）** | **120 ECTS** | 90 ECTS 课程与科研周期（通常 3 学期）+ 30 ECTS 毕业课题（1 学期） |

    **2. 官方 Study Plan（2026–27）核心与代表选修课号详单**

    *Group 1: Core Courses（共 7 门，全部为 8 ECTS，至少修满 32 ECTS）：*

    | 官方课号 | 课程名称 | 学分 | 学期 | 核心教学内容与站内映射 |
    | :--- | :--- | :---: | :---: | :--- |
    | `CS-450` | **Algorithms II** | 8 | 秋季 | Michael Kapralov 讲授：线性规划与对偶、近似算法、随机哈希与流处理（Sketching/Streaming）、在线学习与乘性权重更新、次模优化（站内对应：[UCB CS170 / 海量数据算法](../数据结构与算法/CS170-BigDataAlgo.md)） |
    | `CS-401` | **Applied Data Analysis (ADA)** | 8 | 秋季 | Robert West 主讲：大规模真实脏数据清洗、观察性数据因果推断（倾向得分匹配、IV、RDD）、网络与文本分析、统计陷阱辨析与交互叙事项目（站内对应：[UCB Data 100](../数据科学导论/Data100.md) + [因果推断](../因果推断与实验设计/Causal-Inference.md)） |
    | `COM-406` | **Foundations of Data Science** | 8 | 秋季 | Michael Gastpar / Rüdiger Urbanke 讲授：从信息论与高维概率切入，覆盖集中不等式、高维几何与随机投影、谱图理论、随机图、压缩感知与统计学习信息极限（站内参考：[随机过程与信息论](../数学进阶/Stochastic-Information.md)） |
    | `CS-433` | **Machine Learning** | 8 | 秋季 | Martin Jaggi / Nicolas Flammarion 讲授：回归/正则化、SVM、核方法、优化、深度网络、EM 与推荐系统；含两项大型课程项目（手写底层 ML 库 + 对接校内科研实验室的数据竞赛，站内对应：[Stanford CS229](../机器学习/CS229.md)） |
    | `CS-552` | **Modern Natural Language Processing** | 8 | 春季 | Antoine Bosselut 等讲授：Transformer 与预训练大模型架构、对齐技术（RLHF/DPO）、检索增强生成（RAG）、多语言与推理评估（站内对应：[Stanford CS224N](../自然语言处理与大模型/CS224N.md) / [LLM 评测与 RAG](../自然语言处理与大模型/LLM-Data-Engineering.md)） |
    | `CS-439` | **Optimization for Machine Learning** | 8 | 春季 | Nicolas Flammarion / Martin Jaggi 讲授：面向大规模 ML 的连续优化，覆盖一阶凸优化收敛率证明、随机梯度与方差缩减、自适应梯度（Adam 理论）、分布式与联邦优化及非凸分析（站内对应：[PKU 最优化方法](../最优化与运筹/PKU-Optimization.md) / [Stanford EE364A](../最优化与运筹/EE364A.md)） |
    | `CS-460` | **Systems for Data Management and Data Science** | 8 | 春季 | Anastasia Ailamaki / Anne-Marie Kermarrec 讲授：现代分析型数据库引擎、分布式流批处理架构、面向 ML 的数据流水线与大规模系统性能调优（站内对应：[现代大规模数据栈](../并行与分布式数据系统/Modern-Data-Systems.md) / [CMU 15-445](../数据库系统/CMU15445.md)） |

    *Group 2: Options（2026–27 官方 Study Plan 代表选修，至少 40 ECTS）：*

    | 知识板块 | 官方课号 | 课程名称 | 学分 | 核心内容与站内映射 |
    | :--- | :--- | :--- | :---: | :--- |
    | 统计推断、回归与时序 | `MATH-562` / `MATH-408` | **Statistical Inference** / **Regression Methods** | 5 / 5 | 现代数理统计推断理论；广义线性模型（GLM）、稳健回归、样条与诊断（同池另设 `MATH-341` *Linear Models*、`MATH-342` *Time Series*、`MATH-352` *Causal Thinking* 各 5 ECTS；站内对应：[MIT 18.650](../数理统计/MIT18650.md)、[CMU 36-401/402](../回归与统计建模/CMU36401-402.md)、[时间序列](../回归与统计建模/Time-Series.md)） |
    | 数值线代、概率与信息论 | `MATH-453` / `COM-404` | **Computational Linear Algebra** / **Information Theory and Coding** | 5 / 8 | 矩阵分解、大规模特征值与数值迭代方法（Daniel Kressner 讲授）；香农信息论与编码理论（同池另设 `COM-417` *Advanced Probability and Applications* 8 ECTS、`CS-448` *Sublinear Algorithms* 6 ECTS；站内对应：[数值线性代数](../数学进阶/Numerical-Analysis.md)、[随机过程与信息论](../数学进阶/Stochastic-Information.md)） |
    | 数据数学与网络学习 | `EE-556` / `EE-452` | **Mathematics of Data: From Theory to Computation** / **Network Machine Learning** | 6 / 4 | Volkan Cevher 团队凸分析、近端分裂与计算-统计权衡；图信号处理、谱图分析与图神经网络（站内对应：[Stanford EE364A](../最优化与运筹/EE364A.md)、[Stanford CS224W](../图数据科学与网络分析/CS224W.md)） |
    | 深度学习与视觉智能 | `EE-559` / `CS-503` | **Deep Learning** / **Visual Intelligence** | 4 / 6 | 深度神经网络架构与 PyTorch 工程实践（CNN/Transformer/生成模型）；三维视觉表征与多模态感知（同池另设 `CS-442` *Computer Vision* 6 ECTS；站内对应：[Stanford CS231N](../计算机视觉与生成模型/CS231N.md)、[CS236](../计算机视觉与生成模型/CS236.md)） |
    | 大规模系统与可视化 | `COM-490` / `COM-480` | **Large-Scale Data Science for Real-World Data** / **Data Visualization** | 6 / 6 | 面向真实大规模数据集的分布式处理与工程项目（同池另设 `CS-451` *Distributed Algorithms* 8 ECTS）；视觉感知编码与交互式可视化项目（站内对应：[现代大规模数据栈](../并行与分布式数据系统/Modern-Data-Systems.md)、[UW CSE 442](../数据可视化/UWCSE442.md)） |

---

## 三、 对自学者的参考与取舍

* **值得借鉴的培养设计**
    * **把 ETH 76 ECTS 先修表当作本科基础自检标尺**：30 ECTS 数学与统计（微积分、线代、数值计算、概率统计）+ 30 ECTS 计算机基础（编程、数据结构与算法、数据库、复杂度）+ 16 ECTS 进阶交叉，清晰界定了进入现代数据科学深水区之前应当补齐的底层能力（对应站内 [MIT 18.06](../数学基础/MIT1806.md)、[MIT 18.065](../数学进阶/MIT18065.md)、[数值线性代数](../数学进阶/Numerical-Analysis.md) 与 [UCB CS186](../数据库系统/CS186.md)）。
    * **把连续最优化与信息论放在核心位置**：ETH 的 `261-5110-00L`（10 ECTS）和 EPFL 的 `CS-439` / `EE-556` 都将一阶随机优化、对偶理论、近端算子与非凸动力学单列为核心大课；`COM-406` 与 `227-0434-00L` 则从信息论极小极大下界分析学习问题的基本边界，避免只停留在超参数试错层面。
    * **坚持系统工程与理论算法并重**：两校均拒绝让数据科学退化为“只会调库写 Notebook”，在核心池强制放入现代列存数据库、分布式执行引擎与流/草图算法。
* **自学时的节奏调整与裁剪**
    * **避免前期反馈周期过长**：完全照搬“三年纯数理和 CS 底座后再碰真实数据”对独立自学者容易产生劝退感。更稳妥的做法是参考 [DS 学习规划](../DS学习规划.md) 中的跨校组合策略，在打牢线代、概率与算法的同时，穿插 [UCB Data 100](../数据科学导论/Data100.md) 或 EPFL `CS-401` 风格的真实脏数据项目保持体感。
    * **按研究方向筛选高阶理论与硬件课**：如经验过程严格测度论证明（`401-4627-00L`）、神经网络逼近理论（`227-0423-00L`）与片上硬件加速（`227-0150-00L`）更适合攻读博士或专攻底层 AI 系统的学习者，应用与工程方向可按需略过。
