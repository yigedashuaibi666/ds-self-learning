# 北美公立双雄与加拿大数学院标杆培养方案深度调研报告（UMich · UW · Waterloo）

> **调研范围**：  
> 1. **University of Michigan, Ann Arbor (UMich，密歇根大学安娜堡分校)** — B.S. / B.S.E. in Data Science  
> 2. **University of Washington (UW，华盛顿大学西雅图分校)** — Cross-Campus Undergraduate Data Science Option & Minor Ecosystem  
> 3. **University of Waterloo (滑铁卢大学，加拿大)** — Bachelor of Mathematics (BMath) in Data Science & Bachelor of Computer Science (BCS) in Data Science  
> **报告定位**：剖析北美体量最大、工程与数学底蕴最雄厚的三大公立研究重镇如何组织数据科学本科培养——**工学院+文理学院双院同核工程派（UMich）**、**eScience 枢纽辐射全校的去中心化“专业+DS 认证模块”派（UW）**、以及**全球最大独立数学学院统领的“纯血数分线代+组合优化 CO+统计 STAT+系统 CS”极限硬核派（Waterloo）**。  
> **官方溯源基准**：`cse.engin.umich.edu` / `lsa.umich.edu/stats` · `escience.washington.edu` / `cs.washington.edu` · `uwaterloo.ca/academic-calendar`

---

## 一、University of Michigan (UMich) — B.S. / B.S.E. in Data Science

### 1.1 所属学院与建设背景（学科基因剖析）
密歇根大学安娜堡分校是全美最早（2015 年秋季即正式启动）建立完整本科数据科学主修学位的公立旗舰名校之一。其制度设计采用了**高度对称的双院联席制**：
- 由 **工程学院（College of Engineering, CoE）电子工程与计算机科学系（EECS — CSE 分部）** 与 **文理学院（College of Literature, Science, and the Arts, LSA）统计系（Department of Statistics）** 联合管理。
- 工程学院学生毕业获 **`B.S.E. in Data Science`（工学学士）**，文理学院学生毕业获 **`B.S. in Data Science`（理学学士）**。除两院各自学院级通识要求（工院要求大学物理、化学与工程导论 `ENGR 100/101`；文理学院要求外语与人文社科分布）不同外，**两者的专业先修、核心必修、数据库与机器学习支柱、应用选修及毕业顶点设计（合计核心专业学分 $\ge 42$ credits，不含前置先修课）完全同源共享！**

### 1.2 官方原始模块划分与修读架构（UMich DS Program Guide）

> **重要说明**：以下严格还原 UMich CSE & LSA Statistics 联合发布的官方 **Data Science Program Guide** 原始板块结构（所有计入专业的课程成绩均须达到 **C 或以上**）：

