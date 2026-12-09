# NASEM 美国国家科学院 (2018) 与 ASA-PCMI (2017) 本科数据科学课程指南深度研读

> **核心文献双璧档案**
> 1. **NASEM (2018) 跨学科最高官方共识报告**
>    - **英文原名**：*Data Science for Undergraduates: Opportunities and Options*（共识研究最终报告；其先导中期报告为 2017 年 *Envisioning the Data Science Discipline: The Undergraduate Perspective*）
>    - **发布机构**：美国国家科学院、工程院和医学院（**National Academies of Sciences, Engineering, and Medicine, NASEM**），受美国国家科学基金会（NSF）委托立项
>    - **委员会联合主席（Co-Chairs）**：Laura M. Haas（IBM Research 院士 / UMass Amherst 信息与计算机科学学院院长，数据库系统泰斗）、Alfred O. Hero III（University of Michigan 电气工程、计算机科学与统计学讲座教授）
>    - **历史地位**：美国科学界最高咨询机构对“本科数据科学究竟是一门怎样的独立学科”做出的**国家级跨学科定调白皮书**。首次正式提出并系统界定了数据科学教育的灵魂概念——**“Data Acumen”（数据敏锐度）**及其十大核心支柱，并拟定了著名的《数据科学家誓言》（*Data Science Oath*）。
> 2. **PCMI / ASA (2017) 统计与数学界里程碑课程指南**
>    - **英文原名**：*Curriculum Guidelines for Undergraduate Programs in Data Science*
>    - **出处与年份**：发表于统计学顶级综述年刊 *Annual Review of Statistics and Its Application*，2017 年第 4 卷（源于 2016 年夏季 **Park City Mathematics Institute [PCMI]** 为期三周的 25 名跨学科顶尖学者闭门研讨，获**美国统计学会 ASA** 官方背书推广）
>    - **领衔作者**：Richard D. De Veaux（Williams College），核心执笔人包括 Benjamin S. Baumer（Smith College）、Deborah Nolan（UC Berkeley）、Robert Gould（UCLA，ASA DataFest 创始人）等 25 位来自统计、数学与计算机系的教育改革先锋
>    - **历史地位**：**统计学与数学界推动数据科学独立建系建专业的奠基性课程设计蓝图**。彻底打破了传统“微积分三连 + 数理统计 + 计算机导论简单拼盘”的臃肿先修课陷阱，开创了“从第一天就以真实数据为中心”的 **10 门课一体化本科专业方案**。

---

## 一、 历史脉络：从 ASA 2015“三方共建宣言”到跨学科国家级共识

在 2015 年之前，学界曾激烈争论“数据科学究竟只是统计学的时髦新马甲，还是计算机系的大数据分支”。
2015 年 10 月，**美国统计学会（ASA）理事会**由 David van Dyk 领衔发布了具有历史转折意义的官方声明——***ASA Statement on the Role of Statistics in Data Science***（《关于统计学在数据科学中作用的声明》）。在这份声明中，统计学会主动放下门户之见，坦诚宣布现代数据科学必须建立在**三大基础专业共同体（Three Foundational Communities）**平等协同的底座之上：
1. **Database Management（数据库管理）**：负责异构数据资源的转换、汇聚、组织与治理；
2. **Statistics and Machine Learning（统计学与机器学习）**：负责将原始数据转化为知识、量化不确定性并构建预测/解释模型；
3. **Distributed and Parallel Systems（分布式与并行系统）**：提供承载大规模数据分析的计算基础设施与算法实现。

正是在这一“拒绝单一学科垄断、倡导深度有机融合”的共识推动下，**2016–2017 年的 PCMI/ASA 课程指南**与 **2018 年的 NASEM 国家科学院共识报告**相继问世，共同构成了现代跨学科数据科学本科教育的“双子星宪章”。

---

## 二、 NASEM (2018) 核心思想与“Data Acumen”（数据敏锐度）十大支柱完整还原

### 2.1 灵魂概念：什么是 “Data Acumen”（数据敏锐度）？
NASEM 委员会在报告第二章提出了一个影响深远的论断：**本科数据科学教育的终极目标，不是培养只会背诵统计公式或熟练调用软件工具的技术工匠，而是要向学生注入“Data Acumen”（数据敏锐度 / 数据审慎判断力）。**

