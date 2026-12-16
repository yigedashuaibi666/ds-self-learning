# 美东四校数据科学培养方案（NYU · Columbia · Harvard · Cornell）

> **覆盖院校与学位**：NYU `B.A. in Data Science`（`Pool A`）｜ Columbia `B.A. in Data Science`（`Pool A`）｜ Harvard `Statistics (Data Science Track)` & SEAS `S.M.`（`Pool B`）｜ Cornell `Bowers CIS` / `ORIE` 多轨与 `Data Science Minor`（`Pool B`）  
> **核对基准**：NYU 官方 Bulletin 本地快照及各校现行官方本科/硕士目录（2026-12 复核）  
> **官方直达**：
>
> - **NYU**：[CDS 本科主页](https://cds.nyu.edu/undergraduate-program/) ｜ [CAS Bulletin 官方课表](https://bulletins.nyu.edu/undergraduate/arts-science/programs/data-science-ba/) ｜ [本地网页快照](./official_catalogs_html/NYU_BA_Data_Science_Bulletin.html)
> - **Columbia**：[统计系 DS 主修主页](https://stat.columbia.edu/undergraduate-programs/major-in-data-science/) ｜ [Columbia Bulletin](https://bulletin.columbia.edu/columbia-college/departments-instruction/statistics/#requirementstext)
> - **Harvard**：[本科统计 DS 方向](https://statistics.fas.harvard.edu/data-science) ｜ [SEAS S.M. in Data Science](https://seas.harvard.edu/applied-computation/graduate-programs/masters-data-science)
> - **Cornell**：[Statistical Science](https://stat.cornell.edu/academics/undergraduate) ｜ [Data Science Minor](https://stat.cornell.edu/data-science-minor) ｜ [Information Science & ISST](https://infosci.cornell.edu/undergraduate) ｜ [Courses of Study](https://courses.cornell.edu/)

---

## 一、 区域脉络与四校横向对比

与西海岸 [UC Berkeley](./UC-Berkeley.md) 建起独立本科学院（CDSS）不同，美国东海岸四所代表高校在数据科学建制上走出了四种清晰分化的组织形态：NYU 早在 2013 年即设立全校级独立中心（CDS），并开发了独立的 `DS-UA` 本科主干链；Columbia 沿用文理与工程双系合流传统，将原有的 CS–Statistics 联合主修直接升级为对称的 18 门课方案；Harvard 在本科阶段保留统计学主修归属，而在硕士阶段通过 SEAS 与统计系联办补齐计算系统与软件工程训练；Cornell 则借助 Bowers CIS 将计算机、统计与信息科学整合在同一学院内，并与工程学院的运筹学系（ORIE）形成多轨互补。

| 高校与代表学位 | 主导院系 | 核心培养特色 | 对自学者最有价值的环节 |
| :--- | :--- | :--- | :--- |
| **NYU**<br>`B.A. in Data Science` | 数据科学中心（CDS）联合文理学院（CAS）与 Courant 研究所 | 4 门固定 `DS-UA` 主干 + 1 门高阶选修；全员必修因果推断与技术化算法治理，单主修强制配 16 学分 CAS Minor | `DS-UA 201`（因果推断）与 `DS-UA 202`（含代码实验的公平性/隐私/可解释性审计） |
| **Columbia**<br>`B.A. in Data Science` | 文理学院统计系 + 工程学院（SEAS）计算机科学系（50:50） | 不设简化版过渡课，双系对称要求 8 门本研合上核心与 5 门高阶选修（共 18 门课） | 完整保留概率论、数理统计、线性回归与数据结构、离散数学、算法分析的双重理论门槛 |
| **Harvard**<br>本科 `Stat (DS Track)` / 硕士 `S.M. in DS` | FAS 统计系 + 工程与应用科学学院（SEAS / IACS） | 本科锚定概率、推断与线性模型三门核心课；硕士强化随机计算优化、科研软件工程与医疗/企业 Capstone | [Stat 110](../概率论/Stat110.md) 概率直觉训练、[AC 207](../软件工程/Data-SWE-Reproducibility.md) 数据科学软件工程与 `AM 207` 随机模拟优化 |
| **Cornell**<br>`Stat` / `InfoSci (DS)` / `ISST & ORIE` | Bowers CIS（CS + 统计 + 信息三系同院）+ 工程学院 ORIE | 按统计科学、以人为中心的信息科学、工程运筹与脏数据建模三条并行本科路径分工培养 | `ORIE 3741`（大规模异构缺失脏数据建模）、`ORIE 3120/3300`（运筹规划求解器）与 `INFO 3300`（交互可视化） |

---

## 二、 四校培养方案详单

切换下方选项卡查看各校的学科沿革、官方原始模块、真实课号与站内对应课程：

=== "NYU (CDS)"

    **学科沿革与定位**

    纽约大学 **Center for Data Science (CDS)** 创立于 2013 年，由图灵奖得主 Yann LeCun 牵头组建，与 [UC Berkeley](./UC-Berkeley.md) BIDS、[UW](./UMich-UW-Waterloo.md) eScience 同属早期由 Moore-Sloan 基金会资助的美国三所数据科学跨学科中心。2019 年，NYU CDS 联合文理学院（CAS）及库朗数学科学研究所（Courant Institute）正式推出本科 **B.A. in Data Science**。

    与仅靠外系拼课的方案不同，NYU 一方面自主设计了 `DS-UA` 纵向核心序列，另一方面把“因果推断”和“负责任的数据科学”确立为全员必修课，同时要求单主修学生必须完成一个 16 学分的 CAS 辅修（Minor，双主修或联合主修免除），以此保证跨领域问题意识。此外，CDS 还提供 *Computer and Data Science* 及 *Data Science and Mathematics* 两个联合主修学位。

    **官方模块架构（单主修 14 门 4 学分课 / 56 学分 + 16 学分 CAS Minor）**

    | 官方原始模块分类（NYU CAS Bulletin） | 修读门数与学分 | 官方课程要求 |
    | :--- | :--- | :--- |
    | **1. Data Science Courses（`DS-UA` 固定必修）** | **4 门**（16 学分） | `DS-UA 111`（申报门槛课，须 $\ge$ C）→ `DS-UA 112` → `DS-UA 201` + `DS-UA 202` |
    | **2. Computer Science Courses (Courant CS)** | **4 门**（16 学分，全必修） | `CSCI-UA 101` (*Intro to Computer Science*) → `CSCI-UA 102` (*Data Structures*) → `CSCI-UA 473` (*Fundamentals of Machine Learning*) + `CSCI-UA 479` (*Data Management and Analysis*) |
    | **3. Mathematics Courses (Courant Math)** | **5 门**（20 学分） | `MATH-UA 121` (*Calculus I*，或 `131` *Math for Econ I*) + `MATH-UA 122` (*Calculus II*，或 `132`) + `MATH-UA 123` (*Calculus III*，或 `133`) + `MATH-UA 140` (*Linear Algebra*，或荣誉版 `148`) + `MATH-UA 185` (*Probability & Statistics*；偏数学理论方向可按高阶替代路径修读 `MATH-UA 235` 或 `MATH-UA 233` + `MATH-UA 234`) |
    | **4. Advanced Elective Requirement（高阶选修）** | **1 门**（4 学分，三选一） | 从 `DS-UA 205` (*Machine Learning for Climate Change*)、`DS-UA 301` (*Advanced Topics in Data Science*)、`DS-UA 302` (*Natural Language Processing*) 中选修 1 门 |
    | **5. CAS Minor Requirements（强制辅修）** | **16 学分**（单主修适用） | 单主修学生须完成任意一个 CAS 官方 Minor（Public Health 为唯一获准的非 CAS Minor，双主修或联合主修免除；最多允许 2 门课在主修与另一主修/辅修间重复计分） |

    **`DS-UA` 核心课与高阶选修详单及站内映射**

    | 课号 | 英文原名 | 中文译名 | 核心教学内容与站内对应课程 |
    | :--- | :--- | :--- | :--- |
    | `DS-UA 111` | Principles of Data Science I *(原 Data Science for Everyone)* | 数据科学原理 I | 零基础友好的 Python 统计与数据思维入门：清洗摘要、可视化探索、概率直觉、假设检验、回归初探与隐私伦理导引（站内对应：[UCB Data 8](../数据科学导论/Data8.md)） |
    | `DS-UA 112` | Principles of Data Science II *(原 Intro to Data Science)* | 数据科学原理 II | 衔接微积分与线性代数的建模方法：损失函数与梯度下降、多元回归与正则化、分类评估（ROC/AUC/PR）、聚类降维与交叉验证（站内对应：[UCB Data 100](../数据科学导论/Data100.md)） |
    | `DS-UA 201` | Causal Inference | 因果推断 | 本科全员必修因果专课：潜在结果框架（Rubin Causal Model）与结构因果图（Pearl DAGs）、随机对照试验、倾向得分匹配、工具变量（IV）、断点回归（RDD）与双重差分（DiD）（站内对应：[因果推断](../因果推断与实验设计/Causal-Inference.md) / [UCB Data 102](../统计决策与运筹/Data102.md)） |
    | `DS-UA 202` | Responsible Data Science | 负责任的数据科学 | 由 Julia Stoyanovich 主创的带编程实验算法审计课：形式化公平性指标及其数学不可能定理、数据生命周期偏见溯源、差分隐私与匿名化攻防、可解释性（LIME/SHAP）及 AI 合规工程 |
    | `DS-UA 205` / `301` / `302`<br>*(高阶选修三选一)* | ML for Climate Change / Advanced Topics in DS / Natural Language Processing | 气候变化机器学习 / 数据科学高级专题 / 自然语言处理 | 高年级定向选修：`301` 按学期轮换深度学习、医疗健康预测建模或大规模分布式实践；`302` 聚焦现代自然语言处理（站内对应：[Stanford CS224N](../自然语言处理与大模型/CS224N.md)）；`205` 面向气候建模应用 |

    *补充映射*：Courant CS 序列中的 `CSCI-UA 102`、`473`、`479` 可分别对照站内 [UCB CS61B](../数据结构与算法/CS61B.md)、[UCB CS189](../机器学习/CS189.md) 与 [UCB Data 101](../数据工程与集成/Data101.md)。

=== "Columbia"

    **学科沿革与定位**

    哥伦比亚大学面向 Columbia College 与 General Studies 本科生开设的 **B.A. in Data Science**，由原先历史较久的 **Computer Science – Statistics（计算机科学-统计学联合主修）** 正式升级更名而来，由文理学院统计系（Department of Statistics）与傅氏基金工程与应用科学学院（SEAS）计算机科学系按对等比例联合管理。

    与 NYU 或 [UC Berkeley](./UC-Berkeley.md) 新设大量面向数据科学本科的定制课不同，哥大采取的是传统的双系正统合流路径：不设简化版数学或编程替代课，要求学生直接修完统计系 4000 级本研合上核心与 CS 系的数据结构、离散数学及算法分析主干，同时将人文通识与伦理视野留给哥大传统的 Core Curriculum。

    **官方原始模块划分与 18 门课完整清单**

    哥大官方 Bulletin 将方案划分为 **Prerequisites（5 门先修）+ Core Requirements（8 门双系对称核心，Stat 与 CS 各 4 门）+ Electives（5 门双系高阶选修，Stat 2 门 + CS 3 门）= 共 18 门课**：

    | 官方原始板块 | 子模块 | 门数 | 官方指定课号与教学内容 |
    | :--- | :--- | :---: | :--- |
    | **1. Prerequisites**<br>（数理统计先修层） | Calculus & Linear Algebra | 4 门 | `MATH UN1101` (Calc I) + `MATH UN1102` (Calc II) + `MATH UN1201` (Calc III，多元微积分) + `MATH UN2010` (*Linear Algebra*) 或 `APMA E2101` (*Intro to Applied Mathematics*)；亦可用荣誉数学序列 `MATH UN1207` + `UN1208` 替代 |
    | | Introductory Statistics | 1 门 | `STAT UN1001` / `STAT UN1101` / `STAT UN1201` (*Calculus-Based Introduction to Statistics*，推荐微积分版) |
    | **2. Core Requirements**<br>（双系对称核心，共 8 门） | **Statistics Core** | 4 门 | 1. `STAT GU4203` (*Probability Theory*，本研合上概率论)<br>2. `STAT GU4204` (*Statistical Inference*，本研合上数理统计推断)<br>3. `STAT GU4205` (*Linear Regression Models*，矩阵线性回归)<br>4. 机器学习（二选一）：`STAT GU4241` (*Statistical Machine Learning*) 或 `COMS W4771` (*Machine Learning*) |
    | | **Computer Science Core** | 4 门 | 1. `COMS W1004` (*Intro to CS and Programming in Java*，或 Python 工程版 `ENGI E1006` / 荣誉版 `W1007`)<br>2. `COMS W3134` (*Data Structures in Java*，或 `W3136` / 荣誉版 `W3137`)<br>3. `COMS W3203` (*Discrete Mathematics*，离散数学与图论证明)<br>4. `CSOR W4231` (*Analysis of Algorithms I*，CS 与运筹系合开的高阶算法分析) |
    | **3. Electives**<br>（双系高阶选修，共 5 门） | **Statistics Electives** | 选 2 门 | `STAT W3106` (*Applied Data Mining*)、`STAT GU4206` (*Statistical Computing and Intro to Data Science*)、`STAT GU4224` (*Bayesian Statistics*，承袭 Andrew Gelman 所在系的贝叶斯传统)、`STAT GU4242` (*Advanced Machine Learning*)、`STAT GU4243` (*Applied Data Science*) |
    | | **Computer Science Electives** | 选 3 门 | `COMS W4111` (*Intro to Databases*)、`COMS W4130` (*Principles and Practice of Parallel Programming*)、`COMS W3261` (*CS Theory*) / `COMS W4236` (*Computational Complexity*)、`COMS W4252` (*Intro to Computational Learning Theory*，PAC/VC 理论)、任意 `COMS W47xx` AI/NLP/CV 高阶课（不含已作核心的 `W4771`） |

    **站内课程映射**

    * 数学与统计核心：[MIT 18.01/18.02](../数学基础/MIT-Calculus.md) & [MIT 18.06](../数学基础/MIT1806.md) → [Harvard Stat 110](../概率论/Stat110.md) → [MIT 18.650](../数理统计/MIT18650.md) + [CMU 36-402](../回归与统计建模/CMU36401-402.md) + [统计计算](../统计计算与模拟/index.md) + [Aalto BDA3](../贝叶斯统计/Aalto-BDA3.md)。
    * 计算机与建模核心：[UCB CS61B](../数据结构与算法/CS61B.md) + [UCB CS70](../数据结构与算法/CS70.md) → [UCB CS170](../数据结构与算法/CS170-BigDataAlgo.md) + [UCB CS186](../数据库系统/CS186.md) + [ISLP](../机器学习/ISLP.md) / [Stanford CS229](../机器学习/CS229.md)。

=== "Harvard"

    **学科沿革与定位**

    哈佛大学在本科阶段保持传统学科分类，未单设名为“Data Science”的本科主修（Concentration），而是由文理学院统计系（FAS Department of Statistics）开设 **Statistics Concentration — Data Science Track**，并与工程与应用科学学院（SEAS）的计算机和应用数学系共享课程。在研究生层面，SEAS（依托应用计算科学研究所 IACS）与统计系联合开设 **Master of Science (S.M.) in Data Science**，将统计推断、随机计算优化、科研软件工程与外部真实课题整合进同一体系。

    **本科：Statistics Concentration — Data Science Track（12 门课架构）**

    | 官方模块层级 | 门数 | 核心课号、教学重点与站内映射 |
    | :--- | :---: | :--- |
    | **1. Foundational Mathematics** | 2–3 门 | 多元微积分 `MATH 21a`（或 `AM 21a`）+ 线性代数 `MATH 21b`（或证明强化版 `MATH 22a` / 应用数学版 `AM 22a`）（站内对应：[MIT 18.01/18.02](../数学基础/MIT-Calculus.md)、[MIT 18.06](../数学基础/MIT1806.md)） |
    | **2. Core Statistical Theory** | **3 门**（全赛道必修） | • [STAT 110](../概率论/Stat110.md) (*Introduction to Probability*)：Joe Blitzstein 主讲的公开概率课，以组合直觉（Story Proofs）、条件思维与马尔可夫链见长<br>• `STAT 111` (*Introduction to Statistical Inference*)：频率学派与贝叶斯推断、似然原理、充分统计量、假设检验与渐近理论（站内对应：[MIT 18.650](../数理统计/MIT18650.md)）<br>• `STAT 139` (*Introduction to Linear Models*)：矩阵多元回归、混合效应模型、ANOVA 与惩罚回归（站内对应：[Stanford STATS 191](../回归与统计建模/STATS191.md)） |
    | **3. Computational Foundations** | 1–2 门 | `CS 50` (*Intro to Computer Science*，Python 入门可参考站内 [Harvard CS50P](../编程入门/CS50P.md)) + `CS 51` (*Abstraction and Design in Computation*) / 系统编程 `CS 61` / [AC 207](../软件工程/Data-SWE-Reproducibility.md) / 统计计算 `STAT 221` |
    | **4. Data Science Core Sequence** | **1–2 门** | • `CS 109a` / `STAT 121a` / `AC 209a` (*Data Science 1*)：Python 数据采集、EDA、回归、分类、树集成与神经网络基础<br>• `CS 109b` / `STAT 121b` / `AC 209b` (*Data Science 2*)：平滑样条与 GAM、贝叶斯建模、CNN/Transformer 深度学习、无监督聚类与生成模型 |
    | **5. Advanced Stat, ML & Quantitative Electives** | 3–4 门 | 补足 12 门主修课，代表课包括 `CS 181` (*Machine Learning*)、`STAT 171` (*Intro to Stochastic Processes*)、`STAT 186` (*Causal Inference*，承袭 Donald Rubin 潜在结果框架，站内对应 [因果推断](../因果推断与实验设计/Causal-Inference.md))、`STAT 149` (*Generalized Linear Models*) |

    **硕士：SEAS S.M. in Data Science（3–4 学期，48 学分 / 12 门课）**

    1. **Technical Core（4 门技术核心）**

        * `AC 209a` (*Data Science 1*) + `AC 209b` (*Data Science 2*)（若本科已修可替换为 `CS 181` / `CS 281` 高级机器学习或 `STAT 211` 统计推断）；
        * `AM 207` (*Advanced Scientific Computing: Stochastic Methods for Data Analysis, Inference and Optimization*)：整合 MCMC 采样、变分推断（VI）、随机梯度优化与贝叶斯深度学习；
        * [AC 207](../软件工程/Data-SWE-Reproducibility.md) (*Systems Development for Computational Science*)：专门补齐科研与数据从业者的软件工程短板，涵盖 Git 协作、单元测试、CI/CD、Python 包架构设计、数据库与容器化部署。

    2. **Critical Thinking & Ethics（1 门必修）**

        * `AC 221` (*Critical Thinking in Data Science*)：分析数据采集的认识论局限、司法/医疗/金融算法公平性审计、隐私法规与可复现性问题。

    3. **Capstone Project or Master's Thesis（1–3 门）**

        * `AC 297r` (*Data Science Capstone Research Project Course*)：与医院、金融机构或科技企业结对完成真实课题（或选修 `AC 298r` 研讨 + `AC 302` 独立硕士学位论文）。

    4. **System & Domain Electives（5–6 门选修）**

        * 须覆盖计算机系统层，代表课包括 `CS 165` (*Data Systems*，数据存储内核，站内对应 [CMU 15-445](../数据库系统/CMU15445.md))、`CS 205` (*High Performance Computing for Science and Engineering*，GPU/MPI 并行计算)、`AC 215` (*Advanced Practical Data Science / MLOps*，站内对应 [Full Stack DL & MLOps](../机器学习系统/FSDL.md))，以及高阶统计与 AI 选修。

=== "Cornell"

    **学科沿革与定位**

    康奈尔大学早在 1999 年便打破传统院系边界设立计算与信息科学学部，随后升格为 **Ann S. Bowers College of Computing and Information Science (Bowers CIS)**，将计算机科学系（CS）、统计与数据科学系（`STSCI`）与信息科学系（`INFO`）置于同一学院下。与此同时，康奈尔工程学院拥有实力雄厚的 **运筹学与信息工程系（ORIE）**。这种院系格局使康奈尔没有把数据科学压缩成单一课表，而是形成统计科学、信息科学与工程运筹三条并行本科出口。

    **三大本科数据科学路径与核心课号对照**

    | 路径名称与归属 | 官方核心模块划分 | 标志性必修与核心课号 | 学科侧重与站内映射 |
    | :--- | :--- | :--- | :--- |
    | **路径 A：Statistical Science (`B.A.`) / Biometry & Statistics (`B.S.`)**<br>*(Bowers CIS 统计与数据科学系，分别授予文理 / 农生学院学位)* | 1. 数学与编程先修（微积分 I–III、线代 `MATH 2210/2940`、编程 `CS 1110/2110`）<br>2. 概率、线性模型与统计计算三核心<br>3. 5 门高阶统计与 DS 选修（至少 3 门 `STSCI`） | • `STSCI 2100/2200`（导论统计）<br>• `STSCI 3080` (*Probability Models and Inference*，或 `MATH 4710` / `ORIE 3500`)<br>• `STSCI 4030` (*Linear Models with Matrices*)<br>• `STSCI 4520` (*Statistical Computing*)<br>• 高阶选修：`STSCI 4740` (*Data Mining and ML*)、`STSCI 4780` (*Bayesian Data Analysis*)、`CS 4780` (*Intro to ML*，Kilian Weinberger 讲授) | 侧重正统数理统计、矩阵回归、计算统计与贝叶斯推断（站内对应：[统计计算](../统计计算与模拟/index.md)、[CMU 36-402](../回归与统计建模/CMU36401-402.md)、[Aalto BDA3](../贝叶斯统计/Aalto-BDA3.md)） |
    | **路径 B：Information Science (`B.A. / B.S.`) — Data Science Concentration**<br>*(Bowers CIS 信息科学系)* | 1. 信息科学五大核心（编程、统计、信息伦理与法律、人机交互设计、社会与网络）<br>2. Data Science Concentration 四个子组（数据分析、沟通可视化、大数据系统、伦理） | • `INFO 2950` (*Intro to Data Science*，或数学强化版 `INFO 2951`)<br>• `INFO 3300` (*Data-Driven Web Applications*，D3.js 交互可视化) / `INFO 4310`<br>• `CS 4780` / `STSCI 3740` / `INFO 3350` (*Text Mining for History and Literature*)<br>• `INFO 1260` (*Choices and Consequences in Computing*) / `INFO 4240` (*Designing Technology for Social Impact*) | 侧重以人为中心的数据科学，融合文本挖掘、Web 交互可视化、社交网络与技术伦理（站内对应：[UW CSE 442](../数据可视化/UWCSE442.md)、[MIT 6.C85 / 6.859](../数据可视化/MIT6859.md)、[复杂网络科学](../图数据科学与网络分析/Network-Science.md)） |
    | **路径 C：ISST (`B.S.`) & `ORIE` 交叉课群**<br>*(Cornell Engineering × Bowers CIS × ORIE 联合)* | 1. 工程数学（`MATH 1910/1920/2940`）+ CS 面向对象与数据结构（`CS 2110`）<br>2. ORIE 工程概率与随机系统核心<br>3. 运筹优化、机器学习与脏数据建模 | • `ENGRD 2700` (*Engineering Probability and Statistics*)<br>• `ORIE 3500` (*Engineering Probability and Statistics II*，马尔可夫链与随机过程)<br>• `ORIE 3120` (*Practical Tools for OR, ML and DS*：SQL、可视化、线性/整数规划求解器与预测流水线)<br>• `ORIE 3741` (*Learning with Big Messy Data*，大规模异构缺失脏数据矩阵补全与现代学习，Madeleine Udell 创立)<br>• `ORIE 4740` (*Statistical Data Mining I*) + `ORIE 3300` (*Optimization I*) | 侧重随机运筹、数学规划决策与真实工业级脏数据建模（站内对应：[MIT 15.053（对标 MS&E 111）](../统计决策与运筹/MSE111-15053.md)、[随机过程与信息论](../概率论/Stochastic-Information.md)） |

---

## 三、 对自学者的参考与取舍

* **值得借鉴的模块与衔接**
    * **把因果识别与算法治理纳入核心视野**：NYU 将 `DS-UA 201`（因果推断）与带编程审计实验的 `DS-UA 202`（公平性、差分隐私与可解释性）设为全体本科生必修，有助于跳出“只做清洗与分类预测”的窄视角。自学时可在完成 [UCB Data 100](../数据科学导论/Data100.md) 与数理统计后，跟进 [因果推断](../因果推断与实验设计/Causal-Inference.md) 与 [UCB Data 102](../统计决策与运筹/Data102.md)。
    * **补齐科研与数据项目的软件工程规范**：Harvard 硕士阶段把 [AC 207](../软件工程/Data-SWE-Reproducibility.md) 与 `AM 207` 并列为技术核心，指出了自学者常见短板——会写探索性 Notebook 并不等于能交付可测试、可复现的数据代码库。
    * **直面缺失异构脏数据与决策求解**：Cornell 的 `ORIE 3741` 与 `ORIE 3120/3300` 提醒学习者，现实数据集普遍存在缺失、混杂与非标准格式，将矩阵补全、预测模型与 [运筹优化求解](../统计决策与运筹/MSE111-15053.md) 串联起来，才能更贴近实际决策场景。
* **自学时的裁剪与平衡**
    * **不必机械照搬双主修或完整辅修学分**：NYU 单主修强制绑定一个完整 CAS Minor，Columbia 的 18 门课则几乎不设原生数据工程与领域衔接课。自学者在时间有限时，可参照 [UC Berkeley](./UC-Berkeley.md) 的 3 门课 Domain Emphasis 思路选定 1 个垂直领域（如 [计算社科](../领域数据科学/MIT14310x.md)、[量化金融](../领域数据科学/MIT18S096.md) 或 [计算生物学](../领域数据科学/CompBio.md)），并参考 [DS 学习规划](../DS学习规划.md) 按需组合各校公开课。
