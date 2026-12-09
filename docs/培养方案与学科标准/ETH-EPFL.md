# 欧洲大陆理工双雄的数据科学培养方案：ETH Zürich 与 EPFL

> **调研覆盖范围**：
> 1. **苏黎世联邦理工学院（ETH Zürich）**：`Master of Science ETH in Data Science`（计算机科学系 D-INFK 牵头，数学系 D-MATH、信息技术与电子工程系 D-ITET 三系联合共建）
> 2. **洛桑联邦理工学院（EPFL）**：`Master of Science (MSc) in Data Science`（计算机与通信科学学院 IC 牵头，联合基础科学学院 SB 数学系、工程学院 STI 电子工程系共建）

---

## 一、 学制哲学与学科基因：为什么瑞士双雄将 Data Science 置于本硕衔接处？

与北美（如 UC Berkeley、CMU、UMich）和英联邦（如爱丁堡、NUS、LSE）纷纷在本科阶段设立独立的四年制/三年制 `BSc in Data Science` 不同，欧洲大陆最顶尖的两所联邦理工学院——**ETH Zürich** 与 **EPFL** 至今**不在本科阶段开设独立的数据科学学士学位（No BSc in Data Science）**，而是将旗舰数据科学项目严格设定在**博洛尼亚体系（Bologna Process）的硕士阶段（120 ECTS，两年全日制）**。

这一制度安排并非保守，而是源自欧洲大陆工程与精密科学教育的底层逻辑：

### 1. “先修纯血数理与计算机硬核底座，再做跨学科综合”的博洛尼亚传统
在瑞士联邦理工的培养观中，过早在本科低年级引入大量“应用导向的调包式数据分析”，会稀释学生在**实分析/泛函分析、测度论概率、数值线性代数、算法复杂度理论与底层计算机系统**上的严谨训练。因此：
- **ETH Zürich** 要求学生在本科三年（180 ECTS）完整接受纯正的计算机科学（*Informatik*）、数学（*Mathematik*）、电子工程与信息技术（*Elektrotechnik und Informationstechnologie*）或物理/机械工程训练。
- **EPFL** 则拥有全球独树一帜的 **IC 学院（School of Computer and Communication Sciences）** 双本科通道：**计算机科学（Computer Science, `IN`）** 与 **通信系统（Communication Systems, `SC`）**。这两个本科项目共享极其严苛的大一数理淘汰赛（*Propédeutique*，淘汰率常年达 40%–50%），为硕士阶段的数据科学输送兼具算法系统功底与信号/信息论直觉的生源。

### 2. 硬核到量化学分的入学先修门槛：ETH 著名的“76 ECTS 先修剖析表”
查阅 ETH Zürich 官方《Master Data Science 入学要求准则（*Studienreglement Anhang 1: Anforderungsprofil / Discipline Requirements Profile*）》，可以清晰看到瑞士双雄对“本科底座”的刚性量化定义。申请者除须持有至少 180 ECTS 的相关理工科学士学位外，其本科成绩单必须覆盖总计 **76 ECTS** 的先修核心能力画像：

| 先修板块（ETH 官方 *Anforderungsprofil*） | 最低先修学分 | 必须覆盖的底层硬核课程模块 |
| :--- | :---: | :--- |
| **Part 1A：数学与概率统计基础（Mathematics）** | **30 ECTS** | 数学分析（实变与多变量微积分）、线性代数、数值计算方法（Numerical Methods）、概率论与数理统计 |
| **Part 1B：计算机科学基础（Computer Science）** | **30 ECTS** | 程序设计、数据结构与算法、数据库与数据建模（Data Modeling & Databases）、计算理论与复杂度理论（Complexity Theory） |
| **Part 2：专业进阶知识（Subject-Specific Advanced）** | **16 ECTS** | 机器学习导论、统计推断进阶、高性能/分布式系统、信号处理或最优化基础 |
| **先修门槛总计** | **76 ECTS** | **硬性红线规则**：若招生委员会评估申请者缺失学分超过 **30 ECTS**，直接拒绝录取；缺失在 30 ECTS 以内者虽可附条件录取，但必须在硕士期间额外补齐（*Auflagen* / Additional Requirements），且不计入硕士毕业所需的 120 ECTS。 |

