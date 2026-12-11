# Harvard AC 207 / 可复现数据科学与科研软件工程

> **内容状态**：`🟡 社区口碑校验` ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：[Python 数据分析基础](../数据科学导论/Data100.md) 与 [必学工具](../必学工具/index.md)（熟悉 [Git](../必学工具/Git.md) 与 [Python 环境管理](../必学工具/Python环境管理.md)）
* **语言与工具**：`Python`（`uv` / `pytest` / `ruff` / `GitHub Actions` / `Snakemake`）
* **课程难度**：🌟🌟
* **预计学时**：25～35 小时（含精读核心开源手册并将至少一个个人项目完成工程重构）
* **推荐自学学期**：常设开源手册实践专题（对标哈佛数据科学硕士工程课 `AC 207` 的培养目标，以持续维护的免费开源指南 [The Good Research Code Handbook](https://goodresearch.dev/) 与 [The Turing Way](https://book.the-turing-way.org/) 为核心读本）
* **核心入口**：[The Good Research Code Handbook](https://goodresearch.dev/) ｜ [The Turing Way 可复现开源指南](https://book.the-turing-way.org/) ｜ [关联培养方案：Harvard](../培养方案与学科标准/NYU-Columbia-Harvard-Cornell.md)

## 课程定位与核心内容

数据科学和计算科研项目中有一个高频痛点：数据清洗脚本、特征工程、模型训练与出图代码全部堆砌在同一个上千行的 Notebook 中，文件路径写死在本机目录，单元格必须按作者记忆中的隐藏顺序执行，几个月后换一台机器往往连原作者自己都跑不出原结果。本专题对标哈佛大学数据科学硕士核心工程课 `AC 207`（*Systems Development for Computational Science*）的训练目标，并整合两套备受认可的免费开源实践指南 [The Good Research Code Handbook](https://goodresearch.dev/) 与 [The Turing Way](https://book.the-turing-way.org/)。

这套路线不堆砌重型企业开发框架，而是用低摩擦、贴合 `Python` 数据栈的实用规范，帮助学习者把探索性分析脚本平稳重构为结构清晰、依赖锁定、经过自动化测试且他人可一键复现的开源或科研代码库。

* **核心模块**：
    * **项目目录组织与可安装本地包**：合理隔离原始只读数据、中间处理结果、可复用逻辑（`src/`）与薄探索层（`notebooks/`），通过 `pyproject.toml` 将核心函数封装为可安装 Python 包，消除混乱的相对路径拼接与跨文件夹拷贝粘贴。
    * **环境锁定与计算可复现性**：结合 `uv` 锁文件固定 Python 及全部第三方包精确版本，按需引入 [Docker](../必学工具/Docker.md) 容器与显式随机种子管理，避免“在我电脑上能跑”的跨平台复现灾难。
    * **面向数据清洗管道的单元测试与 Schema 断言**：学习用 `pytest` 为数据转换、聚合与特征函数编写边界测试（覆盖缺失值、空表、异常类型与重复主键），并在关键节点加入数据 Schema 契约检查，提早拦截静默脏数据错误。
    * **静态规范检查与自动化 CI 流水线**：配置 `ruff` 自动执行格式化与代码缺陷扫描，借助 `pre-commit` 与 `GitHub Actions` 在每次代码提交时自动触发测试与检查。
    * **工作流编排与开放文档习惯**：使用 `Makefile` 或 `Snakemake` 声明“原始数据 → 清洗特征 → 训练评估 → 图表输出”的依赖关系，搭配规范的 `README`、数据口径说明与实验记录实现一键重跑。

## 社区口碑与选课参考

> 以下整理自公开社区（Reddit `r/datascience`、科研计算社区、GitHub 等）学习者的常见反馈，供选课前权衡：

* **常见好评**：
    * 直击数据科学和学术研究中最普遍的“混乱 Notebook 无法复现”问题，[The Good Research Code Handbook](https://goodresearch.dev/) 行文紧凑实用，聚焦目录架构、环境锁定、数据验证与测试，落地门槛低。
    * [The Turing Way](https://book.the-turing-way.org/) 覆盖面系统，从可复现计算、版本控制到协作规范和伦理均有清晰指南，适合作为长期随查随用的参考手册。
* **常见槽点 / 劝退点**：
    * 更偏工程实践手册合集而非配备固定课堂录像和自动评测的单一高校课程，如果只看不练、不结合真实项目动手改造，很难真正内化为开发习惯。
    * *The Turing Way* 篇幅庞大，初次接触若试图从头逐章通读，容易分散掉近期最紧迫的编码改造注意力。
* **同抽屉怎么选**：
    * 两门软件工程课的完整对比与搭配策略请参阅 [软件工程导览](./index.md)。
    * 如果你的直接目标是把日常分析脚本、课程大作业或科研仓库升级为规范可复现的 `Python` 工程，优先修读本专题；如果希望在此基础上系统训练通用软件构造理论、形式化规格说明、不可变抽象与并发安全，再进一步修读同抽屉的 [MIT 6.031 (现 6.102)](./MIT6031.md)。

## 自学建议与避坑

* **先精读 *Good Research Code*，再把 *The Turing Way* 当工具书**：建议花一个周末先把篇幅精练的 [The Good Research Code Handbook](https://goodresearch.dev/) 从头读完建立骨架；遇到容器化、开源协作或数据归档细分问题时，再检索翻阅 [The Turing Way](https://book.the-turing-way.org/) 对应章节。
* **找一份自己的真实旧项目边改代码边落地**：选一份做过的数据分析、Kaggle 或课程实验仓库，按四步做一次彻底重构：整理标准目录并添加 `pyproject.toml` → 把清洗和特征逻辑从 Notebook 抽离进 `src/` → 补齐 5～10 条核心 `pytest` 与数据断言 → 加上 `uv` 锁文件与一份基础 `GitHub Actions` 测试流程。
* **平衡探索效率与工程规范**：数据探索初期仍适合在 Jupyter Notebook 中快速画图和验证假设；正确的节奏是“探索在 Notebook，逻辑稳定后立刻沉淀进带测试的 `.py` 模块”，避免在尚未看清数据特征前就过度搭建复杂脚手架。

## 课程资源

* **The Good Research Code Handbook（免费开源科研代码工程手册）**：<https://goodresearch.dev/>
* **The Turing Way（可复现数据科学开源指南）**：<https://book.the-turing-way.org/>
* **站内配套工具参考**：[必学工具](../必学工具/index.md) ｜ [机器学习系统 (FSDL)](../机器学习系统/FSDL.md)
