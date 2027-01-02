# 本课程入门

我们非常期待你开始学习本课程，并看看生成式 AI 会激发你构建出什么!

为确保你顺利完成课程，本页介绍了设置步骤、技术要求，以及需要帮助时可以求助的地方。

## 设置步骤

开始学习本课程前，你需要完成以下步骤。

首先，选择你的 <strong>模型</strong> 将在哪里运行。在笔记本电脑上运行 Python 并
不会自动让课程离线：云端示例仍会向
其配置的提供商发送请求。选择模型或为部署付费之前，请查看 [提供商与生命周期指南](./03-providers.md?WT.mc_id=academic-105485-koreyst)
。

| 你的目标 | 起点 |
| --- | --- |
| 使用 Microsoft Foundry 云模型 | 请按照 [云提供商设置指南](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal)操作。每个模型都需要部署、获准的身份验证方式以及生命周期检查。 |
| 使用已禁用 API 密钥的 Foundry 资源 | 使用 [无需密钥的第 06 课 Python 示例](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) 或按照第 17 课自己的设置步骤操作。其他基于密钥的示例需要调整；仅登录 CLI 并不会改变它们的身份验证方式。 |
| 在自己的设备上检查已下载的模型 | 请按照 [Foundry Local 文本诊断](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)操作。这是可选的预览检查，并非获准用于六个月课程的云端实验替代方案。请在 Codespaces 之外原生运行。 |

### 1. Fork 此仓库

[Fork 整个仓库](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) 到你自己的 GitHub 帐户，这样你就可以修改任何代码并完成挑战。你也可以 [为此仓库点星 (🌟) ，](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) 以便更轻松地找到它和相关仓库。

### 2. 创建 codespace