> **教育学启示**：对自学者而言，ETH 的“76 ECTS 先修表”（30 学分纯数学 + 30 学分纯 CS + 16 学分交叉进阶）本质上就是一份**高含金量的“数据科学本科打底黄金标准”**——只有当微积分、线代、数值分析、概率统计与数据结构、算法、数据库、计算复杂度全部齐备，才真正具备进入现代数据科学深水区（高维统计、凸优化与非凸优化、大规模分布式系统、概率人工智能）的入场券。

---

## 二、 ETH Zürich：Master of Science ETH in Data Science 培养方案深度拆解

### 1. 跨院系治理架构（三系联办模式）
ETH 的数据科学硕士并非挂靠在单一院系下的“拼盘项目”，而是由三大王牌系所按照明确的权责共同设计课程池与导师体系：
- **D-INFK（计算机科学系，Leading House 主导院系，课号前缀 `252-` / `263-` / `261-`）**：负责机器学习、概率 AI、算法理论、大数据架构与数据库内核、最优化算法。
- **D-MATH（数学系，课号前缀 `401-`）**：负责数理统计基础、计算统计、高维统计、经验过程理论、凸优化理论、时间序列与随机过程。
- **D-ITET（信息技术与电子工程系，课号前缀 `227-`）**：注入欧洲理工极具特色的**信息论（Information Theory）、统计信号处理、神经网络数学理论、片上机器学习硬件（SoC）与神经信息处理**基因。

### 2. 官方学分模块架构（依据 *Studienreglement 2023*，总计 120 ECTS）

根据 ETH Zürich 现行《2023 版数据科学硕士培养条例（*Studienreglement 2023 für den Master-Studiengang Data Science*）》，学生须在入学初与专属学术导师（Mentor）共同制定并签署个人《学习协议（*Learning Agreement*）》，修满 **120 KP（ECTS 学分）**。其官方原始模块划分如下：

| 官方一级模块（英文 / 德文原名） | 官方二级子模块 | 最低学分要求（ECTS） | 模块定位与考核规则解读 |
| :--- | :--- | :---: | :--- |
| **1. Core Courses**<br>（核心课程 / *Kernfächer*） | **1A. Data Analysis**<br>（数据分析：含 *Information & Learning* 与 *Statistics*） | **min. 16 ECTS** | 核心课程总计须修满 **至少 32 ECTS**。每门核心课高达 8–10 ECTS（含高强度理论习题与编程作业），通常需在两大支柱中各精修 2 门重课。 |
| ↳ *Core Courses 续* | **1B. Data Management and Processing**<br>（数据管理与处理：系统、算法与最优化） | **min. 16 ECTS** | 强制把“数据库/大数据系统 + 高级算法 + 数据科学最优化”列为与统计/ML 平起平坐的另一半核心支柱，严防培养出“只会跑 Notebook 不懂系统与优化复杂度”的偏科生。 |
| **2. Electives**<br>（专业与跨学科选修 / *Wahlfächer*） | **2A. Subject-specific Electives**<br>（专业深度选修 / *Fachspezifische Wahlfächer*） | **min. 20 ECTS** | 选修模块总计须修满 **至少 28 ECTS**。专业深度选修从 D-INFK / D-MATH / D-ITET 高阶研究生课表中选取；可包含 1 个可选的 **Semester Project（8 ECTS）**。 |
| ↳ *Electives 续* | **2B. Interdisciplinary Electives**<br>（跨学科领域选修 / *Interdisziplinäre Wahlfächer*） | **min. 8 ECTS** | **硬性聚焦规则**：学生必须从官方指定的 **11 个垂直应用领域**中选定**同一个领域**，并在该领域内至少修读 **2 门课程**，真正跨入另一门学科的学术语境。 |
| **3. Data Science Lab**<br>（数据科学实验室 / *Data Science Projektkurs*） | 跨学科端到端实战项目（联合 ETH AI Center） | **10 ECTS** | 必修重磅实战课。小团队承接医学院、气候研究所、金融或工业界的真实脏数据课题，走完建模、清洗、架构实现、错误分析到验证的完整闭环。 |
| **4. Seminar**<br>（学术研讨课） | 前沿文献精读、学术报告与同行评议 | **2 ECTS** | 训练独立阅读顶会/顶刊论文（NeurIPS, ICML, AoS, VLDB 等）并进行批判性学术陈述的能力。 |
| **5. Science in Perspective**<br>（科学视野 / *Wissenschaft im Kontext*） | D-GESS 人文、伦理、法律、社会与政治科学 | **2 ECTS** | 数据伦理、科技政策、哲学或历史通识要求。 |
| **6. Flexible Coursework Buffer**<br>（弹性进阶学分池） | 从上述 Core / Subject-specific / Interdisciplinary 或 Additional Electives 中自由补足 | **16 ECTS** | 由于上述非论文模块最低门槛之和为 `32 + 28 + 10 + 2 + 2 = 74 ECTS`，学生须在非论文课程中修满 **90 ECTS**（开启毕业论文前须至少修满 **82 ECTS** 且满足核心课 32 ECTS、选修 28 ECTS 及 Lab 门槛）。 |
| **7. Master's Thesis**<br>（硕士学位论文 / *Master-Arbeit*） | 独立科研课题（为期 6 个月全职研究） | **30 ECTS** | 在 ETH 教授督导下完成原创性理论或系统研究，常直接产出顶会/顶刊论文。 |
| **总计（Master Degree Total）** | — | **120 ECTS** | 标准学制 4 学期（2 年），最长修读年限 4 年。 |

