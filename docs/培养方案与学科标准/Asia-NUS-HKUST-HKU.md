# 亚洲英语教学圈三大标杆本科数据科学培养方案：NUS、HKUST 与 HKU

> **调研覆盖范围**：
> 1. **新加坡国立大学（National University of Singapore, NUS）**：
>    - `BSc (Hons) in Data Science and Analytics (DSA)`（人文与理学院 CHS 旗下，统计与数据科学系 + 数学系 + 计算机学院三方共建；含 2026 新队列向 *Data Science and Applied AI* 演进脉络）
>    - 跨学科旗舰学位 `BSc (Hons) in Data Science and Economics (DSE, XDP)`（数据科学与经济学深度耦合范式）
> 2. **香港科技大学（HKUST）**：
>    - `BSc in Data Science and Technology (DSCT)`（理学院数学系 `MATH` + 工学院计算机科学与工程系 `CSE/COMP` 跨院联合硬核培养）
> 3. **香港大学（HKU）**：
>    - 新组建的**计算与数据科学学院（School of Computing and Data Science, SCDS）**双翼架构：工科翼 `Bachelor of Engineering in Data Science and Engineering [BEng(DS&E)]` vs 统计精算翼 `Bachelor of Statistics / BSc (Major in Decision Analytics & Risk/Actuarial Data Science)`

---

## 一、 亚洲顶尖英语高校的数据科学制度背景：四年制“北美宽口径 + 英联邦深专业”混血优势

新加坡国立大学（NUS）与香港三大名校（以 HKUST、HKU 为代表）在高等教育制度上处于一个极为独特的生态位：
- **学制底座承袭美式四年制（4-Year Honours Curriculum）**：包含全校通识核心（如 NUS CHS Common Curriculum、HKUST Common Core 30 学分、HKU UG5 54 学分），允许学生辅修第二专业、跨院选课及开展整学期企业实习。
- **专业核心课承袭英联邦高密度数理考核传统**：与部分北美公立大学本科课程“重作业体验、轻期末理论推导”不同，NUS 与港校的专业必修课保留了英式高权重闭卷大考与严格的先修锁链，且高度对接亚太金融中心、智慧城市物流与科技产业需求。
- **院系治理迭代速度极快**：例如 NUS 专门将原统计系更名为 **Department of Statistics and Data Science** 并推出跨学部旗舰 **DSE（数据科学与经济学）**；HKU 更是在近年直接打破百年理学院与工学院藩篱，将**计算机科学系**与**统计及精算学系**合并组建统一的 **School of Computing and Data Science (SCDS)**。

---

## 二、 新加坡国立大学（NUS）：`DSA` 与跨学科旗舰 `DSE` 培养方案深度拆解

### 1. `BSc (Hons) in Data Science and Analytics (DSA)`：统计、数值计算、凸优化与行业感知的四维咬合

NUS 的 `DSA`（主修核心要求 60 Units，全学位 160 Units；*注：自 AY2026/27 入学队列起升级迭代为 Data Science and Applied AI [DSAAI]，但其历经近十年打磨的 `DSA1101–426x` 课程序列仍是全亚洲结构最精密的本科 DS 范本*）由**统计与数据科学系（DSDS）**、**数学系（Math）**与**计算机学院（SoC）**三方精密咬合而成。

#### （1）官方原始课程模块架构与逐级进阶脉络

