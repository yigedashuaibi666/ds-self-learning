# 领域数据科学

在 [DS 学习规划](../DS学习规划.md) 中已经讨论过，数据科学并非完全脱离具体研究对象的抽象工具集。现实世界的数据通常产生于受物理规律、经济激励、生物机理或空间约束支配的复杂系统，而非标准竞赛里清洗完毕的独立同分布（i.i.d.）表格。这也正是全球多所高校将“领域交叉”直接写入主干学位的核心动因——例如 [UC Berkeley CDSS](../培养方案与学科标准/UC-Berkeley.md) 要求本科生修满 3 门 **Domain Emphasis（领域聚焦）**，[Stanford](../培养方案与学科标准/Stanford.md) 在理科学位中设立生物医学、量化金融、计算神经等四大专业 Subplan 并单设 **Social Systems** 文科轨道，[MIT Course 6-14](../培养方案与学科标准/MIT.md) 则将经济学、计量因果与计算机科学绑定在同一培养框架内。

脱离领域背景、仅停留在通用模型 API 调用，很容易在第一步就误判数据生成机制：在金融时间序列里忽略尖峰厚尾、波动率聚集与前视偏差，会让样本内回测结果严重失真；在临床电子病历中忽视治疗选择混杂、非随机缺失与随访右删失（Right Censoring），模型学到的往往是医生的开单习惯而非病情规律；在生命科学高通量组学里忽视 $p \gg n$ 下的多重检验假阳性与实验批次效应，统计结论便难以复现；在地理空间数据中把相邻街区当作独立样本，则会违背空间自相关假设并低估估计误差。

**何时切入本抽屉**：建议先完成 [DS 学习规划](../DS学习规划.md) 中的五块最小共识基础（编程与数据结构、微积分与线性代数、独立概率论、数据生命周期入门以及基础数理统计与 SQL），再根据个人学术或职业兴趣从中挑选 **1～2 个子方向** 纵深推进。领域课程跨度大、背景术语密，切忌贪多全修。

## 六大子方向横评

本抽屉按学科场域划分为六个平行子方向，共收录 16 门开放课程与开源教材体系，彼此之间没有强制先后顺序：

| 子方向 | 站内课程（点击查看详情） | 核心学科问题 | 主要技术栈 | 数学与前置门槛 | 代表性公开数据集生态 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **计算社会科学与经济政策** | [MIT 14.310x](./MIT14310x.md) · [Bit by Bit & SICSS](./BitByBit-CSS.md) · [MIT 14.32 计量经济学](./MIT1432.md) | 田野实验与观测因果识别、数字痕迹数据偏差校正、公共政策评估与社科伦理 | `R` / `Python`（`statsmodels` / `fixest`） | 概率统计、经典线性回归与基础微积分（高阶计量需线性代数） | 社科论文复现数据、跨国发展统计与政府人口调查数据 |
| **量化金融与金融计量** | [MIT 18.S096](./MIT18S096.md) · [QuantEcon](./QuantEcon.md) · [GT CS7646 (ML4T)](./GT-CS7646-ML4T.md) | 资产收益厚尾与波动率建模、因子降噪、组合优化、动态定价与防泄漏回测 | `Python` / `R` / `Julia`（`NumPy` / `SciPy` / `Numba`） | 扎实的线代、概率论与时间序列基础（衍生品与动态规划另需随机过程与优化） | 宏观经济与利率时序、多因子组合收益与历史行情数据 |
| **生物信息、生物统计与医疗健康** | [MIT 6.047 计算生物学](./CompBio.md) · [Harvard PH525x 生命科学数据分析](./Harvard-PH525x.md) · [MIT 6.S897 医疗机器学习](./MIT-ML4H.md) | 序列比对与基因组调控算法、$p \gg n$ 多重检验与批次效应、临床预测与生存分析 | `Python` / `R`（`Bioconductor`） | 数据结构与算法、高维线性代数、数理统计及基础机器学习 | 基因表达谱与测序数据库、合规审批后的 ICU 生理与电子病历数据 |
| **科学智能与科学计算 (AI4S)** | [MIT 18.S191 科学计算思维](./MIT18S191.md) · [UW Data-Driven Science](./UW-DataDrivenSci.md) · [Neuromatch 计算神经科学](./Neuromatch-CompNeuro.md) | 物理微分方程数值仿真、动力系统降维与稀疏辨识、神经编解码与机制建模 | `Julia` / `Python` / `MATLAB`（`Pluto.jl` / `NumPy` / `SciPy` / `PyTorch`） | 多元微积分、常/偏微分方程、数值线性代数（SVD）与概率推断 | 经典动力系统基准、气候/流体仿真场与公开神经电生理记录 |
| **商业分析、运筹与增长** | [MIT 15.071 The Analytics Edge](./MIT15071-AnalyticsEdge.md) · [商业定价、需求预测与供应链运筹专题](./SupplyChain-OperationsAnalytics.md) | 预测建模向商业决策转化、需求预测、库存控制、路径调度与收益管理 | `R` / `Python`（`SciPy` / `PuLP` / `CVXPY`） | 基础概率统计、线性规划与整数规划常识 | 随课商业案例数据、零售需求与运筹排班标准算例 |
| **地理空间与城市数据科学** | [Geographic Data Science with Python](./GDS-Python.md) · [城市计算与时空地理建模专题](./Urban-Geocomputation.md) | 空间坐标投影、空间自相关与点模式检验、空间回归、空间交叉验证与城市时空建模 | `Python`（`GeoPandas` / `PySAL` / `Shapely` / `Rasterio`） | 基础数据分析、回归建模与图网络常识 | 开放矢量路网与兴趣点（POI）、城市公共开放数据与遥感栅格数据 |

