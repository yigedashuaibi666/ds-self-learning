# DS 自学指南（Data Science Self-Learning Guide）

> [!NOTE]
> **写在最前面（项目说明与内容状态）**  
> 本项目的知识框架、全球名校培养方案对照与课程卡片均采用透明的三级成熟度标注：`⚪ 索引卡片 → 🟡 社区口碑校验 → 🟢 作者亲测精修`。当前全站 **88 门课程与专题卡片**均已核验一手官方入口与公开社区评价（`🟡 社区口碑校验`）；作为一名仍在求学路上的数据科学学习者，后续会在亲身修读与实践中逐步升级为 `🟢 作者亲测精修`。迭代计划与写作规范见 [ROADMAP.md](ROADMAP.md) 与 [MAINTAINING/STYLE_GUIDE.md](MAINTAINING/STYLE_GUIDE.md)，欢迎通过 Issue / PR 批评指正或共建！

一份致敬 [《CS 自学指南》(csdiy.wiki)](https://csdiy.wiki/) 的开源 **数据科学（Data Science）科班自学词典与学习路线参考**。  
全站采用 **MkDocs + Material for MkDocs** 构建，按顶部五大功能区（`首页`｜`名校培养方案`｜`核心课程`｜`领域数据科学`｜`工具与书单`）组织，涵盖 **24 个核心学科抽屉**、**6 大领域数据科学子方向**、**8 篇必学工具指南**，并附带 **全球 29 所高校培养方案对照与 6 份权威学科白皮书原件**。

---

## 一、 核心导览（直接点击阅读）

| 文档 | 内容简介 |
| :--- | :--- |
| **[前言](docs/index.md)** | 建站缘起、设计取向与快速上手入口 |
| **[如何使用这本书](docs/如何使用这本书.md)** | 难度与学时说明、三级成熟度标签、先修指针查词典法与不同背景自学者起步路径 |
| **[一个仅供参考的 DS 学习规划](docs/DS学习规划.md)** | 学科定位思辨、最小共识基础、四组代表院校培养路径（含可点击 Mermaid 依赖图）与 AI 时代学习分界 |
| **[好书推荐](docs/好书推荐.md)** | 10 大主题近 40 本经典教材与开源参考读本（标明官方免费全书与配套资源直链） |

---

## 二、 全球 29 校培养方案与原版白皮书 PDF（GitHub 直开）

> **提示**：以下 PDF 均为国际权威机构的开放获取（Open Access）原件，在 GitHub 网页中**直接点击即可在线预览或下载**；完整 82 个高校官方网址与开源教材直链见 **[29 校官方链接与原版文献总表](docs/培养方案与学科标准/官方链接与文献原件.md)**。

### 1. 原版文献 PDF 一键直开（6 份）

| 原版 PDF（点击直接预览 / 下载） | 年份 / 机构或作者 | 核心价值 |
| :--- | :--- | :--- |
| **[ACM 2021 本科数据科学课程能力标准全文](docs/培养方案与学科标准/pdfs/ACM_2021_Computing_Competencies_Undergraduate_Data_Science_Curricula.pdf)** | 2021 · ACM Data Science Task Force | 计算机学会官方本科 DS 课程能力框架（含 11 大计算知识域与能力分级） |
| **[ASA / PCMI 2017 本科 DS 课程指南（期刊正式版）](docs/培养方案与学科标准/pdfs/ASA_PCMI_2017_Curriculum_Guidelines_Undergraduate_Data_Science.pdf)** | 2017 · De Veaux 等 25 位学者 | 统计与数学教育界本科 DS 课程改革指南（*Annual Review* 16 页正式版） |
| **[ASA / PCMI 课程指南（含 10 门核心课大纲附录，26 页）](docs/培养方案与学科标准/pdfs/DeVeaux_et_al_PCMI_Guidelines_arXiv_1801.06814.pdf)** | 2018 · De Veaux et al. (`arXiv:1801.06814`) | 第 17–26 页完整收录“10 门一体化新型数据科学核心课”详细大纲 |
| **[Data Science at the Singularity](docs/培养方案与学科标准/pdfs/Donoho_2024_Data_Science_at_the_Singularity_arXiv_2310.00865.pdf)** | 2024 · David Donoho (Stanford) | 《数据科学 50 年》续篇：无摩擦可复现性如何重塑现代经验研究与 AI 进展 |
| **[Veridical Data Science (PCS 框架)](docs/培养方案与学科标准/pdfs/BinYu_Kumbier_2020_Veridical_Data_Science_PCS_arXiv_1901.08152.pdf)** | 2020 · 郁彬 (Bin Yu) & Karl Kumbier | *PNAS* 经典全文：系统提出求真数据科学的 PCS（可预测性、可计算性、稳定性）审计框架 |
| **[Generative AI in Programming Education (Dagstuhl 25311)](docs/培养方案与学科标准/pdfs/Dagstuhl_25311_2026_Generative_AI_in_Programming_Education.pdf)** | 2026 · Schloss Dagstuhl 峰会 | 国际计算教育界关于生成式 AI 时代重构编程与 DS 教学的研讨报告 |

### 2. 全球 29 校培养方案与白皮书导读

* **全景总览**：[全球 29 校培养方案与五大流派横向对比总览](docs/培养方案与学科标准/总览与对比.md) ｜ [82 个官方入口链接与原版文献库](docs/培养方案与学科标准/官方链接与文献原件.md)
* **北美 11 校**：[UC Berkeley (CDSS)](docs/培养方案与学科标准/UC-Berkeley.md) · [Stanford (B.S. & B.A.)](docs/培养方案与学科标准/Stanford.md) · [MIT (6-14 & IDSS)](docs/培养方案与学科标准/MIT.md) · [CMU (StatML)](docs/培养方案与学科标准/CMU.md) · [NYU / Columbia / Harvard / Cornell](docs/培养方案与学科标准/NYU-Columbia-Harvard-Cornell.md) · [UMich / UW / Waterloo](docs/培养方案与学科标准/UMich-UW-Waterloo.md)
* **欧亚 10 校**：[ETH Zürich & EPFL](docs/培养方案与学科标准/ETH-EPFL.md) · [英国名校 (Oxford / Imperial / UCL / LSE / Edinburgh)](docs/培养方案与学科标准/UK-Top-Universities.md) · [亚洲名校 (NUS / HKUST / HKU)](docs/培养方案与学科标准/Asia-NUS-HKUST-HKU.md)
* **中国大陆 8 校**：[北京大学](docs/培养方案与学科标准/PKU.md) · [复旦大学 (2+X)](docs/培养方案与学科标准/Fudan.md) · [中国人民大学](docs/培养方案与学科标准/RUC.md) · [清华大学 & 中科大](docs/培养方案与学科标准/Tsinghua-USTC.md) · [浙大 / 上交 / 南大 (含国内八校对比)](docs/培养方案与学科标准/ZJU-SJTU-NJU.md)
* **国际标准与前沿**：[ACM 2021](docs/培养方案与学科标准/ACM-2021.md) · [NASEM & ASA-PCMI](docs/培养方案与学科标准/NASEM-ASA-PCMI.md) · [Donoho 与学科边界大讨论](docs/培养方案与学科标准/Donoho-Foundations.md) · [全球教育研讨会与 AI 时代新趋势](docs/培养方案与学科标准/Global-Symposia-AI-Era.md)

---

## 三、 全部学科抽屉、六大领域方向与 96 篇课程 / 工具直达索引

每个学科抽屉与领域板块均配有独立的**选课横评导览页（`index.md`）**；在 GitHub 中可直接点击任意卡片查看其**先修链接、技术栈、难度与学时、推荐自学学期、社区口碑（优缺点并陈）与一手官网入口**：

### 1. 24 个核心学科抽屉与必学工具（72 门核心课程 + 8 篇必学工具）

| 学科抽屉（点击看横评导览） | 收录课程 / 工具卡片（点击直达） |
| :--- | :--- |
| **[必学工具](docs/必学工具/index.md)** | [检索与网络](docs/必学工具/检索与网络.md) · [Shell 命令行](docs/必学工具/Shell.md) · [Git & GitHub](docs/必学工具/Git.md) · [Python 环境管理 (uv & Conda)](docs/必学工具/Python环境管理.md) · [Jupyter & VS Code](docs/必学工具/Jupyter与VSCode.md) · [Markdown / Quarto / LaTeX](docs/必学工具/文档与排版.md) · [Docker 基础](docs/必学工具/Docker.md) · [AI 辅助工作流](docs/必学工具/AI辅助工作流.md) |
| **[数学基础](docs/数学基础/index.md)** | [MIT 18.01/18.02 Calculus](docs/数学基础/MIT-Calculus.md) · [MIT 18.06 Linear Algebra](docs/数学基础/MIT1806.md) · [Mathematics for Machine Learning (MML)](docs/数学基础/MML.md) |
| **[概率论](docs/概率论/index.md)** | [Harvard Stat 110](docs/概率论/Stat110.md) · [UCB Data 140](docs/概率论/Data140.md) · [Stanford CS109](docs/概率论/CS109.md) |
| **[数理统计](docs/数理统计/index.md)** | [MIT 18.650](docs/数理统计/MIT18650.md) · [UCB Stat 135](docs/数理统计/Stat135.md) · [CMU 36-350 / PKU 统计计算](docs/数理统计/Statistical-Computing.md) |
| **[最优化与运筹](docs/最优化与运筹/index.md)** | [MIT 15.053 / Stanford MS&E 111](docs/最优化与运筹/MSE111-15053.md) · [Stanford EE364A 凸优化](docs/最优化与运筹/EE364A.md) · [PKU 最优化方法 (文再文团队)](docs/最优化与运筹/PKU-Optimization.md) |
| **[数学进阶](docs/数学进阶/index.md)** | [MIT 18.065 矩阵方法](docs/数学进阶/MIT18065.md) · [UCB CS70](docs/数学进阶/CS70.md) · [MIT 18.330 / 数值线代](docs/数学进阶/Numerical-Analysis.md) · [随机过程与信息论](docs/数学进阶/Stochastic-Information.md) |
| **[编程入门](docs/编程入门/index.md)** | [Harvard CS50P](docs/编程入门/CS50P.md) · [UCB CS61A](docs/编程入门/CS61A.md) · [MIT Missing Semester](docs/编程入门/Missing-Semester.md) |
| **[数据科学导论](docs/数据科学导论/index.md)** | [UCB Data 8](docs/数据科学导论/Data8.md) · [UCB Data 100](docs/数据科学导论/Data100.md) · [CMU 15-388](docs/数据科学导论/CMU-PracticalDS.md) |
| **[数据结构与算法](docs/数据结构与算法/index.md)** | [UCB CS61B](docs/数据结构与算法/CS61B.md) · [Princeton Algorithms I & II](docs/数据结构与算法/Princeton-Algo.md) · [UCB CS170 / 海量数据算法](docs/数据结构与算法/CS170-BigDataAlgo.md) |
| **[软件工程](docs/软件工程/index.md)** | [MIT 6.031](docs/软件工程/MIT6031.md) · [Harvard AC 207 / 可复现 DS 工程](docs/软件工程/Data-SWE-Reproducibility.md) |
| **[数据库系统](docs/数据库系统/index.md)** | [UCB Data 101 数据工程](docs/数据库系统/Data101.md) · [UCB CS186](docs/数据库系统/CS186.md) · [CMU 15-445](docs/数据库系统/CMU15445.md) |
| **[并行与分布式数据系统](docs/并行与分布式数据系统/index.md)** | [MIT 6.5840 分布式系统](docs/并行与分布式数据系统/MIT65840.md) · [现代大规模数据栈 (DuckDB / Polars / Spark / Ray)](docs/并行与分布式数据系统/Modern-Data-Systems.md) |
| **[数据可视化](docs/数据可视化/index.md)** | [UW CSE 442](docs/数据可视化/UWCSE442.md) · [MIT 6.C85 / 6.859](docs/数据可视化/MIT6859.md) · [统计图形与图形语法](docs/数据可视化/Statistical-Graphics.md) |
| **[回归与统计建模](docs/回归与统计建模/index.md)** | [Stanford STATS 191](docs/回归与统计建模/STATS191.md) · [CMU 36-401 & 36-402](docs/回归与统计建模/CMU36401-402.md) · [UCB Stat 153 / FPP3 时间序列](docs/回归与统计建模/Time-Series.md) |
| **[贝叶斯统计](docs/贝叶斯统计/index.md)** | [Statistical Rethinking](docs/贝叶斯统计/Statistical-Rethinking.md) · [Aalto BDA3](docs/贝叶斯统计/Aalto-BDA3.md) |
| **[因果推断与实验设计](docs/因果推断与实验设计/index.md)** | [UCB Data 102](docs/因果推断与实验设计/Data102.md) · [UCB Stat 156 / Brady Neal 因果推断](docs/因果推断与实验设计/Causal-Inference.md) · [A/B Testing 在线对照实验](docs/因果推断与实验设计/AB-Testing.md) · [抽样调查与经典实验设计](docs/因果推断与实验设计/Sampling-DOE.md) |
| **[数据伦理、隐私与可解释性](docs/数据伦理与隐私/index.md)** | [UCB Data 104](docs/数据伦理与隐私/Data104.md) · [NYU DS-UA 202 (RDS)](docs/数据伦理与隐私/NYU-RDS.md) · [Harvard CS 208 差分隐私](docs/数据伦理与隐私/Harvard-CS208.md) |
| **[机器学习](docs/机器学习/index.md)** | [Stanford STATS 202 / ISLP](docs/机器学习/ISLP.md) · [Stanford CS229](docs/机器学习/CS229.md) · [CMU 10-301 / 10-601](docs/机器学习/CMU10301.md) · [UCB CS189](docs/机器学习/CS189.md) |
| **[深度学习](docs/深度学习/index.md)** | [UMich EECS 498-007](docs/深度学习/EECS498.md) · [动手学深度学习 D2L](docs/深度学习/D2L.md) · [UCB CS182](docs/深度学习/CS182.md) |
| **[自然语言处理与大模型](docs/自然语言处理与大模型/index.md)** | [Stanford CS224N](docs/自然语言处理与大模型/CS224N.md) · [Stanford CS336](docs/自然语言处理与大模型/CS336.md) · [LLM 评测、RAG 与 Data-Centric AI](docs/自然语言处理与大模型/LLM-Data-Engineering.md) |
| **[计算机视觉与生成模型](docs/计算机视觉与生成模型/index.md)** | [Stanford CS231N](docs/计算机视觉与生成模型/CS231N.md) · [Stanford CS236](docs/计算机视觉与生成模型/CS236.md) · [MIT 6.S184 Flow Matching & Diffusion](docs/计算机视觉与生成模型/MIT6S184.md) |
| **[图数据科学与网络分析](docs/图数据科学与网络分析/index.md)** | [Stanford CS224W](docs/图数据科学与网络分析/CS224W.md) · [Network Science 复杂网络](docs/图数据科学与网络分析/Network-Science.md) · [Cornell INFO 2040](docs/图数据科学与网络分析/INFO2040.md) |
| **[强化学习与序列决策](docs/强化学习与序列决策/index.md)** | [David Silver RL & Sutton-Barto](docs/强化学习与序列决策/David-Silver-RL.md) · [UCB CS285](docs/强化学习与序列决策/CS285.md) · [Multi-Armed Bandits](docs/强化学习与序列决策/Bandits.md) |
| **[数据挖掘、信息检索与推荐系统](docs/数据挖掘与信息检索/index.md)** | [Stanford CS246](docs/数据挖掘与信息检索/CS246.md) · [Stanford CS276](docs/数据挖掘与信息检索/CS276.md) · [推荐系统专题 (LensKit & PML)](docs/数据挖掘与信息检索/RecSys.md) |
| **[机器学习系统](docs/机器学习系统/index.md)** | [CMU 10-414 / 714](docs/机器学习系统/CMU10414.md) · [Stanford CS329S](docs/机器学习系统/CS329S.md) · [Full Stack Deep Learning & MLOps](docs/机器学习系统/FSDL.md) |

### 2. 领域数据科学：六大交叉子方向（16 门专题课程）

详见 **[领域数据科学总览与子方向横评](docs/领域数据科学/index.md)**：

| 领域子方向 | 收录课程与开源教材（点击直达） |
| :--- | :--- |
| **计算社会科学与经济政策** | [MIT 14.310x 计算社科与政策实证](docs/领域数据科学/MIT14310x.md) · [Bit by Bit & SICSS 计算社会科学](docs/领域数据科学/BitByBit-CSS.md) · [MIT 14.32 计量经济学](docs/领域数据科学/MIT1432.md) |
| **量化金融与金融计量** | [MIT 18.S096 量化金融数学](docs/领域数据科学/MIT18S096.md) · [QuantEcon 定量经济与金融计算](docs/领域数据科学/QuantEcon.md) · [GT CS7646 (ML4T)](docs/领域数据科学/GT-CS7646-ML4T.md) |
| **生物信息、生物统计与医疗健康** | [MIT 6.047 计算生物学](docs/领域数据科学/CompBio.md) · [Harvard PH525x 生命科学数据分析](docs/领域数据科学/Harvard-PH525x.md) · [MIT 6.S897 医疗机器学习](docs/领域数据科学/MIT-ML4H.md) |
| **科学智能与科学计算 (AI4S)** | [MIT 18.S191 科学计算思维](docs/领域数据科学/MIT18S191.md) · [UW Data-Driven Science](docs/领域数据科学/UW-DataDrivenSci.md) · [Neuromatch 计算神经科学](docs/领域数据科学/Neuromatch-CompNeuro.md) |
| **商业分析、运筹与增长** | [MIT 15.071 The Analytics Edge](docs/领域数据科学/MIT15071-AnalyticsEdge.md) · [商业定价、需求预测与供应链运筹](docs/领域数据科学/SupplyChain-OperationsAnalytics.md) |
| **地理空间与城市数据科学** | [Geographic Data Science with Python](docs/领域数据科学/GDS-Python.md) · [城市计算与时空地理建模](docs/领域数据科学/Urban-Geocomputation.md) |

---

## 四、 本地预览、自动化体检与在线部署

本仓库已内置 [GitHub Actions 自动部署流程](.github/workflows/ci.yml)，推送至 `main` 分支后会自动构建并发布到 `gh-pages` 分支，开启仓库的 `Settings → Pages → gh-pages` 即可获得在线文档站点。

如需在本地运行实时预览或执行文档体检：

```bash
pip install -r requirements.txt
mkdocs serve

# 严格构建与全站体检（断链 / 写作规范 / 课程字段 / 外链状态）
mkdocs build --strict
python scripts/audit_docs.py --strict
```

浏览器访问 `http://127.0.0.1:8000/` 即可查看完整渲染效果（支持浅色/暗黑模式切换、可点击 Mermaid 依赖图、MathJax 数学公式与中英文全文搜索）。

---

## 五、 维护文档与欢迎共建

* **项目迭代规划**：[ROADMAP.md](ROADMAP.md) ｜ [MAINTAINING/BACKLOG.md](MAINTAINING/BACKLOG.md) ｜ [MAINTAINING/STYLE_GUIDE.md](MAINTAINING/STYLE_GUIDE.md)
* 如果你在阅读过程中发现：
    * 某门课程的一手官网链接失效或有更新的学期归档；
    * 先修依赖关系、难度评级、社区评价或学科描述不够准确；
    * 有自己亲测极佳的数据科学公开课、开源教材或实战笔记愿意分享；

欢迎随时提交 **Issue** 或 **Pull Request**！