| 培养层级 | 模块职能分类 | 官方必修/核心课号序列 | 设计意图与结构巧思 |
| :--- | :--- | :--- | :--- |
| **Level 1000**<br>（大一启蒙与编程） | 数据素养 + 计算与微积分线代基石 | `DSA1101` + `CS1010S` + `MA2001` + `MA2002` | 大一即用 R 语言走通真实案例建模（`DSA1101`），同步用 Python（`CS1010S`）与数学系标准线代/微积分打底。 |
| **Level 2000**<br>（大二数理与工具双翼） | 概率统计理论 + 数据结构算法 + **两大 Essential Tools** | `ST2131` → `ST2132` + `MA2104`/`MA2311` + `CS2040` + **`DSA2101` & `DSA2102`** | **极具辨识度的“工具双子星”**：一边练可视化与脏数据清洗（`DSA2101`），一边强制专修**数值计算与矩阵分解算法**（`DSA2102`）！ |
| **Level 3000**<br>（大三模型、优化与实战） | 回归建模 + 机器学习 + **凸优化工具** + **行业实战闭环** | `ST3131` + `CS3244` + **`DSA3102`** + **`DSA3101`** | **教科书级大三配置**：把**凸优化（`DSA3102`）**列为全体本科生强制必修课！同时在 `DSA3101` 中以企业真实项目串联前三年所学。 |
| **Level 4000 & Specialisations**<br>（大四高阶分流与行业推理） | `List A`（DSA 高阶与行业案例）+ `List B1/B2`（CS/MA/ST 纵深）+ 毕业论文/实习 | `DSA4211` / `DSA4212` + **`DSA4261`–`DSA4266`** + `CS4225` / `MA3252` / `ST4248` + `DSA4199` / `DSA4288` | 提供两大官方专修方向（**Operations Research 运筹优化方向** vs **Statistical Methodology 统计方法论方向**），并独创 6 门分行业的 **Sense-making Case Analysis** 案例课。 |

---

#### （2）NUS `DSA` 真实官方课程详单（附课号与核心内容剖析）

| 知识板块 | 官方课号 | 官方课程名称 | 核心教学内容与亮点说明 |
| :--- | :--- | :--- | :--- |
| **DSA 核心序列**<br>（从导论到凸优化与规模化推断） | `DSA1101` | **Introduction to Data Science** | 基于 R 语言讲授数据科学方法论全貌、基础概率统计、交叉验证、KNN/决策树/朴素贝叶斯/回归/聚类及商业医疗案例。 |
| ↳ *DSA 核心序列* | `DSA2101` | **Essential Data Analytics Tools: Data Visualisation** | 数据清洗管道、关系数据整理（Tidy Data）、图形语法（`ggplot2`）、探索性数据分析（EDA）与可复现数据叙事。 |
| ↳ *DSA 核心序列* | `DSA2102` | **Essential Data Analytics Tools: Numerical Computation** | **罕见的本科必修数值硬课**：浮点误差分析、LU/QR/Cholesky/SVD 矩阵分解算法实现、最小二乘数值稳定性、特征值迭代求解与非线性方程求根。 |
| ↳ *DSA 核心序列* | `DSA3102` | **Essential Data Analytics Tools: Convex Optimisation** | **本科必修凸优化**：凸集与凸函数判定、凸优化标准型、拉格朗日对偶与 KKT 条件、梯度下降/牛顿法/投影与近端算法在 ML 拟合中的应用。 |
| ↳ *DSA 核心序列* | `DSA3101` | **Data Science in Practice** | 容器化部署（Docker）、Git 团队协作、端到端企业级项目开发（联合交通、医疗、银行合作伙伴的真实业务问题）。 |
| **List A 高阶核心**<br>（4000 级统计与大规模优化） | `DSA4211` | **High-Dimensional Statistical Analysis** | $p \gg n$ 高维统计推断：多重假设检验（FDR 控制）、Ridge/Lasso/Elastic Net 稀疏恢复、高维协方差矩阵估计与降维理论。 |
| ↳ *List A 高阶核心* | `DSA4212` | **Optimisation for Large-Scale Data-Driven Inference** | `DSA3102` 的高阶续作：大规模随机梯度（SGD）、坐标下降（Coordinate Descent）、ADMM、矩阵补全与深度学习非凸优化实战。 |
| **List A 独创行业推理**<br>（最多选 2 门计入主修） | `DSA4261`–`DSA4266` | **Sense-making Case Analysis** 系列：<br>- `4261` *Logistics and Transport*<br>- `4262` *Health and Medicine*<br>- `4263` *Business and Commerce*<br>- `4264` *Public Policy and Society*<br>- `4265` *Economics and Finance*<br>- `4266` *Science and Technology* | **NUS 最具原创性的教学发明**：不教新公式，专门训练“如何把模糊的行业业务痛点转化为可计算的数学/统计问题（Problem Formulation & Sense-making）”，由行业高管与教授双导师带领进行高强度 Hackathon 式案例攻坚。 |
| **数学与运筹优化支柱**<br>（含 OR 专修方向） | `MA2001` / `MA2002` / `MA2104` | **Linear Algebra I** / **Calculus** / **Multivariable Calculus** | 数学系原版微积分与线性代数底座。 |
| ↳ *运筹优化选修 (List B)* | `MA3252` | **Linear and Network Optimisation** | **Operations Research 专修核心**：单纯形法、线性规划对偶与敏感性分析、网络流优化（最大流/最小费用流）及其在供应链与平台调度中的应用（另有 `CS4234 Optimisation Algorithms` 处理离散/NP-Hard 组合优化）。 |
| **统计理论支柱**<br>（含统计方法专修） | `ST2131` / `ST2132` / `ST3131` | **Probability** → **Mathematical Statistics** → **Regression Analysis** | 贯穿大二大三的三级统计主干链：概率分布与极限定理 → 点估计/假设检验/似然比理论 → 线性回归诊断与变量选择。 |
| ↳ *高阶统计选修 (List B1)* | `ST3248` → `ST4248` / `ST4234` | **Statistical Learning I & II** / **Bayesian Statistics** | 统计系视角的核方法、样条、广义可加模型、树集成，以及贝叶斯先验构造与 MCMC 计算统计（另有 `ST3236`/`MA3238` 随机过程）。 |
| **计算机与大数据系统**<br>（SoC 核心与 List B2） | `CS1010S` → `CS2040` → `CS3244` | **Programming Methodology** → **Data Structures & Algorithms** → **Machine Learning** | SoC 严苛的编程与数据结构算法训练，衔接计算机学院标准机器学习核心课。 |
| ↳ *系统进阶 (List B2)* | `CS2102` → `CS4225` | **Database Systems** → **Big Data Systems for Data Science** | 选修 `CS4225`（Hadoop/Spark/分布式图计算与流处理优化）前须先修数据库系统 `CS2102`（官方贴心标注为 *List B2: Courses with Hidden Prerequisites*，提醒学生提前规划底层数据库先修课）。 |