---

### 3. ETH Zürich 真实官方课程详单（附 VVZ 官方课号与内容说明）

以下课程清单严格提取自 **ETH Zürich Course Catalogue (VVZ)** 及 D-INFK 官方《Master Data Science Study Guide》：

#### （1）Core Courses — Pillar A: Data Analysis（数据分析核心课池，至少 16 ECTS）
*注：该模块内部隐含“信息与学习（Information & Learning）”及“统计学（Statistics）”双轮驱动。*

| 官方课号 | 官方课程名称 | 学分 | 开设院系 | 核心教学内容与理论深度说明 |
| :--- | :--- | :---: | :---: | :--- |
| `252-0535-00L` | **Advanced Machine Learning** | 10 ECTS | D-INFK | ETH 机器学习旗舰重课：覆盖现代统计学习理论、核方法、结构化预测、时间序列/序列学习、深度表征学习、模型选择及大规模团队实战竞赛项目。 |
| `263-5210-00L` | **Probabilistic Artificial Intelligence** | 8 ECTS | D-INFK | 聚焦不确定性量化与序列决策：高斯过程（Gaussian Processes）、贝叶斯优化（Bayesian Optimization）、变分推断、马尔可夫决策过程与强化学习（RL，通常由 Andreas Krause 等讲授）。 |
| `401-4944-20L` | **Mathematics of Data Science** | 8 ECTS | D-MATH | 数据科学背后的纯数学骨架：高维概率与集中不等式、随机矩阵谱分析、谱聚类与图拉普拉斯算子、压缩感知、半正定规划（SDP）松弛与矩阵补全理论。 |
| `401-3632-00L` | **Computational Statistics** | 8 ECTS | D-MATH | 现代计算密集型统计方法（基于 R）：非参数密度估计与核回归、Bootstrap 与置换检验、交叉验证理论、高维变量选择（Lasso）、树方法与广义可加模型（GAMs）。 |
| `401-3621-00L` | **Fundamentals of Mathematical Statistics** | 10 ECTS | D-MATH | 严格的测度论数理统计核心课：充分性、指数族、最优无偏估计、Cramér-Rao 下界、Neyman-Pearson 检验理论、极大似然渐近理论与极小极大（Minimax）决策风险界。 |
| `227-0434-00L` | **Mathematics of Information** | 8–9 ECTS | D-ITET | 信息论、泛函分析与稀疏恢复的交汇（Helmut Bölcskei 经典课）：逼近论、率失真理论（Rate-Distortion）、最小描述长度（MDL）、深度神经网络的逼近极限与信号恢复数学理论。 |

#### （2）Core Courses — Pillar B: Data Management and Processing（数据管理与处理核心课池，至少 16 ECTS）
*注：ETH 极具前瞻性地将“最优化”与“高维理论算法”、“数据库系统内核”、“大规模分布式大数据架构”共同放进这一核心支柱。*

