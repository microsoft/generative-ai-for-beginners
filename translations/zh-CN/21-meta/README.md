# 使用 Meta 系列模型进行构建 

## 简介 

本课将介绍： 

- 探索 Meta 系列的两款主要模型——Llama 3.1 和 Llama 3.2，以及代码示例中使用的当前可用替代方案 (Llama 3.3 和 Llama 4) 
- 了解各模型的适用场景和使用情境 
- 展示各模型独特功能的代码示例 


## Meta 系列模型 

本课将探索 Meta 系列（即“Llama Herd”）中的两款模型——Llama 3.1 和 Llama 3.2。现有代码示例使用托管版 Llama 3.3 和 Llama 4，但在下文所述的六个月学习窗口内，这些示例仍无法运行。

这些模型有不同的变体，可在 [Microsoft Foundry Models 目录](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **注意:** GitHub Models 已于 2026 年 7 月底退役。以下是有关如何使用 [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) 借助 AI 模型进行原型设计的更多详情。

> **生命周期阻碍 (核查日期：2026 年 12 月 11 日):** 以下使用的托管版 `Llama-3.3-70B-Instruct` 和 `Llama-4-Scout-17B-16E-Instruct` 产品将于 **2027 年 2 月 3 日**, 早于 **2027 年 6 月 11 日** 截止日期退役。由于尚未验证存在符合所需期限的兼容 Meta 替代方案，因此其生成选项保持不变。请参阅 [提供商生命周期审查](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)。这并不意味着可下载的 Llama 权重也将退役，也不意味着其他发布方的产品可作为本 Meta 课程的等效替代品。

若要解除托管实验的阻碍，维护人员需要选择同一发布方提供且生命周期有文档说明的托管方式：经批准的托管计算部署，或单独支持的本地运行时。在更改代码之前，请确认 Llama 许可证、加速器或本地硬件要求、费用，以及下文使用的工具调用和图像输入行为。经核查的计划中未列出这些托管产品的替代方案；请勿切换到其他发布方，也不要假定下载权重就能证明托管实验仍可运行。

经核查的 Foundry Local 目录中没有返回任何 Meta/Llama 条目。本次
审查中也未确认有 Foundry Local 替代品或可运行的本地工具/视觉实验。
请参阅 [本地兼容性矩阵](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

模型变体 (本课程最初涵盖的模型): 
- Llama 3.1 - 70B Instruct (已退役) 
- Llama 3.1 - 405B Instruct (已退役) 
- Llama 3.2 - 11B Vision Instruct (已退役) 
- Llama 3.2 - 90B Vision Instruct (已退役) 

代码示例中使用的当前可用替代方案： 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*注意：上文讨论的 Llama 3 变体仅作历史参考，目前已无法通过 Microsoft Foundry Models 使用.*

## Llama 3.1 

Llama 3.1 拥有 4050 亿个参数，属于开源大型语言模型类别。 

与早期发布的 Llama 3 相比，该模型进行了升级，提供了以下改进： 

- 更大的上下文窗口——128k 个 token，而非 8k 个 token 
- 更大的最大输出 token 数——4096，而非 2048 
- 更好的多语言支持——得益于训练 token 数量的增加 

这些特性使 Llama 3.1 能够处理更复杂的用例，助力构建生成式 AI 应用，包括： 
- 原生函数调用——能够在大型语言模型工作流之外调用外部工具和函数
- 更出色的 RAG 性能——得益于更大的上下文窗口 
- 合成数据生成——能够为微调等任务创建有效数据 

### 原生函数调用 

Llama 3.1 经过微调，更擅长进行函数或工具调用。它还内置了两个工具，模型可根据用户提示判断是否需要使用这些工具。它们是： 

- **Brave Search** - 可通过网页搜索获取最新信息，例如天气情况 
- **Wolfram Alpha** - 可用于执行更复杂的数学计算，因此无需自行编写函数。 

你还可以创建自己的自定义工具，供大型语言模型调用。 

在下面的代码示例中： 

- 我们定义了可用工具 (brave_search, wolfram_alpha) 并在系统提示中进行说明。 
- 发送一个用户提示，询问某个城市的天气。 
- 大型语言模型会调用 Brave Search 工具，响应形式如下 `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*注意：此示例仅发起工具调用。若要获取结果，需要在 Brave API 页面创建免费帐户并定义函数本身。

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

尽管 Llama 3.1 是大型语言模型，但其一项局限是缺乏多模态能力。也就是说，它无法使用图像等不同类型的输入作为提示并提供响应。这正是 Llama 3.2 的主要特性之一。其他特性还包括： 

- 多模态能力——能够评估文本和图像提示 
- 提供小型到中型的不同规格 (11B 和 90B) ——提供灵活的部署选项， 
- 纯文本变体 (1B 和 3B) ——可将模型部署在边缘设备上 / 以及移动设备上，并提供低延迟 

多模态支持代表着开源模型领域的一大进步。下面的代码示例同时使用图像和文本提示来分析图像。由于 Llama 3.2 90B Vision Instruct 已退役，示例改用 `Llama-4-Scout-17B-16E-Instruct`，这是一款目前可用且原生支持多模态的替代方案。 


### 多模态支持 (Llama 3.2 的概念；示例使用 `Llama-4-Scout-17B-16E-Instruct`)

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

## 学习之旅并未止步于此，继续探索吧

完成本课程后，请浏览我们的 [生成式 AI 学习合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 继续提升你的生成式 AI 知识！!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->