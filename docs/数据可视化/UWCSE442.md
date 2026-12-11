# UW CSE 442: Data Visualization

> **内容状态**：`🟡 社区口碑校验` ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：编程基础（如 [UCB CS61A](../编程入门/CS61A.md) 或 [Harvard CS50P](../编程入门/CS50P.md)）、基础表格数据处理与统计常识（如 [UCB Data 100](../数据科学导论/Data100.md)）
* **语言与工具**：`Python`（`Altair` / `Vega-Lite`）、`JavaScript`（`Observable` / `D3.js`）
* **课程难度**：🌟🌟🌟
* **预计学时**：45～60 小时（含阅读讲义、完成交互式笔记本练习与可视化设计项目）
* **推荐自学学期**：以 [UW CSE 442 课程官网](https://courses.cs.washington.edu/courses/cse442/) 公开的近届学期资料配合 [UW Visualization Curriculum](https://idl.uw.edu/visualization-curriculum/) 交互讲义为准（官网提供完整课件与作业说明，Interactive Data Lab 提供的 `Altair / Vega-Lite` 教程常年免费开放）
* **核心入口**：[UW CSE 442 课程官网](https://courses.cs.washington.edu/courses/cse442/) ｜ [UW Visualization Curriculum 交互教程](https://idl.uw.edu/visualization-curriculum/)

## 课程定位与核心内容

在数据科学分析流程里，画图经常被误解成“调好配色、把默认折线图或饼图贴进汇报文档”。华盛顿大学计算机系的 `CSE 442` 由 `D3.js`、`Vega-Lite` 与 `Altair` 的共同作者 Jeffrey Heer 等人建设，它不以零散软件参数为纲，而是从人类视觉感知机制与图形语法出发，解释为什么某些图表一眼可读、另一些图表却容易引起误判。

课程将理论原则与声明式可视化工具紧密结合：前半程用 `Vega-Lite` / `Altair` 梳理数据变量到位置、长度、色彩、面积等视觉通道的映射逻辑，后半程进入多视图交互、空间与网络数据可视化以及统计不确定性的诚实呈现，帮助学习者把可视化从单纯的静态结果展示变成辅助探索和验证假设的分析界面。

* **核心模块**：
    * **视觉编码与图形语法（Visual Encoding & Grammar of Graphics）**：区分定量、有序与名义三类数据类型，对照 Cleveland & McGill 的感知精度排序选择合适视觉通道，使用 `Vega-Lite` / `Altair` 声明式语法组装可复用的统计图形。
    * **探索性数据分析与设计评审（EDA & Critique）**：围绕真实公开数据集练习提出分析问题、排查分布偏态与异常值，并按有效性（Effectiveness）和表达力（Expressiveness）两项准则审查现有图表的设计缺陷。
    * **色彩理论、地图与网络可视化**：掌握定性、顺序与发散色板的适用场景及色盲友好约束，学习地理投影、分级统计地图（Choropleth）中容易出现的面积误导问题，以及节点-连边图与邻接矩阵的网络展示方式。
    * **交互设计与多视图联动（Interaction & Linked Views）**：实现刷选（Brushing）、联动高亮（Linking）、动态过滤与细节按需展开，在多维数据中支持用户自主切换视角而不造成界面过载。
    * **不确定性可视化与项目实践**：用误差区间、分布梯度图与假想结果图（HOPs）呈现抽样误差和预测波动，并在课程项目中完成从清洗数据、构建交互原型到发布说明的完整流程。

## 社区口碑与选课参考

> 以下整理自公开社区（Reddit `r/udub`、数据可视化学习社区等）自学者的常见反馈，供选课前权衡：

* **常见好评**：
    * 在 `r/udub` 讨论中评价稳健，不少学生认为课程从视觉感知心理学、图形编码与设计评审切入，跳出了枯燥的后端编码套路，所学的图表设计原则对日常数据分析和汇报非常实用。
    * 配套的 [UW Visualization Curriculum](https://idl.uw.edu/visualization-curriculum/) 交互式讲义质量高、结构清晰，使用 `Python` 的 `Altair` 或浏览器端 `Vega-Lite` 就能低门槛上手声明式可视化。
* **常见槽点 / 劝退点**：
    * 整体偏交互式 Web 与 `Vega-Lite` / `D3.js` 体系，对于学术论文、静态统计报告中的精细排版和出版级图表规范着墨较少，建议配合同抽屉的 [统计图形与图形语法](./Statistical-Graphics.md) 互补阅读。
    * 校外自学者缺少课堂内的同伴设计评审（Critique）环节，若只照着教程跑通代码而不主动批判改造旧图，容易错过课程最核心的设计思维训练。
* **同抽屉怎么选**：
    * 完整对比请参阅 [数据可视化导览](./index.md)。
    * 如果你的主要诉求是系统建立视觉感知原理，并用 `Python (Altair)` 或 `Vega-Lite` 做出可交互的数据探索图表，优先选本课。
    * 如果平时以静态统计报告、回归残差诊断图和科研论文配图为主，先读 [统计图形与图形语法](./Statistical-Graphics.md) 更直接。
    * 如果希望进一步投入面向公众的 Web 交互叙事（Scrollytelling）与设计工作室式项目实践，可对照 [MIT 6.C85 / 6.859](./MIT6859.md)，两门交互可视化课通常二选一即可。

## 自学建议与避坑

* **用 `Visualization Curriculum` 作为动手主线**：先按 [UW CSE 442 官网](https://courses.cs.washington.edu/courses/cse442/) 顺序浏览对应讲次的幻灯片掌握视觉原理，再打开 [Visualization Curriculum](https://idl.uw.edu/visualization-curriculum/) 的 `Altair`（Python 版）逐章手敲代码，不必一开始就陷入 `D3.js` 底层 DOM 操作细节。
* **刻意补齐“图表审计”练习**：因为自学没有课堂互评，每学完两章后可以找 2～3 张新闻媒体、行业报告或自己以前做过的图表，列出它在坐标轴截断、配色映射、遮挡重叠或缺失不确定性表达上的问题，再动手重构一版对比效果。
* **把多视图联动应用到自己的分析课题**：选一份包含时间、类别和多个数值指标的真实数据集（如城市交通或公共财政数据），亲手实现一个包含“总览折线图 + 联动筛选柱状图 + 详情散点图”的交互看板，检验对声明式交互语法的掌握程度。

## 课程资源

* **UW CSE 442 课程官网与公开讲义**：<https://courses.cs.washington.edu/courses/cse442/>
* **UW Interactive Data Lab: Visualization Curriculum（Altair / Vega-Lite 交互教程）**：<https://idl.uw.edu/visualization-curriculum/>
* **同抽屉配套参考**：[数据可视化导览](./index.md) ｜ [统计图形与图形语法](./Statistical-Graphics.md)
