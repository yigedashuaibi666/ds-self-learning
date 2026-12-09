# Python 环境与依赖管理 (uv & Conda)

## 课程简介

* **先修要求**：基础命令行操作
* **编程语言 / 技术栈**：`uv / Conda (Miniforge) / pyproject.toml`
* **课程难度**：🌟
* **预计学时**：3～5 小时

数据科学项目高度依赖底层 C++/Fortran/CUDA 编译包（NumPy、PyTorch、SciPy），全局混装必陷入版本冲突地狱。掌握新一代极速包管理器 `uv`（以及需要管理非 Python 二进制依赖时的 `Miniforge/Mamba`），通过锁文件实现无摩擦环境复现。

!!! note "初版卡片 · 持续迭代中"
    本页面初版由 AI 辅助整理核心定位、先修依赖与官方资源入口；更详尽的各章 Lab 通关攻略与真实踩坑笔记将在后续实际修读过程中持续重写与更新，也欢迎通过 Issue / PR 批评指正或补充经验。

## 课程资源

* **uv 官方文档 (Astral)**：<https://docs.astral.sh/uv/>
* **Miniforge (轻量开源 Conda-forge 发行版)**：<https://github.com/conda-forge/miniforge>
