# 本地设置 🖥️

**如果你希望在自己的笔记本电脑上运行所有内容，请使用本指南.**   
你有两种选择： **(A) 原生 Python + 虚拟环境** 或 **(B) 使用 Docker 的 VS Code 开发容器**.  
选择你觉得更简单的方式即可，两种方式都可以完成相同的课程。

## 1. 先决条件

| 工具               | 版本 / 备注                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (下载地址： <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) 用于第 6–9 课和第 11 课中的 TypeScript 示例 |
| **Git**            | 最新版 (随 Xcode 提供 / Git for Windows / Linux 包管理器)                   |
| **VS Code**        | 可选，但推荐安装 <https://code.visualstudio.com>                             |
| **Docker Desktop** | <em>仅</em> 用于选项 B。免费安装： <https://docs.docker.com/desktop/>                |

> 💡 <strong>提示</strong> – 在终端中验证工具：  
> `python --version`, `git --version`, `docker --version`, `code --version`  

对于 TypeScript 示例，请在安装依赖项之前检查 `node --version` 。在每个示例目录中运行 `npm ci`, `npm run build`，以及 `npm start`。请保留附带的 TypeScript 5 编译器：这些示例使用 `ts-node`，它需要 TypeScript 7 不提供的编译器 API。

## 2. 选项 A – 原生 Python (最快)

### 步骤 1 克隆此仓库

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 步骤 2 创建并激活虚拟环境

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ 提示符现在应以 (.venv)开头，这表示你已进入虚拟环境。

### 步骤 3 安装依赖项

```bash
pip install -r requirements.txt
```

