# 全球流派与全景学习规划

> **快速入口**：如果你希望直接拿到一份**精简减负、经一手实测的起步顺序**，请先打开 [新手起步小指南（最小共同主干 + 四大分叉）](./新手起步小指南.md)；需要落地真实项目与报告规范，请查看 [综合实践与数据沟通指南](./综合实践与数据沟通指南.md)。本页侧重呈现全球高校的宏观流派差异与完整学科版图。

## 一、 为什么数据科学没有一张“万能课表”？

如果你翻过 [《CS 自学指南》(csdiy.wiki)](https://csdiy.wiki/)，会发现计算机科学的本科主干在过去三四十年里已经高度收敛：无论在哪所大学，核心课程大致都沿着“编程语言 → 数据结构与算法 → 计算机系统 → 操作系统 / 数据库 / 网络”依次展开。因此，给出一条相对统一的学年顺序是自然且成立的。

数据科学（Data Science）的情况不同。哈佛大学统计学教授孟晓犁在 *Harvard Data Science Review*（*HDSR*）创刊词中提出，数据科学并非一门封闭的传统单学科，而是由统计学、计算机科学、应用数学与具体领域科学共同构成的**跨学科“人造生态系统”**（详见 [Donoho 与学科边界讨论](./培养方案与学科标准/Donoho-Foundations.md)）。

正因如此，即便在最具代表性的研究型大学之间，关于“学生应当先学什么、重心放在哪里”，至今仍并存着三组代表性的教学分歧：

1. **课程组织范式：自顶向下的数据驱动（Top-down / Data-first） vs. 自底向上的基础先修（Bottom-up / Foundations-first）**
   * 前者主张在低年级减少前置门槛，尽早以真实数据和计算重抽样建立统计与编程直觉，再逐层回补数理理论（以 [UC Berkeley](./培养方案与学科标准/UC-Berkeley.md) 及 [ASA/PCMI 课程指南](./培养方案与学科标准/NASEM-ASA-PCMI.md) 为代表）；
   * 后者主张先系统修完数学分析、线性代数、数值方法与计算机基础，再切入数据管理、统计推断与机器学习（以 [ETH Zürich](./培养方案与学科标准/ETH-EPFL.md) 与 [北京大学](./培养方案与学科标准/PKU.md) 为代表）。
2. **建模方法论（Breiman“两种文化”）：生成式统计推断（Statistical / Generative Modeling） vs. 算法预测建模（Algorithmic / Predictive Modeling）**
   * 统计传统追问数据如何生成、参数有何含义、抽样与混杂带来了多大的不确定性；计算机与机器学习传统则接受现实机制高度复杂的前提，专注通过算法与优化提升样本外预测性能。现代数据科学培养的目标之一，就是让学生同时掌握这两种视角，而不是只学一边。
3. **学科边界定位：通用方法论学科（Methodological Discipline） vs. 情境嵌入的交叉学科（Context-Embedded Discipline）**
   * 一端强调抽象的数理、算法与数据系统共性；另一端则认为数据科学脱离具体研究对象（经济政策、生物医学、自然科学或商业系统）容易失去问题意识，因此把领域课程与数据伦理直接嵌入培养主干（见 [ACM 2021 本科课程标准](./培养方案与学科标准/ACM-2021.md) 与 [NASEM 报告](./培养方案与学科标准/NASEM-ASA-PCMI.md)）。

这也是本页标题写着“**仅供参考**”的原因：**既然学科本身不存在唯一标准答案，把所有名校方案硬揉成一套线性的“通关阶段表”既不准确，也会掩盖不同培养体系各自的取舍与特点。** 更务实的做法，是先认清哪些基本功不随工具换代失效，再直接对照几所代表院校的培养逻辑，结合自己的背景组合路径。

---

## 二、 时代与工具在变，哪些基本功不会过时？

每隔三五年，数据科学的工具栈就会完成一轮更迭：十年前业界热衷手配 Hadoop 集群，如今单机分析转向 [DuckDB 与 Polars](./并行与分布式数据系统/Modern-Data-Systems.md)；过去初学者花大量时间记忆 `Pandas` API 和手写样板代码，如今大语言模型与 Coding Agent 几秒内就能生成完整的清洗脚本和训练循环。

结合 David Donoho（2017 / 2024）、郁彬教授的 [*Veridical Data Science*（PCS 框架）](./好书推荐.md) 以及 2023–2026 年 [UC Berkeley 数据科学教育研讨会与 Dagstuhl 报告](./培养方案与学科标准/Global-Symposia-AI-Era.md) 的讨论，可以把数据科学里的知识粗略划分为**易变的工具（器）**与**相对不变的方法论底色**：

| 维度 | 易变的“器”（随技术周期迭代） | 相对不变的“底色”（值得长期投入） |
| :--- | :--- | :--- |
| **问题与数据来源** | 特定爬虫库、某一时期的商业 BI 模板 | **问题形式化与数据生成机制审视**：建模前追问抽样框、选择偏差与口径定义（警惕孟晓犁指出的“大数据悖论”——缺乏抽样质量控制的超大有偏样本，误差反而比小规模随机抽样更严重） |
| **统计与稳定性** | 机械查表背诵公式、固定软件点选菜单 | **统计思维与不确定性量化**：区分信号与噪声，排查多重检验假阳性与静默数据泄漏；用郁彬的 **PCS（可预测性、可计算性、稳定性）** 思路检验清洗与建模假设微调后结论是否稳健 |
| **预测与决策** | 追逐单一年度热门模型架构与调参技巧 | **从相关走向因果与最优决策**：预测准确不等于干预有效；借助实验设计（A/B Testing）、观测性因果识别（潜在结果 / DAG）与最优化理论回答反事实与资源分配问题 |
| **数学与计算系统** | 具体框架语法、过时分布式运维配置 | **数学表征、优化与计算边界**：用矩阵分解（SVD / 特征空间）表达高维结构，用微积分与凸优化理解损失求解，从内存层级、索引与复杂度理解大规模数据系统如何运转 |
| **工程与审验** | 手写重复性数据清洗与绘图样板代码 | **可复现工程纪律与证伪能力**：如 Donoho (2024) 指出的“无摩擦可复现性”与 Berkeley 研讨会共识——代码正在变廉价，能够用版本控制、测试断言与统计常识**审验并证伪模型/AI 输出**的能力愈发稀缺 |

全站的课程词典剥离了短期岗位标签，按原子学科组织，正是为了对齐这五项不易过时的基本功。

---

## 三、 参考路径：先修全景、最小共识与代表院校蓝图

对照全球 [29 所高校培养方案](./培养方案与学科标准/总览与对比.md) 可以看到，各校的培养取向差异明显，但本科低年级的共同基础重合度很高。下面先给出一张全站先修依赖总览与跨校共享的“最小共识基础”，再切换选项卡对照四组代表院校的完整课程脉络。

### 3.1 全站先修总览与最小共识基础

下图概括了全站核心学科之间的先修依赖（上方两层为跨校共享起步区，下方两层展示汇流与分叉；**点击节点可直接跳转到对应代表课程或章节**）：

```mermaid
%%{init: {'flowchart': {'curve': 'basis', 'nodeSpacing': 30, 'rankSpacing': 42, 'padding': 12}}}%%
flowchart TB
    subgraph L1["共同起步：工具、编程与基础数学"]
        Tools("现代计算工具<br/>Shell · Git · uv"):::base
        Prog("编程与数据结构<br/>CS61A · CS61B"):::base
        Math("微积分与线性代数<br/>MIT 18.01/02 · 18.06"):::base
        Prob("独立概率论<br/>Stat 110 / Data 140"):::base
    end

    subgraph L2["数据科学核心汇流"]
        DSCore("数据生命周期<br/>UCB Data 100"):::core
        Stat("数理统计与计算<br/>MIT 18.650 · 统计计算"):::core
        Opt("矩阵进阶与最优化<br/>MIT 18.065 · EE364A"):::depth
        DB("数据库与数据工程<br/>Data 101 / CS186"):::depth
    end

    subgraph L3["建模、决策与专题选修"]
        ML("机器学习核心<br/>ISLP · CS189 / CS229"):::depth
        Causal("因果推断与实验<br/>Data 102 · Stat 156"):::depth
        Adv("高阶专题与领域交叉<br/>DL · 贝叶斯 · 系统 · 领域"):::domain
    end

    Tools --> Prog
    Tools --> DSCore
    Prog --> DSCore
    Prog --> DB
    Math --> Prob
    Math --> Opt
    Math --> DSCore
    Prob --> Stat
    DSCore --> DB
    DSCore --> ML
    Stat --> ML
    Stat --> Causal
    Opt --> ML
    ML --> Adv
    Causal --> Adv
    DB --> Adv

    classDef base fill:#1e293b,stroke:#64748b,color:#f8fafc,stroke-width:1.2px
    classDef core fill:#0f766e,stroke:#2dd4bf,color:#f0fdfa,stroke-width:1.5px
    classDef depth fill:#312e81,stroke:#818cf8,color:#eef2ff,stroke-width:1.2px
    classDef domain fill:#78350f,stroke:#fbbf24,color:#fefce8,stroke-width:1.2px

    style L1 fill:transparent,stroke:#64748b,stroke-dasharray:4 3,stroke-width:1px
    style L2 fill:transparent,stroke:#0f766e,stroke-dasharray:4 3,stroke-width:1px
    style L3 fill:transparent,stroke:#6366f1,stroke-dasharray:4 3,stroke-width:1px

    click Tools "../必学工具/Shell/" "查看代表工具：Shell 与命令行"
    click Prog "../编程入门/CS61A/" "查看代表课：UCB CS61A"
    click Math "../数学基础/MIT1806/" "查看代表课：MIT 18.06"
    click Prob "../概率论/Stat110/" "查看代表课：Harvard Stat 110"
    click DSCore "../数据科学导论/Data100/" "查看代表课：UCB Data 100"
    click Stat "../数理统计/MIT18650/" "查看代表课：MIT 18.650"
    click Opt "../最优化与运筹/EE364A/" "查看代表课：Stanford EE364A"
    click DB "../数据工程与集成/Data101/" "查看代表课：UCB Data 101"
    click ML "../机器学习/ISLP/" "查看代表课：ISLP 统计学习"
    click Causal "../统计决策与运筹/Data102/" "查看代表课：UCB Data 102"
    click Adv "#33" "跳转至下方高阶专题与领域索引"
```

如果还没决定先侧重哪一所高校的思路，先把下面 **五块最小共识基础** 补齐，后续往任何方向深化都不会卡壳：

1. **工具链与编程抽象**：掌握 [Shell](./必学工具/Shell.md)、[Git & GitHub](./必学工具/Git.md)、[uv & Conda](./必学工具/Python环境管理.md) 与 [Jupyter / VS Code](./必学工具/Jupyter与VSCode.md)，配合 [MIT Missing Semester](./编程入门/Missing-Semester.md)；编程从 [Harvard CS50P](./编程入门/CS50P.md) 或 [UCB CS61A](./编程入门/CS61A.md) 起步，再用 [UCB CS61B](./数据结构与算法/CS61B.md) 建立数据结构与复杂度直觉。
2. **微积分、线性代数与独立概率论**：聚焦多元偏导、梯度与雅可比变换（[MIT 18.01 / 18.02](./数学基础/MIT-Calculus.md)）及向量空间、正交投影与特征分解（[MIT 18.06](./数学基础/MIT1806.md)）；把概率论单独学透，从 [Harvard Stat 110](./概率论/Stat110.md)、[UCB Data 140](./概率论/Data140.md) 或 [Stanford CS109](./概率论/CS109.md) 中择一精修。
3. **数据生命周期入门**：零起点或希望尽早接触真实数据，先看 [UCB Data 8](./数据科学导论/Data8.md)，随后通过 [UCB Data 100](./数据科学导论/Data100.md) 把 Pandas/SQL 清洗、探索性可视化、抽样偏差与经验风险最小化（ERM）串成完整的数据分析流程。
4. **统计推断与计算基础**：通过 [MIT 18.650](./数理统计/MIT18650.md)（或 [UCB Stat 135](./数理统计/Stat135.md)）建立参数估计与假设检验框架，并配合 [统计计算](./统计计算与模拟/index.md) 动手实现重抽样与蒙特卡洛模拟。
5. **SQL 数据工程与统计学习入门**：补齐关系型查询与数据管道常识（[UCB Data 101](./数据工程与集成/Data101.md) 或 [CS186](./数据库系统/CS186.md)），再用 [ISLP](./机器学习/ISLP.md) 建立机器学习与泛化评估的基础视角。

*(图中的二阶矩阵与最优化、因果推断与高阶专题，将在下方四组院校路径与 `3.3` 专题索引中展开。)*

---

### 3.2 四组代表院校路径（对照不同培养取向）

无论你是打算从零按某一所学校的思路推进，还是打完共同基础后决定往哪个方向加厚，都可以切换下方选项卡，对照四组代表院校的**学科沿革、培养逻辑、课程递进图与站内映射**：

=== "UC Berkeley"

    **学科沿革与定位**  
    [UC Berkeley](./培养方案与学科标准/UC-Berkeley.md) 是最早系统建立本科数据科学课程体系、且影响最广的高校之一。该项目最初由 EECS、统计系与信息学院联合发起，2018 年获批设立本科主修；2023 年 5 月，UC 校董会批准将其升格为独立学院 **CDSS（计算、数据科学与社会学院）**——这是伯克利逾半个世纪新建的第一个学院。由 Michael I. Jordan、Ani Adhikari、John DeNero 等学者主导设计的 `DATA` 原生核心课链已被全球上百所高校引进或改编。

    **培养逻辑与取舍**  
    伯克利反对“前两年只啃纯数与 C++、大三才碰真实数据”的传统排课，坚持**自顶向下的数据驱动范式**：大一先通过 [Data 8](./数据科学导论/Data8.md) 用 Python 重抽样建立统计推断直觉，并行修完编程、数据结构与数学基础，大二进入 [Data 100](./数据科学导论/Data100.md) 走通完整数据生命周期；高年级一边用 [Data 101](./数据工程与集成/Data101.md) 补齐大规模数据工程，另一边在学完 [Data 140](./概率论/Data140.md) 概率论后切入 [Data 102](./统计决策与运筹/Data102.md)（推断与决策）和 [CS189](./机器学习/CS189.md)，并强制搭配 **3 门跨学科领域聚焦课（Domain Emphasis）** 与 **1 门数据伦理课（HCE）**。大一第一学期就能用真实数据做推断实验，全程贴近现实问题；但若不在高年级选修池中主动补选最优化与高阶数学，连续数学和底层系统的深度会弱于偏重基础先修的理工路线。

    ```mermaid
    %%{init: {'flowchart': {'curve': 'basis', 'nodeSpacing': 26, 'rankSpacing': 40, 'padding': 10}}}%%
    flowchart LR
        B1("Data 8<br/>重抽样与推断直觉"):::core
        B2("CS61A/B · 线代<br/>计算与数学基础"):::base
        B3("Data 100<br/>数据生命周期主干"):::core
        B4("Data 140<br/>面向 DS 的概率论"):::base
        B5("Data 101<br/>数据工程管道"):::depth
        B6("Data 102 · CS189<br/>因果决策与 ML"):::depth
        B7("Domain Emphasis<br/>跨学科领域聚焦"):::domain

        B1 --> B3
        B2 --> B3
        B2 --> B4
        B3 --> B5
        B3 --> B6
        B4 --> B6
        B5 --> B7
        B6 --> B7

        classDef base fill:#1e293b,stroke:#64748b,color:#f8fafc,stroke-width:1.2px
        classDef core fill:#0f766e,stroke:#2dd4bf,color:#f0fdfa,stroke-width:1.5px
        classDef depth fill:#312e81,stroke:#818cf8,color:#eef2ff,stroke-width:1.2px
        classDef domain fill:#78350f,stroke:#fbbf24,color:#fefce8,stroke-width:1.2px

        click B1 "../数据科学导论/Data8/" "查看 UCB Data 8"
        click B2 "../编程入门/CS61A/" "查看 UCB CS61A"
        click B3 "../数据科学导论/Data100/" "查看 UCB Data 100"
        click B4 "../概率论/Data140/" "查看 UCB Data 140"
        click B5 "../数据工程与集成/Data101/" "查看 UCB Data 101"
        click B6 "../统计决策与运筹/Data102/" "查看 UCB Data 102"
        click B7 "#33" "查看下方领域数据科学入口"
    ```

    * **核心课程直达**：[UCB Data 8](./数据科学导论/Data8.md) + [MIT 18.06](./数学基础/MIT1806.md) & [CS61A](./编程入门/CS61A.md) / [CS61B](./数据结构与算法/CS61B.md) → [UCB Data 100](./数据科学导论/Data100.md) & [UCB Data 140](./概率论/Data140.md) → [UCB Data 101](./数据工程与集成/Data101.md) / [CS186](./数据库系统/CS186.md) + [UCB Data 102](./统计决策与运筹/Data102.md) + [UCB CS189](./机器学习/CS189.md) → 结合下方 `3.3` 自选领域交叉课
    * **完整与同类方案对照**：[UC Berkeley (CDSS)](./培养方案与学科标准/UC-Berkeley.md) ｜ [NYU CDS](./培养方案与学科标准/NYU-Columbia-Harvard-Cornell.md) ｜ [复旦大学 2+X](./培养方案与学科标准/Fudan.md)

=== "ETH Zürich · 北大"

    **学科沿革与定位**  
    [ETH Zürich 与 EPFL](./培养方案与学科标准/ETH-EPFL.md) 延续了欧洲大陆精密理工教育的传统：两校至今不在本科开设独立的数据科学学位，而是要求学生先完成三年纯数学、计算机或电子工程本科（ETH 硕士入学划定了 76 ECTS 硬先修：30 数学 + 30 计算机 + 16 进阶），硕士阶段再由计算机系（D-INFK）、数学系（D-MATH）与电子工程系（D-ITET）三系共治。在国内，2014 年鄂维南院士在 [北京大学](./培养方案与学科标准/PKU.md) 元培学院发起全国首个本科数据科学方向（2016 年首批获教育部批准），逐步形成元培交叉、数院（侧重分析、统计与数值优化）与信科（侧重底层系统、数据库与分布式计算）并立的培养格局。

    **培养逻辑与取舍**  
    这条路线奉行**自底向上的基础先修范式**，认为过早停留在高层 API 调用会制约长期上限。前半程集中投入连续数学、二阶矩阵与数值稳定性、算法复杂度和数据库/软件构造；高年级再切入大规模数据系统、最优化理论与机器学习内核。按这条路线走下来，后续切入 AI 系统、前沿算法或科学计算几乎没有知识断层；但代价是早期正反馈慢，如果不在基础先修阶段穿插小规模数据实战，自学者容易在中途感到枯燥。

    ```mermaid
    %%{init: {'flowchart': {'curve': 'basis', 'nodeSpacing': 26, 'rankSpacing': 40, 'padding': 10}}}%%
    flowchart LR
        E1("微积分与线代<br/>18.01/02 · 18.06"):::base
        E2("二阶矩阵与数值<br/>18.065 · 数值分析"):::base
        E3("算法与软件构造<br/>CS61B · CS170"):::base
        E4("最优化与统计<br/>PKU 优化 · 18.650"):::core
        E5("数据库与分布式<br/>15-445 · 6.5840"):::depth
        E6("高阶 ML 与系统<br/>CS229 · 10-414"):::domain

        E1 --> E2 --> E4
        E1 --> E3 --> E5
        E4 --> E6
        E5 --> E6

        classDef base fill:#1e293b,stroke:#64748b,color:#f8fafc,stroke-width:1.2px
        classDef core fill:#0f766e,stroke:#2dd4bf,color:#f0fdfa,stroke-width:1.5px
        classDef depth fill:#312e81,stroke:#818cf8,color:#eef2ff,stroke-width:1.2px
        classDef domain fill:#78350f,stroke:#fbbf24,color:#fefce8,stroke-width:1.2px

        click E1 "../数学基础/MIT1806/" "查看代表课：MIT 18.06"
        click E2 "../数学进阶/MIT18065/" "查看 MIT 18.065"
        click E3 "../数据结构与算法/CS170-BigDataAlgo/" "查看算法与海量数据算法"
        click E4 "../最优化与运筹/PKU-Optimization/" "查看北大最优化方法"
        click E5 "../数据库系统/CMU15445/" "查看 CMU 15-445"
        click E6 "../机器学习系统/CMU10414/" "查看 CMU 10-414"
    ```

    * **核心课程直达**：[MIT 18.01 / 18.02](./数学基础/MIT-Calculus.md) & [MIT 18.06](./数学基础/MIT1806.md) → [MIT 18.065](./数学进阶/MIT18065.md) & [数值线性代数](./数学进阶/Numerical-Analysis.md) + [随机过程与信息论](./概率论/Stochastic-Information.md) → [PKU 最优化方法](./最优化与运筹/PKU-Optimization.md) & [MIT 18.650](./数理统计/MIT18650.md) ｜ 系统线：[CS61B](./数据结构与算法/CS61B.md) → [CS170 / 海量数据算法](./数据结构与算法/CS170-BigDataAlgo.md) → [MIT 6.031](./软件工程/MIT6031.md) → [CS186](./数据库系统/CS186.md) / [CMU 15-445](./数据库系统/CMU15445.md) → [MIT 6.5840](./并行与分布式数据系统/MIT65840.md) → [Stanford CS229](./机器学习/CS229.md) & [CMU 10-414](./机器学习系统/CMU10414.md)
    * **完整与同类方案对照**：[ETH Zürich & EPFL](./培养方案与学科标准/ETH-EPFL.md) ｜ [北京大学](./培养方案与学科标准/PKU.md) ｜ [Waterloo](./培养方案与学科标准/UMich-UW-Waterloo.md) ｜ [浙大·上交·南大](./培养方案与学科标准/ZJU-SJTU-NJU.md)

=== "CMU · 人大"

    **学科沿革与定位**  
    2006 年，[卡内基梅隆大学（CMU）](./培养方案与学科标准/CMU.md) 在计算机科学学院内创立了全球首个独立的机器学习系（MLD），随后与 Dietrich 学院统计与数据科学系联合开设 **B.S. in StatML（统计学与机器学习）**，成为北美将现代统计递进链与计算机机器学习结合得较为严密的代表项目之一。在国内，[中国人民大学](./培养方案与学科标准/RUC.md) 依托统计学评估领先的统计学院，联合牵头教育部“101 计划”数据库课程的信息学院与高瓴人工智能学院，建起了一套零硬件电路包袱、以统计推断和数据管理为核心的本科体系。

    **培养逻辑与取舍**  
    这条路径明确抵制把统计学压缩成一门 3 学分通识概统课的做法，而是将其细化为环环相扣的进阶链：从概率论、数理统计出发，用统计计算（手写 Bootstrap / EM / MCMC）打通公式与代码，再经过 [CMU 36-402](./回归与统计建模/CMU36401-402.md) 的现代回归诊断与非参数建模，延伸至时间序列、贝叶斯推断、因果识别与统计机器学习。面对脏数据、小样本或违背经典分布假设的现实问题时，这套训练能提供扎实的分析依据；相对薄弱的环节在于大规模数据工程管道、数据库存储内核与分布式系统，需要按实际需求另外补齐。

    ```mermaid
    %%{init: {'flowchart': {'curve': 'basis', 'nodeSpacing': 26, 'rankSpacing': 40, 'padding': 10}}}%%
    flowchart LR
        C1("概率与数理统计<br/>Stat 110 · 18.650"):::core
        C2("统计计算与可视化<br/>手写 MCMC · CSE 442"):::core
        C3("现代回归与非参<br/>CMU 36-402"):::depth
        C4("贝叶斯与时序<br/>Rethinking · FPP3"):::depth
        C5("因果推断<br/>丁鹏教材 · 因果专题"):::depth
        C6("统计机器学习<br/>ISLP · CS189"):::domain

        C1 --> C2 --> C3
        C3 --> C4
        C3 --> C5
        C3 --> C6

        classDef base fill:#1e293b,stroke:#64748b,color:#f8fafc,stroke-width:1.2px
        classDef core fill:#0f766e,stroke:#2dd4bf,color:#f0fdfa,stroke-width:1.5px
        classDef depth fill:#312e81,stroke:#818cf8,color:#eef2ff,stroke-width:1.2px
        classDef domain fill:#78350f,stroke:#fbbf24,color:#fefce8,stroke-width:1.2px

        click C1 "../概率论/Stat110/" "查看 Harvard Stat 110"
        click C2 "../统计计算与模拟/" "查看统计计算"
        click C3 "../回归与统计建模/CMU36401-402/" "查看 CMU 36-402"
        click C4 "../贝叶斯统计/Statistical-Rethinking/" "查看 Statistical Rethinking"
        click C5 "../因果推断与实验设计/Causal-Inference/" "查看因果推断"
        click C6 "../机器学习/ISLP/" "查看 ISLP 统计学习"
    ```

    * **核心课程直达**：[Harvard Stat 110](./概率论/Stat110.md) → [MIT 18.650](./数理统计/MIT18650.md) / [UCB Stat 135](./数理统计/Stat135.md) + [统计计算](./统计计算与模拟/index.md) & [UW CSE 442 可视化](./数据可视化/UWCSE442.md) → [Stanford STATS 191](./回归与统计建模/STATS191.md) & [CMU 36-402](./回归与统计建模/CMU36401-402.md) → [时间序列（UCB Stat 153 / FPP3）](./回归与统计建模/Time-Series.md) / [Statistical Rethinking](./贝叶斯统计/Statistical-Rethinking.md) / [Aalto BDA3](./贝叶斯统计/Aalto-BDA3.md) + [因果推断专题（丁鹏教材等）](./因果推断与实验设计/Causal-Inference.md) + [ISLP](./机器学习/ISLP.md) / [UCB CS189](./机器学习/CS189.md)
    * **完整与同类方案对照**：[CMU StatML](./培养方案与学科标准/CMU.md) ｜ [中国人民大学](./培养方案与学科标准/RUC.md) ｜ [Harvard](./培养方案与学科标准/NYU-Columbia-Harvard-Cornell.md) ｜ [Oxford · UCL](./培养方案与学科标准/UK-Top-Universities.md)

=== "Stanford · MIT"

    **学科沿革与定位**  
    2022 年秋季，[斯坦福大学](./培养方案与学科标准/Stanford.md) 将其创立于 1970 年代、由 Bradley Efron、Gene Golub 与 Donald Knuth 等学者奠基的跨学科专业 **MCS（数学与计算科学）** 升级为双轨学位——**B.S. in Data Science**（统计、数学、CS 与管理科学与工程 MS&E 四系共建）与 **B.A. in Data Science and Social Systems**。在东海岸，长期未设独立统计系的 [MIT](./培养方案与学科标准/MIT.md) 于 2015 年成立 **IDSS（数据、系统与社会研究院）**，并由 EECS 与经济学系联合开设 [**Course 6-14**（计算机、经济学与数据科学）](./培养方案与学科标准/MIT.md)。

    **培养逻辑与取舍**  
    两校从不同院系传统出发，指向了同一个问题：现实世界的数据大多产生于带有人类激励、博弈与资源约束的复杂系统，单纯提升预测准确率并不自动带来最优决策。因此，Stanford B.S. 将最优化与运筹规划（MS&E 111，站内自学对标 [MIT 15.053](./统计决策与运筹/MSE111-15053.md) / [EE364A](./最优化与运筹/EE364A.md)）和二阶矩阵理论设为独立必修模块；MIT [6-14](./培养方案与学科标准/MIT.md) 则将计量经济学、因果实验、博弈与网络机制设计直接纳入核心必修。走这条路线能够打通“预测 → 优化/因果 → 决策”的完整链条，但跨学科广度较大，需要同步投入矩阵、概率、最优化与经济学/社科建模训练。

    ```mermaid
    %%{init: {'flowchart': {'curve': 'basis', 'nodeSpacing': 26, 'rankSpacing': 40, 'padding': 10}}}%%
    flowchart LR
        S1("矩阵与概率<br/>18.065 · CS109"):::base
        S2("运筹与凸优化<br/>MS&E 111 · EE364A"):::core
        S3("应用回归与统计<br/>STATS 191 · 18.650"):::core
        S4("机器学习与网络<br/>CS229 · CS224W"):::depth
        S5("因果与在线实验<br/>14.310x · A/B Testing"):::depth
        S6("序列决策与量化<br/>Bandits · 18.S096"):::domain

        S1 --> S2 --> S4 --> S6
        S1 --> S3 --> S5 --> S6

        classDef base fill:#1e293b,stroke:#64748b,color:#f8fafc,stroke-width:1.2px
        classDef core fill:#0f766e,stroke:#2dd4bf,color:#f0fdfa,stroke-width:1.5px
        classDef depth fill:#312e81,stroke:#818cf8,color:#eef2ff,stroke-width:1.2px
        classDef domain fill:#78350f,stroke:#fbbf24,color:#fefce8,stroke-width:1.2px

        click S1 "../概率论/CS109/" "查看 Stanford CS109"
        click S2 "../最优化与运筹/EE364A/" "查看 Stanford EE364A"
        click S3 "../回归与统计建模/STATS191/" "查看 Stanford STATS 191"
        click S4 "../机器学习/CS229/" "查看 Stanford CS229"
        click S5 "../因果推断与实验设计/AB-Testing/" "查看在线对照实验与 A/B Testing"
        click S6 "../强化学习与序列决策/Bandits/" "查看多臂老虎机与在线决策"
    ```

    * **核心课程直达**：[MIT 18.06](./数学基础/MIT1806.md) & [MIT 18.065](./数学进阶/MIT18065.md) + [Stanford CS109](./概率论/CS109.md) → [MIT 15.053（对标 MS&E 111）](./统计决策与运筹/MSE111-15053.md) & [Stanford EE364A](./最优化与运筹/EE364A.md) + [MIT 18.650](./数理统计/MIT18650.md) & [Stanford STATS 191](./回归与统计建模/STATS191.md) → [Stanford CS229](./机器学习/CS229.md) / [CS224W 图机器学习](./图数据科学与网络分析/CS224W.md) + [MIT 14.310x 计算社科](./领域数据科学/MIT14310x.md) & [A/B Testing](./因果推断与实验设计/AB-Testing.md) → [多臂老虎机与在线决策](./强化学习与序列决策/Bandits.md) / [MIT 18.S096 量化金融](./领域数据科学/MIT18S096.md)
    * **完整与同类方案对照**：[Stanford (B.S. & B.A.)](./培养方案与学科标准/Stanford.md) ｜ [MIT (Course 6-14 & IDSS)](./培养方案与学科标准/MIT.md) ｜ [NUS](./培养方案与学科标准/Asia-NUS-HKUST-HKU.md) ｜ [清华大学](./培养方案与学科标准/Tsinghua-USTC.md)

---

### 3.3 高阶专题与领域交叉入口（按需反向查先修） {#33}

无论你参考了哪一所院校的进阶路径，在打完最小共识基础后，以下专题与领域方向彼此平行、没有强制先后顺序。建议按兴趣或研究课题直接翻开对应页面，核对顶部的 `先修要求` 按需补课（查词典方法见 [如何使用这本书](./如何使用这本书.md)）：

| 专题方向 | 站内代表课程（点击直达） | 主要前置依赖 |
| :--- | :--- | :--- |
| **数据采集、测量与抽样** | [抽屉导览](./数据采集与测量/index.md) ｜ [数据生成与代表性](./数据采集与测量/Data-Generation-Scope.md) · [Penn State STAT 506](./数据采集与测量/STAT506-Sampling.md) · [问卷设计与测量理论](./数据采集与测量/Survey-Measurement.md) | 零前置入门；抽样与测量建模需概率统计基础 |
| **数据伦理、隐私与治理** | [抽屉导览](./数据伦理与隐私/index.md) ｜ [UCB Data 104](./数据伦理与隐私/Data104.md) · [NYU DS-UA 202](./数据伦理与隐私/NYU-RDS.md) · [Harvard CS 208](./数据伦理与隐私/Harvard-CS208.md) · [爱丁堡 MANTRA](./数据伦理与隐私/MANTRA-Governance.md) | 数据科学导论（`CS 208` 另需概率论与基础算法） |
| **计算机系统基础** | [抽屉导览](./计算机系统基础/index.md) ｜ [CSAPP / CS61C 数据科学精选](./计算机系统基础/CSAPP-Systems.md) | 编程入门、数据结构与 Shell 基础（面向系统分叉按需补齐） |
| **数据工程、质量与集成** | [抽屉导览](./数据工程与集成/index.md) ｜ [UCB Data 101](./数据工程与集成/Data101.md) · [数据质量与集成 (IE 670 / DCAI)](./数据工程与集成/Data-Quality-Integration.md) · [DE Zoomcamp](./数据工程与集成/DE-Zoomcamp.md) | Data 100、SQL 与基础数据结构 |
| **统计计算与模拟** | [抽屉导览](./统计计算与模拟/index.md) ｜ [UCB STAT 243A/B](./统计计算与模拟/UCB-STAT243.md) · [北大李东风《统计计算》](./统计计算与模拟/PKU-StatComp.md) · [CMU 36-350/750](./统计计算与模拟/CMU-StatComp.md) | 概率论、数理统计与基础编程 |
| **探索性数据分析与可视化** | [抽屉导览](./数据可视化/index.md) ｜ [统计图形与图形语法](./数据可视化/Statistical-Graphics.md) · [UW CSE 442](./数据可视化/UWCSE442.md) · [MIT 6.C85 / 6.859](./数据可视化/MIT6859.md) | 编程基础、探索性数据分析经验（联动 [VDS](./数据科学导论/VDS-PCS.md)） |
| **回归建模与时间序列** | [抽屉导览](./回归与统计建模/index.md) ｜ [Stanford STATS 191](./回归与统计建模/STATS191.md) · [CMU 36-402](./回归与统计建模/CMU36401-402.md) · [UCB Stat 153 / FPP3](./回归与统计建模/Time-Series.md) | 线性代数、概率论、数理统计 |
| **贝叶斯统计** | [抽屉导览](./贝叶斯统计/index.md) ｜ [Statistical Rethinking (2026/2024)](./贝叶斯统计/Statistical-Rethinking.md) · [Aalto BDA3](./贝叶斯统计/Aalto-BDA3.md) | 概率论、数理统计、统计计算（MCMC） |
| **因果推断与实验设计** | [抽屉导览](./因果推断与实验设计/index.md) ｜ [因果推断专题（丁鹏教材等）](./因果推断与实验设计/Causal-Inference.md) · [A/B Testing](./因果推断与实验设计/AB-Testing.md) · [STAT 503 经典实验设计](./因果推断与实验设计/STAT503-DOE.md) | 概率论、数理统计、线性回归基础 |
| **统计决策与运筹优化** | [抽屉导览](./统计决策与运筹/index.md) ｜ [UCB Data 102](./统计决策与运筹/Data102.md) · [MIT 15.053](./统计决策与运筹/MSE111-15053.md) | 概率论、线代与 Data 100 |
| **深度学习与生成模型** | [抽屉导览](./深度学习/index.md) ｜ [D2L 动手学深度学习](./深度学习/D2L.md) · [UCB CS182](./深度学习/CS182.md) · [Stanford CS236](./深度学习/CS236.md) · [MIT 6.S184](./深度学习/MIT6S184.md) | 线性代数、多元微积分、概率论、机器学习基础 |
| **自然语言处理与大模型** | [抽屉导览](./自然语言处理与大模型/index.md) ｜ [Stanford CS224N](./自然语言处理与大模型/CS224N.md) · [Stanford CS336](./自然语言处理与大模型/CS336.md) · [LLM 评测与 Data-Centric AI](./自然语言处理与大模型/LLM-Data-Engineering.md) | 深度学习、扎实的 Python / PyTorch 工程基础 |
| **计算机视觉** | [抽屉导览](./计算机视觉与生成模型/index.md) ｜ [UW CSE 455 (经典几何)](./计算机视觉与生成模型/UW-CSE455.md) · [Stanford CS231N](./计算机视觉与生成模型/CS231N.md) · [UMich EECS 498（历史参考）](./计算机视觉与生成模型/EECS498.md) | 深度学习与线代（`UW CSE 455` 另需基础 C 语言） |
| **图数据科学与网络分析** | [抽屉导览](./图数据科学与网络分析/index.md) ｜ [Stanford CS224W](./图数据科学与网络分析/CS224W.md) · [Network Science](./图数据科学与网络分析/Network-Science.md) · [Cornell INFO 2040](./图数据科学与网络分析/INFO2040.md) | 数据结构与图算法、线性代数、机器学习 / 深度学习 |
| **数据挖掘、信息检索与推荐系统** | [抽屉导览](./数据挖掘与信息检索/index.md) ｜ [Stanford CS246](./数据挖掘与信息检索/CS246.md) · [Stanford CS276](./数据挖掘与信息检索/CS276.md) · [推荐系统专题](./数据挖掘与信息检索/RecSys.md) | 数据结构与算法、概率论、机器学习基础 |
| **强化学习与序列决策** | [抽屉导览](./强化学习与序列决策/index.md) ｜ [David Silver RL](./强化学习与序列决策/David-Silver-RL.md) · [UCB CS285](./强化学习与序列决策/CS285.md) · [Multi-Armed Bandits](./强化学习与序列决策/Bandits.md) | 概率与马尔可夫过程、最优化、深度学习 |
| **并行与分布式数据系统** | [抽屉导览](./并行与分布式数据系统/index.md) ｜ [MIT 6.5840](./并行与分布式数据系统/MIT65840.md) · [现代大规模数据栈](./并行与分布式数据系统/Modern-Data-Systems.md) | 数据结构与算法、数据库系统、计算机系统基础 |
| **机器学习系统 (MLSys)** | [抽屉导览](./机器学习系统/index.md) ｜ [CMU 10-414 / 714](./机器学习系统/CMU10414.md) · [Stanford CS329S](./机器学习系统/CS329S.md) · [Full Stack DL & MLOps](./机器学习系统/FSDL.md) | 深度学习、软件工程、计算机系统基础 |
| **领域数据科学（六大子方向）** | [领域总览](./领域数据科学/index.md) ｜ 社科政策（[14.310x](./领域数据科学/MIT14310x.md) · [Bit by Bit](./领域数据科学/BitByBit-CSS.md) · [14.32](./领域数据科学/MIT1432.md)） · 量化金融（[18.S096](./领域数据科学/MIT18S096.md) · [QuantEcon](./领域数据科学/QuantEcon.md) · [ML4T](./领域数据科学/GT-CS7646-ML4T.md)） · 生信医疗（[6.047](./领域数据科学/CompBio.md) · [PH525x](./领域数据科学/Harvard-PH525x.md) · [ML4H](./领域数据科学/MIT-ML4H.md)） · 科学智能（[18.S191](./领域数据科学/MIT18S191.md) · [UW](./领域数据科学/UW-DataDrivenSci.md) · [Neuromatch](./领域数据科学/Neuromatch-CompNeuro.md)） · 商业运筹（[15.071](./领域数据科学/MIT15071-AnalyticsEdge.md) · [供应链运筹](./领域数据科学/SupplyChain-OperationsAnalytics.md)） · 地理城市（[GDS](./领域数据科学/GDS-Python.md) · [城市计算](./领域数据科学/Urban-Geocomputation.md)） | 完成最小共识基础后按兴趣选 1～2 个子方向切入，并同步补充对应领域导论 |

---

## 四、 怎么把这份规划用起来：三条实操建议

### 1. 跨校组合，而不是照搬某一所学校的课表
在校本科生通常受限于所在院系的学分框架，而自学者恰恰有“跨校组合”的自由：可以先用 [UCB Data 8](./数据科学导论/Data8.md) 和 [Data 100](./数据科学导论/Data100.md) 尽早走通真实数据流程，随后借用 ETH/北大路线的 [MIT 18.065](./数学进阶/MIT18065.md) 和 [CS186](./数据库系统/CS186.md) 补强数学与系统基础，再用 CMU/Stanford 路线的 [统计计算](./统计计算与模拟/index.md)、[EE364A](./最优化与运筹/EE364A.md) 或 [因果推断](./因果推断与实验设计/Causal-Inference.md) 深化建模与决策能力。

如果是在校生，建议把校外公开课与校内课表对齐：学校下学期开《数理统计》《数据库》或《最优化》，就提前拿本指南对应的开源讲义和 Lab 同步跟读，避免课内考试与课外自学互相消耗。对传统工科课表中的纯硬件电路、过时的初代大数据运维配置和偏门积分技巧，可按自身目标做减法。

### 2. AI 时代的学习分界：什么阶段自己手写，什么阶段配合 AI
呼应第二部分提到的审验与证伪能力，日常学习可以划清两块操作边界（配套说明见 [AI 辅助数据科学工作流](./必学工具/AI辅助工作流.md)）：

* **基础推导与核心 Lab 阶段**：尽量关掉自动补全。矩阵求导、Bootstrap / EM / MCMC 模拟、复杂 SQL 窗口查询与基础训练循环，自己从零推导并调试过一遍才能建立手感；卡壳超过半小时，可以要求 AI 用反问提示思路，而不是直接吐出整段答案。
* **开放课题与综合分析阶段**：大方用 AI 加速数据清洗脚手架与画图代码编写，但核心判断要自己把关——逐项检查 AI 代码中高频隐蔽错误（切分训练/测试集前做全局预处理导致的数据泄漏、在时间序列上误用随机交叉验证、忽略非随机缺失与选择偏差、以及把相关性写成因果结论）。

### 3. 用一份真实脏数据的端到端项目串起所学
学完若干基础模块后，不要停留在 `Titanic`、`Iris` 或清洗完毕的竞赛表上。完整的三层递进式开放项目框架（`Data Science in a Box → MIT Data Storytelling Studio → UCSD DSC 180A/B`）与 8 项 PCS 交付自检清单已独立整理在 **[综合实践与数据沟通指南](./综合实践与数据沟通指南.md)** 中；起步阶段可按四步落出第一个可复现作品：

1. 通过公开 API、科研数据仓或合法采集拿到带缺失值与口径冲突的原始数据；
2. 编写结构清晰、带环境锁定（[uv](./必学工具/Python环境管理.md) / [Docker](./必学工具/Docker.md)）与基本校验断言的数据清洗管道（参考 [可复现数据科学软件工程](./软件工程/Data-SWE-Reproducibility.md)）；
3. 结合探索性可视化、统计推断、因果识别或机器学习方法回答最初的问题，并用 [Veridical Data Science (PCS)](./数据科学导论/VDS-PCS.md) 的思路检验清洗规则微调后结论是否稳健；
4. 整理成任何人拉取仓库后都能一键重跑的 GitHub 项目，配上一篇如实交代数据局限与结论不确定性的分析报告。
