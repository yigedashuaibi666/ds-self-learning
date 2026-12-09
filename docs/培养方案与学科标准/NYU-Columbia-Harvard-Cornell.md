# 美东四大顶尖重镇数据科学培养方案横向对比报告（NYU · Columbia · Harvard · Cornell）

> **调研范围**：纽约大学（NYU）、哥伦比亚大学（Columbia）、哈佛大学（Harvard）、康奈尔大学（Cornell）  
> **报告定位**：深度拆解美国东海岸四大研究型重镇与常春藤盟校在数据科学学科建制上的四种截然不同的制度路径——**独立数据科学中心原生派（NYU CDS）**、**CS+统计高度对称硬核联姻派（Columbia）**、**数理统计血统锚定+本研贯通派（Harvard）**、以及**大计算信息学院（CIS）与工程运筹（ORIE）多轨生态派（Cornell）**。  
> **官方溯源基准**：`bulletins.nyu.edu` / `cds.nyu.edu` · `bulletin.columbia.edu` · `statistics.fas.harvard.edu` / `seas.harvard.edu` · `cis.cornell.edu` / `courses.cornell.edu`

---

## 一、New York University (NYU) — B.A. in Data Science（Center for Data Science）

### 1.1 所属学院与建设背景（学科基因剖析）
纽约大学 **Center for Data Science (CDS，数据科学中心)** 创立于 **2013 年**，由深度学习三巨头之一、图灵奖得主 **Yann LeCun** 领衔创建，是**全球最早以“Data Science”独立命名的全校级跨学科学术实体之一**（与 UC Berkeley BIDS、UW eScience 并列为早期由 Moore-Sloan 基金会资助的美国三大数据科学重镇）。  
2019 年，NYU CDS 联合文理学院（CAS）及享誉世界的**库朗数学科学研究所（Courant Institute of Mathematical Sciences）**正式推出本科 **B.A. in Data Science**。其培养方案最大的创举是：**不仅自主研发了 `DS-UA` 原生课程主干链，更将“因果推断（Causal Inference）”与“负责任的数据科学（Responsible Data Science）”直接确立为全员 100% 强制必修课，并强制要求所有单主修学生必须搭配一个其他学科的辅修（Minor）或第二主修！**

### 1.2 官方原始模块划分与修读架构
在 NYU CAS Bulletin 中，**单主修 B.A. in Data Science** 共包含 **13 门核心课程（52 学分）+ 强制跨学科 CAS Minor / 第二主修要求**（此外还提供 18 门课的 *Computer and Data Science* 及 *Data Science and Mathematics* 两个联合主修学位）：

| 官方原始模块分类（NYU CAS Bulletin） | 修读门数 | 官方课程要求 |
| :--- | :--- | :--- |
| **1. Data Science Core (`DS-UA` 原生主干链)** | **5 门**（全必修） | **`DS-UA 111`** (*Principles of Data Science I*，申报专业门槛课，须 $\ge$ C) $\rightarrow$ **`DS-UA 112`** (*Principles of Data Science II*) $\rightarrow$ **`DS-UA 201`** (*Causal Inference*) + **`DS-UA 202`** (*Responsible Data Science*) $\rightarrow$ **`DS-UA 301`** (*Advanced Topics in Data Science*) |
| **2. Computer Science Requirements (Courant CS)** | **3–4 门** | **`CSCI-UA 101`** (*Intro to Computer Science*) $\rightarrow$ **`CSCI-UA 102`** (*Data Structures*) $\rightarrow$ 进阶机器学习与数据管理核心（如 **`CSCI-UA 473`** *Fundamentals of Machine Learning*、**`CSCI-UA 479`** *Data Management and Analysis* 或等位获批课） |
| **3. Mathematics Requirements (Courant Math)** | **4 门** | **`MATH-UA 121`** (*Calculus I*) + **`MATH-UA 122`** (*Calculus II*) + **`MATH-UA 140`** (*Linear Algebra*) + **`MATH-UA 235`** (*Probability and Statistics*；或拆分为高阶序列 `MATH-UA 233` *Theory of Probability* + `MATH-UA 234` *Mathematical Statistics*) |
| **4. Electives & Mandatory Second Major / Minor** | **选修 + 1 个完整辅修/双学位** | 补足 13 门主修课总学分要求，且**单主修学生必须在 CAS 任意其他文理学科（经济学、政治学、新闻学、心理学、生物学、语言学等）完成一个官方 Minor 或 Second Major**（最多允许 2 门课重复计分）。 |

