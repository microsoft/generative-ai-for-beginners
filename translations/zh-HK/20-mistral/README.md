# 使用 Mistral 模型進行建置 

## 簡介 

本課程將涵蓋： 
- 探索不同的 Mistral 模型 
- 了解各模型的用途和適用情境 
- 探索展示各模型獨特功能的程式碼範例。 

## Mistral 模型 

本課程將探索 3 款不同的 Mistral 模型： 
**Mistral Large**, **Mistral Small** 和 **Mistral Nemo**. 

以下託管式 Mistral 練習需要更新生命週期資訊，才能在為期六個月的審核期間內使用。根據截至 **2026 年 12 月 11 日**, `Mistral-Large-3` 仍屬預覽版，尚未公布退役日期；而 `mistral-small-2503` 已淘汰，並將於 **2027 年 2 月 15 日**. 部署前請參閱 [供應商生命週期審核](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) 。

在確認有相容的 Mistral 替代模型之前，生成模型的選擇維持不變。建議的 Small 替代方案 `mistralai-mistral-small-4-119b-2603`，使用受管理的運算資源。 [受管理的運算資源指南](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) 記載了相同的 `/openai/v1/` 要求格式，但要求必須使用 <strong>部署名稱</strong>, ，而非目錄中的模型 ID。雖然 API 格式相同，但這並不能證明此特定模型的取樣行為或支援期限可延續至 **2027 年 6 月 11 日**.

若要讓託管式練習得以進行，維護人員需要取得已核准的 Mistral 模型/版本和執行階段範本、受管理運算加速器配額、推論預算，以及該託管方式的生命週期證據。受管理運算資源會按已配置的加速器收費，內容篩選責任亦有別於目前的託管方案；切勿只為了讓舊模型名稱繼續運作而配置資源。 `mistral-large-4-latest` 在已查閱的時程表中也仍屬預覽版，因此並非有文件記載的六個月替代方案。本機 NeMo/Large 分詞器練習則是另一回事：託管方案退役不代表已下載的分詞器檔案也會退役。

Foundry Local 的目錄包含 `mistral-nemo-12b-instruct`。在 2026 年 12 月 11 日，
我們下載了其 CPU 版本， `mistral-nemo-12b-instruct-generic-cpu:1` (大小約為
7 GB)，並使用 Foundry Local CLI 0.14.0 和執行階段套件 2.4.1 進行測試。它
回應了一個簡短提示，並將一個短語翻譯成西班牙文。當要求
模型使用函式工具時，卻出現伺服器錯誤，因此在該版本中，請勿依賴此變體
的本機工具呼叫功能。這些簡短測試並未
驗證 Large/與 Small 的比較，也未驗證完整的檢索練習。
[本機相容性對照表](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
會分別列出這些功能和生命週期限制。

> **注意:** GitHub Models 已於 2026 年 7 月底退役，因此本課程改用 Microsoft Foundry Models。以下是使用 [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) 透過 AI 模型製作原型的更多詳細資料。 


## Mistral Large 3
Mistral Large 3 目前是 Mistral 的旗艦模型，專為企業用途而設計。在 Microsoft Foundry 上，可使用模型 ID `Mistral-Large-3`.

> **注意:** 本課程的早期版本使用 Mistral Large 2 (`Mistral-large-2407`)。該模型及其後繼者 `Mistral-large-2411` 已從 Microsoft Foundry 退役，因此範例現已改用 Mistral Large 3。

與早期版本的 Mistral Large 相比，這款模型提供
-  更大的內容視窗 — 最多 256k 個 token
-  採用稀疏混合專家架構，並以 Apache 2.0 授權條款開放權重 (MoE) 架構
-  出色的多語言效能 — 支援的語言包括：英文、法文、德文、西班牙文、意大利文、葡萄牙文、荷蘭文、俄文、中文、日文、韓文、阿拉伯文和印地文。

憑藉這些功能，Mistral Large 特別適合 
- *檢索增強生成 (RAG)* — 得益於更大的內容視窗
- <em>函式呼叫</em> — 此模型原生支援函式呼叫，可整合外部工具和 API。這些呼叫可同時進行，也可按順序逐一進行。 
- <em>程式碼生成</em> — 此模型擅長生成 Python、Java、TypeScript 和 C++ 程式碼。 

### 使用 Mistral Large 3 的 RAG 範例 

在此範例中，我們使用 Mistral Large 3，對文字文件執行 RAG 模式。問題以韓文撰寫，詢問作者在上大學前的活動。 

此範例會使用 `text-embedding-3-small` (Azure 版本 `1`) 為文件和問題產生嵌入向量。 <strong>嵌入向量</strong> 是一組代表文字含義的數字；FAISS 會搜尋這些數字，找出相似段落。這取代了託管式 Cohere `embed-v-4-0` 方案；該方案將於 **2027 年 6 月 1 日**, 退役，而 Mistral 生成練習則維持不變。

在同一個 Foundry 資源中部署嵌入模型，並將 `AZURE_INFERENCE_EMBEDDINGS_MODEL` 設為其部署名稱。重新執行整個檢索儲存格，以重新產生 <strong>所有</strong> 文件和查詢向量，並重建索引。即使兩個模型產生相同數量的數值，其向量也不能互換。這項嵌入模型變更並不能解決 Mistral 生成模型的生命週期障礙。

範例會透過 Foundry 資源的 OpenAI 相容 `openai` Python 套件 (`pip install openai`) 呼叫 Microsoft Foundry Models，並使用其 `/openai/v1/` 端點。 

傳送至 Mistral 模型的提示包含問題，以及與問題相似的檢索片段。模型隨後會以自然語言作答。 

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

# Deploy text-embedding-3-small version 1; use it for both documents and queries.
embed_model_name = os.environ.get("AZURE_INFERENCE_EMBEDDINGS_MODEL", "text-embedding-3-small")

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings, dtype=np.float32)


