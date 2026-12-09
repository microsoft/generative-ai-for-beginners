# 使用 Mistral 模型构建  

## 介绍  

本课将涵盖：  
- 探索不同的 Mistral 模型  
- 了解每个模型的用例和场景  
- 探索展示每个模型独特特性的代码示例。  

## Mistral 模型  

本课我们将探索 3 种不同的 Mistral 模型：  
**Mistral Large**、**Mistral Small** 和 **Mistral Nemo**。  

Mistral Large 和 Mistral Small 可在 [Microsoft Foundry 模型](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 上使用，费用按使用量计入你的 Azure 订阅。Foundry 不再提供 Mistral NeMo，因此本课程仅使用其分词器，该分词器可在本地运行，无需调用 API。

> **注意：** GitHub Models 已于 2026 年 7 月底停用，因此本课程使用 Microsoft Foundry Models。有关如何使用 [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) 通过 AI 模型进行原型设计的更多详情，请参阅此处。 


## Mistral Large 3
Mistral Large 3 是 Mistral 目前的旗舰模型，专为企业用途而设计。在 Microsoft Foundry 上，其模型 ID 为 `Mistral-Large-3`。

> **注意：** 本课程的早期版本使用的是 Mistral Large 2 (`Mistral-large-2407`)。该模型及其后续版本 `Mistral-large-2411` 已从 Microsoft Foundry 中退役，因此示例现在使用 Mistral Large 3。

与早期的 Mistral Large 版本相比，该模型提供
-  更大的上下文窗口 - 最多 256k 个 token
-  采用 Apache 2.0 许可的开放权重，使用稀疏混合专家（MoE）架构
-  多语言性能出色 - 支持的语言包括：英语、法语、德语、西班牙语、意大利语、葡萄牙语、荷兰语、俄语、中文、日语、韩语、阿拉伯语和印地语。

凭借这些特性，Mistral Large 在以下方面表现优异：  
- *检索增强生成（RAG）* - 由于更大的上下文窗口  
- <em>函数调用</em> - 该模型支持原生函数调用，允许与外部工具和 API 集成。调用方式可以并行或顺序执行。  
- <em>代码生成</em> - 该模型在 Python、Java、TypeScript 和 C++ 代码生成方面表现出色。  

### 使用 Mistral Large 3 的 RAG 示例 

在这个示例中，我们使用 Mistral Large 3 对一份文本文件运行 RAG 模式。问题以韩语书写，询问作者上大学前的活动。 

它使用 Cohere Embed v4 模型 (`embed-v-4-0`) 为文本文档和问题创建嵌入。对于此示例，它使用 faiss Python 包作为向量存储。 

示例使用 `openai` Python 包（`pip install openai`）调用 Microsoft Foundry Models，通过 Foundry 资源兼容 OpenAI 的 `/openai/v1/` 端点。 

发给 Mistral 模型的提示包括问题和与问题相似的检索块。模型随后提供自然语言回复。  

```python 
pip install faiss-cpu
```

```python 
import requests
import numpy as np
import faiss
import os

from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# The openai SDK uses the Foundry resource's OpenAI-compatible /openai/v1/ route.
# This works whether your endpoint is the resource URL, ends in /models, or is a project endpoint.
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
from urllib.parse import urlsplit

parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = requests.get('https://raw.githubusercontent.com/run-llama/llama_index/main/docs/examples/data/paul_graham/paul_graham_essay.txt')
text = response.text

chunk_size = 2048
chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
len(chunks)

embed_model_name = "embed-v-4-0" # Cohere Embed v4

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings)


d = text_embeddings.shape[1]
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding)


D, I = index.search(question_embeddings.reshape(1, -1), k=2) # distance, index
retrieved_chunks = [chunks[i] for i in I.tolist()[0]]

prompt = f"""
Context information is below.
---------------------
{retrieved_chunks}
---------------------
Given the context information and not prior knowledge, answer the query.
Query: {question}
Answer:
"""


chat_response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(chat_response.choices[0].message.content)
```

## Mistral Small  
Mistral Small 是 Mistral 系列中另一款属于高级/企业分类的模型。顾名思义，该模型属于小型语言模型（SLM）。使用 Mistral Small 的优势包括：  
- 与 Mistral 大型语言模型如 Mistral Large 和 NeMo 相比节省成本 - 价格下降 80%  
- 低延迟 - 响应速度较 Mistral 的大型语言模型更快  
- 灵活 - 可部署于不同环境，对资源需求限制较少。  


Mistral Small 适合：  
- 基于文本的任务，如摘要、情感分析和翻译。  
- 因其成本效益适合频繁请求的应用  
- 低延迟的代码任务，如代码审查和建议  

> **注意：** 原始的 `Mistral-small` 模型已从 Microsoft Foundry 退役。示例使用 `mistral-small-2503`（Mistral Small 3.1）。模型会随着时间推移而退役，因此请查看 [Foundry 模型退役计划](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)，如果该模型已退役，请使用 Foundry 目录中最新的 Mistral Small。

## Mistral Small 与 Mistral Large 的比较  

为展示 Mistral Small 与 Large 在延迟上的差异，请运行下方单元格。  

你应会看到响应时间差异在 3-5 秒之间。也请注意同一提示词下两者的回复长度和风格。  

```python 

import os 
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "mistral-small-2503"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

```python 

import os
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

## Mistral NeMo  

Mistral NeMo 是一个根据 Apache 2.0 许可证发布的开放模型。 

它被视作 Mistral 早期开源大型语言模型 Mistral 7B 的升级版本。  

NeMo 模型的其他特点有：  

- *更高效的分词：* 该模型采用 Tekken 分词器，而非更常用的 tiktoken。这使得其在多语言和代码方面性能更优。  

- *微调能力：* 基础模型支持微调，允许在需要微调的场景中更具灵活性。  

- <em>原生函数调用</em> - 与 Mistral Large 类似，该模型经过函数调用训练，是首批开源支持此功能的模型之一。  


### 分词器比较  

在此示例中，我们将比较 Mistral NeMo 与 Mistral Large 在分词处理上的差异。  

两个样例使用相同的提示词。Mistral NeMo 引入了 Tekken 分词器，与早期 Mistral Large 版本使用的旧版 SentencePiece 分词器相比，它所需的 token 更少。Mistral Large 3 现在也使用 Tekken，因此你应该会看到两个样例返回相同数量的 token。 

> **注：**Mistral NeMo 已不再在 Microsoft Foundry 模型目录中提供。以下分词器示例使用 `mistral-common` 包在本地运行，该包会从 Hugging Face 下载每个模型的分词器文件，因此无需部署模型或 API 密钥。

```bash
pip install "mistral-common[hf-hub]"
```

```python 
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Nemo-Instruct-2407"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

```python
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Large-3-675B-Instruct-2512"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

## 学习不会止步于此，继续前行  

完成本课后，请访问我们的 [生成式 AI 学习合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 继续提升你的生成式 AI 知识！

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->