| 官方课号 | 官方课程名称 | 学分 | 开设院系 | 核心教学内容与系统/优化深度说明 |
| :--- | :--- | :---: | :---: | :--- |
| `261-5110-00L` | **Optimization for Data Science** | 10 ECTS | D-INFK / D-MATH | **欧洲数据科学最优化标杆课**：凸集与凸函数分析、对偶理论、次梯度与近端梯度法（Proximal Gradient）、加速一阶方法（Nesterov）、随机梯度下降（SGD/方差缩减）、Frank-Wolfe、二阶方法（Newton/拟牛顿）及非凸/极小极大优化（Min-Max）。 |
| `263-3010-00L` | **Big Data** | 10 ECTS | D-INFK | 超大规模分布式数据平台全栈解剖：对象存储（S3/HDFS）、大规模分布式计算引擎（MapReduce, Apache Spark）、无模式与半结构化查询（JSONiq）、文档/宽列存储及云原生大规模数据处理。 |
| `263-3845-00L` | **Data Management Systems** | 8 ECTS | D-INFK | 数据库系统现代硬件内核（Gustavo Alonso 团队特色）：现代 CPU/内存层次/NVMe/RDMA 架构下的存储引擎、列式数据库执行模型、向量化查询编译、并发控制与分布式事务一致性。 |
| `263-4508-00L` | **Algorithmic Foundations of Data Science** | 10 ECTS | D-INFK | 面向高维海量数据的理论计算机科学（David Steurer 等）：流算法（Streaming）、Sketching 与维度约简（Johnson-Lindenstrauss）、和平方（Sum-of-Squares）层次优化、高维鲁棒统计估计算法。 |
| `263-4500-00L` | **Advanced Algorithms** | 9 ECTS | D-INFK | 高级算法设计与分析：随机化算法、近似算法、在线算法（Online Algorithms）、网络流与线性规划舍入（LP Rounding）、参数化复杂度。 |

#### （3）Subject-specific Electives（专业深度选修课精选，跨三系代表性课表）

| 知识纵深方向 | 官方课号 | 官方课程名称 | 学分 | 开设院系 | 核心看点 |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **统计理论与时间序列** | `401-3627-00L` | **High-Dimensional Statistics** | 4 ECTS | D-MATH | $p \gg n$ 统计理论（Peter Bühlmann 学派传统）：Lasso 稀疏恢复界、图模型结构学习、高维去偏推断（De-biased Lasso）。 |
| **统计理论与经验过程** | `401-4627-00L` | **Empirical Process Theory and Applications** | 5 ECTS | D-MATH | 覆盖数与度量熵、集中不等式、经验风险最小化（ERM）一致收敛速度的严格测度论证明。 |
| **时间序列与因果推断** | `401-4623-00L` | **Time Series Analysis** | 4 ECTS | D-MATH | 平稳随机过程、ARMA/GARCH、谱密度分析与状态空间滤波（另有因果推断 `Causality` 高阶课）。 |
| **连续与凸优化** | `401-3904-00L` | **Convex Optimization** | 6–8 ECTS | D-MATH | 从数学规划视角深入锥规划（SOCP/SDP）、内点法多项式复杂度证明与算子分裂（ADMM）。 |
| **深度学习与可信 AI** | `263-3210-00L` | **Deep Learning** | 8 ECTS | D-INFK | 现代深度架构优化动力学、生成模型（VAE/Normalizing Flows/Diffusion）、图神经网络与理论泛化性质。 |
| **深度学习与可信 AI** | `263-2400-00L` | **Reliable and Trustworthy Artificial Intelligence** | 6 ECTS | D-INFK | Martin Vechev 团队名课：对抗鲁棒性形式化验证、抽象解释在神经网络认证中的应用、差分隐私与公平性。 |
| **学习理论保障** | `263-5300-00L` | **Guarantees for Machine Learning** | 7 ECTS | D-INFK | 统计学习界、在线遗憾界（Regret Bounds）、分布偏移与分布鲁棒优化（DRO）。 |
| **自然语言处理** | `252-3005-00L` | **Natural Language Processing** | 7 ECTS | D-INFK | Ryan Cotterell 讲授：以形式语言理论、概率图模型与算法严谨性重新解构现代 NLP 与大语言模型（LLM）。 |
| **信息论与信号处理** | `227-0417-00L` | **Information Theory I** （及春季 `227-0420-00L` **II**） | 6 ECTS | D-ITET | 熵、互信息、渐近等分性（AEP）、信道容量、网络信息论及统计估计中的信息论极小极大下界（Fano/Assouad）。 |
| **神经网络理论与硬件** | `227-0423-00L` | **Neural Network Theory** | 4 ECTS | D-ITET | 从逼近论、动力系统与信息瓶颈理论严格剖析深度神经网络表达能力与泛化机理。 |
| **硬件加速系统** | `227-0150-00L` | **Systems-on-Chip for Data Analytics and Machine Learning** | 6 ECTS | D-ITET | 面向边缘与数据中心 AI 的异构芯片架构、硬件加速器协同设计与低比特量化推理。 |