### 1.3 NYU `DS-UA` 五大原生核心课详单

| 课号 | 英文原名 | 中文译名 | 核心教学内容与前沿价值 |
| :--- | :--- | :--- | :--- |
| **`DS-UA 111`** | Principles of Data Science I *(原 Data Science for Everyone)* | 数据科学原理 I | 零基础友好的 Python 统计与数据思维破冰课：数据清洗摘要、可视化探索、概率直觉、假设检验、回归预测初探及数据隐私伦理导引。 |
| **`DS-UA 112`** | Principles of Data Science II *(原 Intro to Data Science)* | 数据科学原理 II | 衔接微积分与线性代数的进阶方法课：损失函数与梯度下降优化、多元回归与正则化、分类器评价（ROC/AUC/PR）、聚类降维、交叉验证与特征工程流水线。 |
| **`DS-UA 201`** | Causal Inference | 因果推断 | **全美极罕见的本科全员必修因果专课**！系统讲授潜在结果框架（Rubin Causal Model）与结构因果图（Pearl DAGs）、随机对照试验设计、观测数据混淆控制（倾向得分匹配）、工具变量（IV）、断点回归（RDD）与双重差分（DiD）。 |
| **`DS-UA 202`** | Responsible Data Science | 负责任的数据科学 | **并非纯文科清谈课，而是带编程实验的算法审计技术课**（Julia Stoyanovich 主创）：形式化公平性指标及其数学不可能定理、数据生命周期偏见溯源、差分隐私（Differential Privacy）与匿名化攻防、黑盒模型可解释性（LIME/SHAP）及欧盟 AI 法案/GDPR 合规工程。 |
| **`DS-UA 301`** | Advanced Topics in Data Science | 数据科学高级专题 | 大四顶点专题课，按学期轮换深度学习（Yann LeCun 团队传统）、自然语言处理与大模型、医疗健康预测建模或大规模分布式数据科学实战。 |

---

## 二、Columbia University — B.A. in Data Science

### 2.1 所属学院与建设背景（学科基因剖析）
哥伦比亚大学的本科 **Major in Data Science**（授予 Columbia College / General Studies 本科生 B.A. 学位）由原历史悠久的 **Computer Science – Statistics（计算机科学-统计学联合主修）** 正式升级更名而来，由文理学院 **统计系（Department of Statistics）** 与傅氏基金工程与应用科学学院（SEAS）**计算机科学系（Department of Computer Science）** 50% : 50% 联合管辖。  
与伯克利或 NYU 大量新建原生 `DATA`/`DS` 课程不同，哥大代表了**“古典名校硬核双系正统合流模式”**——不搞任何简化版数学或减配版编程，直接要求学生把**哥大统计系 4000 级本研合上核心三剑客**与**哥大 CS 系全套数据结构+离散数学+算法分析核心四件套**全部硬啃下来！

### 2.2 官方原始模块划分与 18 门课完整清单
哥大官方 Bulletin 将培养方案严整地划分为 **Prerequisites（5 门先修）+ Core Requirements（8 门双系核心，Stat 与 CS 各 4 门）+ Electives（5 门双系高阶选修，Stat 2 门 + CS 3 门）= 共计 18 门课**：

