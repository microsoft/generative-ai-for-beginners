# 面向初学者的生成式 AI 小型语言模型简介
生成式 AI 是一个引人入胜的人工智能领域，专注于创建能够生成新内容的系统。这些内容涵盖文本和图像、音乐，甚至完整的虚拟环境。生成式 AI 最令人兴奋的应用之一，便是语言模型领域。

## 什么是小型语言模型？

小型语言模型 (SLM) 是大型语言模型 (LLM) 的一种缩小版本，它沿用了 LLM 的许多架构原理和技术，同时显著降低了计算资源占用。 

SLM 是一种旨在生成类人文本的语言模型。与 GPT-4 等较大型模型相比，SLM 更紧凑、更高效，因此非常适合计算资源有限的应用。尽管规模较小，它们仍能执行各种任务。通常，SLM 通过压缩或蒸馏 LLM 构建，旨在保留原始模型的大部分功能和语言能力。缩小模型规模降低了整体复杂性，使 SLM 在内存使用和计算需求方面都更加高效。即使经过这些优化，SLM 仍能执行范围广泛的自然语言处理 (NLP) 任务：

- 文本生成：创建连贯且符合上下文的句子或段落。
- 文本补全：根据给定提示预测并补全句子。
- 翻译：将文本从一种语言转换为另一种语言。
- 摘要：将较长的文本精简为更短、更易于理解的摘要。

不过，与较大型模型相比，其性能或理解深度可能会有所取舍。 

## 小型语言模型如何工作？
SLM 使用海量文本数据进行训练。在训练过程中，它们会学习语言的模式和结构，从而能够生成语法正确且符合上下文的文本。训练过程包括：

- 数据收集：从各种来源收集大型文本数据集。
- 预处理：清理和整理数据，使其适用于训练。
- 训练：使用机器学习算法教会模型如何理解和生成文本。
- 微调：调整模型，以提升其在特定任务上的表现。

SLM 的发展顺应了对可部署于资源受限环境中的模型日益增长的需求，例如移动设备或边缘计算平台。在这些环境中，由于全面版 LLM 对资源需求过高，可能并不实用。SLM 专注于提升效率，在性能与可及性之间取得平衡，从而能够在不同领域得到更广泛的应用。