跳转至第 3 节： [API 密钥](#3-add-your-api-keys)

## 2. 选项 B – VS Code 开发容器 (Docker)

我们为此仓库和课程配置了一个 [开发容器](https://containers.dev?WT.mc_id=academic-105485-koreyst) ，其中包含支持 Python3、.NET、Node.js 和 Java 开发的 Universal 运行时。相关配置定义在 `devcontainer.json` 文件中，该文件位于此仓库根目录下的 `.devcontainer/` 文件夹中。

>**为什么选择此方式?**
>与 Codespaces 环境完全相同；不会出现依赖版本偏差。

### 步骤 0 安装额外工具

Docker Desktop – 确认 ```docker --version``` 可正常运行。
VS Code Remote – Containers 扩展 (ID：ms-vscode-remote.remote-containers).

### 步骤 1 在 VS Code 中打开仓库

文件 ▸ 打开文件夹… → generative-ai-for-beginners

VS Code 检测到 .devcontainer/ 并弹出提示。

### 步骤 2 在容器中重新打开

点击“在容器中重新打开”。Docker 会构建镜像 (首次约需 3 分钟).
当终端提示符出现时，你就进入了容器。

## 2. 选项 C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) 是一个轻量级安装程序，可用于安装 [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)、Python 以及一些软件包。
Conda 本身是一个包管理器，可以轻松设置和切换不同的 Python [<strong>虚拟环境</strong>](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) 及软件包。它也便于安装无法通过以下方式获取的软件包： `pip`.

### 步骤 0 安装 Miniconda

按照 [MiniConda 安装指南](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) 进行设置。

```bash
conda --version
```

### 步骤 1 创建虚拟环境

创建一个新的环境文件 (*environment.yml*)。如果你使用 Codespaces 跟随操作，请在 `.devcontainer` 目录中创建该文件，即 `.devcontainer/environment.yml`.

### 步骤 2 填写环境文件

将以下代码片段添加到你的文件中：  `environment.yml`

```yml
name: <environment-name>
channels:
 - defaults
 - microsoft
dependencies:
- python=<python-version>
- openai
- python-dotenv
- pip
- pip:
    - azure-ai-ml

```

### 步骤 3 创建 Conda 环境

在命令行中运行以下命令/终端

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

如果遇到任何问题，请参阅 [Conda 环境指南](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) 。

## 2 选项 D – 经典 Jupyter / Jupyter Lab (在浏览器中)

> **适合谁?**  
> 喜欢经典 Jupyter 界面或希望不使用 VS Code 运行笔记本的任何人。  

### 步骤 1 确保已安装 Jupyter

要在本地启动 Jupyter，请打开终端/命令行，进入课程目录并执行：

```bash
jupyter notebook
```

或者

```bash
jupyterhub
```

这将启动一个 Jupyter 实例，访问它的 URL 会显示在命令行窗口中。

访问该 URL 后，你应该能看到课程大纲，并可以导航到任意 `*.ipynb` 文件。例如， `08-building-search-applications/python/oai-solution.ipynb`.

## 3. 添加 API 密钥

构建任何类型的应用程序时，保护 API 密钥的安全都很重要。我们建议不要将任何 API 密钥直接存储在代码中。将这些信息提交到公共仓库可能导致安全问题，如果被恶意人员使用，甚至可能产生意外费用。
以下是分步指南，介绍如何为 Python 创建 `.env` 文件并添加 Microsoft Foundry Models 凭据：

> **注意:** 本指南使用 [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [第 17 课](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 要求 Python 3.11+，并使用 Microsoft Entra ID 身份验证，而不是模型 API 密钥；请按照该课程中的设置说明操作。如果希望完全离线工作，请参阅 [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. <strong>进入项目目录</strong>: 打开终端或命令提示符，进入项目的根目录，即你想要创建 `.env` 文件的位置。

   ```bash
   cd path/to/your/project
   ```

2. **创建 `.env` 文件**: 使用你喜欢的文本编辑器创建一个新文件，命名为 `.env`。如果使用命令行，可以使用 `touch` (在基于 Unix 的系统上) 或 `echo` (在 Windows 上):

   基于 Unix 的系统：

   ```bash
   touch .env
   ```

   Windows：

   ```cmd
   echo . > .env
   ```

3. **编辑 `.env` 文件**: 在文本编辑器中打开 `.env` 文件 (例如 VS Code、Notepad++ 或其他编辑器)。将以下行添加到文件中，并将占位符替换为实际的 Microsoft Foundry 项目终结点和 API 密钥：

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. <strong>保存文件</strong>: 保存更改并关闭文本编辑器。

5. **安装 `python-dotenv`**: 如果尚未安装，你需要安装 `python-dotenv` 包，以便将 `.env` 文件中的环境变量加载到 Python 应用程序中。可以使用以下命令安装： `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **在 Python 脚本中加载环境变量**: 在 Python 脚本中，使用 `python-dotenv` 包从 `.env` 文件中加载环境变量：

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

完成了! 你已成功创建 `.env` 文件，添加 Microsoft Foundry Models 凭据，并将其加载到 Python 应用程序中。

🔐 切勿提交 .env，它已包含在 .gitignore 中。
完整的提供商说明位于 [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. 接下来做什么？

| 我想要……          | 前往……                                                                  |
|---------------------|-------------------------------------------------------------------------|
| 开始第 1 课      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| 设置 LLM 提供商 | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| 认识其他学习者 | [加入我们的 Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. 故障排除

| 问题                                   | 解决方法                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | 将 Python 添加到 PATH，或在安装后重新打开终端            |
| `pip` 无法构建 wheel 包 (Windows)       | `pip install --upgrade pip setuptools wheel` 然后重试。        |
| `ModuleNotFoundError: dotenv`             | 运行 `pip install -r requirements.txt` (环境未安装).   |
| Docker 构建失败 <em>空间不足</em>        | Docker Desktop ▸ <em>设置</em> ▸ <em>资源</em> → 增加磁盘大小。 |
| VS Code 不断提示重新打开         | 你可能同时启用了两种选项；请选择一种 (venv <strong>或</strong> 容器)|
| OpenAI 401 / 429 错误                   | 检查 `OPENAI_API_KEY` 的值 / 请求速率限制。             |
| 使用 Conda 时出错                        | 使用以下方式安装 Microsoft AI 库： `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->