| 官方原始模块名称（UMich Official Guide） | 学分 / 门数要求 | 官方指定课号、中英文原名与核心定位 |
| :--- | :--- | :--- |
| **1. Pre-Major / Prerequisites**<br>（专业准入先修模块） | 6 门（约 22–24 credits） | • **微积分三部曲**：`MATH 115` (Calc I) + `MATH 116` (Calc II) + **`MATH 215`** (Multivariable & Vector Calculus，多元与向量微积分)<br>• **线性代数**：**`MATH 214`** (*Applied Linear Algebra*) 或证明强化版 **`MATH 217`** (*Linear Algebra*)（或工院新开 `EECS 245`）<br>• **入门编程**：`EECS 183` (LSA) 或 `ENGR 101` / `ENGR 151` (CoE)<br>• **入门统计与数据科学**：**`DATASCI 101` / `STATS 206`** (*Introduction to Data Science*，强烈推荐) 或 `STATS 250` / `STATS 280` / `IOE 265` |
| **2. Program Core**<br>（专业核心基石模块） | **5 门（19–20 credits）** | • **离散数学**：**`EECS 203`** (*Discrete Mathematics*，4 cr，或数学系 `MATH 465`)<br>• **C++ 编程与初级数据结构**：**`EECS 280`** (*Programming and Elementary Data Structures*，4 cr，指针内存、OOP 与大型 C++ 工程项目)<br>• **数据结构与算法核心**：**`EECS 281`** (*Data Structures and Algorithms*，4 cr，UMich CS 找工神课，高强度 C++ 算法复杂度与工程实现)<br>• **概率与统计理论（选 1 门）**：**`STATS 412`** (*Intro to Probability and Statistics*)、或 **`STATS/MATH 425`** (*Intro to Probability*) + **`STATS 426`** (*Intro to Theoretical Statistics*，强烈推荐走深造路线选 `425+426`)<br>• **应用回归分析**：**`STATS 413` / `DATASCI 413`** (*Applied Regression Analysis*，4 cr，矩阵线性回归、广义线性模型与诊断) |
| **3. Required Core Technical Electives (ML & Data Management)**<br>（机器学习与数据管理系统双支柱） | **2 门（8 credits）** | • **Machine Learning / Data Mining（二选一，4 cr）**：<br>  - **`EECS 445`** (*Introduction to Machine Learning*，CS 视角：SVM/核方法、神经网络深度学习、正则化与无监督学习)<br>  - **`STATS 415` / `DATASCI 415`** (*Data Mining and Statistical Learning*，统计学习视角：*ISL/ESL* 体系、树集成、样条、GAM 与高维分类回归)<br>• **Data Management（数据库与 Web 数据系统，选 1 门，4 cr）**：<br>  - **`EECS 484`** (*Database Management Systems*，关系代数、SQL、B+树索引、查询优化与事务内核)<br>  - **`EECS 485`** (*Web Systems*，全栈 Web 架构、MapReduce 分布式数据处理、搜索引擎 PageRank 与倒排索引构建) |
| **4. Data Science Applications Elective**<br>（跨领域数据科学应用选修） | **1 门（3–4 credits）** | 从官方批准的跨院系领域应用池中选修（涵盖生物信息学 `BIOINF`、计算社会科学、地理空间 GIS、工业与运筹工程 `IOE`、计量经济学、金融科技、健康信息学 `SI` 等） |
| **5. Advanced Technical Electives (ATEs)**<br>（高阶技术纵深选修池） | **至少 8 credits（通常 2–3 门）** | 从 300/400/500 级高阶 `EECS`、`STATS`/`DATASCI`、`MATH`、`IOE`（工业与运筹最优化，如 `IOE 310`/`413`）、`SI`（信息学院 NLP/可视化）核准清单中选修（如 `EECS 492` AI、`EECS 487` NLP、`EECS 442` 计算机视觉、`STATS 451` 贝叶斯数据分析、`STATS 470` 实验设计、`STATS 531` 时间序列、`DATASCI 406` 统计计算等） |
| **6. Capstone Experience**<br>（毕业顶点实战体验） | **1 门（4 credits）** | 须在大四完成综合数据科学顶点课（如 **`DATASCI 485` / `STATS 485`** *Capstone Seminar*、`EECS` 指定系统综合设计课、跨学科工程设计项目 **MDP [Multidisciplinary Design Program]** 或导师指导高级荣誉毕业论文） |

---

## 二、University of Washington (UW) — 跨院系 Data Science Option & Minor 生态体系

### 2.1 所属架构与建设背景（学科基因剖析）
华盛顿大学西雅图分校（UW）是与 UC Berkeley、NYU 齐名的早期三大国家级数据科学重镇之一（拥有赫赫有名的 **eScience Institute**，以及全美顶级的 **Paul G. Allen 计算机科学与工程学院 [CSE]**、**统计系 [Statistics]** 与 **信息学院 [iSchool]**）。  
但 UW 做出了一个极具制度创新性的战略选择：**不在全校新建一个垄断性的单一“B.S. in Data Science”独立本科专业去同其他院系抢生源，而是由 eScience Institute 制定全校统一的本科数据科学能力标准框架，赋能全校十余个顶尖专业各自设立写入官方成绩单的 `Data Science Option`（专业内数据科学官方方向认证），并配套面向全校所有专业的 `Data Science Minor`（跨学科辅修）！**

