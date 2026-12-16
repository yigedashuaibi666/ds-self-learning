# 现代大规模数据与 AI 计算栈 (DuckDB / Polars / Spark / Ray)

> **内容状态**：`🟡 社区口碑校验` ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：[数据库系统基础](../数据工程与集成/Data101.md)（或 [UCB CS186](../数据库系统/CS186.md)）、[数据科学导论](../数据科学导论/Data100.md) 与 [软件工程基础](../软件工程/Data-SWE-Reproducibility.md)
* **语言与工具**：`DuckDB` / `Polars` / `Apache Arrow` / `Parquet` / `PySpark` / `Ray`
* **课程难度**：🌟🌟🌟
* **预计学时**：40～55 小时（含精读核心官方文档架构篇与完成单机百 GB 到分布式基准实验）
* **推荐自学学期**：常设官方文档驱动专题（基于 [DuckDB](https://duckdb.org/docs/)、[Polars](https://docs.pola.rs/)、[Apache Spark](https://spark.apache.org/) 与 [Ray](https://docs.ray.io/) 最新官方指南与架构文档持续跟进）
* **核心入口**：[DuckDB 官方文档](https://duckdb.org/docs/) ｜ [Polars User Guide](https://docs.pola.rs/) ｜ [Apache Spark 官网](https://spark.apache.org/) ｜ [Ray 官方文档](https://docs.ray.io/)

## 课程定位与核心内容

十年前接触大数据往往意味着在虚拟机里手工折腾初代 Hadoop 与冗长的 XML 集群配置；但在大容量内存、高速 NVMe 固态硬盘和现代向量化列式引擎普及的当下，数据工程的默认选型已经明显改变：绝大多数几十 GB 至百 GB 级的分析任务在单机即可高效完成，盲目搭建分布式集群反而会付出不必要的网络 Shuffle、序列化与运维代价。

本专题围绕当代数据与 AI 基础设施的通用底座——**列式磁盘格式（`Parquet`）+ 跨语言零拷贝列式内存格式（`Apache Arrow`）**——梳理从单机高性能分析到真正超出单机边界后的分布式批处理与 AI 计算调度，帮助学习者建立清晰的规模边界与工具选型判断。

* **核心模块**：
    * **列式存储与零拷贝内存底座（Parquet & Apache Arrow）**：理解行式存储与列式存储在聚合查询上的 I/O 差异、压缩编码、谓词下推（Predicate Pushdown）与分区裁剪，掌握 `Apache Arrow` 如何让 `DuckDB`、`Polars`、`PySpark` 与深度学习框架低开销共享内存列块。
    * **嵌入式向量化分析引擎（DuckDB）**：上手零运维的进程内 OLAP 引擎，使用标准分析型 `SQL` 直接查询本地或对象存储上的上亿行 `Parquet` / `CSV` / `JSON` 文件，理解向量化执行、外存溢写（Out-of-Core Execution）与低延迟分析的优势边界。
    * **多线程与惰性求值数据框（Polars）**：对比传统 `Pandas` 单线程急切执行的内存与速度瓶颈，学习 `Polars` 的表达式 API（Expressions）与惰性查询计划优化（LazyFrame），体会查询优化器自动下推过滤条件并多核并行执行的效果。
    * **TB/PB 级分布式批处理（Apache Spark / PySpark）**：梳理单机内存和磁盘真正触及上限时的分布式执行模型，包括 Driver/Executor 架构、DAG 任务调度、宽窄依赖与 Shuffle 网络开销、数据倾斜（Data Skew）定位及大规模 Parquet 分区表治理。
    * **分布式数据预处理与 AI 计算调度（Ray）**：了解伯克利开源框架 `Ray` 的 Task 与 Actor 分布式抽象，掌握 `Ray Data` 与 `Ray Train` 如何在多机多卡（CPU + GPU 异构）环境下衔接大规模语料清洗、分布式模型训练与批量推理。

## 社区口碑与选课参考

> 以下整理自公开社区（Reddit `r/dataengineering`、`r/datascience`、Hacker News 等）工程实践者的常见反馈，供选课前权衡：

* **常见好评**：
    * 避开了过时的初代 Hadoop 运维配置，直切当下工业界高频使用的 Arrow / Parquet 列式内存生态，能清晰区分“单机百 GB 留在 DuckDB / Polars 最快”与“真正进入 TB 级或大规模异构训练再引入 Spark / Ray”的选型边界。
    * 四个主流开源项目的官方文档均附带清晰的架构说明与可运行示例，迁移到实际数据分析与工程管道的成本较低。
* **常见槽点 / 劝退点**：
    * 并非单一高校的标准化课程，缺少成体系的作业题单与自动评测平台，需要自学者自行设计基准对比实验。
    * 现代数据与 AI 工具链版本迭代较快，如果尚未打牢 SQL 与关系数据库底层原理，单纯追逐新框架 API 容易陷入“工具更新疲劳”。
* **同抽屉怎么选**：
    * 完整路线分流请参阅 [并行与分布式数据系统导览](./index.md)。
    * 如果你的工作与学习以大规模数据清洗、特征工程、分析管道或 AI 训练预处理为主，优先修读本专题；如果想深入理解分布式共识算法（Raft）、故障恢复与一致性模型内核，再结合或进阶修读同抽屉的 [MIT 6.5840 (原 6.824)](./MIT65840.md)。

## 自学建议与避坑

* **先打牢 SQL 与数据库基础，再切换现代引擎**：如果对查询计划、哈希连接、索引与列裁剪缺乏基本概念，学 `DuckDB`、`Polars` 或 `Spark` 时往往只能机械套用语法模板。建议先完成 [UCB Data 101](../数据工程与集成/Data101.md) 或 [UCB CS186](../数据库系统/CS186.md) 的核心模块，再进入本专题会顺畅很多。
* **用一份真实的大规模 Parquet 数据做横向基准实验**：下载数 GB 至数十 GB 的公开表格数据集（例如多年份 NYC Taxi Trip Parquet 文件），设计同一套多表连接、分组窗口聚合与过滤任务，分别用 `Pandas`、`DuckDB`、`Polars` 和本地 `PySpark` 实测执行耗时与峰值内存，亲手建立对“单机边界”的量化直觉。
* **按需分层推进，避免贪多求全**：不要试图一周内把四个框架的全部高级特性都背下来。建议按“Parquet / Arrow 概念 → `DuckDB` + `Polars` 作为单机主力 → 遇大规模离线数仓选学 `PySpark` / 遇多机 AI 训练与语料流水线选学 `Ray`”的顺序按需展开，后续亦可衔接 [机器学习系统](../机器学习系统/index.md) 与 [LLM 数据工程](../自然语言处理与大模型/LLM-Data-Engineering.md)。

## 课程资源

* **DuckDB 官方文档与架构解析**：<https://duckdb.org/docs/>
* **Polars User Guide**：<https://docs.pola.rs/>
* **Apache Spark 官方文档与主页**：<https://spark.apache.org/>
* **Ray 分布式计算与 AI 引擎官方文档**：<https://docs.ray.io/>
