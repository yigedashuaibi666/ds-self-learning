# 北美公立与加拿大代表方案（UMich · UW · Waterloo）

> **覆盖院校与学位**：UMich `B.S. / B.S.E. in Data Science`（`Pool A`）｜ UW 跨院系 `Data Science Option` & `Data Science Minor`（`Pool B`）｜ Waterloo `BCS` & `BMath in Data Science`（`Pool A`）  
> **核对基准**：各校现行本科 Program Guide / Academic Calendar（2026-12 复核）  
> **官方直达**：
>
> - **UMich**：[CoE EECS-CSE DS 主页](https://cse.engin.umich.edu/academics/undergraduate/programs/data-science-eng/) ｜ [LSA 统计系 DS 主修](https://lsa.umich.edu/stats/undergraduate-students/undergraduate-programs/majorsdata-science.html)
> - **UW**：[eScience Institute 官网](https://escience.washington.edu/) ｜ [Allen CSE DS Option](https://www.cs.washington.edu/academics/undergraduate/degree-requirements/#data-science) ｜ [Stat 本科项目](https://stat.uw.edu/academics/undergraduate) ｜ [iSchool 培养方向](https://ischool.uw.edu/programs/informatics/degree-options) ｜ [全校 Data Minor](https://dataminor.uw.edu/)
> - **Waterloo**：[BCS in Data Science 学术日历](https://uwaterloo.ca/academic-calendar/undergraduate-studies/catalog#/programs/Hk3bR10Cs3) ｜ [BMath in Data Science 学术日历](https://uwaterloo.ca/academic-calendar/undergraduate-studies/catalog#/programs/BkWZRkACin)

---

## 一、 区域脉络与三校横向对比

在北美大型公立高校与加拿大顶尖理工院校中，学生基数大、院系分工细，数据科学本科培养呈现出三种截然不同的组织方案：密歇根大学安娜堡分校（UMich）较早建立独立主修，由工学院 EECS 与文理学院统计系联席管理、共享同一套核心专业课；华盛顿大学西雅图分校（UW）选择不单设独立的本科 DS 专业，而是由 eScience Institute 制定统一的能力框架，让十余个传统专业各自开设嵌入式 `Data Science Option`；滑铁卢大学（Waterloo）则背靠建制完整的独立数学学院，在纯数学、组合优化（CO）、统计精算与计算机科学同院协作的基础上，推出了 40 门课规模的 `BCS` 与 `BMath` 双轨荣誉学位，并结合 Co-op 带薪实习体系。

| 高校与代表学位 | 主导院系 | 核心培养特色 | 对自学者最有价值的环节 |
| :--- | :--- | :--- | :--- |
| **UMich**<br>`B.S.E.` / `B.S. in Data Science` | 工程学院 EECS-CSE + 文理学院统计系（双院联席） | 工学与理学两轨共享 ≥42 学分专业内核；统一要求修读 C++ 数据结构与算法、应用回归、数据库/Web 系统及机器学习四门核心课 | 均衡的工程-统计双支柱结构，以及全校丰富的 400 级视觉/深度学习/统计选修（含 [EECS 498-007](../计算机视觉与生成模型/EECS498.md)） |
| **UW (华盛顿大学)**<br>跨院系 `Data Science Option` & `Minor` | eScience Institute 统筹，Allen CSE / 统计系 / iSchool 等十余院系各自落地 | 去中心化嵌入式认证；全校统一覆盖编程、ML、数据管理、可视化、概率统计与社会伦理六大维度 | 非科班友好的“原专业 + 六维 DS 模块”组合思路，以及 [UW CSE 442](../数据可视化/UWCSE442.md) 可视化与 `SOC 225` 伦理课 |
| **Waterloo (滑铁卢大学)**<br>`BCS` / `BMath in Data Science` | 独立数学学院（集结 PMATH / AMATH / CO / STAT / Cheriton CS 五系） | 40 门课荣誉制本科 + 最多 6 学期（24 个月）Co-op 工业界全职实习；兼顾数学证明、组合优化、底层系统与数理统计四方面纵深 | `STAT 341`（有限总体计算统计）、独立 `CO` 优化课群（`CO 250/367/463`）与 `CS 451`（Spark 分布式数据系统） |

---

## 二、 三校培养方案详单

切换下方选项卡查看各校的学科沿革、官方原始模块、真实课号与站内对应课程：

=== "UMich"

    **学科沿革与定位**

    密歇根大学安娜堡分校（University of Michigan, Ann Arbor）于 2015 年秋季正式开设本科数据科学主修，是北美较早建立完整本科 DS 学位的公立研究型大学之一。该项目采用对称的双院联席治理架构：由工程学院（CoE）电子工程与计算机科学系（EECS — CSE 分部）与文理学院（LSA）统计系共同管理。

    工程学院学生毕业获 **`B.S.E. in Data Science`**，文理学院学生毕业获 **`B.S. in Data Science`**。除两院各自通识要求（工学院要求大学物理、化学与工程导论 `ENGR 100/101`，文理学院要求外语与人文社科分布）不同外，两者的专业先修、核心必修、机器学习与数据管理支柱、应用选修及毕业顶点设计（专业核心学分合计 $\ge 42$ credits，不含前置先修课，所有计入专业的课程须达到 C 或以上）完全一致。

    **官方原始模块划分（UMich Data Science Program Guide）**

    | 官方原始模块名称 | 学分 / 门数要求 | 官方指定课号与教学内容 |
    | :--- | :--- | :--- |
    | **1. Pre-Major / Prerequisites**<br>（专业准入先修） | 6 门（约 22–24 credits） | • **微积分三学期**：`MATH 115` (Calc I) + `MATH 116` (Calc II) + `MATH 215` (*Multivariable & Vector Calculus*)<br>• **线性代数**：`MATH 214` (*Applied Linear Algebra*) 或证明强化版 `MATH 217` (*Linear Algebra*)（工院亦可选 `EECS 245`）<br>• **入门编程**：`EECS 183` (LSA) 或 `ENGR 101` / `ENGR 151` (CoE)<br>• **入门统计与数据科学**：`DATASCI 101` / `STATS 206` (*Intro to Data Science*，官方推荐) 或 `STATS 250` / `STATS 280` / `IOE 265` |
    | **2. Program Core**<br>（专业核心基石） | **5 门（19–20 credits）** | • **离散数学**：`EECS 203` (*Discrete Mathematics*，4 cr，或 `MATH 465`)<br>• **C++ 编程与初级数据结构**：`EECS 280` (*Programming and Elementary Data Structures*，4 cr，指针内存、OOP 与工程项目)<br>• **数据结构与算法**：`EECS 281` (*Data Structures and Algorithms*，4 cr，高强度 C++ 算法复杂度与工程实现)<br>• **概率与统计理论（选 1 路径）**：`STATS 412` (*Intro to Probability and Statistics*)，或 `STATS/MATH 425` (*Intro to Probability*) + `STATS 426` (*Intro to Theoretical Statistics*，偏研究方向推荐修 `425+426`)<br>• **应用回归分析**：`STATS 413` / `DATASCI 413` (*Applied Regression Analysis*，4 cr，矩阵线性回归、广义线性模型与诊断) |
    | **3. Required Core Technical Electives**<br>（ML 与数据管理双支柱） | **2 门（8 credits）** | • **Machine Learning / Data Mining（二选一，4 cr）**：<br>  - `EECS 445` (*Intro to Machine Learning*，CS 视角：SVM/核方法、神经网络、正则化与无监督学习)<br>  - `STATS 415` / `DATASCI 415` (*Data Mining and Statistical Learning*，统计视角：*ISL/ESL* 体系、树集成、样条、GAM 与高维建模)<br>• **Data Management（二选一，4 cr）**：<br>  - `EECS 484` (*Database Management Systems*，关系代数、SQL、B+树索引、查询优化与事务内核)<br>  - `EECS 485` (*Web Systems*，全栈 Web 架构、MapReduce 分布式处理、搜索引擎 PageRank 与倒排索引) |
    | **4. Data Science Applications Elective**<br>（跨领域应用选修） | **1 门（3–4 credits）** | 从跨院系批准清单中选修，涵盖生物信息学 `BIOINF`、计算社会科学、GIS、工业与运筹工程 `IOE`、计量经济学、金融科技、健康信息学 `SI` 等 |
    | **5. Advanced Technical Electives (ATEs)**<br>（高阶技术选修） | **至少 8 credits（2–3 门）** | 从 300/400/500 级核准 `EECS`、`STATS`/`DATASCI`、`MATH`、`IOE`（如 `IOE 310`/`413` 运筹优化）、`SI`（NLP/可视化）中选修，代表课：`EECS 492` (AI)、`EECS 487` (NLP)、`EECS 442` (CV)、[EECS 498-007](../计算机视觉与生成模型/EECS498.md) (*Deep Learning for Computer Vision*，Justin Johnson 公开课)、`STATS 451` (贝叶斯分析)、`STATS 470` (实验设计)、`STATS 531` (时间序列)、`DATASCI 406` (统计计算) |
    | **6. Capstone Experience**<br>（毕业顶点体验） | **1 门（4 credits）** | 大四完成综合顶点课，如 `DATASCI 485` / `STATS 485` (*Capstone Seminar*)、`EECS` 指定系统综合设计课、跨学科工程项目 **MDP (Multidisciplinary Design Program)** 或荣誉毕业论文 |

    **站内课程映射**

    * 数学与统计：[MIT 18.01/18.02](../数学基础/MIT-Calculus.md) + [MIT 18.06](../数学基础/MIT1806.md) + [UCB CS70](../数据结构与算法/CS70.md) → [MIT 18.650](../数理统计/MIT18650.md) + [CMU 36-402](../回归与统计建模/CMU36401-402.md) + [统计计算](../统计计算与模拟/index.md) + [Aalto BDA3](../贝叶斯统计/Aalto-BDA3.md) + [时间序列](../回归与统计建模/Time-Series.md)。
    * 算法、系统与学习：[UCB CS61B](../数据结构与算法/CS61B.md) → [UCB CS186](../数据库系统/CS186.md) / [CMU 15-445](../数据库系统/CMU15445.md) + [ISLP](../机器学习/ISLP.md) / [UCB CS189](../机器学习/CS189.md) + [D2L](../深度学习/D2L.md) / [Stanford CS231N](../计算机视觉与生成模型/CS231N.md)（另可参考 [UMich EECS 498-007](../计算机视觉与生成模型/EECS498.md) 历史视频归档）。

=== "UW (华盛顿大学)"

    **学科沿革与定位**

    华盛顿大学西雅图分校（University of Washington）与 [UC Berkeley](./UC-Berkeley.md)、[NYU](./NYU-Columbia-Harvard-Cornell.md) 同属早期由 Moore-Sloan 基金会资助的三所数据科学重镇，其跨院系枢纽为 **eScience Institute**，并拥有实力突出的 Paul G. Allen 计算机科学与工程学院（CSE）、统计系（Statistics）与信息学院（iSchool）。

    与多数高校新建独立本科专业不同，UW 选择了一条去中心化的制度路径：不在全校设立单一的 `B.S. in Data Science`，而是由 eScience Institute 制定统一的能力框架，支持十余个院系在原有本科专业中增设写入官方成绩单的 **`Data Science Option`**（覆盖 CSE、Statistics、Informatics、ACMS 应用与计算数学科学、Economics、Bioengineering、Geography、Atmospheric Sciences 等），并面向全校开设跨学科 **`Data Science Minor`**。

    **eScience 全校统一 `Data Science Option` 六维框架**

    所有开设 `Data Science Option` 的院系，课程设计均须结合本专业特点覆盖以下六个维度：

    1. **Programming**（数据编程基础）
    2. **Machine Learning**（机器学习）
    3. **Data Management**（数据管理与数据库系统）
    4. **Data Visualization and Communication**（数据可视化与沟通）
    5. **Statistics & Probability**（概率与统计推断）
    6. **Societal Implications of Data Science**（数据科学的社会与伦理影响——全校 100% 强制覆盖）

    **四大入口官方模块与课号对照**

    | 院系与官方学位/方向 | 原始模块架构 | 核心必修与代表课号（附站内映射） |
    | :--- | :--- | :--- |
    | **1. Paul G. Allen School of CSE**<br>`B.S. in Computer Science: Data Science Option` | 在完整 CS 主修基础（`CSE 121-123`、`CSE 311/312` 离散与概率、`CSE 333` 系统编程、`CSE 332` 数据结构与并行）之上，叠加 5 门 DS Option 专课 | • [CSE 442](../数据可视化/UWCSE442.md) (*Data Visualization*，4 cr)：由 Jeffrey Heer（D3.js / Vega-Lite 核心作者）领衔，系统讲授视觉感知编码、交互式图形语法与叙事设计<br>• `CSE 444` (*Database Systems Internals*，4 cr，手写关系数据库存储、查询优化与事务内核；非 CS 通用版为 `CSE 414`，站内对应 [CMU 15-445](../数据库系统/CMU15445.md))<br>• `CSE 446` (*Machine Learning*，4 cr，CS 主修级机器学习；非 CS 跨系版为 `CSE/STAT 416`，站内对应 [Stanford CS229](../机器学习/CS229.md))<br>• `SOC 225` (*Data and Society*，3–5 cr，社会学系开设的数据伦理与算法社会学必修课)<br>• 1 门高阶 DS 选修：如 `CSE 427`（计算生物学）、`CSE 447`（NLP）、`CSE 455`（CV）、`CSE 421`（算法） |
    | **2. Department of Statistics**<br>`B.S. in Statistics: Data Science Track` | 1. 数学基础（`MATH 208` 线代 + `MATH 224` 多元微积分）<br>2. 统计计算与编程（2 门）<br>3. 数理统计理论（2 门）<br>4. 回归与统计学习（3 门）<br>5. 伦理（1 门）+ Capstone（1 门） | • 编程与统计软件：`STAT 302` (*Statistical Software and Its Applications*，R 工程规范) + `CSE 163` (*Intermediate Data Programming*，Python 数据生态) 或 `CSE 123`<br>• 数理统计：`STAT 341` + `STAT 342` (*Intro to Probability and Mathematical Statistics II & III*)<br>• 建模三课序列：`STAT 423` (*Applied Regression and Variance Analysis*) → `STAT 424` (*Generalized Linear Models*，独立广义线性模型课) → `STAT 435` (*Intro to Statistical Machine Learning*，站内对应 [ISLP](../机器学习/ISLP.md))<br>• 伦理与顶点：`STAT 303` (*Ethics of Algorithmic Decision Making*) 或 `SOC 225` / `INFO 351`；`STAT 496` (*Capstone*) |
    | **3. Information School (iSchool)**<br>`B.S. in Informatics: Data Science Option` | 在 Informatics 核心（信息架构、人机交互、社会责任、`INFO 340` 客户端开发、`INFO 330` 数据库导论、`INFO 201` 数据科学基础）之上，修读 4 门高阶 DS Option 课 | • `INFO 201` (*Foundational Skills for Data Science*：R、Git 命令行与动态文档报告)<br>• `INFO 370` (*Core Methods in Data Science*：EDA、爬虫、统计推断与预测)<br>• `INFO 371` (*Advanced Methods in Data Science*：文本分析、时空数据、集成学习与因果评估)<br>• `INFO 430` (*Database Design and Management*) + `INFO 474` (*Interactive Information Visualization*) |
    | **4. 全校通识辅修**<br>`UW Data Science Minor` | 合计 25 Quarter Credits，按官方三桶分类：<br>① Data Skills<br>② Data Studies<br>③ Cross-Cutting / Integrative | 面向人文、社科与自然科学本科生，可组合 `CSE 160/163`、`STAT 311`、`INFO 201/370` 与 `SOC 225` / `INFO 350`，兼顾基础数据分析代码能力与社会影响审视 |

=== "Waterloo (滑铁卢大学)"

    **学科沿革与定位**

    加拿大滑铁卢大学（University of Waterloo）拥有全球规模罕见的独立 **数学学院（Faculty of Mathematics）**，没有将计算机科学或统计学拆分至工学院或文理学院，而是把五个系科集中于同一学院之下：纯数学系（`PMATH`）、应用数学系（`AMATH`）、组合与最优化系（`CO`，独立建制的最优化大系）、统计与精算科学系（`STAT`）以及 David R. Cheriton 计算机科学学院（`CS`）。

    2017 年，Cheriton 计算机学院与统计精算系在统一数理基础上联合推出双轨荣誉本科学位（均须修满 40 门课 / 20.0 Waterloo Units，并广泛结合最多 6 个学期 / 24 个月的 **Co-op 带薪实习**）：

    * **`Bachelor of Computer Science in Data Science` (BCS - Data Science)**：由 CS 主导管理（需在大一后竞争进入），结构接近“完整计算机科学学位（含操作系统内核与分布式系统）+ 中高阶数理统计与统计学习”。
    * **`Bachelor of Mathematics in Data Science` (BMath - Data Science)**：由 STAT 主导管理（名额极少、竞争严格），结构接近“完整高阶数分线代与组合数学 + 全套统计推断、随机过程、抽样实验与计算统计 + CS 核心算法与数据库”。

    **官方原始模块划分与配比对比（20.0 Units / 40 门课，每门常规课 0.5 Unit）**

    | 学科模块（Faculty of Math） | **BCS in Data Science**（偏系统与大规模计算） | **BMath in Data Science**（偏数学优化、随机建模与统计学习） |
    | :--- | :--- | :--- |
    | **1. 数学学院证明底座 (`MATH`)** | **6–7 门课**：`MATH 135`（或竞赛级 `145`，代数与严格证明）+ `MATH 136`（或 `146`，线代 I；修高阶统计/ML 常补 `MATH 235` 线代 II）+ `MATH 137` + `MATH 138`（或分析级 `147/148`；部分高阶课要求 `MATH 237` 多元微积分）+ `MATH 239` (*Intro to Combinatorics*，图论与生成函数) | **7 门强制必修（高于普通数学主修标准）**：`MATH 135/145` + `MATH 136/146` + `MATH 235` (*Linear Algebra 2*：内积空间、谱定理、SVD 与若尔当标准型证明) + `MATH 137/138/237`（完整三学期微积分分析）+ **强制同时必修 `MATH 237` 与 `MATH 239`** |
    | **2. 组合与最优化 (`CO`)** | 必修 `MATH 239`（由 CO 系授课）；高阶 ML/算法方向广泛选修 `CO 250` (*Intro to Optimization*) → `CO 367` (*Nonlinear Optimization*) / `CO 463` (*Convex Optimization*) | 必修 `MATH 239`；在 26+ 门数学学院课程池中，`CO 250`（LP、单纯形、对偶、网络流、IP）与 `CO 367` / `CO 463` 是衔接统计学习与算法的核心优化选修群 |
    | **3. 计算机科学 (`CS`)** | **约 15–16 门（7.5–7.75 units，完整 CS 核心）**：<br>• `CS 135`（Racket 函数式编程）→ `CS 136` + `136L`（C 与 Linux 工具链）→ `CS 246`（C++ 面向对象软件工程）<br>• `CS 240`（数据结构）+ `CS 241`（手写汇编器与编译器）+ `CS 245`（逻辑与计算）+ `CS 251`（计算机组成）<br>• 高年级必修：`CS 341` (*Algorithms*) + `CS 348` (*Intro to Database Management*) + `CS 350` (*Operating Systems*，OS/161 内核实验)<br>• 大数据与 AI 核心：`CS 451` (*Data-Intensive Distributed Computing*) + 三选一（`CS 480` ML / `CS 485` 统计与计算 ML 理论 / `CS 486` AI）+ 高阶 CS 选修 | **约 11–12 门**：<br>• 与 BCS 完全共享前两年主干：`CS 135` → `CS 136`+`136L` → `CS 240` + `CS 241`（或 `247`）+ `CS 245` + `CS 246` + `CS 251`<br>• 高年级必修：`CS 341` (*Algorithms*) + `CS 348` (*Intro to Database Management*)<br>• 省去操作系统内核 `CS 350` 必修以让渡学分给统计与优化，同时仍须从 400 级 CS 数据/AI 课（`CS 451`、`480`、`485`、`486`、`431`）中选修高阶课程 |
    | **4. 统计与数据建模 (`STAT`)** | **7 门（3.5 units）**：<br>• `STAT 230` (*Probability*) → `STAT 231` (*Statistics*，基于 PPDAC 实证科学循环的似然推断)<br>• 大三三门必修：`STAT 330` (*Mathematical Statistics*) + `STAT 331` (*Applied Linear Models*) + `STAT 341` (*Computational Statistics and Data Analysis*)<br>• 大四至少 2 门 400 级统计选修（从 `STAT 440/441/442/443/444` 中选取） | **10–11+ 门（5.0–5.5+ units）**：<br>• `STAT 230` → `STAT 231`<br>• **大三五门全必修**：在 `STAT 330/331/341` 之外，额外强制必修 `STAT 332` (*Sampling and Experimental Design*) + `STAT 333` (*Stochastic Processes 1*，马尔可夫链与泊松过程)<br>• 大四 400 级集群：`STAT 440`（计算推断）、`STAT 441`（统计学习：分类）、`STAT 442`（数据可视化）、`STAT 443`（时间序列预测）、`STAT 444`（高级非参数与惩罚回归） |
    | **5. 沟通与非数院通识** | 2 门数学学院学术沟通课 + 至少 10 门（5.0 units）非数学学院广度与深度通识课 | 2 门数学学院学术沟通课 + 至少 10 门非数学学院通识课（确保 40 门课中至少 26 门来自数学学院） |

    **代表性特色课程与站内映射**

    1. **`STAT 341` — *Computational Statistics and Data Analysis***：不同于从无穷正态总体出发的传统教材，该课以有限总体（Finite Population）的完整属性计算为起点，用梯度下降、牛顿-拉夫逊法与 IRLS 数值求解 Huber 鲁棒损失与分位数损失，再通过抽样机制、置换检验、Bootstrap 与交叉验证推导出统计不确定性（站内对应：[统计计算](../统计计算与模拟/index.md)）。
    2. **`CS 451` — *Data-Intensive Distributed Computing***：BCS Data Science 必修大数据系统课（Jimmy Lin 主讲），讲授 MapReduce 与 Apache Spark 执行引擎、分布式图算法、流式计算、大规模文本检索与现代数据仓库架构（站内对应：[现代大规模数据栈](../并行与分布式数据系统/Modern-Data-Systems.md) / [MIT 6.5840](../并行与分布式数据系统/MIT65840.md)）。
    3. **`STAT 441` + `STAT 444` vs. `CS 480` + `CS 485`**：统计系把统计学习拆为分类（`STAT 441`）与高级回归（`STAT 444`）两门重课；CS 系则分设现代 ML/DL 算法（`CS 480`）与统计学习理论基础（`CS 485`，VC 维、Rademacher 复杂度与在线学习）。
    4. *优化与基础映射*：`MATH 235` 可对照 [MIT 18.065](../数学进阶/MIT18065.md)；`CO 250` 与 `CO 463` 分别对应 [MIT 15.053（对标 MS&E 111）](../统计决策与运筹/MSE111-15053.md) 与 [Stanford EE364A](../最优化与运筹/EE364A.md)；`CS 348` 对应 [UCB CS186](../数据库系统/CS186.md) / [CMU 15-445](../数据库系统/CMU15445.md)。

---

## 三、 对自学者的参考与取舍

* **值得借鉴的模块与设计**
    * **用四门核心课锁定全栈骨架**：UMich 要求无论偏向算法还是业务分析，都必须完成数据结构与算法（`EECS 281`）、应用回归（`STATS 413`）、数据库或分布式 Web 系统（`EECS 484/485`）与机器学习（`EECS 445` / `STATS 415`）。这一组合兼顾工程落地与统计诊断，适合作为偏工程自学者检查知识盲区的基准清单。
    * **非科班跨领域的模块化组装思路**：UW 的“原主修 + 六维 DS 模块”说明，未必需要从零复刻完整四年制 DS 学位。已有经济、生物、心理或社科背景的学习者，可以直接围绕编程、数据管理、统计推断、机器学习、[UW CSE 442 数据可视化](../数据可视化/UWCSE442.md) 与数据伦理补齐短板。
    * **把计算统计与独立优化作为进阶跳板**：Waterloo 的 `STAT 341` 与 `CO` 优化序列展示了一条向基础设施、MLSys 或算法研究靠拢的路径（详见 [DS 学习规划中的 ETH/北大基础先修路线](../DS学习规划.md)）。
* **自学时的裁剪与平衡**
    * **系统底层课可按方向取舍**：Waterloo BCS 强制要求的编译器手写（`CS 241`）、计算机组成（`CS 251`）与操作系统内核（`CS 350`），以及 UMich 工学院的物理、化学公共课，主要服务于传统 CS 或工科通识认证；若目标不是底层基础设施或 [机器学习系统（CMU 10-414）](../机器学习系统/CMU10414.md)，自学者可优先把时间投入到数据库、分布式数据栈与统计建模上。