---

### 2. 跨学科王牌标杆：`BSc (Hons) in Data Science and Economics (DSE)`（XDP 跨学科学位）
针对金融科技、平台经济（如 Grab、Shopee、字节跳动）与公共政策对**“既懂大规模机器学习与凸优化，又精通结构计量经济学与因果机制设计”**的复合人才需求，NUS 推出了录取门槛极高的跨学科旗舰项目 **DSE**。它绝非“半个 DS + 半个经济”的简单拼凑，而是专门开发了 `DSE` 专属融合课号：
- **数理与计算底座完全不缩水**：保留 `MA2001/2002/2104`、`ST2131/2132`、`CS1010S/2040` 以及 DSA 工具三剑客 **`DSA2101`（可视化）+ `DSA2102`（数值计算）+ `DSA3102`（凸优化）**！
- **经济学与现代计量经济学主干**：强制修读中高级微观与宏观经济分析（`EC2101`、`EC2102`、`EC3101`、`EC3102`）以及高阶计量序列 **`EC3303` / `EC3304 Econometrics I & II`** 与 `EC4305 Applied Econometrics`（深入内生性处理、面板数据、工具变量 IV、断点回归与宏观金融时间序列）。
- **三门专属跨界粘合课（Integrative DSE Modules）**：
  - `DSE1101` **Introductory Data Science for Economics**（大一上：直接以金融市场与宏观经济数据集切入 R 数据科学建模）；
  - `DSE3101` **Practical Data Science for Economics**（大三下：承接央行、金融机构与电商平台的定价、风控、政策评估真实课题）；
  - `DSE4101` **Capstone Project in Data Science and Economics**（大四毕业设计：用现代 ML + 因果计量解决前沿经济金融问题）。

---

## 三、 香港科技大学（HKUST）：`BSc in Data Science and Technology (DSCT)` 培养方案拆解

### 1. 学科基因：理学院数学系（`MATH`）与工学院计算机系（`COMP`）的“50:50 硬核共治”
香港科技大学的 **`BSc in Data Science and Technology (DSCT)`** 是大中华区最早落地、数理与工程平衡感极佳的跨学院联合学士学位（由理学院数学系与工学院计算机科学与工程系共同管理，毕业总学分 ≥ 120 Credits）。
- 与许多高校“挂在统计系下面象征性修两门 Python 课”不同，HKUST DSCT 要求学生**完整走完工学院 CSE 系的 C++ 面向对象数据结构与算法主干链**（`COMP 2011` → `COMP 2012` → `COMP 2711` → `COMP 3711`），同时**完整走完理学院数学系的矩阵计算、概率、统计推断与回归主干链**！

