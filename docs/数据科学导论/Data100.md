# UCB Data 100: Principles and Techniques of Data Science

> **内容状态**：`🟡 社区口碑校验` ｜ **自学可行性**：`B 级`（开源教材、当期讲义与学生版作业骨架免费公开；当期 DataHub 环境、Gradescope 隐藏测试及部分新学期录像受校内平台限制） ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：Python 编程基础（如 [UCB CS61A](../编程入门/CS61A.md)）、数据科学初步直觉（如 [UCB Data 8](./Data8.md)）、[微积分](../数学基础/MIT-Calculus.md) 与 [线性代数](../数学基础/MIT1806.md)（需熟悉矩阵乘法、向量投影与多元偏导）
* **语言与工具**：`Python`（`NumPy` / `Pandas` / `Matplotlib` / `Seaborn` / `Scikit-Learn`）、`SQL`、正则表达式（`Regex`）
* **课程难度**：🌟🌟🌟
* **预计学时**：70～90 小时（含精读教材、独立完成 Lab / Homework 及核心公式推导）
* **推荐自学学期**：以 [UCB Data 100 课程官网](https://ds100.org/) 公开的近届学期（如 `Spring 2026` / `Fall 2026`）与免费开源全书 [Learning Data Science](https://learningds.org/) 为主干，作业骨架取自 GitHub [DS-100 仓库](https://github.com/DS-100)（如 `sp26-student`）；需注意当期 DataHub 运行环境、Gradescope 隐藏测试用例与部分最新课堂录像受校内认证限制，自学以开源教材精读与本地运行公开测试为主
* **核心入口**：[UCB Data 100 课程官网](https://ds100.org/) ｜ [开源教材 Learning Data Science](https://learningds.org/) ｜ [GitHub 仓库 (DS-100)](https://github.com/DS-100)

## 课程定位与核心内容

`Data 100` 是加州大学伯克利分校数据科学本科体系（见 [UC Berkeley 培养方案](../培养方案与学科标准/UC-Berkeley.md)）中承上启下的核心主干课，连接低年级数理编程基础与高年级机器学习（[UCB CS189](../机器学习/CS189.md)）、数据工程（[UCB Data 101](../数据工程与集成/Data101.md)）和因果决策（[UCB Data 102](../统计决策与运筹/Data102.md)）。课程由 Joey Gonzalez、Deborah Nolan、Sam Lau 等教师长期建设，目前已沉淀出结构严谨的 O'Reilly 免费开源教科书 [Learning Data Science](https://learningds.org/)。

市面上许多数据分析教程把知识拆分成互不相干的模块：前几周背 `Pandas` 接口，中间画图，最后突击调几个 `Scikit-Learn` 模型。`Data 100` 的教学特色在于以一条完整的 **Data Science Lifecycle（数据科学生命周期）** 把工程清洗、统计抽样审视与建模数学统一起来——从质疑数据如何采集开始，历经脏数据规整与探索性分析，最后通过“经验风险最小化（ERM）”框架贯通回归、正则化、梯度优化与分类模型。

* **核心模块**：
    * **问题界定与抽样偏差（Question & Sampling）**：明确目标总体（Target Population）、抽样框（Sampling Frame）与无响应/选择偏差，理解如果抽样机制本身失真，再精细的后续清洗和模型都无法修正系统性偏差。
    * **工业级脏数据整理（Pandas / Regex / SQL）**：面对存在缺失值、编码混乱、多表粒度（Granularity）冲突与非结构化日志的真实数据，系统训练 `Pandas` 合并聚合、正则表达式分组抽取以及关系型 `SQL`（连接、分组与窗口查询）。
    * **探索性数据分析与视觉感知（EDA & Visualization）**：学习依据分布偏态应用对数与幂变换（Tukey 变换阶梯），识别核密度平滑陷阱与辛普森悖论，通过可视化发现数据异常与口径问题。
    * **经验风险最小化（ERM）与最小二乘几何**：确立“选定模型形式 → 按误差代价定义损失函数（L1 / L2 / Huber） → 求解最优参数”的统一范式，从微积分求导与线性代数列空间正交投影两种视角推导普通最小二乘（OLS）并引入梯度下降（GD / SGD）。
    * **特征工程、正则化与分类泛化**：涵盖特征构造、偏差-方差权衡、交叉验证（Cross-Validation）、防数据泄漏 Pipeline，以及岭回归（L2）、Lasso（L1）与逻辑回归分类（交叉熵损失），配套房价预测、垃圾邮件分类等完整端到端项目作业。

## 社区口碑与选课参考

> 以下整理自公开社区（Reddit `r/datascience`、`r/berkeley` 等）自学者的常见反馈，供选课前权衡：

* **常见好评**：
    * 在 `r/datascience` 等社区中被广泛视为本科阶段将 `Pandas` / `SQL` / 正则清洗、探索性分析、抽样偏差与经验风险最小化（ERM）结合得最均衡的一门实用主干课。
    * 配套免费全书 [Learning Data Science](https://learningds.org/) 条理清晰、案例贴近真实场景，官网公开的 Discussion 题与历年考卷设计细致，对自学者检验概念掌握度很有帮助。
* **常见槽点 / 劝退点**：
    * 从 [UCB Data 8](./Data8.md) 过渡到 `Data 100` 的难度爬坡明显：中后段对线性代数（列空间投影、矩阵求导）、微积分梯度和较复杂的 Python/SQL 编程都有实质要求，如果前置基础不稳，容易在建模与推导部分卡顿。
    * 整门课的作业与阅读体量较大，校外自学者无法直接接入校内 Gradescope 在线判分，需要依靠开源测试和自建核验用例。
* **同抽屉怎么选**：
    * 完整对比与路线分流请参阅 [数据科学导论导览](./index.md)。
    * 如果零编程或零统计基础，建议先完成 [UCB Data 8](./Data8.md) 并补齐基础编程与线性代数，再切入 `Data 100`。
    * 如果本身 CS 工程底子扎实、偏好快节奏实操，且想在导论阶段一并覆盖网页抓取、API 采集、图网络与流处理，可对照选择 [CMU 15-388](./CMU-PracticalDS.md)；若更看重抽样代表性、数据粒度陷阱、严谨建模主线与系统教材，优先选 `Data 100`。

## 自学建议与避坑

* **以免费教科书为主线配合官网讲义推进**：[Learning Data Science](https://learningds.org/) 比零散幻灯片连贯得多。建议按“精读一章教材 → 对照对应学期的 Lecture Notes / 录像 → 独立完成配套 Lab 与 Homework”的节奏推进，避免只看不敲代码。
* **不要跳过前半程的数据清洗与 SQL/正则练习**：不少想尽快进入机器学习的学习者容易略过数据粒度检查、主外键连接行数膨胀排查、正则表达式抽取以及防数据泄漏 Pipeline 作业；但在实际数据分析与科研项目里，这类工程细节往往比调参更容易决定结果是否可靠。
* **用纸笔完成关键推导并善用历年 Discussion 习题**：讲到“常数模型下最小化 MSE 得均值、最小化 MAE 得中位数”“OLS 的列空间正交投影几何解释”以及“L1/L2 正则化的等高线约束”时，合上电脑亲手推一遍，再做完官网公开的 Discussion 习题与历年考卷，能顺畅衔接后续 [机器学习](../机器学习/index.md) 与 [数理统计](../数理统计/index.md)。

## 课程资源

* **课程官网（含历届日程、Lecture Notes、Discussion 题与考卷）**：<https://ds100.org/>
* **官方免费开源教材 *Learning Data Science***：<https://learningds.org/>
* **配套代码与开源教学仓库**：<https://github.com/DS-100>
* **公开课堂录像**：官网对应学期页及 YouTube / B 站搜索 `UCB Data 100` 均有完整课堂录像
* **关联培养方案**：[UC Berkeley (CDSS) 培养方案](../培养方案与学科标准/UC-Berkeley.md)