### 2.2 eScience 全校统一 `Data Science Option` 核心能力六维框架
所有获批开设 `Data Science Option` 的院系（包括 CSE、Statistics、Informatics、ACMS 应用与计算数学科学、Economics、Bioengineering、Geography、Atmospheric Sciences 等），其培养方案均须按本专业深度映射覆盖以下**官方原始六大维度**：
1. **Programming（数据编程基础）**
2. **Machine Learning（机器学习）**
3. **Data Management（数据管理与数据库系统）**
4. **Data Visualization and Communication（数据可视化与沟通）**
5. **Statistics & Probability（概率与统计推断）**
6. **Societal Implications of Data Science（数据科学的社会与伦理影响——全校 100% 强制覆盖！）**

### 2.3 三大王牌院系（Allen CSE · Statistics · iSchool）官方培养模块与课号对照

| 院系与官方学位/方向 | 该院系原始模块架构 | 核心必修与代表课号详单（含中英文与看点） |
| :--- | :--- | :--- |
| **1. Paul G. Allen School of CSE**<br>**`B.S. in Computer Science: Data Science Option`** | 在完整修完 Allen School CS 主修底座（编程 `CSE 121-123`、离散数学与概率 `CSE 311/312`、系统编程 `CSE 333`、数据结构与并行 `CSE 332`）基础上，叠加强制 **Data Science Option 五门专课** | • **`CSE 442`** (*Data Visualization*，4 cr)：**全球数据可视化界泰斗 Jeffrey Heer（D3.js、Vega-Lite、Tableau 学术源流开拓者）领衔的镇校神课**！讲授视觉感知编码、交互式图形语法、D3/Vega 可视化工程与叙事设计。<br>• **`CSE 444`** (*Database Systems Internals*，4 cr，手写关系型数据库底层的存储、查询优化与事务引擎；注：非 CS 主修通用版为 `CSE 414`)<br>• **`CSE 446`** (*Machine Learning*，4 cr，数学与算法极硬核的 CS 主修级机器学习；非 CS 跨系版为 `CSE/STAT 416`)<br>• **`SOC 225`** (*Data and Society*，3–5 cr，社会学系开设的数据伦理、监控资本主义与算法社会学必修课)<br>• **1 门高阶 DS 选修**：如 `CSE 427`（计算生物学）、`CSE 447`（自然语言处理）、`CSE 455`（计算机视觉）、`CSE 421`（算法）等。 |
| **2. Department of Statistics**<br>**`B.S. in Statistics: Data Science Track`** | 1. 数学基础（多元微积分与线代 `MATH 208` + `MATH 224`）<br>2. 统计计算与编程（2 门）<br>3. 数理统计理论（2 门）<br>4. 统计建模与机器学习核心（3 门）<br>5. 算法伦理（1 门）+ 毕业 Capstone（1 门） | • **编程与统计软件**：**`STAT 302`** (*Statistical Software and Its Applications*，R 工程规范) + **`CSE 163`** (*Intermediate Data Programming*，Python 数据生态) 或 `CSE 123`<br>• **数理统计理论**：**`STAT 341` + `STAT 342`** (*Introduction to Probability and Mathematical Statistics II & III*，概率论与频率/贝叶斯统计推断严格推导)<br>• **回归与统计学习三连击**：**`STAT 423`** (*Applied Regression and Variance Analysis*) $\rightarrow$ **`STAT 424`** (*Generalized Linear Models*，广义线性模型专课！) $\rightarrow$ **`STAT 435`** (*Introduction to Statistical Machine Learning*)<br>• **伦理必修**：**`STAT 303`** (*Ethics of Algorithmic Decision Making*) 或 `SOC 225` / `INFO 351`<br>• **顶点实战**：**`STAT 496`** (*Capstone*)。 |
| **3. Information School (iSchool)**<br>**`B.S. in Informatics: Data Science Option`** | 在 Informatics 核心（信息架构、人机交互、社会责任、客户端开发 `INFO 340`、数据库导论 **`INFO 330`**、数据科学基础技能 **`INFO 201`**）之上，修读 **4 门高阶 DS Option 核心课** | • **`INFO 201`** (*Foundational Skills for Data Science*，R、Git 命令行与动态文档报告基础)<br>• **`INFO 370`** (*Core Methods in Data Science*，探索性分析、爬虫、统计推断与基础预测)<br>• **`INFO 371`** (*Advanced Methods in Data Science*，文本分析、时空数据、集成学习与因果评估)<br>• **`INFO 430`** (*Database Design and Management*，企业级数据库建模与云数据仓库)<br>• **`INFO 474`** (*Interactive Information Visualization*，Web 交互式信息可视化设计) |
| **4. 全校通识辅修**<br>**`UW Data Science Minor`** | 合计 **25 Quarter Credits**，按官方原始三桶分类：<br>① **Data Skills**（数据技能）<br>② **Data Studies**（数据人文社科研究）<br>③ **Cross-Cutting / Integrative**（跨界综合） | 允许人文、艺术、自然科学与社科本科生以低门槛组合 `CSE 160/163`、`STAT 311`、`INFO 201/370` 与 `SOC 225` / `INFO 350` 等课程，建立“写代码做分析 + 批判性审视数据社会影响”的双元素养。 |