> **Data Acumen 的官方界定内涵**：是指面对复杂的现实世界数据问题时，**运用数据做出正确、稳健且合乎伦理的判断与决策（make good judgments and decisions with data）的综合素养**。它要求学习者能够敏锐嗅出数据采集背后的偏差、洞察模型假设在真实场景中的脆弱性、权衡计算可扩展性与统计精确度，并深刻意识每一行代码输出背后对人类社会的真实后果。

NASEM 明确指出：Data Acumen **无法仅靠读书或听课习得**，必须在反反复复接触“真实、规模化、肮脏且带有领域语境的数据全周期实战”中锤炼而成。

### 2.2 构成 Data Acumen 的 10 大核心知识与能力支柱（Ten Key Concepts）

报告完整定义了支撑 Data Acumen 不可或缺的 **10 个核心维度**（以下保留官方英文原名并进行深度内涵还原）：

#### 1. `Mathematical foundations`（数学基础）
- **核心内涵**：作为数据表征、结构变换与算法收敛的底层母语，而非脱离应用的形式化纯数学证明体操。
- **关键子项**：
  - **线性代数与矩阵理论**（向量空间、正交投影、特征值分解、奇异值分解 SVD、高维空间几何直觉——被列为第一优先级数学语言）；
  - **多元微积分**（偏导数、梯度、Hessian 矩阵、高维积分，服务于概率密度与模型学习）；
  - **最优化方法**（凸优化与非凸优化基础、拉格朗日乘子、梯度下降及其随机变体的收敛机制）；
  - **离散数学与集合/图论**（关系代数逻辑、网络图结构、距离与范数度量空间）。

#### 2. `Computational foundations`（计算基础）
- **核心内涵**：将问题形式化为可执行、可扩展的计算过程的计算思维（Computational Thinking）与系统实现能力。
- **关键子项**：
  - **抽象与算法问题求解**（算法设计策略、时间与空间渐近复杂度评估）；
  - **多语言与多层编程能力**（熟练运用高级脚本分析语言如 Python/R、查询语言如 SQL，并理解底层编译语言与硬件加速边界）；
  - **数据结构与模拟仿真**（表、树、图、哈希结构，以及基于随机数的蒙特卡洛模拟实验）；
  - **大规模与分布式计算系统常识**（内存层级限制、并行化思维、云端与集群计算基础）。

#### 3. `Statistical foundations`（统计基础）
- **核心内涵**：在普遍存在随机噪声、抽样局限与混杂干扰的经验世界中，科学地量化不确定性并避免虚假发现的认识论武器。
- **关键子项**：
  - **变异性与不确定性思维（Variability & Uncertainty）**：深刻理解样本与总体的鸿沟、随机波动与系统性偏差（Bias vs. Variance）的区别；
  - **概率建模与分布理论**：条件概率、贝叶斯法则、常见随机过程与高维分布特性；
  - **数据生成机制：实验设计与抽样理论**：随机对照试验（RCT / A/B 测试）、分层与复杂抽样、观测性研究中的选择偏差；
  - **统计推断与因果推理（Inference & Causality）**：点估计与区间估计、假设检验与多重比较谬误（$p$-hacking / 假发现率 FDR 控制），以及严格区分**预测相关性与因果效应（Correlation vs. Causation）**。

#### 4. `Data management and curation`（数据管理与策展/治理）
- **核心内涵**：贯穿数据从原始捕获到归档销毁全生命周期的组织、清洗、存储与可信质量保障（常占实战精力的最大比重）。
- **关键子项**：
  - **异构数据采集与融合**：传感器、Web、文本、图像与表格多源数据的获取与实体链接（Entity Resolution）；
  - **数据清洗与整洁化（Data Wrangling & Cleaning）**：缺失数据产生机制识别（MCAR/MAR/MNAR）、异常值甄别、格式标准化与特征变换；
  - **存储模型与数据库架构**：关系型数据库（SQL）与非关系型（NoSQL/列式存储/图数据库）的设计与高效检索；
  - **数据策展与溯源（Curation & Provenance）**：元数据标准（Metadata）、数据血缘追踪、版本留存、长期可访问性与数据安全保护。

#### 5. `Data description and visualization`（数据描述与可视化）
- **核心内涵**：在动用复杂黑盒建模之前，先倾听数据本身的声音，通过汇总度量与图形编码揭示结构、检验假设并传达洞察。
- **关键子项**：
  - **探索性数据分析（EDA）**：稳健汇总统计量、多维交叉透视、分布形态与离群结构诊断；
  - **基于人类感知的可视化设计**：颜色、位置、尺度等视觉通道编码原则，坚决杜绝截断坐标轴、三维畸变等误导性图表；
  - **高维与动态交互可视化**：针对大规模时空数据、网络数据的降维投影展示与交互式探索仪表盘。

