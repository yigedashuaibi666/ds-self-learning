# Carnegie Mellon University (CMU) — B.S. in Statistics and Machine Learning (StatML) 官方培养方案深度调研报告

> **学校全称**：Carnegie Mellon University（卡内基梅隆大学，CMU）  
> **学位名称**：Bachelor of Science in Statistics and Machine Learning (B.S. in StatML)  
> **所属架构**：**Dietrich College of Humanities and Social Sciences — Department of Statistics & Data Science (`36-xxx`)** 与 **School of Computer Science (SCS) — Machine Learning Department (`10-xxx`)** 跨院联合项目  
> **官方溯源基准**：CMU Undergraduate Catalog (`coursecatalog.web.cmu.edu`) & CMU Department of Statistics & Data Science (`cmu.edu/dietrich/statistics-datascience`)

---

## 一、所属学院与建设背景（学科基因剖析）

如果说伯克利定义了“面向大众通识与跨领域融合的数据科学（Data Science）”，斯坦福定义了“统计+计算+运筹优化的四柱体系”，那么**卡内基梅隆大学（CMU）的 B.S. in Statistics and Machine Learning（简称 StatML）就是全美公认将“现代统计学方法论链条”与“硬核计算机机器学习”结合得最严密、技术颗粒度最深厚的殿堂级培养方案**：

1. **全球首个独立“机器学习系（MLD）”与顶尖“统计与数据科学系”的王牌联姻**：
   - 2006 年，CMU 在其世界排名第一梯队的计算机科学学院（SCS）内创立了**全球历史上第一个独立的机器学习系（Machine Learning Department，课号前缀 `10-`）**，汇聚了 Tom Mitchell（《机器学习》作者）、Larry Wasserman（横跨统计与 ML 两系，*All of Statistics* 作者）、 Ryan Tibshirani（曾长期执教 CMU）等学界泰斗。
   - 与此同时，隶属 Dietrich 人文社科学院的 **Department of Statistics & Data Science（课号前缀 `36-`）** 则是全美最擅长“计算驱动型现代非参数回归、高维推断、因果发现与统计可视化”的重镇（Cosma Shalizi、Chad Schafer、Rebecca Nugent 等执教于此）。
   - 两系联合打造的 **B.S. in StatML** 干脆不叫模糊的“Data Science”，而是直指数据科学最核心的两大引擎——**Statistics（统计推断与数据建模）+ Machine Learning（算法学习与大规模计算）**。

2. **拒绝“调包侠”的方法论信条**：
   - CMU StatML 培养方案有一条著名的隐性铁律：**任何模型不仅要会调库跑通，更要能在违背经典教科书假设（非线性、异方差、高维共线性、时空相关、缺失机制）的真实脏数据上做严谨的残差诊断、不确定性量化（Bootstrap / Cross-Validation）与可视化审计**。这集中体现在其享誉全美学术界的 **`36-401`（现代回归）$\rightarrow$ `36-402`（高级数据分析）** 传奇双课链条上。

---

## 二、官方原始模块划分与修读架构

> **重要说明**：CMU 采用自身独特的学分计量单位（CMU Units，1 门常规学期课通常为 **9 units**，部分重型编程/数学核心课为 **10–12 units**，毕业总学分不低于 360 units）。以下完整还原 CMU Undergraduate Catalog 对 **B.S. in Statistics and Machine Learning** 的官方原始模块分类。

### 2.1 官方原始模块总览表

| 官方原始模块名称（CMU Catalog Category） | 课程门数 / CMU Units | 核心构成与进阶链条 |
| :--- | :--- | :--- |
| **1. Mathematical Foundations**<br>（数学基础板块） | 5 门（约 47–51 units） | 单变量微积分 I & II（`21-120` + `21-122`）$\rightarrow$ 数学证明与离散概念（**`21-127`** 或 `15-151`）+ 矩阵与线性代数（**`21-241`** 或 `21-240`/`242`）+ 多元微积分（**`21-256`** 或 **`21-259`** / `21-268`） |
| **2. Computer Science Core**<br>（计算机科学核心板块） | 2 门（22 units） | Python 编程与计算机科学基础（**`15-112`**，12 units）$\rightarrow$ 命令式计算原理与 C 数据结构/形式化验证（**`15-122`**，10 units） |
| **3. Probability & Statistics Core**<br>（概率与统计学核心递进链） | 7 门（约 57–63 units） | 数据推理导论（**`36-200`** 或转专业高阶衔接）$\rightarrow$ 概率论（**`36-225`** 或 `21-325`/`36-235`）$\rightarrow$ 统计推断（**`36-226`** 或 `36-236`）+ 统计计算（**`36-350`**）+ 统计图形与可视化（**`36-315`**）$\rightarrow$ 现代回归（**`36-401`**）$\rightarrow$ 高级数据分析方法（**`36-402`**） |
| **4. Machine Learning Core**<br>（SCS 机器学习核心板块） | 1–2 门（12+ units） | SCS 机器学习系旗舰核心必修：**`10-315`** (*Introduction to Machine Learning - SCS Majors/StatML*，或同级 **`10-301`**，12 units)；部分目录年度还包含研究与专业实践导引或数据挖掘衔接 |
| **5. Statistics, ML & CS Advanced Electives**<br>（跨系高阶专业选修池） | 3–4 门（至少 27–36 units） | 按官方跨院系分布规则，从 **`36-xxx`（高阶统计，360+ 号段）**、**`10-xxx`（高阶机器学习，400+/600+ 号段）** 及 **`15-xxx`（计算机系统/算法/数据库）** 或获批最优化课（`21-292`/`21-393`）中选修高阶深度课 |
| **6. Experiential Learning / Senior Capstone & Communication**<br>（顶点实战体验与统计沟通） | 1–2 门（9+ units） | 高年级综合研究与真实客户项目：**`36-490`** (*Undergraduate Research*) 或 **`36-497`** (*Corporate Capstone Project*)（常配合专业统计实践/研讨前置课如 `36-290`） |