---

## 三、University of Waterloo（滑铁卢大学）— BMath in Data Science & BCS in Data Science

### 3.1 所属学院与建设背景（学科基因剖析）
加拿大滑铁卢大学（University of Waterloo）在北美科技界（尤其是硅谷与多伦多-滑铁卢 AI 走廊）享有传奇声誉，其根本原因在于它拥有**全世界规模最大、建制最完整的独立“数学学院（Faculty of Mathematics）”**——在这座庞大的数学帝国里，没有把计算机或统计拆去工学院或文理学院，而是将**五大数学系科集结在同一学院麾下**：
1. **Pure Mathematics (`PMATH`，纯数学系)**
2. **Applied Mathematics (`AMATH`，应用数学系)**
3. **Combinatorics and Optimization (`CO`，组合与最优化系——全球唯一以此命名的顶级独立大系！)**
4. **Statistics and Actuarial Science (`STAT`，统计与精算科学系)**
5. **David R. Cheriton School of Computer Science (`CS`，计算机科学学院)**

2017 年，Cheriton 计算机学院与统计精算系在数学学院统一底座上联合推出**双轨并立的精英荣誉本科项目（均须修满 40 门课 / 20.0 Waterloo Units，并深度绑定全球最强的 Co-op 带薪实习体系，毕业前累计多达 6 个学期 / 24 个月的真实工业界全职工程研发经验）**：
- **`Bachelor of Computer Science in Data Science` (BCS - Data Science)**：由 CS 主导管理（在大一 CS 录取后再行高门槛竞争选拔），相当于**“完整满血版计算机科学学位（含操作系统内核与分布式系统）+ 整套中高阶数理统计与统计学习”**。
- **`Bachelor of Mathematics in Data Science` (BMath - Data Science)**：由 STAT 主导管理（竞争极度激烈，每年仅择优录取极少数顶尖数学系学生），相当于**“纯血高阶数分线代与组合数学 + 完整统计推断/随机过程/抽样实验体系 + CS 核心算法与数据库”**。

### 3.2 官方原始模块划分与配比对比（BMath DS vs. BCS DS 40 门课全景解剖）

> **注**：滑铁卢 1 门常规学期课计为 **0.5 unit**，毕业共需 **20.0 units（即 40 门课）**。以下严格依据 University of Waterloo Undergraduate Academic Calendar 还原两大项目的精确模块与课号配比：

