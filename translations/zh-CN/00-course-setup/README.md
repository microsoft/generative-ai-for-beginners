# 课程入门

非常高兴您开始学习本课程，期待看到您受到启发，用生成式 AI 构建出什么!

为了帮助您顺利学习，本页面介绍了设置步骤、技术要求以及需要时如何获取帮助。

## 设置步骤

开始学习本课程之前，您需要完成以下步骤。

### 1. Fork 此仓库

[将整个仓库 Fork](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) 到您自己的 GitHub 账户，以便修改代码并完成挑战。您还可以 [为此仓库 (🌟) 加星标](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) 以便更轻松地找到它和相关仓库。

### 2. 创建 Codespace

为避免运行代码时出现依赖问题，我们建议在以下环境中学习本课程： [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

在您 Fork 的仓库中： **Code -> Codespaces -> New on main**

![显示创建 Codespace 按钮的对话框](../../../translated_images/zh-CN/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 为 OpenAI 示例添加密钥

1. ⚙️ 齿轮图标 -> Command Palette -> Codespaces : Manage user secret -> Add a new secret。
2. 命名为 OPENAI_API_KEY，粘贴您的密钥，然后保存。

对于 [第 17 课](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)，请跳过此 API 密钥步骤。该课的 Python 和 .NET 示例使用 Microsoft Entra ID 登录 Foundry 项目。请遵循该课自己的依赖项和环境设置说明，包括使用 Python 3.11 或更高版本，或 .NET 8 SDK 或更高版本。

### 3. 接下来做什么？

| 我想要……          | 前往……                                                                  |
|---------------------|-------------------------------------------------------------------------|
| 开始第 1 课      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| 离线工作        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| 设置 LLM 提供商 | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| 结识其他学习者 | [加入我们的 Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 故障排除


| 问题                                   | 解决方法                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| 容器构建卡住 > 10 分钟            | **Codespaces ➜ “Rebuild Container”**                            |
| `python: command not found`               | 终端未连接；点击 **+** ➜ *bash*                    |
| `401 Unauthorized` 来自 OpenAI            | 错误 / 已过期 `OPENAI_API_KEY`                                |
| VS Code 显示“Dev container mounting…”   | 刷新浏览器标签页，Codespaces 有时会断开连接   |
| 找不到 Notebook 内核                   | Notebook 菜单 ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   基于 Unix 的系统：

   ```bash
   touch .env
   ```

   Windows：

   ```cmd
   echo . > .env
   ```

3. **编辑 `.env` 文件**: 在文本编辑器中打开 `.env` 文件 (例如 VS Code、Notepad++ 或任何其他编辑器)。将以下内容添加到文件中，并将占位符替换为您实际的 Microsoft Foundry Models 终结点和密钥 (请参阅 [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) 了解如何获取这些信息):

   > **注意:** 请使用 [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 获取托管模型。 [第 17 课](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 使用 Microsoft Entra ID 而非模型 API 密钥；请遵循该课自己的设置说明。

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. <strong>保存文件</strong>: 保存更改并关闭文本编辑器。

5. **安装 `python-dotenv`**: 如果尚未安装，您需要安装 `python-dotenv` 包，以便从 `.env` 文件中加载环境变量到 Python 应用程序。您可以使用以下命令安装： `pip`:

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

完成了! 您已成功创建 `.env` 文件，添加 Microsoft Foundry Models 凭据，并将其加载到 Python 应用程序中。

## 如何在计算机上本地运行

要在本地运行 Python 示例，请 [安装 Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) 并查看相应课程的要求。第 17 课需要 Python 3.11 或更高版本及其专用依赖项；其 .NET 替代方案需要 .NET 8 SDK 或更高版本。

接下来，要使用该仓库，您需要克隆它：

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

检出所有内容后，即可开始学习!

## 可选步骤

### 安装 Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) 是一个轻量级安装程序，可用于安装 [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)、Python 以及一些软件包。
Conda 本身是一个包管理器，可以方便地设置和切换不同的 Python [<strong>虚拟环境</strong>](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) 及软件包。它也便于安装无法通过以下工具获取的软件包： `pip`.

您可以按照 [Miniconda 安装指南](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) 进行设置。

安装 Miniconda 后，您需要克隆 [仓库](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (如果尚未克隆)

接下来，您需要创建一个虚拟环境。要使用 Conda 创建虚拟环境，请先创建一个新的环境文件 (_environment.yml_)。如果您使用 Codespaces 学习，请在以下目录中创建该文件： `.devcontainer` ，即 `.devcontainer/environment.yml`.

请将以下代码片段填入您的环境文件：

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

如果使用 conda 时遇到错误，可以在终端中使用以下命令手动安装 Microsoft AI 库。

```
conda install -c microsoft azure-ai-ml
```

环境文件指定了我们需要的依赖项。 `<environment-name>` 指您想为 Conda 环境使用的名称，而 `<python-version>` 是您想使用的 Python 版本。对于第 17 课，请选择 `3.11` 或更高版本，并安装该课专用的依赖项，而不要仅依赖这个通用环境。

完成后，您可以在命令行/终端中运行以下命令来创建 Conda 环境

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

如果遇到任何问题，请参阅 [Conda 环境指南](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) 。

### 使用安装了 Python 支持扩展的 Visual Studio Code

我们建议在本课程中使用 [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) 编辑器，并安装 [Python 支持扩展](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) 。不过这只是建议，并非强制要求。

> <strong>注意</strong>: 在 VS Code 中打开课程仓库时，您可以选择在容器中设置项目。这是因为课程仓库中包含 [特殊的 `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) 目录。稍后会详细介绍。

> <strong>注意</strong>: 在 VS Code 中克隆并打开该目录后，它会自动建议您安装 Python 支持扩展。

> <strong>注意</strong>: 如果 VS Code 建议您在容器中重新打开仓库，请拒绝该请求，以便使用本地安装的 Python 版本。

### 在浏览器中使用 Jupyter

您也可以直接在浏览器中使用 [Jupyter 环境](https://jupyter.org?WT.mc_id=academic-105485-koreyst) 处理项目。经典 Jupyter 和 [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) 都提供了相当舒适的开发环境，具有自动补全、代码高亮等功能。

要在本地启动 Jupyter，请前往终端/命令行，进入课程目录并执行：

```bash
jupyter notebook
```

或者

```bash
jupyterhub
```

这将启动一个 Jupyter 实例，访问地址会显示在命令行窗口中。

访问该地址后，您应该能看到课程大纲，并可以导航到任意 `*.ipynb` 文件。例如， `08-building-search-applications/python/oai-solution.ipynb`.

### 在容器中运行

除了在计算机或 Codespace 上设置所有内容外，另一种方法是使用 [容器](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)。课程仓库中的特殊 `.devcontainer` 文件夹使 VS Code 能够在容器中设置项目。在 Codespaces 之外，这需要安装 Docker，坦率地说，操作也比较繁琐，因此我们只建议有容器使用经验的人采用此方法。

使用 GitHub Codespaces 时，保护 API 密钥安全的最佳方法之一是使用 Codespace Secrets。请参阅 [Codespaces 密钥管理](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) 指南，了解更多信息。


## 课程和技术要求

本课程包含讲解生成式 AI 概念的“学习”课程，以及提供实践代码示例的“构建”课程；后者尽可能同时使用 **Python** 和 **TypeScript** 。

对于编程课程，我们使用 Microsoft Foundry 中的 Azure OpenAI。您需要 Azure 订阅和 API 密钥。该服务开放使用，无需申请，因此您可以 [创建 Microsoft Foundry 资源并部署模型](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) 以获取终结点和密钥。

每个编程课程还包含一个 `README.md` 文件，您无需运行任何内容即可查看代码和输出。

## 首次使用 Azure OpenAI Service

如果这是您第一次使用 Azure OpenAI Service，请按照本指南 [创建和部署 Azure OpenAI Service 资源。](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## 首次使用 OpenAI API

如果这是您第一次使用 OpenAI API，请按照指南了解如何 [创建和使用接口。](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## 结识其他学习者

我们在官方 [AI Community Discord 服务器](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) 中创建了频道，供大家结识其他学习者。这是与志同道合的创业者、开发者、学生以及希望提升生成式 AI 技能的人建立联系的绝佳方式。

[![加入 Discord 频道](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

项目团队也会在此 Discord 服务器上为学习者提供帮助。

## 参与贡献

本课程是一个开源项目。如果您发现有需要改进的地方或存在问题，请创建 [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) 或提交 [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

项目团队将跟踪所有贡献。参与开源项目是发展生成式 AI 职业生涯的绝佳方式。

大多数贡献都要求您同意贡献者许可协议 (CLA) ，声明您有权且确实授予我们使用您贡献内容的权利。详情请访问 [CLA 贡献者许可协议网站](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

重要提示：翻译此仓库中的文本时，请确保不要使用机器翻译。我们会通过社区验证翻译，因此请仅自愿翻译您熟练掌握的语言。

提交 Pull Request 时，CLA 机器人会自动判断您是否需要提供 CLA，并对 PR 做出相应标记 (例如添加标签或评论)。只需按照机器人提供的说明操作即可。对于使用我们 CLA 的所有仓库，您只需完成一次此操作。

本项目采用了 [Microsoft 开源行为准则](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)。有关更多信息，请阅读行为准则常见问题解答；如有其他问题或意见，请联系 [opencode 邮箱](mailto:opencode@microsoft.com) 。

## 开始学习

现在您已完成学习本课程所需的步骤，让我们从以下内容开始： [生成式 AI 和 LLM 简介](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->