## 按背景与兴趣选路建议

选定子方向后，往往需要同步回补或并修对应的通用方法论抽屉，才能把领域问题真正做透：

* **关注公共政策、社会治理、互联网行为研究或经济实证**：进入计算社会科学与经济政策子方向——零基础想先建立研究设计框架读 [Bit by Bit & SICSS](./BitByBit-CSS.md)，希望结合真实发展政策案例学统计看 [MIT 14.310x](./MIT14310x.md)，准备深入 DID/IV/RDD 准实验工具链则主修 [MIT 14.32 计量经济学](./MIT1432.md)。建议同步衔接 [因果推断与实验设计](../因果推断与实验设计/index.md) 与 [数据伦理与隐私](../数据伦理与隐私/index.md)。
* **关注二级市场研究、风险管理、宏观定量建模或金融科技**：从量化金融子方向切入。数理功底扎实、希望建立严格理论视角选 [MIT 18.S096](./MIT18S096.md)；偏爱开源代码演练动态规划与卡尔曼滤波选 [QuantEcon](./QuantEcon.md)；计算机背景想先补齐金融数据清洗与防前视偏差回测工程选 [GT CS7646 (ML4T)](./GT-CS7646-ML4T.md)。建议前置或并修 [时间序列分析](../回归与统计建模/Time-Series.md)、[凸优化](../最优化与运筹/EE364A.md) 与 [随机过程](../数学进阶/Stochastic-Information.md)。
* **关注基因组学、生物统计、精准医疗或临床 AI**：依据具体场景分流——偏序列算法与进化网络选 [MIT 6.047 计算生物学](./CompBio.md)，偏高维基因表达统计推断与 `R / Bioconductor` 实战选 [Harvard PH525x](./Harvard-PH525x.md)，偏医院电子病历、生存分析与临床部署选 [MIT 6.S897 医疗机器学习](./MIT-ML4H.md)。建议配套巩固 [数理统计](../数理统计/index.md)（特别是多重检验与重抽样）及 [数据伦理与隐私](../数据伦理与隐私/index.md)。
* **具备理工背景、希望把机器学习与物理或生物机理结合**：进入科学智能与科学计算子方向，从 [MIT 18.S191](./MIT18S191.md) 建立科学仿真思维，用 [UW Data-Driven Science](./UW-DataDrivenSci.md) 掌握 SVD 与数据驱动动力系统降维，或通过 [Neuromatch 计算神经科学](./Neuromatch-CompNeuro.md) 探索神经编解码建模。建议同步巩固 [数学进阶](../数学进阶/index.md) 与 [深度学习](../深度学习/index.md)。
* **面向企业经营、供应链调度或产品增长分析**：从 [MIT 15.071 The Analytics Edge](./MIT15071-AnalyticsEdge.md) 看预测与优化如何串联成实际商业决策，再用 [商业定价、需求预测与供应链运筹专题](./SupplyChain-OperationsAnalytics.md) 深入库存与网络流规划，并衔接 [最优化与运筹](../最优化与运筹/index.md) 与 [在线对照实验与 A/B Testing](../因果推断与实验设计/AB-Testing.md)。
* **面向智慧城市、交通出行、环境遥感或选址分析**：以 [Geographic Data Science with Python](./GDS-Python.md) 补足空间统计与 `GeoPandas` / `PySAL` 工具链，再由 [城市计算与时空地理建模专题](./Urban-Geocomputation.md) 延伸到矢量/栅格操作、空间交叉验证与城市时空预测，可与 [图数据科学与网络分析](../图数据科学与网络分析/index.md) 及 [数据可视化](../数据可视化/index.md) 配合学习。

