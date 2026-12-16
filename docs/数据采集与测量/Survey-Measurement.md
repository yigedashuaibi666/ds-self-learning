# 问卷设计、调查实施与测量理论专题（Statistics Norway / DIME / PsychometricsR）

> **内容状态**：`🟡 社区口碑校验` ｜ **自学可行性**：`B 级`（挪威统计局课程、世界银行 DIME 手册与 Anna Brown 开源教材均免费公开；注：Anna Brown 配套数据下载需填写姓名与邮箱，密歇根 Coursera 调查系列受 Course Preview 限制为 `C 级` 体系参考） ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：建议先读 [数据生成、观测与代表性](./Data-Generation-Scope.md)；若进一步学习心理测量学信效度、因子分析与 IRT 部分，需具备[数理统计](../数理统计/MIT18650.md)、[线性回归](../回归与统计建模/STATS191.md)与基础 `R` 编程能力
* **语言与工具**：调查实务为方法与流程规范；测量学计算实践使用 `R`（`RStudio`、`psych` 等统计包）
* **课程难度**：🌟🌟🌟
* **预计学时**：30～45 小时（基础问卷与田野实施模块约 12–15 小时；延伸学习测量学计算教材约 20–30 小时）
* **推荐自学学期**：多机构开源专题组合——**问卷设计与测试**采用挪威统计局（Statistics Norway）在联合国平台发布的 [Questionnaire Development and Testing](https://www.unsdglearn.org/courses/questionnaire-development-and-testing/)；**田野数据采集工程**采用世界银行 DIME Analytics 官方开源手册 [*Development Research in Practice* 第 4 章](https://worldbank.github.io/dime-data-handbook/acquisition.html)；**测量理论进阶**采用 Anna Brown 免费在线教材 [*Psychometrics in Exercises Using R and RStudio*](https://bookdown.org/annabrown/psychometricsR/)
* **核心入口**：[Statistics Norway 问卷设计与测试](https://www.unsdglearn.org/courses/questionnaire-development-and-testing/) ｜ [世界银行 DIME 数据采集手册](https://worldbank.github.io/dime-data-handbook/acquisition.html) ｜ [Anna Brown 心理测量学 R 教材](https://bookdown.org/annabrown/psychometricsR/) ｜ [MIT J-PAL 测量与调查资源库](https://www.povertyactionlab.org/resource/repository-measurement-and-survey-design-resources)

## 课程定位与核心内容

即使拥有最严谨的概率抽样框，如果问卷题目措辞含糊、选项带有诱导性、受访者对问题的认知理解与研究者南辕北辙，或者田野采集缺少试调查与质控核验，最终收回的数据依然无法真正测量想研究的构念（Construct）。例如，想衡量“大学生的学习投入”或“居民的金融脆弱性”，如何把抽象概念操作化为可靠、可验证、可跨群体比较的观测指标，是传统概率论与机器学习课程极少涉及的**测量有效性（Measurement Validity）**问题。

本专题由三项免费公开的一手权威资源组成，分别覆盖**官方统计机构的问卷编制与认知测试**、**发展经济学田野调查采集工程**，以及**面向潜变量与量表的统计测量理论**；同时如实保留密歇根大学 6 门调查方法系列作为完整课程体系参考（披露其 Coursera 付费墙限制）。

* **核心模块**：
    * **问卷编制与认知测试（Statistics Norway / UN SDG:Learn）**：由实际生产官方国民统计数据的挪威统计局制作，系统讲解如何界定信息需求、把研究概念转化为调查题项、措辞与量表选项设计、问卷结构流转，以及认知访谈（Cognitive Interviewing）、专家评审、行为编码与焦点小组预测试（课程页附免费 Vimeo 系列视频入口）。
    * **田野调查与采集质量工程（World Bank DIME Handbook Ch.4）**：聚焦真实多轮田野调查的数据采集落地——调查抽样清单管理、电子问卷（CAPI）编码与跳转逻辑测试、试调查（Piloting）、多语言翻译回译、调查员培训、高频质量核查（High-Frequency Checks）与数据脱敏存储（另可按需翻阅 DIME Wiki 细节条目与 [MIT J-PAL 资源库](https://www.povertyactionlab.org/resource/repository-measurement-and-survey-design-resources)）。
    * **测量理论与量表统计建模（Anna Brown *Psychometrics in Exercises Using R*）**：将抽象测量概念落成可复现的 `R` 计算练习（含练习与参考解答），覆盖 **Likert 量表评分**、**信度分析（Reliability，如 Cronbach's $\alpha$ 与 $\omega$）**、**项目分析（Item Analysis）**、**探索性与验证性因子分析（EFA / CFA）**以及**项目反应理论（IRT）**。
    * **延伸体系参考（Michigan 6 门调查方法系列，`C 级`）**：密歇根大学联合马里兰大学 JPSM 开设的 [Survey Data Collection and Analytics](https://www.coursera.org/specializations/data-collection)（涵盖采集模式、问卷、抽样、缺失值、多源数据结合与项目）体系极为完备，但托管于 Coursera，受平台 Course Preview 政策限制仅每门课第 1 模块免费，第 2 模块起须付费订阅或逐门申请 Financial Aid，故仅作课程蓝图参考而非免费主干。

## 社区口碑与选课参考

> 以下整理自官方统计方法社区、发展经济学实证研究指南及定量社科与心理测量学教学反馈，供选读前权衡：

* **常见好评**：
    * 挪威统计局课程与世界银行 DIME 手册均出自常年开展大规模真实社会/经济调查的一线机构，摒弃空洞理论，直接给出可落地的问卷审查与高频质控清单。
    * Anna Brown 的开源教材将信度、因子分析与 IRT 拆解为一步步带解答的 `R` 练习，对想把“测量误差”变成定量模型的学习者帮助很大。
* **常见槽点 / 劝退点**：
    * 属于三项互补资源的专题组合，没有单一高校的统一考核与自动判分平台；其中 Anna Brown 配套数据集下载页（作者个人站）要求填写姓名与电子邮件表单。
    * 测量学进阶部分聚焦心理、教育与社会科学量表测量，不能覆盖物理传感器标定、工业仪器误差或医学影像测量等自然科学硬件场景。
* **同抽屉怎么选**：
    * 完整定位见 [数据采集、测量与抽样导览](./index.md)：入门先看 [数据生成、观测与代表性](./Data-Generation-Scope.md)，抽样估计与方差推导主攻 [Penn State STAT 506](./STAT506-Sampling.md)，本页专攻**问卷设计、田野采集流程与潜变量测量建模**。
    * 若希望用贝叶斯生成框架直接对带测量误差的变量和缺失观测联合建模，衔接 [Statistical Rethinking (2026 Experienced 第 15 章)](../贝叶斯统计/Statistical-Rethinking.md) 与 [缺失数据与多重插补专题 (FIMD)](../数理统计/Missing-Data-FIMD.md)。

## 自学建议与避坑

* **先学调查实操，再按需深入测量建模**：所有涉及问卷调研、用户满意度评估或主观打分数据的读者，都建议先花 1–2 个周末看完挪威统计局的问卷设计模块与世界银行 DIME 手册第 4 章；只有当你确实需要构建多题项潜变量量表、评估信效度或进行 IRT 建模时，再深入精读 Anna Brown 教材。
* **亲自对一份现有问卷做“认知预测试”**：挑一份公开的开源问卷或自己设计的 10 道小问卷，找 2–3 位身边同学用“出声思考（Think-Aloud）”方式试填，记录他们在哪些措辞上停顿或误解，远比死记问卷设计原则更有体感。

## 课程资源

* **Statistics Norway: Questionnaire Development and Testing（UN SDG:Learn 免费课程）**：<https://www.unsdglearn.org/courses/questionnaire-development-and-testing/>
* **World Bank DIME Analytics: *Development Research in Practice* 第 4 章（Acquiring Development Data）**：<https://worldbank.github.io/dime-data-handbook/acquisition.html>
* **Anna Brown: *Psychometrics in Exercises Using R and RStudio*（免费在线教材）**：<https://bookdown.org/annabrown/psychometricsR/>
* **MIT J-PAL 测量与调查设计资源库**：<https://www.povertyactionlab.org/resource/repository-measurement-and-survey-design-resources>
* **体系参考（Coursera 付费/助学金选项，C 级）**：[University of Michigan — Survey Data Collection and Analytics](https://www.coursera.org/specializations/data-collection)
* **站内延伸衔接**：[数据采集、测量与抽样导览](./index.md) ｜ [Penn State STAT 506](./STAT506-Sampling.md) ｜ [Statistical Rethinking](../贝叶斯统计/Statistical-Rethinking.md)
