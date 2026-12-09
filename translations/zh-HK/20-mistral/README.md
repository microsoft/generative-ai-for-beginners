# 使用 Mistral 模型構建

## 介紹

本課程將涵蓋：
- 探索不同的 Mistral 模型
- 了解每個模型的使用案例和場景
- 探索展示各模型獨特功能的代碼範例。

## Mistral 模型

在本課程中，我們將探索三種不同的 Mistral 模型：
**Mistral Large**、**Mistral Small** 和 **Mistral Nemo**。

Mistral Large 和 Mistral Small 可在 [Microsoft Foundry 模型](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 上使用，並按用量付費至你的 Azure 訂閱。Foundry 已不再提供 Mistral NeMo，因此本課程只會使用其分詞器；該分詞器可在本機執行，無需 API 呼叫。

> **注意：** GitHub Models 已於 2026 年 7 月底停止服務，因此本課程會使用 Microsoft Foundry Models。以下提供更多有關使用 [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) 以 AI 模型製作原型的詳細資料。 


## Mistral Large 3
Mistral Large 3 是 Mistral 目前的旗艦模型，專為企業用途而設。在 Microsoft Foundry 上，其模型 ID 為 `Mistral-Large-3`。

> **注意：** 此課程的早期版本使用 Mistral Large 2 (`Mistral-large-2407`)。該模型及其後繼版本 `Mistral-large-2411` 已從 Microsoft Foundry 退役，因此範例現時改用 Mistral Large 3。

與較早期的 Mistral Large 版本相比，這個模型提供
-  更大的上下文視窗 - 最多 256k 個 token
-  採用 Apache 2.0 授權條款的開放權重，使用稀疏混合專家（MoE）架構
-  多語言表現出色 - 支援的語言包括：英文、法文、德文、西班牙文、意大利文、葡萄牙文、荷蘭文、俄文、中文、日文、韓文、阿拉伯文及印地文。

凭藉這些特性，Mistral Large 擅長於
- *基於檢索增強生成 (RAG)* - 由於上下文窗口更大
- <em>函數調用</em> - 該模型具備原生函數調用功能，可以集成外部工具和 API。這些調用可以並行執行，也可以依序進行。
- <em>程式碼生成</em> - 該模型在 Python、Java、TypeScript 和 C++ 生成方面表現優異。

### 使用 Mistral Large 3 的 RAG 範例 

在這個例子中，我們會使用 Mistral Large 3，對一份文字文件執行 RAG 模式。問題以韓文撰寫，詢問作者在上大學之前的活動。 

它使用 Cohere Embed v4 模型 (`embed-v-4-0`) 為文字文件以及問題建立嵌入向量。此範例使用 faiss Python 套件作為向量儲存庫。 

範例會使用 Microsoft Foundry Models 搭配 `openai` Python 套件 (`pip install openai`) 透過 Foundry 資源的 OpenAI 相容 `/openai/v1/` 端點。 

發送給 Mistral 模型的提示詞包含問題以及與問題相似的檢索片段。模型然後提供自然語言回應。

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
Mistral Small 是 Mistral 系列中的另一款模型，屬於高級/企業類別。如其名稱所示，該模型是一款小型語言模型（SLM）。使用 Mistral Small 的優勢包括：
- 與 Mistral 的大型語言模型如 Mistral Large 和 NeMo 相比，更節省成本 - 降價 80%
- 低延遲 - 較 Mistral 的大型語言模型響應更快
- 靈活性 - 可在不同環境中部署，對所需資源限制較少


Mistral Small 非常適合於：
- 基於文本的任務，如摘要、情感分析和翻譯
- 頻繁請求的應用案例，因其具成本效益
- 低延遲的程式碼任務，如程式碼審查和建議

> **注意：** 原本的 `Mistral-small` 模型已從 Microsoft Foundry 中退役。範例使用 `mistral-small-2503`（Mistral Small 3.1）。模型會隨時間退役，因此請查看 [Foundry 模型退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)，如果此模型已退役，請使用 Foundry 目錄中最新的 Mistral Small。

## 比較 Mistral Small 與 Mistral Large

為了展示 Mistral Small 與 Large 之間的延遲差異，請運行以下單元格。

你應該會看到響應時間有 3 到 5 秒的差異。也請注意相同提示詞下的回應長度和風格。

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

Mistral NeMo 是一個以 Apache 2.0 授權條款發布的開放模型。 

它被視為 Mistral 早期開源大型語言模型 Mistral 7B 的升級版。

NeMo 模型的其他特點包括：

- *更高效的分詞：* 該模型使用 Tekken 分詞器，而非更常用的 tiktoken。這使其在更多語言和程式碼上的表現更佳。

- *微調：* 基礎模型支持微調，為需要微調的應用場景提供更大靈活性。

- <em>原生函數調用</em> - 與 Mistral Large 類似，該模型被訓練具備函數調用能力，使其成為首批具此功能的開源模型之一。


### 分詞器比較

在此範例中，我們將觀察 Mistral NeMo 與 Mistral Large 在分詞處理上的差異。

兩個樣本使用相同的提示。Mistral NeMo 引入了 Tekken tokenizer，與較早版本 Mistral Large 使用的舊版 SentencePiece tokenizer 相比，所需的 token 較少。Mistral Large 3 現在亦使用 Tekken，因此你應會看到兩個樣本傳回相同數目的 token。 

> **注意：** Mistral NeMo 已不再於 Microsoft Foundry 模型目錄中提供。以下 tokenizer 範例會透過 `mistral-common` 套件在本機執行；該套件會從 Hugging Face 下載每個模型的 tokenizer 檔案，因此毋須部署模型或使用 API 金鑰。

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

## 學習不止於此，繼續前行

完成本課程後，請查看我們的 [生成式 AI 學習資源](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)，持續提升你的生成式 AI 知識！

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->