为避免运行代码时出现依赖问题，我们建议在 [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

中学习本课程。 **在你的 fork 中：Code -> Codespaces -> New on main**

![显示创建 codespace 按钮的对话框](../../../translated_images/zh-CN/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 为 OpenAI 示例添加机密

1. ⚙️ 齿轮图标 -> 命令面板 -> Codespaces：管理用户机密 -> 添加新机密。
2. 名称 OPENAI_API_KEY，粘贴你的密钥，然后点击 Save。

对于 [第 17 课](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)，请跳过此 API 密钥步骤。其 Python 和 .NET 示例使用 Microsoft Entra ID 登录 Foundry 项目。请按照该课程自己的依赖项和环境设置说明操作，包括 Python 3.12+ (建议使用 3.14.11) 或 .NET 8 SDK 或更高版本。

### 3. 接下来做什么？

| 我想要……          | 前往……                                                                  |
|---------------------|-------------------------------------------------------------------------|
| 开始第 1 课      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| 离线学习        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| 设置 LLM 提供商 | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| 认识其他学习者 | [加入我们的 Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 故障排除


| 症状                                   | 解决方法                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| 容器构建卡住 > 10 分钟            | **Codespaces ➜“重新构建容器””**                            |
| `python: command not found`               | 终端未连接；点击 **+** ➜ *bash*                    |
| `401 Unauthorized` （来自 OpenAI）            | 错误的 / 已过期 `OPENAI_API_KEY`                                |
| VS Code 显示“正在装载开发容器……”   | 刷新浏览器标签页——Codespaces 有时会断开连接   |
| 缺少 Notebook 内核                   | Notebook 菜单 ➜ **内核 ▸ 选择内核 ▸ Python 3**           |

   基于 Unix 的系统：

   ```bash
   touch .env
   ```

   Windows：

   ```cmd
   echo . > .env
   ```

3. **编辑 `.env` 文件**: 在文本编辑器中打开 `.env` 该文件 (例如 VS Code、Notepad++ 或其他编辑器)。将以下几行添加到文件中，并用你实际的 Microsoft Foundry Models 终结点和密钥替换占位符 (参见 [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) 了解如何获取这些信息):

   > **注意:** 使用 [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 来托管模型。 [第 17 课](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 使用 Microsoft Entra ID，而不是模型 API 密钥；请按照该课程自己的设置说明操作。

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. <strong>保存文件</strong>: 保存更改并关闭文本编辑器。

5. **安装 `python-dotenv`**: 如果你还没有安装，则需要安装 `python-dotenv` 包，以便从 `.env` 文件中将环境变量加载到 Python 应用程序。你可以使用以下命令安装它 `pip`:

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

就是这样! 你已成功创建 `.env` 文件，添加了 Microsoft Foundry Models 凭据，并将其加载到 Python 应用程序中。

## 如何在本地计算机上运行

若要在本地运行 Python 示例， [请安装 Python 3.14.11](https://www.python.org/downloads/release/python-31411/) 并按照 [本地设置指南](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)操作。课程要求的最低版本是 Python 3.12。第 17 课有自己的依赖项；其 .NET 替代方案需要 .NET 8 SDK 或更高版本。

接下来，要使用此仓库，你需要克隆它：

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

检出所有内容后，就可以开始了!

## 可选步骤

### 安装 Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) 是一个轻量级安装程序，可用于安装 [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)、Python 以及几个软件包。
Conda 本身是一个软件包管理器，可让你轻松设置和切换不同的 Python [<strong>虚拟环境</strong>](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) 和软件包。它也方便你安装无法通过以下方式获取的软件包 `pip`.

你可以按照 [MiniConda 安装指南](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) 进行设置。

安装 Miniconda 后，你需要克隆 [仓库](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (（如果尚未克隆）)

使用提供的 `.devcontainer/environment.yml` 文件。它会选择 Conda 的
通道中可用的最新 Python `defaults` 3.14 补丁版本：

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda 版本发布可能会晚于 Python.org。若要使用确切的 Python 3.14.11 版本，
请按照 [本地设置指南](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
中的原生 Python 选项操作。对于有自己 requirements 文件的课程，请创建单独的环境，并
安装相应的 requirements，而不要混用不同的 SDK 组件。

完成这些步骤后，你就可以在命令行中运行以下命令来创建 Conda 环境/终端

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

如果遇到任何问题，请参阅 [Conda 环境指南](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) 。

### 使用带有 Python 支持扩展的 Visual Studio Code

我们建议在本课程中使用安装了 [Visual Studio Code (（VS Code）)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) 编辑器和 [Python 支持扩展](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) 的环境。不过，这只是建议，并非硬性要求

> <strong>注意</strong>: 在 VS Code 中打开课程仓库后，你可以选择在容器中设置项目。这是因为课程仓库中包含 [特殊的 `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) 目录。稍后会详细介绍。

> <strong>注意</strong>: 在 VS Code 中克隆并打开目录后，它会自动建议你安装 Python 支持扩展。

> <strong>注意</strong>: 如果 VS Code 建议你在容器中重新打开仓库，请拒绝此请求，以使用本地安装的 Python 版本。

### 在浏览器中使用 Jupyter

你也可以在浏览器中直接使用 [Jupyter 环境](https://jupyter.org?WT.mc_id=academic-105485-koreyst) 来处理项目。经典版 Jupyter 和 [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) 都提供了相当便利的开发环境，具有自动补全、代码高亮等功能。

若要在本地启动 Jupyter，请前往终端/命令行，导航到课程目录，然后执行：

```bash
jupyter notebook
```

或

```bash
jupyterhub
```

这将启动一个 Jupyter 实例，命令行窗口中会显示访问它的 URL。

访问该 URL 后，你应该会看到课程大纲，并能够导航到任意 `*.ipynb` 文件。例如， `08-building-search-applications/python/oai-solution.ipynb`.

### 在容器中运行

除了在计算机或 Codespace 上完成所有设置，另一种选择是使用 [容器](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)。课程仓库中的特殊 `.devcontainer` 文件夹使 VS Code 能够在容器中设置项目。在 Codespaces 之外，这需要安装 Docker；坦白说，涉及一些配置工作，因此我们只建议有容器使用经验的人采用这种方式。

在 GitHub Codespaces 中保护 API 密钥安全的最佳方法之一是使用 Codespace Secrets。请参阅 [Codespaces 机密管理](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) 指南，了解更多信息。


## 课程与技术要求

本课程包含讲解生成式 AI 概念的“学习”课程，以及提供实践代码示例的“构建”课程，示例使用 **Python** 和 **TypeScript** （条件允许时）。

许多编程课程使用 Microsoft Foundry 中的 Azure OpenAI。你需要 Azure
订阅、符合条件的模型部署，以及示例支持的身份验证方式。
模型访问权限、区域、配额和生命周期各不相同。请按照
[提供商设置指南](./03-providers.md?WT.mc_id=academic-105485-koreyst) 操作，而不要
假设每个资源都允许使用 API 密钥，或目录中的每个模型都可以部署。

每个编程课程还包含一个 `README.md` 文件，你可以在其中查看代码和输出，而无需运行任何内容。

## 首次使用 Azure OpenAI 服务

如果你是第一次使用 Azure OpenAI 服务，请按照本指南了解如何 [创建和部署 Azure OpenAI 服务资源。](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## 首次使用 OpenAI API

如果你是第一次使用 OpenAI API，请按照指南了解如何 [创建和使用该接口。](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## 认识其他学习者

我们在官方 [AI Community Discord 服务器](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) 中创建了频道，供大家认识其他学习者。这是与志同道合的创业者、开发者、学生以及任何希望提升生成式 AI 技能的人交流的好机会。

[![加入 Discord 频道](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

项目团队也会在这个 Discord 服务器中帮助学习者。

## 参与贡献

本课程是一项开源计划。如果你发现有待改进之处或问题，请创建一个 [拉取请求](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) 或提交一个 [GitHub 问题](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

项目团队会跟进所有贡献。参与开源是提升你在生成式 AI 领域职业发展的绝佳方式。

大多数贡献都需要你同意贡献者许可协议 (CLA) ，声明你有权并确实授予我们使用你所提交贡献的权利。详情请访问 [CLA（贡献者许可协议）网站](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

重要提示：翻译此仓库中的文本时，请确保不要使用机器翻译。我们会通过社区验证译文，因此请只报名翻译你精通的语言。

提交拉取请求时，CLA-bot 会自动判断你是否需要提供 CLA，并为 PR 添加相应标记 (例如标签、评论)。只需按照机器人提供的说明操作即可。对于所有使用我们 CLA 的仓库，你只需完成一次此操作。

本项目已采用 [Microsoft 开源行为准则](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)。如需了解更多信息，请阅读行为准则常见问题，或联系 [发送电子邮件给 opencode](mailto:opencode@microsoft.com) 以提出其他问题或意见。

## 开始吧

现在你已经完成了学习本课程所需的步骤，让我们开始了解 [生成式 AI 和 LLM 简介](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->