#### 6. `Data modeling and assessment`（数据建模与评估）
- **核心内涵**：打通统计建模文化（侧重机理与参数解释）与机器学习算法文化（侧重预测与泛化），并对一切模型保持批判性审视。
- **关键子项**：
  - **形式多样的模型武器库**：从线性/广义线性回归、时间序列、层次贝叶斯模型，到决策树/集成学习、聚类降维与深度神经网络；
  - **严苛的模型验证与评估**：样本外泛化测试（Out-of-sample Validation）、交叉验证、残差诊断、损失函数与业务非对称代价对齐；
  - **模型局限与敏感性审计**：追问“模型的前提假设在当前数据上成立吗？”“当输入分布发生漂移时模型何时失效？”（拒绝盲目迷信单一指标最优）。

#### 7. `Workflow and reproducibility`（工作流与可复现性）
- **核心内涵**：现代数据科学作为“科学”的底线保障——任何分析结论如果无法被他人（或三个月后的自己）完整重现与审计，就毫无科学价值。
- **关键子项**：
  - **端到端可编程流水线**：彻底告别手工在 Excel 里剪切粘贴的不可追溯操作，实现从原始数据读入到图表报告生成的全脚本化驱动；
  - **文学化编程与动态文档（Literate Programming）**：利用 Jupyter Notebooks、R Markdown / Quarto 将代码、数学公式、可视化与推理论述无缝编织；
  - **工程化复现工具链**：代码与数据版本控制（Git）、软件依赖与容器环境锁定、自动化工作流调度与完整实验日志留存。

#### 8. `Communication and teamwork`（沟通与团队协作）
- **核心内涵**：数据科学极少是单打独斗的闭门造车，必须具备跨语言、跨文化、跨专业壁垒的双向翻译与协同作战能力。
- **关键子项**：
  - **受众导向的多模态表达**：能够将复杂的统计置信度与算法权衡，转化为政策制定者、医生、高管或公众听得懂且不被误导的清晰叙事；
  - **诚实沟通不确定性**：不夸大模型确定性，清晰交代数据盲区与潜在风险；
  - **跨学科团队角色协作**：在由领域专家、数据工程师、统计学者与产品人员组成的敏捷团队中有效倾听、代码互审与协同交付。

#### 9. `Domain-specific considerations`（领域特定考量）
- **核心内涵**：**没有“真空中的数据”，一切数据皆有其诞生的土壤。** 缺乏领域知识的数据分析极易闹出“统计显著但常识荒谬”的笑话，甚至酿成灾难。
- **关键子项**：
  - **问题框定（Problem Formulation）**：与领域专家深度对话，将模糊的业务/科学痛点转化为可测量、可验证的数据科学命题；
  - **尊重领域机理与先验知识**：理解物理守恒律、生物实验批次效应、经济学激励反应或社会调查制度背景对数据分布的塑造；
  - **闭环落地验证**：将模型输出放回真实领域工作流中检验其可解释性与可操作性。

#### 10. `Ethical problem solving`（伦理问题求解）
- **核心内涵**：伦理不是项目结题前走过场的盖章合规，而是嵌入在“采集什么数据、定义什么目标函数、如何设定阈值、如何部署上线”每一步的技术与良知抉择。
- **关键子项**：
  - **隐私、保密与知情同意**：防止数据滥用、重识别攻击与越权监控；
  - **公平性、偏见审计与算法正义（Fairness, Accountability, and Transparency）**：敏锐识别历史训练数据中潜藏的种族、性别、阶层结构性偏见，防止模型将其合法化与自动化放大；
  - **职业操守与《数据科学家誓言》（*Data Science Oath*）**：报告附录专门仿照医学界《希波克拉底誓言》起草了《数据科学家誓言》，核心承诺包括：*“我将铭记我的数据并非冰冷的数字，而是真实的人类生命与福祉；我绝不羞于坦承‘我不知道’，也不会无视我的算法可能带来的潜在伤害……”*

### 2.3 NASEM 报告的另外两大战略教育主张
1. **“普及全体本科生的数据素养” + “多元培养路径（Multiple Pathways）”**：不仅要设数据科学专业（Major），还应让**所有专业的本科生**都修读入门数据科学课程；积极打通两年制社区大学向四年制大学的转学通道（2-to-4 Year Pathways），利用数据科学丰富的跨学科应用场景吸引女性与少数族裔进入 STEM 领域。
2. **体制创新**：呼吁大学打破传统院系争夺学分和教职的行政藩篱，建立跨院系联合治理架构，共同支持实验教学与真实案例诊所（Data Science Clinics）。