> **关键学籍与双学位限制规则**：  
> 为保证跨系培养的纯粹性与选修课含金量，CMU 明确规定了严格的 **Double-Counting（学分重复计算）上限**，且攻读 StatML 主修的学生不得同时重复申报高度重叠的 Additional Major in Statistics 或 Additional Major in Machine Learning。

---

## 三、核心必修与代表性选修课号详单

### 3.1 Mathematical Foundations & Computer Science Core（数理与计算机铁底）

| 板块 | 课号 | 英文原名 | 中文译名 | CMU Units | 核心教学内容与魔鬼训练特色 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Math** | **`21-120` + `21-122`** | Differential and Integral Calculus / Integration and Approximation | 微积分 I / 积分、微分方程与逼近 | 10 + 10 | 单变量微积分、泰勒逼近、无穷级数与常微分方程基础。 |
| | **`21-127`**<br>*(或 CS 版 `15-151`)* | Concepts of Mathematics | 数学概念（数学证明导论） | 10–12 | **证明思维分水岭**。命题与谓词逻辑、集合论、数学归纳法、双射与基数、组合计数、模算术与严格数学证明写作——为后续读懂统计渐近定理与机器学习泛化界扫清障碍。 |
| | **`21-241`**<br>*(或 `21-240` / 荣誉版 `21-242`)* | Matrices and Linear Algebra | 矩阵与线性代数 | 10 | 专为计算机与统计机器学习定制的证明+应用并重线性代数：向量空间、线性变换、正交性、QR 分解、特征值与谱分解、奇异值分解（SVD）。 |
| | **`21-256`** 或 **`21-259`**<br>*(或高阶版 `21-268`)* | Multivariate Analysis / Calculus in Three Dimensions | 多元分析 / 三维微积分 | 9–10 | 多元函数偏导、方向导数与梯度优化、拉格朗日乘子法、多重积分（高维联合概率密度积分的核心工具）。 |
| **CS Core** | **`15-112`** | Fundamentals of Programming and Computer Science | 编程与计算机科学基础 | 12 | **CMU 镇校神课之一**（David Kosbie 等主创）。以 Python 为语言，单学期高强度覆盖递归回溯、面向对象、事件驱动 GUI、算法效率，期末要求学生独立从零开发一个完整可交互软件/算法应用项目。 |
| | **`15-122`** | Principles of Imperative Computation | 命令式计算原理 | 10 | **CMU CS 看家内功课**。先用教学子集语言 C0 再过渡到标准 C 语言：在讲授栈、队列、哈希表、优先队列、平衡树、图指针实现的同时，强制学生全程编写**循环不变量（Loop Invariants）与数据结构契约证明**，彻底锤炼底层内存意识与零 Bug 工程素养。 |

---

### 3.2 享誉全美的 CMU 统计学七级递进链条（`36-xxx` Statistics Core）

这是 CMU StatML 最令全球统计教育界赞叹的课程群——**它把“统计思维、数理推导、统计软件工程、信息可视化、线性建模、非参数与现代机器学习诊断、真实科研落地”拆解成环环相扣的 7 门专课**，颗粒度远超其他名校：