| 官方学科模块（Faculty of Math Divisions） | **BCS in Data Science**（偏系统与大规模计算） | **BMath in Data Science**（偏数学优化、随机建模与统计学习） |
| :--- | :--- | :--- |
| **1. 数学学院铁血证明底座 (`MATH` Core)** | **6–7 门课**：<br>• 代数与严格证明导论：**`MATH 135`** (*Algebra for Honours Mathematics*，或竞赛级 `145`)<br>• 线性代数 I：**`MATH 136`** (或 `146`)；*(若选修高阶统计/ML 通常需补 **`MATH 235`** Linear Algebra 2)*<br>• 微积分 I & II：**`MATH 137` + `MATH 138`** (或分析级 `147/148`)；*(部分高阶课要求 `MATH 237` Calc 3)*<br>• 组合数学导论：**`MATH 239`** (*Introduction to Combinatorics*：图论证明与生成函数枚举) | **7 门强制满配（比普通数学主修更严！）**：<br>• **`MATH 135`** (或 `145`) + **`MATH 136`** (或 `146`) + **`MATH 235`** (*Linear Algebra 2 for Honours Math*：内积空间、谱定理、奇异值分解与若尔当标准型严格证明)<br>• **`MATH 137` + `MATH 138` + `MATH 237`** (*Calculus 3 for Honours Math*，完整三学期多元分析)<br>• **强制同时必修 `MATH 237` 与 `MATH 239`**（普通数学系学生可二选一，BMath DS 必须全修！） |
| **2. 组合与最优化系模块 (`CO` — Combinatorics & Optimization)** | • 必修组合基石 **`MATH 239`**（由 CO 系授课）<br>• 强烈推荐并在高阶 ML/算法方向广泛选修：**`CO 250`** (*Introduction to Optimization*) $\rightarrow$ `CO 367` (*Nonlinear Optimization*) / `CO 463` (*Convex Optimization*) | • 必修 **`MATH 239`**，且在 **26+ 门数学学院总课程池**中，**`CO 250`（最优化导论：LP、单纯形、对偶、网络流、IP）** 及高阶非线性/凸优化（**`CO 367`**, **`CO 463`**）是衔接统计学习与机器学习的核心支柱选修群。 |
| **3. 计算机科学核心与高阶 (`CS` — Cheriton School)** | **约 15–16 门 CS 课（7.5–7.75 units，满血 CS 核心！）**：<br>• 函数式与 C/C++ 基础链：**`CS 135`** (*Designing Functional Programs*，Racket 语言！) $\rightarrow$ **`CS 136` + `136L`** (C 语言与 Linux 工具链) $\rightarrow$ **`CS 246`** (C++ 面向对象软件工程)<br>• 理论、体系结构与编译：**`CS 240`** (数据结构) + **`CS 241`** (顺序程序基础：手写汇编器与编译器！) + **`CS 245`** (逻辑与计算) + **`CS 251`** (计算机组成与设计)<br>• 高年级三大金刚必修：**`CS 341`** (*Algorithms*) + **`CS 348`** (*Intro to Database Management*) + **`CS 350`** (*Operating Systems*，手写 OS/161 内核线程同步与虚拟内存！)<br>• 大数据与 AI/ML 强制核心：**`CS 451`** (*Data-Intensive Distributed Computing*，Spark/MapReduce 分布式计算系统) + **三选一**（**`CS 480`** *Machine Learning* / **`CS 485`** *Statistical & Computational Foundations of ML* / **`CS 486`** *Intro to AI*）+ 额外高阶 CS 选修 | **约 11–12 门 CS 课（依然极度硬核！）**：<br>• **与 BCS 完全同班共享前两年主干**：**`CS 135` $\rightarrow$ `CS 136`+`136L` $\rightarrow$ `CS 240` + `CS 241`（或 `247`）+ `CS 245` + `CS 246` + `CS 251`**<br>• 高年级必修：**`CS 341`** (*Algorithms*，算法设计与复杂度) + **`CS 348`** (*Introduction to Database Management*，数据库管理)<br>• *(省去了纯底层操作系统内核 `CS 350` 的死必修，将学分让渡给高阶统计与最优化，但仍需从 400 级 CS 数据/AI 课如 `CS 451`、`CS 480`、`CS 485`、`CS 486`、`CS 431` 中选修高阶计算机课)* |
| **4. 统计与数据建模链条 (`STAT` — Dept. of Statistics & Actuarial Science)** | **7 门核心与高阶 `STAT` 课（3.5 units）**：<br>• 基础概率与推断：**`STAT 230`** (*Probability*) $\rightarrow$ **`STAT 231`** (*Statistics*，基于 PPDAC 实证科学循环的似然推断)<br>• 大三黄金铁三角必修：**`STAT 330`** (*Mathematical Statistics*) + **`STAT 331`** (*Applied Linear Models*) + **`STAT 341`** (*Computational Statistics and Data Analysis*)<br>• **大四统计学习高阶选修（至少 2 门 400 级 STAT）**：从 **`STAT 440` / `441` / `442` / `443` / `444`** 中选修 | **10–11+ 门满贯级 `STAT` 课（5.0–5.5+ units）**：<br>• **`STAT 230` $\rightarrow$ `STAT 231`**<br>• **大三五门全满贯必修**：在 `STAT 330`（数理统计）+ `STAT 331`（应用线性模型）+ `STAT 341`（计算统计与数据分析）之外，**额外强制必修 `STAT 332` (*Sampling and Experimental Design*，抽样与实验设计) + `STAT 333` (*Stochastic Processes 1*，随机过程 I：马尔可夫链与泊松过程)**！<br>• **大四 400 级高阶统计集群（多门必修/选修）**：深入 `STAT 440`（计算推断）、**`STAT 441`**（统计学习：分类）、**`STAT 442`**（数据可视化）、**`STAT 443`**（时间序列预测）、**`STAT 444`**（统计学习：高级非参数与惩罚回归） |
| **5. 沟通与跨院通识选修 (`Communication & Non-Math`)** | 数学学院学术沟通课（2 门）+ 至少 10 门（5.0 units）非数学学院广度与深度通识课（人文、社科、自然科学） | 数学学院学术沟通课（2 门）+ 至少 10 门非数学学院通识课，确保总数达 40 门课（其中至少 26 门为数学学院硬核课） |

