# 数据生成、观测与代表性专题（Learning DS Ch.2 & Bit by Bit Ch.2–3）

> **内容状态**：`🟡 社区口碑校验` ｜ **自学可行性**：`A 级`（两本开源经典教材指定章节均完整免费在线开放，无登录墙，可单人无障碍精读） ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：无（零数学与编程前置即可入门阅读；配合 [UCB Data 8](../数据科学导论/Data8.md) 或 [UCB Data 100](../数据科学导论/Data100.md) 同步阅读效果更佳）
* **语言与工具**：方法论与概念辨析为主（可搭配 `Python` 或 `R` 做小规模抽样偏差仿真）
* **课程难度**：🌟🌟
* **预计学时**：8～12 小时（精读两套开源核心章节并完成自我案例拆解）
* **推荐自学学期**：常设开源在线教材组合——以 [Learning Data Science 第 2 章（Data Scope）](https://learningds.org/ch/02/data_scope_intro.html) 奠定目标总体、抽样框与准确度概念，再以普林斯顿大学 Matthew Salganik [*Bit by Bit* 第 2 章（观察行为）](https://www.bitbybitbook.com/en/1st-ed/observing-behavior/) 与 [第 3 章（提出问题）](https://www.bitbybitbook.com/en/1st-ed/asking-questions/) 系统梳理数字踪迹数据与调查数据的优缺点
* **核心入口**：[Learning Data Science 第 2 章](https://learningds.org/ch/02/data_scope_intro.html) ｜ [Bit by Bit 第 2 章（观察行为）](https://www.bitbybitbook.com/en/1st-ed/observing-behavior/) ｜ [Bit by Bit 第 3 章（提出问题）](https://www.bitbybitbook.com/en/1st-ed/asking-questions/)

## 课程定位与核心内容

绝大多数数据科学初学者第一次接触数据时，数据就已经以干净表格的形式躺在 `data.csv` 里了。但现实中决定一项分析能否成立的，往往不是表格里有多少行，而是**数据是怎么产生的**：这些记录来自主动设计的随机抽样，还是来自平台日志、行政档案或传感器顺带留下的“副产品（Found Data）”？谁没有被记录进去？指标本身是否真正测量了我们关心的问题？

本专题选取两部口碑扎实的开源教科书核心章节，为所有方向的数据科学学习者建立**数据来源与代表性意识**——既适合作为进入 [抽样理论 (STAT 506)](./STAT506-Sampling.md) 与 [问卷设计与测量理论](./Survey-Measurement.md) 的先导阅读，也适合作为工程与算法方向学习者在起步阶段的必修常识。

* **核心模块**：
    * **目标总体、访问框与样本三层区分（*Learning DS* Ch.2）**：清晰区分研究想推断的**目标总体（Target Population）**、实际可触达的**抽样框（Access Frame）**与最终拿到的**样本（Sample）**，追踪每一步可能出现的覆盖偏差与选择偏差。
    * **准确性、粒度与时间范围（Accuracy, Granularity & Scope）**：区分观测值与真实概念之间的测量误差、记录粒度（一人多行 vs. 汇总行）冲突，以及历史数据在时间窗口变更后的不可比风险。
    * **大数据与数字踪迹的十大特征（*Bit by Bit* Ch.2）**：系统剖析平台日志、交易流水、行政记录等“现成数据（Found Data）”的十大典型属性——庞大、持续、非反应性（优势），同时往往**不完整、难获取、无代表性、随系统算法漂移、充满噪声与敏感隐私（陷阱）**。
    * **从现成数据回到主动询问（*Bit by Bit* Ch.3）**：理解为什么拥有十亿条行为日志依然不能取代问卷调查（内部心理状态、动机与未观测属性只能通过设计良好的询问获取），并初步认识**总调查误差框架（Total Survey Error, TSE）**与“大数据 + 调查数据融合（Enriched / Amplified Asking）”思路。

## 社区口碑与选课参考

> 以下整理自 UC Berkeley Data 100、普林斯顿计算社科课程及开放数据科学社区的常见反馈，供选读前权衡：

* **常见好评**：
    * 篇幅克制却直击要害——不需要繁琐公式，就能彻底打破“数据量大就等于无偏”的常见错觉，对任何行业背景的数据分析学习者都有立竿见影的启发。
    * *Bit by Bit* 对数字踪迹数据十大特性的归纳被计算社会科学与工业界广泛引用，案例生动且逻辑严密。
* **常见槽点 / 劝退点**：
    * 属于概念与框架建立章节，不含系统的概率抽样估计量推导或问卷量表信效度数学建模，深入技术方法必须继续衔接同抽屉后两张卡片。
    * *Bit by Bit* 的案例侧重社会科学与互联网行为数据，对物理传感器、工业制造或生物实验仪器产生的数据涉及较少。
* **同抽屉怎么选**：
    * 参照 [数据采集、测量与抽样导览](./index.md)：本专题是抽屉的**零门槛共同起点**，建议所有方向学习者在阶段 1–2 优先读完；
    * 若需要掌握分层抽样、整群抽样、PPS 抽样与方差估计公式，下一步直接进入 [Penn State STAT 506 抽样理论](./STAT506-Sampling.md)；
    * 若需要学习问卷编制、田野调查实施与心理测量信效度建模，衔接 [问卷设计、调查实施与测量理论](./Survey-Measurement.md)；对计算社科全貌感兴趣可阅读 [Bit by Bit 完整课程卡片](../领域数据科学/BitByBit-CSS.md)。

## 自学建议与避坑

* **用“三层框图”审计你正在做的每一个公开数据集**：无论你接下来在 Kaggle、UCI 还是政府开放数据平台下载了哪份表格，动笔写代码前先用 5 分钟回答四个问题：① 这份数据的目标总体是谁？② 实际进入记录的抽样框排除了哪些人？③ 指标是主动测量还是业务副产品？④ 哪些系统变更或激励机制可能导致数据口径漂移？
* **对照孟晓犁“大数据悖论”加深印象**：读完 *Bit by Bit* 第 2 章对非代表性大数据的讨论后，可顺带翻阅 [Donoho 与学科边界讨论](../培养方案与学科标准/Donoho-Foundations.md) 中关于“大数据悖论”的论述，理解为何有偏的大样本有时比小随机样本更具误导性。

## 课程资源

* **Learning Data Science 第 2 章：Data Scope（免费在线）**：<https://learningds.org/ch/02/data_scope_intro.html>
* **Bit by Bit 第 2 章：Observing Behavior（免费在线）**：<https://www.bitbybitbook.com/en/1st-ed/observing-behavior/>
* **Bit by Bit 第 3 章：Asking Questions（免费在线）**：<https://www.bitbybitbook.com/en/1st-ed/asking-questions/>
* **站内延伸衔接**：[数据采集、测量与抽样导览](./index.md) ｜ [Veridical Data Science (PCS)](../数据科学导论/VDS-PCS.md) ｜ [Bit by Bit 计算社会科学全书卡片](../领域数据科学/BitByBit-CSS.md)
