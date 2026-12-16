# UW CSE 455: Computer Vision（经典计算机视觉与几何视觉）

> **内容状态**：`🟡 社区口碑校验` ｜ **自学可行性**：`B 级`（Winter 2024 官方课程主页、完整 PDF 讲义、6 套作业源码、测试图像数据及 `src/test.c` 本地测试套件均实测公开可下载；注：当期课堂录像依赖校内 Canvas，期末项目为团队形式，且本地测试未完整覆盖全部作业） ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：[线性代数](../数学基础/MIT1806.md)、[微积分](../数学基础/MIT-Calculus.md)、[数据结构与算法](../数据结构与算法/CS61B.md) 与 **基础 `C / C++` 编程能力**（核心作业源码为 `C` 语言与 `Makefile`；纯 `Python` 背景读者请留意语言门槛，或直接从 [Stanford CS231N](./CS231N.md) 切入现代深度视觉）
* **语言与工具**：`C`（核心图像处理、Harris 特征、RANSAC 与全景拼接作业，`Makefile` 与本地测试命令 `./main test hw1`、`./main test hw2`、`./main test hw3`）与 `Python`
* **课程难度**：🌟🌟🌟🌟
* **预计学时**：55～70 小时（含精读官方讲义 PDF 并独立完成核心 C 语言经典视觉实验）
* **推荐自学学期**：**`Winter 2024`**——华盛顿大学 Allen 计算机学院 [CSE 455 Winter 2024 官方主页](https://courses.cs.washington.edu/courses/cse455/24wi/) 与 [完整讲义目录](https://courses.cs.washington.edu/courses/cse455/24wi/notes.html) 公开全部高清 PDF 讲义，作业骨架、测试图像与测试源码托管于公开 GitHub 仓库 [UW-CSE-455-2024WI/Homework](https://github.com/UW-CSE-455-2024WI/Homework)
* **核心入口**：[UW CSE 455 (Winter 2024) 官网](https://courses.cs.washington.edu/courses/cse455/24wi/) ｜ [官方讲义目录 (PDF)](https://courses.cs.washington.edu/courses/cse455/24wi/notes.html) ｜ [公开作业与测试仓库 (GitHub)](https://github.com/UW-CSE-455-2024WI/Homework)

## 课程定位与核心内容

在深度学习席卷视觉任务之后，许多自学者把计算机视觉简单等同于“调卷积网络或视觉 Transformer 做图像分类”，却对成像物理、空间滤波、角点特征、相机投影几何、单应矩阵（Homography）与鲁棒估计（RANSAC）等经典视觉基础一无所知。一旦面对相机标定、全景拼接、三维重建、多视图几何或视觉 SLAM 相关的数据问题，纯深度模型往往无法替代严密的几何与信号处理底座。

华盛顿大学（UW）的 **`CSE 455`** 是经典的本科计算机视觉名课（历史上亦由 Joseph Redmon 等人打磨出一套极具口碑的从零手写 C 语言图像库作业体系）。与聚焦深度神经网络与多模态生成模型的 [Stanford CS231N](./CS231N.md) 相比，`UW CSE 455` 补齐了**经典图像处理、特征几何与底层实现**这一整块不可替代的拼图。

* **核心模块**：
    * **图像形成、色彩空间与空间滤波（HW1–HW2）**：从像素内存布局、RGB/HSV 色彩空间变换与双线性插值缩放起步，亲手编写高斯卷积核、图像梯度与 Sobel 边缘检测算子。
    * **局部特征检测与描述子匹配（HW3: `harris_image.c`）**：理解角点与结构张量原理，从零实现 **Harris 角点检测器**、非极大值抑制（NMS）与局部特征描述子匹配。
    * **投影几何、单应矩阵与全景图拼接（HW3: `panorama_image.c`）**：运用线性代数最小二乘估计单应变换矩阵（Homography），结合 **RANSAC（随机抽样一致）** 剔除外点误匹配，亲手把多张实拍照片拼接为无缝全景图。
    * **光流估计与运动分析**：理解亮度恒常假设、Lucas-Kanade 光流方程与视频序列中的像素运动场追踪。
    * **相机模型、双目立体视觉与现代视觉衔接**：针孔相机内外参矩阵、对极几何（Epipolar Geometry）、视差与深度恢复，并在课程后半程自然过渡到神经网络与现代视觉识别框架。

## 社区口碑与选课参考

> 以下整理自华盛顿大学课程社区、GitHub 开源作业学习者及视觉工程从业者的公开反馈，供选课前权衡：

* **常见好评**：
    * 与 [Stanford CS231N](./CS231N.md) 形成极佳的“经典几何视觉 + 现代深度视觉”知识互补：不用任何现成 OpenCV 黑盒函数，纯用 `C` 从像素操作一路写出 Harris 角点、RANSAC 和全景图拼接，对图像数据结构与视觉几何的掌控感极强。
    * Winter 2024 公开仓库结构清晰，完整包含 `HW1–HW6` 说明文档、测试图像与 `src/test.c` 本地校验源码，运行 `make` 后依次执行 `./main test hw1`、`./main test hw2`、`./main test hw3` 即可在本地获得即时反馈。
* **常见槽点 / 劝退点**：
    * 核心底层作业采用 **`C` 语言与 `Makefile`**，对仅熟悉 `Python` 的数据科学学习者存在一定上手门槛；如果对指针和内存布局不熟，前期调试耗时较长。
    * `Winter 2024` 当期课堂录像锁在 UW Canvas，期末项目依赖团队协作，且本地测试套件并未覆盖全部作业细节。
* **同抽屉怎么选**：
    * 参照 [计算机视觉抽屉导览](./index.md)：如果你希望系统掌握现代深度视觉（CNN、ViT、扩散与图文多模态）且主力使用 `Python`，首选 [Stanford CS231N](./CS231N.md)；如果你希望补齐经典图像处理、多视图几何、RANSAC 与底层 C 实现功底，主修或搭配本课（`UW CSE 455`）；原 [UMich EECS 498](./EECS498.md) 因官网已 404，现仅保留为历史视频参考。

## 自学建议与避坑

* **先聚焦前三套标志性 C 语言实验（HW1–HW3）**：对于时间有限的数据科学读者，不一定需要做完所有作业——重点攻克图像滤波缩放（HW1–HW2）与 **HW3（Harris 角点 + 匹配 + RANSAC + 全景图拼接）**，再精读相机几何与立体视觉 PDF 讲义，即可收获经典视觉最核心的价值。
* **备好轻量 C 工具链与测试习惯**：在 macOS / Linux 下确认 `gcc` / `clang` 与 `make` 可用，每次修改完 `harris_image.c` 或 `panorama_image.c` 后运行仓库自带的 `./main test hw1`、`./main test hw2`、`./main test hw3` 及时核对数值正确性；若 C 指针基础薄弱，可先在 [计算机系统基础](../计算机系统基础/CSAPP-Systems.md) 快速补课。

## 课程资源

* **UW CSE 455 (Winter 2024) 官方课程主页**：<https://courses.cs.washington.edu/courses/cse455/24wi/>
* **官方完整讲义目录（PDF 课件）**：<https://courses.cs.washington.edu/courses/cse455/24wi/notes.html>
* **2024 Winter 公开作业、测试图像与 `src/test.c` 仓库（GitHub）**：<https://github.com/UW-CSE-455-2024WI/Homework>
* **同抽屉与关联衔接**：[计算机视觉导览](./index.md) ｜ [Stanford CS231N](./CS231N.md) ｜ [UMich EECS 498 (历史视频参考)](./EECS498.md) ｜ [UW 培养方案](../培养方案与学科标准/UMich-UW-Waterloo.md)