### 2. 官方课程模块结构与真实课号详单

| 官方模块分类 | 学分占比 | 官方真实课号与课程名称 | 核心内容与硬核程度说明 |
| :--- | :---: | :--- | :--- |
| **1. Major Pre-requisites**<br>（入系先修基石） | ~9–10 Credits | - 微积分序列：`MATH 1013` **Calculus I** + `MATH 1014` **Calculus II**（或荣誉微积分 `MATH 1023/1024`）<br>- 编程导论：`COMP 1023` **Introduction to Python Programming**（旧版兼容 `COMP 1021`） | 大一学院制（School-based）分流考核核心依据，成绩优异者方可竞争进入 DSCT。 |
| **2. Core Mathematics (`MATH`)**<br>（数学与统计必修主干） | ~24–25 Credits | - `MATH 2023` **Multivariable Calculus**（多元微积分）<br>- `MATH 2121` **Linear Algebra**（或荣誉抽代线代 `MATH 2131`）<br>- `MATH 2411` **Applied Statistics**（应用统计基础）<br>- `MATH 2421` **Probability**（或荣誉概率论 `MATH 2431`）<br>- `MATH 3322` **Matrix Computation**（**矩阵计算**：高斯消元扰动分析、最小二乘正交化、特征值 QR 算法与奇异值计算）<br>- `MATH 3332` **Data Analytic Tools**（实用统计与数据分析软件工具链）<br>- `MATH 3423` **Statistical Inference**（数理统计推断：MLE、UMVUE、Neyman-Pearson 检验）<br>- `MATH 3424` **Regression Analysis**（多元回归、共线性诊断、变量选择与广义线性模型导论） | **两大镇系亮点**：① 与 NUS `DSA2102` 和爱丁堡 `MATH10098` 不谋而合，将 **`MATH 3322 Matrix Computation`（数值矩阵计算）**列为全员必修！② 概率、应用统计、统计推断、回归分析四门课层层递进，统计底子极厚。 |
| **3. Core Computer Science (`COMP`)**<br>（计算机工程必修主干） | ~15 Credits | - `COMP 2011` **Programming with C++**（指针、内存管理、递归与底层编程）<br>- `COMP 2012` **Object-Oriented Programming and Data Structures**（C++ 泛型、继承多态、树/图核心数据结构实现）<br>- `COMP 2711` **Discrete Mathematical Structures for Computer Science**（离散数学、计数、图论与逻辑证明）<br>- `COMP 3711` **Design and Analysis of Algorithms**（分治、贪心、动态规划、图算法与 NP 完全性） | **绝不降维照顾**：DSCT 学生与纯 CS 本科生同堂用 **C++** 死磕内存、面向对象数据结构与高级算法分析，工程代码能力远超只会写脚本的常规统计系学生。 |
| **4. Cross-Disciplinary ML & FYP**<br>（机器学习核心与毕业设计） | 6–9 Credits | - 机器学习二选一：`COMP 4211` **Machine Learning**（偏算法与深度模型） **或** `MATH 4432` **Statistical Machine Learning**（偏统计学习理论）<br>- 毕业设计（Capstone FYP）：`COMP 4981` / `COMP 4981H` / `COMP 4910`（校企合作带薪实习毕设） **或** `MATH 4995` **Capstone Project in Data Science**<br>- `DSCT 4900` **Academic and Professional Development**（贯穿四年的 0 学分必修职业与学术研讨跟踪课） | 允许学生根据自身倾向选择偏 CS 系统工程或偏数学统计理论的机器学习主课及毕业课题。 |
| **5. Data Science Electives**<br>（专业深度选修课池，须兼顾 COMP 与 MATH 配额） | 12 Credits<br>（通常 4 门高阶课） | **COMP 选修池代表**：<br>- `COMP 3311` **Database Management Systems**（关系数据库内核与 SQL）<br>- `COMP 4331` **Data Mining** & `COMP 4332` **Big Data Mining and Management**（大规模数据挖掘与流数据管理）<br>- `COMP 4651` **Cloud Computing and Big Data Systems**（云原生虚拟化、Hadoop/Spark 分布式架构）<br>- `COMP 4221` **Introduction to Natural Language Processing** / `COMP 4471` **Deep Learning in Computer Vision**<br>**MATH 选修池代表**：<br>- `MATH 4335` **Introduction to Optimization**（线性与非线性规划、凸性、最优性条件与优化算法）<br>- `MATH 4336` **Introduction to Mathematics of Image Processing**（小波、变分法与图像处理数学模型）<br>- `MATH 4424` **Multivariate Analysis**（多元正态分布、MANOVA、因子分析、典型相关与判别分析）<br>- `MATH 4425` **Introductory Time Series**（时间序列分析） | 选修规则强制要求在 `COMP` 与 `MATH` 两侧均衡取课，确保学生在数据库/云计算大数据系统与最优化/多元统计/时间序列上不留短板。 |

