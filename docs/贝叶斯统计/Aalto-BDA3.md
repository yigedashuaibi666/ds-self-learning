# Aalto CS-E5710: Bayesian Data Analysis (BDA3)

> **内容状态**：`🟡 社区口碑校验` ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：扎实的[微积分](../数学基础/MIT-Calculus.md)、[线性代数](../数学基础/MIT1806.md)、[概率论](../概率论/index.md)与[数理统计](../数理统计/MIT18650.md)；强烈建议先完成 [Statistical Rethinking](./Statistical-Rethinking.md) 建立建模直觉，并具备基础[统计计算](../数理统计/Statistical-Computing.md)经验
* **语言与工具**：`R` 或 `Python` + `Stan`（`cmdstanr` / `CmdStanPy`）
* **课程难度**：🌟🌟🌟🌟
* **预计学时**：65～80 小时（含精读 *BDA3* 重点章节、观看录像与独立完成 `Stan` 建模作业）
* **推荐自学学期**：以 [Aalto BDA 课程主页](https://avehtari.github.io/BDA_course_Aalto/) 持续公开的近年归档为主（完整开放 Aki Vehtari 授课录像、分章阅读指导、常见误区 FAQ、示例代码与分阶段 `Stan` 作业，配合 [BDA3 官方非商用 PDF](https://sites.stat.columbia.edu/gelman/book/) 免费学习）
* **核心入口**：[Aalto BDA 开源课程主页](https://avehtari.github.io/BDA_course_Aalto/) ｜ [BDA3 官方免费非商用 PDF](https://sites.stat.columbia.edu/gelman/book/)

## 课程定位与核心内容

Andrew Gelman、John Carlin、Hal Stern、David Dunson、Aki Vehtari 与 Donald Rubin 合著的 *Bayesian Data Analysis (3rd Ed.)*（简称 *BDA3*）是贝叶斯统计领域最经典的权威教材之一，同时也是该学科信息密度最高、自学门槛最陡峭的读本之一。阿尔托大学（Aalto University）开设的 `CS-E5710` 由合著者之一、也是 `Stan` 概率编程语言核心开发者 Aki Vehtari 亲授，并把几乎全部教学材料开源在网络上。

这门课的核心价值在于把 *BDA3* 整理成一条可落地的现代贝叶斯工作流（Bayesian Workflow）：课程在保留共轭分布、渐近理论与分层贝叶斯推断数学推导的同时，花大量篇幅聚焦实际编写 `Stan` 代码时绕不开的诊断细节——怎样判断 MCMC 链到底有没有收敛、如何解释有效样本量（`ESS`）与新旧 `R-hat`、以及如何用帕累托平滑重要性采样留一交叉验证（`PSIS-LOO`）严谨比较不同模型。

* **核心模块**：
    * **单参数、多参数模型与渐近性质**：梳理二项/正态等经典共轭与非共轭后验推导、无信息与弱信息先验的设定原则、后验预测分布计算以及大样本正态近似的适用边界。
    * **分层贝叶斯模型（Hierarchical Models）**：深入八所学校（Eight Schools）等经典案例，理解超先验（Hyperprior）、中心化与非中心化参数化对采样几何的影响，以及局部池化如何稳健估计小样本组别参数。
    * **后验预测检验与模型比较（PSIS-LOO / WAIC）**：系统检查模型是否能生成与真实观测一致的统计特征，对比 AIC、DIC、WAIC 与基于帕累托平滑的留一交叉验证（`PSIS-LOO`），学会从 Pareto $k$ 诊断值识别高杠杆异常观测。
    * **MCMC / HMC 采样原理与收敛诊断**：覆盖拒绝采样、重要性采样、Metropolis-Hastings、Gibbs 采样与动态哈密顿蒙特卡洛（NUTS / HMC）；严格执行多链诊断、分裂排序 `R-hat`（Rank-normalized `R-hat`）与主体/尾部有效样本量（Bulk / Tail `ESS`）检验。
    * **决策分析、广义线性模型与高斯过程**：将后验分布与效用/损失函数结合形成贝叶斯决策，进阶掌握正态近似、拉普拉斯近似、变分推断与高斯过程（Gaussian Processes）在非参数贝叶斯建模中的应用。

## 社区口碑与选课参考

> 以下整理自公开社区（Reddit `r/statistics`、`Stan` 论坛与研究生课程讨论等）自学者的常见反馈，供选课前权衡：

* **常见好评**：
    * 社区普遍认可这是贝叶斯建模、MCMC / HMC 收敛诊断（`R-hat` / `ESS`）、分层模型与模型比较（`LOO-CV` / `WAIC`）方面权威且全面的公开教学体系。
    * Aki Vehtari 提供的按章阅读指南（标注了 *BDA3* 哪些旧段落已过时、哪些章节可以跳过）和公开录像非常实用，大幅降低了直接啃原书的门槛。
* **常见槽点 / 劝退点**：
    * 数学与数理统计门槛较高，*BDA3* 教材篇幅厚重、内容近乎百科全书般密集，新手在没有贝叶斯直觉的情况下直接从头硬啃，很容易在前几章的公式与 `Stan` 调试报错中被劝退。
    * 部分编程作业需要安装并配置 `Stan` 编译工具链（`cmdstanr` 或 `CmdStanPy`），在 Windows 或低配环境上首次编译可能遇到 C++ 依赖排障问题。
* **同抽屉怎么选**：
    * 完整对比与路线请参阅 [贝叶斯统计导览](./index.md)。
    * **强烈建议先修完 [Statistical Rethinking](./Statistical-Rethinking.md) 再衔接本课**：前者帮你建立生成式建模直觉与因果图思维，后者帮你夯实数理细节、原生 `Stan` 编程、现代收敛诊断与模型评估体系，二者衔接效果最好。
    * 如果你的研究或工作偏向深度学习中的变分自编码器、扩散模型等大规模隐变量近似推断，学完本课的 MCMC 与近似推断基础后，可进一步查看 [Stanford CS236 深度生成模型](../计算机视觉与生成模型/CS236.md)。

## 自学建议与避坑

* **严格依照主页的 Reading Instructions 读 *BDA3***：千万不要像读小说一样把 *BDA3* 逐页硬啃。Aalto 课程主页的阅读指南明确指出了每章重点、勘误以及 `R-hat` / `PSIS-LOO` 等 2013 年成书后已更新的新标准，先看阅读指南和录像，再带着问题翻对应小节。
* **重点完成全部 9 份课程编程作业**：这门课的精华藏在开源作业单里——从手动实现简单 Metropolis 算法、排查八所学校模型的发散问题，到用 `Stan` 写完分级模型并用 `loo` 包做模型比较，亲手跑通诊断报告才能真正摆脱“能出结果就行”的粗糙习惯。
* **Python 用户选用 `CmdStanPy` + `ArviZ` 组合**：课程主页的官方示范代码以 `R`（`cmdstanr` + `posterior` + `bayesplot`）为主，但 `Stan` 模型文件（`.stan`）本身完全跨语言；习惯 `Python` 的读者可以用 `CmdStanPy` 调用同一份 `.stan` 文件，再配 `ArviZ` 计算 `R-hat`、`ESS` 与 `PSIS-LOO`。

## 课程资源

* **Aalto Bayesian Data Analysis 官方开源课程主页（含录像、阅读指南与作业）**：<https://avehtari.github.io/BDA_course_Aalto/>
* **Bayesian Data Analysis (3rd Ed., BDA3) 官方免费非商用 PDF**：<https://sites.stat.columbia.edu/gelman/book/>
* **同抽屉与关联参考**：[贝叶斯统计导览](./index.md) ｜ [Statistical Rethinking](./Statistical-Rethinking.md) ｜ [统计计算](../数理统计/Statistical-Computing.md)
