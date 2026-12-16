# Veridical Data Science (PCS 方法论) 与批判性数据素养

> **内容状态**：`🟡 社区口碑校验` ｜ **自学可行性**：`A 级`（完整在线教材、章节案例与开源配套代码仓库公开免费；注意在线教材采用 CC BY-NC-ND 许可，且部分大体积原始数据需按仓库说明另行下载） ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：建议完成 [UCB Data 8](./Data8.md) 或 [UCB Data 100](./Data100.md) 级别的数据分析基础；全书后半程涉及模型评估与扰动分析时，具备[数理统计](../数理统计/index.md)与[机器学习](../机器学习/index.md)基础收获更深
* **语言与工具**：`Python`（`Jupyter Notebook`、`Pandas`、`Scikit-Learn`；全书亦强调概念方法论，不绑定单一框架）
* **课程难度**：🌟🌟🌟
* **预计学时**：35～50 小时（建议作为贯穿整个数据科学本科/自学阶段的方法论主线，随学习深入分阶段回读）
* **推荐自学学期**：常设开源教材与配套代码——以 UC Berkeley 郁彬（Bin Yu）与 Rebecca Barter 编著的 [*Veridical Data Science* 在线全书](https://vdsbook.com/) 及 [官方配套代码仓库](https://github.com/Yu-Group/vds-book-supplementary) 为主干；批判性数据素养延伸选读华盛顿大学 [Calling Bullshit (Spring 2017 公开视频版)](https://www.callingbullshit.org/videos.html)（注：官网公开的 10 讲视频来自 2017 年 1 学分初版，不等同于后来扩展的 3 学分 `INFO 270` 完整课）
* **核心入口**：[Veridical Data Science 在线全书](https://vdsbook.com/) ｜ [官方配套代码仓库](https://github.com/Yu-Group/vds-book-supplementary) ｜ [Calling Bullshit 公开视频选读](https://www.callingbullshit.org/videos.html)

## 课程定位与核心内容

在真实科研与业务分析中，同一份数据集交给十位合格的数据科学家，往往会得出方向不同甚至截然相反的结论——差异不仅发生在模型选择，更早地潜伏在问题界定、字段口径筛选、异常值剔除、缺失值填补与图表坐标轴设计中。普通统计课和机器学习课通常只在“数据已经完美准备好”之后才讨论估计量方差，却忽略了上游**人为判断选择（Judgment Calls）**引入的巨大不确定性。

UC Berkeley 统计与电子工程系教授郁彬（Bin Yu）与 Rebecca Barter 撰写的 ***Veridical Data Science: The Practice of Responsible Data Analysis and Decision Making***（求真数据科学），正是将此前发表于 *PNAS* 的 **PCS 框架（Predictability 可预测性、Computability 可计算性、Stability 稳定性）** 转化为完整教学体系的代表作。书中贯穿“全球器官捐献率分析”等真实脏数据案例，示范如何对清洗规则、数据子集、预处理方式与模型扰动执行端到端稳定性审计。

* **核心模块**：
    * **数据科学生命周期与人为判断审查（DSLC）**：系统拆解从问题表述、数据获取、清洗准备、EDA、建模到沟通交付的每一个环节，要求将所有隐性假设记录为可审计的判断清单。
    * **数据准备与清洗中的隐蔽陷阱（[第 4 章](https://vdsbook.com/04-data_cleaning)）**：通过真实器官捐献数据区分“实际发生量”与“被报告量”，排查国家口径变更、年份缺失与筛选标准差异对结论的冲击。
    * **面向可靠性的探索性数据分析（[第 5 章](https://vdsbook.com/05-data_viz)）**：将 EDA 从“随手画几张图”提升为系统检验数据异常、分布结构与口径矛盾的科学步骤，与 [探索性数据分析与可视化](../数据可视化/index.md) 抽屉深度联动。
    * **PCS 稳定性审计与模型验证**：把传统统计里的抽样扰动推广到**全流程扰动（Data Perturbations + Modeling Perturbations）**——检验当清洗阈值、缺失值插补策略、特征工程或模型族发生合理变动时，核心发现是否仍然稳定成立。
    * **批判性数据素养选读（Calling Bullshit）**：作为补充通识视角，通过华盛顿大学 Carl Bergstrom 与 Jevin West 的公开讲座识别统计陷阱、误导性图表、幸存者偏差与伪因果宣称，但不承担专业测量学与概率抽样训练（专业抽样与测量见 [数据采集、测量与抽样](../数据采集与测量/index.md)）。

## 社区口碑与选课参考

> 以下整理自统计学与数据科学教育社区、UC Berkeley 教学研讨会及开源教材读者的公开反馈，供选课前权衡：

* **常见好评**：
    * 在“把数据科学方法论真正教成可执行操作”方面极为稀缺：从阅读数据字典、审视数据报告规则到做全流程稳定性扰动检查，几乎覆盖了传统数理课与算法课之间最容易空白的地带。
    * 案例克制、真实且具有强迁移性，非常适合作为 [综合实践与数据沟通指南](../综合实践与数据沟通指南.md) 的自检标尺。
* **常见槽点 / 劝退点**：
    * 全书跨越从入门清洗到预测评估的多个层次，零基础读者一次通读到后半程建模章节时会遇到数理与机器学习门槛，需要分段配合其他课程回读。
    * 配套代码仓库中个别大体积原始数据因存储限制需按说明另行下载；此外在线版采用 CC BY-NC-ND 许可，适合免费个人阅读与教学链接，不可未经授权二次改编分发。
* **同抽屉怎么选**：
    * 参照 [数据科学导论与方法导览](./index.md)：入门建立 Python 与统计直觉先修 [UCB Data 8](./Data8.md)，打通工程清洗与经验风险最小化主干先修 [UCB Data 100](./Data100.md)；本专题承担的是**贯穿全程的方法论与研究可靠性校准**职责。
    * 若希望同时补齐可复现工程流水线（Git、测试、环境锁定），衔接 [可复现数据科学软件工程](../软件工程/Data-SWE-Reproducibility.md)；若关注伦理、隐私与公平性，衔接 [数据伦理、隐私与治理](../数据伦理与隐私/index.md)。

## 自学建议与避坑

* **不要等学完全部课程才翻开，也不要零基础一口气读完**：建议分两次读——学完 [UCB Data 100](./Data100.md) 后先精读前 5 章（问题界定、数据准备与可靠性导向的 EDA）；学完 [ISLP](../机器学习/ISLP.md) 与 [数理统计](../数理统计/MIT18650.md) 后再回读后半程的预测性检验、PCS 稳定性扰动与决策解释章节。
* **把 PCS 稳定性检查写进你自己的项目模板**：在每次完成个人分析项目时，强制执行至少 3 项合理扰动实验（例如更换缺失值处理策略、调整异常值截断分位数、更换模型族或交叉验证切分方式），观察主结论是否翻转，并将结果写入分析报告的局限性章节。
* **理性区分通识素养与专业方法论**：`Calling Bullshit` 非常适合在碎片时间听完以培养对媒体数据宣传的警惕心，但无法替代系统的概率抽样（[STAT 506](../数据采集与测量/STAT506-Sampling.md)）与因果识别训练（[因果推断](../因果推断与实验设计/Causal-Inference.md)）。

## 课程资源

* **Veridical Data Science 官方在线全书（Bin Yu & Rebecca Barter）**：<https://vdsbook.com/>
* **官方配套代码与数据说明仓库（GitHub）**：<https://github.com/Yu-Group/vds-book-supplementary>
* **PCS 奠基论文原版 PDF（站内归档）**：[Donoho 六大分野与 PCS 框架解读](../培养方案与学科标准/Donoho-Foundations.md)
* **批判性数据素养选读（Calling Bullshit Spring 2017 视频与大纲）**：[官方主页](https://www.callingbullshit.org/) ｜ [公开视频列表](https://www.callingbullshit.org/videos.html)