---

## 四、 香港大学（HKU）：计算与数据科学学院（SCDS）整合下的“工科翼 vs 统计精算翼”

香港大学在数据科学本科布局上最具标志性的制度创新，是将原工学院**计算机科学系**与原理学院声名显赫的**统计及精算学系（SAAS）**整合进全新的跨学部学院——**School of Computing and Data Science (SCDS，计算与数据科学学院)**，并在其下保留了**工科工程导向**与**统计决策/精算导向**两条高度互补的四年制（240 Credits）培养路线。

### 1. 工科翼：`Bachelor of Engineering in Data Science and Engineering [BEng(DS&E)]`
该学位面向大规模数据系统工程、人工智能研发与金融科技底层架构，每门标准课为 **6 HKU Credits**（总计 240 Credits，其中专业核心与专业选修约 96–114 Credits + 12 Credits 实习与毕业设计）：

- **数学与统计底座（MATH & STAT Core，24–30 Credits）**：
  - `MATH1013` **University Mathematics II**（微积分基础）
  - `MATH2014` **Multivariable Calculus and Linear Algebra**（多元微积分与线性代数；数理强化线可替换为 `MATH2101 Linear Algebra I` + `MATH2211 Multivariable Calculus`）
  - `MATH3900` / 最优化相关核心模块（*Optimization for AI* / 数值与连续优化）
  - `STAT2601` **Probability and Statistics I**（6 学分：随机变量、联合分布、矩与期望）
  - `STAT2602` **Probability and Statistics II**（6 学分：Cramér-Rao 下界、Fisher 信息量、极大似然估计 MLE、Neyman-Pearson 引理与似然比检验）
- **计算机与数据工程核心（ENGG & COMP Core，42+ Credits）**：
  - `ENGG1330` **Computer Programming I**（Python 编程）+ `ENGG1340` **Computer Programming II**（C++ 与 Linux 工具链）
  - `COMP2501` **Introduction to Data Science and Engineering**（Python 数据获取、预处理、EDA、预测建模与可视化全链路导论）
  - `COMP2502` **Computing Fundamentals** / `COMP2119` **Introduction to Data Structures and Algorithms**（面向对象抽象、栈/队列/树/图与算法复杂度分析）
  - `COMP3278` **Introduction to Database Management Systems**（关系数据模型、事务管理与索引优化）
  - `COMP3314` **Machine Learning**（监督/无监督学习算法与神经模型评估）
- **高阶工程与跨界选修池（Advanced Discipline Electives）+ 强制实习与毕设**：
  - **大数据与物联网系统**：`COMP3513` **Big Data Systems**、`COMP3323` **Advanced Database Systems**、`COMP3516` **Data Analytics for IoT**（传感器流数据与边缘智能分析）
  - **AI 与视觉/语言**：`COMP3270` **Artificial Intelligence**、`COMP3317` **Computer Vision**、自然语言处理与深度学习高阶课
  - **金融科技（FinTech `FITE` 跨选特色）**：得益于香港国际金融中心地位，学生可直接选修 `FITE3010` **Big Data and Data Mining**、`FITE2010` **Distributed Ledger and Blockchain** 等金融数据工程模块
  - **实战闭环**：强制要求完成暑期/学期行业实习（**Professional Internship**）+ 跨学年毕业设计（**Capstone Project**，合计 12 Credits）。

