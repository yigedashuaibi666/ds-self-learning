# LLM 评测、RAG 与 Data-Centric AI 实战

> **内容状态**：`🟡 社区口碑校验` ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：[数理统计](../数理统计/MIT18650.md)（抽样分布与置信区间）、[现代大规模数据系统](../并行与分布式数据系统/Modern-Data-Systems.md)、[信息检索基础](../数据挖掘与信息检索/CS276.md)与 [自然语言处理基础](./CS224N.md)
* **语言与工具**：`Python / DuckDB`、混合向量检索与自动化评测（Evals）工具链
* **课程难度**：🌟🌟🌟
* **预计学时**：35～50 小时
* **推荐自学学期**：持续滚动更新的公开专题路线（整合 UC Berkeley RDI `CS 294 / 194` LLM Agents 公开课、Hamel Husain LLM Evals 实战专栏与 Chip Huyen AI Engineering 工程笔记）
* **核心入口**：[UCB RDI LLM Agents 公开课](https://rdi.berkeley.edu/llm-agents/) ｜ [Hamel Husain LLM Evals](https://hamel.dev/blog/posts/evals/) ｜ [Mastering LLMs 笔记](https://hamel.dev/blog/posts/mastering-llms/) ｜ [Chip Huyen 专栏](https://huyenchip.com/)

## 课程定位与核心内容

当基础语言模型 API 与开源权重趋于普及后，决定大模型应用真实上线质量的关键，往往不再是重新微调参数结构，而是回归到数据科学最核心的三件事：高质量的非结构化语料治理（Data-Centric AI）、可靠的检索增强管线（RAG），以及基于统计抽样和系统化错误分析的自动化评测（Evals）。

这一方向尚未沉淀为传统高校单一固定的教科书课程，因此本页整合了学界与工业界口碑最扎实的几套一线公开资料——以 UC Berkeley RDI 开设的 `CS 294 / 194`（Large Language Model Agents）把握系统与智能体演进，以 Hamel Husain 的评测实战指南建立严谨的 Evals 工作流，再配合 Chip Huyen 的 AI Engineering 工程专栏梳理生产架构权衡。

* **核心模块**：
    * **非结构化语料治理与 Data-Centric AI**：面向多源文档与多模态语料的清洗、文档切分（Chunking）、元数据抽取、近似去重与合成数据偏差审计，利用 `Python` 与 `DuckDB` 构建可追溯的数据处理管线。
    * **混合检索与 RAG 系统工程**：结合传统词法检索（BM25）与稠密向量近似近邻索引（HNSW / LSH）搭建混合检索及重排（Reranking）链路，拆分衡量检索阶段召回指标与生成阶段忠实度；检索与排序底层建议搭配 [Stanford CS276](../数据挖掘与信息检索/CS276.md) 巩固。
    * **统计学驱动的 LLM Evals 与错误分析**：从真实线上日志出发执行人工错误分类（Error Analysis），构建分层评测集；区分确定性代码断言与 LLM-as-a-Judge 评测器，利用与人工标注的一致率校准评审偏差，并结合成对比较（如 Bradley-Terry 模型）与置信区间量化版本差异。
    * **LLM Agents 架构与失败诊断**：跟踪 UC Berkeley RDI `CS 294 / 194` 公开专题，学习工具调用、任务规划、记忆读写与多步推理系统的设计模式，以及端到端轨迹追踪、级联错误排查和安全护栏机制。

## 社区口碑与选课参考

> 以下整理自 Hacker News、Reddit `r/LocalLLaMA`、`r/mlops` 与工业界数据科学实践社区的常见反馈，供选课前权衡：

* **常见好评**：
    * 聚焦大模型应用落地中最容易被忽略却最决定成败的工程环节——数据策展、检索质量诊断、自动化评测与 Agent 失败分析，实践针对性很强。
    * Hamel Husain 与 Chip Huyen 的一手技术文章长期以清晰案例和克制务实的方法论著称，搭配 UC Berkeley RDI 公开课能较好兼顾研究前沿与工程落地。
* **常见槽点 / 劝退点**：
    * 该领域工程实践迭代很快，本页并非传统高校单一固定课程，没有统一的课后自动评测题库，需要学习者持续跟踪一手工程博客并结合真实项目消化。
    * 如果跳过传统信息检索与统计学基础、只追逐各类新出的编排框架与工具包装，很容易陷入浅层试错，基础不稳时很难定位检索漏召或评测方差过大的根因。
* **同抽屉怎么选**：
    * 参照 [自然语言处理与大模型抽屉导览](./index.md)：如果你的岗位或项目重心在大模型应用落地、知识库检索问答、语料治理与质量评测，本专题比从零写预训练算子更贴近日常需求。
    * 如果尚未掌握 Transformer、微调与对齐的基本概念，建议先补修 [Stanford CS224N](./CS224N.md)；如果目标是深入预训练系统底层、Triton 核函数与大规模并行训练，则主攻 [Stanford CS336](./CS336.md)。

## 自学建议与避坑

* **坚持“先看真实数据做错误分析，再设计评测指标”**：Hamel Husain 实战经验中最常提醒的一点，是不要一上来就迷信泛化的 1～5 分通用打分模板。动手搭建一个最小 RAG 或 Agent 原型后，先人工逐条阅读 50～100 条真实失败记录并归类故障模式，再据此写出具体的二元通过/失败断言和经人工校准的 LLM 评判器。
* **把检索层与生成层拆开归因，补牢检索根基**：排查 RAG 幻觉或答非所问时，务必先独立评估检索召回（Recall@K / MRR）是否把正确依据送进了上下文，再去调提示词或换模型；如需系统理解倒排索引、BM25 与学习排序底层，请同步参考 [Stanford CS276](../数据挖掘与信息检索/CS276.md)。
* **抓稳统计学与生产运维等长效基本功**：具体 Agent 编排库和向量数据库接口更新很快，但抽样误差、显著性检验（见 [A/B Testing](../因果推断与实验设计/AB-Testing.md)）和线上监控回滚原则（见 [Stanford CS329S](../机器学习系统/CS329S.md)）长期有效，应优先吃透这些跨工具的底层能力。

## 课程资源

* **UCB CS 294 / 194: Large Language Model Agents（伯克利 RDI 公开课）**：<https://rdi.berkeley.edu/llm-agents/>
* **Hamel Husain: LLM Evals 实战指南**：<https://hamel.dev/blog/posts/evals/>
* **Hamel Husain: Mastering LLMs 公开课程资料与笔记**：<https://hamel.dev/blog/posts/mastering-llms/>
* **Chip Huyen 个人主页与 AI Engineering 专栏**：<https://huyenchip.com/>
* **关联底层与系统延伸**：[Stanford CS276：信息检索与搜索引擎](../数据挖掘与信息检索/CS276.md) ｜ [Stanford CS329S：机器学习系统设计](../机器学习系统/CS329S.md)
