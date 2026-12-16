# 数据工程、质量与集成

传统高校课表常把“数据库内核”和“数据分析建模”割裂开来，却很少系统讲授中间最耗费现实精力的环节：如何把来自多个异构数据源、口径冲突、包含重复实体与隐蔽缺失的原始数据，清洗、整合、校验并稳定地送入下游分析与机器学习系统？

本抽屉将**数据准备与质量**、**数据集成**与**数据工程管道**明确并列为三个同等重要的知识支柱，避免“数据工程”退化为单纯堆砌容器、调度器与云平台工具的教程清单。

## 抽屉内的三大知识支柱

| 知识支柱 | 核心研究与工程问题 | 站内对应主力资源 |
| :--- | :--- | :--- |
| **1. 数据准备与数据质量** | 数据剖析（Profiling）、模式契约（Schema Contract）、异常与噪声标签检测、完整性与口径一致性校验 | [UCB Data 101](./Data101.md) · [数据质量与数据集成专题](./Data-Quality-Integration.md)（含 MIT Data-Centric AI）· [求真数据科学 (VDS)](../数据科学导论/VDS-PCS.md) |
| **2. 数据集成与实体解析** | 跨源模式匹配（Schema Matching）、实体解析与记录链接（Entity Resolution / Record Linkage）、数据融合与冲突消解 | [数据质量与数据集成专题](./Data-Quality-Integration.md)（Mannheim IE 670）· [UCB Data 101](./Data101.md) |
| **3. 工程管道与数仓架构** | 高级分析型 SQL、ETL/ELT 建模、数据仓库/湖仓一体（Warehouse / Lakehouse）、编排调度、测试监控与数据血缘 | [UCB Data 101](./Data101.md) · [Data Engineering Zoomcamp](./DE-Zoomcamp.md) |

## 本抽屉课程横评（怎么选？）

| 课程 / 专题（点击查看详情） | 风格侧重 | 语言 / 工具 | 自学评级 | 适合人群 |
| :--- | :--- | :--- | :---: | :--- |
| [UCB Data 101: Data Engineering](./Data101.md) | 高校数据工程原理主干：高级 SQL、查询计划、半结构化数据、实体解析与数据管道 | `SQL` (`PostgreSQL` / `DuckDB`) / `Python` / `MongoDB` | `B 级` | 希望从原理出发系统建立数据工程思维的数据科学学习者 |
| [数据质量与数据集成专题 (IE 670 / MIT DCAI)](./Data-Quality-Integration.md) | 跨源模式匹配、实体解析、数据融合与面向 ML 的数据质量审计（Data-Centric AI） | `Python` / `Jupyter Notebook` | `B 级` | 需要补齐数据质量评估、跨表融合与脏标签治理方法论的读者 |
| [Data Engineering Zoomcamp](./DE-Zoomcamp.md) | 开源工业级数据管道实战（严格区分 2026 归档与 2027 新版大纲） | `Python` / `SQL` / `DuckDB` / `dbt` / `Docker` | `B 级` | 希望亲手搭完现代数据摄取、转换、湖仓与端到端数据工程项目的读者 |

## 推荐修读策略

* **先立原理，再练工业栈**：建议先跟进 [UCB Data 101](./Data101.md) 的公开讲义吃透关系建模、查询执行计划分析、半结构化整合与数据质量契约，再用 [Data Engineering Zoomcamp](./DE-Zoomcamp.md) 亲手搭建一套从摄取、转换到测试部署的现代数据管道。
* **不要让工具淹没数据质量本身**：在搭完 `dbt` / `DuckDB` / 数仓管道后，专门抽出时间精读 [数据质量与数据集成专题](./Data-Quality-Integration.md)，系统练习实体解析与以数据为中心的评估方法，并与 [数据采集、测量与抽样](../数据采集与测量/index.md) 中的代表性问题对照思考。
* **与底层数据库内核和分布式系统的分工**：若希望进一步手写缓冲池、B+ 树索引与事务 MVCC 内核，请前往 [数据库系统](../数据库系统/index.md)；若希望深入现代列式引擎生态或手写 Raft 分布式存储，请前往 [并行与分布式数据系统](../并行与分布式数据系统/index.md)。
