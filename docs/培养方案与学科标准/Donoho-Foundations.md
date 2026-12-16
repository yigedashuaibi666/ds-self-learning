# Donoho“广义数据科学”与学科边界核心文献

> **David Donoho (Stanford)**：*50 Years of Data Science*（*JCGS*, 2017，[DOI 开放全文](https://doi.org/10.1080/10618600.2017.1384734)）｜ *Data Science at the Singularity*（*HDSR*, 2024，[本站存档原版 PDF](./pdfs/Donoho_2024_Data_Science_at_the_Singularity_arXiv_2310.00865.pdf) ｜ [HDSR DOI](https://doi.org/10.1162/99608f92.b91339ef) ｜ [arXiv:2310.00865](https://arxiv.org/abs/2310.00865)）  
> **先驱四部曲 (1962–2001)**：Tukey (1962, [DOI](https://doi.org/10.1214/aoms/1177704711)) · Chambers (1993) & 吴建福 C. F. Jeff Wu (1997) · Cleveland (2001, [DOI](https://doi.org/10.1111/j.1751-5823.2001.tb00477.x)) · Breiman (2001, [DOI](https://doi.org/10.1214/ss/1009213726))  
> **当代认识论代表文献 (2018–2024)**：郁彬 Bin Yu & Kumbier (2020 *PNAS*, [本站存档原版 PDF](./pdfs/BinYu_Kumbier_2020_Veridical_Data_Science_PCS_arXiv_1901.08152.pdf) ｜ [PNAS DOI](https://doi.org/10.1073/pnas.1901326117) ｜ [开源全书 vdsbook.com](https://vdsbook.com/)) · 孟晓犁 Xiao-Li Meng (2018 [DOI](https://doi.org/10.1214/18-AOAS1161SF) / 2019 *HDSR* [DOI](https://doi.org/10.1162/99608f92.ba20f892)) · Michael I. Jordan (2019 *HDSR* [DOI](https://doi.org/10.1162/99608f92.f06c6e61))

---

## 一、 学科思想演进脉络（1962–2024）

早在 2012 年商业媒体把“数据科学家”推向公众视野之前半个世纪，统计学与计算科学的交界处就已经围绕三个根本问题展开了持续讨论：数据科学究竟是不是一门独立于传统数理统计与计算机科学的经验科学？面向真实数据时，统计推断与算法预测两种传统如何分工与融合？什么机制才能确保大规模数据分析既能持续加速，又保持科学上的可靠与可验证？

从 John Tukey 1962 年的《数据分析的未来》出发，经由 John Chambers、吴建福、William Cleveland 与 Leo Breiman 的四次关键推进，再到 David Donoho 2017 年与 2024 年的两篇长篇综述以及郁彬、孟晓犁、Michael I. Jordan 的当代补充，这条思想脉络构成了今天理解数据科学学科边界与课程设计的理论底座：

```mermaid
%%{init: {'flowchart': {'curve': 'basis', 'nodeSpacing': 28, 'rankSpacing': 42, 'padding': 12}}}%%
flowchart LR
    T1("Tukey 1962<br/>数据分析即经验科学"):::base
    T2("Chambers 1993 · 吴建福 1997<br/>大统计学与 Data Science 正名"):::base
    T3("Cleveland · Breiman 2001<br/>六大行动纲领与两种文化"):::core
    T4("Donoho 2017<br/>GDS 六大分支与 CTF"):::core
    T5("Donoho 2024<br/>无摩擦可复现性 FR"):::depth
    T6("郁彬 PCS · 孟晓犁 · Jordan<br/>稳定性、生态与决策工程"):::domain

    T1 --> T2 --> T3 --> T4
    T4 --> T5
    T4 --> T6

    classDef base fill:#1e293b,stroke:#64748b,color:#f8fafc,stroke-width:1.2px
    classDef core fill:#0f766e,stroke:#2dd4bf,color:#f0fdfa,stroke-width:1.5px
    classDef depth fill:#312e81,stroke:#818cf8,color:#eef2ff,stroke-width:1.2px
    classDef domain fill:#78350f,stroke:#fbbf24,color:#fefce8,stroke-width:1.2px
```

---

## 二、 先驱四部曲（1962–2001）：学科独立的四次转向

David Donoho 在 *50 Years of Data Science* 中系统梳理了 1962 至 2001 年间奠定现代数据科学独立意识的四组关键文献。它们分别完成了“脱离纯数学附庸”“拓展学科边界与正式命名”“提出院系资源配置蓝图”和“揭示两种建模文化分歧”四项奠基工作。

### 2.1 John W. Tukey (1962)：从纯数学走向经验科学

1962 年，同时横跨统计学与计算机科学的学者（快速傅里叶变换 FFT 共同发明人、`Bit` 与 `Software` 词汇的早期命名者）**John W. Tukey** 在《数理统计年刊》（*Annals of Mathematical Statistics*）发表长达 67 页的论文 ***"The Future of Data Analysis"***。

当时的主流数理统计研究高度偏向测度论与泛函分析式的定理证明。Tukey 在文中坦言：“*长久以来我以为自己是一名统计学家，只对从特定假设推导总体推论感兴趣；但今天我必须承认，我真正的核心兴趣是**数据分析（Data Analysis）**。*”他提出，**数据分析本质上是一门经验科学（Empirical Science），而不是数学的一个分支**，应当以能否在复杂真实数据中发现结构并经受经验检验为衡量标准，而非以定理形式是否完备为唯一旨归。他还预见到电子计算机和图形显示将改变数据分析的形态，并在 1977 年系统建立了**探索性数据分析（Exploratory Data Analysis, EDA）**体系。

### 2.2 John Chambers (1993) 与吴建福 (1997)：“大统计学”与 Data Science 正名

进入 1990 年代，统计计算与数据规模的扩张迫使统计界正面回应学科边界问题：

* **John Chambers (1993)**：贝尔实验室 S 语言（现代 R 语言前身）主要设计者 Chambers 发表 *"Greater or Lesser Statistics: A Choice for Future Research"*，提出统计界面临路径抉择——是拥抱**“大统计学（Greater Statistics）”**，将与从数据中学习相关的全部数据准备、计算软件与可视化工作纳入版图；还是收缩为**“小统计学（Lesser Statistics）”**，仅停留在狭窄的数学参数推断之内。若选择后者，统计学将逐渐被边缘化。
* **吴建福 C. F. Jeff Wu (1997)**：1997 年 11 月，华人统计学家吴建福在密歇根大学 H. C. Carver 讲座教授就职演讲中，以 ***"Statistics = Data Science?"*** 为题提出系统的学科重构主张（该构想最早萌发于他 1985 年在中国科学院的演讲）。他归纳了完整的**“统计三部曲（Statistical Trilogy）”**——① **Data Collection**（实验设计、抽样调查与数据获取）、② **Data Modeling and Analysis**（数据建模与分析）、③ **Decision Making**（问题求解与决策落地）——并在演讲尾声倡议将“Statistics”更名为 **Data Science**，将“Statisticians”改称为 **Data Scientists**，以突破外界把统计学等同于报表统计的刻板印象。

### 2.3 William S. Cleveland (2001)：首个数据科学系所行动纲领

2001 年，普渡大学与贝尔实验室统计学家 **William S. Cleveland** 在《国际统计评论》（*International Statistical Review*）发表 ***"Data Science: An Action Plan for Expanding the Technical Areas of the Field of Statistics"***，首次将“Data Science”作为独立学科扩展计划落实到大学系所的师资与资源分配层面。他提出数据科学系应涵盖 **6 大技术领域**，并给出了具体的建议资源权重：

| 序号 | Cleveland (2001) 六大技术领域（英文原名） | 中文阐释 | 建议资源权重 |
| :---: | :--- | :--- | :---: |
| 1 | **Multidisciplinary Investigations** | 跨学科实质领域联合攻关（深入生物、天文、工程、社科一线） | **25%** |
| 2 | **Models and Methods for Data** | 面向数据的统计模型、估计与推断方法构建 | **20%** |
| 3 | **Theory** | 支撑数据方法与模型的数学及非数学概念理论研究 | **20%** |
| 4 | **Computing with Data** | 硬件架构、数据分析软件系统、数据库与计算算法实现 | **15%** |
| 5 | **Pedagogy** | 从本科、研究生到继续教育的数据科学课程与教学法设计 | **15%** |
| 6 | **Tool Evaluation** | 对实践中所用数据软件与分析工具的有效性进行持续评测与改进 | **5%** |

### 2.4 Leo Breiman (2001)：《统计建模：两种文化》

同年，UC Berkeley 统计学家（CART 决策树、Bagging 与随机森林 Random Forests 发明人）**Leo Breiman** 在 *Statistical Science* 发表 ***"Statistical Modeling: The Two Cultures"***，清晰揭示了传统统计界与机器学习界在认识论上的核心分歧（这一区分也直接影响了各大高校的培养取向，参见 [DS 学习规划](../DS学习规划.md)）：

* **第一文化：Data Modeling Culture（数据建模文化，约占当时学院派统计学家的 98%）**
    * **核心假设**：假定自然界将输入 $x$ 映射为输出 $y$ 的过程，由某个可显式写出的随机生成模型（如线性回归 $y = \beta_0 + \beta_1 x_1 + \cdots + \epsilon$、Logistic 回归或 Cox 比例风险模型）驱动。
    * **评价标准**：参数估计性质、拟合优度检验（Goodness-of-fit）、$p$ 值显著性与残差诊断。
    * **Breiman 的批评**：过度执着于假定“真实参数模型”，容易催生脱离现实数据的纯数学推演，并忽视**罗生门效应（Rashomon Effect）**——在同一份高维数据上，往往存在多个形式不同、拟合优度相近的模型，却给出互相矛盾的变量解释。
* **第二文化：Algorithmic Modeling Culture（算法建模文化，当时在统计界仅占约 2%，而在机器学习界与工业界迅速壮大）**
    * **核心假设**：承认现实数据生成机制高度复杂且未知，重点在于寻找一个计算函数 $f(x)$（如决策树、随机森林、支持向量机、神经网络）去逼近输入与输出的映射关系。
    * **评价标准**：**样本外预测准确率（Predictive Accuracy on Unseen Test Data）**。

---

## 三、 David Donoho (2017 & 2024)：广义数据科学与无摩擦可复现性

2015 年 9 月，普林斯顿大学举办 John Tukey 诞辰百年纪念研讨会（Tukey Centennial Workshop）。斯坦福大学统计学教授、麦克阿瑟奖与高斯奖得主 **David Donoho** 在会上提交了讲稿 ***"50 Years of Data Science"***，并于 2017 年正式发表在 *Journal of Computational and Graphical Statistics*（*JCGS*），同期附有孟晓犁、郁彬、Robert Tibshirani 等学者的评议。近十年后的 2024 年初，Donoho 又在 *Harvard Data Science Review*（*HDSR*）发表续篇 ***"Data Science at the Singularity"***，进一步解释深度学习与大语言模型时代的实证加速机制。

### 3.1 驳斥三大流行“迷因”与揭示 Common Task Framework (CTF)

在 2017 年的文章中，针对高校与媒体早期推广数据科学项目时常用的商业口号，Donoho 逐一驳斥了三个流行“迷因（Memes）”：

1. **Big Data Meme（大数据体量决定论）**：早在两百年前，美国人口普查面对的数据量就已超出当时的手工计算极限，催生了抽样理论与穿孔卡片机。数据规模超载是历史上反复出现的工程刺激，并非划分科学学科的认识论边界；而且当前生物医学、经济学与材料科学中大量关键数据问题都发生在中等规模高维数据上。
2. **Skills Meme（特定集群工具决定论）**：配置 Hadoop 或编写 MapReduce 属于特定技术周期的工程手艺，几年后便会被新一代计算引擎替代。正如化学不能被定义为“使用烧杯的技术”，一门学科也不能由临时软件栈来定义。
3. **Jobs Meme（就业市场包装论）**：产业界的用人需求是结果而非学科本质，深层原因是传统统计系与计算机系长期各自忽视了真实数据工作的完整链条。

那么，为什么 Breiman 笔下的“算法建模文化”能在语音识别、机器翻译、计算机视觉乃至现代 AI 中持续取得实证进展？Donoho 指出，关键推手是 Mark Liberman 在 DARPA 项目中总结的 **Common Task Framework（共同任务框架，简称 CTF）**，它由三个紧密咬合的要素组成：

1. **公开共享的训练数据集**：向所有研究者提供含输入特征与真实标签的标准训练集，并由第三方封存独立的测试集；
2. **开放参与的研究竞争群**：任何背景的团队都可以使用任意算法（不预设特定数学前提）构建预测规则并提交结果；
3. **客观自动化的评分裁判（Scoring Referee）**：在封存测试集上依据公认的量化损失函数自动打分并公开排行榜（Leaderboard）。

在 Donoho 看来，CTF 建立了可累积、可比较的客观评测机制，使不同流派不必停留在“谁的模型假设更优雅”的口头争论上，而是直接接受未见样本的检验。

### 3.2 Greater Data Science (GDS) 六大核心分支

吸收 Tukey、Chambers 与 Cleveland 的思想后，Donoho 在 2017 年正式发表版第 8 节定义了 **Greater Data Science（广义数据科学，GDS）的六大分支**。下表先给出总览与站内课程对应，随后通过选项卡完整展开各分支及其子领域定义：

| 编号 | 官方英文原名（JCGS 2017 正式版） | 中文译名 | 站内对应代表课程与工具（点击直达） |
| :---: | :--- | :--- | :--- |
| **`GDS1`** | Data Gathering, Preparation, and Exploration | 数据收集、准备与探索 | [UCB Data 8](../数据科学导论/Data8.md) · [UCB Data 100](../数据科学导论/Data100.md) |
| **`GDS2`** | Data Representation and Transformation | 数据表征与变换 | [UCB Data 101](../数据工程与集成/Data101.md) · [UCB CS186](../数据库系统/CS186.md) · [MIT 18.065](../数学进阶/MIT18065.md) |
| **`GDS3`** | Computing with Data | 面向数据的计算 | [UCB CS61A](../编程入门/CS61A.md) · [现代大规模数据栈](../并行与分布式数据系统/Modern-Data-Systems.md) · [可复现软件工程](../软件工程/Data-SWE-Reproducibility.md) |
| **`GDS4`** | Data Modeling | 数据建模 | [MIT 18.650](../数理统计/MIT18650.md) · [ISLP](../机器学习/ISLP.md) · [UCB CS189](../机器学习/CS189.md) · [Stanford CS229](../机器学习/CS229.md) |
| **`GDS5`** | Data Visualization and Presentation | 数据可视化与呈现 | [UW CSE 442](../数据可视化/UWCSE442.md) · [MIT 6.859](../数据可视化/MIT6859.md) · [Markdown/Quarto](../必学工具/文档与排版.md) |
| **`GDS6`** | Science about Data Science | 关于数据科学的科学 | [《求真数据科学》](../好书推荐.md) · [LLM 评测与 Data-Centric AI](../自然语言处理与大模型/LLM-Data-Engineering.md) |

*(注：Donoho 2017 正式版 Section 8.1 开头总表将 `GDS4` 列为 Data Modeling、`GDS5` 列为 Data Visualization and Presentation，但在正文分节详述中作者将 4 与 5 的编号互换；本站统一沿用原文开头总表顺序。)*

=== "GDS1–GDS3：采集探索、表征变换与面向数据的计算"

    **`GDS1`：Data Gathering, Preparation, and Exploration（数据收集、准备与探索）**

    *(注：在 2015 年初稿中亦作 Data Exploration and Preparation)*  
    涵盖正式建模之前获取原始数据、诊断异常、清洗转换与结构探索的全部活动。这一环节通常占据真实工作约 **80%** 的时间，却在传统数理统计课堂上极少被系统讲授：

    * **数据采集与获取（Gathering）**：从实验仪器、传感器、Web 抓取、API 接口与历史档案捕获原始数据；
    * **数据准备与清洗（Preparation / Data Wrangling）**：异常值检测、缺失值处理、跨表实体对齐与格式重塑——Donoho 特别肯定了 Hadley Wickham 提出的 **Tidy Data（整洁数据规范：每列一个变量、每行一个观测、每类观测单元一张表）** 将数据整理系统化的贡献；
    * **探索性数据分析（Exploration / EDA）**：延续 Tukey 传统，在不预设参数模型的前提下执行反复的健壮性检查（Sanity Checks）、分布审视与意外模式探索。

    **`GDS2`：Data Representation and Transformation（数据表征与变换）**

    现实数据形态繁杂（文本、音频、图像、基因序列、社交图谱、异步传感器流），而绝大多数分析算法只接受规整矩阵或标准代数结构。`GDS2` 统合了系统存储与数学变换两条脉络：

    * **现代数据库与存储结构表征（Modern Databases）**：关系型数据库（SQL）、NoSQL 文档/键值库、图数据库（Graph DB）及分布式文件系统中的数据组织与转换；
    * **数学与信号表征变换（Mathematical Representations）**：傅里叶变换（Fourier Transform）、**小波变换（Wavelets）**、短时谱图、核映射、流形降维与现代表示学习特征嵌入——通过数学基变换将原始信号转化为稀疏、可分的结构化表征。

    **`GDS3`：Computing with Data（面向数据的计算）**

    支撑数据操作、算力扩展与方法沉淀的计算语言、工程生态与工作流体系：

    * **核心数据分析编程语言**：深入掌握 **R** 与 **Python** 等定量计算环境及其科学计算包生态；
    * **集群与云计算（Cluster and Cloud Computing）**：借助分布式算力在海量数据集或大规模仿真实验上并行计算；
    * **软件包抽象与工作流编排（Package Development & Workflows）**：将成熟分析方法封装为经过测试、可复用的开源包（如 CRAN / PyPI 生态），并建立端到端自动化重算流水线。

=== "GDS4–GDS6：数据建模、可视化呈现与数据科学的元科学"

    **`GDS4`：Data Modeling（数据建模）**

    在 GDS 版图中，Donoho 明确将 Breiman 笔下的“两种文化”并列纳入同一分支，要求学习者同时掌握两类建模传统：

    * **生成式建模（Generative Modeling）**：源自统计学传统，构建刻画数据生成机制与随机噪声结构的概率模型，侧重参数解释、抽样不确定性量化与假设/因果推断；
    * **预测式建模（Predictive Modeling）**：源自机器学习传统，运用随机森林、梯度提升树、深度神经网络等算法模型，依托交叉验证与 CTF 范式优化样本外泛化能力。

    **`GDS5`：Data Visualization and Presentation（数据可视化与呈现）**

    从底层图形语法到面向人类认知的交互界面与动态可复现报告：

    * **统计图形理论与语法**：从 Tukey 的箱线图（Boxplot）、Cleveland 的视觉感知实验，到 Leland Wilkinson 与 Hadley Wickham 的 **Grammar of Graphics（图形语法，`ggplot2`）**；
    * **交互式数据探索与仪表盘**：利用 Shiny、D3.js、Tableau/Observable 等构建可钻取、可联动的交互式探索界面；
    * **动态文学化报告呈现**：使用 `knitr`、R Markdown、[Quarto](../必学工具/文档与排版.md) 与 [Jupyter](../必学工具/Jupyter与VSCode.md) 将分析叙事、图表与底层代码合并交付。

    **`GDS6`：Science about Data Science（关于数据科学的科学）**

    这是 Donoho 六大分支中最具原创性的部分。延续 Tukey 关于“建立数据分析经验科学”的设想，Donoho 指出：当全球每天运行数百万条分析流水线、发表数万篇基于数据的论文时，“研究者实际如何开展数据分析、哪些工作流容易引发假阳性、哪些新方法在跨领域真实数据上确实优于旧方法”本身就构成了一项宏大的经验研究课题：

    * **全域科学元分析与可复现性审计（Science-wide Meta-Analysis & Reproducibility）**：如 John Ioannidis 对医学文献假阳性问题的研究，系统审计各学科已发表数据分析的复现率、$p$ 值分布畸变与工作流脆弱点；
    * **跨研究与跨工作流实证评估（Cross-Study & Cross-Workflow Analysis）**：不再仅依赖少数理想高斯假设下的玩具定理来证明新方法优越，而是在大量真实基准数据集上对不同“预处理 + 建模”组合开展系统经验基准测试（Empirical Benchmarking）。

### 3.3 Donoho (2024)：《奇点时刻的数据科学》与无摩擦可复现性（FR）

2024 年初，Donoho 在 *Harvard Data Science Review* 发表 ***"Data Science at the Singularity"***，对过去十年深度学习与大语言模型的快速跃迁提出了数据科学史视角的解释。

与大众媒体将大模型进展神秘化不同，Donoho 提出了一个朴素而具解释力的核心论断：经验机器学习（Empirical Machine Learning, EML）之所以在短时间内频繁刷新性能边界，而许多传统计算科学与统计学分支推进较慢，关键在于 EML 社区率先大规模实现了 **Frictionless Reproducibility（无摩擦可复现性，简称 FR）**——把其他研究者复现并在此基础上改进前人成果的摩擦成本降到了极低水平。

FR 是 CTF 与开源科学原则高度成熟的产物，由三大支柱共同支撑：

1. **`Data Sharing`（标准化开放数据共享）**：社区围绕公开、标准化的数字数据集（从 ImageNet、COCO、Common Crawl 到 Hugging Face Datasets 上的公开语料）协同推进，消除了“拿不到作者私有数据”的壁垒；
2. **`Code Sharing / Re-execution`（开源代码、权重与零摩擦重执行生态）**：论文登上 arXiv 的同时，完整的 PyTorch/JAX 训练推理代码、开放模型权重（Open Weights）、容器环境乃至可一键运行的云端 Notebook 同步开放于 GitHub 与 Hugging Face，使全球研究者在极短时间内即可复跑和微调；
3. **`Competitive Challenges`（公开基准挑战与排行榜机制）**：从 Kaggle 到 GLUE、MMLU、HumanEval 与 LMSYS Chatbot Arena，公开基准把不同方案放在同一可比较的评测标尺下迭代演进。

Donoho 指出，这三大支柱一旦迁移到结构生物学（例如 CASP 评测竞赛 + PDB 蛋白质数据库共同促成 AlphaFold 的突破）、材料科学、气候模拟与定量社会科学，将在更多实证领域引发类似加速。同时，他也向 `GDS6` 提出了新的警示：必须警惕**基准过拟合（Benchmark Overfitting / Goodhart's Law）**、测试集数据污染（Data Contamination）以及闭源商业模型对开放复现公地的侵蚀。

---

## 四、 当代认识论的三维拓展：郁彬 · 孟晓犁 · Michael I. Jordan

在 Donoho 勾勒广义数据科学版图与复现加速机制的同时，来自 UC Berkeley 与 Harvard 的三位学者从**可信求真方法论、跨学科生态定位与社会经济决策工程**三个方向，进一步完善了当代数据科学的理论框架。切换下方选项卡可分别阅读三位学者的核心观点：

=== "郁彬 (Bin Yu)：求真数据科学与 PCS 框架"

    在 2020 年 *PNAS* 论文（见页首本地 PDF）及 2024 年 MIT Press 开源专著 *Veridical Data Science*（详见 [好书推荐](../好书推荐.md)）中，UC Berkeley 统计学与 EECS 教授郁彬直指当代数据分析面临的信任难题：在一个完整项目中，分析师在数据清洗、异常剔除、特征编码、算法选择与超参数设定上需要做出大量**人类主观判断（Human Judgment Calls）**；即使没有学术不端，一处看似合理的清洗规则变动也可能导致结论反转。

    为此，她提出了贯穿整个数据科学生命周期（DSLC）的 **`PCS` 三原则框架**：

    * **`P` — Predictability（可预测性）**：延续 Breiman 的现实检验原则——无论模型讲述的机理或因果故事多么自洽，都应首先在未见过的外部或未来测试数据上展现出可核验的预测能力（Reality Check）。
    * **`C` — Computability（可计算性）**：算法必须在时间、内存与算力开销上具备可扩展性，同时借助现代算力开展贴近真实数据生成机制的大规模仿真实验，以检验方法在不同条件下的表现。
    * **`S` — Stability（稳定性）**：这是 PCS 框架最具特色的核心——**将传统统计学仅关注“样本抽样随机波动”的不确定性，扩展到对“数据扰动 + 清洗与建模人为决策扰动”的全流程稳定性审计**。
        * 核心自问：如果换一种同样合理的缺失值处理方式、剔除 5% 边缘异常点，或把随机森林替换为正则化逻辑回归，关键科学结论与重要特征排序是否依然稳健？只有经受住全套合理扰动检验的结论，才构成可靠的“求真（Veridical）”证据。郁彬团队进一步提出用 **PCS 扰动区间（Perturbation Intervals）** 和透明记录文档来补充或替代脆弱的单一模型 $p$ 值汇报。

=== "孟晓犁 (Xiao-Li Meng)：人造生态系统与大数据悖论"

    2019 年夏季，哈佛大学统计学系前系主任、研究生院前院长孟晓犁在创办综合性期刊 ***Harvard Data Science Review* (HDSR)** 时发表创刊词 ***"Data Science: An Artificial Ecosystem"***，回应了数据科学的学科身份之争：

    * **既非封闭单学科，也非松散标签**：孟晓犁指出，数据科学不是关起门即可自给自足的单一传统学科（Single Discipline），也不是什么都能往里装的廉价行政保护伞（Umbrella Term），更不是某一学科对另一学科的兼并。
    * **为何称为“Artificial Ecosystem（人造生态系统）”**：
        1. **“Ecosystem（生态系统）”的一面**：数据科学由计算机科学、统计学、应用数学、各实质领域科学（理/工/医/商）以及哲学伦理、法学、人文学互锁共生而成。文中细致区分了 *Data Science*、*Science of Data*（关于数据本身的科学）、*Data for Science*（服务科学发现的数据实践）与 *Science for Data* 等不同维度。
        2. **“Artificial（人造）”的警示**：一方面对应人工智能（AI）及人类建造的软硬件基础设施；另一方面强调自然生态系统经过漫长演化形成了自我调节机制，而人类在十余年内迅速搭建的“人造数据生态”十分脆弱，容易出现生态失衡——例如信息茧房、合成数据污染反噬，以及孟晓犁在 2018 年 *Annals of Applied Statistics* 论文中严格证明的 **“Big Data Paradox（大数据悖论）”**：对于缺乏抽样质量控制的超大非概率样本，样本量越大，名义上的置信区间越窄，但由于系统性选择偏差并未随样本增大而消失，估计结果反而以极高“虚假信心”偏离真相。

=== "Michael I. Jordan：推断、系统与经济激励的三位一体"

    作为同时活跃于统计学、计算机科学与机器学习领域的学者，UC Berkeley 教授 Michael I. Jordan 在 *HDSR* 创刊号头条文章 ***"Artificial Intelligence—The Revolution Hasn't Happened Yet"*** 中，从工程史视角重新审视了当代数据科学与人工智能的发展阶段：

    * **以工程学科史为参照**：19 世纪末之前，人类已经掌握流体力学与基础化学原理，但为了安全建造大型桥梁和化工厂，才演化出独立的**土木工程**与**化学工程（Chemical Engineering）**——它们并非把实验室试管简单放大一万倍，而是发展出关于稳态、容错、成本与安全约束的新型工程理论。当前人类拥有了机器学习与分布式计算组件，但面向行星级社会决策系统的可靠工程学科仍在成型之中。
    * **面向真实决策系统的三位一体底座**：
        1. **Statistical Inference（统计推断）**：不止于单点预测，还必须在高并发医疗诊断、金融风控或自动驾驶场景中严格控制**群体假发现率（FDR）**、量化不确定性、识别分布外风险（Out-of-distribution）并处理因果反事实；
        2. **Computational Systems（计算系统）**：能够跨云端与边缘端追踪数据血缘（Provenance）、保障低延迟容错与隐私保护的系统架构；
        3. **Economics & Incentive Mechanisms（微观经济学、博弈论与激励机制设计）**：这是纯技术课表最容易遗漏的维度。一旦预测系统进入真实人类社会（如地图导航推荐、网约车派单、内容流量分配、稀缺医疗资源匹配），它面对的便不再是静止分布，而是包含稀缺资源与策略博弈的**双边匹配市场（Two-sided Matching Markets）**。若把所有司机都导向同一条“预测最快”的道路，预测本身就会制造拥堵。这一理念已直接融入 [UC Berkeley](./UC-Berkeley.md) 的 [Data 102](../统计决策与运筹/Data102.md)，并与 [Stanford](./Stanford.md) 和 [MIT Course 6-14](./MIT.md) 的决策路线高度呼应。

---

## 五、 对自学者的直接参考

这组奠基文献偏重科学方法论与学科史，对个人制定学习策略有三点直接帮助：

1. **对照 `GDS1–GDS6` 分配时间，避免把精力全部押在 `GDS4`（调模型）上**：许多在线教程和竞赛攻略将绝大多数篇幅放在分类回归算法上，而对真实项目中耗费精力最多的 `GDS1`（数据收集、Tidy Data 整洁化与 EDA）、`GDS2`（SQL 与多模态表征）、`GDS3`（自动化工作流与包封装）及 `GDS5`（感知可视化与动态报告）一笔带过。规划学习顺序时，不妨把 [UCB Data 100](../数据科学导论/Data100.md)、[Data 101](../数据工程与集成/Data101.md)、[UW CSE 442](../数据可视化/UWCSE442.md) 与 [可复现软件工程](../软件工程/Data-SWE-Reproducibility.md) 放在与 [ISLP](../机器学习/ISLP.md) / [CS189](../机器学习/CS189.md) 同等重要的位置。
2. **兼修“两种文化”，在项目收尾增加 `PCS` 稳定性自检**：不要陷入“只信统计推断”或“只看测试集预测分”的单一视角。在掌握预测建模的同时，通过 [MIT 18.650](../数理统计/MIT18650.md) 与 [统计计算](../统计计算与模拟/index.md) 建立抽样与不确定性意识，警惕孟晓犁指出的“大数据悖论”；每次完成个人项目时，按郁彬 `PCS` 思路测试几组合理扰动（更换缺失值处理策略、调整特征子集、对比简单基线模型与复杂模型），检查核心结论是否稳定。
3. **养成 `FR` 复现习惯，并适时补充因果与决策视角**：参考 Donoho (2024) 的无摩擦可复现三支柱，个人作品集项目尽量做到公开数据来源清晰、代码与依赖可一键重跑（配合 [Git](../必学工具/Git.md)、[uv](../必学工具/Python环境管理.md) / [Docker](../必学工具/Docker.md)）且包含透明的基线评测。当分析对象涉及真实用户行为、策略博弈或业务干预时，可进一步学习 [UCB Data 102](../统计决策与运筹/Data102.md)、[在线对照实验与 A/B Testing](../因果推断与实验设计/AB-Testing.md) 及 [多臂老虎机与在线决策](../强化学习与序列决策/Bandits.md)，呼应 Jordan 提出的决策系统视角。

---

## 六、 原始文献目录与公开检索入口

* **David Donoho 两篇核心综述**：
    * Donoho, D. (2017). *"50 Years of Data Science"*. *Journal of Computational and Graphical Statistics*, 26(4), 745–766. DOI: <https://doi.org/10.1080/10618600.2017.1384734>（含孟晓犁、Bin Yu、Robert Tibshirani 等学者同期评议）。
    * Donoho, D. (2024). *"Data Science at the Singularity"*. *Harvard Data Science Review*, 6(1). DOI: <https://doi.org/10.1162/99608f92.b91339ef> ；arXiv 预印本：<https://arxiv.org/abs/2310.00865>（原版 PDF 见页首）。
* **先驱四部曲原件**：
    * Tukey, J. W. (1962). *"The Future of Data Analysis"*. *The Annals of Mathematical Statistics*, 33(1), 1–67. Project Euclid 开放全文：<https://doi.org/10.1214/aoms/1177704711>
    * Chambers, J. M. (1993). *"Greater or Lesser Statistics: A Choice for Future Research"*. *Statistics and Computing*, 3, 182–184.
    * Wu, C. F. J. (1997). *"Statistics = Data Science?"*. H. C. Carver Professorship Inaugural Lecture, University of Michigan（可检索吴建福教授主页存档讲稿）。
    * Cleveland, W. S. (2001). *"Data Science: An Action Plan for Expanding the Technical Areas of the Field of Statistics"*. *International Statistical Review*, 69(1), 21–26. DOI: <https://doi.org/10.1111/j.1751-5823.2001.tb00477.x>
    * Breiman, L. (2001). *"Statistical Modeling: The Two Cultures"*. *Statistical Science*, 16(3), 199–231. Project Euclid 开放全文：<https://doi.org/10.1214/ss/1009213726>
* **当代认识论核心文献**：
    * Yu, B., & Kumbier, K. (2020). *"Veridical Data Science"*. *PNAS*, 117(8), 3920–3929. DOI: <https://doi.org/10.1073/pnas.1901326117> ；MIT Press 免费开源全书（Yu & Barter, 2024）：<https://vdsbook.com/>（论文预印本 PDF 见页首）。
    * Meng, X.-L. (2019). *"Data Science: An Artificial Ecosystem"*. *Harvard Data Science Review*, 1(1). DOI: <https://doi.org/10.1162/99608f92.ba20f892> ；大数据悖论论文 Meng (2018), *Annals of Applied Statistics*：<https://doi.org/10.1214/18-AOAS1161SF>
    * Jordan, M. I. (2019). *"Artificial Intelligence—The Revolution Hasn't Happened Yet"*. *Harvard Data Science Review*, 1(1). DOI: <https://doi.org/10.1162/99608f92.f06c6e61>
