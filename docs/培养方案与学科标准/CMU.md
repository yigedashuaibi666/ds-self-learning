# Carnegie Mellon University (CMU) — B.S. in Statistics and Machine Learning (StatML)

> **学校与学位**：Carnegie Mellon University（卡内基梅隆大学，CMU）· B.S. in Statistics and Machine Learning (`StatML`，主力拆解对象；统计与数据科学系另设正式 `B.S. in Statistics & Data Science`)  
> **样本池与口径**：`Pool A（统计与计算联合主修）` ｜ **核对基准**：现行 CMU Undergraduate Catalog（2026-12 复核）  
> **所属架构**：Dietrich College of Humanities and Social Sciences — Department of Statistics & Data Science（`36-xxx`）与 School of Computer Science (SCS) — Machine Learning Department（`10-xxx`）跨院联合项目  
> **官方直达**：[CMU Undergraduate Catalog（StatML 方案）](http://coursecatalog.web.cmu.edu/schools-colleges/dietrichcollegeofhumanitiesandsocialsciences/departmentofstatistics/#bsinstatisticsandmachinelearningtext) ｜ [统计与数据科学系本科项目（含 Stat&DS / StatML）](https://www.cmu.edu/dietrich/statistics-datascience/undergraduate/majors-minor/index.html) ｜ [SCS 机器学习系教学项目](https://ml.cmu.edu/academics/) ｜ [`36-402` 开源教材 *ADAfaEPoV*](https://www.stat.cmu.edu/~cshalizi/ADAfaEPoV/)

---

## 学科沿革与学术定位

卡内基梅隆大学（CMU）的 **B.S. in Statistics and Machine Learning（简称 StatML）** 是北美高校中将现代统计学进阶链与计算机学院机器学习核心结合得最为严密的本科培养方案之一（除本文重点拆解的跨院联合主修 `StatML` 外，CMU 统计与数据科学系亦独立设有正式的 `B.S. in Statistics & Data Science`，详见[系本科项目总览](https://www.cmu.edu/dietrich/statistics-datascience/undergraduate/majors-minor/index.html)）。StatML 的命名直接指向支撑该项目的两大院系传统。

2006 年，CMU 在计算机科学学院（SCS）内部设立了全球首个独立的**机器学习系（Machine Learning Department，课号前缀 `10-`）**，汇聚了 Tom Mitchell（*Machine Learning* 作者）、Larry Wasserman（横跨统计与机器学习两系，*All of Statistics* 作者）以及曾长期在此执教的 Ryan Tibshirani 等学者。与此同时，隶属 Dietrich 人文社科学院的 **Department of Statistics & Data Science（课号前缀 `36-`）** 在计算驱动的非参数回归、高维推断、因果发现与统计图形学领域积累了深厚特色，Cosma Shalizi、Chad Schafer、Rebecca Nugent 等学者均任教于此。

两系联合设计 StatML 时，形成了一条清晰的教学准则：学生不能停留在调用现成模型库完成标准数据集预测，而必须在非线性、异方差、高维共线性、时空相关和缺失机制等违背经典分布假设的现实数据上，具备系统的残差诊断、重抽样不确定性量化（Bootstrap / Cross-Validation）与统计图形审查能力。这一要求直接促成了 CMU 独具特色的七门统计学递进课链（`36-200` 至 `36-402`），并与 SCS 的 C 语言数据结构（`15-122`）及主修级机器学习（`10-315`）并行衔接。

---

## 培养架构与修读脉络

CMU 采用独立学分体系（CMU Units：一门常规学期课通常为 **9 units**，高负荷编程或数学核心课为 **10–12 units**，本科毕业总要求不低于 360 units）。下图概括了 StatML 从数理证明与底层编程出发，经由统计学七级递进链与 SCS 机器学习核心，汇入跨系高阶选修与顶点项目的完整脉络（点击节点可跳转至站内对应或高度匹配的公开课）：

```mermaid
%%{init: {'flowchart': {'curve': 'basis', 'nodeSpacing': 24, 'rankSpacing': 38, 'padding': 10}}}%%
flowchart LR
    subgraph FND["数理与计算机基础"]
        C1("数学证明与多元微积分<br/>21-120/122 · 127 · 241 · 259"):::base
        C2("Python 与 C 数据结构<br/>15-112 · 15-122"):::base
    end

    subgraph STAT["36-xxx 统计学七级递进链"]
        C3("数据推理、概率与推断<br/>36-200 → 225 → 226"):::core
        C4("统计计算与图形可视化<br/>36-350 · 36-315"):::core
        C5("现代回归与高级分析<br/>36-401 → 36-402"):::depth
    end

    C6("SCS 机器学习核心<br/>10-315 / 10-301"):::depth
    C7("跨系选修与顶点项目<br/>10-414 · 15-445 · 36-490/497"):::domain

    C1 --> C3 --> C4 --> C5 --> C7
    C1 --> C6 --> C7
    C2 --> C4
    C2 --> C6
    C3 --> C6

    classDef base fill:#1e293b,stroke:#64748b,color:#f8fafc,stroke-width:1.2px
    classDef core fill:#0f766e,stroke:#2dd4bf,color:#f0fdfa,stroke-width:1.5px
    classDef depth fill:#312e81,stroke:#818cf8,color:#eef2ff,stroke-width:1.2px
    classDef domain fill:#78350f,stroke:#fbbf24,color:#fefce8,stroke-width:1.2px

    style FND fill:transparent,stroke:#64748b,stroke-dasharray:4 3,stroke-width:1px
    style STAT fill:transparent,stroke:#0f766e,stroke-dasharray:4 3,stroke-width:1px

    click C1 "../../数学基础/MIT1806/" "查看线代基础参考：MIT 18.06"
    click C2 "../../数据结构与算法/CS61B/" "查看数据结构参考：UCB CS 61B"
    click C3 "../../数理统计/MIT18650/" "查看数理统计参考：MIT 18.650"
    click C4 "../../统计计算与模拟/" "查看 CMU 36-350 统计计算"
    click C5 "../../回归与统计建模/CMU36401-402/" "查看 CMU 36-401 & 36-402"
    click C6 "../../机器学习/CS189/" "查看机器学习参考：UCB CS 189"
    click C7 "../../机器学习系统/CMU10414/" "查看 CMU 10-414 深度学习系统"
```

按 CMU Undergraduate Catalog 原始分类，StatML 主修由以下六大板块构成：

| 官方原始模块名称（CMU Catalog Category） | 课程门数 / CMU Units | 核心构成与进阶链条 |
| :--- | :--- | :--- |
| **1. Mathematical Foundations**<br>（数学基础板块） | 5 门（约 47–51 units） | 单变量微积分 I & II（`21-120` + `21-122`）→ 数学证明与离散概念（**`21-127`** 或 `15-151`）+ 矩阵与线性代数（**`21-241`** 或 `21-240`/`242`）+ 多元微积分（**`21-256`** 或 **`21-259`** / `21-268`） |
| **2. Computer Science Core**<br>（计算机科学核心板块） | 2 门（22 units） | Python 编程与计算机科学基础（**`15-112`**，12 units）→ 命令式计算原理与 C 数据结构/形式化契约（**`15-122`**，10 units） |
| **3. Probability & Statistics Core**<br>（概率与统计学核心递进链） | 7 门（约 57–63 units） | 数据推理导论（**`36-200`** 或转专业高阶衔接）→ 概率论（**`36-225`** 或 `21-325`/`36-235`）→ 统计推断（**`36-226`** 或 `36-236`）+ [统计计算（36-350）](../统计计算与模拟/index.md) + 统计图形与可视化（**`36-315`**）→ [现代回归（36-401）](../回归与统计建模/CMU36401-402.md) → [高级数据分析方法（36-402）](../回归与统计建模/CMU36401-402.md) |
| **4. Machine Learning Core**<br>（SCS 机器学习核心板块） | 1–2 门（12+ units） | SCS 机器学习系主修级核心必修：**`10-315`** (*Introduction to Machine Learning - SCS Majors/StatML*，或同级 **`10-301`**，12 units)；部分目录年度还包含研究与专业实践导引或数据挖掘衔接 |
| **5. Statistics, ML & CS Advanced Electives**<br>（跨系高阶专业选修池） | 3–4 门（至少 27–36 units） | 按跨院系分布要求，从 **`36-xxx`（高阶统计，360+ 号段）**、**`10-xxx`（高阶机器学习，400+/600+ 号段）**、**`15-xxx`（计算机系统/算法/数据库）** 或获批最优化课（`21-292`/`21-393`）中选修深度课 |
| **6. Experiential Learning / Senior Capstone & Communication**<br>（顶点实战体验与统计沟通） | 1–2 门（9+ units） | 高年级研究与真实机构项目：**`36-490`** (*Undergraduate Research*) 或 **`36-497`** (*Corporate Capstone Project*)（常配合专业实践/研讨前置课 `36-290`） |

!!! info "学籍与双专业限制规则"

    为保证跨院培养的课程含金量，CMU 对跨专业课程设置了严格的 **Double-Counting（学分重复计算）上限**；同时，攻读 StatML 主修的学生**不得重复申报**内容高度重叠的 Additional Major in Statistics 或 Additional Major in Machine Learning。

---

## 核心课表与站内映射

### 1. Mathematical Foundations & Computer Science Core（数理与计算机基础）

| 板块 | 课号 | 英文原名 | 中文译名 | CMU Units | 核心教学内容与站内映射 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Math** | **`21-120` + `21-122`** | Differential and Integral Calculus / Integration and Approximation | 微积分 I / 积分、微分方程与逼近 | 10 + 10 | 单变量微积分、泰勒逼近、无穷级数与常微分方程基础（站内基础微积分见 [MIT 18.01 / 18.02](../数学基础/MIT-Calculus.md)）。 |
| | **`21-127`**<br>*(或 CS 版 `15-151`)* | Concepts of Mathematics | 数学概念（数学证明导论） | 10–12 | 命题与谓词逻辑、集合论、数学归纳法、双射与基数、组合计数、模算术与严格证明写作，为后续阅读统计渐近定理与学习理论证明打底（站内可参考 [UCB CS 70](../数据结构与算法/CS70.md)）。 |
| | **`21-241`**<br>*(或 `21-240` / 荣誉版 `21-242`)* | Matrices and Linear Algebra | 矩阵与线性代数 | 10 | 证明与应用并重的线性代数：向量空间、线性变换、正交性、QR 分解、特征值与谱分解、奇异值分解（SVD）（站内对照 [MIT 18.06](../数学基础/MIT1806.md) 与 [MIT 18.065](../数学进阶/MIT18065.md)）。 |
| | **`21-256`** 或 **`21-259`**<br>*(或高阶版 `21-268`)* | Multivariate Analysis / Calculus in Three Dimensions | 多元分析 / 三维微积分 | 9–10 | 多元偏导、方向导数与梯度优化、拉格朗日乘子法与多重积分（高维联合概率密度积分核心工具）。 |
| **CS Core** | **`15-112`** | Fundamentals of Programming and Computer Science | 编程与计算机科学基础 | 12 | 由 David Kosbie 等主创的高强度 Python 入门课，单学期覆盖递归回溯、面向对象、事件驱动 GUI 与算法效率，期末要求独立开发可交互软件或算法项目（站内对照 [UCB CS 61A](../编程入门/CS61A.md)）。 |
| | **`15-122`** | Principles of Imperative Computation | 命令式计算原理 | 10 | 先用教学子集语言 C0 过渡到标准 C 语言：在实现栈、队列、哈希表、优先队列、平衡树与图的同时，要求编写**循环不变量（Loop Invariants）与数据结构契约验证**，强化底层内存意识与代码正确性（站内数据结构对照 [UCB CS 61B](../数据结构与算法/CS61B.md)）。 |

### 2. 统计学七级递进链（`36-xxx` Statistics Core）

与许多将概率、回归、计算与可视化压缩在一两门概论课内的方案不同，CMU 把统计思维、数理推导、计算工程、图形审计、线性回归与非参数建模拆成 7 门前后咬合的独立专课：

| 递进阶梯 | 课号 | 英文原名 | 中文译名 | 核心教学内容与站内映射 |
| :--- | :--- | :--- | :--- | :--- |
| **Step 1：统计推理启蒙** | **`36-200`** | Reasoning with Data | 数据推理 | 大一统计思维导论：抽样机制与观测偏误、实验设计因果逻辑、探索性数据分析与模拟推断直觉（站内启蒙可参考 [UCB Data 8](../数据科学导论/Data8.md)）。 |
| **Step 2：严格概率论** | **`36-225`**<br>*(或数学系 `21-325` / 高阶 `36-235`)* | Introduction to Probability Theory | 概率论导论 | 基于多元微积分的概率公理化基础、离散与连续分布族、多元联合/边缘/条件分布、变换雅可比行列式、矩母函数与极限定理（站内对照 [Harvard Stat 110](../概率论/Stat110.md) 或 [UCB Data 140](../概率论/Data140.md)）。 |
| **Step 3：数理统计推断** | **`36-226`**<br>*(或高阶 `36-236`)* | Introduction to Statistical Inference | 统计推断导论 | 紧接 `36-225`：点估计评价准则（无偏性、一致性、均方误差、充分统计量、MLE）、置信区间构造、Neyman-Pearson 假设检验、似然比检验与贝叶斯推断基础（站内对照 [MIT 18.650](../数理统计/MIT18650.md) 或 [UCB Stat 135](../数理统计/Stat135.md)）。 |
| **Step 4：统计计算工程** | **[36-350](../统计计算与模拟/index.md)** | Statistical Computing | 统计计算 | 训练将统计模型与算法转化为规范可复现代码的能力，系统讲授 R（及与 Python 互操作）：向量化编程、函数式抽象与调试、正则表达式与脏文本解析、网页抓取/SQL、数值优化与蒙特卡洛模拟加速、R Markdown 可复现工作流。 |
| **Step 5：统计图形与视觉审计** | **`36-315`** | Statistical Graphics and Visualization | 统计图形与可视化 | 少见地将统计可视化列为全员必修：基于图形语法（Grammar of Graphics / `ggplot2`），结合核密度估计、局部加权回归、多维投影（PCA / t-SNE / MDS）、空间地图、网络图与时空数据，分析误导性图表并要求为图形叠加统计不确定性（置信带与检验）（站内可视化对照 [UW CSE 442](../数据可视化/UWCSE442.md)）。 |
| **Step 6：现代线性回归** | **[36-401](../回归与统计建模/CMU36401-402.md)** | Modern Regression | 现代回归分析 | 大三上里程碑课程（前置要求线代、推断与统计计算）：矩阵形式多元线性回归理论与实践、高斯-马尔可夫定理、杠杆值与 Cook 距离异常诊断、方差稳定变换、多重共线性、模型选择（AIC/BIC/交叉验证）、惩罚回归初步及完整数据分析报告写作（站内同类可对照 [Stanford STATS 191](../回归与统计建模/STATS191.md)）。 |
| **Step 7：非参数与高级统计建模** | **[36-402](../回归与统计建模/CMU36401-402.md)** | Advanced Methods for Data Analysis (ADA) | 高级数据分析方法 | 配套 Cosma Shalizi 开源教材 *Advanced Data Analysis from an Elementary Point of View*，突破线性与高斯假设：核平滑与样条非参数回归、广义可加模型（GAMs）、广义线性模型（GLMs）、交叉验证与 Bootstrap、密度估计、混合模型与 EM 算法、PCA/因子分析、树模型、空间与时间相关数据建模，以及基于有向无环图（DAG）的[因果推断](../因果推断与实验设计/Causal-Inference.md)与因果发现。 |

### 3. SCS 机器学习核心、高阶选修池与 Capstone（`10-xxx` / `15-xxx` / `36-xxx`）

| 模块类别 | 代表性课号 | 英文原名 | 中文译名 | 核心教学内容与站内映射 |
| :--- | :--- | :--- | :--- | :--- |
| **ML Core（必修）** | **`10-315`**<br>*(或 `10-301`)* | Introduction to Machine Learning (SCS Majors) | 机器学习导论（计算机学院主修级） | SCS 机器学习系 12 units 重负荷必修课：决策树、k-NN、线性与逻辑回归、梯度下降与 SGD、神经网络与反向传播推导实现、SVM 与核方法、PAC 学习理论与 VC 维、PCA、k-Means、概率图模型（贝叶斯网络/HMM）与强化学习基础（站内对照 [UCB CS 189](../机器学习/CS189.md)、[Stanford CS 229](../机器学习/CS229.md) 与 [ISLP](../机器学习/ISLP.md)）。 |
| **高阶 ML 选修池** | **`10-405`** *(或 `10-605`)* | Machine Learning with Large Datasets | 大规模数据集机器学习 | 分布式机器学习系统与算法：MapReduce/Spark 范式、流式算法、哈希技巧、大规模随机优化、分布式矩阵分解与大模型训练并行策略。 |
| | **[10-414](../机器学习系统/CMU10414.md)** / **`10-417`** | Deep Learning Systems / Intermediate Deep Learning | 深度学习系统 / 中级深度学习 | [10-414](../机器学习系统/CMU10414.md)（陈天奇等主创）带学生从零用 C++/CUDA 与 Python 手写自动求导引擎及类 PyTorch 框架；`10-417` 深入现代深度架构理论与前沿生成模型。 |
| | **`10-418`** / **`10-423`** | Machine Learning for Structured Data / Generative AI | 结构化数据机器学习 / 生成式人工智能 | 序列与图结构概率建模、CRF、图神经网络（GNN）；扩散模型（Diffusion）、自回归大语言模型（LLM）训练对齐与多模态生成。 |
| **高阶统计与 CS 系统选修池** | **`36-462`** / **`36-463`** | Topics in Statistical Learning / Multilevel and Hierarchical Models | 统计学习专题 / 多层与分层模型 | 统计系视角的高维预测建模与分层贝叶斯/混合效应模型（Gelman & Hill 体系，贝叶斯延伸见 [Statistical Rethinking](../贝叶斯统计/Statistical-Rethinking.md) 与 [Aalto BDA3](../贝叶斯统计/Aalto-BDA3.md)）。 |
| | **`36-467`** / **[15-445](../数据库系统/CMU15445.md)** | Data over Space and Time / Database Systems | 时空数据分析 / 数据库系统 | 时间序列与空间克里金插值（`36-467`，时序基础见 [Time Series](../回归与统计建模/Time-Series.md)）；Andy Pavlo 主讲的数据库内核课 [15-445](../数据库系统/CMU15445.md)（C++ 实现存储引擎、索引、查询执行器与并发事务）。 |
| **Capstone（顶点实战）** | **`36-490`** / **`36-497`**<br>*(前置研讨 `36-290`)* | Undergraduate Research / Corporate Capstone Project | 本科科研专题 / 企业顶点实战项目 | 大四学生组队承接医疗中心、科技企业、体育联盟或教授课题组的真实数据项目，完成从立项、清洗、建模诊断、伦理审查到学术海报与报告交付的全流程。 |

*(注：SCS 另开设有广受自学者欢迎的实战选修课 [CMU 15-388: Practical Data Science](../数据科学导论/CMU-PracticalDS.md)，虽不属于 StatML 官方固定必修，但非常适合作为补充工程实战的公开课。)*

---

## 对自学者的参考与取舍

### 值得借鉴的设计

* **以细粒度统计递进链打磨建模诊断力**：CMU 用 `36-200 → 36-225 → 36-226 → 36-350 → 36-315 → 36-401 → 36-402` 七门专课层层拆解统计训练，把统计计算、带不确定性标注的统计图形、多元回归诊断和非参数/因果建模独立成课。这套训练能帮助学习者识别模型假设何时失效，并用重抽样和非参数方法交叉核验结论。
* **统计推断与算法学习双视角互补**：StatML 让学生在 Dietrich 统计系通过 `36-401` / [CMU 36-402](../回归与统计建模/CMU36401-402.md) 侧重数据生成机制与不确定性量化，同时在 SCS 通过 `10-315` 训练梯度反传手写实现、PAC 学习与泛化界分析，兼顾 Breiman 所说的“两种文化”。
* **底层编程严谨度高，高年级延伸面广**：虽然挂靠跨院项目，但 StatML 全员必修 `15-122`（C 语言数据结构与形式化契约）和 [36-350](../统计计算与模拟/index.md)（向量化统计计算）。配合 `21-127` 数学证明基础，高年级学生能够直接衔接 [10-414 深度学习系统](../机器学习系统/CMU10414.md)、[15-445 数据库系统](../数据库系统/CMU15445.md) 或数学系最优化课（`21-292`/`21-393`）。

### 局限性与自学可裁剪之处

* **最优化与数据工程并非全员固定必修**：相比 [Stanford B.S.](./Stanford.md) 将最优化单列必修、[UC Berkeley](./UC-Berkeley.md) 突出 `Data 101` 数据工程，CMU StatML 把运筹优化、数据库系统和分布式数据栈留在了高阶选修池。若自学者面向数据平台工程或运筹决策方向，建议按需补修 [UCB Data 101](../数据工程与集成/Data101.md) 或 [Stanford EE364A](../最优化与运筹/EE364A.md) / [MIT 15.053](../统计决策与运筹/MSE111-15053.md)。
* **前期数理与 C 语言门槛偏高、端到端数据实战靠后**：遵循先修证明、多元微积分和 C 数据结构的顺序，前两学年的正反馈不如伯克利路线来得直接；且部分校内主干课（如 `15-112`/`15-122`、`36-315`、`10-315`）的自动评测受校内权限限制。自学者可在打基础阶段穿插 [CMU 15-388 实战数据科学](../数据科学导论/CMU-PracticalDS.md) 或 [UCB Data 100](../数据科学导论/Data100.md) 保持实战手感，核心统计模块则重点依托公开度很高的 [CMU 36-350](../统计计算与模拟/index.md) 与 [CMU 36-402](../回归与统计建模/CMU36401-402.md)（搭配 *ADAfaEPoV* 开源教材），可视化部分以 [UW CSE 442](../数据可视化/UWCSE442.md) 衔接即可。
