# MIT 6.047 / 6.878: Computational Biology: Genomes, Networks, Evolution

> **内容状态**：`🟡 社区口碑校验` ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：[数据结构与算法](../数据结构与算法/CS61B.md)（动态规划、图与树搜索）、[概率论](../概率论/index.md) 与 [基础机器学习](../机器学习/ISLP.md)；具备高中或大学普通生物学常识更佳
* **语言与工具**：以算法与概率模型推导为主，配套计算实验常用 `Python`
* **课程难度**：🌟🌟🌟🌟
* **预计学时**：50～65 小时（含观看讲座录像、阅读开源教材并动手复现核心生信算法）
* **推荐自学学期**：`Fall 2015`（MIT OCW 公开该学期完整课程大纲、讲义与作业，可同步配合 Manolis Kellis 课题组官方主页的更新录像及 Biology LibreTexts 开源全书使用）
* **核心入口**：[MIT OCW 6.047 (Fall 2015)](https://ocw.mit.edu/courses/6-047-computational-biology-fall-2015/) ｜ [Manolis Kellis 课题组官方主页](http://compbio.mit.edu/6047) ｜ [Biology LibreTexts 开源教材](https://bio.libretexts.org/Bookshelves/Computational_Biology/Book%3A_Computational_Biology_-_Genomes_Networks_and_Evolution_%28Kellis_et_al.%29)

## 课程定位与核心内容

本课由 MIT CSAIL 与 Broad Institute 教授 Manolis Kellis 主讲（原本科编号 `6.047` / 研究生编号 `6.878`，2022 年秋改号后定编为 `6.8701 / 6.8700`），是一门以算法与概率图模型为主线的计算生物学经典课程。

基因组与分子生物学数据具有独特的结构复杂性：测序仪输出的是数以亿计、带有测序错误和重复片段的短序列，研究者既需要将其重新拼接为完整基因组、识别编码基因与非编码调控元件，又要进一步解析基因表达谱、表观遗传修饰、调控网络及跨物种进化关系。本课紧扣这一研究链条，逐层展示动态规划、隐马尔可夫模型、图算法、聚类与贝叶斯网络如何针对真实生物机理定制算法，而非简单套用通用表格模型。

* **核心模块**：
    * **序列比对与动态规划**：推导 Needleman-Wunsch 全局比对与 Smith-Waterman 局部比对算法，理解空位罚分、线性空间优化、BLAST 启发式高速检索以及比对打分的统计显著性。
    * **隐马尔可夫模型（HMM）与基因组注释**：掌握前向-后向算法、Viterbi 最优路径解码与 Baum-Welch 参数估计，并将其用于 CpG 岛检测、基因结构预测与染色质状态分割。
    * **基因组组装与比较基因组学**：使用 de Bruijn 图与欧拉路径处理高通量短读长测序组装问题，进一步通过全基因组比对与最大似然、邻接法重构物种与基因家族的系统发育进化树。
    * **调控模体发现与基因表达分析**：围绕转录因子结合位点识别（EM 与 Gibbs 采样）以及高维表达谱数据的层次/谱聚类与降维展开，进而探讨基因调控网络的推断与模块结构。
    * **群体遗传学、GWAS 与延伸组学专题**：讲解单核苷酸多态性（SNP）、连锁不平衡、全基因组关联分析（GWAS）、eQTL 与遗传力缺失（Missing Heritability）如何定位复杂疾病的遗传位点；单细胞测序分析等较新专题可配合课题组主页近年更新录像同步延伸（`Fall 2015` OCW 归档本身聚焦 GWAS 与经典遗传变异模块）。

## 社区口碑与选课参考

> 以下整理自公开社区（Reddit `r/bioinformatics`、`r/datascience` 及跨学科生信学习讨论区）的常见反馈，供选课前权衡：

* **常见好评**：
    * 算法设计与真实分子生物学问题结合紧密，能让计算机背景学习者看清动态规划、图论与隐马尔可夫模型在生命科学中的实际落地场景。
    * Manolis Kellis 授课条理分明，且 MIT OCW 归档、课题组主页与 Biology LibreTexts 开源教材三套资料齐备，免费可获取度很高。
* **常见槽点 / 劝退点**：
    * 跨学科信息密度偏高：对纯计算机或统计背景的学习者而言，启动子、染色质修饰、外显子剪接与 GWAS 等生物学术语门槛不低；对纯生命科学背景的读者而言，动态规划复杂度分析与概率图模型推导同样颇具挑战。
    * 课程覆盖广度很大，部分高阶专题（如单细胞组学或近年深度学习结构预测）在经典归档中属于导论性质，深入具体细分领域仍需跟进新文献。
* **同抽屉怎么选**：完整六大领域横评见 [领域数据科学总览](./index.md)。在生物信息、生物统计与医疗健康子方向内，本课专门聚焦**计算生物学核心算法、基因组与进化网络建模**；如果你的重点在于湿实验高通量组学的 $p \gg n$ 高维统计推断、多重检验 FDR 控制、批次效应排查与 `R / Bioconductor` 实操，应优先选择独立成页的 [Harvard PH525x 生命科学数据分析](./Harvard-PH525x.md)；如果你关注的是医院电子病历（EHR）、ICU 临床时序预测与生存分析，则转向 [MIT 6.S897 医疗机器学习](./MIT-ML4H.md)。

## 自学建议与避坑

* **用开源教材补齐跨学科背景盲区**：纯 CS / DS 背景读者遇到陌生分子生物学名词时，不必停下来去啃整本细胞生物学教材，优先查阅 [Biology LibreTexts 开源教材](https://bio.libretexts.org/Bookshelves/Computational_Biology/Book%3A_Computational_Biology_-_Genomes_Networks_and_Evolution_%28Kellis_et_al.%29) 对应章首的生物学简介，先弄清楚输入数据结构和要解决的计算问题即可顺畅推进。
* **亲手用 `Python` 实现 2～3 个基础生信算法**：看完前两章后，建议不调现成生信包，自己手写一遍 Smith-Waterman 局部比对回溯和基于 2 状态 HMM 的 Viterbi 解码器，并用简短合成 DNA 序列测试边界条件，对算法复杂度与数值下溢（需改用对数概率求和）会有切身体会。
* **搭配高维生物统计课程补全数据分析链条**：如果打算进一步分析真实 RNA-seq 或表达谱矩阵，建议在修完本课核心算法后衔接 [Harvard PH525x](./Harvard-PH525x.md)，掌握差异表达检验与批次效应控制。

## 课程资源

* **MIT OCW 6.047 (`Fall 2015` 课程归档)**：<https://ocw.mit.edu/courses/6-047-computational-biology-fall-2015/>
* **Manolis Kellis 课题组官方主页**：<http://compbio.mit.edu/6047>
* **开源免费教材 *Computational Biology: Genomes, Networks, and Evolution* (Biology LibreTexts)**：<https://bio.libretexts.org/Bookshelves/Computational_Biology/Book%3A_Computational_Biology_-_Genomes_Networks_and_Evolution_%28Kellis_et_al.%29>
* **代表性开放数据集入口**：[NCBI Gene Expression Omnibus (GEO)](https://www.ncbi.nlm.nih.gov/geo/)（全球公开高通量基因表达与功能基因组数据库）
* **同抽屉与关联参考**：[领域数据科学总览](./index.md) ｜ [Harvard PH525x 生命科学数据分析](./Harvard-PH525x.md) ｜ [MIT 6.S897 医疗机器学习](./MIT-ML4H.md) ｜ [UCB CS61B 数据结构与算法](../数据结构与算法/CS61B.md) ｜ [MIT 18.650 数理统计](../数理统计/MIT18650.md)