#### （4）Interdisciplinary Electives（11 大官方跨学科领域模块）与 Data Science Lab
- **Interdisciplinary Electives（至少 8 ECTS，须锁定同一领域修满 ≥2 门课）**：官方划分了 11 个硬核交叉方向——① 计算生物学与生物医学（*Computational Biology, Bioinformatics, and Biomedicine*）；② 计算机网络（如 `263-4640-00L` *Network Security*, `263-4509-00L` *Complex Network Models*）；③ 金融与保险（联合苏黎世大学量化金融资源）；④ 地理信息系统（GIS）；⑤ 法律、政策与创新；⑥ 神经信息处理（如 `227-0395-00L` *Neural Systems*, `227-1032-00L` *Neuromorphic Engineering II*）；⑦ 量子信息与量子计算；⑧ 机器人学（Robotics）；⑨ 社交网络；⑩ 交通规划与系统；⑪ 天气与气候系统。
- **Data Science Lab（`263-3300-00L`，10 ECTS）**：由 D-INFK 与 **ETH AI Center** 联合统筹，不设传统纸笔考试，3–4 人跨背景学生组队对接苏黎世大学附属医院、瑞士气象局、天体物理实验室或顶尖科技企业的真实非结构化/多模态数据集，完成一整个学期的全流程工程与科学交付。

---

## 三、 EPFL：Master of Science in Data Science 培养方案深度拆解

### 1. 院系基因：IC 学院（计算机 + 通信系统）引领的三院协同
如果说 ETH 的特色是“计算机 + 纯数学统计 + 电子信息”的三足鼎立，那么 **EPFL（洛桑联邦理工学院）** 的 `MSc in Data Science` 则深深烙印着其享誉欧洲的 **IC 学院（School of Computer and Communication Sciences）** 的独特基因：
- 在 EPFL，**计算机科学（`CS-`）** 与 **通信系统（`COM-`）** 同属 IC 学院。早在“Data Science”一词风靡全球之前，EPFL 的通信系统系就已经把**香农信息论、随机图与网络科学、高维概率、编码理论与压缩感知**融入本科高年级和研究生核心训练中。
- 此外，基础科学学院数学系（**SB / Mathematics, `MATH-`**，拥有著名统计学家 Anthony Davison 等）与工程学院电子工程系（**STI / Electrical Engineering, `EE-`**，拥有信号处理与凸优化/深度学习重镇 Volkan Cevher、Pierre Vandergheynst、François Fleuret 等）深度参建，构成了极其豪华的课程矩阵。

### 2. 官方学分模块架构（总计 120 ECTS：90 ECTS Master Cycle + 30 ECTS Master's Project）

依据 EPFL 官方《Study Plan for the Master of Science in Data Science》，整个学位严格划分为 **90 ECTS 的硕士课程周期（Master's Cycle，通常 3 学期）**、**强制性工业界实习（Mandatory Industry Internship）** 以及 **30 ECTS 的硕士毕业课题（Master's Project，1 学期）**：

| 官方模块划分（EPFL Study Plan 原名） | 学分权重（ECTS） | 修读规则与结构亮点 |
| :--- | :---: | :--- |
| **Group 1: Core Courses**<br>（第一组：核心基础课池） | **min. 32 ECTS** | 核心课单门权重多为 **8 ECTS**（少数为 6 ECTS），学生通常需从核心池中至少攻克 **4 门 8 学分王牌重课**。超出 32 ECTS 的核心课学分可自动滚入 Group 2 计分。 |
| **Group 2: Optional Courses**<br>（第二组：专业选修课池 / 含 Minor 选项） | **min. 40 ECTS** | 从横跨 `CS-`, `COM-`, `MATH-`, `EE-`, `BIO-`, `MGT-`, `FIN-` 的超大官方选修清单中自由组合；学生亦可用其中 30 ECTS 修读一个跨学科 **Minor（辅修学位，如计算生物学、网络安全、金融工程）**；若不修 Minor，最多允许选修 15 ECTS 计划外全校研究生课程。 |
| **Semester Research Project in Data Science**<br>（数据科学学期科研项目） | **12 ECTS** | 必修实验室科研实战！学生进入 EPFL 顶尖实验室（如 MLBio、MLO、LIONS、LTS2、Idiap 等）进行为期一学期的深度科研攻关，直接衔接学术前沿。 |
| **SHS: Social and Human Sciences**<br>（人文与社会科学跨学科项目） | **6 ECTS** | 秋季修读导论（3 ECTS）+ 春季完成团队研究报告（3 ECTS），由 SHS 学部统一管理。 |
| **Mandatory Industry Internship**<br>（强制性工业界实习门槛） | *Pass / Fail 毕业刚性前置条件* | **欧洲名校极其罕见的硬性产学结合制度**：所有学生毕业前必须完成 **8 周暑期工程实习** 或 **6 个月全职学期企业研发实习**（亦可选择将最终的 Master's Project 放在企业研发部门联合完成，为期 26 周）。 |
| **Master's Project（Projet de Master / PDM）**<br>（硕士毕业设计/论文） | **30 ECTS** | 在校内实验室完成为期 18 周（约 4.5 个月）或在国内外顶尖企业/合作高校完成为期 26 周（6 个月）的全职独立课题。 |
| **总计（MSc Total）** | **120 ECTS** | 90 ECTS（Master's Cycle）+ 30 ECTS（Master's Project）。 |