| 官方原始板块 | 子模块 | 门数 | 官方指定课号与中英文名称 |
| :--- | :--- | :--- | :--- |
| **1. Prerequisites**<br>（数理统计先修层） | Calculus & Linear Algebra | 4 门 | • `MATH UN1101` Calculus I + `MATH UN1102` Calculus II + `MATH UN1201` Calculus III（多元微积分）<br>• `MATH UN2010` Linear Algebra 或 `APMA E2101` Intro to Applied Mathematics<br>*(注：亦可用荣誉数学序列 `MATH UN1207` + `UN1208` 替代)* |
| | Introductory Statistics | 1 门 | `STAT UN1001` / `STAT UN1101` / **`STAT UN1201`** (*Calculus-Based Introduction to Statistics*，强烈推荐微积分版) |
| **2. Core Requirements**<br>（双系对称核心层，共 8 门） | **Statistics Core** | **4 门** | 1. **`STAT GU4203`** (*Probability Theory*，本研合上概率论)<br>2. **`STAT GU4204`** (*Statistical Inference*，本研合上数理统计推断)<br>3. **`STAT GU4205`** (*Linear Regression Models*，矩阵线性回归建模)<br>4. **机器学习核心（二选一）**：**`STAT GU4241`** (*Statistical Machine Learning*) 或 **`COMS W4771`** (*Machine Learning*) |
| | **Computer Science Core** | **4 门** | 1. **`COMS W1004`** (*Intro to CS and Programming in Java*，或 Python 工程版 `ENGI E1006` / 荣誉版 `W1007`)<br>2. **`COMS W3134`** (*Data Structures in Java*，或 `W3136` / 荣誉版 `W3137`)<br>3. **`COMS W3203`** (*Discrete Mathematics*，离散数学与图论证明)<br>4. **`CSOR W4231`** (*Analysis of Algorithms I*，CS 与运筹系合开的高阶算法分析) |
| **3. Electives**<br>（双系高阶选修层，共 5 门） | **Statistics Electives** | **选 2 门** | • **`STAT W3106`** (*Applied Data Mining*)<br>• **`STAT GU4206`** (*Statistical Computing and Introduction to Data Science*，R/计算统计核心)<br>• **`STAT GU4224`** (*Bayesian Statistics*，Andrew Gelman 贝叶斯大本营风范)<br>• **`STAT GU4242`** (*Advanced Machine Learning*)<br>• **`STAT GU4243`** (*Applied Data Science*) |
| | **Computer Science Electives** | **选 3 门** | • **`COMS W4111`** (*Introduction to Databases*，关系数据库与 SQL 系统)<br>• **`COMS W4130`** (*Principles and Practice of Parallel Programming*，并行计算)<br>• **`COMS W3261`** (*CS Theory*) / **`COMS W4236`** (*Computational Complexity*)<br>• **`COMS W4252`** (*Introduction to Computational Learning Theory*，计算学习理论 PAC/VC)<br>• 任意 **`COMS W47xx`** 人工智能/NLP/计算机视觉高阶课（不含已作核心的 `W4771`） |

---

## 三、Harvard University — 本科 Statistics (Data Science Track) & SEAS S.M. in Data Science

### 3.1 所属学院与建设背景（学科基因剖析）
哈佛大学在本科阶段坚持古典博雅教育的学科纯粹性，没有单独拆出一个名为“Data Science”的本科 Concentration（主修专业），而是依托全美顶尖的 **文理学院统计系（FAS Department of Statistics）** 设立了官方 **Statistics Concentration — Data Science Track**（同时与 **SEAS 工程与应用科学学院** 计算机系及应用数学系深度联动）；而在硕士阶段，则由 SEAS（依托应用计算科学研究所 IACS）与统计系强强联手，打造了全美最难录取的标杆项目之一——**Master of Science (S.M.) in Data Science**。

### 3.2 本科 Statistics Concentration — Data Science Track（12 门课官方架构）

| 官方模块层级 | 门数 | 核心课号、中英文原名与哈佛教学精髓 |
| :--- | :--- | :--- |
| **1. Foundational Mathematics** | 2–3 门 | 多元微积分 **`MATH 21a`**（或 `AM 21a`）+ 线性代数 **`MATH 21b`**（或证明强化版 `MATH 22a` / 应用数学版 `AM 22a`） |
| **2. Core Statistical Theory ("Big Three" 哈佛统计三剑客)** | **3 门**（全赛道必修） | • **`STAT 110`** (*Introduction to Probability*)：**Joe Blitzstein 讲授的全球封神概率公开课**！以“Story Proofs（故事证明法，用组合直觉代替枯燥积分推导分布恒等式）”、条件思维与 MCMC 马尔可夫链闻名天下。<br>• **`STAT 111`** (*Introduction to Statistical Inference*)：频率学派与贝叶斯推断大成，似然原理、充分统计量、区间估计、假设检验与渐近理论。<br>• **`STAT 139`** (*Introduction to Linear Models*)：矩阵多元回归、混合效应模型、ANOVA 与高维惩罚回归。 |
| **3. Computational Foundations** | 1–2 门 | 传奇导论 **`CS 50`** (*Introduction to Computer Science*) + 软件抽象设计 **`CS 51`** (*Abstraction and Design in Computation*) / 系统编程 `CS 61` / 科学计算软件工程 **`AC 207`** / 统计计算 `STAT 221` |
| **4. Flagship Data Science Core Sequence** | **1–2 门** | • **`CS 109a` / `STAT 121a` / `AC 209a`** (*Data Science 1: Introduction to Data Science*)：Python 数据抓取、EDA、回归、分类、树集成与神经网络基础。<br>• **`CS 109b` / `STAT 121b` / `AC 209b`** (*Data Science 2: Advanced Topics in Data Science*)：平滑样条与 GAM、贝叶斯建模、CNN/Transformer 深度学习、无监督聚类与生成模型。 |
| **5. Advanced Statistics, ML & Quantitative Electives** | 3–4 门 | 补足 12 门主修课，代表高阶选修：**`CS 181`** (*Machine Learning*)、**`STAT 171`** (*Introduction to Stochastic Processes*)、**`STAT 186`** (*Causal Inference*，Donald Rubin 潜在结果框架发源地正统传承！)、**`STAT 149`** (*Generalized Linear Models*)。 |

