# 本地设置 🖥️

**如果你更喜欢在自己的笔记本电脑上运行所有内容，请使用本指南.**   
你有两种选择： **(A) 原生 Python + 虚拟环境** 或 **(B) 使用 Docker 的 VS Code 开发容器**.  
选择你觉得更简单的方式——两种方式都能完成相同的课程。

**本地代码与本地推理是两回事.** 以下选项会在你的计算机上安装课程
工具；云端示例仍需要相应的服务提供商。若要在设备上进行
推理，请使用原生环境和 [Foundry Local 诊断](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces 无法访问你笔记本电脑的 loopback 地址，而容器的
`localhost` 指的是该容器，而不是主机。

## 1. 先决条件

| 工具               | 版本 / 备注                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) 推荐；最低要求为 Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) 用于第 6–9 课和第 11 课中的 TypeScript 示例 |
| **Git**            | 最新版本 (随 Xcode 一起提供 / 适用于 Windows 的 Git / Linux 软件包管理器)                   |
| **VS Code**        | 可选，但建议安装 <https://code.visualstudio.com>                             |
| **Docker Desktop** | <em>仅</em> 适用于选项 B。免费下载： <https://docs.docker.com/desktop/>                |

> 💡 <strong>提示</strong> – 在终端中验证工具：  
> `python --version`, `git --version`, `docker --version`, `code --version`  

对于 TypeScript 示例，请在安装依赖项之前检查 `node --version` 。在每个示例目录中运行 `npm ci`, `npm run build`，以及 `npm start`。请保留附带的 TypeScript 5 编译器：这些示例使用了 `ts-node`，它需要 TypeScript 7 不提供的编译器 API。

