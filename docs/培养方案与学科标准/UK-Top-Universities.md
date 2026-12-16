# 英国五校数据科学培养方案（Oxford · Imperial · Edinburgh · UCL · LSE）

> **覆盖院校与学位**：Oxford `MMathStat` / `MMathCompSci` & 双线 `MSc`（`Pool C`）｜ Imperial `BSc Economics, Finance and Data Science (L1N3)`（`Pool A` 领域联合主修）及数学系 `BSc Math w/ Stat` & 双线 `MSc` ｜ Edinburgh 历史学徒制 `BSc (Hons) DS (UTBSCDATSC1F)` & `MSc DS`（`特例单列`）｜ UCL `BSc Data Science (G303)`（`Pool A`）｜ LSE `BSc Data Science (UBDSC)`（`Pool A`）  
> **核对基准**：各校现行官方大纲与 Programme Specifications（2026-12 复核）  
> **官方直达**：
>
> - **Oxford**：[本科 Part A–C 教学资源与手册](https://www.stats.ox.ac.uk/bammath-mathematics-and-statistics-student-resources) ｜ [MSc Statistical Science](https://www.ox.ac.uk/admissions/graduate/courses/msc-statistical-science) ｜ [OII MSc Social Data Science](https://www.oii.ox.ac.uk/study/msc-in-social-data-science/)
> - **Imperial**：[BSc Economics, Finance & Data Science (L1N3)](https://www.imperial.ac.uk/business-school/study/undergraduate/economics-finance-data-science/) ｜ [BSc Math with Statistics](https://www.imperial.ac.uk/study/courses/undergraduate/mathematics-statistics/) ｜ [MSc Statistics (DS & ML)](https://www.imperial.ac.uk/study/courses/postgraduate-taught/statistics-data-science/) ｜ [MSc Computing (AI & ML)](https://www.imperial.ac.uk/computing/prospective-students/courses/pg/mai/)
> - **Edinburgh**：[官方课表系统 DRPS](http://www.drps.ed.ac.uk/)（可查 `UTBSCDATSC1F` 历史条目 / `PTMSCDATSC1F`）
> - **UCL**：[BSc Data Science (G303)](https://www.ucl.ac.uk/prospective-students/undergraduate/degrees/data-science-bsc) ｜ [Module Catalogue](https://www.ucl.ac.uk/module-catalogue/)
> - **LSE**：[BSc Data Science](https://www.lse.ac.uk/study-at-lse/undergraduate/bsc-data-science) ｜ [Academic Calendar (UBDSC)](https://www.lse.ac.uk/resources/calendar/)

---

## 一、 区域脉络与五校横向对比

英国顶尖高校在数据科学的学位建制上延续了鲜明的学科传统分化，大致形成四类代表样本：牛津（Oxford）与瑞士 [ETH / EPFL](./ETH-EPFL.md) 类似，本科阶段不设宽泛的独立 `BSc Data Science`，要求先完成纯正的数学、统计或计算本科，在高年级（Part B/C）与一年制授课型硕士（MSc）收束至统计学习与数据科学；帝国理工（Imperial）除数学系 `BSc Mathematics with Statistics` 与数理/CS 双线硕士外，商学院已正式设立跨学科联合本科 **`BSc Economics, Finance and Data Science (L1N3)`**（同属跨领域正式本科 DS 联合主修）；爱丁堡大学（Edinburgh）依托 School of Informatics，在普通计算与 AI 本科大二全员植入数据科学基础课，并曾开设四年制产学融合学徒本科 `UTBSCDATSC1F`（其 DRPS 现行页仍停留 2023/2024 历史条目，招生状态待核）及 `MSc Data Science`；伦敦双校 UCL 与 LSE 则充分体现英格兰三年制“零无关通识、全专业密度”的特点，均由统计系主导，但分别走向“计算统计与大规模推断”和“运筹优化与经济金融决策”两条路线。

| 高校与代表学位 | 主导院系 | 核心培养特色 | 对自学者最有价值的环节 |
| :--- | :--- | :--- | :--- |
| **Oxford**<br>`MMathStat` / `MSc Stat Sci` / `OII MSc Social DS` | 统计系、数学系、计算机系、牛津互联网研究院（OII） | 本科纯数理打底，高年级与硕士深耕贝叶斯、高级 MCMC 模拟与概率图；OII 专注数字痕迹研究设计与算法治理 | 贝叶斯与计算模拟序列（`SC5`/`SC7`）、统计软件工程（`Statistical Programming`）与 OII 社科实证设计框架 |
| **Imperial**<br>`BSc EFDS (L1N3)` / `BSc Math w/ Stat` & 双线 `MSc` | 商学院（跨学科联办）+ 数学系 vs. 计算机系 | 本科既设有跨学科联合主修 **`BSc Economics, Finance and Data Science (L1N3)`**，又保留数学系从实分析与测度论起步的 `G1G3` 与双线硕士 | 经济金融数据科学联合本科与数学/CS 双线硕士对照，便于按应用或数理研究偏好择取模块 |
| **Edinburgh**<br>普通 CS/AI 嵌入 + 学徒制 `UTBSCDATSC1F` *(历史特例)* & `MSc` | School of Informatics + School of Mathematics | 普通全日制不设独立 BSc DS（全员大二必修 `INFR08030`）；四年制学徒本科 `UTBSCDATSC1F` 的 DRPS 当前页面仍停留在 `2023/2024`（仅列大三/大四），单列作历史特例参考 | `MATH10098`（数值线性代数）、`INFR11130`（贝叶斯视角 MLPR）与 `INFR11145`（信息检索与文本系统 TTDS） |
| **UCL**<br>三年制 `BSc Data Science (G303)` | 统计科学系（联动计算机系） | 统计系自建 `STAT0040–0043` 编程、算法、统计 ML 与大规模推断专属链条，并强制大二修实验设计与伦理 | 紧凑的三年制统计-计算融合主干，尤其是 `STAT0043 Inference at Scale` 与 `STAT0045` 实验设计伦理课 |
| **LSE**<br>三年制 `BSc Data Science (UBDSC)` | 统计系（联动数学系、经济系） | 高度浓缩的统计理论 + 机器学习/AI + 运筹最优化 + 经济金融计量交叉，面向市场机制与商业决策科学 | `MA231`（运筹学）、`MA333`（机器学习优化）、`ST304`（时间序列预测）与微观计量经济学的组合 |

---

## 二、 五校培养方案详单

切换下方选项卡查看各校的学科沿革、原始模块划分、真实课号与站内对应课程：

=== "Oxford"

    **学科沿革与定位**

    牛津大学在本科阶段坚持古典数理与计算分科，不设名为 `Data Science` 的单一学士学位，而是通过四年制本硕连读的 **`MMathStat`（数学与统计）** 与 **`MMathCompSci`（数学与计算机）** 的 Part A–C 进阶体系奠定理论基础；研究生层面则形成统计系 **`MSc in Statistical Science`** 与牛津互联网研究院（Oxford Internet Institute, OII）**`MSc in Social Data Science`** 两大并行方向，分别覆盖数理统计机器学习与计算社会科学。

    **1. 本科底座：`MMathStat` 与 `MMathCompSci` Part A–C 架构**

    | 修读阶段 | `Mathematics and Statistics` 代表课程 | `Mathematics and Computer Science` 代表课程 |
    | :--- | :--- | :--- |
    | **Prelims & Part A**<br>（大一至大二） | 实分析、线性代数、度量空间与复分析、微分方程 + `Probability` & `A8: Probability and Statistics`（似然推断与线性模型基础） | 算法设计与分析、函数式与命令式编程、数据结构、并发与逻辑 + 数学分析、线代与概率主干 |
    | **Part B**<br>（大三荣誉核心） | • `SB1` **Applied and Computational Statistics**（双学分：线性与广义线性模型、R 统计计算）<br>• `SB2.1` **Foundations of Statistical Inference**（频率派、贝叶斯与决策论公理化）<br>• `SB2.2` **Statistical Machine Learning**（正则化、核方法、树集成与非参数方法）<br>• `SB3.1` **Applied Probability** | • **Machine Learning**（CS 视角：感知机、神经网络、概率判别/生成模型）<br>• **Information Theory**（信息论）<br>• **Graph Theory** / **Continuous Optimisation**（连续最优化）<br>*(两专业可通过 Outer-option 互选对方统计或 CS 模块)* |
    | **Part C**<br>（大四研究级模块） | • `SC2` **Probability and Statistics for Network Analysis**<br>• `SC4` **Advanced Topics in Statistical Machine Learning**<br>• `SC5` **Advanced Simulation Methods**（高级蒙特卡洛、MCMC、粒子滤波）<br>• `SC6` **Graphical Models**（概率图与因果结构）<br>• `SC7` **Bayes Methods**（高阶与非参数贝叶斯）<br>• `SC10` **Algorithmic Foundations of Learning**（在线学习与复杂度）<br>• **Statistics Dissertation**（必修论文） | • **Computational Learning Theory**（PAC 学习界、VC 维、Rademacher 复杂度）<br>• **Deep Learning / Geometric Deep Learning**（几何深度学习与图表示）<br>• **Computer Vision** / **Probabilistic Model Checking** |

    **2. 统计系硕士：`MSc in Statistical Science`（12 个月全日制，9 单元 + Dissertation）**

    * **五大必修核心（跨越 Michaelmas 与 Hilary 两学期）**

        1. **Applied Statistics**：正态线性模型几何解释、ANOVA、AIC/BIC 模型选择、广义线性模型（GLM）、混合效应模型与复杂数据实验（站内对应：[CMU 36-402](../回归与统计建模/CMU36401-402.md)）。
        2. **Foundations of Statistical Inference**：充分统计量、指数族、MLE 渐近、频率派最优检验、贝叶斯先验与 Bernstein-von Mises 定理、统计决策论（站内基础对照：[MIT 18.650](../数理统计/MIT18650.md)）。
        3. **Computational Statistics**：非参数核平滑与样条、Bootstrap、EM 算法与潜变量模型、隐马尔可夫模型（HMM）与数值统计计算（站内对应：[统计计算](../统计计算与模拟/index.md)）。
        4. **Statistical Machine Learning**：偏差-方差分解、Ridge/Lasso、SVM、随机森林与 Boosting、神经网络导论与无监督学习（站内对应：[ISLP](../机器学习/ISLP.md) / [UCB CS189](../机器学习/CS189.md)）。
        5. **Statistical Programming**：面向可复现统计软件的工程规范，涵盖高级 R 向量化、`Rcpp` C++ 接口加速、单元测试与包发布（站内参考：[可复现数据科学软件工程](../软件工程/Data-SWE-Reproducibility.md)）。

    * **高阶选修池（9 选 4）**：*Advanced Topics in Statistical Machine Learning*（RKHS、变分推断与生成模型）、*Algorithmic Foundations of Learning*（随机优化、在线凸优化与 Bandit，站内参考 [多臂老虎机](../强化学习与序列决策/Bandits.md)）、*Advanced Simulation Methods*（HMC / SMC）、*Bayes Methods*（分层贝叶斯、高斯过程与 ABC，站内对应 [Aalto BDA3](../贝叶斯统计/Aalto-BDA3.md)）、*Graphical Models*、*Probability and Statistics for Network Analysis*（ERGM 与谱分析，站内参考 [复杂网络科学](../图数据科学与网络分析/Network-Science.md)）、*Stochastic Models in Mathematical Genetics* / *Climate Statistics*。

    **3. 牛津互联网研究院：`MSc in Social Data Science`（OII 主导）**

    联合统计、计算机、工程科学与社会/政治学系授课，代表计算社会科学课程体系（站内对应：[MIT 14.310x 计算社科](../领域数据科学/MIT14310x.md) 与 [因果推断](../因果推断与实验设计/Causal-Inference.md)）：

    * **核心必修**：*Fundamentals of Social Data Science (in Python)*（API 行为数据抓取、文本/日志清洗、Git 与服务器工作流）、*Applied Analytical Statistics*（观察性社会数据建模与推断陷阱）、*Research Design for Social Data Science*（数字痕迹数据的效度、可复现性与因果解释）、*Machine Learning*（融入算法公平性、可解释性与问责）、*Data and Society I & II*（数据治理、隐私法理与 AI 监管）。
    * **特色选修与论文**：*NLP for Social Sciences*、*Social Network Analysis*、计算经济学、因果推断、AI 治理与互联网监管，最后提交 12,000 字实证硕士论文。

=== "Imperial"

    **学科沿革与定位**

    帝国理工学院（Imperial College London）的数据科学本科与硕士布局涵盖两条路径：一是商学院牵头设立的正式跨学科联合本科学位 **`BSc Economics, Finance and Data Science`（UCAS: `L1N3`，[2026–2027 官方项目规范](https://www.imperial.ac.uk/media/imperial-college/study/programme-specifications/icbs/2627/L1N3-BSc-Economics-Finance-and-Data-Science-2026-27.pdf)）**，将微观/宏观经济、金融计量与数据科学核心建模直接整合为三年制主修（在跨校分层中与 [MIT Course 6-14](./MIT.md) 同属领域联合主修 `Pool A`）；二是数学系传统的三年制 **`BSc Mathematics with Statistics`（UCAS: `G1G3`）**，模块按难度清晰编号为 `MATH400xx`（大一 Level 4）→ `MATH500xx`（大二 Level 5）→ `MATH600xx`（大三 Level 6）→ `MATH700xx/701xx`（Level 7 硕士级）。研究生阶段，数学系与计算机系各自开设代表性授课型硕士，鲜明呈现了“统计推断导向”与“AI 感知与系统导向”的分工。

    **1. 数学系三年制本科：`BSc Mathematics with Statistics (G1G3)`**

    | 学年 | 官方课号与核心模块 | 培养定位与数理递进 |
    | :--- | :--- | :--- |
    | **Year 1**<br>（纯数理统修） | `MATH40001` *Intro to University Mathematics*（集合论与证明）、`MATH40002` *Analysis*（实分析）、`MATH40003` *Linear Algebra and Groups*、`MATH40004` *Calculus with Applications*、`MATH40005` *Probability and Statistics*、`MATH40006` *Intro to Computation*（Python 科学计算与算法）、`MATH40007` *Intro to Applied Mathematics*、`MATH40008` *Individual Research Poster Project* | 整学年完成形式化证明、实分析、线代与 Python 数值计算训练，无无关通识课 |
    | **Year 2**<br>（统计分流） | • 必修：`MATH50001` *Real & Complex Analysis*、`MATH50003` *Linear Algebra*、`MATH50004` *Multivariable Calculus & Differential Equations*<br>• 统计主干：`MATH50010` *Probability for Statistics*、`MATH50011` *Statistical Modelling 1*（线性模型与回归）<br>• 重要选修与科研：`MATH50006` *Lebesgue Measure and Integration*（勒贝格测度论）、`MATH50009` *Principles of Programming*（OOP 与数据结构）、`MATH50002` *Group Research Project* | 在大二同步提供勒贝格测度论与面向对象编程，兼顾测度概率与软件工程基础 |
    | **Year 3**<br>（高阶专修） | 从 50+ 研究导向模块选修（每门 7.5 ECTS，多与 Level 7 双编号同源）：`MATH60049` *Intro to Statistical Learning*、*Statistical Modelling 2*（GLM、分层模型与生存分析）、*Time Series Analysis*、*Stochastic Simulation*、*Applied Probability*、*Bayesian Statistics*、*Games and Risk-Based Decisions* | 直接衔接高维统计、随机模拟与贝叶斯推断（站内对应：[ISLP](../机器学习/ISLP.md)、[时间序列](../回归与统计建模/Time-Series.md)、[Aalto BDA3](../贝叶斯统计/Aalto-BDA3.md)） |

    **2. 帝国理工双线硕士对照：数学系 vs. 计算机系**

    | 对比维度 | 数学系：`MSc Statistics (Data Science & Machine Learning)` | 计算机系：`MSc Computing (AI & Machine Learning)` |
    | :--- | :--- | :--- |
    | **秋季核心必修** | *Probability for Statistics*、*Fundamentals of Statistical Inference*、*Applied Statistics*、*Computational Statistics and Machine Learning*、*Data Science*（端到端流水线与规模化计算） | `COMP70015` *Mathematics for Machine Learning*（多元微积分、MLE/MAP、PCA/SVD、梯度优化）、`COMP70050` *Machine Learning*、软件工程与系统编程底座 |
    | **春季代表选修课号** | `MATH70083` *Statistical Learning for High-Dimensional Data*、`MATH70149` *Optimisation for Statistics*、`MATH70099` *Big Data: Statistical Scalability with PySpark*、`MATH70101` *Deep Learning* (7.5 ECTS)、`MATH70148` *Probabilistic Generative Models*、`MATH70081` *Nonparametric Statistics*、`MATH70046` *Time Series Analysis*、`MATH70139` *Spatial Statistics*、`MATH70047` *Stochastic Simulation*、`MATH70090` *Bayesian Methods* | `COMP70028` *Reinforcement Learning*、`COMP70113` *Generative AI*、`COMP70110` *Computer Vision*、`COMP70014` *Machine Learning for Imaging*、`COMP70114` *Machine Learning Systems and Hardware*、`COMP70103` *Statistical Information Theory*、`COMP70100` *Computational Neurodynamics* |
    | **侧重与站内映射** | 强于推断严谨性、高维不确定性量化、时空统计与 PySpark 可扩展性（对应 [Stanford EE364A](../最优化与运筹/EE364A.md)、[现代大规模数据栈](../并行与分布式数据系统/Modern-Data-Systems.md)、[Aalto BDA3](../贝叶斯统计/Aalto-BDA3.md)） | 强于感知智能、生成式 AI、强化学习与 ML 硬件系统（对应 [UCB CS285](../强化学习与序列决策/CS285.md)、[Stanford CS236](../深度学习/CS236.md)、[CMU 10-414](../机器学习系统/CMU10414.md)） |

=== "Edinburgh"

    **学科沿革与定位**

    爱丁堡大学（University of Edinburgh）的 **School of Informatics（信息学院）** 是欧洲人工智能、机器学习、自然语言处理与理论计算机研究的重要中心（Geoffrey Hinton、Christopher Williams 等学者曾在此任教或求学）。在爱丁堡官方学位条例与课表库（DRPS）中，数据科学呈双轨布局：

    * **全日制普通荣誉本科**：信息学院不另设孤立的普通全日制 `BSc Data Science`，而是在 `BSc Artificial Intelligence and Computer Science`、`BSc Computer Science` 及联办的 `BSc Computer Science and Mathematics` 大二阶段，全员强制植入 20 学分核心课 **`INFR08030 Informatics 2 - Foundations of Data Science`**，高年级自由衔接庞大的 `INFR10/11` 机器学习、数据库与检索课群。
    * **四年制产学融合学徒本科 `BSc (Hons) Data Science (Graduate Apprenticeship)`（DRPS: `UTBSCDATSC1F`，历史特例）**与**代表性授课型硕士 `MSc Data Science`（`PTMSCDATSC1F`）**：前者由信息学院与数学学院联合设计，总计 480 SCQF Credits（每年 120 Credits），将数学、计算算法与贯穿四年的企业数据工程实训结合在一起。*(口径提醒：2026 年 12 月核查 DRPS 系统发现，`current/dpt/utbscdatsc1f.htm` 实际页面仍标注 `2023/2024` 且仅列第三、第四学年，`2024–2027` 学年直达页均返回 404；其当前招生状态待核，故在跨校统计中将其单列为历史学徒制特例，不计入普通全日制本科共同核心分母。)*

    **四年制 `BSc (Hons) Data Science (UTBSCDATSC1F)` 历史官方课表（参考 2023/24 及此前完整架构）**

    | 学年（SCQF 层级） | 官方课号 | 官方课程名称 | 学分 | 开设学院 | 核心教学内容与站内映射 |
    | :--- | :--- | :--- | :---: | :---: | :--- |
    | **Year 1**<br>（Level 8, 120 Cr） | `MATH08057` / `08058` | **Intro to Linear Algebra** / **Calculus and its Applications** | 20 / 20 | 数学 | 与纯数学系大一同标的线代与微积分（站内对应：[MIT 18.06](../数学基础/MIT1806.md)、[MIT 18.01/02](../数学基础/MIT-Calculus.md)） |
    | ↳ *Year 1 续* | `MATH08059` | **Proofs and Problem Solving** | 20 | 数学 | 大一强制数学证明课：归纳法、集合论、数论与抽象推理 |
    | ↳ *Year 1 续* | `INFR08025` / `08029` | **Informatics 1 - Intro to Computation** / **OOP** | 20 / 20 | 信息 | 函数式编程（Haskell）与有限状态机/逻辑双线并进；Java 面向对象与测试驱动开发 |
    | ↳ *Year 1 续* | `MATH08077` 等 | **Option Group A**（如 *Intro to Data Science*） | 20 | 数学 | 使用 R 与 GitHub 完成 EDA、数据清洗与可复现报告写作 |
    | **Year 2**<br>（Level 8, 120 Cr） | `INFR08030` | **Informatics 2 - Foundations of Data Science** | 20 | 信息 | 大二核心枢纽课：Python 数据生态、描述与推断统计、可视化感知、回归聚类与数据伦理（站内对应：[UCB Data 100](../数据科学导论/Data100.md)） |
    | ↳ *Year 2 续* | `INFR08026` | **Informatics 2 - Intro to Algorithms and Data Structures** | 20 | 信息 | 渐近复杂度、图算法、动态规划与树/哈希结构（普通 CS 线另配 `INFR08031 Discrete Math and Probability`） |
    | ↳ *Year 2 续* | `MATH08063` / `08066` / `08068` | **Several Variable Calculus & DE** / **Probability** / **Facets of Mathematics** | 20 / 10 / 10+ | 数学/信息 | 多元微积分与拉格朗日乘子、极限定理严格推导、数学建模专题 + 连续两个暑期各 10 周企业数据实训 |
    | **Year 3**<br>（Level 10, 120 Cr） | `INFR10086` | **Machine Learning** | 20 | 信息 | 荣誉级 ML 核心：贝叶斯分类、线性/逻辑回归、核方法、反向传播与泛化评估 |
    | ↳ *Year 3 续* | `MATH10098` / `10095` | **Numerical Linear Algebra** / **Statistical Methodology** | 10 / 10 | 数学 | QR/SVD/Cholesky 数值稳定性、条件数与大规模迭代求解器（CG/GMRES）；似然理论与 GLM（站内对应：[数值线性代数与科学计算](../数学进阶/Numerical-Analysis.md)） |
    | ↳ *Year 3 续* | `INFR10080` 等 | **Honours Options**（如 *Intro to Databases* / `MATH10068` *Honours Analysis*） | 20+ | 信息/数学 | 关系代数、SQL 优化、事务并发控制；另含企业实战评估模块 `INFR09052` (20) 与 `INFR10075` (40)（站内对应：[UCB CS186](../数据库系统/CS186.md)） |
    | **Year 4**<br>（Level 10/11, 120 Cr） | `INFR10081` & `10082` | **Honours Project & Project Proposal** | 40 + 20 | 信息 | 独立端到端数据科学研究或工程毕业设计（含开题综述与系统交付，另含 `INFR10083` 20 学分高级实训） |
    | ↳ *Year 4 / MSc 选修* | `INFR11130` / `11088` / `11145` | **MLPR** / **Extreme Computing** / **Text Technologies for DS (TTDS)** | 20 / 10–20 / 20 | 信息 | `INFR11130`（Iain Murray 贝叶斯概率视角重构高斯过程、VAE 与自动微分）；`INFR11088`（MapReduce/Spark 流与图分布式计算）；`INFR11145`（倒排索引、BM25 与现代神经信息检索，亦为 `MSc Data Science` 核心重课） |

=== "UCL"

    **学科沿革与定位**

    伦敦大学学院（UCL）的统计科学系由现代统计学奠基人之一 Karl Pearson 创立。其三年制 **`BSc Data Science`（UCAS: `G303`）** 由统计科学系主导，并打通了 UCL 计算机系的高阶选修通道。

    UCL 的方案设计有一个很务实的特点：为了避免统计系学生在计算机系跨选算法课出现衔接断层，统计科学系选择自主建设 **`STAT0040`（编程）→ `STAT0041`（数据结构与算法）→ `STAT0042`（统计机器学习）→ `STAT0043`（Inference at Scale 大规模可扩展推断）** 四门专属核心课，同时保留大三直接选修计算机系 `COMP0078/0080/0081/0084` 的接口。

    **三年制 `BSc Data Science (G303)` 逐年核心课表**

    | 修读学年 | 官方课号与课程名称 | 核心定位与站内映射 |
    | :--- | :--- | :--- |
    | **Year 1**<br>（大一打底） | • `STAT0002` **Intro to Probability and Statistics** + `STAT0003` **Further Probability and Statistics**<br>• `STAT0004` **Intro to Practical Statistics**（R 统计实践）<br>• `STAT0040` **Programming Fundamentals**（面向 DS 的 Python 计算基础）<br>• `MATH0045` **Calculus and Linear Algebra** + `MATH0046` **Calculus in Several Dimensions**<br>• `INST0001` **Database Systems A**（信息学系数据库系统） | 第一学年即覆盖多元微积分、线代、两轮概率统计、R/Python 编程与数据库（站内对应：[MIT 18.06](../数学基础/MIT1806.md)、[UCB Data 101](../数据工程与集成/Data101.md)） |
    | **Year 2**<br>（大二进阶） | • `STAT0005` **Probability and Inference**（多元分布与形式化统计推断）<br>• `STAT0006` **Regression Modelling**（线性与广义线性回归）<br>• `STAT0023` **Computing for Practical Statistics**（进阶统计计算）<br>• `STAT0041` **Algorithms and Data Structures**（专为 DS 开设的数据结构与算法）<br>• `STAT0045` **Statistical Design and Data Ethics**（实验设计、抽样调查与数据伦理）<br>• `MATH0047` **Advanced Linear Algebra**（高级线代与矩阵谱分解）<br>• *跨院系选修单元*（可选 CS、经济或管理模块） | 矩阵进阶、回归诊断、统计计算与实验设计伦理齐头并进（站内对应：[MIT 18.065](../数学进阶/MIT18065.md)、[CMU 36-402](../回归与统计建模/CMU36401-402.md)、[统计计算](../统计计算与模拟/index.md)） |
    | **Year 3**<br>（专精与毕业论文） | • **核心必修**：`STAT0042` **Statistical Machine Learning**、`STAT0043` **Inference at Scale**（海量样本与超高维协变量下的可扩展统计推断与分布式架构）、`STAT0035` **Project**（占大三 25%+ 权重的独立研究论文）<br>• **高阶选修池（`STAT` + `COMP` 双池联动）**：<br>  - 统计系：`STAT0008` *Statistical Inference*、`STAT0030` *Statistical Computing*、`STAT0031` *Applied Bayesian Methods*（MCMC 与概率编程）、`STAT0044` *Computational Statistics*、`STAT0046` *Applied Multivariate & High-Dimensional Methods*<br>  - 计算机系：`COMP0078` *Supervised Learning*、`COMP0081` *Applied Machine Learning*、`COMP0080` *Graphical Models*、`COMP0084` *Information Retrieval & Data Mining* | 将现代统计学习、可扩展推断与贝叶斯计算结合起来（站内对应：[Aalto BDA3](../贝叶斯统计/Aalto-BDA3.md)、[UCB CS189](../机器学习/CS189.md)、[现代大规模数据栈](../并行与分布式数据系统/Modern-Data-Systems.md)） |

=== "LSE"

    **学科沿革与定位**

    伦敦政治经济学院（LSE）的三年制 **`BSc Data Science`（Code: `UBDSC`）** 同样由统计系主持，但依托 LSE 在经济学、金融学与社会科学领域的长期积淀，形成了鲜明的**“数理统计 + 机器学习/AI + 运筹最优化 + 经济与金融计量”**交叉结构。针对科技平台定价、拍卖机制、宏观时序预测与政策因果评估等现实问题，LSE 从大一开始就为学生开放微观/宏观经济学或严格数学分析的分流选修。

    **三年制 `BSc Data Science (UBDSC)` 逐年核心课表**

    | 修读学年 | 官方课号与课程名称（括号内为 LSE 学分单元） | 核心定位与站内映射 |
    | :--- | :--- | :--- |
    | **Year 1**<br>（大一打底） | • `ST102` **Elementary Statistical Theory** (1.0 全学年概率与数理统计导论)<br>• `MA100` **Mathematical Methods** (1.0 全学年微积分与线性代数)<br>• `ST101A` **Programming for Data Science** (0.5 Python 编程)<br>• `ST115` **Managing and Visualising Data** (0.5 数据管理、SQL 与可视化)<br>• **社科/数理四选一 (1.0)**：`EC1A3`/`EC1B3` *Micro/Macroeconomics I*、`AC102` 财务会计 或 `MA102` *Mathematical Proof and Analysis*<br>• `LSE100` 跨学科社会议题研讨课 | 用一年完成概率统计、微积分线代、Python/SQL 可视化及经济学或实分析切入 |
    | **Year 2**<br>（大二进阶） | • `ST206` **Probability and Distribution Theory** (0.5 中级分布理论)<br>• `ST211` **Applied Regression** (0.5 应用回归与诊断)<br>• `MA214` **Algorithms and Data Structures** (0.5 数学系算法与数据结构)<br>• `ST207` **Databases** (0.5 关系与非关系型数据库设计)<br>• `MA222` **Further Mathematical Methods (Linear Algebra)** (0.5 高等线代) + `MA221`（高等微积分）或 `MA102`（实分析）<br>• **1.0 单元跨系选修**：常选 `MA231` **Operational Research Methods**（运筹优化）、`EC2C1` **Econometrics I**（计量经济学）或金融风险模块 | 衔接中级统计回归、数据结构、数据库与运筹/计量工具（站内对应：[MIT 15.053（对标 MS&E 111）](../统计决策与运筹/MSE111-15053.md)、[MIT 14.310x 计算社科](../领域数据科学/MIT14310x.md)） |
    | **Year 3**<br>（专精与毕业课题） | • **核心必修**：`ST310` **Machine Learning** (0.5 统计 ML 与高维预测)、`ST311` **Artificial Intelligence** (0.5 搜索、强化学习、深度学习与智能体)、`ST312` **Applied Statistics Project** (0.5 毕业应用课题)<br>• **2.0 单元高阶选修池（统计 + 最优化 + 金融计量）**：<br>  - `MA333` **Optimisation for Machine Learning**（机器学习连续优化）<br>  - `ST300` *Regression and Generalised Linear Models*、`ST302` *Stochastic Processes*<br>  - `ST304` **Time Series and Forecasting**（时间序列与宏观金融预测）<br>  - `ST308` **Bayesian Inference**（贝叶斯推断）<br>  - 量化金融、精算风险、博弈论或因果微观计量模块 | 打通预测建模、连续优化、时间序列与经济金融决策（站内对应：[Stanford EE364A](../最优化与运筹/EE364A.md)、[时间序列](../回归与统计建模/Time-Series.md)、[MIT 18.S096 量化金融](../领域数据科学/MIT18S096.md)） |

---

## 三、 对自学者的参考与取舍

* **值得借鉴的培养设计**
    * **重视贝叶斯视角与蒙特卡洛计算模拟**：从牛津的 `SC5`/`SC7`、帝国理工的 `MATH70047`/`MATH70090`/`MATH70148`、爱丁堡的 `INFR11130` 到 UCL 的 `STAT0031`，英国高校普遍把机器学习放在概率生成建模、后验采样与不确定性量化的统一框架下教授。自学时可在完成数理统计后，跟进 [Statistical Rethinking](../贝叶斯统计/Statistical-Rethinking.md) 或 [Aalto BDA3](../贝叶斯统计/Aalto-BDA3.md)。
    * **将实验设计、建模诊断与数据伦理纳入主干**：UCL 大二必修的 `STAT0045`、牛津的 `Applied Statistics` 与 OII 的 `Research Design` 反复训练学生在建模前审视数据抽样机制、选择偏差与残差假设，这一训练与郁彬教授的 [*Veridical Data Science*（PCS 框架）](../好书推荐.md) 高度呼应。
    * **用紧凑周期直奔核心专业课**：UCL 与 LSE 的三年制结构不含北美式通识学分，适合已经完成大学通识或正在转行的自学者参照排课顺序，快速在 1.5–2 年内建立完整的统计、数据库、优化与机器学习骨架。
* **自学时的裁剪与平衡**
    * **纯数学公理化分支按需取舍**：Oxford 与 Imperial 本科前两年包含较多群论、复分析、度量空间与勒贝格测度论，适合计划深造概率统计或学习理论的学习者；偏应用分析或工程系统的自学者不必在此卡关。
    * **一年制授课型硕士节奏偏紧**：Oxford 与 Imperial 的 12 个月 MSc 假定学生已具备高强度数学与统计背景，自学对照其课单时，应先确保 [DS 学习规划](../DS学习规划.md) 中的基础共识模块扎实，再拉长周期逐门消化。