---

## 三、 PCMI / ASA (De Veaux et al., 2017) 课程指南与六大课程群体系还原

如果说 NASEM (2018) 确立了宏观哲学与十大能力维度，那么由 Richard De Veaux 等 25 位学者在帕克城数学研究所（PCMI）打磨出的《本科数据科学专业课程指南》（2017）则直接给出了**可落地的本科专业课表施工图**。

### 3.1 振聋发聩的核心诊断：为什么传统“数 + 统 + 计拼盘课表”走不通？
PCMI 学者们在调研全美早期数据科学项目时发现了一个致命误区（俗称“弗兰肯斯坦拼盘模式”）：许多高校直接把数学系的《微积分 I/II/III》《线性代数》、统计系的《概率论》《数理统计》和计算机系的《CS1/CS2》《数据结构》《数据库》生硬拼在一起。
- **后果**：学生光是修完枯燥孤立的前置先修课就要花掉 **14–16 门课（近三年时间）**！不仅挤爆了文理学院通常 10–12 门专业课的学分上限，更可怕的是——**学生直到大三下学期才第一次真正用编程去分析一份真实的脏数据**，早就在漫长割裂的纯理论推导中丧失了对数据的直觉与热情。
- **PCMI 破局原则**：**“Data at the Center”（从大一第一门课起就让真实数据处于中心）**，彻底重构数学、统计与计算的讲授顺序与融合方式！

### 3.2 六大核心知识与课程群板块完整还原

在 De Veaux et al. (2017) 原文第 2 节中，作者群定义了**六大基础胜任力支柱**（原文标题依次为：*1. Computational and statistical thinking; 2. Mathematical foundations; 3. Model building and assessment; 4. Algorithms and software foundations; 5. Data curation; 6. Knowledge transference—communication and responsibility*），并在随后的课程架构章节中将其与毕业顶石设计及伙伴学科深度整合，映射为支撑整个本科专业的 **6 大核心课程群板块**：

| 课程群板块 | 对应 PCMI 原文核心维度 | 关键教学内容重构与核心要求 |
| :--- | :--- | :--- |
| **板块 1：Data Description and Curation**<br>（数据描述、清洗与策展管理） | `Data curation` + EDA 入口 | **拒绝只给学生喂“干净玩具表（如 `iris`）”**。必须系统训练多源数据获取（API、网络抓取、非结构化文本）、正则表达式处理、关系型数据库与 SQL、数据整洁化（Tidy Data 范式）、数据血缘元数据以及复杂探索性可视化。 |
| **板块 2：Mathematical Foundations**<br>（面向数据重构的数学基础） | `Mathematical foundations` | **果断削减传统微积分中繁琐的积分技巧与纯分析证明！** 大幅提前并强化**应用线性代数**（矩阵运算、向量空间投影、特征分解、SVD 是重中之重）、多元微分梯度、**连续与离散最优化（Optimization）**以及图论与距离空间。 |
| **板块 3：Computational Thinking and Algorithmic Problem Solving**<br>（计算思维与算法问题求解） | `Computational thinking` + `Algorithms and software foundations` | 强调“双层编程素养”：既精通高层数据分析环境（R / Python 生态），又掌握通用算法设计与数据结构（树、图、哈希、搜索排序）、复杂度分析、并行与流式处理基础，以及 Git 版本控制与脚本自动化工程规范。 |
| **板块 4：Statistical Thinking and Modeling**<br>（统计思维与数据建模评估） | `Statistical thinking` + `Model building and assessment` | 将**统计思维**（抽样变异性、实验设计与观测偏差、因果 vs 相关、重抽样 Bootstrap/置换检验、贝叶斯与频率推断）与**广义建模**（多元回归、广义线性模型、正则化收缩、分类树/随机森林/机器学习预测验证、残差与过拟合诊断）深度熔铸为一个连续阶梯。 |
| **板块 5：Communication, Reproducibility, and Ethics**<br>（沟通叙事、可复现性与伦理责任） | `Knowledge transference—communication and responsibility` | 要求在**每一门专业课**中强制推行可复现动态报告（R Markdown / Jupyter），系统训练面向非技术决策者的可视化叙事与口头答辩，并将数据隐私、所有权、算法歧视与职业伦理案例贯穿始终。 |
| **板块 6：Capstone & Domain Integration**<br>（毕业顶石实战与外部领域融合） | `Capstone course` + `Outside discipline cognate` | **两大硬性毕业条件**：① 学生必须在某一实质性外部应用学科（Partner Discipline，如生物信息、经济学、社会学、环境科学等）修读至少 2–3 门进阶领域序列课；② 大四必须完成一门**高强度团队顶石课（Capstone）**，承接来自工业界、政府或科研实验室的真实开放式委托课题，独立走完从问题界定、脏数据治理到交付答辩的全闭环。 |