---

### 3. EPFL 真实官方课程详单（附 Coursebook 官方课号与内容说明）

#### （1）Group 1: Core Courses（核心课程池，至少选修 32 ECTS）
EPFL 的核心课池堪称“每门都是硬仗”，绝大多数单门高达 **8 ECTS**（对应每周 4 小时大课 + 2–4 小时习题/实验 + 高强度期中期末笔试与大型代码工程项目）：

| 官方课号 | 官方课程名称 | 学分 | 学期 | 核心教学内容与代表名师特色 |
| :--- | :--- | :---: | :---: | :--- |
| `COM-406` | **Foundations of Data Science** | 8 ECTS | 秋季 | **EPFL 灵魂理论课**（Michael Gastpar / Rüdiger Urbanke）：从信息论与高维概率出发，讲授集中不等式、高维几何与随机投影、谱图理论、随机图模型、压缩感知及统计学习的信息论基本极限。 |
| `CS-433` | **Machine Learning** | 8 ECTS | 秋季 | **全校规模最大的旗舰 ML 硬课**（Martin Jaggi / Nicolas Flammarion）：覆盖从回归/正则化、SVM、核方法、优化算法到深度神经网络、EM/聚类、推荐系统；包含两个极重磅项目（手写底层 ML 库 + 与全校科研实验室对接的真实科研数据挑战赛）。 |
| `CS-401` | **Applied Data Analysis (ADA)** | 8 ECTS | 秋季 | Robert West 主讲的王牌实战数据科学课：大规模真实脏数据采集与清洗、观察性数据中的因果推断（倾向得分匹配、工具变量、断点回归）、网络与文本分析、统计陷阱辨析与交互式数据叙事项目。 |
| `MATH-413` | **Statistics for Data Science** | 6 ECTS | 秋季 | Anthony Davison 等统计大师主讲：似然推断理论、广义线性模型（GLM）、高维假设检验与多重检验控制（FDR）、非参数与重抽样方法、贝叶斯推断基础及统计诊断。 |
| `CS-439` | **Optimization for Machine Learning** | 8 ECTS | 春季 | 面向现代大规模机器学习的连续优化专修：一阶凸优化收敛率严格证明、随机梯度与方差缩减算法、自适应梯度（Adam 等理论分析）、分布式与联邦优化（Federated Optimization）、非凸鞍点逃逸动力学。 |
| `CS-450` | **Advanced Algorithms**（或 *Algorithms II*） | 8 ECTS | 秋季 | 线性规划与对偶、近似算法、随机化哈希与流处理（Sketching/Streaming）、在线学习与乘性权重更新（Multiplicative Weights）、次模优化（Submodular Optimization）。 |
| `CS-460` | **Systems for Data Management and Data Science** | 8 ECTS | 春季 | 数据密集型系统全栈设计：现代分析型数据库引擎、分布式数据流与批处理系统架构、面向机器学习的数据流水线与大规模系统性能调优。 |
| `COM-402` | **Information Security and Privacy** | 8 ECTS | 秋季 | 数据科学中的系统安全与隐私保护：密码学原语、差分隐私（Differential Privacy）、匿名化攻击与防御、联邦学习安全与隐私计算系统。 |
| `CS-552` | **Modern Natural Language Processing** | 8 ECTS | 春季 | 近年来升级纳入核心池的高阶重课（Antoine Bosselut 等）：Transformer 与现代预训练大模型架构、对齐技术（RLHF/DPO）、检索增强生成（RAG）、多语言与推理评估。 |