### 3.3 标杆硕士：Harvard SEAS Master of Science (S.M.) in Data Science（12 门课架构）
哈佛 SEAS 数据科学硕士（3–4 学期，48 学分 / 12 门课）将**“统计推断 + 机器学习 + 计算系统工程 + 伦理批判 + 顶会/工业级 Capstone”**融为一体，是高阶自学者极佳的进阶路线图：
1. **Technical Core（四大技术核心课）**：
   - **`AC 209a`** (*Data Science 1*) + **`AC 209b`** (*Data Science 2*)（若本科已修可换修更高阶 `CS 181`/`CS 281` 高级机器学习或 `STAT 211` 统计推断）；
   - **`AM 207`** (*Advanced Scientific Computing: Stochastic Methods for Data Analysis, Inference and Optimization*)：将 MCMC 采样、变分推断（VI）、随机梯度优化、贝叶斯深度学习一网打尽的硬核神课；
   - **`AC 207`** (*Systems Development for Computational Science*)：专门补齐科研人员软件工程短板——Git 协作、单元测试/CI-CD、Python 包架构设计、数据库引擎手写实现与云端容器化部署。
2. **Critical Thinking & Ethics（伦理与批判性思维必修，1 门）**：
   - **`AC 221`** (*Critical Thinking in Data Science*)：深入数据收集认识论缺陷、司法/医疗/金融算法公平性审计、数据隐私法规与可重复性危机。
3. **Capstone Project or Master's Thesis（顶点实战或硕士论文，1–3 门）**：
   - **`AC 297r`** (*Data Science Capstone Research Project Course*)：与波士顿顶尖医院、金融机构或科技企业结对攻关真实课题（或选修 `AC 298r` 研讨 + `AC 302` 独立硕士学位论文答辩）。
4. **System & Domain Electives（5–6 门高阶选修）**：
   - 须覆盖计算机系统层（如 **`CS 165`** *Data Systems* 数据存储内核、**`CS 205`** *High Performance Computing for Science and Engineering* GPU/MPI 并行加速、`AC 215` *Advanced Practical Data Science / MLOps*）与高阶统计/AI 选修。

---

## 四、Cornell University — Bowers CIS & Engineering ORIE 多轨数据科学生态

### 4.1 所属学院与建设背景（学科基因剖析）
康奈尔大学拥有全美极具前瞻性的院系组织架构——早在 1999 年便打破传统院系藩篱组建计算与信息科学学部，后正式升级为 **Cornell Ann S. Bowers College of Computing and Information Science (Bowers CIS)**，将 **计算机科学系（CS）、统计与数据科学系（Statistics and Data Science, `STSCI`）、信息科学系（Information Science, `INFO`）** 三大主力系科置于**同一个独立学院屋檐下**！  
与此同时，康奈尔工程学院拥有全美排名顶尖的 **运筹学与信息工程系（Operations Research and Information Engineering, `ORIE`）**。因此，康奈尔的数据科学本科培养呈现出**“三驾马车并驱（统计科学路径 vs. 信息科学路径 vs. 工程运筹 ISST/ORIE 路径）”**的立体格局：

### 4.2 康奈尔三大本科数据科学路径与核心课程架构对比