### 3.3 极具参考价值的 PCMI“10 门课一体化新型专业样板”（10-Course Integrated Blueprint）
为证明无需 16 门拼盘课也能高质量覆盖上述六大板块，PCMI 指南附录给出了一套专为数据科学量身定制的 **10 门核心课序列**（也是后来众多欧美名校改革的直接母本）：
1. **Intro to Data Science I**（大一上：零门槛起步，直接结合 R/Python 编程、可视化探索、初级清洗与重抽样推断思维处理真实数据集）
2. **Intro to Data Science II**（大一下：进阶数据获取、SQL 数据库、模块化编程、交互可视化与预测建模初阶）
3. **Math for Data Science I**（面向数据的线性代数、矩阵投影与多元微积分梯度直觉）
4. **Math for Data Science II**（面向数据的概率建模、随机模拟与最优化基础）
5. **Algorithms and Software Foundations**（数据结构、算法复杂度、软件工程工具链与可扩展计算）
6. **Data Curation — Databases and Data Management**（大规模关系/非关系数据库架构、ETL 管道、数据治理与隐私安全）
7. **Statistical Foundations and Linear Models**（现代统计推断、实验设计、多元回归与广义线性模型诊断）
8. **Machine Learning and Data Mining**（监督与无监督学习算法、交叉验证、高维特征学习与集成建模）
9. **Domain Elective / Advanced Modeling**（结合特定应用领域的时空/网络/文本建模或高阶领域定量课程）
10. **Data Science Capstone**（全周期团队真实课题实战、伦理审查与利益相关者交付汇报）

---

## 四、 三大权威标准横向对标：ACM (2021) vs. NASEM (2018) vs. ASA-PCMI (2017)

将计算机界（ACM）、最高跨学科学术院（NASEM）与统计数学界（ASA-PCMI）三份报告放在同一坐标系下对比，学科全貌瞬间清晰：

| 对比维度 | ACM (2021) 计算能力标准 | NASEM (2018) 国家科学院报告 | ASA-PCMI (2017) 课程指南 |
| :--- | :--- | :--- | :--- |
| **出发视角与主场** | 计算机科学界（明确聚焦“计算拼图”） | 国家级超学科视角（统合工、理、医、社科） | 统计学与数学教育改革派（联手 CS 学者） |
| **最高统摄概念** | `Competency = K + S + D`（三维胜任力） | **`Data Acumen`（数据敏锐度/判断力）** | **`Data at the Center`（以数据为中心的三维思维融合）** |
| **最不可替代的亮点** | 底层系统（`CCF`）、大数据分布式（`BDS`）、软件工程测试（`SDM`）与数据隐私安全（`DP`）颗粒度最细。 | 十大支柱最均衡全面；将工作流复现、领域语境与《数据科学家誓言》提升到认识论高度。 | 痛击传统数学/先修课冗长弊病；给出了最紧凑可执行的 **10 门课一体化改革路线图**与数学重排方案。 |
| **对传统课表的核心批判** | 批判传统 CS 把数据当附属品、缺乏数据治理与呈现视角；批判速成班缺乏软件工程与底层复杂度功底。 | 批判各院系各自为政的“筒仓式教学（Silos）”，反对将伦理和沟通边缘化。 | **批判“微积分三连+传统数理统计”阻挡学生尽早接触真实数据**，主张削减繁琐手算积分、大幅前置线性代数与最优化。 |

---

## 五、 对编写个人《DS自学指南》的核心启发与落地策略

NASEM (2018) 与 PCMI/ASA (2017) 对个人自学者具有**拯救劝退危机、重塑学习路径**的决定性价值：