Python 3.14 会从 Python 项目获得错误修复和安全修复。Python
3.12 和 3.13 仍会获得安全修复，但不建议作为新环境的
起点。选择解释器时，请查看 [Python 版本状态](https://devguide.python.org/versions/)
。

请从推荐版本开始，而不要假设较新的 Python 版本
对每节课都有可用的软件包。尤其是第 20 课使用的 FAISS 库，
需要有适用于你的 Python 版本和操作系统的构建版本。

## 2. 选项 A – 原生 Python (最快)

### 步骤 1 克隆此仓库

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 步骤 2 创建并激活虚拟环境

首先，运行 `python --version` 以检查终端使用的是哪个解释器。
如果要升级现有环境，请使用较新的 Python 安装创建新环境，
而不是复制旧环境。虚拟环境
可将本课程的软件包与其他项目隔离。

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ 提示符现在应以 (.venv)开头——这表示你已进入虚拟环境。

### 步骤 3 安装依赖项

```bash
python -m pip install -r requirements.txt
python -m pip check
```

如果某节课有自己的 `requirements.txt`，请为该课程创建单独的虚拟环境
并安装该文件。这可以让该课程使用的 SDK 版本保持一致；
例如，第 17 课使用单独固定版本的 Agent Framework 技术栈。

跳至第 3 节了解 [API 密钥](#3-add-your-api-keys)

## 2. 选项 B – VS Code 开发容器 (Docker)

我们使用 [开发容器](https://containers.dev?WT.mc_id=academic-105485-koreyst) 配置了此仓库和课程，其中包含 Universal 镜像的 .NET、Node.js 和 Java 工具，并选择 Python 3.14.11。配置位于 `.devcontainer/devcontainer.json`。打开笔记本时，请选择 **Python (GenAI 课程)** 内核。

>**为什么选择此方案?**
>与 Codespaces 环境相同；不会出现依赖项漂移。

### 步骤 0 安装其他组件

确认 Docker Desktop ```docker --version``` 可以正常运行。
VS Code Remote – Containers 扩展 (ID：ms-vscode-remote.remote-containers).

### 步骤 1 在 VS Code 中打开仓库

文件 ▸ 打开文件夹… → generative-ai-for-beginners

VS Code 会检测到 .devcontainer/ 并弹出提示。

### 步骤 2 在容器中重新打开

点击“在容器中重新打开”。首次构建可能需要几分钟，以安装 Python 和课程软件包。
终端提示符出现后，你就进入了容器。

## 2. 选项 C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) 是一个轻量级安装程序，可用于安装 [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)、Python 以及一些软件包。
Conda 本身是一个软件包管理器，可轻松设置和切换不同的 Python [<strong>虚拟环境</strong>](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) 和软件包。它也便于安装无法通过 `pip`.

### 步骤 0 安装 Miniconda

按照 [MiniConda 安装指南](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) 完成设置。

```bash
conda --version
```

### 步骤 1 创建虚拟环境

使用仓库根目录中提供的 `.devcontainer/environment.yml` 文件。

### 步骤 2 填写环境文件

该文件会选择 Conda 的 `defaults`
频道中最新的 Python 3.14 补丁版本。Conda 软件包可能晚于 Python.org 发布；如果你需要立即使用确切的 Python 3.14.11 解释器，请使用选项 A。
。

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### 步骤 3 创建 Conda 环境

在命令行/终端中运行以下命令

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

如果遇到问题，请参阅 [Conda 环境指南](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) 。

## 2 选项 D – 经典 Jupyter / Jupyter Lab (在浏览器中)

> **适合哪些人?**  
> 适合喜欢经典 Jupyter 界面，或想在不使用 VS Code 的情况下运行笔记本的任何人。  

### 步骤 1 确保已安装 Jupyter

若要在本地启动 Jupyter，请打开终端/命令行，导航到课程目录，然后执行：

```bash
jupyter notebook
```

或者

```bash
jupyterhub
```

这将启动一个 Jupyter 实例，访问该实例所需的 URL 会显示在命令行窗口中。

访问该 URL 后，你应该会看到课程大纲，并能够浏览任意 `*.ipynb` 文件。例如， `08-building-search-applications/python/oai-solution.ipynb`.

## 3. 添加 API 密钥

构建任何类型的应用程序时，确保 API 密钥安全非常重要。我们建议不要将任何 API 密钥直接存储在代码中。将这些信息提交到公共仓库可能会导致安全问题，甚至可能被恶意行为者利用而产生意外费用。
以下是创建 `.env` 文件并为其添加 Microsoft Foundry Models 凭据的分步指南：

> **注意:** 本节介绍如何为基于密钥的 [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 示例配置密钥。如果你的资源禁用了 API 密钥，请勿仅为本课程启用密钥：请使用 [第 06 课的无密钥设置](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) 或 [第 17 课](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)。Foundry Local 无需云密钥，但初次下载模型/运行时需要网络连接，其预览版支持期限尚未确认。

1. <strong>导航到项目目录</strong>: 打开终端或命令提示符，并导航到你要创建 `.env` 文件的项目根目录。

   ```bash
   cd path/to/your/project
   ```

2. **创建 `.env` 文件**: 使用你喜欢的文本编辑器创建一个名为 `.env`的新文件。如果使用命令行，可以使用 `touch` (在基于 Unix 的系统上) 或 `echo` (在 Windows 上):

   基于 Unix 的系统：

   ```bash
   touch .env
   ```

   Windows：

   ```cmd
   echo . > .env
   ```

3. **编辑 `.env` 文件**: 在文本编辑器中打开 `.env` 文件 (（例如 VS Code、Notepad++ 或其他编辑器）)。将以下行添加到文件中，并将占位符替换为你实际的 Microsoft Foundry 项目终结点和 API 密钥：

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. <strong>保存文件</strong>: 保存更改并关闭文本编辑器。

5. **安装 `python-dotenv`**: 如果尚未安装，你需要安装 `python-dotenv` 软件包，以便从 `.env` 文件中将环境变量加载到 Python 应用程序中。你可以使用以下命令安装： `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **在 Python 脚本中加载环境变量**: 在 Python 脚本中，使用 `python-dotenv` 软件包从 `.env` 文件加载环境变量：

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

完成了! 你已成功创建 `.env` 文件，添加了 Microsoft Foundry Models 凭据，并将其加载到 Python 应用程序中。

🔐 切勿提交 .env——它已列入 .gitignore。
完整的服务提供商说明请参阅 [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. 接下来做什么？

| 我想要……          | 前往……                                                                  |
|---------------------|-------------------------------------------------------------------------|
| 开始第 1 课      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| 设置 LLM 提供商 | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| 认识其他学习者 | [加入我们的 Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. 故障排除

| 症状                                   | 解决方法                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | 将 Python 添加到 PATH，或在安装后重新打开终端            |
| `pip` 无法构建 wheel (Windows)       | `pip install --upgrade pip setuptools wheel` 然后重试。        |
| `ModuleNotFoundError: dotenv`             | 运行 `pip install -r requirements.txt` (未安装 env).   |
| Docker 构建失败 <em>空间不足</em>        | Docker Desktop ▸ <em>设置</em> ▸ <em>资源</em> → 增加磁盘大小。 |
| VS Code 一直提示重新打开         | 你可能同时启用了两种选项；请选择一种 (虚拟环境 <strong>或</strong> 容器)|
| OpenAI 401 错误 / 429 错误                   | 检查 `OPENAI_API_KEY` 值 / 请求速率限制。             |
| Conda 找不到所请求的 Python 版本    | 检查所选频道中可用的版本，或使用选项 A 安装 Python.org 发布版。 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->