![slm](../../../translated_images/zh-CN/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## 学习目标

在本课中，我们希望介绍 SLM 相关知识，并结合 Microsoft Phi-3，学习其在文本内容、视觉和 MoE 中的不同应用场景。

完成本课后，你应该能够回答以下问题：

- 什么是 SLM？
- SLM 和 LLM 有什么区别？
- 什么是 Microsoft Phi-3/3.5 系列？
- 如何使用 Microsoft Phi-3/3.5 系列进行推理？

准备好了吗？我们开始吧。

## 大型语言模型 (LLM) 与小型语言模型 (SLM) 的区别

LLM 和 SLM 都建立在概率机器学习的基本原理之上，在架构设计、训练方法、数据生成过程和模型评估技术方面采用了类似的方法。不过，有几个关键因素使这两类模型有所区别。

## 小型语言模型的应用

SLM 有广泛的应用场景，包括：

- 聊天机器人：提供客户支持，并以对话方式与用户互动。
- 内容创作：协助作者生成创意，甚至起草整篇文章。
- 教育：帮助学生完成写作作业或学习新语言。
- 无障碍：为残障人士创建工具，例如文本转语音系统。

<strong>规模</strong>
  
LLM 和 SLM 的一个主要区别在于模型规模。ChatGPT (GPT-4) 等 LLM 估计可包含 1.76 万亿个参数，而 Mistral 7B 等开源 SLM 的参数量则少得多，约为 70 亿个。这种差异主要源于模型架构和训练过程的不同。例如，ChatGPT 在编码器-解码器框架内采用自注意力机制，而 Mistral 7B 使用滑动窗口注意力，使其能够在仅解码器模型中更高效地训练。这种架构差异对模型的复杂性和性能有着深远影响。

<strong>理解能力</strong>

SLM 通常针对特定领域的性能进行优化，因此具有较强的专业性，但在跨多个知识领域提供广泛上下文理解方面可能存在局限。相比之下，LLM 致力于在更全面的层面上模拟类人智能。LLM 在海量、多样化的数据集上训练，旨在适用于各种领域，具备更强的通用性和适应性。因此，LLM 更适合更广泛的下游任务，例如自然语言处理和编程。

<strong>计算</strong>

LLM 的训练和部署都是资源密集型过程，通常需要大量计算基础设施，包括大规模 GPU 集群。例如，从头开始训练 ChatGPT 这样的模型，可能需要数千个 GPU 并持续很长时间。相比之下，SLM 的参数量较少，对计算资源的要求更容易满足。Mistral 7B 这样的模型可以在配备中等 GPU 算力的本地计算机上训练和运行，不过训练仍需要多个 GPU 花费数小时。

<strong>偏见</strong>

偏见是 LLM 中一个已知的问题，主要源于训练数据的特性。这些模型通常依赖互联网上未经处理且公开可用的数据，这些数据可能对某些群体代表不足或描述失实、包含错误标注，或反映受方言、地域差异和语法规则影响的语言偏见。此外，LLM 架构的复杂性可能会无意中加剧偏见，如果不进行谨慎的微调，这些偏见可能不会被发现。另一方面，SLM 使用限制更多、领域特定的数据集进行训练，因此天生较不容易受到此类偏见的影响，但并非完全不受影响。

<strong>推理</strong>

SLM 规模较小，因此在推理速度方面具有显著优势，无需大量并行处理即可在本地硬件上高效生成输出。相比之下，LLM 由于规模和复杂性较高，通常需要大量并行计算资源才能达到可接受的推理时间。多个用户同时使用时，LLM 的响应速度会进一步下降，尤其是在大规模部署时。

总之，LLM 和 SLM 虽然都以机器学习为基础，但在模型规模、资源需求、上下文理解能力、对偏见的易感性和推理速度方面存在显著差异。这些区别体现了它们分别适用于不同的使用场景：LLM 通用性更强但资源消耗较大，而 SLM 则以较低的计算需求提供更具领域针对性的效率。

***注意：本课将以 Microsoft Phi-3 / 3.5 为例介绍 SLM。***

## Phi-3 / Phi-3.5 系列简介

Phi-3 / 3.5 系列主要面向文本、视觉和 Agent (MoE) 应用场景：

### Phi-3 / 3.5 Instruct

主要用于文本生成、聊天补全和内容信息提取等。

**Phi-3-mini**

这款 3.8B 语言模型可在 Microsoft Foundry、Hugging Face 和 Ollama 上使用。在关键基准测试中，Phi-3 模型的表现显著优于参数量相同或更多的语言模型（参见下方的基准测试数据，数值越高越好）。Phi-3-mini 的表现优于其两倍规模的模型，而 Phi-3-small 和 Phi-3-medium 的表现优于包括 GPT-3.5 在内的更大型模型。

**Phi-3-small 和 medium**

Phi-3-small 仅有 7B 个参数，却在各种语言、推理、编程和数学基准测试中胜过 GPT-3.5T。

拥有 14B 个参数的 Phi-3-medium 延续了这一趋势，表现优于 Gemini 1.0 Pro。

**Phi-3.5-mini**

我们可以将它视为 Phi-3-mini 的升级版。虽然参数量保持不变，但它增强了多语言支持能力（支持 20 多种语言：阿拉伯语、中文、捷克语、丹麦语、荷兰语、英语、芬兰语、法语、德语、希伯来语、匈牙利语、意大利语、日语、韩语、挪威语、波兰语、葡萄牙语、俄语、西班牙语、瑞典语、泰语、土耳其语、乌克兰语），并增强了对长上下文的支持。

拥有 3.8B 个参数的 Phi-3.5-mini，其表现优于同等规模的语言模型，并与其两倍规模的模型相当。

### Phi-3 / 3.5 Vision

我们可以将 Phi-3/3.5 的 Instruct 模型视为 Phi 的理解能力，而 Vision 则赋予 Phi 双眼，让它能够理解世界。


**Phi-3-Vision**

Phi-3-vision 仅有 4.2B 个参数，延续了这一趋势，在通用视觉推理任务、OCR 以及表格和图表理解任务中的表现均优于 Claude-3 Haiku 和 Gemini 1.0 Pro V 等更大型模型。


**Phi-3.5-Vision**

Phi-3.5-Vision 也是 Phi-3-Vision 的升级版，新增了对多张图像的支持。你可以将它视为视觉能力的提升：它不仅能看图，还能看视频。

在 OCR、表格和图表理解任务中，Phi-3.5-vision 的表现优于 Claude-3.5 Sonnet 和 Gemini 1.5 Flash 等更大型模型；在通用视觉知识推理任务中的表现则与它们相当。支持多帧输入，即可以对多个输入图像进行推理


### Phi-3.5-MoE

***专家混合模型 (MoE)*** 能够以少得多的计算资源对模型进行预训练，这意味着在与稠密模型相同的计算预算下，你可以大幅扩大模型或数据集的规模。具体来说，在预训练期间，MoE 模型应能以快得多的速度达到与其稠密模型对应版本相同的质量。

Phi-3.5-MoE 由 16 个 3.8B 专家模块组成。Phi-3.5-MoE 仅有 6.6B 个激活参数，却能在推理、语言理解和数学方面达到与规模大得多的模型相似的水平

我们可以根据不同场景使用 Phi-3/3.5 系列模型。与 LLM 不同，你可以将 Phi-3/3.5-mini 或 Phi-3/3.5-Vision 部署在边缘设备上。


## 如何使用 Phi-3/3.5 系列模型

我们希望在不同场景中使用 Phi-3/3.5。接下来，我们将根据不同场景使用 Phi-3/3.5。

![phi3](../../../translated_images/zh-CN/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### 通过云 API 进行推理

**Microsoft Foundry Models**

> **注意：** GitHub Models 已于 2026 年 7 月底停止服务。[Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 是其直接替代方案。

> **注意：** Phi-3/3.5 全系列（Instruct、Vision 和 MoE 变体）已于 2025-08-30 从 Microsoft Foundry Models 目录中停止提供。请改用其中的 `Phi-4`（Instruct）或 `Phi-4-mini-instruct`——以下 Phi-3/3.5 示例仍可通过 Hugging Face、Ollama、ONNX Runtime 和 NVIDIA NIM 运行。

Microsoft Foundry Models 现已提供 Phi-4 后续模型。按照云 API 示例操作时，请改用 `Phi-4` 或 `Phi-4-mini-instruct`，而不是已停止提供的 Phi-3/3.5 模型。

- 演示：比较 Phi-3-mini 和 Phi-3.5-mini 在中文场景中的效果

![phi3](../../../translated_images/zh-CN/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/zh-CN/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

如果你想在云端使用视觉（多模态）模型，请通过 Microsoft Foundry 使用当前可用的 `Phi-4-multimodal-instruct`，而不是已停止提供的 Phi-3/3.5 Vision 模型；对于文本任务，请使用 `Phi-4` 或 `Phi-4-mini-instruct`。Phi-3.5 MoE 模型已从 Microsoft Foundry 停止提供，因此如果你想体验该模型，请使用本课介绍的其他选项（例如 Hugging Face）。如果你感兴趣，可以阅读 Phi Cookbook，了解如何通过 Microsoft Foundry 调用 Phi 模型[点击此链接](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

除了基于云的 Microsoft Foundry Models 目录之外，你还可以使用 [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) 来完成相关调用。你可以访问 NVIDIA NIM，完成对 Phi-3/3.5 系列的 API 调用。NVIDIA NIM (NVIDIA Inference Microservices) 是一套加速推理微服务，旨在帮助开发者在各种环境中高效部署 AI 模型，包括云、数据中心和工作站。

以下是 NVIDIA NIM 的一些主要功能：

- **易于部署：** NIM 允许通过单条命令部署 AI 模型，因此可以轻松集成到现有工作流中。
- **优化的性能：** 它利用 NVIDIA 预优化的推理引擎（如 TensorRT 和 TensorRT-LLM），确保低延迟和高吞吐量。
- **可扩展性：** NIM 支持在 Kubernetes 上自动扩缩容，使其能够有效处理不同的工作负载。
- **安全与控制：** 组织可以通过在自己管理的基础设施上自行托管 NIM 微服务，保持对其数据和应用程序的控制。
- **标准 API：** NIM 提供行业标准 API，可轻松构建和集成聊天机器人、AI 助手等 AI 应用程序。

NIM 是 NVIDIA AI Enterprise 的一部分，该产品旨在简化 AI 模型的部署和运营，确保它们在 NVIDIA GPU 上高效运行。

- 演示：使用 NVIDIA NIM 调用 Phi-3.5-Vision-API  [[点击此链接](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### 在本地运行 Phi-3/3.5
推理是指 Phi-3 或 GPT-3 等任何语言模型根据接收到的输入生成响应或预测的过程。当你向 Phi-3 提供提示或问题时，它会利用训练好的神经网络，通过分析训练数据中的模式和关系，推断出最可能且最相关的响应。

**Hugging Face Transformer**
Hugging Face Transformers 是一个功能强大的库，专为自然语言处理 (NLP) 和其他机器学习任务而设计。以下是有关它的一些要点：

1. <strong>预训练模型</strong>：它提供数千个预训练模型，可用于各种任务，例如文本分类、命名实体识别、问答、摘要、翻译和文本生成。

2. <strong>框架互操作性</strong>：该库支持多种深度学习框架，包括 PyTorch、TensorFlow 和 JAX。这让你可以在一个框架中训练模型，并在另一个框架中使用它。

3. <strong>多模态功能</strong>：除了 NLP，Hugging Face Transformers 还支持计算机视觉任务（例如图像分类、目标检测）和音频处理任务（例如语音识别、音频分类）。

4. <strong>易于使用</strong>：该库提供 API 和工具，可轻松下载和微调模型，让初学者和专家都能使用。

5. <strong>社区和资源</strong>：Hugging Face 拥有活跃的社区，以及丰富的文档、教程和指南，可帮助用户入门并充分利用该库。
[官方文档](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst)或其 [GitHub 存储库](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst)。

这是最常用的方法，但也需要 GPU 加速。毕竟，视觉和 MoE 等场景需要大量计算，如果不进行量化，在 CPU 上运行会非常慢。


- 演示：使用 Transformer 调用 Phi-3.5-Instruct [点击此链接](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- 演示：使用 Transformer 调用 Phi-3.5-Vision [点击此链接](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- 演示：使用 Transformer 调用 Phi-3.5-MoE [点击此链接](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 是一个平台，旨在让你更轻松地在本地计算机上运行大型语言模型 (LLM)。它支持 Llama 3.1、Phi 3、Mistral 和 Gemma 2 等各种模型。该平台将模型权重、配置和数据打包到一个软件包中，简化了整个流程，让用户更容易自定义并创建自己的模型。Ollama 可用于 macOS、Linux 和 Windows。如果你想在不依赖云服务的情况下试验或部署 LLM，这是一个很棒的工具。Ollama 是最直接的方式，你只需执行以下命令即可。


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 是 Microsoft 提供的离线本地设备运行时，可完全在自己的硬件上运行 Phi 等模型，无需 Azure 订阅、API 密钥或网络连接。它会自动选择可用的最佳执行提供程序（NPU、GPU 或 CPU），并提供兼容 OpenAI 的终端节点，因此现有 `openai`/Azure AI Inference SDK 代码只需稍作修改即可指向它。请参阅 [Foundry Local 文档](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst)以开始使用。

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

或者直接在 Python 中使用 SDK：

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) 是一款跨平台的推理和训练机器学习加速器。ONNX Runtime for Generative AI (GENAI) 是一个强大的工具，可帮助你在各种平台上高效运行生成式 AI 模型。 

## 什么是 ONNX Runtime？
ONNX Runtime 是一个开源项目，可实现机器学习模型的高性能推理。它支持 Open Neural Network Exchange (ONNX) 格式的模型，该格式是表示机器学习模型的一种标准。ONNX Runtime 推理能够带来更快的客户体验并降低成本，支持来自 PyTorch 和 TensorFlow/Keras 等深度学习框架的模型，也支持来自 scikit-learn、LightGBM、XGBoost 等经典机器学习库的模型。ONNX Runtime 与不同的硬件、驱动程序和操作系统兼容，并通过在适用时利用硬件加速器以及图优化和转换来提供最佳性能。

## 什么是生成式 AI？
生成式 AI 指能够根据训练数据生成新内容（例如文本、图像或音乐）的 AI 系统。例如 GPT-3 等语言模型和 Stable Diffusion 等图像生成模型。ONNX Runtime for GenAI 库为 ONNX 模型提供生成式 AI 循环，包括使用 ONNX Runtime 进行推理、logits 处理、搜索和采样，以及 KV 缓存管理。

## ONNX Runtime for GENAI
ONNX Runtime for GENAI 扩展了 ONNX Runtime 的功能，以支持生成式 AI 模型。以下是一些主要功能：

- <strong>广泛的平台支持：</strong>它可在各种平台上运行，包括 Windows、Linux、macOS、Android 和 iOS。
- <strong>模型支持：</strong>它支持许多热门生成式 AI 模型，例如 LLaMA、GPT-Neo、BLOOM 等。
- <strong>性能优化：</strong>它包含针对不同硬件加速器（如 NVIDIA GPU、AMD GPU 等）的优化2。
- <strong>易于使用：</strong>它提供了便于集成到应用程序中的 API，让你只需编写少量代码即可生成文本、图像和其他内容
- 用户可以调用高级 generate() 方法，也可以在循环中运行模型的每次迭代，每次生成一个 token，并可选择在循环内更新生成参数。
- ONNX Runtime 还支持贪婪搜索/束搜索以及 TopP、TopK 采样以生成 token 序列，并内置重复惩罚等 logits 处理功能。你还可以轻松添加自定义评分。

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

除了 ONNX Runtime、Ollama 和 Foundry Local 参考方法外，我们还可以根据不同厂商提供的模型参考方法，完成量化模型的参考。例如，基于 Apple Metal 的 Apple MLX 框架、搭配 NPU 的 Qualcomm QNN、搭配 CPU/GPU 的 Intel OpenVINO 等。你还可以从 [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst) 获取更多内容


## 更多内容

我们已经了解了 Phi-3/3.5 系列的基础知识，但若要深入了解 SLM，我们还需要掌握更多知识。你可以在 Phi-3 Cookbook 中找到答案。若想了解更多信息，请访问 [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->