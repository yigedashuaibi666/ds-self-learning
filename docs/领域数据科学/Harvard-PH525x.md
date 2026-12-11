# Harvard PH525x: Data Analysis for the Life Sciences

> **内容状态**：`🟡 社区口碑校验` ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：[线性代数基础](../数学基础/MIT1806.md)（矩阵运算、投影与 SVD 概念）、基础 [概率统计](../数理统计/index.md) 以及初步脚本编程读写经验
* **语言与工具**：`R` 与 `Bioconductor` 生物信息分析生态（配套全套可复现 R Markdown 练习）
* **课程难度**：🌟🌟🌟
* **预计学时**：45～60 小时（含精读在线全书并本地复现 GitHub 仓库中的 R Markdown 组学实战练习）
* **推荐自学学期**：常设开放教材与开源练习仓（免费全书 *Data Analysis for the Life Sciences* 长期托管于 [官方在线书页面](https://genomicsclass.github.io/book/)，配套 R Markdown 练习在 [genomicsclass GitHub](https://github.com/genomicsclass) 永久免费开放，讲授录像与课程索引见 [HarvardX 官方汇总页](https://rafalab.dfci.harvard.edu/pages/harvardx.html)；注：仅 edX 平台的官方认证证书与计分测验需付费且免费旁听存在访问期限）
* **核心入口**：[官方免费在线全书](https://genomicsclass.github.io/book/) ｜ [GitHub 练习与代码仓](https://github.com/genomicsclass) ｜ [HarvardX 课程与录像汇总](https://rafalab.dfci.harvard.edu/pages/harvardx.html)

## 课程定位与核心内容

本专题对应哈佛大学陈曾熙公共卫生学院与 Dana-Farber 癌症研究所教授 Rafael A. Irizarry 及生物统计学者 Michael Love 联合开设的 HarvardX `PH525x`（生物医学数据科学系列）与同名开源教材 *Data Analysis for the Life Sciences*。

现代生命科学与高通量测序实验把统计推断推入了一个典型的高维困境：一项基因表达研究往往只有几十个患者或实验样本（$n$ 很小），却同时测量了两万个以上基因的表达量（$p \gg n$）。在这种维度下，逐个基因运行经典 $t$ 检验必然制造大量假阳性，而不同测序仪、取样日期或实验员引入的技术变异（批次效应）更可能把真正的生物学差异完全掩盖。本课程围绕这一典型挑战，通过真实微阵列与基因表达数据集，系统讲授高维统计推断、多重检验控制、矩阵降维与混杂校正方法。

* **核心模块**：
    * **统计推断与探索性数据分析**：从随机变量、零假设检验、置换检验与中心极限定理出发，借助箱线图、QQ 图与火山图排查生命科学实验数据中的偏态分布与离群样本。
    * **矩阵代数与线性模型**：用矩阵语言和设计矩阵（Design Matrix）统一描述两样本比较、多组方差分析、交互项与协方差估计，理解高维组学差异分析背后的统计骨架。
    * **高维多重检验与假发现率（FDR）控制**：阐明同时进行数万次假设检验时常规 $p < 0.05$ 失效的机理，掌握 Bonferroni 族错误率校正、Benjamini-Hochberg 假发现率（FDR）控制与 $q$-value 解读（可与 [UCB Data 102](../因果推断与实验设计/Data102.md) 多重检验章节对照）。
    * **高维距离、SVD 降维与层次聚类**：计算高维表达谱矩阵的样本距离，利用奇异值分解（SVD）、主成分分析、多维尺度分析（MDS）与热图揭示样本分群结构。
    * **批次效应（Batch Effects）排查与 `Bioconductor` 实战**：借助真实组学误判案例展示实验设计与取样日期共线导致的严重混杂，引入经验贝叶斯校正（ComBat）与代理变量分析（SVA），并熟悉 `R / Bioconductor` 组学对象规范。

## 社区口碑与选课参考

> 以下整理自公开社区（Reddit `r/bioinformatics`、`r/statistics` 及生物信息学习讨论区）的常见反馈，供选课前权衡：

* **常见好评**：
    * 被广泛认可为面向生命科学与生物统计的实用 `R` 实践教材，全书文本与全部 R Markdown 实验代码公开透明，用真实科研组学数据而不是人造玩具表来讲统计概念。
    * 对多重检验 FDR 控制、探索性数据诊断以及批次效应（Batch Effects）的剖析非常透彻，能帮科研和数据分析学习者避开许多高维数据里的常见统计误区。
* **常见槽点 / 劝退点**：
    * 课程推进节奏较快，虽然开头安排了 `R` 语法与矩阵代数回顾，但对完全没有编程或线性代数基础的纯生科学习者仍有明显坡度。
    * 整套教材与练习全线依托 `R / Bioconductor` 生态，习惯纯 `Python` 工具链的数据科学读者需要接受语言切换，或在理解方法后自行迁移到其他环境。
* **同抽屉怎么选**：完整六大领域横评见 [领域数据科学总览](./index.md)。在生物信息、生物统计与医疗健康子方向内，本课主打**高维组学统计推断、多重检验与批次效应实战**；如果你更关注序列比对动态规划、隐马尔可夫模型基因预测、基因组组装与进化树算法，选 [MIT 6.047 计算生物学](./CompBio.md)；如果你的兴趣面向医院电子病历（EHR）、ICU 生理时序与临床机器学习部署，则选 [MIT 6.S897 医疗机器学习](./MIT-ML4H.md)。

## 自学建议与避坑

* **不要只读网页正文，克隆 GitHub 仓把 `.Rmd` 全部跑通**：把 [genomicsclass 仓库](https://github.com/genomicsclass) 中的 R Markdown 源文件拉到本地 RStudio 逐段运行，亲手对比做 FDR 校正前后检出基因数的变化，以及移除批次效应前后样本聚类的重新分布，能显著加深对高维统计陷阱的理解。
* **重点精读“批次效应与混杂因子”一章**：书中使用真实已发表论文的数据，演示了当病例组与对照组碰巧在不同日期测序时，表面上高达数千个“显著差异基因”实际上几乎全是技术噪声。这一章即便对不做生物信息的通用数据科学学习者也很有警示价值。
* **区分 `PH525x` 与通用入门系列 `PH125x`（`dsbook`）**：若 `R` 基础薄弱，不要直接硬啃本页的高维生物统计系列 `PH525x`；可先在 [Rafael Irizarry 课题组主页](https://rafalab.dfci.harvard.edu/) 查阅同作者另一套通用入门教材 *Introduction to Data Science*（对应 HarvardX `PH125x` 系列，与本页的 `genomicsclass.github.io/book/` 定位不同），先打通 `R` 清洗、可视化与基础概率，再回到本页的高维组学主线。

## 课程资源

* **免费在线全书 *Data Analysis for the Life Sciences*（PH525x 主教材）**：<https://genomicsclass.github.io/book/>
* **官方 GitHub 练习与 R Markdown 仓库**：<https://github.com/genomicsclass>
* **HarvardX 课程与公开录像汇总页（含 `PH525x` 与 `PH125x` 导航）**：<https://rafalab.dfci.harvard.edu/pages/harvardx.html>
* **Rafael Irizarry 课题组主页**：<https://rafalab.dfci.harvard.edu/>
* **代表性开放数据集入口**：[NCBI Gene Expression Omnibus (GEO)](https://www.ncbi.nlm.nih.gov/geo/)（高通量基因表达谱与微阵列开放数据，可直接配合 `Bioconductor` 练习）
* **同抽屉与关联参考**：[领域数据科学总览](./index.md) ｜ [MIT 6.047 计算生物学](./CompBio.md) ｜ [MIT 6.S897 医疗机器学习](./MIT-ML4H.md) ｜ [统计计算](../数理统计/Statistical-Computing.md) ｜ [UCB Data 102 多重检验与决策](../因果推断与实验设计/Data102.md)
