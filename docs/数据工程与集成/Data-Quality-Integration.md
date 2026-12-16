# 数据质量与数据集成专题（Mannheim IE 670 & MIT Data-Centric AI）

> **内容状态**：`🟡 社区口碑校验` ｜ **自学可行性**：`B 级`（两门课程的讲义、Jupyter Notebook 实战案例与实体解析参考实现均公开，但无校外自动评测平台，且曼海姆课程部分外部数据集压缩包需自行对照核验获取） ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：[UCB Data 100](../数据科学导论/Data100.md)（Python / Pandas / SQL 清洗经验）与基础[机器学习](../机器学习/ISLP.md)；配合 [UCB Data 101](./Data101.md) 同步学习效果更佳
* **语言与工具**：`Python`（`Jupyter Notebook`、`Pandas`、`PyDI` / `Cleanlab` 等开源数据质量与集成工具）
* **课程难度**：🌟🌟🌟
* **预计学时**：25～35 小时（含精读两套课程讲义并复现实体解析与噪声标签审计实验）
* **推荐自学学期**：双主线开源专题组合——**跨源数据集成**采用德国曼海姆大学 [IE 670 Web Data Integration (HWS 2025 归档)](https://www.uni-mannheim.de/dws/teaching/course-details/courses-for-master-candidates/course-archive/hws-2025/ie-670-web-data-integration/) 公开讲义与实体解析 Notebook；**面向 ML 的数据质量审计**采用 MIT [Introduction to Data-Centric AI (dcai.csail.mit.edu)](https://dcai.csail.mit.edu/) 公开讲义与实验
* **核心入口**：[曼海姆大学 IE 670 Web Data Integration](https://www.uni-mannheim.de/dws/teaching/course-details/courses-for-master-candidates/course-archive/hws-2025/ie-670-web-data-integration/) ｜ [MIT Introduction to Data-Centric AI](https://dcai.csail.mit.edu/) ｜ [数据工程、质量与集成导览](./index.md)

## 课程定位与核心内容

在现实的数据工程与建模项目中，两类棘手问题长期被“学 SQL / 学调包 / 学集群工具”掩盖掉：第一类是**跨源数据集成（Data Integration）**——两个数据库里的“张伟”是不是同一个人？不同统计口径与表结构里的收入、商品或机构字段如何自动对齐？多张表 `JOIN` 之后发生冲突或系统性丢人怎么消解？第二类是**面向机器学习的数据质量（Data-Centric AI）**——当训练集里混入 5%–15% 的错误标注、离群噪声、近重复泄露或群体切片偏差时，把模型换成更深的架构毫无意义，系统化地定位并修正数据缺陷才是提升上限的关键。

本专题将德国数据集成教学传统（曼海姆大学 Christian Bizer 团队 `IE 670`）与 MIT 的 `Introduction to Data-Centric AI` 整合在同一入口，确保**数据质量与数据集成**在数据工程抽屉中保持清晰的独立地位，不被工具链教程吞没。

* **核心模块**：
    * **数据剖析与质量评估维度（Data Profiling & Quality）**：系统度量完整性（Completeness）、一致性（Consistency）、唯一性、时效性与口径漂移，构建自动化模式契约与质量检验规则。
    * **模式匹配与数据转换（Schema Matching & Mapping，IE 670）**：处理多源异构表的字段名称、单位、层级与编码不一致，学习基于标签相似度、实例分布与大语言模型辅助的跨源模式映射方法。
    * **实体解析与记录链接（Entity Resolution / Identity Resolution，IE 670）**：针对无统一主键的真实多源表，掌握分块（Blocking，避免 $O(n^2)$ 笛卡尔积爆炸）、多属性相似度计算、分类器/规则匹配与聚类合并全流程（可对照 [UCB Data 101](./Data101.md) 实体解析专题讲义）。
    * **数据融合与冲突消解（Data Fusion，IE 670）**：当多个来源对同一实体的同一属性给出矛盾值时，基于来源可信度投票、时间戳优先与真值发现（Truth Discovery）策略完成融合。
    * **以数据为中心的 AI 质量审计（MIT DCAI）**：利用置信学习（Confident Learning）识别错误标注、检测离群值与分布外样本（OOD）、排查训练/测试近重复泄漏，以及面向弱势切片的数据增强与数据策展（可进一步衔接 [LLM 评测与 Data-Centric AI](../自然语言处理与大模型/LLM-Data-Engineering.md)）。

## 社区口碑与选课参考

> 以下整理自欧洲数据管理课程公开归档、MIT DCAI 开源社区及工业界数据质量实践者的常见反馈，供选读前权衡：

* **常见好评**：
    * 曼海姆大学 `IE 670` 拥有欧洲高校中极为系统的 Web 与企业级数据集成大纲，将“表合并清洗”拆解为模式匹配、分块、实体解析、数据融合四步严谨框架，并公开了基于 `PyDI` 的实体解析参考实现 Notebook。
    * MIT `Data-Centric AI` 讲义紧凑直白、配公开 Jupyter Notebook 练习，能迅速改变学习者“只调模型超参、不查训练集标签质量”的惯性。
* **常见槽点 / 劝退点**：
    * `IE 670` 为高校硕士课程归档，个别外部教学压缩包数据集的校外长期可达性存在波动，无法保证所有历史实验数据一键跑通；同时两项资源均无校外统一自动评测评分。
    * MIT `DCAI` 部分实验依托 `Cleanlab` 等特定工具库演示，学习时应重点吸收背后的不确定性估计与错误定位原理，避免停留在 API 调用。
* **同抽屉怎么选**：
    * 参照 [数据工程、质量与集成导览](./index.md)：数据工程原理主干先看 [UCB Data 101](./Data101.md)，现代 ETL/数仓/编排工程实战看 [Data Engineering Zoomcamp](./DE-Zoomcamp.md)，而本页专攻**多源融合、实体解析与数据质量审计的方法论纵深**。

## 自学建议与避坑

* **亲手做一次小规模实体解析全流程**：挑两份有重叠条目但没有公共 ID 的真实公开清单（如两份高校排名表、电影表或开源商品目录），亲手走通“字段标准化 → 设计 Blocking 键 → 计算编辑距离/余弦相似度 → 训练二分类器判重 → 评估精确率/召回率”五步，对数据集成难度的理解会立刻跃升。
* **在既有机器学习项目上执行一次“只改数据、不改模型”实验**：沿用 MIT `DCAI` 思路，锁定同一个基线模型与超参数，仅通过清洗噪声标签、去重泄露样本和修正异常口径来观察测试集指标变化，并配合 [Veridical Data Science (PCS)](../数据科学导论/VDS-PCS.md) 记录每一次清洗决策的稳定性影响。

## 课程资源

* **德国曼海姆大学 IE 670: Web Data Integration（HWS 2025 公开归档）**：<https://www.uni-mannheim.de/dws/teaching/course-details/courses-for-master-candidates/course-archive/hws-2025/ie-670-web-data-integration/>
* **MIT Introduction to Data-Centric AI（公开课程主页与实验）**：<https://dcai.csail.mit.edu/>
* **同抽屉与关联衔接**：[数据工程、质量与集成导览](./index.md) ｜ [UCB Data 101](./Data101.md) ｜ [Data Engineering Zoomcamp](./DE-Zoomcamp.md) ｜ [LLM 评测与 Data-Centric AI](../自然语言处理与大模型/LLM-Data-Engineering.md)