d = text_embeddings.shape[1]
# Rebuild from these new document vectors; do not reuse an index from another model.
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding, dtype=np.float32)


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
Mistral Small 是 Mistral 模型系列中另一款屬於高級/企業類別的模型。顧名思義，這是一款小型語言模型 (SLM)。使用 Mistral Small 的優點包括： 
- 與 Mistral Large 和 NeMo 等 Mistral 大型語言模型相比，成本更低 — 價格降低 80%
- 延遲較低 — 回應速度比 Mistral 的大型語言模型更快
- 靈活 — 可部署於不同環境，對所需資源的限制較少。 


Mistral Small 特別適用於： 
- 以文字為主的工作，例如摘要、情感分析和翻譯。 
- 因成本效益高而需要頻繁提出請求的應用程式 
- 低延遲的程式碼工作，例如程式碼審查和程式碼建議 

> **生命週期障礙:** `mistral-small-2503` 已於 **2026 年 10 月 9 日** 淘汰，並將於 **2027 年 2 月 15 日**. 退役。請勿為此練習開始新的部署。請查閱 [Foundry 模型退役時程表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)；替代模型必須保留此比較的 Mistral 目標，並具備已驗證的 API 合約。

## 比較 Mistral Small 和 Mistral Large 

若要展示 Mistral Small 和 Large 的延遲差異，請執行以下儲存格。 

你應該會看到回應時間相差 3 至 5 秒。亦請留意使用相同提示時，回應長度和風格的差異。  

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

Mistral NeMo 是以 Apache 2.0 授權條款發布的開放模型。 

它被視為 Mistral 早期開源大型語言模型 Mistral 7B 的升級版。 

NeMo 模型的其他功能包括： 

- *更有效率的分詞:* 此模型採用 Tekken 分詞器，取代較常用的 tiktoken。這能提升模型處理更多語言和程式碼時的效能。 

- *微調:* 此基礎模型可供微調，為可能需要微調的用途帶來更大彈性。 

- *函式呼叫:* Mistral 針對函式呼叫訓練 NeMo，讓模型可以要求你的程式碼執行工具。你的執行階段也必須支援工具呼叫。在本次審核中，Foundry Local 拒絕了針對 NeMo CPU 版本的函式工具請求，因此請先測試自己的設定。


### 比較分詞器 

在此範例中，我們會比較 Mistral NeMo 和 Mistral Large 處理分詞的方式。 

兩個範例使用相同的提示。Mistral NeMo 引入了 Tekken 分詞器，相較於早期版本 Mistral Large 使用的舊版 SentencePiece 分詞器，所需的 token 較少。Mistral Large 3 現在也使用 Tekken，因此你應會看到兩個範例傳回相同數量的 token。 

> **注意:** Microsoft Foundry 模型目錄已不再提供 Mistral NeMo。以下分詞器範例會在本機使用 `mistral-common` 套件執行，該套件會從 Hugging Face 下載各模型的分詞器檔案，因此無需部署模型或 API 金鑰。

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

## 學習之旅尚未完結，繼續探索

完成本課程後，請瀏覽我們的 [生成式 AI 學習資源合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 繼續提升你的生成式 AI 知識！!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->