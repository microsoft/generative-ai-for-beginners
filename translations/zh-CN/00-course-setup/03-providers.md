# 选择和配置 LLM 提供商 🔑

作业 <strong>也可以</strong> 配置为通过受支持的服务提供商（如 OpenAI、Azure 或 Hugging Face）使用一个或多个大型语言模型 (LLM) 部署。这些服务会提供一个 _托管端点_ (API) 只要有正确的凭据，我们就可以通过程序访问它 (API 密钥或令牌)。本课程将介绍以下提供商：

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) 提供多种模型，包括 GPT 核心系列。
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) 专注于为 OpenAI 模型提供企业级支持
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 提供来自 OpenAI、Meta、Mistral、Cohere、Microsoft 等厂商的模型，并根据端点支持情况使用 Microsoft Entra ID 或资源 API 密钥进行身份验证
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) 提供开源模型和推理服务器
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 或 [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 如果你更愿意完全离线地在自己的设备上运行模型，则无需云订阅

<strong>你需要使用自己的账户完成这些练习</strong>. 作业是可选的，因此你可以根据自己的兴趣选择配置一个、全部或不配置任何提供商。以下是一些注册指南：

| 注册 | 费用 | API 密钥 | Playground | 备注 |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [定价](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [基于项目](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [无代码，网页](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | 提供多种模型 |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [定价](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK 快速入门](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio 快速入门](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [必须提前申请访问权限](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [定价](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [项目设置](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | 需要 Azure 订阅；请确认模型/工具费用、试用资格和配额 |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [定价](https://huggingface.co/pricing) | [访问令牌](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat 可用模型有限](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | 免费 (在你的设备上运行) | 无需 | [本地 CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | 完全离线，兼容 OpenAI 的端点 |
| | | | | |

按照以下说明 _配置_ 此代码库，以便与不同的提供商配合使用。需要特定提供商的作业会在文件名中包含以下标签之一：

- `aoai` - 需要 Azure OpenAI 端点和密钥
- `oai` - 需要 OpenAI 端点和密钥
- `hf` - 需要 Hugging Face 令牌
- `githubmodels` - 旧版文件名前缀；这些迁移后的示例需要 Microsoft Foundry Models 端点和密钥

你可以配置一个、全部或不配置任何提供商。缺少凭据时，相关作业只会报错。

## 创建 `.env` 文件

我们假设你已阅读上述指南、注册了相关提供商，并取得所需的身份验证凭据 (API_KEY 或令牌)。对于 Azure OpenAI，我们还假设你已部署有效的 Azure OpenAI Service (端点) 且至少部署了一个用于聊天补全的 GPT 模型。

下一步是配置你的 <strong>本地环境变量</strong> 如下所示：

1. 在根目录中找到一个 `.env.copy` 文件，其内容应类似于以下内容：

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. 使用下面的命令将该文件复制到 `.env` 。此文件已加入 _gitignore_, 以保护机密信息。

   ```bash
   cp .env.copy .env
   ```

3. 填写各项值 (替换右侧的占位符 `=`) 具体说明见下一节。

4. (选项) 如果使用 GitHub Codespaces，可以选择将环境变量保存为与此代码库关联的 _Codespaces 机密_ 。这样就无需设置本地 .env 文件。 **不过请注意，此选项仅适用于 GitHub Codespaces.** 如果改用 Docker Desktop，仍然需要设置 .env 文件。

## 填写 `.env` 文件

下面快速了解一下这些变量名代表什么：

| 变量  | 说明  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | 这是你在个人资料中设置的用户访问令牌 |
| OPENAI_API_KEY | 这是用于非 Azure OpenAI 端点的服务授权密钥 |
| AZURE_OPENAI_API_KEY | 这是使用该服务的授权密钥 |
| AZURE_OPENAI_ENDPOINT | 这是 Azure OpenAI 资源的已部署端点 |
| AZURE_OPENAI_DEPLOYMENT | 这是 _文本生成_ 模型部署端点 |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | 这是 _文本嵌入_ 模型部署端点 |
| AZURE_INFERENCE_ENDPOINT | 这是 Microsoft Foundry 资源的基本端点 (例如 `https://<resource-name>.services.ai.azure.com`)，用于 Microsoft Foundry Models。示例会在其后附加 `/openai/v1/` 到此端点 |
| AZURE_INFERENCE_CREDENTIAL | 这是 Microsoft Foundry 项目的 API 密钥 |
| | |

注意：最后两个 Azure OpenAI 变量分别对应聊天补全的默认模型 (文本生成) 以及向量搜索的 (嵌入) 。相关作业中会介绍如何设置它们。

## 配置 Azure OpenAI：通过门户

> **注意:** Azure OpenAI Service 现已成为 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)的一部分。资源和部署仍会显示在 Azure Portal 中，但日常模型管理 (部署、Playground 和监控) 现在是在 Foundry 门户中进行，而不是在旧版独立的“Azure OpenAI Studio”中。

Azure OpenAI 端点和密钥值可在 [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) 中找到，我们从这里开始。

1. 前往 [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. 点击侧边栏中的 **Keys and Endpoint** 选项 (（左侧菜单）).
1. 点击 **Show Keys** ——你应该会看到以下内容：KEY 1、KEY 2 和 Endpoint。
1. 将 KEY 1 的值用于 AZURE_OPENAI_API_KEY
1. 将 Endpoint 的值用于 AZURE_OPENAI_ENDPOINT

接下来，我们需要已部署的特定模型的端点。

1. 点击 Azure OpenAI 资源左侧菜单中的 **Model deployments** 选项 (（侧边栏菜单）) 。
1. 在目标页面中，点击 **Go to Microsoft Foundry portal** (或 **Manage Deployments**, ，具体取决于你的资源类型)

这会带你进入 Microsoft Foundry 门户，下面将介绍如何在那里找到其他值。

## 配置 Azure OpenAI：通过 Microsoft Foundry 门户

1. 按照上述说明，从你的资源页面前往 [Microsoft Foundry 门户](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **，** 。
1. 点击侧边栏左侧的 **Deployments** 选项卡 (，) 查看当前已部署的模型。
1. 如果尚未部署所需模型，请使用 **Deploy model** 从 [模型目录](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. 中部署。 _文本生成_ 模型——我们推荐： **gpt-5-mini**
1. 你还需要一个 _文本嵌入_ 模型——我们推荐 **text-embedding-3-small**

现在更新环境变量，使其反映所用的 _部署名称_ 。通常部署名称与模型名称相同，除非你主动修改过。因此，举例来说，你可能会看到：

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**完成后别忘了保存 .env 文件**. 现在可以退出该文件，返回运行笔记本的说明。

## 配置 OpenAI：通过个人资料

你可以在自己的 [OpenAI 账户](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)中找到 OpenAI API 密钥。如果还没有账户，可以注册并创建 API 密钥。获取密钥后，你可以用它填写 `OPENAI_API_KEY` 变量（位于 `.env` 文件中）。

## 配置 Hugging Face：通过个人资料

你可以在个人资料中的 [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)下找到 Hugging Face 令牌。不要公开发布或分享此令牌。请为本项目创建一个新令牌，并将其复制到 `.env` 文件中的 `HUGGING_FACE_API_KEY` 变量。 _注意:_ 严格来说，这并不是 API 密钥，而是用于身份验证；为保持一致，我们沿用这一命名约定。

## 配置 Microsoft Foundry Models：通过门户

> **注意:** Microsoft Foundry Models 提供多提供商模型目录。使用服务不一定免费：请查看订阅计费、模型定价和配额。课程中现有的示例通过资源的 `/openai/v1/` 端点使用标准 OpenAI SDK。

1. 前往 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) 并创建 (或打开) 一个 Foundry 项目。
1. 浏览 [模型目录](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 并部署一个模型，例如 `gpt-5-mini`.
1. 在项目的 **Overview** 页面中，复制 <strong>端点</strong> 和 **API 密钥**.
1. 将密钥值用于 `AZURE_INFERENCE_CREDENTIAL` 将资源的基本 URL 用于 `AZURE_INFERENCE_ENDPOINT` （在你的 `.env` 文件中）——只需使用 `https://<resource-name>.services.ai.azure.com`，不要添加任何 `/models` 或 `/api/projects/...` 后缀。示例会在其后附加 `/openai/v1/` ，并使用 `openai` SDK，因此同一端点既适用于 OpenAI 模型 (（例如 `gpt-5-mini`) ），也适用于目录中的其他模型 (（例如 `Llama-3.3-70B-Instruct`).

### 第 17 课：无密钥代理设置

[第 17 课](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 使用的是 **项目
端点**, ，而不是上文提到的资源基本 URL。它需要 Python 3.11+ (或 .NET 8
SDK)、模型部署，以及具有 **Foundry User** 角色的 Entra 身份
(（以前称为 **Azure AI User**) ），且范围需设置在
相应位置。创建资源/和部署还需要额外权限。
请按照 [Foundry 资源快速入门](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

操作 `az login`，选择你的订阅，然后复制第 17 课的
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 到 `.env` 该课程目录中的对应位置：

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

请安装本课程固定版本的依赖项，而不要将 Agent Framework 添加到
整个课程共用的环境中。示例使用 Python 中的 `AzureCliCredential` 和 .NET 中的
`DefaultAzureCredential` 。部署应用程序时，请显式配置托管
身份。无需模型 API 密钥或 GitHub 凭据。

## 离线 / 本地提供商

如果你完全不想使用云订阅，也可以直接在自己的设备上运行兼容的开放模型：

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** ——Microsoft 的设备端运行时。它会自动选择最佳执行提供程序 (（NPU、GPU 或 CPU）) 并提供兼容 OpenAI 的端点，因此只需稍作修改，就能在本课程的大多数示例代码中重复使用。请参阅 [Foundry Local 文档](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) 开始使用，或通过以下方式安装 `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** ——一种广受欢迎的替代方案，可在本地运行 Llama、Phi、Mistral 和 Gemma 等开放模型。

请参阅 [第 19 课：使用 SLM 构建](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) 了解使用这两种方案的实践示例。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->