| 递进阶梯 | 课号 | 英文原名 | 中文译名 | 核心教学内容与不可替代性 |
| :--- | :--- | :--- | :--- | :--- |
| **Step 1：统计推理启蒙** | **`36-200`** | Reasoning with Data | 数据推理 | 大一统计思维破冰课：抽样机制与观测偏误、实验设计因果逻辑、探索性数据分析与模拟推断直觉。 |
| **Step 2：严格概率论** | **`36-225`**<br>*(或数学系 `21-325` / 高阶 `36-235`)* | Introduction to Probability Theory | 概率论导论 | 基于多元微积分的概率公理化基础、离散与连续分布族、多元联合/边缘/条件分布、变换雅可比行列式、矩母函数与极限定理。 |
| **Step 3：数理统计推断** | **`36-226`**<br>*(或高阶 `36-236`)* | Introduction to Statistical Inference | 统计推断导论 | 紧接 `36-225`：点估计评价准则（无偏性、一致性、均方误差、充分统计量、MLE）、置信区间构造、Neyman-Pearson 假设检验理论、似然比检验与贝叶斯推断基础。 |
| **Step 4：统计计算工程** | **`36-350`** | Statistical Computing | 统计计算 | **专门训练“把统计公式变成高质量可复现代码”的硬课**。深度系统讲授 R（及部分 Python 互操作）：向量化编程范式、函数式抽象与调试、正则表达式与脏文本解析、网页抓取/SQL、数值优化与蒙特卡洛模拟加速、R Markdown 可复现科研工作流。 |
| **Step 5：统计图形与视觉洞察** | **`36-315`** | Statistical Graphics and Visualization | 统计图形与可视化 | **全美极少见把统计可视化列为全员强制必修的设计**：基于图形语法（Grammar of Graphics / `ggplot2`），结合核密度估计、局部加权回归、多维投影（PCA/t-SNE/MDS）、空间地图、网络图与时空数据，严厉纠偏误导性图表，并对每张图叠加统计不确定性（置信带/假设检验）。 |
| **Step 6：现代线性回归大成** | **`36-401`** | Modern Regression | 现代回归分析 | 大三上核心里程碑（前置要求线代+推断+统计计算）：矩阵形式多元线性回归理论与实战、高斯-马尔可夫定理、杠杆值与 Cook 距离异常诊断、方差稳定变换、多重共线性、模型选择（AIC/BIC/交叉验证）、惩罚回归初步与完整数据分析报告写作。 |
| **Step 7：非参数与高级统计建模巅峰** | **`36-402`** | Advanced Methods for Data Analysis (ADA) | 高级数据分析方法 | **CMU 统计系皇冠上的明珠**（配套 Cosma Shalizi 传奇开源巨著 *Advanced Data Analysis from an Elementary Point of View*）。彻底打破线性与高斯假设：核平滑与样条非参数回归、广义可加模型（GAMs）、广义线性模型（GLMs）、交叉验证与 Bootstrap 的严密实践、密度估计、混合模型与 EM 算法、PCA/因子分析、树模型、空间与时间相关数据建模，以及**基于有向无环图（DAG）的因果推断与因果发现**！ |

---

### 3.3 SCS 机器学习核心、高阶选修池与 Capstone（`10-xxx` / `15-xxx` / `36-xxx`）

| 模块类别 | 代表性课号 | 英文原名 | 中文译名 | 核心教学内容 |
| :--- | :--- | :--- | :--- | :--- |
| **ML Core（必修）** | **`10-315`**<br>*(或 `10-301`)* | Introduction to Machine Learning (SCS Majors) | 机器学习导论（计算机学院主修级） | SCS 机器学习系看家课（12 units 重课）：决策树、k-NN、线性回归与逻辑回归、梯度下降与随机梯度下降（SGD）、神经网络与反向传播手推实现、SVM 与核技巧、PAC 学习理论与 VC 维、PCA、k-Means、概率图模型（贝叶斯网络/HMM）与强化学习基础。 |
| **高阶 ML 选修池** | **`10-405`** *(或 `10-605`)* | Machine Learning with Large Datasets | 大规模数据集机器学习 | 分布式机器学习系统与算法：MapReduce/Spark 范式、流式算法、哈希技巧、大规模随机优化、分布式矩阵分解与大模型训练并行策略。 |
| | **`10-414`** / **`10-417`** | Deep Learning Systems / Intermediate Deep Learning | 深度学习系统 / 中级深度学习 | `10-414`（陈天奇等创立）直接带学生从零用 C++/CUDA 和 Python 手写自动求导引擎与类 PyTorch 深度学习框架；`10-417` 深入现代深度架构理论与前沿生成模型。 |
| | **`10-418`** / **`10-423`** | Machine Learning for Structured Data / Generative AI | 结构化数据机器学习 / 生成式人工智能 | 序列与图结构概率建模、CRF、图神经网络（GNN）；扩散模型（Diffusion）、自回归大语言模型（LLM）训练对齐与多模态生成。 |
| **高阶统计与 CS 系统选修池** | **`36-462`** / **`36-463`** | Topics in Statistical Learning / Multilevel and Hierarchical Models | 统计学习专题（数据挖掘）/ 多层与分层模型 | 统计系视角的高维预测竞赛与分层贝叶斯/混合效应模型（Gelman & Hill 体系）。 |
| | **`36-467`** / **`15-445`** | Data over Space and Time / Database Systems | 时空数据分析 / 数据库系统 | 时间序列与空间克里金插值（`36-467`）；Andy Pavlo 享誉全球的数据库内核神课（`15-445` C++ 手写存储引擎、索引、查询执行器与并发事务）。 |
| **Capstone（顶点实战）** | **`36-490`** / **`36-497`**<br>*(前置研讨 `36-290`)* | Undergraduate Research / Corporate Capstone Project | 本科科研专题 / 企业顶点实战项目 | 大四学生以团队形式直接承接医疗中心、科技企业、体育联盟或教授课题组的真实高难度数据问题，经历立项、清洗、建模诊断、伦理审查到学术海报与高管汇报全流程。 |