#### （2）Group 2: Optional Courses（专业选修课精选，按知识板块归类，至少 40 ECTS）

| 知识模块分类 | 官方课号 | 官方课程名称 | 学分 | 核心内容提要 |
| :--- | :--- | :--- | :---: | :--- |
| **统计计算与机器学习理论** | `MATH-412` | **Statistical Machine Learning** | 5 ECTS | 从纯数理统计视角推导非参数回归、核方法、树集成（RF/Boosting）与高维惩罚估计。 |
| **统计建模与模拟** | `MATH-408` | **Regression Methods** | 5 ECTS | 线性与广义线性模型诊断、稳健回归（Robust Regression）、混合效应模型、平滑样条与 GAM。 |
| **随机模拟与贝叶斯计算** | `MATH-414` | **Stochastic Simulation** | 5 ECTS | 蒙特卡洛、拟蒙特卡洛（Quasi-Monte Carlo）、方差缩减技术与 MCMC 采样收敛性分析。 |
| **统计计算环境** | `MATH-517` | **Statistical Computation and Visualization** | 5 ECTS | 现代统计计算工作流、Bootstrap/Jackknife、EM 算法数值实现与高级贝叶斯 MCMC 实战。 |
| **数据数学与连续优化** | `EE-556` | **Mathematics of Data: From Theory to Computation** | 6 ECTS | Volkan Cevher 实验室名课：凸分析、近端分裂算子（Proximal Splitting）、随机一阶/二阶优化在大规模高维逆问题与深度学习中的计算-统计权衡（Time-Data Tradeoffs）。 |
| **图数据科学与网络信号** | `EE-558` | **A Network Tour of Data Science** | 6 ECTS | 图信号处理（Graph Signal Processing）、谱图理论、网络社区发现与图神经网络（GNNs）。 |
| **深度学习与视觉智能** | `EE-559` | **Deep Learning** | 6 ECTS | 深度生成与判别架构全景（François Fleuret 经典 PyTorch 底层教学传统）：CNN、Transformer、GNN、扩散模型（Diffusion）与训练动力学。 |
| **计算机视觉与多模态** | `CS-503` | **Visual Intelligence** | 6–8 ECTS | 视觉表征学习、三维几何感知、多模态与具身视觉智能（Amir Zamir 等）。 |
| **数据库内核与可视化** | `CS-422` | **Database Systems** | 8 ECTS | Anastasia Ailamaki 团队系统硬课：现代存储硬件上的列存布局、查询优化器与高并发分析引擎实现。 |
| **交互式数据可视化** | `COM-480` | **Data Visualization** | 6 ECTS | 视觉感知认知原理与基于现代 Web 技术栈（D3.js / HTML / JS）的复杂高维数据交互式可视化工程。 |

---

## 四、 与北美数据科学培养模式的异同点及结构亮点深度点评

将瑞士联邦理工双雄（ETH Zürich & EPFL）的数据科学培养方案与北美标杆（如 UC Berkeley Data Science、CMU、Stanford、NYU CDS）进行横向对标，可以提炼出五大极具借鉴价值的课程设计洞察：

### 1. 本硕分工截然不同：“厚底座、晚分化” vs “早介入、宽口径”
- **北美模式**：倾向于从本科大一就开设低门槛导论课（如 Berkeley `DATA 8`），用 Python 和重抽样仿真绕过微积分先建立数据直觉，随后逐层补齐线性代数、概率与计算机系统，适合通识普及与多专业双学位。
- **ETH / EPFL 模式**：坚决拒绝在数理底座尚未夯实前谈论“Data Science”。它们默认进入该项目的学生**已经完成了 30 ECTS 大学数学 + 30 ECTS 核心计算机科学**。因此硕士第一学期的核心课直接从**集中不等式、测度论统计、凸优化收敛率证明、数据库硬件执行引擎**起跳，单门课深度往往相当于北美顶尖名校 PhD Qualifying Course（博士资格考核心课）的水准。

