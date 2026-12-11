# UCB Stat 156 / Brady Neal: Causal Inference

> **内容状态**：`🟡 社区口碑校验` ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：[概率论](../概率论/index.md)、[数理统计](../数理统计/index.md)与经典回归建模基础（如 [Stanford STATS 191](../回归与统计建模/STATS191.md) 或 [UCB Data 100](../数据科学导论/Data100.md)）
* **语言与工具**：`R` / `Python`（*The Effect* 同步提供 `R`、`Python`、`Stata` 代码示例；*What If* 社区维护完整 `R` / `Python` 复现）
* **课程难度**：🌟🌟🌟🌟
* **预计学时**：50～65 小时（含观看 Brady Neal 全部公开课视频、精读讲义并配合 *The Effect* 或 *What If* 完成实证练习）
* **推荐自学学期**：常设开放课程与开源教材组合（以 [Brady Neal 因果推断公开课](https://www.bradyneal.com/causal-inference-course) 完整视频与讲义入门，按实证或生物统计取向搭配免费全书 [The Effect](https://theeffectbook.net/) 与哈佛公开教材 [Causal Inference: What If](https://miguelhernan.org/whatifbook)，对标伯克利 `Stat 156` 核心大纲）
* **核心入口**：[Brady Neal 因果推断课程与讲义](https://www.bradyneal.com/causal-inference-course) ｜ [The Effect 免费全书](https://theeffectbook.net/) ｜ [Hernán & Robins: What If 免费全书](https://miguelhernan.org/whatifbook)

## 课程定位与核心内容

随机对照实验（RCT / A/B Testing）虽然是识别因果效应的理想手段，但在大量现实场景中根本无法实施：我们既不可能随机强迫一半市民吸烟来测肺癌风险，也很难随意对半数用户实施不同价格或公共政策。面对只能依赖历史观测数据的场景，如何剥离混杂偏误（Confounding Bias）与选择偏误，识别真正的干预效应而不是虚假相关，正是因果推断学科的核心命题。

本专题对标加州大学伯克利分校统计系 `Stat 156`（*Causal Inference*）的训练主线，并整合了三份高质量免费公开资源：面向计算机与机器学习学习者的 **Brady Neal 公开课**、面向经济学与实证分析准实验设计的 ***The Effect***，以及哈佛流行病学与生物统计权威教材 ***Causal Inference: What If***。这套组合能帮学习者打通 Donald Rubin 的潜在结果（Potential Outcomes）与 Judea Pearl 的结构因果图（SCM / DAG）两大理论语言。

* **核心模块**：
    * **潜在结果框架与识别假设**：明确反事实结果 $Y(1), Y(0)$、平均处理效应（ATE / ATT / CATE）与因果推断的根本难题，系统审视可交换性（Ignorability）、正值性（Positivity）与稳定单位处理值假设（SUTVA）。
    * **结构因果模型（SCM）与因果图（DAG）**：学习用有向无环图刻画数据生成机制，掌握 d-分离（d-separation）、后门准则（Backdoor Criterion）、前门准则与 `do`-算子，避免误控对撞节点（Collider）和中介变量放大偏差。
    * **倾向得分、逆概率加权与双重稳健估计**：在观测数据中借助倾向得分匹配（PSM）、逆概率加权（IPW）、标准化（g-formula）以及结合机器学习模型的双重稳健估计（AIPW / Double Machine Learning）构造无偏因果估计量。
    * **准实验与计量因果识别设计**：结合 *The Effect* 吃透未观测混杂存在时的四大经典准实验工具——**工具变量（IV / 2SLS）**、**双重差分（DID 与平行趋势检验）**、**断点回归（RDD）**以及**合成控制法（Synthetic Control）**。
    * **异质性处理效应与因果发现初阶**：了解条件平均处理效应（CATE）、元学习器（T-Learner / X-Learner）与因果森林（Causal Forests / Uplift Modeling）如何把机器学习引入个体化干预评估，并接触时变混杂与因果发现的基本边界。

## 社区口碑与选课参考

> 以下整理自公开社区（Reddit `r/MachineLearning`、`r/statistics`、`r/econometrics` 等）自学者的常见反馈，供选课前权衡：

* **常见好评**：
    * Brady Neal 的免费公开视频与开源讲义被 `r/MachineLearning` 和 `r/statistics` 学习者广泛推荐为 CS / ML 背景最友好的因果入门桥梁，把机器学习视角、潜在结果与结构因果图（DAG）衔接得很顺畅。
    * Nick Huntington-Klein 的 [The Effect](https://theeffectbook.net/) 语言平实、直觉清晰，配有 `R` / `Python` 实操代码，对 DID、IV、RDD 等准实验设计的讲解很实用；[What If](https://miguelhernan.org/whatifbook) 则在生物统计与严谨识别定义上口碑过硬。
* **常见槽点 / 劝退点**：
    * Brady Neal 课程定位偏向入门到中级桥梁，部分章节的数学证明和复杂情形（如时变混杂 Time-varying Confounding、复杂纵向干预 g-方法或高阶识别定理）较为简略，深入科研还需衔接 [What If](https://miguelhernan.org/whatifbook) 或 Judea Pearl 的 *Causality*。
    * 因果推断存在统计学、计算机科学与计量经济学三套略有差异的术语体系，同时翻多本教材时若不注意符号对照，容易在概念名称上产生混淆。
* **同抽屉怎么选**：
    * 完整对比见 [因果推断与实验设计导览](./index.md)。
    * 如果你要从**历史观测数据**（政策、医疗、商业非随机数据）中识别因果效应，主修本专题。
    * 如果你的工作可以主动分流做线上随机实验，优先学同抽屉的 [在线对照实验与 A/B Testing](./AB-Testing.md)；如果希望先在更广的决策视角下鸟瞰多重检验、因果与多臂老虎机的关系，可先修或搭配 [UCB Data 102](./Data102.md)。
    * 对社会科学和经济学实证分析有浓厚兴趣的读者，可同时对照 [MIT 14.310x 计算社科](../领域数据科学/MIT14310x.md)。

## 自学建议与避坑

* **按背景选一条清晰的主次阅读组合，避免三本书同时铺开**：
    * **CS / ML 或通用数据科学背景**：以 [Brady Neal 公开课](https://www.bradyneal.com/causal-inference-course) 视频 + 讲义为主线打通 DAG 与潜在结果框架，随后用 [The Effect](https://theeffectbook.net/) 的后半部补齐 DID、IV、RDD 准实验实战；
    * **生物医学、流行病学或偏严谨统计背景**：主读 [What If](https://miguelhernan.org/whatifbook) 第一、二部分并配合社区 `R` / `Python` 代码复现，再按需回看 Brady Neal 讲义中的因果图与机器学习估计器章节。
* **每学一种估计方法都先用模拟数据（DGP）检验**：观测性因果分析最大的风险在于真实世界没有反事实真值标签。学习 IPW、DID 或工具变量时，先自己写一段含已知真实处理效应 $\tau$ 与混杂因子的模拟生成代码，亲眼对比“直接跑 OLS 回归的偏差”与“采用正确因果识别后的无偏恢复”，再用敏感性分析检查假设违背时的失真幅度。
* **牢记“没有领域假设就没有因果结论”**：因果推断算法本身无法凭空从数据表格里自动变出因果方向；在做任何项目之前，强迫自己先画出清晰的领域因果图（DAG），明确写下每一条无法直接检验的识别假设（如平行趋势或排他性约束）。

## 课程资源

* **Brady Neal: Introduction to Causal Inference（免费视频与开源讲义）**：<https://www.bradyneal.com/causal-inference-course>
* **The Effect（实战准实验因果推断免费全书，含 R / Python / Stata 代码）**：<https://theeffectbook.net/>
* **Hernán & Robins: Causal Inference: What If（哈佛免费开源教材）**：<https://miguelhernan.org/whatifbook>
* **同抽屉与关联参考**：[因果推断与实验设计导览](./index.md) ｜ [UCB Data 102](./Data102.md) ｜ [Statistical Rethinking](../贝叶斯统计/Statistical-Rethinking.md)
