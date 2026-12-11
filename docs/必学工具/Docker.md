# Docker 容器与可复现计算环境

> **建议时机**：进阶项目再学 ｜ **最近核验**：2026-12

## 基本信息

* **先修要求**：基础 Linux 命令行（[Shell 与命令行工作流](./Shell.md)）与依赖隔离概念（[Python 环境管理](./Python环境管理.md)）
* **适用工具**：`Docker`、`Dockerfile`、`docker compose`、`VS Code Dev Containers`
* **上手难度**：🌟🌟
* **预计投入**：8～12 小时（理解镜像/容器模型并亲手打包一个数据科学项目）
* **核心入口**：[Docker 官方入门指南](https://docs.docker.com/get-started/) ｜ [必学工具总览](./index.md)

## 为什么值得花时间学

[uv 或 Miniforge](./Python环境管理.md) 已经能解决大多数 Python 第三方包的版本锁定，但它们管不到操作系统层面的差异：比如本机是 macOS ARM 芯片而服务器是 Ubuntu x86，或者项目同时依赖特定版本的系统 C++ 编译器、PostgreSQL 数据库、CUDA 运行库、LaTeX 引擎和 Python 环境。这时常会出现“依赖列表一模一样，换台机器还是编译失败或数值结果不一致”。

Docker 通过轻量级操作系统容器把“底层 Linux 系统库 + 语言运行时 + 锁定好的项目依赖”打包成一份不可变镜像（Image）。无论是在科研中落实 David Donoho 倡导的“无摩擦可复现性”（详见 [Donoho 与学科边界讨论](../培养方案与学科标准/Donoho-Foundations.md)），还是在工程里把训练好的机器学习模型封装为在线 API 服务，Docker 都是行业通用的标准交付载体。

## 核心能力与高频操作清单

### 1. 厘清三个核心概念

* **Dockerfile**：一份纯文本“菜谱”，声明从哪个基础镜像出发、安装哪些系统库与 Python 依赖、设置什么默认启动命令。
* **镜像（Image）**：按 Dockerfile 构建出的只读模板快照，可以推送到镜像仓库供他人一键拉取。
* **容器（Container）**：镜像运行起来的独立实例；容器销毁后内部临时改动不会留存，因此需要把本地代码目录或数据目录通过**卷挂载（`-v`）**映射进容器。

### 2. 数据科学最小可用 `Dockerfile` 范例

结合 `uv` 锁文件，写一份分层清晰、缓存友好的数据科学项目镜像非常紧凑：

```dockerfile
# 选用轻量官方 Python 基础镜像
FROM python:3.12-slim

# 引入 uv 二进制用于高速确定性安装
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

WORKDIR /app

# 先只拷贝依赖声明与锁文件，充分利用 Docker 构建层缓存
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

# 再拷贝项目源码
COPY src/ ./src/

# 默认执行入口
CMD ["uv", "run", "python", "src/run_pipeline.py"]
```

常用构建与运行命令：

```bash
# 构建镜像
docker build -t ds-pipeline:v1 .

# 运行容器并将本地 data/ 目录以只读方式挂载进容器，输出写到 results/
docker run --rm \
  -v "$(pwd)/data:/app/data:ro" \
  -v "$(pwd)/results:/app/results" \
  ds-pipeline:v1
```

### 3. `.dockerignore` 与 `Dev Containers`

* **编写 `.dockerignore`**：和 [`.gitignore`](./Git.md) 同理，务必把 `.venv/`、`.git/`、`data/raw/`、大型权重文件与 `.env` 密钥排除在构建上下文之外，否则构建速度会变慢且容易把敏感凭证打进镜像层。
* **搭配 `VS Code Dev Containers`**：在项目下放置 `.devcontainer/devcontainer.json`，团队成员或复现者用 VS Code 打开仓库后，编辑器会自动在容器内拉起隔离好的完整开发环境与终端，彻底免去“先花半天配环境才能跑代码”的烦恼。
* **多服务编排（`docker compose`）**：当项目需要同时起一个 PostgreSQL 数据库（参考 [数据库系统](../数据库系统/index.md)）和一套 Python 分析脚本时，用一份 `docker-compose.yml` 即可一键拉起全部依赖服务。

## 常见误区与避坑建议

* **把几十 GB 原始数据或模型权重直接 `COPY` 进镜像**：镜像只负责打包代码与运行环境，数据应始终通过运行时的挂载卷（Volume）或对象存储读取；否则每次改一行代码都得重新打包和传输庞大镜像。
* **在还没跑通单机虚拟环境时就急着上 Docker**：工具按需渐进。第一周入门先用好 [uv](./Python环境管理.md) 和 [VS Code](./Jupyter与VSCode.md)，等你准备做可一键复现的完整毕业/科研项目、连接数据库服务或部署模型 API（参考 [Full Stack DL & MLOps](../机器学习系统/FSDL.md)）时，再集中用周末学完 Docker 即可。
* **忽略容器内权限与架构差异**：在 Apple Silicon（ARM64）Mac 上构建的镜像直接丢到 Linux x86_64 服务器上无法原生运行，跨平台发布时需指定 `--platform linux/amd64`；另外在 Linux 主机挂载写文件时注意容器默认 `root` 用户可能造成宿主机输出目录权限锁死，可通过 `--user $(id -u):$(id -g)` 规避。

## 参考资源与延伸阅读

* **Docker 官方入门指南**：<https://docs.docker.com/get-started/>
* **同抽屉与关联衔接**：[必学工具总览](./index.md) ｜ [Shell 与命令行工作流](./Shell.md) ｜ [Python 环境管理](./Python环境管理.md) ｜ [可复现数据科学与科研软件工程](../软件工程/Data-SWE-Reproducibility.md) ｜ [一个仅供参考的 DS 学习规划](../DS学习规划.md)
