# 亚洲三校数据科学培养方案（NUS · HKUST · HKU）

> **覆盖院校与学位**：NUS `BSc (Hons) DSA / DSAAI` & `DSE`（`Pool A`）｜ HKUST `BSc Data Science and Technology (DSCT)`（`Pool A`）｜ HKU `SCDS`：`BEng(DS&E)` / `BEng(AI&DataSc)` & `Bachelor of Statistics`（`Pool A`）  
> **核对基准**：NUS `AY2026/27` 演进口径、HKUST 与 HKU SCDS 现行本科目录（2026-12 复核）  
> **官方直达**：
>
> - **NUS**：[DSA 官方培养大纲](https://www.stat.nus.edu.sg/prospective-students/undergraduate-programme/data-science-and-analytics/) ｜ [DSE 跨学科手册](https://www.chs.nus.edu.sg/programmes/dse/) ｜ [全校课表 NUSMods](https://nusmods.com/)
> - **HKUST**：[DSCT 官方网站](https://dsct.hkust.edu.hk/) ｜ [本科课程目录](https://prog-crs.hkust.edu.hk/ugcourse)
> - **HKU**：[SCDS 计算与数据科学学院](https://www.cds.hku.hk/) ｜ [SCDS 现行本科项目总览](https://www.cds.hku.hk/prospective-students/undergraduate/) ｜ [工程学院官网](https://www.engg.hku.hk/)

---

## 一、 区域脉络与三校横向对比

新加坡国立大学（NUS）、香港科技大学（HKUST）与香港大学（HKU）在亚太英语高教体系中兼具两种制度特点：一方面采用美式四年制荣誉本科学制（含校级通识核心，如 NUS CHS Common Curriculum、HKUST Common Core 30 学分、HKU UG5 54 学分），为跨院选课、辅修第二专业与整学期企业实习留出空间；另一方面，专业必修课保留了英联邦体系的高密度数理考核与严格先修约束，并与亚太金融、物流及科技产业需求紧密对接。

在院系治理上，三校的迭代节奏也较快：NUS 将统计系更名为统计与数据科学系（DSDS），并推出跨学部旗舰 `DSE`；HKU 近年打破理学院与工学院的传统界限，将计算机科学系与统计及精算学系整合为统一的计算与数据科学学院（SCDS）。从课程内容看，三校一个突出共性是将**数值矩阵计算**、**本科凸优化**或**完整 C++ 数据结构与算法链**前移为本科核心必修。

| 高校与代表学位 | 主导院系 | 核心培养特色 | 对自学者最有价值的环节 |
| :--- | :--- | :--- | :--- |
| **NUS (新加坡国立)**<br>`BSc (Hons) DSA` & `DSE` | 统计与数据科学系（DSDS）+ 数学系 + 计算机学院（SoC）（DSE 联合经济系） | 本科全员必修数值计算与凸优化；设运筹优化与统计方法两大专修；独创 6 门分行业案例推理课（Sense-making） | `DSA2102`（数值计算）、`DSA3102`（本科凸优化）、`DSA3101`（Docker 团队实战）与 `DSA4261–4266` 问题定义训练 |
| **HKUST (香港科大)**<br>`BSc in Data Science and Technology (DSCT)` | 理学院数学系（`MATH`）+ 工学院计算机系（`COMP`）（50:50 共治） | 与纯 CS 同堂完成 C++ 内存、OOP、数据结构与算法分析，同步走完矩阵计算、概率、推断与回归四级统计链 | `MATH 3322`（矩阵计算必修）与毫不缩水的 `COMP 2011/2012/2711/3711` 计算机工程骨架 |
| **HKU (香港大学)**<br>`BEng(DS&E)` & `Bachelor of Statistics (Decision Analytics)` | 计算与数据科学学院（SCDS，合并原 CS 系与统计精算系 SAAS） | 工科数据系统翼（覆盖 DB、大数据、IoT 与 FinTech 跨选）与统计决策/精算风控翼双线并行，强制行业实习与毕设 | 工科与统计精算两条清晰互补路线，以及与金融科技（`FITE`）、风控精算结合的应用接口 |

---

## 二、 三校培养方案详单

切换下方选项卡查看各校的学科沿革、原始模块划分、真实课号与站内对应课程：

=== "NUS (新加坡国立)"

    **学科沿革与定位**

    新加坡国立大学（NUS）人文与理学院（CHS）旗下的 **`BSc (Hons) in Data Science and Analytics (DSA)`**（主修核心 60 Units，全学位 160 Units）由统计与数据科学系（DSDS）、数学系（Math）与计算机学院（SoC）三方共建。自 AY2026/27 入学队列起，项目进一步演进为 *Data Science and Applied AI (DSAAI)*，但历经多年打磨的 `DSA1101–4266` 课程序列仍是亚洲结构最为规整的本科数据科学样本之一。

    此外，面向金融科技、平台经济与公共政策对“机器学习 + 结构计量因果”复合背景的需求，NUS 还推出了录取门槛极高的跨学科学位 **`BSc (Hons) in Data Science and Economics (DSE, XDP)`**。

    **1. `DSA` 官方逐级进阶架构（Level 1000–4000）**

    | 培养层级 | 模块职能 | 官方核心课号序列 | 培养节奏与结构亮点 |
    | :--- | :--- | :--- | :--- |
    | **Level 1000**<br>（大一启蒙） | 数据素养 + 编程 + 数学底座 | `DSA1101` + `CS1010S` + `MA2001` + `MA2002` | 大一即用 R 走通真实案例建模（`DSA1101`），并行完成 Python 编程（`CS1010S`）与数学系标准线代/微积分 |
    | **Level 2000**<br>（大二双翼） | 概率统计 + 数据结构 + 两门工具必修 | `ST2131` → `ST2132` + `MA2104`/`MA2311` + `CS2040` + `DSA2101` & `DSA2102` | 一侧练数据清洗与可视化（`DSA2101`），另一侧强制专修**数值计算与矩阵分解算法**（`DSA2102`） |
    | **Level 3000**<br>（大三深化） | 回归 + ML + 凸优化 + 企业实战 | `ST3131` + `CS3244` + `DSA3102` + `DSA3101` | 把**凸优化（`DSA3102`）**列为全员必修，并用 `DSA3101` 企业真实项目串联前三年所学 |
    | **Level 4000 & Specialisations** | `List A` 高阶与行业推理 + `List B1/B2` 纵深 + 论文/实习 | `DSA4211` / `DSA4212` + `DSA4261`–`DSA4266` + `CS4225` / `MA3252` / `ST4248` + `DSA4199` / `DSA4288` | 设两大官方专修方向（**Operations Research 运筹优化** vs. **Statistical Methodology 统计方法论**）与 6 门行业案例推理课 |

    **2. `DSA` 真实官方课程详单与站内映射**

    | 知识板块 | 官方课号 | 官方课程名称 | 核心教学内容与站内映射 |
    | :--- | :--- | :--- | :--- |
    | **DSA 原生主干** | `DSA1101` | **Introduction to Data Science** | 基于 R 的数据科学方法论、基础概率统计、交叉验证、KNN/决策树/朴素贝叶斯/回归/聚类及医疗商业案例（站内参考：[UCB Data 8](../数据科学导论/Data8.md)） |
    | ↳ *原生主干* | `DSA2101` | **Essential Data Analytics Tools: Data Visualisation** | 清洗管道、整洁数据（Tidy Data）、`ggplot2` 图形语法、EDA 与可复现叙事（站内对应：[UW CSE 442](../数据可视化/UWCSE442.md)） |
    | ↳ *原生主干* | `DSA2102` | **Essential Data Analytics Tools: Numerical Computation** | 浮点误差分析、LU/QR/Cholesky/SVD 矩阵分解实现、最小二乘数值稳定性、特征值迭代与非线性求根（站内对应：[数值线性代数与科学计算](../数学进阶/Numerical-Analysis.md) / [MIT 18.065](../数学进阶/MIT18065.md)） |
    | ↳ *原生主干* | `DSA3102` | **Essential Data Analytics Tools: Convex Optimisation** | 凸集与凸函数判定、标准型、拉格朗日对偶与 KKT 条件、梯度下降/牛顿法/投影与近端算法（站内对应：[Stanford EE364A](../最优化与运筹/EE364A.md)） |
    | ↳ *原生主干* | `DSA3101` | **Data Science in Practice** | 容器化部署（[Docker](../必学工具/Docker.md)）、[Git](../必学工具/Git.md) 团队协作与对接交通、医疗、银行的端到端项目开发（站内参考：[可复现数据科学软件工程](../软件工程/Data-SWE-Reproducibility.md)） |
    | **List A 高阶与行业推理** | `DSA4211` / `DSA4212` | **High-Dimensional Statistical Analysis** / **Optimisation for Large-Scale Data-Driven Inference** | $p \gg n$ 多重检验（FDR）、Lasso/Elastic Net、高维协方差估计；大规模 SGD、坐标下降、ADMM 与矩阵补全（站内对应：[PKU 最优化方法](../最优化与运筹/PKU-Optimization.md)） |
    | ↳ *行业案例（最多计 2 门）* | `DSA4261`–`DSA4266` | **Sense-making Case Analysis**（`4261` 物流交通 / `4262` 医疗健康 / `4263` 商业贸易 / `4264` 公共政策 / `4265` 经济金融 / `4266` 科技） | 不教新公式，专门由行业导师与教授联合训练“把模糊业务痛点形式化为可计算数学/统计问题”的能力 |
    | **数学与运筹（OR 专修）** | `MA2001` / `2002` / `2104` & `MA3252` | **Linear Algebra I** / **Calculus** / **Multivariable Calculus** & **Linear and Network Optimisation** | 数学系原版底座；`MA3252`（单纯形、对偶、敏感性分析与网络流）为 OR 专修核心（另有 `CS4234` 离散组合优化；站内对应：[MIT 15.053（对标 MS&E 111）](../统计决策与运筹/MSE111-15053.md)） |
    | **统计理论（Stat 专修）** | `ST2131` → `ST2132` → `ST3131` & `ST3248`/`4248`/`4234` | **Probability** → **Mathematical Statistics** → **Regression Analysis**；**Statistical Learning I & II** / **Bayesian Statistics** | 三级统计主干链衔接高阶核方法、样条、GAM、树集成与 MCMC 贝叶斯（另有 `ST3236`/`MA3238` 随机过程；站内对应：[MIT 18.650](../数理统计/MIT18650.md)、[ISLP](../机器学习/ISLP.md)、[Aalto BDA3](../贝叶斯统计/Aalto-BDA3.md)） |
    | **计算机与系统（List B2）** | `CS1010S` → `CS2040` → `CS3244` & `CS2102` → `CS4225` | **Programming Methodology** → **DSA** → **ML**；**Database Systems** → **Big Data Systems for DS** | 官方在 `List B2` 中明确标注隐含先修关系：修读 `CS4225`（Hadoop/Spark/分布式图与流处理）前须先修 `CS2102` 数据库（站内对应：[UCB CS186](../数据库系统/CS186.md)、[现代大规模数据栈](../并行与分布式数据系统/Modern-Data-Systems.md)） |

    **3. 跨学科旗舰：`BSc (Hons) in Data Science and Economics (DSE)`**

    * **数理与计算底座完整保留**：修读 `MA2001/2002/2104`、`ST2131/2132`、`CS1010S/2040` 以及 `DSA2101`（可视化）+ `DSA2102`（数值计算）+ `DSA3102`（凸优化）。
    * **经济学与计量主干**：中高级微观与宏观经济（`EC2101/2102/3101/3102`）+ 计量经济学序列 `EC3303` / `EC3304`（*Econometrics I & II*）与 `EC4305`（*Applied Econometrics*，涵盖内生性、面板数据、工具变量 IV、断点回归与金融时序，站内对应 [因果推断](../因果推断与实验设计/Causal-Inference.md) 与 [MIT 14.310x](../领域数据科学/MIT14310x.md)）。
    * **三门专属跨界粘合课**：`DSE1101`（*Introductory DS for Economics*，直接用金融与宏观数据切入建模）、`DSE3101`（*Practical DS for Economics*，承接央行、金融机构与电商平台的定价风控课题）、`DSE4101`（*Capstone Project in DS and Economics*）。

=== "HKUST (香港科大)"

    **学科沿革与定位**

    香港科技大学的 **`BSc in Data Science and Technology (DSCT)`** 由理学院数学系（`MATH`）与工学院计算机科学与工程系（`CSE/COMP`）按对等比例跨院联合管理（毕业总学分 ≥ 120 Credits，含 30 学分 Common Core）。

    该方案没有为数据科学学生开设简化版计算机课，而是要求学生与纯 CS 本科生同堂完成从 C++ 指针内存、面向对象数据结构到算法设计与分析的完整链条，同时修完数学系的矩阵计算、概率论、数理统计推断与回归分析主干。

    **官方课程模块与真实课号详单**

    | 官方模块分类 | 学分参考 | 官方真实课号与课程名称 | 核心教学内容与站内映射 |
    | :--- | :---: | :--- | :--- |
    | **1. Major Pre-requisites**<br>（入系先修） | ~9–10 Cr | • `MATH 1013` **Calculus I** + `MATH 1014` **Calculus II**（或荣誉版 `MATH 1023/1024`）<br>• `COMP 1023` **Intro to Python Programming**（旧版 `COMP 1021`） | 大一学院制（School-based）分流考核核心依据 |
    | **2. Core Mathematics (`MATH`)**<br>（数学与统计必修） | ~24–25 Cr | • `MATH 2023` **Multivariable Calculus** + `MATH 2121` **Linear Algebra**（或荣誉 `MATH 2131`）<br>• `MATH 2411` **Applied Statistics** + `MATH 2421` **Probability**（或荣誉 `MATH 2431`）<br>• `MATH 3322` **Matrix Computation**（高斯消元扰动、最小二乘正交化、QR 特征值算法与 SVD 计算）<br>• `MATH 3332` **Data Analytic Tools**（数据分析软件工具链）<br>• `MATH 3423` **Statistical Inference**（MLE、UMVUE、Neyman-Pearson 检验）<br>• `MATH 3424` **Regression Analysis**（多元回归、共线性诊断、变量选择与 GLM 导论） | 将 `MATH 3322` 矩阵计算设为全员必修，同时用四门统计课形成清晰递进（站内对应：[数值线性代数与科学计算](../数学进阶/Numerical-Analysis.md)、[MIT 18.650](../数理统计/MIT18650.md)、[CMU 36-402](../回归与统计建模/CMU36401-402.md)） |
    | **3. Core Computer Science (`COMP`)**<br>（计算机工程必修） | ~15 Cr | • `COMP 2011` **Programming with C++**（指针、内存管理、递归）<br>• `COMP 2012` **OOP and Data Structures**（C++ 泛型、多态、树/图数据结构实现）<br>• `COMP 2711` **Discrete Mathematical Structures for CS**（计数、图论与逻辑证明）<br>• `COMP 3711` **Design and Analysis of Algorithms**（分治、贪心、DP、图算法与 NP 完全性） | 与纯 CS 同标准的底层编程与算法训练（站内对应：[UCB CS61B](../数据结构与算法/CS61B.md)、[UCB CS70](../数据结构与算法/CS70.md)、[UCB CS170](../数据结构与算法/CS170-BigDataAlgo.md)） |
    | **4. Cross-Disciplinary ML & FYP**<br>（核心 ML 与毕设） | 6–9 Cr | • 机器学习二选一：`COMP 4211` **Machine Learning**（偏算法与深度模型）或 `MATH 4432` **Statistical Machine Learning**（偏统计学习理论）<br>• 毕业设计（Capstone FYP）：`COMP 4981` / `4981H` / `4910`（校企带薪实习毕设）或 `MATH 4995` **Capstone Project in Data Science**<br>• `DSCT 4900` **Academic and Professional Development**（贯穿四年的 0 学分必修研讨跟踪课） | 支持按自身取向选择偏 CS 工程或偏统计理论的 ML 主课及毕业课题（站内对应：[UCB CS189](../机器学习/CS189.md) / [ISLP](../机器学习/ISLP.md)） |
    | **5. Data Science Electives**<br>（须兼顾 COMP 与 MATH 配额） | 12 Cr<br>（通常 4 门） | • **COMP 选修池**：`COMP 3311` *Database Management Systems*、`COMP 4331` *Data Mining*、`COMP 4332` *Big Data Mining and Management*、`COMP 4651` *Cloud Computing and Big Data Systems*（虚拟化、Hadoop/Spark）、`COMP 4221` *Intro to NLP*、`COMP 4471` *Deep Learning in CV*<br>• **MATH 选修池**：`MATH 4335` *Intro to Optimization*（线性/非线性规划、凸性与优化算法）、`MATH 4336` *Intro to Math of Image Processing*、`MATH 4424` *Multivariate Analysis*、`MATH 4425` *Introductory Time Series* | 强制在两侧院系均衡选课，补齐数据库、云计算与最优化、多元统计、时序（站内对应：[UCB CS186](../数据库系统/CS186.md)、[现代大规模数据栈](../并行与分布式数据系统/Modern-Data-Systems.md)、[Stanford EE364A](../最优化与运筹/EE364A.md)、[时间序列](../回归与统计建模/Time-Series.md)） |

=== "HKU (香港大学)"

    **学科沿革与定位**

    香港大学近年完成了一项重要院系重组：将原工学院的**计算机科学系**与原理学院的**统计及精算学系（SAAS）**整合进全新的跨学部学院——**计算与数据科学学院（School of Computing and Data Science, SCDS）**。在统一学院之下（详见 [SCDS 本科项目总览](https://www.cds.hku.hk/prospective-students/undergraduate/)，现行本科招生亦涵盖 `BEng(AI&DataSc)` 等更新命名学位），HKU 保留了**工科数据系统工程**与**统计决策/精算风险**两条互补的四年制（240 Credits，每门标准课 6 HKU Credits）本科路线。

    **1. 工科翼：`BEng in Data Science and Engineering [BEng(DS&E)]`**

    面向大规模数据系统、人工智能研发与金融科技底层架构（专业核心与选修约 96–114 Credits + 12 Credits 强制实习与毕业设计）：

    * **数学与统计底座（24–30 Credits）**

        * `MATH1013` (*University Mathematics II*) + `MATH2014` (*Multivariable Calculus and Linear Algebra*；强化线可替换为 `MATH2101 Linear Algebra I` + `MATH2211 Multivariable Calculus`)；
        * `MATH3900` / 最优化核心模块（*Optimization for AI* / 数值与连续优化，站内对应 [Stanford EE364A](../最优化与运筹/EE364A.md)）；
        * `STAT2601` (*Probability and Statistics I*，6 Cr) + `STAT2602` (*Probability and Statistics II*，6 Cr：Cramér-Rao 下界、Fisher 信息量、MLE、Neyman-Pearson 引理与似然比检验，站内对应 [MIT 18.650](../数理统计/MIT18650.md))。

    * **计算机与数据工程核心（42+ Credits）**

        * `ENGG1330` (*Computer Programming I*, Python) + `ENGG1340` (*Computer Programming II*, C++ 与 Linux 工具链)；
        * `COMP2501` (*Intro to Data Science and Engineering*：Python 数据获取、预处理、EDA、建模与可视化，站内对应 [UCB Data 100](../数据科学导论/Data100.md))；
        * `COMP2502` (*Computing Fundamentals*) / `COMP2119` (*Intro to Data Structures and Algorithms*)；
        * `COMP3278` (*Intro to Database Management Systems*，站内对应 [UCB CS186](../数据库系统/CS186.md)) + `COMP3314` (*Machine Learning*)。

    * **高阶选修、FinTech 跨选与强制实践**

        * 大数据与物联网：`COMP3513` (*Big Data Systems*)、`COMP3323` (*Advanced Database Systems*)、`COMP3516` (*Data Analytics for IoT*)；
        * AI 与视觉/语言：`COMP3270` (*Artificial Intelligence*)、`COMP3317` (*Computer Vision*) 及 NLP/DL 高阶课；
        * 金融科技跨选（`FITE`）：可直接选修 `FITE3010` (*Big Data and Data Mining*)、`FITE2010` (*Distributed Ledger and Blockchain*)；
        * 毕业实战要求：强制完成行业实习（**Professional Internship**）+ 跨学年毕业设计（**Capstone Project**，合计 12 Credits）。

    **2. 统计与决策精算翼：`Bachelor of Statistics (Decision Analytics / Risk Management)` & `BSc(ActuarSc)`**

    由原 SAAS 主导（课号前缀 `STAT`，SCDS 新架构部分同步编号 `SDST`，每门 6 Credits），与精算学和风险管理高度互通（可自由叠加生存分析、随机过程、衍生品定价与量化风控模块，站内对应 [MIT 18.S096 量化金融](../领域数据科学/MIT18S096.md)）：

    | 进阶阶段 | 官方课号 | 官方课程名称 | 核心方法论与站内映射 |
    | :--- | :--- | :--- | :--- |
    | **大一至大二基座** | `STAT2601` & `STAT2602` | **Probability and Statistics I & II** | 两学期连续数理概率与参数推断（充分性、Fisher 信息、Neyman-Pearson 最优检验），配齐微积分、线代与编程 |
    | **大三核心建模** | `STAT3600` | **Linear Statistical Analysis** | 线性模型矩阵几何推导、最小二乘投影、置信域、残差诊断、多重共线性与 ANOVA（站内对应：[Stanford STATS 191](../回归与统计建模/STATS191.md)） |
    | ↳ *大三核心* | `STAT3612` (`SDST3612`) | **Statistical Machine Learning** | Ridge/Lasso 正则化路径、GAM、随机森林与梯度提升、PCA、聚类与深度学习可解释性（站内对应：[ISLP](../机器学习/ISLP.md)） |
    | ↳ *大三选修/核心* | `STAT3622` | **Data Visualization** | 基于 `ggplot2` 图形语法与 R Shiny 交互式仪表盘的时空、文本及多维统计可视化 |
    | **大四高维与时序** | `STAT4601` / `STAT4602` | **Time-Series Analysis** / **Multivariate Data Analysis** | 平稳过程、ARMA/ARIMA、MLE 与 Ljung-Box 诊断；多元正态、MANOVA、CCA、因子分析与判别分类（站内对应：[时间序列](../回归与统计建模/Time-Series.md)） |
    | ↳ *大四收官* | `STAT4609` (`SDST4609`) | **Big Data Analytics** | 面向非结构化日志、社交网络与文本的推荐矩阵分解、链接分析、主题模型、情感分析与 DL/RL 实践 |

---

## 三、 对自学者的参考与取舍

* **值得借鉴的培养设计**
    * **在初等线代之后补上“数值矩阵计算”**：NUS `DSA2102`、HKUST `MATH 3322`（以及[英国爱丁堡](./UK-Top-Universities.md)的 `MATH10098`）均将其设为本科全员必修。常规线性代数课只讲抽象定义，容易让人忽视直接求解正规方程 $(X^TX)^{-1}X^Ty$ 在病态共线性下的数值误差风险；自学时建议在学完 [MIT 18.06](../数学基础/MIT1806.md) 后，尽早补修 [MIT 18.065](../数学进阶/MIT18065.md) 或 [数值线性代数与科学计算](../数学进阶/Numerical-Analysis.md)。
    * **把凸优化与运筹优化前置为标配**：NUS 在大三强制必修凸优化（`DSA3102`）并衔接线性与网络优化（`MA3252`），把预测模型与资源分配决策连在一起，对应站内 [Stanford EE364A](../最优化与运筹/EE364A.md) 与 [MIT 15.053（对标 MS&E 111）](../统计决策与运筹/MSE111-15053.md)。
    * **重视从模糊现实场景到数学问题的定义训练**：NUS `DSA4261–4266` 行业案例课提醒自学者，除了在清洗好的公开数据集上比拼验证集指标，更需要通过真实业务或科研课题练习口径定义、约束拆解与工程协作（可参考 [DS 学习规划中的端到端项目建议](../DS学习规划.md)）。
* **自学时的裁剪与平衡**
    * **跳过校级通识学分包袱**：三校四年制学位中包含 30–54 学分不等的校级通识课程，自学者可直接聚焦专业主干。
    * **C++ 底层深度按目标方向决定**：若目标偏向数据分析、因果计量或统计建模而非底层数据基础设施，不必照搬 HKUST `DSCT` 的全套 C++ 指针与 OOP 必修序列，在 Python 生态外配合 [UCB CS61B](../数据结构与算法/CS61B.md) 建立数据结构与复杂度直觉即可。