| 路径名称（所属学院） | 官方核心模块划分 | 标志性必修与核心课号详单 | 学科侧重画像 |
| :--- | :--- | :--- | :--- |
| **路径 A：Statistical Science (`B.A.`) / Biometry & Statistics (`B.S.`)**<br>*(Bowers CIS 统计与数据科学系主持，分别授予文理学院 / 农生学院学位)* | 1. 数学与编程先修（微积分 I–III、线代 `MATH 2210/2940`、编程 `CS 1110/2110`）<br>2. **Statistical Theory & Methods Core**（概率、线性模型、统计计算三核心）<br>3. **5 门高阶统计与 DS 选修**（至少 3 门 `STSCI`） | • **`STSCI 2100`/`2200`**：导论统计<br>• **`STSCI 3080`** (*Probability Models and Inference*，或 `MATH 4710` / `ORIE 3500`)<br>• **`STSCI 4030`** (*Linear Models with Matrices*，矩阵线性回归核心)<br>• **`STSCI 4520`** (*Statistical Computing*，R/Python 蒙特卡洛、EM 与计算统计)<br>• 高阶选修：**`STSCI 4740`** (*Data Mining and Machine Learning*)、**`STSCI 4780`** (*Bayesian Data Analysis*)、**`CS 4780`** (*Intro to Machine Learning*，Kilian Weinberger 名课) | **正统数理统计与统计学习**：强调矩阵回归、抽样设计、计算统计与贝叶斯推断。 |
| **路径 B：Information Science (`B.A. / B.S.`) — Data Science Concentration**<br>*(Bowers CIS 信息科学系主持)* | 1. 信息科学五大核心（编程、统计、信息伦理与法律、人机交互设计、社会与网络）<br>2. **Data Science Concentration 四大子组**（数据分析、领域沟通可视化、大数据系统伦理） | • **`INFO 2950`** (*Introduction to Data Science*，或高阶数学版 `INFO 2951`)<br>• **`INFO 3300`** (*Data-Driven Web Applications*，D3.js 交互式数据可视化名课) / `INFO 4310`<br>• **`CS 4780`** / `STSCI 3740` / `INFO 3350` (*Text Mining for History and Literature*)<br>• **`INFO 1260`** (*Choices and Consequences in Computing*) / **`INFO 4240`** (*Designing Technology for Social Impact*) | **以人为中心的数据科学（Human-Centered DS）**：将文本挖掘、Web 交互可视化、社交网络分析与技术伦理法律深度融合。 |
| **路径 C：Information Science, Systems, and Technology (`ISST`, `B.S.`) & `ORIE` 交叉课群**<br>*(Cornell Engineering 工程学院 × Bowers CIS × ORIE 联合)* | 1. 工程数学底座（`MATH 1910/1920/2940`）+ CS 面向对象与数据结构（`CS 2110`）<br>2. **ORIE 工程概率与随机系统核心**<br>3. **运筹优化、机器学习与大规模脏数据建模** | • **`ENGRD 2700`** (*Engineering Probability and Statistics: Modeling and Data Science*)<br>• **`ORIE 3500`** (*Engineering Probability and Statistics II*，马尔可夫链与随机过程建模)<br>• **`ORIE 3120`** (*Practical Tools for Operations Research, Machine Learning and Data Science*：SQL、Tableau/可视化、线性/整数规划求解器与预测流水线)<br>• **`ORIE 3741`** (*Learning with Big Messy Data*，大规模异构缺失脏数据矩阵补全与现代无监督/监督学习，Madeleine Udell 创立)<br>• **`ORIE 4740`** (*Statistical Data Mining I*) + `ORIE 3300` (*Optimization I*) | **工业工程、随机运筹与大规模脏数据实战**：把概率过程、数学规划优化与“真实工业级脏数据学习”焊为一体。 |

---

## 五、美东四校培养方案结构特征深度横评