---

## 四、培养方案结构特征深度点评

1. **全美颗粒度最精细、最成体系的“统计学七阶梯”**：
   横向对比所有北美名校，许多学校把“统计计算、可视化、多元回归、非参数模型”全塞进一两门概论课里一笔带过；而 CMU 硬是用 **`36-200` $\rightarrow$ `36-225` $\rightarrow$ `36-226` $\rightarrow$ `36-350` $\rightarrow$ `36-315` $\rightarrow$ `36-401` $\rightarrow$ `36-402`** 七门独立专课层层递进。特别是 **`36-315`（统计图形与可视化）** 与 **`36-402`（Cosma Shalizi 高级数据分析）**，让 CMU 毕业生对“模型假设何时失效、如何用非参数平滑和重抽样兜底”具备外科手术刀般的诊断力——这正是区分高级数据科学家与普通调包工程师的分水岭！
2. **双重视角看机器学习（`36-402` 统计建模视角 vs. `10-315` 算法与 PAC 学习视角）**：
   StatML 学生同时接受 Dietrich 统计系与 SCS 机器学习系的双重洗礼：在统计系把模型当作**理解数据生成机制与量化不确定性的推断工具**，在 SCS 机器学习系把模型当作**优化泛化误差界与手写梯度反传的计算系统**。这种左右互搏消除了学界长期存在的“统计与 ML 门户之见”。
3. **编程工程底子极硬（`15-112` + `15-122` + `36-350` 三重锻造）**：
   不要以为挂靠在人文社科学院与 CS 学院之间的专业代码要求会放水——StatML 强制全员啃下 SCS CS 主修同款的 **`15-122`（C 语言数据结构与形式化契约证明）** 以及统计系的 **`36-350`（R 向量化统计计算工程）**，使学生同时精通底层命令式系统思维与高层函数式数据分析工作流。
4. **最优化与系统/数据库的弹性布局**：
   CMU StatML 没有将独立的运筹最优化或数据库系统设为全员死必修，但因为学生已经手握 `21-127`（数学证明）、`21-241`（线代）和 `15-122`（C 数据结构）三把硬钥匙，他们在高阶选修池中可以零障碍直通数学系的线性/离散优化（`21-292`/`21-393`）、陈天奇的深度学习系统（`10-414`）、大规模分布式 ML（`10-405`）乃至 Andy Pavlo 的数据库内核神课（`15-445`）。
5. **交叉应用落地在沉浸式真实数据写作与 Corporate Capstone**：
   不同于伯克利显式划分 22 个 Domain Emphasis，CMU 将应用落地直接内化到每门高年级统计课（`36-401/402` 每次大作业都是真实科研/行业原始数据集的完整 IMRaD 论文级分析报告）以及大四强制必修的 **`36-490 / 36-497` 企业/科研实战项目**中。

---

## 五、官方参考资料与溯源线索

1. **CMU Undergraduate Catalog — B.S. in Statistics and Machine Learning Official Curriculum**:  
   <http://coursecatalog.web.cmu.edu/schools-colleges/dietrichcollegeofhumanitiesandsocialsciences/departmentofstatistics/#bsinstatisticsandmachinelearningtext>
2. **CMU Department of Statistics & Data Science — Undergraduate Majors Overview (StatML Track)**:  
   <https://www.cmu.edu/dietrich/statistics-datascience/academics/ug/majors-additional-majors.html>
3. **CMU Machine Learning Department (SCS) — Undergraduate Programs & Courses (`10-xxx`)**:  
   <https://www.ml.cmu.edu/academics/undergraduate-programs.html>
4. **Cosma Shalizi's Open Textbook for `36-402` (*Advanced Data Analysis from an Elementary Point of View*)**:  
   <https://www.stat.cmu.edu/~cshalizi/ADAfaEPoV/>