## 代表性公开数据集入口

学习领域数据科学时，尽早用真实、带原始噪声的开放科研或公共数据做一次端到端复现，远比停留在课堂清洗好的样例表里有效。以下整理六个子方向的代表性官方开放数据平台（部分医疗数据需完成合规培训与推荐人核验后方可下载）：

* **计算社会科学与经济政策**：
    * [Harvard Dataverse](https://dataverse.harvard.edu/)：哈佛大学维护的开放科研数据仓储，收录大量经济学、政治学与社会学论文的原始数据与复现脚本。
    * [World Bank Open Data](https://data.worldbank.org/)：世界银行全球发展指标开放库，涵盖教育、卫生、宏观经济与贫困治理等跨国面板序列。
* **量化金融与宏观经济**：
    * [FRED (Federal Reserve Economic Data)](https://fred.stlouisfed.org/)：圣路易斯联储维护的权威宏观经济与金融时间序列数据库，支持 API 直接拉取利率、通胀、就业与信贷指标。
    * [Ken French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html)：学术界标准多因子与行业投资组合历史收益率库，清洗口径规范且无常见幸存者偏差，适合验证资产定价与因子模型。
* **生物信息、生物统计与临床医疗**：
    * [NCBI Gene Expression Omnibus (GEO)](https://www.ncbi.nlm.nih.gov/geo/)：美国国家生物技术信息中心（NCBI）的高通量基因表达与功能基因组开放数据库，可直接用 `R / Bioconductor` 读取演练高维差异表达与批次效应排查。
    * [PhysioNet](https://physionet.org/)：MIT 计算生理学实验室维护的医疗生理信号与临床数据开放平台（包含经典 ICU 数据库 MIMIC 的申请入口与开放演示子集）。
* **科学智能与科学计算 (AI4S)**：
    * [NOAA NCEI 气候与环境开放数据](https://www.ncei.noaa.gov/) 与 [PDEBench](https://github.com/pdebench/PDEBench)（物理偏微分方程科学机器学习公开基准），以及面向计算神经科学的 [Allen Brain Atlas](https://portal.brain-map.org/)。
* **商业分析、运筹与增长**：
    * 除 [MIT 15.071](./MIT15071-AnalyticsEdge.md) OCW 自带的商业与医疗真实数据集外，延伸实战可从 [UCI Machine Learning Repository](https://archive.ics.uci.edu/) 选取零售交易、营销响应与信用风控基准数据。
* **地理空间与城市计算**：
    * [OpenStreetMap](https://www.openstreetmap.org/)（全球开源矢量地理信息与路网数据库）与 [NYC Open Data](https://opendata.cityofnewyork.us/)（纽约市开放交通、政务与城市设施时空数据平台）。