| 评估维度 | **NYU (CDS)** | **Columbia (Stat + CS)** | **Harvard (Stat + SEAS)** | **Cornell (Bowers CIS + ORIE)** |
| :--- | :--- | :--- | :--- | :--- |
| **学科组织哲学** | 独立中心研发原生 `DS-UA` 纵向主干 + 强制外系辅修 | 零妥协双系平分天下（8 核心 + 5 选修全来自硬核 Stat 与 CS） | 本科锚定古典统计三剑客，本研贯通补齐计算系统与 MLOps | 三系同院（CS+Stat+Info）+ 工程学院 ORIE 运筹多轨分工 |
| **统计学颗粒度与亮点** | **因果推断（`DS-UA 201`）全员强制必修**，极富现代社科与科技实验精神 | 本科直接上本研合上 `GU4203/4204/4205`，贝叶斯（Gelman 传统）深厚 | **`STAT 110` + `111` + `139` + `186`（Rubin 因果学派）** 堪称全球概率统计理论审美天花板 | `STSCI 3080/4030/4520` 严谨扎实，且有 `ORIE 3500` 随机过程工程视角加持 |
| **最优化地位** | 内嵌于 `DS-UA 112` 与机器学习课，联合数学主修可深挖库朗优化课 | 算法核心 `CSOR W4231` 由 CS 与运筹系合开，偏离散算法优化 | 硕士核心 **`AM 207`** 将随机优化、MCMC 与变分推断合炉锻造 | **极强（尤其 ISST/ORIE 路径）**：`ORIE 3120/3300` 直接引入运筹规划求解器 |
| **系统、工程与数据库比重** | 中等偏实用（`CSCI-UA 101/102` + `479` 数据管理） | **极重理论与系统底盘**（Java 数据结构+离散数学+算法必选，`W4111` 数据库/`W4130` 并行高比例选修） | 本科偏算法建模，硕士强制通过 **`AC 207`** 补齐软件工程、包管理与容器系统 | 分工明确：CS/ISST 走强工程与 `ORIE 3741` 大规模脏数据，`INFO 3300` 走全栈交互可视化 |
| **伦理与交叉应用设计** | **双保险标杆**：技术型算法公平/隐私必修课 **`DS-UA 202`** + 强制完成第二学科 Minor | 偏纯理工技术纵深（无强制外系辅修或独立必修伦理专课，留给哥大著名的 Core Curriculum 通识核心） | 硕士设独立必修 **`AC 221`** + 医院/业界 `AC 297r` 顶点课题；本科灵活选修领域课 | 信息科学系原生强项（`INFO 1260/4240` 技术后果与社会影响）直接嵌入底盘 |

> **对《DS自学指南》的核心启示**：
> 1. **NYU 的 `DS-UA 201`（因果推断）+ `DS-UA 202`（负责任的数据科学：公平性、差分隐私与可解释性）** 提醒我们：现代数据科学家的必修底座早已超越“洗数据+跑 XGBoost”，**因果识别与算法治理工程**应当进入自学指南的核心进阶模块。
> 2. **Harvard 的 `STAT 110`（概率论）+ `AC 207`（科研/数据科学软件工程开发）+ `AM 207`（随机方法、贝叶斯采样与优化）** 提供了从数学直觉走向高水平工程可复现代码库的最佳公开资源模板。
> 3. **Cornell ORIE 的 `ORIE 3741` (*Learning with Big Messy Data*) 与 `ORIE 3120`** 揭示了工业界真实数据的常态——缺失、异构、高维低秩，结合运筹优化落地决策才是硬道理。

---

## 六、官方参考资料与溯源线索

1. **NYU Center for Data Science — Undergraduate Major & Joint Majors**:  
   <https://cds.nyu.edu/undergraduate-program/>  
   NYU CAS Bulletin (Data Science B.A.): <https://bulletins.nyu.edu/undergraduate/arts-science/programs/data-science-ba/>
2. **Columbia University Department of Statistics & CS — Undergraduate Major in Data Science**:  
   <https://stat.columbia.edu/undergraduate-programs/major-in-data-science/>  
   Columbia Bulletin: <https://bulletin.columbia.edu/columbia-college/departments-instruction/statistics/#requirementstext>
3. **Harvard University — Statistics Concentration (Data Science Track) & SEAS S.M. in Data Science**:  
   - Undergrad Statistics DS Track: <https://statistics.fas.harvard.edu/data-science>  
   - SEAS Master's in Data Science: <https://seas.harvard.edu/applied-computation/graduate-programs/masters-data-science>
4. **Cornell Bowers CIS & Cornell Engineering — Academic Catalog**:  
   - Statistical Science Major: <https://stat.cornell.edu/academics/undergraduate>  
   - Information Science (DS Concentration) & ISST: <https://infosci.cornell.edu/undergraduate>  
   - Cornell Courses of Study (`ORIE` / `STSCI` / `INFO`): <https://courses.cornell.edu/>
