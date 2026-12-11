# 抽样调查与经典实验设计 (Penn State STAT 503/506 & UCB Stat 152/158)

> **内容状态**：`🟡 社区口碑校验` ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：[概率论](../概率论/Data140.md)（或 [Harvard Stat 110](../概率论/Stat110.md)）、[数理统计](../数理统计/Stat135.md)（或 [MIT 18.650](../数理统计/MIT18650.md)）与线性回归/方差分析基础（[Stanford STATS 191](../回归与统计建模/STATS191.md)）
* **语言与工具**：`R` / `Minitab`（自学复现以 `R` 或 `Python` 为主）
* **课程难度**：🌟🌟🌟
* **预计学时**：45～60 小时
* **推荐自学学期**：在线开放讲义常年可访问（Penn State `STAT 506` 与 `STAT 503` 全部课程讲义公开免费，无校内学期权限限制）
* **核心入口**：[Penn State STAT 506（抽样讲义）](https://online.stat.psu.edu/stat506/) ｜ [Penn State STAT 503（实验设计讲义）](https://online.stat.psu.edu/stat503/) ｜ [UCB Stat 152 目录](https://classes.berkeley.edu/content/stat-152-sampling-surveys) ｜ [UCB Stat 158 目录](https://classes.berkeley.edu/content/stat-158-experimental-design)

## 课程定位与核心内容

在数据科学实践中，一个容易被忽视的前提是“数据怎么来的”。哈佛统计学者孟晓犁（Xiao-Li Meng）提出的“大数据悖论（Big Data Paradox）”指出：当样本采集存在系统性选择偏差时，单纯扩大样本量非但不会消除偏差，反而会压缩名义标准误，使人以更高的置信度得出错误结论。正因如此，以 [中国人民大学统计学院](../培养方案与学科标准/RUC.md) 为代表的统计导向培养体系专门保留了《抽样技术》与《试验设计与建模》课群，而 [UC Berkeley](../培养方案与学科标准/UC-Berkeley.md) 统计系也在高年级独立开设 `Stat 152`（抽样调查）与 `Stat 158`（实验设计）。

本专题采用宾夕法尼亚州立大学（Penn State）统计系完全公开的在线讲义 `STAT 506`（*Sampling Theory and Methods*）与 `STAT 503`（*Design of Experiments*）作为自学主干，并对照 UCB `Stat 152 / 158` 大纲梳理知识边界，系统覆盖“如何以有限成本获取无偏代表性样本”以及“如何在实验阶段主动构造对照结构以分离因果与多因素交互效应”。

* **核心模块**：
    * **经典概率抽样框架（STAT 506）**：简单随机抽样（SRS）、分层抽样（Stratified Sampling，比例分配与 Neyman 最优分配）、整群抽样（Cluster Sampling）与多阶段抽样（Multi-stage Sampling），重点掌握不同抽样设计下的均值/总量估计与方差计算。
    * **不等概率抽样与辅助变量估计（STAT 506）**：按规模成比例抽样（PPS）、Horvitz-Thompson 无偏估计量、利用已知总体辅助信息做比率估计（Ratio Estimation）与回归估计（Regression Estimation），以显著降低估计方差。
    * **经典实验设计三原则与区组控制（STAT 503）**：围绕随机化、重复与局部控制，系统学习完全随机设计（CRD）、随机完全区组设计（RCBD）与拉丁方设计（Latin Square），结合方差分析（ANOVA）与检验功效进行样本量规划。
    * **多因素析因设计与响应曲面（STAT 503）**：$2^k$ 全析因设计与部分析因设计（混杂结构与分辨度权衡），用于高效识别主效应与交互效应；进一步引入响应曲面法（RSM）探索连续因子的最优工作区间。
    * **缺失机制、无回答与非依从问题**：面向现实调查与实验执行偏差，讨论抽样框覆盖不足、无回答加权校正，以及受试者未按随机分组执行时的非依从（Non-compliance）与偏差控制思路。

## 社区口碑与选课参考

> 以下整理自统计学学习社区与开源教材整理者的常见反馈，供选课前权衡：

* **常见好评**：
    * Penn State 统计系开放教育资源（OER）体系完整，网页讲义章节编号清晰、公式推导直白，且随章节附带 `R` 与 `Minitab` 演算示例，不设登录墙，既能通读也适合随时按主题查阅。
    * 对“数据生成机制”的训练扎实，能直接帮学习者建立有限总体校正、分层加权与方差分解的统计直觉，补上许多纯机器学习路线对数据来源与选择偏差的盲区。
* **常见槽点 / 劝退点**：
    * 教材编排和案例偏传统统计学、工业制造与社会抽样调查语境（部分演示仍保留 `Minitab` 界面截图），与互联网高并发分流实验平台的工程实践存在一定场景差异。
    * 公开网页主要是系统讲义和例题，缺少带自动评测的编程作业与真实大型业务脏数据集，动手环节需要自行用 `R` 或 `Python` 构造模拟实验补充。
* **同抽屉怎么选**：
    * 完整对比与路线建议见 [因果推断与实验设计导览](./index.md)。
    * 如果你的主要工作场景是互联网产品迭代、推荐搜索策略评估，建议先读 [在线对照实验与 A/B Testing 专题](./AB-Testing.md) 掌握分流排障、CUPED 与线上指标体系，再回过头翻阅本页的分层抽样与多因素析因设计章节加深原理理解。
    * 如果现实条件无法做随机干预、只能依赖历史观测数据识别因果效应，请转向 [因果推断（UCB Stat 156 / Brady Neal）](./Causal-Inference.md)；若想进一步在统计决策框架下串联假设检验、因果与序列决策，可衔接 [UCB Data 102](./Data102.md)。
    * 如果从事社会调查、民意测验、生物医药临床试验、工业质量改进，或希望补足数据采集与偏差控制的科班基础，本专题值得优先精读。

## 自学建议与避坑

* **跳过软件界面，直接用 R / Python 复现核心计算**：讲义中凡是展示 `Minitab` 菜单操作的部分，不必安装商业软件；直接用 `R`（如基础 `aov()`/`lm()` 与抽样模拟脚本）或 `Python` 写 20～30 行蒙特卡洛仿真代码，对比简单随机抽样与分层抽样、CRD 与 RCBD 的估计方差，理解会比背公式深刻得多。
* **分清“抽样推断”与“实验设计”的侧重点**：自学时可以按需求拆开两门读——做大样本问卷、日志采样或非概率样本加权校正时先看 `STAT 506`（重点掌握分层、整群与 Horvitz-Thompson 估计）；做多因子测试、临床或工艺参数对比时先看 `STAT 503`（重点吃透区组控制与 $2^k$ 析因交互效应）。
* **和现代在线实验与因果推断对照阅读**：学完区组设计（RCBD）与辅助变量回归估计后，可以顺手对照 [A/B Testing](./AB-Testing.md) 中的分层分流与 CUPED 方差缩减——二者背后本质上是同一套利用协变量降低估计方差的统计思想。

## 课程资源

* **Penn State STAT 506: Sampling Theory and Methods（免费在线讲义）**：<https://online.stat.psu.edu/stat506/>
* **Penn State STAT 503: Design of Experiments（免费在线讲义）**：<https://online.stat.psu.edu/stat503/>
* **UC Berkeley Stat 152: Sampling Surveys（课程目录对标）**：<https://classes.berkeley.edu/content/stat-152-sampling-surveys>
* **UC Berkeley Stat 158: Experimental Design（课程目录对标）**：<https://classes.berkeley.edu/content/stat-158-experimental-design>
