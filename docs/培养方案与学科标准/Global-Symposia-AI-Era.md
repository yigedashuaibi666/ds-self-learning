# 全球数据科学教育研讨会与 AI 时代课程演进

> **核心会议与标准直达**  
> **美国伯克利年度工坊**：*National Workshop on Data Science Education*（[UC Berkeley CDSS 官网](https://cdss.berkeley.edu/) ｜ 配套方案：[UC Berkeley 培养方案](./UC-Berkeley.md)）  
> **欧美联盟与闭门峰会**：[Dagstuhl Seminar 25311 原版 PDF](./pdfs/Dagstuhl_25311_2026_Generative_AI_in_Programming_Education.pdf)（[DOI: 10.4230/DagRep.15.7.253](https://doi.org/10.4230/DagRep.15.7.253)） ｜ [ADSA 官网](https://alliance4datascience.ai/) ｜ [英国皇家统计学会 RSS](https://rss.org.uk/) ｜ [英国 AfDSP 认证标准](https://www.alliancefordatascienceprofessionals.co.uk/)  
> **中国高校研讨与制度格局**：鄂维南院士与 [北京大学方案](./PKU.md)（[北大数院官网](https://www.math.pku.edu.cn/)） ｜ 朱扬勇《数据学》与 [复旦大学方案](./Fudan.md) ｜ 教育部本科专业目录三类专业（`080910T` / `071203T` / `120108T`）

2023 年以来，全球数据科学高等教育同时经历两股力量的重塑：一方面，早期探索性的本科课程体系逐步定型，数据工程与因果决策开始进入主干课表；另一方面，生成式 AI 与大语言模型（LLM）迅速接管了大量常规数据清洗与基础绘图代码，倒逼各高校重新审视教学内容与考核方式。本页梳理 UC Berkeley 年度教育工坊、欧美跨机构峰会与中国高校及教指委的近年讨论，帮助读者看清前沿教学共识的走向。

---

## 一、 UC Berkeley 全美数据科学教育研讨会（National Workshop on Data Science Education）

自 2018 年起，加州大学伯克利分校计算、数据科学与社会学院（**UC Berkeley CDSS**）每年 6 月主办 **National Workshop on Data Science Education**，由 Jennifer Chayes（CDSS 创院院长）、Deborah Nolan、Ani Adhikari、David Wagner、Joseph Gonzalez、Eric Van Dusen、Michael I. Jordan、Bin Yu 等学者参与推动。该研讨会既是伯克利向全球上百所高校分享课程大纲与开源 JupyterHub 教学云基础设施的公开平台，也是观察北美本科数据科学教学改革动向的核心窗口。

切换下方选项卡可分别查看研讨会长期推广的四级核心课体系，以及 2023–2026 年围绕生成式 AI 展开的教学重构共识：

=== "四级核心课架构与开源教材"

    从历届研讨会的课程专场（Curriculum Panels）可以看出，[UC Berkeley](./UC-Berkeley.md) 如何逐步把数据科学本科教学从一门导论课拓展为结构衔接紧密的四级主干，并配齐概率支柱与全程伦理训练：

    | 课程代号与官方全称（点击看站内卡片） | 在培养体系中的定位 | 核心内容与教学法特点 |
    | :--- | :--- | :--- |
    | **[Data 8](../数据科学导论/Data8.md)**<br>*Foundations of Data Science* | 大一零门槛全校基石课<br>*(配套各院系 Connector Courses)* | 打破“先修一年微积分与传统编程语言再学统计”的惯例，第一周即交织三条线索：① **计算思维**（Python 表操作与可视化）；② **推断思维**（暂缓繁琐渐近推导，先用 **Bootstrap 自助重抽样**与 **Permutation 置换检验**建立置信区间、假设检验与中心极限定理直觉）；③ **真实问题语境**（水资源、警务公平、基因组与经济数据）。 |
    | **[Data 100](../数据科学导论/Data100.md)**<br>*Principles and Techniques of Data Science* | 大二/大三承上启下主干课<br>（配套 *Learning Data Science*） | 以完整的 **Data Science Lifecycle（数据科学生命周期）** 为主线：从问题定义与抽样代表性审视出发，串联 **Pandas + SQL + 正则表达式** 脏数据清洗、基于视觉感知的深度 EDA，到**经验风险最小化（ERM）**框架下的线性回归、逻辑回归、正则化与交叉验证，把数据工程准备与统计机器学习方法衔接起来。 |
    | **[Data 101](../数据工程与集成/Data101.md)**<br>*Data Engineering* | 高年级数据工程补位主干课<br>*(2022–2025 研讨会重点推广)* | 针对传统 DS 毕业生“只会处理装得进单机内存的单个 CSV”的短板，集中训练大规模杂乱数据的系统工程：关系与文档/半结构化混合存储、查询与转换性能优化、**数据质量校验契约（Data Quality & Schema Validation）**、ETL/ELT 管道编排与数据血缘版本管理。 |
    | **[Data 102](../统计决策与运筹/Data102.md)**<br>*Data, Inference, and Decisions* | 高年级因果推断与序贯决策课<br>*(由 Michael I. Jordan 等设计)* | 将原本多见于研究生阶段的现代决策理论引入本科，直面“预测准确不等于决策正确”：覆盖大规模多重检验与**假发现率控制（FDR）**、贝叶斯层次推断、**观测数据因果推断**（潜在结果框架、混杂控制、倾向得分、工具变量）、**多臂老虎机与强化学习在线决策（Bandits & RL）**、差分隐私及动态社会反馈回路中的公平性问题。 |
    | **[Data 140](../概率论/Data140.md) + `HCE`**<br>*Probability for DS* & *Human Contexts and Ethics* | 概率数学支柱 + 嵌入式伦理底座 | `Data 140` 结合编程模拟与数学推导重构面向数据科学的概率论；**`HCE`（人类语境与伦理）**既设独立的历史与社会学视角核心课，也通过跨学科团队将隐私、权力结构与偏见审计案例嵌入 `Data 8/100/102` 的日常编程作业。 |

    **五门核心课的免费开源教材与讲义官网**：

    * `Data 8` 开源教材 *Computational and Inferential Thinking*：[inferentialthinking.com](https://inferentialthinking.com/)
    * `Data 100` 开源教材 *Learning Data Science*（O'Reilly 2023 出版 & 在线免费）：[learningds.org](https://learningds.org/)
    * `Data 101`（*Data Engineering*）课程主页与讲义：[data101.org](https://data101.org/)
    * `Data 102`（*Data, Inference, and Decisions*）开源讲义读本：[data102.org](https://data102.org/)
    * `Data 140`（*Probability for Data Science*）在线教材：[data140.org](https://data140.org/)

=== "2023–2026 研讨焦点：Generative AI 下的教学重构"

    在 2023 至 2025/2026 年的 Berkeley 教育研讨会上（包括 CDSS 院长 Jennifer Chayes 与算法批判学者 Safiya Noble 的对话及多场 *AI in Education* 圆桌），与会院系负责人共同面对一个迫切问题：当 ChatGPT、Claude 与 GitHub Copilot 能在几秒内写出规范的 `Pandas` 清洗脚本、`SQL` 多表连接与 `scikit-learn` 流水线时，传统编程作业和教学重点该如何调整？研讨会逐步形成了 **5 项教学转向共识**：

    1. **训练重心上移：从“语法记忆（Syntax Memorization）”转向“问题形式化、假设审计与结果证伪（Verification & Auditing）”**  
       承认 AI 在生成常规样板代码上效率高于人类，但大模型同样容易流畅地写出包含隐蔽致命缺陷的代码——例如在 `train_test_split` 之前做全局标准化或目标编码引发的数据泄漏、违背抽样前提，或把相关性直接写成因果结论。教学重心由此转向：先独立界定问题与假设，审查数据生成机制，再拆解 AI 生成的代码并编写单元测试与健全性检查（Sanity Checks）来证伪输出。
    2. **引入教学受控型开源 AI 助教，防范认知外包（Cognitive Offloading）**  
       研讨会展示了在开源 JupyterHub 环境中部署**苏格拉底式 AI 辅导助手（Pedagogical Guardrailed AI Tutors）**的实践：学生报错时，助教不直接吐出完整答案，而是通过反问引导其阅读报错栈与数据分布、自行定位逻辑漏洞；同时在 `Data 8` 等建立心智模型的入门阶段保留“无 AI 独立手写与纸笔/口头推演训练区”。
    3. **将非结构化多模态数据与大模型评测纳入数据科学新主干**  
       分析对象从二维结构化表延伸至文本嵌入（Embeddings）、RAG 检索质量评估，以及运用抽样设计与不确定性量化方法严谨评测 LLM 的幻觉率与群体偏见——即用数据科学方法去治理与评测生成式 AI（参见本站 [LLM 评测、RAG 与 Data-Centric AI](../自然语言处理与大模型/LLM-Data-Engineering.md)）。
    4. **重构考核方式**  
       降低“带回家写一周的标准数据集课后 Notebook”在总评中的权重，提高开放野生数据集的过程审计、课堂现场探索性分析（Live EDA）、代码评审纠错题与团队口头答辩（Oral Defense）的比重。
    5. **坚持开源基础设施与批判性技术素养**  
       强调高校应依托 Python/R/Jupyter 开源生态与开放权重模型维护公共教学独立性，同时引导学生审视闭源商业模型的偏见来源、算力能耗与社会影响。

---

## 二、 欧美跨机构联盟与方法论峰会共识

在单个名校工坊之外，北美数据科学院长联盟（ADSA）、德国 Schloss Dagstuhl 计算教育闭门研讨会、英国跨学会职业认证联盟（AfDSP）与北美联合统计大会（JSM）也分别从院系治理、编程教学、行业资质与统计核心能力四个维度发布了近年共识。切换下方选项卡可逐一查阅：

=== "ADSA (北美院长联盟)"

    **ADSA（Academic Data Science Alliance）** 是北美最具影响力的高校数据科学学院院长与项目主任联盟。2023–2025 年间，该组织将其正式名称拓展升级为 **Alliance for Data Science and AI**（官网已迁至 [alliance4datascience.ai](https://alliance4datascience.ai/)），并在 2023 圣安东尼奥年会、2024 密歇根大学安娜堡年会及 2025–2026 年会上确立了两项核心原则：

    * **既推进 AI 融合，也坚持 *"Keeping Data Science Broad"*（保持数据科学的学科广度）**：与会院长警示，不应因为生成式 AI 受关注就把数据科学专业窄化为“大模型微调与提示词工程”。气候变化、公共卫生、生物多样性、人口普查与社会公平等议题依然高度依赖实验设计、空间统计、数据治理与可解释建模。
    * **摒弃形式化的“单节伦理课（Token Ethics Lecture）”**：主张将负责任的数据科学与 AI（Responsible DS & AI）作为师资评价、科研审查与每一门核心技术课的常态要求。

=== "Dagstuhl 25311 (编程教育)"

    在德国莱布尼茨信息学中心（Schloss Dagstuhl）举办的闭门研讨会 ***Dagstuhl Seminar 25311: Generative AI in Programming Education***（由 Michelle Craig、Paul Denny、Natalie Kiesler、James Prather 联合主持，报告刊于 *Dagstuhl Reports*, Vol. 15, Issue 7；[本地原版 PDF](./pdfs/Dagstuhl_25311_2026_Generative_AI_in_Programming_Education.pdf) ｜ [DOI](https://doi.org/10.4230/DagRep.15.7.253)）上，来自多国的计算教育研究者集中评估了 LLM 对计算机及数据科学入门编程教学的冲击。

    报告提出，应当将过去单一的“从空白文件手敲小函数”重构为四维递进的编程入门能力阶梯：

    1. **Problem Decomposition & Specification / Prompting**：问题分解与精确规约表达；
    2. **Code Comprehension & Tracing**：代码阅读理解与执行状态追踪调试；
    3. **Testing & Empirical Validation**：边界条件测试与统计合理性核验；
    4. **Human-AI Co-creation**：在明确责任边界下的人机协同系统构建。

=== "英国 RSS & AfDSP (认证标准)"

    与美国侧重高校自主试验不同，英国由**皇家统计学会（[RSS](https://rss.org.uk/)）**联合**英国计算机学会（BCS）**、**数学及其应用学会（IMA）**、**运筹学会（ORS）**、**艾伦·图灵研究所（Alan Turing Institute）**与**国家物理实验室（NPL）**（并获英国皇家学会与皇家工程院背书），组建了 **Alliance for Data Science Professionals（[AfDSP](https://www.alliancefordatascienceprofessionals.co.uk/)）**，推出跨学会高校学位认证（Degree Accreditation）与个人职业资格标准（DSP / AdvDSP）。其核心要求凝练为 **5 大强制实践域（Standards A–E）**：

    1. **`Standard A` — Data Privacy and Stewardship（数据隐私与受托托管责任）**：将安全、隐私合规、知情同意与风险管控列为首要前提；
    2. **`Standard B` — Definition, Acquisition, Engineering, Architecture, Storage, and Curation（数据定义、获取、工程架构、存储与策展）**：打通采集、数据管道架构与高质量治理；
    3. **`Standard C` — Problem Definition and Communication with Stakeholders（问题界定与利益相关者双向沟通）**：强化需求转化、预期管理与跨专业沟通；
    4. **`Standard D` — Problem Solving, Analysis, Statistical Modelling, and Visualisation（问题求解、分析、统计建模与可视化）**：综合运用统计不确定性建模、机器学习算法与运筹优化方法；
    5. **`Standard E` — Evaluation and Reflection（全面评估与持续伦理反思）**：审慎评估模型局限、分布漂移、社会后果与持续职业精进。

=== "JSM (北美联合统计大会)"

    在 2023–2026 年的 **JSM（Joint Statistical Meetings，北美联合统计大会）** 数据科学与 AI 课程现代化专题论坛中，统计教育界普遍形成一项核心判断：当代码编写与常规预测建模越来越容易由生成式 AI 自动化完成时，统计学的三项核心方法论反而愈发构成人类数据科学家难以被替代的专业门槛：

    * **Data Provenance & Design**：抽样方案评估与随机/准实验设计（对应 [A/B Testing](../因果推断与实验设计/AB-Testing.md)）；
    * **Uncertainty Quantification**：不确定性量化与小样本/高维情形下的误差控制（对应 [数理统计](../数理统计/MIT18650.md) 与 [贝叶斯统计](../贝叶斯统计/Aalto-BDA3.md)）；
    * **Causal Reasoning**：从观测数据中识别因果效应而非停留在表面相关（对应 [因果推断](../因果推断与实验设计/Causal-Inference.md)）。

---

## 三、 中国数据科学教育研讨与本土制度格局

中国是全球最早从国家本科专业目录层面大规模布局数据科学高等教育的国家之一。自 2016 年首批高校获批设立本科专业以来，全国相关专业布点已超过七百所。在从早期简单拼盘逐步转向内涵式建设的过程中，国内形成了以鄂维南院士的数学与机理重构体系、朱扬勇教授的《数据学》本体论，以及教育部三大教指委“三类专业分流格局”为代表的本土探索。

切换下方选项卡可查看这三条国内脉络的详细内容：

=== "鄂维南院士与北大课程重构"

    作为应用数学家、中国科学院院士及北京大学大数据科学研究中心、北京大数据研究院的核心推动者，**鄂维南院士**在《中国计算机学会通讯》（CCCF）、《大数据》期刊及全国数据科学教育论坛上发表了系列论述，直接塑造了 [北京大学](./PKU.md)（2016 年首批获批“数据科学与大数据技术”本科专业的高校之一，授理学学士）的培养方案。

    **核心学科定义与两项批评**：

    * 鄂维南将数据科学概括为两句话：**“用科学的方法研究数据，用数据的方法研究科学”**。
    * 他明确反对两种办学倾向：其一是把数据科学办成只教集群配置和库函数调用的技能培训，忽视数学与算法基础；其二是把传统数学系和计算机系的旧课直接拼盘——传统数学系偏重纯形式证明却缺乏高维优化与随机计算，传统计算机系侧重离散逻辑与系统架构却薄弱于连续数学与统计建模，必须围绕**高维函数逼近与克服维度灾难（Curse of Dimensionality）**重新设计课程。

    **五大知识支柱与 AI for Science 演进**：

    1. **连续数学与离散数学统一底座**：在低年级同步修读高标准的《数学分析》《高等代数 / 线性代数》与《离散数学 / 集合论与图论》，弥合连续数学与计算离散数学的割裂；
    2. **现代概率统计与随机过程主干**：涵盖《概率论》《数理统计》及比重突出的《应用随机过程》（马尔可夫链、随机动态系统与 MCMC 模拟，参考 [应用随机过程与信息论](../概率论/Stochastic-Information.md)）；
    3. **计算数学与最优化核心模块**：指出深度学习与现代机器学习在数学上本质对应“高维函数逼近 + 大规模非凸/随机最优化 + 数值稳定性控制”，将《数值分析 / 计算方法》（参考 [数值线性代数与科学计算](../数学进阶/Numerical-Analysis.md)）与《最优化理论与算法》（参考 [PKU 最优化方法](../最优化与运筹/PKU-Optimization.md)）设为必修核心；
    4. **计算机算法与分布式系统基础**：涵盖《程序设计基础》《数据结构与算法》《数据库原理与系统》与《并行与分布式计算》；
    5. **统合先导教材与 AI for Science 交叉方向**：鄂维南联合欧高炎、朱占星、董彬编写《数据科学导引》（高等教育出版社），串联预处理、回归/分类/集成/聚类、降维、概率图模型、文本与图网络、深度学习及分布式实践。2023–2026 年间，他进一步推动 **AI for Science（科学智能）** 人才培养，强调在大模型时代应强化“将复杂自然或产业问题提炼为数学与数据模型、融合第一性机理与数据驱动方法”的核心能力（可参考 [MIT 18.S191 科学计算](../领域数据科学/MIT18S191.md)）。

=== "朱扬勇《数据学》与数据要素治理"

    在国内数据科学理论探索中，[复旦大学](./Fudan.md) **朱扬勇教授**与熊赟教授早在 **2009 年**便出版专著**《数据学》（*Dataology and Data Science*）**，从本土视角提出了关于学科研究对象的“数据界”本体论：

    * **“数据界（Data Nature）”本体论**：在物理“自然界”与“人类社会”之外，赛博空间（Cyberspace）中不断积累的数据形成了客观存在的第三世界——**“数据界”**。正如物理学研究自然界规律、社会学研究人类社会规律，数据学/数据科学的核心使命在于研究数据界自身的形态演化、质量真伪与开发规律，而非仅充当其他学科的辅助工具。
    * **向国家“数据要素”战略课程的延伸**：随着中国组建国家数据局、推进数据要素市场化配置，国内高校在近年数据科学教育论坛中普遍提出，应在算法建模之外系统充实**数据确权、数据治理、数据质量评估、合规流通与数据资产管理**等全生命周期教学内容。

=== "教育部三类本科专业与教指委共识"

    对照中国教育部《普通高等学校本科专业目录》以及计算机类、统计学类、管理科学与工程类三大教学指导委员会的历次研讨，国内本科数据科学教育形成了分工明确的 **三类专业格局**：

    | 专业代码与官方名称 | 学科门类与主管教指委 | 授予学位 | 核心课程侧重与代表高校参考 |
    | :--- | :--- | :--- | :--- |
    | **`080910T`**<br>**数据科学与大数据技术** | **工学门类**（计算机类，`0809`）<br>计算机类专业教指委主导 | 工学学士<br>*(北大等少数高校授理学学士)* | 2016 年设立，布点规模最大。侧重计算机系统、数据结构与算法、分布式架构（Spark/Flink 等）、数据库内核与机器学习工程落地（参考 [浙大·上交·南大](./ZJU-SJTU-NJU.md) 与 [北大信科](./PKU.md)）。 |
    | **`071203T`**<br>**数据科学**<br>*(及 `071202` 应用统计学)* | **理学门类**（统计学类，`0712`）<br>统计学类专业教指委主导 | 理学学士 | 统计学门类新设理学专业。侧重数学分析、高等代数、概率论、高维统计推断、实验设计、因果分析与生物/金融统计建模（参考 [中国人民大学](./RUC.md) 与 [清华统计系](./Tsinghua-USTC.md)）。 |
    | **`120108T`**<br>**大数据管理与应用** | **管理学门类**（管理科学与工程类，`1201`）<br>管科工类专业教指委主导 | 管理学学士 | 2017 年设立，连接技术与商业/公共决策。侧重计量经济学、运筹优化、商务分析、数据要素治理与金融/供应链/政务决策。 |

    **三大教指委近年联合研讨的核心改革共识**：

    1. **破除“多系旧课拼盘”**：反对把数学、统计与计算机老课不加改造直接堆砌，鼓励建设如《数据科学导引》这类原生融合型核心教材与实验平台；
    2. **推行 OBE（成果导向）与真实数据实训**：确立数学统计、计算工程与领域问题三位一体的课程结构，依托真实产业与科研数据集开展项目教学；
    3. **回应大模型时代的 Data-Centric AI 转向（2024–2026 全国教育论坛焦点）**：在高年级引入大模型架构、多模态处理与智能体工作流的同时，进一步突出底层数学建模与**高质量数据清洗、配比、合成与治理（Data-Centric AI）**在决定模型上限中的关键作用。

---

## 四、 对自学者的直接参考

综合上述国际研讨会与国内改革共识，在生成式 AI 普及的当下规划个人数据科学学习，可以直接参考四条做法：

1. **按 UC Berkeley 四级课程脉络组织递进顺序**：先用 [Data 8](../数据科学导论/Data8.md) 借助 Python 与重抽样模拟建立推断直觉，再进入 [Data 100](../数据科学导论/Data100.md) 贯通清洗、EDA 与经验风险最小化，随后通过 [Data 101](../数据工程与集成/Data101.md) 与 [现代大规模数据栈](../并行与分布式数据系统/Modern-Data-Systems.md)（如 DuckDB、Parquet、数据质量断言与 ETL 自动化）补齐数据工程短板，高阶再以 [Data 102](../统计决策与运筹/Data102.md)、[A/B Testing](../因果推断与实验设计/AB-Testing.md) 与 [多臂老虎机](../强化学习与序列决策/Bandits.md) 补足因果与序贯决策能力。
2. **参考鄂维南体系校准数学投入重心**：减少在偏门手算积分技巧上的耗时，把数学精力集中到线性代数与矩阵分解（[MIT 18.06](../数学基础/MIT1806.md) / [MIT 18.065](../数学进阶/MIT18065.md)）、数值分析与连续最优化（[数值线性代数](../数学进阶/Numerical-Analysis.md) / [PKU 最优化方法](../最优化与运筹/PKU-Optimization.md) / [Stanford EE364A](../最优化与运筹/EE364A.md)）以及概率与随机模拟（[Data 140](../概率论/Data140.md) / [应用随机过程](../概率论/Stochastic-Information.md)），既支撑传统统计学习，也为理解深度学习训练机理打底。
3. **在学习中划清“独立训练区”与“AI 协同区”**：呼应 Berkeley 研讨会与 Dagstuhl 25311 报告的建议，在基础推导和核心 Lab 阶段尽量独立完成以建立心智模型；进入开放分析课题时，借助 AI 加速清洗与可视化脚手架编写，但把主要注意力放在人工审查隐蔽错误（时间穿越数据泄漏、幸存者偏差、辛普森悖论、多重比较未校正与目标定义错位）以及数据策展与评测基准建设上（配套操作方法见 [AI 辅助数据科学工作流](../必学工具/AI辅助工作流.md) 与 [LLM 评测、RAG 与 Data-Centric AI](../自然语言处理与大模型/LLM-Data-Engineering.md)）。
4. **对照国内三类专业定位明确个人侧重**：若倾向大数据架构与机器学习工程，可侧重 `080910T` 取向并加强系统与数据库路线；若倾向算法研究、生物统计、量化建模或 AI for Science，可侧重 `071203T` 与 [北京大学](./PKU.md) / [CMU](./CMU.md) 的数理与统计建模路线；若倾向商业分析、产品实验与数据资产治理，则可侧重 `120108T` 与 [Stanford](./Stanford.md) / [MIT Course 6-14](./MIT.md) 的因果、实验与运筹决策路线（完整选路对照见 [DS 学习规划](../DS学习规划.md)）。

---

## 五、 原始文献与官方检索线索

* **UC Berkeley 研讨会与开源课程**：
    * UC Berkeley CDSS 官方站点（收录历年 *National Workshop on Data Science Education* 议程与资料）：<https://cdss.berkeley.edu/>
    * 核心课开源教材与讲义：[Data 8 (inferentialthinking.com)](https://inferentialthinking.com/) ｜ [Data 100 (learningds.org)](https://learningds.org/) ｜ [Data 101 (data101.org)](https://data101.org/) ｜ [Data 102 (data102.org)](https://data102.org/) ｜ [Data 140 (data140.org)](https://data140.org/)
* **欧美教育联盟与研讨报告**：
    * **ADSA（Alliance for Data Science and AI）** 官网与资源库：<https://alliance4datascience.ai/>
    * **Dagstuhl Seminar 25311 官方报告**：Michelle Craig, Paul Denny, Natalie Kiesler, and James Prather (Eds.), *"Generative AI in Programming Education (Dagstuhl Seminar 25311)"*, *Dagstuhl Reports*, Vol. 15, Issue 7. DOI: <https://doi.org/10.4230/DagRep.15.7.253>（本地 PDF 见页首）
    * **英国皇家统计学会（RSS）与 AfDSP 认证标准**：[RSS 官网](https://rss.org.uk/) ｜ [AfDSP 官网](https://www.alliancefordatascienceprofessionals.co.uk/)
* **中国数据科学教育文献与官方目录**：
    * **统合教材**：欧高炎、朱占星、董彬、鄂维南 编著，《数据科学导引》，高等教育出版社，2017 年。
    * **北京大学数院培养方案查询**：[北京大学数学科学学院官网](https://www.math.pku.edu.cn/)（本科生教学培养方案栏目）。
    * **朱扬勇《数据学》与英文论文**：朱扬勇、熊赟 著，《数据学》，复旦大学出版社，2009 年 12 月；英文论文 Zhu, Y., Zhong, N., & Xiong, Y. (2009), *"Data Explosion, Data Nature and Dataology"*, in *Brain Informatics* (BI 2009), LNCS 5819, pp. 147–158（[DOI: 10.1007/978-3-642-04954-5_25](https://doi.org/10.1007/978-3-642-04954-5_25)）；延伸综述 Zhu, Y., & Xiong, Y. (2015), *"Towards Data Science"*, *Data Science Journal*, 14:8（[DOI: 10.5334/dsj-2015-008](https://doi.org/10.5334/dsj-2015-008)）。
    * **国家教学标准**：教育部高等教育司编，《普通高等学校本科专业类教学质量国家标准》（计算机类 `0809`、统计学类 `0712`、管理科学与工程类 `1201`）及《普通高等学校本科专业目录》。
