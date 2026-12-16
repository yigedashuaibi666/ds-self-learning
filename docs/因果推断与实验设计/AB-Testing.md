# 在线对照实验与 A/B Testing 专题

> **内容状态**：`🟡 社区口碑校验` ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：[数理统计](../数理统计/index.md)（假设检验、置信区间、第一/二类错误与功效分析）、[回归建模基础](../回归与统计建模/STATS191.md)、[SQL](../数据工程与集成/Data101.md) 与 `Python` 基础
* **语言与工具**：`Python` / `SQL`
* **课程难度**：🌟🌟🌟
* **预计学时**：30～40 小时（含精读核心参考书、完成 Udacity 案例计算与编写模拟排障脚本）
* **推荐自学学期**：常设开放资源组合（以 Ron Kohavi 等人《可信在线对照实验》官方配套站点 [experimentguide.com](https://experimentguide.com/) 为理论与工程规范主干，配合 Google 在 Udacity 发布的经典短课 [A/B Testing (ud257)](https://www.udacity.com/course/ab-testing--ud257) 梳理指标设计与样本量估算，常年可自由学习）
* **核心入口**：[Trustworthy Online Controlled Experiments 官方资源站](https://experimentguide.com/) ｜ [Udacity / Google A/B Testing (ud257)](https://www.udacity.com/course/ab-testing--ud257)

## 课程定位与核心内容

在互联网产品迭代、搜索推荐算法排序与增长策略评估中，单纯看离线预测准确率或历史前后对比往往容易产生误导：大盘季节波动、促销活动和用户自选择都会混淆策略真实效果。在线对照实验（A/B Testing）通过随机分流将控制组与实验组在统计意义上对齐，是业界验证产品改动因果收益的标准工具。

但真实的线上实验平台绝非套一个双样本 $t$ 检验那么简单。本专题以微软、Airbnb 与 LinkedIn 实验平台负责人 Ron Kohavi、Diane Tang 和 Ya Xu 合著的 *Trustworthy Online Controlled Experiments*（官方站点 [experimentguide.com](https://experimentguide.com/)）为核心读本，并结合 Google 工程师设计的 Udacity `ud257` 短课，系统覆盖从指标体系拆解、样本量规划、平台故障排查、方差缩减到双边网络溢出处理的线上实验全流程。

* **核心模块**：
    * **指标体系与实验设计基础（OEC & Guardrail Metrics）**：明确总体评估标准（OEC）、敏感指标与护栏指标（Guardrail Metrics）的取舍，识别短期点击率与长期留存之间的冲突；掌握分流单位（用户 / 会话 / 页面）选择与哈希分流原理。
    * **样本量估算、功效分析与检验陷阱**：依据基线方差、显著性水平 $\alpha$、检验功效 $1 - \beta$ 与最小可检测效应（MDE）合理规划实验周期；剖析持续偷看结果提前终止实验（Peeking Problem）为何大幅推高假阳性率，了解序贯检验（Sequential Testing）与常驻有效 $p$ 值思路。
    * **可信度审计与样本比率不匹配（SRM）**：将 A/A 测试与 **SRM（Sample Ratio Mismatch）卡方检验**列为所有实验看数前的强制关卡，排查埋点丢失、机器人流量、触发条件不一致与分流层串流等工程故障；掌握特曼定律（Twyman's Law）——任何看起来好得离谱的指标飙升大概率源于数据或分流 Bug。
    * **实验灵敏度提升与方差缩减（CUPED）**：针对高方差指标（如营收、时长）和小流量场景，理解并推导 **CUPED（Controlled-experiment Using Pre-Experiment Data）** 利用实验前协变量压缩方差的数学原理，以及长尾异常值截断和比例指标（Ratio Metrics）的 Delta 方法方差修正。
    * **长期效应与网络溢出（Network Interference）**：识别新奇效应（Novelty Effect）与学习效应对短期结论的干扰；针对打车、外卖、社交等双边市场违背 SUTVA 独立假设的情形，学习聚类随机化（Cluster Randomization）与时间片交替实验（Switchback Experiments）。

## 社区口碑与选课参考

> 以下整理自公开社区（Reddit `r/datascience`、互联网数据科学从业者与面试备考讨论等）的常见反馈，供选课前权衡：

* **常见好评**：
    * *Trustworthy Online Controlled Experiments*（[experimentguide.com](https://experimentguide.com/)）与 Udacity `ud257` 高度贴合互联网增长、搜索推荐与策略实验实战，把样本量功效、SRM 排障、CUPED 方差缩减和网络溢出效应这些一线高频问题讲得清晰落地，也是数据科学家岗位面试和日常工作的高频案头参考。
    * 书中结合大量微软、Google、LinkedIn 的真实线上事故案例解释统计原理，能帮初学者迅速看懂“公式正确但实验结论完全不可信”的现实原因。
* **常见槽点 / 劝退点**：
    * 整体聚焦互联网线上产品实验范式，对线下农业/工业多因素析因实验、区组设计与传统社会概率抽样覆盖较少；涉及线下实验需配合同抽屉的 [Penn State STAT 503 经典实验设计](./STAT503-DOE.md)，涉及概率抽样见 [Penn State STAT 506 抽样理论](../数据采集与测量/STAT506-Sampling.md)。
    * Udacity `ud257` 的视频录制年份较早，界面与个别案例略显陈旧，需要结合 *Trustworthy Online Controlled Experiments* 补齐 CUPED、序贯检验和双边网络实验等较新的方法。
* **同抽屉怎么选**：
    * 完整对比见 [因果推断与实验设计导览](./index.md)。
    * 面向互联网产品分析、推荐搜索策略迭代或数据科学求职，优先主修本专题。
    * 若涉及线下实验室、生物医药临床、工业工艺多因素优化，补修同抽屉的 [Penn State STAT 503 经典实验设计](./STAT503-DOE.md)；若涉及大样本抽样加权与总体估计，补修 [Penn State STAT 506 抽样理论](../数据采集与测量/STAT506-Sampling.md)。
    * 当业务无法做随机分流、只能利用历史观测数据做策略归因时，转向 [因果推断专题（丁鹏教材等）](./Causal-Inference.md)；若要进一步了解动态流量分配而非固定 50/50 分流，延伸至 [多臂老虎机与在线决策](../强化学习与序列决策/Bandits.md)。

## 自学建议与避坑

* **用 Python 亲手写一套“实验陷阱模拟器”**：读完理论后，强烈建议用 `NumPy` / `SciPy` 写 3 段小仿真验证常见误区——(1) 在零效应（A/A）下每天偷看 $p$ 值并在显著时提前停表，观察真实第一类错误率如何从 5% 飙升至 20% 以上；(2) 用合成实验前/后数据手写 CUPED 协变量调整，实测方差缩减比例；(3) 对比用户级比例指标（如人均点击率）误用简单二项方差与改用 Delta 方法 / Bootstrap 的标准误差异。
* **先过 Udacity `ud257` 建框架，再精读 *Trustworthy Online Controlled Experiments***：`ud257` 节奏温和、侧重基础指标设计与手算样本量，适合花一周快速通览建立轮廓；随后精读 Kohavi 等人的教材与 [experimentguide.com](https://experimentguide.com/) 补充文档，把 SRM 诊断清单、分层正交分流架构与方差缩减吃透。
* **顺手对照多重检验、区组与抽样基础**：线上平台常同时观测十几个指标或并行跑多个实验组，容易出现假阳性——建议结合 [UCB Data 102](../统计决策与运筹/Data102.md) 的 FDR 多重检验章节，以及 [STAT 503 经典实验设计](./STAT503-DOE.md) 与 [STAT 506 抽样理论](../数据采集与测量/STAT506-Sampling.md) 的区组/回归估计章节对照理解。

## 课程资源

* **Trustworthy Online Controlled Experiments 官方资源站**：<https://experimentguide.com/>
* **Udacity / Google A/B Testing 经典免费短课纲要参考**：<https://www.udacity.com/course/ab-testing--ud257>
* **同抽屉与关联参考**：[因果推断与实验设计导览](./index.md) ｜ [Penn State STAT 503 经典实验设计](./STAT503-DOE.md) ｜ [Penn State STAT 506 抽样理论](../数据采集与测量/STAT506-Sampling.md) ｜ [多臂老虎机与在线决策](../强化学习与序列决策/Bandits.md)
