# 面向生成式 AI 初学者的小型语言模型简介
生成式 AI 是人工智能领域中一个引人入胜的方向，专注于创建能够生成新内容的系统。这些内容涵盖文本、图像、音乐，甚至完整的虚拟环境。生成式 AI 最令人兴奋的应用之一便是语言模型。

## 什么是小型语言模型？

小型语言模型 (SLM) 是大型语言模型 (LLM)的一种缩小版，它借鉴了 LLM 的许多架构原理和技术，同时显著降低了计算资源占用。 

SLM 是一类旨在生成类人文本的语言模型。与 GPT-4 等大型模型相比，SLM 更紧凑、高效，因此非常适合计算资源有限的应用场景。尽管规模较小，它们仍能执行各种任务。通常，SLM 通过压缩或蒸馏 LLM 构建，旨在保留原始模型的大部分功能和语言能力。模型规模缩小后，整体复杂度也会降低，使 SLM 在内存使用和计算需求方面都更加高效。经过这些优化后，SLM 仍能执行多种自然语言处理 (NLP) 任务：

- 文本生成：创作连贯且符合上下文的句子或段落。
- 文本补全：根据给定提示预测并补全句子。
- 翻译：将文本从一种语言转换为另一种语言。
- 摘要：将较长的文本压缩成更简短、更易读的摘要。

不过，与较大的同类模型相比，其性能或理解深度可能会有所取舍。 

## 小型语言模型如何工作？
SLM 使用海量文本数据进行训练。在训练过程中，它们会学习语言的模式和结构，从而能够生成语法正确且符合上下文的文本。训练过程包括：

- 数据收集：从各种来源收集大型文本数据集。
- 预处理：清理和整理数据，使其适合用于训练。
- 训练：使用机器学习算法教会模型理解和生成文本。
- 微调：调整模型以提升其在特定任务上的表现。

SLM 的发展符合日益增长的需求：模型需要能够部署在移动设备或边缘计算平台等资源受限的环境中。在这些环境下，由于 LLM 的资源需求过高，部署完整规模的 LLM 可能并不实际。SLM 注重效率，在性能与易用性之间取得平衡，从而能够更广泛地应用于各个领域。