### 3.3 滑铁卢极具特色的标志性好课深挖
1. **`STAT 341` — *Computational Statistics and Data Analysis*（计算统计与数据分析）**：
   滑铁卢统计系独创的杰作。不同于传统一上来就假设“总体服从无穷高斯分布”的教科书，`STAT 341` 从**有限总体（Finite Population）的完整属性计算**出发，用数值优化（梯度下降、牛顿-拉夫逊法、IRLS）现场求解各种广义损失函数（Huber 鲁棒损失、分位数损失），再通过随机抽样机制、置换检验、Bootstrap 与交叉验证自然推导出统计不确定性，打通了**算法计算与统计推断**的任督二脉！
2. **`CS 451` — *Data-Intensive Distributed Computing*（数据密集型分布式计算）**：
   BCS Data Science 强制必修的大数据系统硬课（Jimmy Lin 主讲）：深入剖析大规模数据处理的底层架构——MapReduce 与 Apache Spark 执行引擎原理、分布式图算法、流式计算（Streaming）、大规模文本检索与现代湖仓一体数据仓库架构。
3. **`STAT 441` + `STAT 444` vs. `CS 480` + `CS 485`**：
   统计系把统计学习拆为整整两门 400 级重课——`STAT 441` 专攻分类（SVM、Boosting、随机森林、神经网络与 Kaggle 竞赛实战），`STAT 444` 专攻高级回归（样条、核平滑、GAM、Lasso/弹性网）；而 CS 系则有 `CS 480`（现代深度学习与 ML 算法）及 `CS 485`（统计与计算机器学习理论基础：VC 维、Rademacher 复杂度、在线学习与高维随机矩阵）。

---

## 四、三校培养方案结构特征深度横评

