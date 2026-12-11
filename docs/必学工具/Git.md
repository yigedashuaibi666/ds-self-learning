# Git 与 GitHub 协同与版本控制

> **建议时机**：第一周必配 ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：基础命令行操作（见 [Shell 与命令行工作流](./Shell.md)）
* **适用工具**：`Git`、`GitHub`、`.gitignore`、`SSH`
* **上手难度**：🌟🌟
* **预计投入**：8～12 小时（1 天掌握个人高频流程，结合实际项目逐步熟悉分支协作）
* **核心入口**：[MIT Missing Semester: Git](https://missing.csail.mit.edu/2020/version-control/) ｜ [Learn Git Branching 交互闯关](https://learngitbranching.js.org/?locale=zh_CN) ｜ [Pro Git 中文版](https://git-scm.com/book/zh/v2)

## 为什么值得花时间学

如果没有版本控制，数据分析项目很快就会演变成满目录的 `model_v2.py`、`analysis_final_最终版_改图表.ipynb`。一旦改坏某个特征函数导致指标异常下降，既说不清上周能跑通的那版改了哪几行，也没法安全退回基线。

Git 用快照和分支记录每一次代码与实验配置的演进，让你在尝试新特征、换模型结构或重构清洗脚本时毫无后顾之忧。借助 GitHub，你可以把课程作业、复现实验与端到端数据项目整理成公开、可追溯的个人作品集，这也是后续学习 [可复现数据科学与科研软件工程](../软件工程/Data-SWE-Reproducibility.md) 的基础组件。

## 核心能力与高频操作清单

### 1. 个人项目日常高频工作流

日常开发中最常用的流程只有五步：建分支试验 → 查看改动 → 暂存与提交 → 推送远端 → 合并回主分支：

```bash
# 1. 初始化或拉取仓库，新建功能/实验分支（避免直接在 main 上反复试错）
git checkout -b feat/add-feature-pipeline

# 2. 写完阶段性逻辑后，先检查哪些文件被修改、具体改了什么
git status
git diff

# 3. 只暂存确有意义的文件并写清改动动机
git add src/features.py tests/test_features.py
git commit -m "feat: add rolling window lag features without future leakage"

# 4. 推送至 GitHub 并在验证通过后合并
git push -u origin feat/add-feature-pipeline
```

### 2. 数据科学专属 `.gitignore` 防护线

在第一次执行 `git add` 之前，务必在仓库根目录放好 `.gitignore`。数据科学项目有三类文件**严禁提交到 Git 历史**：

```gitignore
# 1. 原始大体积数据、模型权重与缓存（Git 只适合管理纯文本源码）
data/raw/
data/processed/
*.csv
*.parquet
*.pt
*.ckpt

# 2. 本地虚拟环境与编辑器缓存
.venv/
__pycache__/
.ipynb_checkpoints/
.DS_Store

# 3. 密钥与环境变量文件（一旦误推公开仓库必须立刻作废重签）
.env
*.pem
secrets.json
```

### 3. 回退、查错与同步技巧

* **精准回退**：想丢弃未提交的本地乱改用 `git restore <file>`；想安全撤销已经推送到远端的某次错误提交，用 `git revert <commit>`（生成一条反向新提交，不改写公共历史）而不是盲目强推 `git push --force`。
* **排查哪次改动引入了 Bug**：遇到模型指标突然变差但不知道是哪次提交导致的，用 `git log --oneline -n 15` 查历史，必要时用 `git bisect` 二分定位罪魁祸首。
* **管理 Notebook 差异**：原始 `.ipynb` 是带图片 Base64 输出的 JSON 文件，直接 `git diff` 非常难读；建议在提交前清理输出单元，或配合 [Jupyter 与 VS Code](./Jupyter与VSCode.md) 中提到的 `Jupytext` / `nbstripout` 管理干净的源码差异。

## 常见误区与避坑建议

* **用 `git add .` 盲目打包所有文件**：这是把几百 MB CSV、`.venv` 虚拟环境目录或 API Key 误推上 GitHub 的头号原因。一旦大文件进了 Git 提交历史，即便在后续提交里删除它，仓库体积依然不会缩小；养成每次提交前先跑 `git status` 检查清单的习惯。
* **把 Git 当成网盘，做完整个项目才提交一次 `"update"`**：单次包含几十个文件的巨型提交既无法回滚，也看不出实验迭代脉络。每完成一个独立小步骤（清洗函数通过测试、加入一组新特征、修复某个图表标注）就做一次小粒度提交。
* **遇到合并冲突就删库重克隆**：冲突只是 Git 提醒你“两个分支改了同一处代码，请人工决定保留哪份”。打开冲突文件找到 `<<<<<<<` / `=======` / `>>>>>>>` 标记（或在 VS Code 冲突编辑器中点选合并），修改保存后重新 `git add` 和 `git commit` 即可；建议先花 1 小时通关 [Learn Git Branching](https://learngitbranching.js.org/?locale=zh_CN) 建立分支指针直觉。

## 参考资源与延伸阅读

* **MIT Missing Semester: Version Control (Git)**：<https://missing.csail.mit.edu/2020/version-control/>
* **Learn Git Branching（交互式可视化闯关教程）**：<https://learngitbranching.js.org/?locale=zh_CN>
* **Pro Git 官方免费中文版**：<https://git-scm.com/book/zh/v2>
* **同抽屉与关联衔接**：[必学工具总览](./index.md) ｜ [Python 环境管理](./Python环境管理.md) ｜ [可复现数据科学与科研软件工程](../软件工程/Data-SWE-Reproducibility.md) ｜ [一个仅供参考的 DS 学习规划](../DS学习规划.md)
