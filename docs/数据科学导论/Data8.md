# UCB Data 8: Foundations of Data Science

> **内容状态**：`🟡 社区口碑校验` ｜ **自学可行性**：`A 级`（开源教材、历届完整作业仓库与本地 `otter-grader` 公开测试包齐全） ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：无（零微积分、零编程前置要求，高中数学水平即可起步；若希望提前配置本地工具环境，可先看 [必学工具](../必学工具/index.md)）
* **语言与工具**：`Python`（使用课程封装表格库 `datascience`、`NumPy` 与 `Jupyter Notebook`）
* **课程难度**：🌟
* **预计学时**：35～45 小时（含精读开源教材与独立跑通 Lab / Homework Notebook）
* **推荐自学学期**：`Fall 2024` / `Spring 2025`（GitHub [data-8 组织](https://github.com/data-8) 持续公开 `materials-fa24`、`materials-sp25` 等完整 Jupyter Notebook 讲义、数据集、考卷库与本地 `otter-grader` 公开测试包，配合 [课程官网](https://www.data8.org/) 与免费开源教材可完整自学）
* **核心入口**：[UCB Data 8 课程官网](https://www.data8.org/) ｜ [开源教材 Computational and Inferential Thinking](https://inferentialthinking.com/) ｜ [GitHub 作业仓库 (data-8)](https://github.com/data-8)

## 课程定位与核心内容

`Data 8` 由加州大学伯克利分校统计学家 Ani Adhikari 与计算机科学家 John DeNero、David Wagner 联合创立，是 [UC Berkeley 培养方案](../培养方案与学科标准/UC-Berkeley.md) 中面向全校各专业新生的数据科学第一课，也已被哈佛、康奈尔、芝加哥大学等上百所高校直接引进或改编。它在本科教学上最核心的变革，是采用自顶向下的数据驱动范式，打破“必须先学完一年微积分和一学期通用编程才能接触统计推断”的传统顺序。

传统概统入门课往往花大量时间推导积分与渐近分布，不少学习者背完公式后仍难以讲清 `p` 值和置信区间的含义。`Data 8` 刻意绕开复杂的解析推导，先让学生从第一周起用 Python 处理真实数据并做探索性可视化，随后逐步引入随机模拟、**Permutation A/B 置换检验**与 **Bootstrap 自助重抽样**——在屏幕上亲手生成上万次重抽样经验分布后，抽样变异性、假设检验、中心极限定理与简单预测的统计直觉会变得非常具体。

* **核心模块**：
    * **表格处理与探索性可视化**：借助课程定制库 `datascience` 学习数据筛选、分组聚合、表连接以及直方图与散点图绘制，在真实人口、金融与公共卫生数据集上完成基础分析。
    * **因果思维与随机模拟**：辨析观测数据相关性与随机对照实验中的因果推断，用代码模拟随机抽样、验证经验分布随样本量增大的收敛规律。
    * **假设检验与 A/B 置换检验**：引入总变差距离（TVD）等检验统计量，亲手编写随机打乱实验组/对照组标签的置换检验（Permutation Test），从零理解原假设、`p` 值与显著性决策。
    * **Bootstrap 自助法与置信区间**：不依赖渐近正态公式，通过有放回重抽样构造参数估计的经验抽样分布与置信区间，并直观连接中心极限定理与样本量对误差幅度的影响。
    * **线性回归与基础分类**：讲解相关系数、最小二乘拟合、残差诊断与回归预测区间，并在课程收尾用 `k`-近邻分类（k-NN）衔接基础机器学习概念（配套世界人口、选举投票、电影文本分类等完整 Project Notebook）。

## 社区口碑与选课参考

> 以下整理自公开社区（Reddit `r/datascience`、`r/berkeley` 等）自学者的常见反馈，供选课前权衡：

* **常见好评**：
    * 在零微积分前提下依靠重抽样（Bootstrap 与置换检验）建立统计直觉的教学路径认可度很高，尤其适合从未学过统计，或学过公式化概统却对假设检验缺乏直观理解的读者。
    * 三位主讲教授合著的开源在线教材 [Computational and Inferential Thinking](https://inferentialthinking.com/) 叙述清晰、配图丰富，且所有示例均能直接在 Notebook 中运行复现。
* **常见槽点 / 劝退点**：
    * 对已经具备 Python 编程或概率论基础的学习者而言，前半程节奏明显偏慢。
    * 课程使用教学封装库 `datascience`（`Table` 类）而非工业界通用的 `Pandas`，学完后仍需在进阶阶段完成向主流 Python 数据生态的切换。
* **同抽屉怎么选**：
    * 三门导论课的完整横评与分流建议可先看 [数据科学导论导览](./index.md)。
    * 如果完全零基础或非理工科跨专业入门，推荐按 `Data 8` → [UCB Data 100](./Data100.md) 的顺序推进，先建立统计推断直觉，再切换到工业级工具栈与正规化建模。
    * 如果已有扎实的编程与基础数理功底，可以跳过前半程（只速读后半程重抽样章节），直接进入 [UCB Data 100](./Data100.md) 或偏计算机工程路线的 [CMU 15-388](./CMU-PracticalDS.md)。

## 自学建议与避坑

* **以精读开源教材和跑通 Notebook 为主**：免费教材 [Computational and Inferential Thinking](https://inferentialthinking.com/) 组织得比零散录像更紧凑。建议直接克隆 GitHub [data-8 仓库](https://github.com/data-8) 中的 `materials-sp22` 或 `materials-fa23` 归档，按“精读一章教材 → 独立跑通对应 Lab / Homework 的 `otter-grader` 本地测试”推进，遇到卡壳再查阅公开课堂录像。
* **理性看待 `datascience` 教学库**：封装 `Table` 类的目的是避免纯新手在第一周被 `Pandas` 多层索引和切片语法分散注意力。学习时把重心放在表格变换逻辑和重抽样统计思想上，进入下一站 [UCB Data 100](./Data100.md) 后很快就能完成向 `Pandas` 和 `SQL` 的迁移。
* **已有基础的学习者可直接精读后半程**：如果你已能熟练写 Python 且学过基础概率论，可跳过前三分之一的语法与基础绘图章节，集中精读第 11～18 章（随机模拟 A/B 检验、Bootstrap 置信区间、统计决策与回归推断），大约一两周即可吸收全课最有特色的统计计算思想。

## 课程资源

* **课程官网（含历年春季/秋季公开归档与讲义日程）**：<https://www.data8.org/>
* **官方免费开源教材 *Computational and Inferential Thinking***：<https://inferentialthinking.com/>
* **配套作业与实验仓库（含 `materials-sp22` / `materials-fa23`）**：<https://github.com/data-8>
* **公开课堂录像**：YouTube 与 B 站搜索 `UC Berkeley Data 8` 均有完整课堂存档
* **关联培养方案**：[UC Berkeley (CDSS) 培养方案](../培养方案与学科标准/UC-Berkeley.md)
