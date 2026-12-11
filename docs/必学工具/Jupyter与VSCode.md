# Jupyter 与 VS Code 高效协同工作流

> **建议时机**：第一周必配 ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：基础环境隔离概念（见 [Python 环境管理](./Python环境管理.md)）
* **适用工具**：`VS Code`、`Jupyter` 插件、`Python Debugger`、`Jupytext`、`pytest`、`ruff`
* **上手难度**：🌟
* **预计投入**：4～6 小时
* **核心入口**：[VS Code Data Science 官方指南](https://code.visualstudio.com/docs/datascience/overview) ｜ [必学工具总览](./index.md)

## 为什么值得花时间学

Jupyter Notebook 把代码单元、文字说明、表格预览与交互图表放在同一个画布里，做探索性数据分析（EDA）和快速验证建模假设非常顺手。但几乎每个数据科学学习者都踩过 Notebook 的典型坑：在单元格之间反复上下跳着执行，内存中残留着早已被删掉的旧变量，当下看着能跑通，第二天重启内核从头执行却全线报错；或者把 1500 行清洗、特征和训练逻辑全部塞进一个 `.ipynb`，既难以复用也无法做版本比对。

解决这个矛盾并不需要抛弃 Notebook，而是在 **VS Code** 中建立清晰分工：**用 Notebook 做薄探索与可视化展示，把稳定逻辑及时抽离进 `.py` 模块，并配合断点调试器与自动化测试管理质量**。

## 核心能力与高频操作清单

### 1. VS Code 最小必装插件与内核绑定

* 在 VS Code 扩展市场只需安装官方核心套件：**Python**、**Jupyter**（用于原生编辑与运行 `.ipynb`）以及 **Ruff**（代码格式化与静态检查）；需要远程连实验室 Linux 服务器时再加装 **Remote - SSH**。
* 打开项目目录后，在 Notebook 右上角点击 `Select Kernel`，务必明确选中当前项目通过 [uv 或 Miniforge](./Python环境管理.md) 创建的局部虚拟环境（例如 `.venv/bin/python`），不要随意连到全局系统 Python。
* 开启 VS Code 的 **Variables（变量面板）** 与 **Data Viewer**，可直接像电子表格一样按列排序、过滤并检查 `DataFrame` 缺失值和数据类型，比满屏幕写 `print(df.head())` 高效得多。

### 2. “探索在 Notebook，沉淀进 `.py`”的协作结构

一个清晰的中小型分析仓库，通常将探索与核心逻辑拆开：

```text
my-ds-project/
├── src/myproj/
│   ├── cleaning.py      # 稳定的数据清洗与口径校验函数
│   └── features.py      # 特征构造逻辑（供多组实验复用）
├── notebooks/
│   └── 01_eda.ipynb     # 仅调用 src/ 函数，聚焦画图与分析结论
└── tests/
    └── test_cleaning.py # 用 pytest 覆盖空值、重复主键等边界情形
```

* 在 Notebook 顶部加上自动重载魔法命令，这样在右侧分屏修改 `src/*.py` 后，左侧 Notebook 无需重启内核就能立刻生效：

```python
%load_ext autoreload
%autoreload 2
```

### 3. 断点调试与 `Jupytext` 版本友好同步

* **告别满地 `print()` 排错**：在 `.py` 文件或 VS Code Notebook 单元格行号左侧点下红色断点，选择 `Debug Cell` 或按 `F5` 启动调试器；单步执行时可直接悬停查看矩阵维度（`shape`）、数值分布与条件分支走向，排查广播错位或 `NaN` 传播非常直观。
* **解决 `.ipynb` 的 Git 审查难题**：若项目需要多人审阅 Notebook 或在 [Git](./Git.md) 中清晰追踪改动，可以引入 `Jupytext` 将 `.ipynb` 配对同步为纯文本 `.py`（Percent 格式），或提交前在 VS Code 点击 `Clear All Outputs` 清理笨重的二进制图像缓存。

## 常见误区与避坑建议

* **提交或汇报前不跑“Restart & Run All”**：这是 Notebook 隐藏状态 Bug 的最大温床。每次做完一个分析阶段，务必点击 **Restart Kernel and Run All Cells**，确保代码从第一格到最后一格按顺序执行完全通过且结果与刚才一致。
* **在 Notebook 里硬编码本机绝对路径**：诸如 `C:/Users/Alice/Desktop/data.csv` 换台电脑就会立刻失效。统一使用 `pathlib.Path` 结合项目根目录相对路径（或将核心包通过 `pyproject.toml` 以可编辑模式安装，详见 [可复现数据科学与科研软件工程](../软件工程/Data-SWE-Reproducibility.md)）。
* **把探索脚本和正式交付报告混在一起**：给导师或合作者交付最终可读报告时，不建议直接发一份夹杂几十行报错和草稿代码的 `.ipynb`；可将成熟结果迁移到 [Markdown 与 Quarto](./文档与排版.md) 生成整洁的 HTML 或 PDF 动态文档。

## 参考资源与延伸阅读

* **VS Code Data Science 官方指南**：<https://code.visualstudio.com/docs/datascience/overview>
* **同抽屉与关联衔接**：[必学工具总览](./index.md) ｜ [Python 环境管理](./Python环境管理.md) ｜ [Git 与 GitHub](./Git.md) ｜ [文档与排版](./文档与排版.md) ｜ [一个仅供参考的 DS 学习规划](../DS学习规划.md)
