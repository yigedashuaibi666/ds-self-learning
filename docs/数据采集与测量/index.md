# 数据采集、测量与抽样

在拿到一张整洁的 CSV 数据表之前，数据科学的第一道真正门槛就已经开始了：现实世界的抽象概念如何被操作化为可观测变量？所收集的样本到底代表了谁、系统性地漏掉了谁？问卷措辞、采集渠道和记录口径引入了怎样的测量误差？本抽屉系统补齐传统数学、计算机与机器学习课表之间长期缺席的“数据生成与测量”能力，与 [数据科学导论与方法](../数据科学导论/index.md) 和 [数理统计与统计推断](../数理统计/index.md) 紧密衔接。

## 本抽屉课程横评（怎么选？）

| 课程 / 专题（点击查看详情） | 风格侧重 | 语言 / 工具 | 自学评级 | 适合人群 |
| :--- | :--- | :--- | :---: | :--- |
| [数据生成、观测与代表性](./Data-Generation-Scope.md) | 问题界定、抽样框、数字踪迹与观测偏差入门（*Learning DS* Ch.2 + *Bit by Bit* Ch.2–3） | 概念与方法论 | `A 级` | 所有方向起步阶段，建立数据来源意识与代表性直觉 |
| [抽样理论与调查统计 (STAT 506)](./STAT506-Sampling.md) | 有限总体概率抽样、分层/整群/PPS 抽样、Horvitz-Thompson 与比率回归估计 | `R` / `Python` 仿真 | `B 级` | 需要系统掌握抽样误差、权重校正与总体推断的读者 |
| [问卷设计、调查实施与测量理论](./Survey-Measurement.md) | 问卷编制与认知访谈（Statistics Norway + DIME Handbook）、心理测量学信效度与 IRT（Anna Brown） | `R` / 调查方法 | `B 级` | 从事社会调查、用户研究、医疗/教育评估及测量建模的读者 |

## 推荐修读策略

* **所有方向的共同底线（约 6–10 小时）**：即使主攻工程或深度学习，也建议在入门阶段先读完 [数据生成、观测与代表性](./Data-Generation-Scope.md)，建立总体（Target Population）、抽样框（Sampling Frame）与大数据悖论（Big Data Paradox）的基本警觉，再配合 [求真数据科学 (VDS / PCS)](../数据科学导论/VDS-PCS.md) 审查清洗与口径假设。
* **深入抽样统计与调查测量**：完成 [概率论](../概率论/index.md) 与 [数理统计](../数理统计/index.md) 后，先修 [Penn State STAT 506](./STAT506-Sampling.md) 掌握经典概率抽样估计量与方差控制，再通过 [问卷设计、调查实施与测量理论](./Survey-Measurement.md) 补齐问卷测试实操、世界银行 DIME 田野调查手册以及信效度与量表分析（Anna Brown 开源教材）。
* **进阶与跨抽屉衔接**：面对调查无回答与观测缺失时的统计估计问题，衔接 [缺失数据与多重插补专题 (FIMD)](../数理统计/Missing-Data-FIMD.md)；面对测量误差的概率生成建模，衔接 [Statistical Rethinking (2026 Experienced 第 15 章)](../贝叶斯统计/Statistical-Rethinking.md)；面对主动干预与对照分组，衔接 [经典实验设计 (STAT 503)](../因果推断与实验设计/STAT503-DOE.md) 与 [A/B Testing](../因果推断与实验设计/AB-Testing.md)。

## 完整课程体系参考（含平台权限说明）

* **密歇根大学 6 门调查方法系列（`C 级` 体系参考）**：University of Michigan 与马里兰大学 JPSM 联合开设的 *Survey Data Collection and Analytics* 完整覆盖总调查误差（TSE）框架，但托管于 Coursera，受平台 Course Preview 政策限制仅首模块免费（详见 [问卷设计、调查实施与测量理论](./Survey-Measurement.md)）。
* **实验与测量延伸**：[MIT J-PAL 测量与调查设计资源库](https://www.povertyactionlab.org/resource/repository-measurement-and-survey-design-resources) ｜ [数据伦理、隐私与治理](../数据伦理与隐私/index.md)
