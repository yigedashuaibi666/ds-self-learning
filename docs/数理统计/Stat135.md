# UCB Stat 135: Concepts of Statistics

> **内容状态**：`🟡 社区口碑校验` ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：[多元微积分](../数学基础/MIT-Calculus.md)、[线性代数](../数学基础/MIT1806.md)以及[概率论](../概率论/index.md)（如 [UCB Data 140](../概率论/Data140.md) 或 [Harvard Stat 110](../概率论/Stat110.md)）
* **语言与工具**：`R` / `Python` 与纸笔推导
* **课程难度**：🌟🌟🌟
* **预计学时**：55～70 小时
* **推荐自学学期**：以 [stat135.berkeley.edu](https://stat135.berkeley.edu/) 最新公开大纲与讲义为准，配套 John Rice *Mathematical Statistics and Data Analysis* 与 Larry Wasserman [*All of Statistics*](https://www.stat.cmu.edu/~larry/all-of-statistics/) 精读推进
* **核心入口**：[UCB Stat 135 官方主页](https://stat135.berkeley.edu/) ｜ [Wasserman *All of Statistics* 参考主页](https://www.stat.cmu.edu/~larry/all-of-statistics/) ｜ [关联培养方案：UC Berkeley](../培养方案与学科标准/UC-Berkeley.md)

## 课程定位与核心内容

`UCB Stat 135` 是加州大学伯克利分校统计系与数据科学体系下的经典高年级统计推断课，紧承概率论（[UCB Data 140](../概率论/Data140.md) 或 `Stat 134`）。相比纯理论研究生统计课，它把经典频率统计的核心理论框架与 `R` 数据分析 Lab 结合在一起，通常以 John Rice 的 *Mathematical Statistics and Data Analysis* 为主教材。

从知识版图来看，这门课除了讲清参数估计、假设检验与线性模型外，还专门保留了有限总体抽样调查、充分统计量与非参数 Bootstrap 等在实际数据分析里经常用到、却在速成课程里容易被略过的内容，在伯克利课表中扮演着通往高年级建模和 [UCB CS189](../机器学习/CS189.md) 等课程的过渡桥梁。

* **核心模块**：
    * **有限总体抽样调查理论**：简单随机抽样、分层抽样与比率估计的均值、方差与有限总体校正推导，理解抽样设计与样本代表性误差。
    * **点估计与估计量理论**：矩估计（MoM）、极大似然估计（MLE）、均方误差（MSE）的偏差-方差分解、充分统计量、因子分解定理与 Rao-Blackwell 定理。
    * **重抽样与区间估计**：参数与非参数 Bootstrap 标准误及置信区间构造、渐近正态置信区间与分布拟合优度检验。
    * **假设检验与统计功效**：两类错误权衡、Neyman-Pearson 基本引理、广义似然比检验（GLRT）、检验功效函数计算以及 `p` 值的正确解释边界。
    * **方差分析与线性模型基础**：单因素方差分析（ANOVA）、最小二乘估计量的抽样分布、$t$ 检验与 $F$ 检验及残差诊断，配 `R` Lab 完成真实数据集的统计分析报告。

## 社区口碑与选课参考

> 以下整理自 Reddit `r/berkeley` 等公开学习社区的常见反馈，供选课前权衡：

* **常见好评**：
    * 兼顾统计推断理论与 `R` 实战 Lab，覆盖抽样、估计、Bootstrap、假设检验到线性模型的完整链条，对计划进一步修读 [UCB CS189](../机器学习/CS189.md) 或统计建模课的学习者衔接作用明显。
    * 配套的 John Rice 教材配有大量贴近生物、工程与社会科学的真实数据实例，搭配 Larry Wasserman 的 *All of Statistics* 阅读可以同时看清经典套路与现代框架。
* **常见槽点 / 劝退点**：
    * 校内口碑随授课教师波动较大：不同学期的大纲侧重和教学清晰度差异明显，部分学期容易流于零散分布与检验公式的罗列，给人“套公式手册”的观感。
    * 课程主页公开大纲与讲义，但缺少类似 MIT OCW 的固定全套公开授课录像，校外自学者更依赖自主研读教材与习题。
* **同抽屉怎么选**：
    * 可先查阅 [数理统计抽屉导览](./index.md) 决定理论主课（二选一）：如果你沿伯克利体系学习、偏爱以经典教材（Rice + Wasserman）配合 `R` Lab 扎实推进，且想补齐抽样理论与充分统计量，本课很契合。
    * 如果更需要完整名师公开录像来带节奏，且偏好更紧凑的现代大样本渐近证明主线，优先选 [MIT 18.650](./MIT18650.md)。
    * 理论课之外，建议同步或后续补修 [CMU 36-350 / PKU 统计计算](./Statistical-Computing.md)，把公式落成手写的数值模拟与采样代码。

## 自学建议与避坑

* **“Rice 精练 + Wasserman 提纲”双书配合**：沿着 [stat135.berkeley.edu](https://stat135.berkeley.edu/) 的章节顺序，用 John Rice 的教材做细致的例题演算和真实数据习题，同时借助 Larry Wasserman 的 [*All of Statistics*](https://www.stat.cmu.edu/~larry/all-of-statistics/) 串起大样本渐近逻辑，避免陷入零散公式记忆。
* **别跳过抽样调查与检验功效章节**：分层抽样方差分析、最小可检测效应与功效计算在工业界调研和在线实验里反复出现，学完后可以顺势衔接 [抽样调查与实验设计](../因果推断与实验设计/Sampling-DOE.md) 和 [A/B Testing](../因果推断与实验设计/AB-Testing.md)。
* **把 R Lab 思路复刻到本地脚本**：校外无法提交校内 Lab 时，可围绕每章核心方法（如分层抽样估计、非参数 Bootstrap 置信区间、ANOVA 诊断）自选公开数据用 `R` 或 `Python` 写一份简短分析脚本并检验假设违背时的结果变化。

## 课程资源

* **UCB Stat 135 官方课程主页**：<https://stat135.berkeley.edu/>
* **All of Statistics（Larry Wasserman 辅助参考教材主页）**：<https://www.stat.cmu.edu/~larry/all-of-statistics/>
* **关联培养体系与延伸阅读**：[UC Berkeley 培养方案](../培养方案与学科标准/UC-Berkeley.md) ｜ [好书推荐](../好书推荐.md)
