# Shell 与命令行工作流

> **建议时机**：第一周必配 ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：无（建议同步查看 [必学工具总览](./index.md) 与 [MIT Missing Semester](../编程入门/Missing-Semester.md)）
* **适用工具**：`Bash` / `Zsh` / Unix CLI（`head`、`wc`、`grep`/`rg`、`cut`、`awk`、`sort`、`uniq`、`jq`、`ssh`、`tmux`）
* **上手难度**：🌟🌟
* **预计投入**：6～10 小时（熟练常用导航与文本管道约 1 个周末）
* **核心入口**：[MIT Missing Semester](https://missing.csail.mit.edu/) ｜ [Data Science at the Command Line 免费全书](https://datascienceatthecommandline.com/)

## 为什么值得花时间学

数据科学日常常会遇到几百 MB 甚至几个 GB 的原始日志、CSV 导出表或 JSONL 文本语料。如果每次只想看前十行结构、统计行数、筛选特定错误记录或检查某列取值分布，都要打开 Jupyter 并用 `Pandas` 把整个文件读进内存，往往既耗费等待时间又容易直接撑爆内存。用几条 Unix 命令行工具通过管道（`|`）串起来流式扫描，几秒钟就能拿到结果。

另一方面，几乎所有高校实验室集群、云服务器与 GPU 训练机都运行在 Linux 命令行环境中，没有图形界面。尽早习惯在终端里导航目录、管理后台任务并通过 `SSH` 连接远程主机，能让你在后续接触大规模数据处理、数据库与深度学习训练时少走很多弯路。

## 核心能力与高频操作清单

### 1. 基础环境准备

* **macOS 与 Linux**：系统自带终端（默认 `Zsh` 或 `Bash`），开箱即可使用。
* **Windows**：优先安装 **WSL 2（Ubuntu）** 并在其中完成数据科学命令行操作，避免长期纠缠于旧版 `cmd` 的路径与工具差异；仅做基础操作时也可搭配 `Git Bash`。

### 2. 数据探查高频管道命令

面对陌生大文件，先用只读流式命令摸清结构，再决定如何写 Python 清洗脚本：

```bash
# 查看文件大小、总行数与前 5 行表头
ls -lh raw_events.csv
wc -l raw_events.csv
head -n 5 raw_events.csv

# 统计 CSV 第 3 列（假设逗号分隔）的频次分布并取 Top 10
cut -d',' -f3 raw_events.csv | tail -n +2 | sort | uniq -c | sort -nr | head -n 10

# 快速在日志目录递归检索关键词并显示行号（若已装 ripgrep 则用 rg）
grep -rn "OutOfMemoryError" ./logs/

# 用 awk 按条件过滤数值列并计算均值
awk -F',' 'NR>1 && $4 > 100 {sum += $4; n++} END {print "count:", n, "mean:", sum/n}' sales.csv

# 用 jq 抽查 JSONL 语料前 3 条记录中的特定字段
head -n 3 corpus.jsonl | jq '{id: .doc_id, len: (.text | length)}'
```

### 3. 远程服务器与长任务管理

* **免密 SSH 登录**：生成 SSH 密钥对（`ssh-keygen -t ed25519`）并将公钥写入远程主机 `~/.ssh/authorized_keys`，在本地 `~/.ssh/config` 配置主机别名后，只需 `ssh gpu-box` 即可连接。
* **端口转发**：远程启动 Jupyter 或 TensorBoard 后，用 `ssh -L 8888:localhost:8888 gpu-box` 将远端端口安全映射到本地浏览器访问。
* **断线不中断任务（`tmux`）**：跑模型训练或长时间数据清洗前先开启 `tmux new -s exp1`，即便笔记本合盖或 Wi-Fi 断线，远程进程也会继续执行；重新登录后用 `tmux attach -t exp1` 恢复现场。
* **环境变量与退出状态**：理解 `PATH` 如何决定终端执行哪个 `python`，排查环境冲突时第一时间运行 `which python` 核对当前解释器路径（详见 [Python 环境管理](./Python环境管理.md)）。

## 常见误区与避坑建议

* **对高危删除与重定向保持警惕**：`rm -rf` 不会经过回收站，且 `>` 会直接覆盖已有文件内容。批量清理或重命名文件前，先用 `ls` 或 `echo` 预览通配符匹配到的目标列表，确认无误再执行操作；对原始数据目录养成“只读存放、结果写到新目录”的习惯。
* **遇到带引号与换行的复杂 CSV 别硬写 `awk` / `cut`**：简单的 `cut -d','` 无法正确解析字段内部自带逗号（如 `"San Francisco, CA"`）的 CSV。探索简单日志用 `cut` / `awk` 足够快，遇到复杂转义表格则改用 `xsv` / `DuckDB` CLI 或 Python 处理。
* **不必一次性背诵全部 Shell 语法**：先掌握文件导航、重定向与管道、常见文本筛选以及 `SSH` + `tmux` 就足够应付 90% 的数据科学场景；系统原理建议穿插观看 [MIT Missing Semester](../编程入门/Missing-Semester.md) 的前几讲。

## 参考资源与延伸阅读

* **MIT Missing Semester: Course Overview + The Shell**：<https://missing.csail.mit.edu/>
* **Data Science at the Command Line（官方免费开源全书）**：<https://datascienceatthecommandline.com/>
* **同抽屉与关联衔接**：[必学工具总览](./index.md) ｜ [Git 与 GitHub](./Git.md) ｜ [Docker 容器基础](./Docker.md) ｜ [一个仅供参考的 DS 学习规划](../DS学习规划.md)