### 2. “连续最优化（Continuous & Convex Optimization）”被抬升至前所未有的战略高度
在许多普通高校的 DS 课表中，“最优化”只是机器学习课里顺带讲两节课梯度下降的附庸；而在瑞士双雄：
- **ETH** 直接把 **10 ECTS 的 `261-5110-00L Optimization for Data Science`** 列入必修核心池（另有数学系 `401-3904-00L Convex Optimization`）；
- **EPFL** 直接把 **8 ECTS 的 `CS-439 Optimization for Machine Learning`** 列入 Group 1 核心课池，并在电子系配套了 **`EE-556 Mathematics of Data: From Theory to Computation`**。
- **自学启示**：现代机器学习与大模型训练的本质就是高维随机非凸/凸优化。不通晓对偶理论、近端算子、一阶加速收敛界、方差缩减与鞍点动力学，就永远只能停留在“调学习率炼丹”的表层。

### 3. 浓郁的“信息论与信号处理（Information Theory & Signal Processing）”第三极基因
北美大多数 DS 项目是 **CS + Statistics** 的二元联姻；而 ETH（引入 `D-ITET`）和 EPFL（依托 `IC-COM` 通信系统与 `STI-EE` 电子工程）构建了 **CS + Math/Stats + Information Theory/EE** 的三元稳固结构：
- ETH 的 `Mathematics of Information` (`227-0434-00L`) / `Information Theory I & II` 与 EPFL 的 `Foundations of Data Science` (`COM-406`) / `A Network Tour of Data Science` (`EE-558`)，将**香农信息论下界、率失真理论、压缩感知、图信号处理与随机矩阵谱理论**注入数据科学核心。这使学生能够从“统计估计与学习的物理/信息极限（Minimax Lower Bounds）”高度审视任何算法的天花板。

### 4. 系统工程与理论算法并重：绝不允许“重模型、轻系统”
- ETH 强制要求所有 DS 学生必须在 `Data Management and Processing` 支柱修满 **至少 16 ECTS**（即至少啃下 `Big Data`、`Data Management Systems`、`Optimization` 或 `Algorithmic Foundations` 中的两门重课）。
- EPFL 核心课池同时坐镇 `CS-460 Systems for Data Management and Data Science`、`CS-450 Advanced Algorithms` 与 `COM-402 Information Security and Privacy`，选修池更有 `CS-422 Database Systems`（8 ECTS）。这种对底层列存数据库、分布式执行引擎与流算法的硬核要求，保证了毕业生兼具 Research Scientist 的数学推演力与 Staff Data/ML Engineer 的系统架构力。

### 5. “有约束的领域深潜”与“全流程实战闭环”
- ETH 没有让学生在选修课里东拼西凑水学分，而是通过 **Interdisciplinary Electives 锁定单一领域（至少 2 门课、8 ECTS）** + **10 ECTS 的 Data Science Lab**，逼迫学生真正听懂生物学家、气候学家或量化金融学者的领域语言。
- EPFL 则通过 **CS-401 Applied Data Analysis（强调因果推断与真实脏数据）** + **12 ECTS 实验室学期科研（Semester Project）** + **强制企业实习（Mandatory Internship）** + **30 ECTS 毕业课题**，将学术科研与工业界工程落地无缝咬合。

---

## 五、 官方参考资料与溯源线索

1. **ETH Zürich 官方主站与法规文档**：
   - Master in Data Science 官方主页（D-INFK）：<https://inf.ethz.ch/studies/master/master-data-science.html>
   - 官方培养方案文档库（含 *Studienreglement 2023 für den Master-Studiengang Data Science*、*Study Guide*、*Interdisciplinary Electives List*）：<https://inf.ethz.ch/studies/master/master-data-science/documents.html>
   - ETH Zürich 官方课程目录检索系统（VVZ - Vorlesungsverzeichnis）：<https://www.vvz.ethz.ch>
   - ETH Data Science Lab（D-INFK & ETH AI Center）：<https://dslab.ethz.ch> / VVZ 课号 `263-3300-00L`
2. **EPFL 官方主站与课表系统**：
   - Master of Science in Data Science 项目官方介绍：<https://www.epfl.ch/education/master/programs/en/data-science/>
   - EPFL 官方培养计划与学分矩阵（Official Study Plan - Master in Data Science）：<https://edu.epfl.ch/studyplan/en/master/data-science>
   - EPFL 官方课程手册（Coursebook，可按 `COM-406`, `CS-433`, `CS-401`, `MATH-413`, `CS-439`, `CS-460`, `EE-556`, `EE-559` 等课号直接检索大纲）：<https://edu.epfl.ch/coursebook/en/>