1. **打破“先啃完三本厚数学书再碰数据”的自学最大劝退陷阱（践行 PCMI 的 *Intro to DS First* 路线）**：
   - 无数自学者死在第一阶段：买来《数学分析》《高等代数》《测度论概率》，发誓没学完绝不写代码碰数据，结果三个月后彻底放弃。
   - **指南设计铁律**：完全采纳 PCMI 指南的螺旋上升路径！**第 1 个月就应当是《Intro to Data Science》**——直接用 Python/R 对真实世界数据集做清洗、EDA 可视化和基于重抽样（Bootstrap / Simulation）的统计推断直觉建立；随后再带着真实问题进入**“面向数据科学重构的数学模块”（重点攻坚矩阵/线性代数 SVD + 多元梯度与最优化 + 概率建模，果断跳过传统高数里复杂的三角换元手算积分与冷门微分方程技巧）**！
2. **以 NASEM“Data Acumen 十大支柱”作为《DS自学指南》的全景体检雷达图**：
   - 市面上 90% 的网课和自学路线图都严重偏科——只覆盖了支柱 2（写 Python）、支柱 5（画图）和支柱 6（调机器学习模型），却在**支柱 3（实验设计、抽样偏差与因果推断）、支柱 4（数据策展与血缘治理）、支柱 7（可复现自动化工作流）、支柱 9（领域问题框定）和支柱 10（伦理与偏见审计）**上几乎为零。
   - 《DS自学指南》可以明确打出**“以培养 Data Acumen（数据敏锐度）为唯一核心”**的旗帜，用这十大支柱构建十个模块化能力徽章，让自学者一眼看出自己与顶尖科班人才的真实差距。
3. **强制设置“Partner Domain（伙伴领域深耕）+ Capstone（野生原始数据顶石项目）”毕业关**：
   - 遵循 PCMI 板块 6 要求，在指南最后阶段明确警告读者：**刷十个 Kaggle 清洗好的竞赛表格，不如独立针对你所在行业（医疗、金融、电商、教育、社会政策、制造业）自己从零抓取/收集一份原始脏数据，完成从业务问题定义、数据治理、统计/机器学习建模、不确定性评估到可复现交互报告发布的完整 Capstone 闭环**。

---

## 六、 原始文献出处与公开检索精读线索

1. **NASEM (2018) 最终共识报告（美国国家科学院出版社官网开放阅读 / 免费邮箱下载 PDF）**
   - **完整引用**：National Academies of Sciences, Engineering, and Medicine (NASEM), *Data Science for Undergraduates: Opportunities and Options*, The National Academies Press, Washington, DC, 2018. ISBN: `978-0-309-47559-4`.
   - **官方直达链接**：https://nap.nationalacademies.org/catalog/25104/data-science-for-undergraduates-opportunities-and-options （DOI: https://doi.org/10.17226/25104 ；重点精读 **Chapter 2: *Envisioning the Data Science Discipline*** 与附录 ***Data Science Oath***）。
2. **PCMI / ASA (2017) 本科数据科学课程指南（两个原版 PDF 均已存档至本地！）**
   - **本地离线原版 PDF（期刊正式发表排版版，16 页）**：[ASA_PCMI_2017_Curriculum_Guidelines_Undergraduate_Data_Science.pdf](../05-原始文献与培养方案原件/pdfs/ASA_PCMI_2017_Curriculum_Guidelines_Undergraduate_Data_Science.pdf)
   - **本地离线原版 PDF（含完整 10 门课详细教学大纲附录版，26 页）**：[DeVeaux_et_al_PCMI_Guidelines_arXiv_1801.06814.pdf](../05-原始文献与培养方案原件/pdfs/DeVeaux_et_al_PCMI_Guidelines_arXiv_1801.06814.pdf)
   - **完整引用与在线直链**：De Veaux et al. (2017), *"Curriculum Guidelines for Undergraduate Programs in Data Science"*, *Annual Review of Statistics and Its Application*, Vol. 4, pp. 15–30.
     - ASA 官方 PDF 直链：https://www.amstat.org/asa/files/pdfs/EDU-DataScienceGuidelines.pdf
     - Annual Reviews DOI：https://doi.org/10.1146/annurev-statistics-060116-053930
     - arXiv 含附录版：https://arxiv.org/abs/1801.06814
3. **ASA (2015) 统计学在数据科学中作用官方声明**
   - **完整引用**：American Statistical Association Board of Directors (David van Dyk et al.), *"ASA Statement on the Role of Statistics in Data Science"*, *Amstat News*, October 1, 2015. 检索关键词：`"ASA Statement on the Role of Statistics in Data Science" Amstat News`。
