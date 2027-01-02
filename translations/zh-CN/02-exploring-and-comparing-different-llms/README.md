# 探索和比较不同的 LLM

[![探索和比较不同的 LLM](../../../translated_images/zh-CN/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _点击上方图片观看本课视频_

在上一课中，我们了解了生成式 AI 如何改变技术格局、大型语言模型 (LLM) 如何运作，以及企业（例如我们的初创公司）如何将它们应用于自身用例并实现增长！在本章中，我们将比较和对照不同类型的大型语言模型 (LLM)，了解它们各自的优缺点。

初创公司旅程的下一步是探索当前的 LLM 格局，并了解哪些模型适用于我们的用例。

## 简介

本课将介绍：

- 当前格局中的不同类型的 LLM。
- 在 Azure 中针对你的用例测试、迭代和比较不同的模型。
- 如何部署 LLM。

## 学习目标

完成本课后，你将能够：

- 为你的用例选择合适的模型。
- 了解如何测试、迭代和提高模型的性能。
- 了解企业如何部署模型。

## 了解不同类型的 LLM

LLM 可以根据其架构、训练数据和用例进行多种分类。了解这些差异有助于我们的初创公司为具体场景选择合适的模型，并了解如何测试、迭代和提升性能。

LLM 模型有很多不同类型，你选择哪种模型取决于你的使用目标、数据、愿意支付的费用等因素。

根据你是否打算将模型用于文本、音频、视频、图像生成等任务，你可能会选择不同类型的模型。

- <strong>音频和语音识别</strong>。Whisper 风格的模型仍然是实用的通用语音识别模型，但目前的生产环境选择也包括较新的语音转文本模型，例如 `gpt-4o-transcribe`、`gpt-4o-mini-transcribe` 和说话人分离变体。请根据你的场景评估语言覆盖范围、说话人分离、实时支持、延迟和成本。详细了解 [OpenAI 语音转文本文档](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst)。

- <strong>图像生成</strong>。DALL-E 和 Midjourney 是广为人知的图像生成选项，但目前 OpenAI 图像 API 的核心是 GPT Image 模型，例如 `gpt-image-2`；Stable Diffusion、Imagen、Flux 等模型系列也是常见选择。请比较提示词遵循能力、编辑支持、风格控制、安全要求和许可。详细了解 [OpenAI 图像生成指南](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst)和本课程第 9 章。

- <strong>文本生成</strong>。文本模型如今涵盖前沿模型、推理模型、低延迟小型模型和开放权重模型。目前的示例包括 OpenAI GPT-5.x 模型、Anthropic Claude 4.x 模型、Google Gemini 3.x 模型、Meta Llama 4 模型和 Mistral 模型。不要只根据发布日期或价格来选择；请比较任务质量、延迟、上下文窗口、工具使用、安全行为、区域可用性和总成本。[Microsoft Foundry 模型目录](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst)是比较 Azure 上可用模型的好去处。

- <strong>多模态</strong>。目前许多模型可以处理文本以外的内容。有些模型可以接受图像、音频或视频输入；有些模型可以调用工具；还有一些专用模型可以生成图像、音频或视频。例如，目前的 OpenAI 模型支持文本和图像输入；Gemini 模型根据具体变体支持文本、代码、图像、音频和视频输入；Llama 4 Scout 和 Maverick 则是开放权重的原生多模态模型。在围绕某个模型构建工作流之前，务必查看每个模型卡，确认其支持的输入和输出模态。

选择模型意味着你获得了一些基本功能，但这些功能可能并不足够。通常，你会有一些公司专属数据，需要以某种方式告知 LLM。对此有几种不同的处理方法，后续章节将对此进行更多介绍。

### 基础模型与 LLM

“基础模型”一词由[斯坦福研究人员提出](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst)，其定义是符合某些标准的 AI 模型，例如：

- <strong>通过无监督学习或自监督学习进行训练</strong>，也就是说，它们使用未标记的多模态数据进行训练，训练过程中不需要人工注释或标记数据。
- <strong>它们是非常大的模型</strong>，基于参数量达数十亿的深层神经网络。
- **它们通常旨在作为其他模型的“基础”**，也就是说，它们可以作为构建其他模型的起点，并可通过微调实现。

![基础模型与 LLM](../../../translated_images/zh-CN/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

图片来源：[基础模型和大型语言模型基本指南 | 作者：Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

为了进一步说明这种区别，我们以 ChatGPT 为例，回顾其发展历程。ChatGPT 的早期版本使用 GPT-3.5 作为基础模型。随后，OpenAI 使用特定于聊天的数据和对齐技术创建了经过调优的版本，使其在聊天机器人等对话场景中表现更好。现代 AI 服务通常会在多个模型变体之间进行路由，因此服务名称和底层模型名称并不总是相同的。

![基础模型](../../../translated_images/zh-CN/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

图片来源：[2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### 开放权重/开源模型与专有模型

对 LLM 进行分类的另一种方式是看它们属于开放权重、开源还是专有模型。

开源和开放权重模型会开放模型制品供检查、下载或自定义，但它们的许可证各不相同。有些是完全开源的，而另一些则是使用受限的开放权重模型。当企业需要对部署、数据驻留、成本或自定义拥有更多控制权时，这些模型可能会很有用。不过，在生产环境中使用前，团队仍需审查许可条款、服务成本、维护、安全更新和评估质量。示例包括 [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst)、部分 [Mistral 模型](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst)以及托管在 [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst) 上的许多模型。

专有模型由提供商拥有并托管。这些模型通常针对托管式生产用途进行了优化，能够提供有力的支持、安全系统、工具集成和扩展能力。不过，客户通常无法检查或修改模型权重，并且必须审查提供商有关隐私、数据保留、合规性和可接受使用的条款。示例包括 [OpenAI 模型](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst)、[Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst)和 [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst)。

### 嵌入、图像生成、文本和代码生成

还可以根据 LLM 生成的输出对其进行分类。

嵌入是一类模型，可以将文本转换为一种称为嵌入的数值形式，即输入文本的数值表示。嵌入让机器更容易理解词语或句子之间的关系，并且可以作为其他模型的输入，例如分类模型，或在数值数据上表现更好的聚类模型。嵌入模型通常用于迁移学习：先针对数据丰富的代理任务构建模型，然后将模型权重 (嵌入) 重新用于其他下游任务。此类别的一个示例是 [OpenAI 嵌入](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![嵌入](../../../translated_images/zh-CN/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

图像生成模型是用于生成图像的模型。这些模型通常用于图像编辑、图像合成和图像转换。图像生成模型通常使用大型图像数据集进行训练，例如 [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst)，并可用于生成新图像，或使用图像修复、超分辨率和色彩化技术编辑现有图像。示例包括 [GPT Image 模型](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [Stable Diffusion 模型](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst)，以及 Imagen 模型。

![图像生成](../../../translated_images/zh-CN/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

文本和代码生成模型是生成文本或代码的模型。这些模型通常用于文本摘要、翻译和问答。文本生成模型通常使用大型文本数据集进行训练，例如 [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst)，并可用于生成新文本或回答问题。代码生成模型（例如 [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst)）通常使用 GitHub 等大型代码数据集进行训练，并可用于生成新代码或修复现有代码中的错误。

![文本和代码生成](../../../translated_images/zh-CN/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### 编码器-解码器与仅解码器

为了讨论 LLM 的不同架构类型，我们来打个比方。

想象一下，你的经理交给你一项任务：为学生编写一份测验。你有两位同事；一位负责创建内容，另一位负责审核内容。

内容创作者就像仅解码器模型：他们可以查看主题、了解你已经写好的内容，然后根据该上下文继续生成内容。他们非常擅长编写引人入胜且信息丰富的内容，但当任务仅仅是分类、检索或编码信息时，他们并不总是最佳选择。仅解码器模型系列的示例包括 GPT 和 Llama 模型。

审核者就像仅编码器模型，他们会查看已编写的课程内容和答案，注意它们之间的关系并理解上下文，但不擅长生成内容。BERT 就是仅编码器模型的一个示例。

想象一下，如果我们还能找到一个人来创建并审核测验，这就是编码器-解码器模型。示例包括 BART 和 T5。

### 服务与模型

现在，我们来谈谈服务和模型之间的区别。服务是云服务提供商提供的产品，通常由模型、数据和其他组件组合而成。模型是服务的核心组件，通常是基础模型，例如 LLM。

服务通常针对生产用途进行了优化，并且通过图形用户界面往往比模型更易于使用。不过，服务并非总是免费提供，可能需要订阅或付费才能使用；作为交换，你可以利用服务所有者的设备和资源、优化开支并轻松扩展。[Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst)就是一个服务示例，它提供按使用量付费的定价方案，也就是说，用户需按实际使用量付费。Azure OpenAI Service 还在模型功能之上提供企业级安全性和负责任 AI 框架。

模型是神经网络制品，包括参数、权重、架构、分词器和支持配置。在本地或私有环境中运行模型，需要合适的硬件、服务基础设施、监控，以及兼容的开源/开放权重许可证或商业许可证。Llama 4 或 Mistral 等开放权重模型可以自行托管，但仍需要计算能力和运维专业知识。

## 如何在 Azure 中使用不同模型进行测试和迭代，以了解其性能

团队探索当前的 LLM 格局并为其场景确定了一些合适的候选模型后，下一步就是使用自己的数据和工作负载测试这些模型。这是一个通过实验和测量来完成的迭代过程。
我们在前面几段中提到的大多数模型（OpenAI 模型、Llama 4 和 Mistral 等开放权重模型，以及 Hugging Face 模型）都可以在 [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst) 中使用。

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst)（前身为 Azure AI Studio/Azure AI Foundry）是一个统一的 Azure 平台，用于构建 AI 应用和智能体。它帮助开发人员管理从实验和评估到部署、监控和治理的整个生命周期。Microsoft Foundry 中的模型目录支持用户：

- 在目录中查找感兴趣的基础模型，包括 Azure 销售的模型以及合作伙伴和社区提供商的模型。用户可以按任务、提供商、许可证、部署选项或名称进行筛选。

![模型目录](../../../translated_images/zh-CN/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- 查看模型卡，其中包含有关预期用途和训练数据的详细说明、代码示例，以及内部评估库中的评估结果。

![模型卡](../../../translated_images/zh-CN/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- 通过 [模型基准](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst)窗格，比较行业中可用的模型和数据集的基准，以评估哪个模型符合业务场景的需求。

![模型基准](../../../translated_images/zh-CN/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- 使用自定义训练数据微调受支持的模型，以提升模型在特定工作负载中的性能，并利用 Microsoft Foundry 的实验和跟踪功能。

![模型微调](../../../translated_images/zh-CN/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- 将原始预训练模型或微调后的版本部署到远程实时推理终结点，并使用托管计算或无服务器部署选项，让应用程序能够使用该模型。

![模型部署](../../../translated_images/zh-CN/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> 目录中的模型并非目前都可用于微调和/或按需付费部署。有关模型功能和限制的详细信息，请查看模型卡。

## 提升 LLM 的效果

我们与创业团队一起探索了不同类型的 LLM 和一个云平台（Microsoft Foundry），该平台使我们能够比较不同模型、使用测试数据评估模型、提升性能，并将模型部署到推理终结点。

但他们应该在什么情况下考虑微调模型，而不是使用预训练模型？还有其他方法可以提升模型在特定工作负载上的性能吗？

企业可以通过多种方法，利用 LLM 获得所需的结果。在生产环境中部署 LLM 时，可以选择训练程度不同的各类模型，其复杂性、成本和质量也各不相同。以下是一些不同的方法：

- <strong>结合上下文的提示工程</strong>。其核心是在编写提示时提供足够的上下文，以确保获得所需的回答。

- **检索增强生成（RAG）**。例如，你的数据可能存在于数据库或 Web 终结点中。为确保在提示时包含这些数据（或其中的子集），你可以检索相关数据，并将其作为用户提示的一部分。

- <strong>微调模型</strong>。在这种方法中，你使用自己的数据进一步训练模型，使模型更准确地响应你的需求，但成本可能较高。

![LLM 部署](../../../translated_images/zh-CN/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

图片来源：[企业部署 LLM 的四种方式 | Fiddler AI 博客](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### 结合上下文的提示工程

预训练 LLM 非常擅长处理通用自然语言任务，即使只用简短的提示调用，例如补全一个句子或回答一个问题——这就是所谓的“零样本”学习。

不过，用户越能通过详细的请求和示例来限定查询范围（即提供上下文），答案就会越准确，也越符合用户的期望。如果提示中只包含一个示例，我们称之为“单样本”学习；如果包含多个示例，则称之为“少样本”学习。
结合上下文的提示工程是最具成本效益的入门方法。

### 检索增强生成（RAG）

LLM 的局限在于，它们只能使用训练期间所用的数据来生成答案。这意味着它们不了解训练过程之后发生的事实，也无法访问非公开信息（例如公司数据）。
可以通过 RAG 克服这一问题。RAG 是一种利用外部数据增强提示的技术，它会将文档拆分成多个数据块，同时考虑提示长度限制。向量数据库工具（例如 [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)）支持这种方法，它们可以从各种预先定义的数据源中检索有用的数据块，并将其添加到提示上下文中。

如果企业没有足够的数据、时间或资源来微调 LLM，但仍希望提升模型在特定工作负载上的性能，并降低产生幻觉、过时或缺乏依据的回答的风险，那么这种技术会非常有用。

### 微调模型

微调是一种利用迁移学习使模型适应下游任务或解决特定问题的过程。与少样本学习和 RAG 不同，微调会生成一个权重和偏置已更新的新模型。它需要一组训练示例，每个示例由单个输入（提示）及其对应的输出（补全内容）组成。
在以下情况下，这会是首选方法：

- <strong>使用较小的特定任务模型</strong>。企业希望微调一个较小的模型来完成范围较窄的任务，而不是反复向更大的前沿模型发送提示，从而获得更具成本效益、速度更快的解决方案。

- <strong>考虑延迟</strong>。特定用例对延迟有要求，因此无法使用非常长的提示，或者需要让模型学习的示例数量超出了提示长度限制。

- <strong>调整稳定的行为</strong>。企业拥有许多高质量示例，并希望模型始终遵循特定的任务模式、输出格式、语气或领域风格。如果主要问题是不断变化的最新事实或私有知识，请使用 RAG，而不要仅依赖微调。

### 训练模型

从头开始训练 LLM 无疑是最困难、最复杂的方法，需要大量数据、专业资源和足够的计算能力。只有当企业拥有特定领域的用例和大量领域数据时，才应考虑这种方案。

## 知识检查

哪种方法可以有效提升 LLM 的文本补全效果？

1. 结合上下文的提示工程
1. RAG
1. 微调模型

答：这三种方法都有帮助。先通过提示工程和上下文快速改进效果；当模型需要最新事实或企业私有数据时，使用 RAG。如果你有足够的高质量示例，并且需要模型始终遵循特定任务、格式、语气或领域模式，则选择微调。

## 🚀 挑战

深入了解如何在你的企业中[使用 RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst)。

## 做得好，继续学习

完成本课后，请查看我们的[生成式 AI 学习合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)，继续提升你的生成式 AI 知识！

前往第 3 课，了解如何[负责任地构建生成式 AI](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)！

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->