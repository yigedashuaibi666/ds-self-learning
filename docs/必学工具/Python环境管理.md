# Python 环境与依赖管理 (uv & Conda)

> **建议时机**：第一周必配 ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：基础命令行操作（见 [Shell 与命令行工作流](./Shell.md)）
* **适用工具**：`uv`（Astral）、`pyproject.toml` + `uv.lock`、`Miniforge`（`conda` / `mamba`）
* **上手难度**：🌟
* **预计投入**：3～5 小时
* **核心入口**：[uv 官方文档 (Astral)](https://docs.astral.sh/uv/) ｜ [Miniforge (开源 Conda-forge 发行版)](https://github.com/conda-forge/miniforge)

## 为什么值得花时间学

数据科学项目高度依赖带底层 C++、Fortran 或 CUDA 编译扩展的科学计算包（例如 `NumPy`、`SciPy`、`PyTorch`、`LightGBM`、`Stan`）。如果把所有课程作业和个人项目的依赖都直接用全局 `pip install` 装在系统 Python 里，很快就会遇到“为了跑课程 B 升级了 NumPy 2.x，结果课程 A 的旧代码全部报错崩溃”的依赖冲突。

做好环境隔离的核心原则只有一条：**每个独立项目或课程拥有各自专属的虚拟环境与锁文件（Lockfile），绝不污染系统全局 Python**。

## 核心能力与高频操作清单

### 1. 日常首选：`uv` 现代工作流

对于 90% 以上的纯 Python 与主流数据科学项目（含 Pandas、Scikit-Learn、PyTorch、Jupyter），推荐使用 Rust 编写的新一代包与环境管理工具 `uv`。它把 Python 版本管理、虚拟环境创建、依赖解析与锁文件统一进一套高速命令中，显著快于传统 `pip + venv + poetry` 组合：

```bash
# 1. 初始化项目并指定 Python 版本（自动生成 pyproject.toml）
uv init ds-project --python 3.12
cd ds-project

# 2. 添加项目依赖（自动创建 .venv、解析冲突并生成精确的 uv.lock）
uv add numpy pandas polars scikit-learn matplotlib
uv add --dev pytest ruff ipykernel

# 3. 无需手动 source activate，直接在该项目环境中运行脚本或测试
uv run python src/train.py
uv run pytest

# 4. 他人克隆你的仓库后，一条命令即可还原完全一致的环境
uv sync
```

* 把 `pyproject.toml` 与 `uv.lock` 提交进 [Git 仓库](./Git.md)，同时把 `.venv/` 写进 `.gitignore`，即可在跨机器切换时稳定复现依赖版本。

### 2. 何时选用 `Miniforge`（Conda / Mamba）

当项目需要大量非 Python 的系统级二进制科学计算库——例如地理空间分析栈（`GDAL`、`GEOS`）、生物信息学工具链、特定版本 R + Python 混合环境，或需要由包管理器统一接管底层编译库时，`Conda-forge` 生态依然省心：

* **避开臃肿且涉及商业许可争议的默认 Anaconda 安装器**，优先选择社区维护的轻量开源发行版 [Miniforge](https://github.com/conda-forge/miniforge)（默认源即为 `conda-forge`，并内置解析速度更快的 `mamba`）。
* 为每个项目显式指定环境名和 Python 版本（`conda create -n geo-ds python=3.12 gdal geopandas`），并通过 `conda env export --from-history > environment.yml` 记录显式安装的顶层依赖，而不是导出一份夹杂操作系统专属底包的冗长清单。

### 3. 常见核验命令

一旦在 Notebook 或终端里发现“明明装了包却提示 `ModuleNotFoundError`”，大概率是装错了环境，立刻按两步定位：

1. 在终端运行 `which python`（Windows PowerShell 用 `Get-Command python`）查看当前激活的解释器路径；
2. 在 Python 或 Notebook 单元格内运行 `import sys; print(sys.executable)`，确认它指向当前项目的 `.venv` 或目标 Conda 环境（Kernel 切换详见 [Jupyter 与 VS Code](./Jupyter与VSCode.md)）。

## 常见误区与避坑建议

* **在系统全局或 Conda `base` 环境里直接装一堆项目包**：`base` 环境只用来管理包管理器自身，一旦被各种课程包撑乱，卸载和排查成本很高。新建项目前先建隔离环境，试完即弃也毫无负担。
* **随意混用 `conda install` 与 `pip install`**：在 Conda 环境里尽量先用 `conda` / `mamba` 装完所有基础编译包，只在最后不得已时再用 `pip` 补充纯 Python 包；更推荐在普通 Python 项目里彻底切换至单一的 `uv` 工具链，省去双包管理器互相覆盖的隐患。
* **忽略 GPU 与 CUDA 驱动匹配**：安装 `PyTorch` 等深度学习框架前，先在终端运行 `nvidia-smi` 确认显卡驱动支持的最高 CUDA 版本，再对照 PyTorch 官网给出的对应索引源（如 `cu124`）通过 `uv` 配置安装，不要无脑装默认的 CPU 轮子。

## 参考资源与延伸阅读

* **uv 官方文档 (Astral)**：<https://docs.astral.sh/uv/>
* **Miniforge（轻量开源 Conda-forge 发行版）**：<https://github.com/conda-forge/miniforge>
* **同抽屉与关联衔接**：[必学工具总览](./index.md) ｜ [Jupyter 与 VS Code 协同](./Jupyter与VSCode.md) ｜ [Docker 容器基础](./Docker.md) ｜ [可复现数据科学与科研软件工程](../软件工程/Data-SWE-Reproducibility.md) ｜ [一个仅供参考的 DS 学习规划](../DS学习规划.md)