---

### 2. 统计与决策精算翼：`Bachelor of Statistics (Decision Analytics / Risk Management)` & `BSc(ActuarSc)`
作为亚洲历史最悠久、实力最强的统计与精算重镇之一，HKU 统计系主导的 **Decision Analytics（决策分析 / 统计决策科学）** 提供了与工科 DS&E 截然不同的**高浓度统计建模视角**（课号前缀 `STAT` / 新架构部分同步为 `SDST`）：

| 课程进阶阶段 | 官方课号 | 官方课程名称（每门 6 Credits） | 核心方法论与能力聚焦 |
| :--- | :--- | :--- | :--- |
| **大一至大二数理统计基座** | `STAT2601` & `STAT2602` | **Probability and Statistics I & II** | 连续两学期的硬核数理概率与参数推断（含充分性、Fisher 信息、Neyman-Pearson 最优检验），配齐微积分/高等线代与计算机编程。 |
| **大三核心建模与机器学习** | `STAT3600` | **Linear Statistical Analysis** | 线性模型的矩阵几何推导、最小二乘投影、置信域构造、残差诊断、多重共线性与方差分析（ANOVA）。 |
| ↳ *大三核心* | `STAT3612` (`SDST3612`) | **Statistical Machine Learning** | 从统计视角重构现代机器学习：Ridge/Lasso 正则化路径、GAM 广义可加模型、随机森林与梯度提升、PCA、聚类与深度学习可解释性（Python/R）。 |
| ↳ *大三选修/核心* | `STAT3622` | **Data Visualization** | 基于统计图形语法（`ggplot2`）与交互式 Web 仪表盘（R Shiny）的时空、文本及多维统计可视化设计。 |
| **大四高维、时序与大数据分析** | `STAT4601` | **Time-Series Analysis** | 平稳随机过程、ACF/PACF、ARMA/ARIMA 与季节性预测模型识别、MLE 估计与 Ljung-Box 诊断（强对接宏观金融预测）。 |
| ↳ *大四高阶* | `STAT4602` | **Multivariate Data Analysis** | 多元正态理论、MANOVA、偏相关与典型相关分析（CCA）、主成分与因子分析（Factor Analysis）、判别分类。 |
| ↳ *大四核心收官* | `STAT4609` (`SDST4609`) | **Big Data Analytics** | 面向海量非结构化日志、社交网络与文本的高阶分析：推荐系统矩阵分解、链接与社交网络分析、主题模型与情感分析、深度学习与强化学习实战。 |

> **与精算/风险管理的独特共振**：在 HKU SCDS 体系内，上述统计数据科学核心课群与 `BSc in Actuarial Science`（精算学）及 `Risk Management`（风险管理）高度互通，学生可自由叠加**生存分析（Survival Analysis）、随机过程、衍生品定价与金融风险度量**课程，形成极具香港特色的“统计机器学习 + 量化风控精算”复合技能树。

---

## 五、 亚洲标杆与欧美培养模式的横向对比及核心亮点点评

综合对比 NUS、HKUST、HKU 三校培养方案与北美（Berkeley/CMU）及欧洲（ETH/Oxford/UCL）体系，亚洲顶尖本科 DS 培养方案呈现出四大鲜明的教育学亮点：

### 1. “数值矩阵计算（Numerical / Matrix Computation）”在本科低中年级全员强制必修
这是在对比中发现的一个极其惊艳的共性：
- **NUS DSA** 在大二强制全体学生必修 **`DSA2102 Essential Data Analytics Tools: Numerical Computation`**；
- **HKUST DSCT** 在大二/大三强制全体学生必修 **`MATH 3322 Matrix Computation`**（无独有偶，英国爱丁堡也在大三强制必修 `MATH10098 Numerical Linear Algebra`）。
- **深度点评**：北美许多本科 DS 项目只教*抽象线性代数*（向量空间与特征值定义），然后直接跳到调用 `scikit-learn` / `PyTorch`；学生根本不知道为什么直接求矩阵逆 $(X^TX)^{-1}X^Ty$ 在病态共线性下会数值爆炸，也不懂 QR 分解、Cholesky 分解与奇异值截断的浮点稳定性。**“抽象线性代数 + 数值矩阵计算”的双课配置，是《DS自学指南》极其值得吸纳的黄金设计！**

