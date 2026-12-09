# 使用 Meta 家族模型构建

## 介绍

本课程将涵盖：

- 探索 Meta 两个主要系列模型——Llama 3.1 和 Llama 3.2，以及代码示例中使用的当前可用替代模型（Llama 3.3 和 Llama 4） 
- 了解每个模型的用例和适用场景 
- 展示每个模型独特功能的代码示例 


## Meta 家族模型

在本课中，我们将探索 Meta 系列（或称“Llama Herd”）中的 2 个模型——Llama 3.1 和 Llama 3.2。可运行的代码示例使用 Llama 3.3 和 Llama 4，它们是 Microsoft Foundry Models 目录中目前可用的替代选项。

这些模型有不同的变体，并且可以在[Microsoft Foundry Models 目录](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)中找到。

> **注意：** GitHub Models 已于 2026 年 7 月底停用。有关如何使用 [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) 借助 AI 模型进行原型设计的更多详情，请参阅此处。

> **注意：** 本课程最初编写时针对的特定模型版本（Llama 3.1 70B/405B Instruct、Llama 3.2 11B/90B Vision Instruct）已从 Microsoft Foundry Models 目录中退役。以下代码示例使用 `Llama-3.3-70B-Instruct` 和 `Llama-4-Scout-17B-16E-Instruct` 作为 Microsoft Foundry Models 目录中当前可用的替代选项，因此现在仍可运行。

模型变体（如本课程最初所涵盖的内容）： 
- Llama 3.1 - 70B Instruct（已退役） 
- Llama 3.1 - 405B Instruct（已退役） 
- Llama 3.2 - 11B Vision Instruct（已退役） 
- Llama 3.2 - 90B Vision Instruct（已退役） 

目前代码示例中使用的可用替代方案： 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*注意：上文讨论的 Llama 3 变体仅为提供历史背景而保留，现已无法在 Microsoft Foundry Models 中使用。*

## Llama 3.1

Llama 3.1 拥有 4050 亿参数，属于开源大型语言模型类别。

该模型是早期发布的 Llama 3 的升级版，提供了：

- 更大的上下文窗口 - 128k 令牌对比 8k 令牌
- 更大的最大输出令牌数 - 4096 对比 2048
- 更好的多语言支持 - 由于训练令牌数量增加

这些改进使得 Llama 3.1 能够处理更复杂的构建生成式 AI 应用的用例，包括：
- 原生函数调用 - 能够调用 LLM 工作流程之外的外部工具和函数
- 更好的检索增强生成（RAG）性能 - 受益于更大的上下文窗口
- 合成数据生成 - 能够为微调等任务创建有效数据

### 原生函数调用

Llama 3.1 进行了微调，以更有效地进行函数或工具调用。它还内置了两个工具，模型可以根据用户的提示识别出需要使用这些工具。它们是：

- **Brave Search** - 可以通过网络搜索获取最新信息，比如天气
- **Wolfram Alpha** - 可以进行更复杂的数学计算，因此无需编写您自己的函数

您也可以创建自己的自定义工具，供 LLM 调用。

在下面的代码示例中：

- 我们在系统提示中定义可用工具（brave_search, wolfram_alpha）。
- 发送一个用户提示，询问某个城市的天气。
- LLM 将以调用 Brave Search 工具的形式响应，类似 `<|python_tag|>brave_search.call(query="Stockholm weather")`

*注意：此示例仅调用工具，若想获取结果，您需要在 Brave API 页面创建免费账户并定义该函数本身。*

```python 
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Meta-Llama-3.1-405B-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-3.3-70B-Instruct, a currently available alternative, instead
model_name = "Llama-3.3-70B-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)


tool_prompt=f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

Environment: ipython
Tools: brave_search, wolfram_alpha
Cutting Knowledge Date: December 2023
Today Date: 23 July 2024

You are a helpful assistant<|eot_id|>
"""

messages = [
    {"role": "system", "content": tool_prompt},
    {"role": "user", "content": "What is the weather in Stockholm?"},

]

response = client.chat.completions.create(messages=messages, model=model_name)

print(response.choices[0].message.content)
```

## Llama 3.2

尽管属于大型语言模型，Llama 3.1 的一个限制是缺乏多模态能力。也就是说，它不能使用图像等不同类型的输入作为提示并提供响应。而这正是 Llama 3.2 的主要特性之一。这些特征还包括：

- 多模态能力 - 能够处理文本和图像提示
- 小到中等规模变体（11B 和 90B） - 提供灵活的部署选项
- 纯文本变体（1B 和 3B） - 允许模型在边缘/移动设备上部署，并提供低延迟

多模态支持代表着开源模型领域迈出了一大步。下面的代码示例同时使用图像和文本提示来分析图像。由于 Llama 3.2 90B Vision Instruct 已停止使用，此示例使用 `Llama-4-Scout-17B-16E-Instruct`，这是一个目前可用的原生多模态替代方案。 


### 多模态支持（Llama 3.2 概念；示例使用 `Llama-4-Scout-17B-16E-Instruct`）

```python 
import base64
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Llama-3.2-90B-Vision-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-4-Scout-17B-16E-Instruct, a currently available natively multimodal alternative, instead
model_name = "Llama-4-Scout-17B-16E-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)

# Images are sent as a base64-encoded data URL inside the user message
with open("sample.jpg", "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that describes images in detail.",
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}",
                        "detail": "low",
                    },
                },
            ],
        },
    ],
    model=model_name,
)

print(response.choices[0].message.content)
```

## 学习永不止步，继续前行

完成本课程后，请查看我们的[生成式 AI 学习合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)，继续提升您的生成式 AI 知识！

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->