| 评估维度 | **UMich (CoE EECS + LSA Stats)** | **UW (eScience + CSE/STAT/iSchool)** | **Waterloo (Faculty of Math: CS + STAT + CO)** |
| :--- | :--- | :--- | :--- |
| **体制与学位形态** | 工学院 `B.S.E.` 与文理学院 `B.S.` 共享同一套 42+ 学分硬核专业内核 | **“专业主修 + Data Science Option”嵌入式生态**，让 CS、统计、信息、生医、社科各司其职 | **40 门课重装双学位体系（BCS DS / BMath DS）** + 24 个月 Co-op 工业界实战闭环 |
| **数学与最优化厚度** | 扎实工程数学标准（多元微积分 + 线代 `MATH 214/217` + 离散数学 `EECS 203`），优化放在 `IOE` 选修 | 依宿主专业分层（STAT/CSE/ACMS 极强，iSchool 偏应用） | **全球本科数理天花板**：全员大一即上严格证明课 `MATH 135`，BMath DS 必修两轮线代、三轮微积分、组合图论 `MATH 239` 并直通独立 **CO 最优化系（`CO 250/367/463`）** |
| **统计学颗粒度** | 核心精炼（`STATS 412/425/426` + `STATS 413` 回归 + `STATS 415` 数据挖掘），高阶选修池极丰富 | 统计系赛道颗粒度极佳（`STAT 341/342` 理论 + `423` 回归 + **`424` 广义线性模型专课** + `435` 统计 ML） | **恐怖的纵深**：尤其是 BMath DS，从 `STAT 230/231` 到大三五门满贯（`330/331/332/333/341`）再到大四 `440–444` 五大专项，无任何短板 |
| **系统与数据库比重** | **极高且强制落锁**：全员必修 C++ 算法王牌课 **`EECS 280 + 281`**，且强制必修 **`EECS 484`（数据库）或 `485`（分布式 Web 系统）** | Allen CSE DS Option 极强（强制必修 **`CSE 444` 数据库内核** + **`CSE 442` 可视化**）；iSchool 亦强制两轮数据库 `INFO 330/430` | **登峰造极**：全员从函数式 Racket (`CS 135`) 到 C/C++ (`136/246`)、手写编译器 (`241`)、算法 (`341`)、数据库 (`348`)；BCS DS 更是强制必修**手写操作系统内核 (`CS 350`)** 与 **Spark 分布式大数据系统 (`CS 451`)**！ |
| **可视化、伦理与交叉应用** | 强制 1 门外系 **Applications Elective** + 4 学分 Capstone（但未将伦理或可视化单列为全员死必修） | **可视化与伦理双标杆**：Jeffrey Heer 的 **`CSE 442`（可视化）** 与全校所有 DS Option 100% 强制必修的 **`SOC 225` / `STAT 303`（数据社会与伦理）** | 应用彻底融入 **6 轮 Co-op 真实企业全职研发岗位**，可视化有 `STAT 442` 专课，但人文伦理多留给 10 门 Non-Math 广度通识课 |

> **对《DS自学指南》的核心启示**：
> 1. **UMich 的“双必修卡位法”**极具工程智慧：不管学生未来偏算法还是偏业务分析，必须在底层统一过掉 **数据结构与算法（`EECS 281`）+ 应用回归（`STATS 413`）+ 数据库/Web数据系统（`EECS 484/485`）+ 机器学习/统计挖掘（`EECS 445 / STATS 415`）** 四道硬关口——这是全栈型数据科学家最均衡的工业级骨架。
> 2. **UW 的 `CSE 442`（交互式数据可视化）+ `SOC 225`（数据与社会）** 补上了纯理工课程最容易忽视的“最后一公里沟通表达与社会影响评估”，且其“主修领域 + 六维 DS 能力模块”非常适合非科班转行学习者参照定制学习路线。
> 3. **Waterloo 的 `STAT 341`（计算统计）+ `CO 250/367/463`（组合与最优化）+ `CS 348/451`（数据库与分布式大数据系统）** 代表了硬核大厂（Infra / MLOps / 核心算法科学家）梦寐以求的终极数理与系统上限。

---

## 五、官方参考资料与溯源线索

1. **University of Michigan (UMich) — Data Science Undergraduate Program Guides (CSE & LSA)**:  
   - CoE EECS-CSE Data Science Portal: <https://cse.engin.umich.edu/academics/undergraduate/programs/data-science-eng/>  
   - LSA Statistics Data Science Major Portal: <https://lsa.umich.edu/stats/undergraduate-students/undergraduate-programs/majorsdata-science.html>
2. **University of Washington (UW) — Undergraduate Data Science Options & Minor**:  
   - UW eScience Institute Undergraduate Education Framework: <https://escience.washington.edu/education/undergraduate/>  
   - Paul G. Allen School of CSE — Data Science Option: <https://www.cs.washington.edu/academics/ugrad/current-students/degree-requirements/ds-option>  
   - UW Department of Statistics — Data Science Track: <https://stat.uw.edu/academics/undergraduate/major/tracks>  
   - UW Information School — Informatics Data Science Option & Minor: <https://ischool.uw.edu/programs/informatics/degree-options> & <https://dataminor.uw.edu/>
3. **University of Waterloo — Official Undergraduate Academic Calendar (Faculty of Mathematics)**:  
   - Data Science (Bachelor of Computer Science - Honours): <https://uwaterloo.ca/academic-calendar/undergraduate-studies/catalog#/programs/Hk3bR10Cs3>  
   - Data Science (Bachelor of Mathematics - Honours): <https://uwaterloo.ca/academic-calendar/undergraduate-studies/catalog#/programs/BkWZRkACin>