### 2. 把“凸优化与运筹学（Convex Optimization & Operations Research）”下沉为本科生标配
在欧洲 ETH/EPFL，凸优化是硕士阶段的核心重课；而 **NUS** 直接把 **`DSA3102 Convex Optimisation`** 做成了**本科大三全员必修核心课**，甚至进一步在大四提供 `DSA4212 Optimisation for Large-Scale Data-Driven Inference` 和结合 `MA3252 Linear and Network Optimisation` 的 **Operations Research 运筹专修通道**。这打通了“从数据预测（Predictive ML）”走向“最优资源配置与业务决策（Prescriptive Analytics / OR）”的最后一公里。

### 3. 从“跑通 Kaggle 指标”升级到“行业问题定义（Sense-making & Domain Formulation）”
普通数据科学课程最大的痛点是“给学生一张清洗好的干净 CSV 表和明确的 Target 列去刷准确率”，导致学生进入职场面对模糊业务诉求时束手无策。
- **NUS** 用 `DSA3101 Data Science in Practice`（含 Docker 工程化协作）叠加独树一帜的 **`DSA4261–4266 Sense-making Case Analysis` 六大行业案例分析课**，专门训练学生从物流调度、临床医疗、公共政策、商业金融的一团乱麻中“定义问题”的能力；
- **NUS DSE** 与 **HKU SCDS** 则把**经济学因果计量（Econometrics）**、**金融科技（FinTech）**和**精算风控（Actuarial & Risk Analytics）**直接编织进课程选修网络，彻底杜绝了“脱离领域空谈算法”。

### 4. 毫不妥协的底层计算机工程底座（尤以 HKUST 与 HKU BEng 为代表）
HKUST `DSCT` 要求所有数据科学本科生与纯 CS 学生同标准完成 **C++ 编程（`COMP 2011`）→ C++ 面向对象与数据结构（`COMP 2012`）→ 离散数学（`COMP 2711`）→ 算法设计与分析（`COMP 3711`）**，辅以数据库与云计算大数据系统选修。这证明了：**优秀的数据科学本科教育绝不需要以牺牲底层系统与算法严谨性为代价**。

---

## 六、 官方参考资料与溯源线索

1. **新加坡国立大学（NUS）**：
   - Department of Statistics and Data Science — Major in Data Science and Analytics (DSA) 官方培养大纲（含 `DSA1101–4266`, `List A`, `List B1/B2` 完整矩阵）：<https://www.stat.nus.edu.sg/prospective-students/undergraduate-programme/data-science-and-analytics/>
   - Cross-Disciplinary Programme (XDP) — Bachelor of Science in Data Science and Economics (DSE) 课程手册：<https://www.chs.nus.edu.sg/programmes/dse/>
   - NUS 官方全校课程大纲与先修链检索平台（NUSMods）：<https://nusmods.com/>
2. **香港科技大学（HKUST）**：
   - BSc in Data Science and Technology (DSCT) 官方网站与各届 Curriculum / Major Requirements：<https://dsct.hkust.edu.hk/>
   - HKUST Undergraduate Course Catalog（可按前缀检索 `MATH 2411–4432`, `COMP 2011–4651`, `DSCT 4900`）：<https://prog-crs.hkust.edu.hk/ugcourse>
3. **香港大学（HKU）**：
   - HKU School of Computing and Data Science (SCDS) 官方主页（统筹 `BEng(DS&E)`、`Bachelor of Statistics / Decision Analytics`、`BSc(ActuarSc)` 等）：<https://www.cds.hku.hk/>
   - Regulations and Syllabuses for `BEng in Data Science and Engineering`（检索 `COMP2501`, `COMP3314`, `COMP3513`, `STAT2601/2602`）：<https://www.engg.hku.hk/> / <https://www.cds.hku.hk/>
   - Department of Statistics and Actuarial Science (SAAS) Course Syllabuses（检索 `STAT2601–STAT4609` / `SDST` 系列详细大纲）：<https://saasweb.hku.hk/current/ug_course.php>