![slm](../../../translated_images/zh-CN/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## 学习目标

本课程旨在介绍 SLM 相关知识，并结合 Microsoft Phi-3，学习其在文本内容、视觉和 MoE 方面的不同场景。

完成本课程后，你应能够回答以下问题：

- 什么是 SLM？
- SLM 与 LLM 有什么区别？
- 什么是 Microsoft Phi-3/3.5 系列？
- 如何使用 Microsoft Phi-3/3.5 系列进行推理？

准备好了吗？让我们开始吧。以下 Phi-3/3.5 的比较仍然是本课程的
学习目标。 [Foundry Local 文本诊断](#foundry-local-text-diagnostic)
会检查另一个已缓存的 Phi 模型；它不会完成视觉或
混合专家练习。

## 大型语言模型 (LLM) 与小型语言模型 (SLM)

LLM 和 SLM 都建立在概率机器学习的基本原理之上，在架构设计、训练方法、数据生成过程和模型评估技术方面采用了相似的方法。然而，这两类模型在几个关键因素上存在差异。

## 小型语言模型的应用

SLM 有广泛的应用场景，包括：

- 聊天机器人：提供客户支持，并以对话方式与用户交流。
- 内容创作：通过生成创意，甚至起草完整文章来协助作者。
- 教育：帮助学生完成写作作业或学习新语言。
- 无障碍：为残障人士创建工具，例如文本转语音系统。

<strong>规模</strong>
  
LLM 与 SLM 的主要区别之一在于模型规模。ChatGPT 等 LLM (GPT-4)估计可包含 1.76 万亿个参数，而 Mistral 7B 等开源 SLM 的参数则少得多，约为 70 亿个。这种差异主要源于模型架构和训练过程的不同。例如，ChatGPT 在编码器-解码器框架中采用自注意力机制，而 Mistral 7B 使用滑动窗口注意力，使其能够在仅解码器模型中更高效地训练。这种架构差异会深刻影响模型的复杂度和性能。

<strong>理解能力</strong>

SLM 通常针对特定领域的性能进行优化，因此具有高度专业化的特点，但在跨多个知识领域提供广泛上下文理解方面可能有所局限。相比之下，LLM 致力于在更全面的层面上模拟类人智能。LLM 使用海量、多样化的数据集进行训练，旨在胜任各种领域的任务，具有更强的通用性和适应能力。因此，LLM 更适用于范围更广的下游任务，例如自然语言处理和编程。

<strong>计算资源</strong>

LLM 的训练和部署都非常消耗资源，通常需要大量计算基础设施，包括大规模 GPU 集群。例如，从头开始训练 ChatGPT 这样的模型，可能需要数千个 GPU 长时间运行。相比之下，参数量较少的 SLM 对计算资源的要求更低。Mistral 7B 等模型可以在配备中等 GPU 能力的本地机器上进行训练和运行，不过训练仍需要多个 GPU 连续工作数小时。

<strong>偏见</strong>

偏见是 LLM 中一个已知的问题，主要源于训练数据的性质。这些模型通常依赖互联网上原始且公开的数据，其中某些群体可能代表不足或描述失实，也可能包含错误标注，或反映受方言、地域差异和语法规则影响的语言偏见。此外，LLM 架构的复杂性也可能无意中加剧偏见，如果不仔细微调，这些问题可能不易察觉。另一方面，SLM 使用范围更受限的领域专用数据集进行训练，因此本质上较不容易受到此类偏见的影响，但也并非完全不会受到影响。

<strong>推理</strong>

SLM 的规模较小，因此在推理速度方面具有显著优势，无需大量并行处理，就能在本地硬件上高效生成输出。相比之下，LLM 由于规模和复杂度较高，通常需要大量并行计算资源才能达到可接受的推理时间。多个用户同时使用时，LLM 的响应速度还会进一步下降，尤其是在大规模部署时。

总而言之，尽管 LLM 和 SLM 都以机器学习为基础，但它们在模型规模、资源需求、上下文理解、对偏见的易感性以及推理速度方面存在显著差异。这些差异决定了它们分别适用于不同的使用场景：LLM 通用性更强但资源消耗更大，而 SLM 能以较低的计算需求高效处理特定领域的任务。

***注意：本课程将以 Microsoft Phi-3 / 3.5 为例介绍 SLM.***

## 介绍 Phi-3 / Phi-3.5 系列

Phi-3 / 3.5 系列主要面向文本、视觉和 Agent (MoE) 应用场景：

### Phi-3 / 3.5 Instruct

主要用于文本生成、聊天补全和内容信息提取等。

**Phi-3-mini**

这款 3.8B 语言模型曾在 Microsoft Foundry 上提供，并通过 Hugging Face 和 Ollama 分发。Microsoft 托管的版本现已退役；可下载权重和本地运行环境需要另行确认。Phi-3 模型在关键基准测试中的表现显著优于参数规模相同或更大的语言模型 (请参阅下方的基准测试数据，数值越高越好)。Phi-3-mini 的表现优于其规模两倍的模型，而 Phi-3-small 和 Phi-3-medium 的表现优于包括 GPT-3.5 在内的更大型模型。

**Phi-3-small 和 medium**

Phi-3-small 仅有 7B 个参数，却在多种语言、推理、编程和数学基准测试中胜过 GPT-3.5T。

拥有 14B 个参数的 Phi-3-medium 延续了这一趋势，表现优于 Gemini 1.0 Pro。

**Phi-3.5-mini**

我们可以将其视为 Phi-3-mini 的升级版。虽然参数量保持不变，但它提升了对多种语言的支持能力 (支持 20 多种语言：阿拉伯语、中文、捷克语、丹麦语、荷兰语、英语、芬兰语、法语、德语、希伯来语、匈牙利语、意大利语、日语、韩语、挪威语、波兰语、葡萄牙语、俄语、西班牙语、瑞典语、泰语、土耳其语和乌克兰语) ​​并增强了对长上下文的支持。

拥有 3.8B 个参数的 Phi-3.5-mini 表现优于同等规模的语言模型，与规模为其两倍的模型不相上下。

### Phi-3 / 3.5 Vision

我们可以将 Phi-3/3.5 的 Instruct 模型看作 Phi 的理解能力，而 Vision 则赋予 Phi 双眼，让它理解这个世界。


**Phi-3-Vision**

Phi-3-vision 仅有 4.2B 个参数，在通用视觉推理、OCR、表格理解和图表理解任务中延续了这一趋势，表现优于 Claude-3 Haiku 和 Gemini 1.0 Pro V 等更大型模型。


**Phi-3.5-Vision**

Phi-3.5-Vision 也是 Phi-3-Vision 的升级版，新增了对多张图像的支持。你可以把它看作视觉能力的提升：它不仅能看图片，还能看视频。

在 OCR、表格和图表理解任务中，Phi-3.5-vision 的表现优于 Claude-3.5 Sonnet 和 Gemini 1.5 Flash 等更大型模型；在通用视觉知识推理任务中则不相上下。支持多帧输入，即可对多张输入图像进行推理


### Phi-3.5-MoE

***专家混合(MoE)*** 使模型能够以少得多的计算资源进行预训练，这意味着在与稠密模型相同的计算预算下，你可以大幅扩展模型或数据集规模。具体而言，MoE 模型在预训练期间应能更快达到与其稠密模型对应版本相同的质量。

Phi-3.5-MoE 由 16 个 3.8B 专家模块组成。Phi-3.5-MoE 仅有 6.6B 个激活参数，却能在推理、语言理解和数学方面达到与规模大得多的模型相近的水平。

我们可以根据不同场景使用 Phi-3/3.5 系列模型。与 LLM 不同，你可以将 Phi-3/3.5-mini 或 Phi-3/3.5-Vision 部署在边缘设备上。


## 如何使用 Phi-3/3.5 系列模型

我们希望在不同场景中使用 Phi-3/3.5。接下来，我们将根据不同场景使用 Phi-3/3.5。

![phi3](../../../translated_images/zh-CN/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### 通过云 API 进行推理

**Microsoft Foundry Models**

> **注意:** GitHub Models 已于 2026 年 7 月底退役。 [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 是其直接替代方案。

> **生命周期阻碍 (核查日期：2026 年 12 月 11 日):** Phi-3/3.5 托管服务已从 Microsoft Foundry 退役。托管的 Phi-4 后继服务将于 **2027 年 1 月 17 日**, 退役，因此不符合课程的 **2027 年 6 月 11 日** 审核截止日期。不要将其部署为替代方案并使用六个月。请参阅 [提供商生命周期审查](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

以下比较展示的是原始教学场景，并非当前的
部署建议。可下载权重、本地运行环境和第三方托管各有不同的许可和支持政策；
这些方案均未获得认证，且其认证状态不因
Microsoft 托管服务退役而改变。

- 演示：Phi-3-mini 和 Phi-3.5-mini 在中文场景中的效果比较

![phi3](../../../translated_images/zh-CN/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/zh-CN/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

在确认满足所需学习周期的受支持 Phi
托管方案之前，云端文本、视觉和 MoE 练习均无法进行。纯文本模型
不能替代视觉模型，稠密模型推理也无法演示
MoE。 [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
提供了实现方面的背景信息，但其中的示例也需要进行上述生命周期
和能力检查。


**NVIDIA NIM**

除了基于云的 Microsoft Foundry Models 目录外，你还可以使用 [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) 完成相关调用。你可以访问 NVIDIA NIM，调用 Phi-3/3.5 系列的 API。NVIDIA NIM (NVIDIA Inference Microservices) 是一套加速推理微服务，旨在帮助开发者在云端、数据中心和工作站等各种环境中高效部署 AI 模型。

以下是 NVIDIA NIM 的一些主要功能：

- **易于部署:** NIM 只需一条命令即可部署 AI 模型，因此可以轻松集成到现有工作流中。
- **性能优化:** 它利用 NVIDIA 预先优化的推理引擎（如 TensorRT 和 TensorRT-LLM），确保低延迟和高吞吐量。
- **可扩展性:** NIM 支持在 Kubernetes 上自动扩缩容，能够有效处理不断变化的工作负载。
- **安全性与控制:** 组织可以在自己管理的基础设施上自行托管 NIM 微服务，从而掌控自己的数据和应用程序。
- **标准 API:** NIM 提供行业标准 API，便于构建和集成聊天机器人、AI 助手等 AI 应用程序。

NIM 是 NVIDIA AI Enterprise 的一部分，该平台旨在简化 AI 模型的部署和投入运营，确保模型在 NVIDIA GPU 上高效运行。

- 演示：使用 NVIDIA NIM 调用 Phi-3.5-Vision-API  [[点击此链接](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### 本地运行/Phi-3.5
对于 Phi-3 或 GPT-3 等任何语言模型，推理是指根据接收到的输入生成回答或预测的过程。当你向 Phi-3 提供提示或问题时，它会使用经过训练的神经网络分析训练数据中的模式和关系，从而推断出最有可能且最相关的回答。

**Hugging Face Transformers**
Hugging Face Transformers 是一个功能强大的自然语言处理 (NLP) 及其他机器学习任务库。以下是它的一些主要特点：

1. <strong>预训练模型</strong>: 它提供数千个预训练模型，可用于文本分类、命名实体识别、问答、摘要、翻译和文本生成等各种任务。

2. <strong>框架互操作性</strong>: 该库支持多个深度学习框架，包括 PyTorch、TensorFlow 和 JAX。这使你能够在一个框架中训练模型，然后在另一个框架中使用它。

3. <strong>多模态能力</strong>: 除了 NLP，Hugging Face Transformers 还支持计算机视觉任务 (例如图像分类、目标检测) 以及音频处理任务 (例如语音识别、音频分类).

4. <strong>易于使用</strong>: 该库提供 API 和工具，可轻松下载和微调模型，让初学者和专家都能使用。

5. <strong>社区和资源</strong>: Hugging Face 拥有活跃的社区以及丰富的文档、教程和指南，帮助用户入门并充分利用该库。
[官方文档](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) 或其 [GitHub 存储库](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

这是最常用的方法，但也需要 GPU 加速。毕竟，Vision 和 MoE 等场景需要大量计算，如果不进行量化，在 CPU 上运行会非常慢。


- 演示：使用 Transformer 调用 Phi-3.5-Instruct [点击此链接](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- 演示：使用 Transformer 调用 Phi-3.5-Vision [点击此链接](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- 演示：使用 Transformer 调用 Phi-3.5-MoE [点击此链接](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 是一个旨在让你更轻松地在本机运行大型语言模型的平台 (LLM) 。它支持 Llama 3.1、Phi 3、Mistral 和 Gemma 2 等各种模型。该平台将模型权重、配置和数据打包到一个软件包中，简化了操作流程，让用户更容易自定义并创建自己的模型。Ollama 可用于 macOS、Linux 和 Windows。如果你想在不依赖云服务的情况下试用或部署 LLM，它是一个很好的工具。Ollama 是最直接的方式，只需执行以下命令即可。


```bash

ollama run phi3.5

```

### Foundry Local 文本诊断

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 可在
你自己的硬件上运行推理，无需云订阅或模型 API 密钥。
初次安装、下载模型和下载执行提供程序都需要
网络连接和足够的磁盘空间。 <strong>执行提供程序</strong> 是
用于在 CPU、GPU 或 NPU 上运行模型的运行时组件。

此可选诊断使用 CLI **0.14.0** 进行了验证，并使用缓存的 CPU
版本 **`Phi-4-mini-instruct-generic-cpu:5`**. CLI 和 OpenAI SDK 请求
均返回了文本。 [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
和 [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
目前均为预览版：其文档允许在不另行通知的情况下进行破坏性更改。
**尚未验证六个月的支持期限.** 请将此内容视为当前的文本
诊断，而不是本课程的完成内容，也不能替代云实验。

使用以下指南安装运行时： [Foundry Local 安装指南](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
请在本机上运行以下操作，不要在 Codespaces 或开发
容器内运行。在 CLI 0.14.0 中，检查现有服务器和所选模型：

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

如果没有正在运行的服务器，请使用以下命令启动： `foundry server start`。如果所选
模型尚未缓存，请先查看其许可证、下载大小和支持的硬件。下载是单独且明确的操作：
如果所选

```shell
foundry model download phi-4-mini
```

模型已缓存，请尝试发送一个简短请求。这只能检查生成情况，不能验证模型的准确性或支持期限：
模型的准确性或支持期限：

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

接下来，在课程的 Python 环境中使用已安装 `openai` 该软件包。
在存储库根目录中运行 [Python 诊断脚本](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

该脚本会读取服务器当前的回环地址，以及 CLI 实际选定的模型 ID。
它不会下载模型、启动服务器或使用云凭据。端口可能会在不同运行之间发生变化，因此不要复制旧地址。
端口可能会在不同运行之间发生变化，因此不要复制旧地址。
如果所选模型尚未缓存，或者服务器尚未就绪，脚本会停止并给出
说明。

Foundry Local 在此处使用 `/v1/chat/completions` ，而不是云端
`/openai/v1/responses` 路径。占位密钥仅供 OpenAI
客户端接口使用，并非 Azure 密钥。仅替换端点无法移植课程中的 Responses 历史记录、嵌入、图像、托管代理或
微调练习。本次诊断未验证本地视觉、MoE 或工具执行练习。
本次诊断未验证本地视觉、MoE 或工具执行练习。
本次诊断未验证本地视觉、MoE 或工具执行练习。

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) 是一款跨平台的机器学习加速器，支持推理和训练。ONNX Runtime for Generative AI (GENAI) 是一款功能强大的工具，可帮助你在各种平台上高效运行生成式 AI 模型。 

## 什么是 ONNX Runtime？
ONNX Runtime 是一个开源项目，可实现机器学习模型的高性能推理。它支持采用开放神经网络交换 (ONNX) 格式的模型，该格式是表示机器学习模型的标准。ONNX Runtime 推理可加快客户体验并降低成本，支持来自 PyTorch 和 TensorFlow 等深度学习框架的模型/以及 scikit-learn、LightGBM、XGBoost 等传统机器学习库中的模型。ONNX Runtime 兼容不同的硬件、驱动程序和操作系统，并通过利用硬件加速器以及图优化和转换来提供最佳性能。

## 什么是生成式 AI？
生成式 AI 是指能够根据训练数据生成新内容（如文本、图像或音乐）的 AI 系统。例如 GPT-3 这样的语言模型和 Stable Diffusion 这样的图像生成模型。ONNX Runtime for GenAI 库为 ONNX 模型提供生成式 AI 循环，包括使用 ONNX Runtime 进行推理、logits 处理、搜索和采样，以及 KV 缓存管理。

## ONNX Runtime for GENAI
ONNX Runtime for GENAI 扩展了 ONNX Runtime 的功能，以支持生成式 AI 模型。以下是它的一些主要功能：

- **广泛的平台支持:** 它可在各种平台上运行，包括 Windows、Linux、macOS、Android 和 iOS。
- **模型支持:** 它支持许多热门生成式 AI 模型，例如 LLaMA、GPT-Neo、BLOOM 等。
- **性能优化:** 它包含针对 NVIDIA GPU、AMD GPU 等不同硬件加速器的优化。
- **易于使用:** 它提供便于集成到应用程序中的 API，只需少量代码即可生成文本、图像和其他内容
- 用户可以调用高级别的生成() 方法，也可以在循环中逐次运行模型，每次生成一个 token，并可选择在循环中更新生成参数。
- ONNX Runtime 还支持贪心搜索、/束搜索以及 TopP、TopK 采样来生成 token 序列，并内置重复惩罚等 logits 处理功能。你还可以轻松添加自定义评分。

## 开始使用
若要开始使用 ONNX Runtime for GENAI，可以按照以下步骤操作：

### 安装 ONNX Runtime：
```Python
pip install onnxruntime
```
### 安装生成式 AI 扩展：
```Python
pip install onnxruntime-genai
```

### 运行模型：以下是一个简单的 Python 示例：
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### 演示：使用 ONNX Runtime GenAI 调用 Phi-3.5-Vision


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


<strong>其他</strong>

除了 ONNX Runtime、Ollama 和 Foundry Local 这些参考方法之外，我们还可以根据不同厂商提供的模型参考方法，完成量化模型的参考实现。例如，使用 Apple Metal 的 Apple MLX 框架、使用 NPU 的 Qualcomm QNN，以及使用 CPU/GPU 等。你还可以从 [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## 更多内容

我们已经了解了 Phi-3/3.5 Family 的基础知识，但若要进一步了解 SLM，还需要掌握更多知识。你可以在 Phi-3 Cookbook 中找到答案。若想了解更多信息，请访问 [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->