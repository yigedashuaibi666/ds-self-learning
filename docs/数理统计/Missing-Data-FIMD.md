# 缺失数据与多重插补专题（FIMD 第 2 版 & MICE 实践）

> **内容状态**：`🟡 社区口碑校验` ｜ **自学可行性**：`A 级`（作者官方第二版在线全书、完整复现 R 代码仓库以及 MICE 官方实践教程与真实数据全部免费公开，可单人完整跑通） ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：[数理统计与统计推断](./MIT18650.md)（或 [UCB Stat 135](./Stat135.md)）、[回归与统计建模](../回归与统计建模/STATS191.md) 与基础 `R` 编程能力（建议同步了解 [抽样理论 STAT 506](../数据采集与测量/STAT506-Sampling.md)）
* **语言与工具**：`R`（`mice` 生态包、`RStudio`；方法论与思想可迁移至 `Python` 统计建模，但深度实践以原书 `R` 代码为最完备）
* **课程难度**：🌟🌟🌟🌟
* **预计学时**：30～45 小时（精读核心理论章节并跑通 MICE 系列真实数据实验）
* **推荐自学学期**：常设开源权威教材与实践教程——以荷兰乌得勒支大学 Stef van Buuren 免费公开的 [*Flexible Imputation of Missing Data* (第 2 版在线全书)](https://stefvanbuuren.name/fimd/) 及 [官方教材源码仓库](https://github.com/stefvanbuuren/fimdbook) 为主干，配套 MICE 开发团队维护的 [Winnipeg 实践教程系列](https://amices.org/Winnipeg/)
* **核心入口**：[FIMD 第 2 版免费在线全书](https://stefvanbuuren.name/fimd/) ｜ [教材复现代码仓库 (GitHub)](https://github.com/stefvanbuuren/fimdbook) ｜ [MICE 官方实践教程](https://amices.org/Winnipeg/)

## 课程定位与核心内容

在许多初学者的习惯里，遇到数据表中的空值（`NA / NaN`）只有两个机械动作：直接删行（Complete-Case Analysis）或者用均值/中位数一填了之。但从统计学原理看，这两种做法不仅会在非随机缺失下引入严重估计偏差，更会人为低估参数的标准误与置信区间宽度——让模型呈现出虚假的高置信度。

由 `mice`（Multivariate Imputation by Chained Equations）核心作者 Stef van Buuren 撰写的 ***Flexible Imputation of Missing Data***（第 2 版）是全球统计科学界公认的缺失数据标准开源教材。全书从 Rubin 经典理论出发，系统讲清为什么单一填补几乎必然出错、多重插补如何正确传播缺失引入的不确定性，以及如何对不可检验的缺失假设执行敏感性分析。

* **核心模块**：
    * **缺失机制三分类（MCAR / MAR / MNAR）**：严格区分完全随机缺失（MCAR）、随机缺失（MAR，依赖已观测变量）与非随机缺失（MNAR，依赖未观测值本身），理解何时直接删行尚可接受、何时必然失效。
    * **单值填补的陷阱与多重插补（Multiple Imputation）原理**：用理论与模拟揭示均值填补、回归预测填补为何会扭曲协方差并人为压缩标准误；掌握“生成 $m$ 组完整插补数据 → 分别拟合统计模型 → 按 **Rubin 合并规则（Rubin's Rules）** 综合组内与组间方差”的完整推断链条。
    * **链式方程多重插补（FCS / MICE）**：针对同时包含连续变量、分类变量、偏态分布与交互项的真实多维表格，掌握预测均值匹配（PMM）、逻辑回归插补与多水平（Multilevel）纵向缺失数据插补。
    * **插补诊断与 MNAR 敏感性分析**：学习检查插补链的收敛轨迹图与分布密度对比，并在怀疑存在非随机缺失（MNAR）时运用 Delta 调整法开展敏感性分析（与 [Veridical Data Science (PCS)](../数据科学导论/VDS-PCS.md) 的稳定性审计思路一脉相承）。
    * **与“测量误差”的明确区分与联动**：缺失数据与测量误差是两类不同但紧密相关的统计误差（例如受访者拒答属于缺失，虚报学习时长属于测量误差，后者即使表格零空值同样导致严重偏差）。本专题主攻缺失数据推断；若需在贝叶斯生成框架下同时建模**测量误差模型与缺失/删失数据**，请直接联动 [Statistical Rethinking (2026 Experienced 第 15 章)](../贝叶斯统计/Statistical-Rethinking.md)。

## 社区口碑与选课参考

> 以下整理自统计学、生物统计、流行病学及数据科学方法学社区的常见反馈，供选读前权衡：

* **常见好评**：
    * 少见的“理论严密性、代码可复现性与实战可操作性三者兼备”的免费顶级教材：全书网页排版清晰，作者公开了全部复现 R 脚本，配套 MICE Practicals 更是手把手带读者在真实数据集上走完从诊断到合并推断的全流程。
    * 对扭转“拿 `fillna(mean)` 应付缺失值”的工程坏习惯有根本性作用。
* **常见槽点 / 劝退点**：
    * 代码全面依托 `R` 与 `mice` 包；仅使用 `Python` 的读者虽然能吸收全部统计原则，但在复杂链式方程与 Rubin 规则多模型池化上，`Python` 现有库生态不如 `R` 成熟完整。
    * 涉及大量数理统计与回归方差概念，不适合尚未完成基础统计推断与回归建模的零基础新手直接啃读。
* **同抽屉怎么选**：
    * 参照 [数理统计与统计推断导览](./index.md)：先通过 [MIT 18.650](./MIT18650.md) 或 [UCB Stat 135](./Stat135.md) 建立完整参数估计与检验理论，再将本专题作为应对“真实不完整数据”的关键跨课程能力补强；同时与 [抽样理论 STAT 506](../数据采集与测量/STAT506-Sampling.md)、[统计计算与模拟](../统计计算与模拟/index.md)、[回归与统计建模](../回归与统计建模/index.md) 和 [贝叶斯统计](../贝叶斯统计/index.md) 互通。

## 自学建议与避坑

* **先精读前 5 章 + 动手跑完 MICE Practical I–III**：不必一开始就被全书 12 章的厚度吓住。先吃透第 1–5 章（缺失机制、Rubin 规则、单变量与多变量 MICE、诊断与结果合并），同时跟着 [MICE Winnipeg 实践教程](https://amices.org/Winnipeg/) 跑通前三个实战单元，即可掌握缺失数据推断与多重插补的核心工作流。
* **用重复模拟亲眼见证“均值填补的虚假显著性”**：使用已知真实回归系数的模拟数据，在 MAR 机制下反复生成缺失（例如重复数百次），对比“删行”“均值填补”与“MICE 多重插补”的估计偏差、标准误及 95% 置信区间覆盖率；首次练习也可先用单次缺失实验直观观察回归系数偏移与区间宽度收缩，一次实验就能彻底理解为什么不能随意单值填补。

## 课程资源

* **Stef van Buuren: *Flexible Imputation of Missing Data* (第 2 版免费在线全书)**：<https://stefvanbuuren.name/fimd/>
* **全书 R 分析复现源码仓库（GitHub）**：<https://github.com/stefvanbuuren/fimdbook>
* **MICE 官方实践教程系列（Winnipeg Practicals）**：<https://amices.org/Winnipeg/>
* **跨抽屉关联延伸**：[数理统计与统计推断导览](./index.md) ｜ [Statistical Rethinking (第 15 章测量误差与缺失)](../贝叶斯统计/Statistical-Rethinking.md) ｜ [抽样理论 STAT 506](../数据采集与测量/STAT506-Sampling.md) ｜ [Veridical Data Science (PCS)](../数据科学导论/VDS-PCS.md)
