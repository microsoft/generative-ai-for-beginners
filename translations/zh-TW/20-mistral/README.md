# 使用 Mistral 模型建置 

## 簡介 

本課程將涵蓋： 
- 探索不同的 Mistral 模型 
- 了解各模型的用途與適用情境 
- 探索展示各模型獨特功能的程式碼範例。 

## Mistral 模型 

在本課程中，我們將探索 3 種不同的 Mistral 模型： 
**Mistral Large**, **Mistral Small** 和 **Mistral Nemo**. 

以下代管的 Mistral 練習，在六個月的檢視期間內使用前，需要更新生命週期資訊。經查核，截至 **2026 年 12 月 11 日**, `Mistral-Large-3` 仍為預覽版，且尚未公布淘汰日期；而 `mistral-small-2503` 已淘汰，並將於 **2027 年 2 月 15 日**. 部署前，請參閱 [提供者生命週期檢視](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) 。

在確認相容的 Mistral 替代模型之前，生成模型的選擇維持不變。建議用來替代 Small 的模型 `mistralai-mistral-small-4-119b-2603`，使用受控運算。 [受控運算指南](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) 說明相同的 `/openai/v1/` 要求格式，但要求必須使用 <strong>部署名稱</strong>, 而非目錄中的模型 ID。即使共用相同的 API 格式，也不能據此判定此特定模型的取樣行為或其支援期限是否涵蓋至 **2027 年 6 月 11 日**.

若要解除代管練習的阻礙，維護人員需要取得核准的 Mistral 模型/版本與執行階段範本、受控運算加速器配額、推論預算，以及該代管途徑的生命週期證據。受控運算會依配置的加速器計費，其內容篩選責任也與目前的代管服務不同；請勿只為了讓舊模型名稱可用而佈建受控運算。 `mistral-large-4-latest` 在查核的時程中也仍是預覽版，因此並非有文件佐證的六個月替代方案。本機 NeMo/Large 的 tokenizer 練習則是獨立項目：代管服務淘汰不會讓已下載的 tokenizer 檔案也一併淘汰。

Foundry Local 的型錄包含 `mistral-nemo-12b-instruct`。在 2026 年 12 月 11 日，
我們下載了它的 CPU 版本， `mistral-nemo-12b-instruct-generic-cpu:1` (約
7 GB)，並使用 Foundry Local CLI 0.14.0 和執行階段套件 2.4.1 進行測試。它
回覆了一個簡短提示，並將一個片語翻譯成西班牙文。當要求
模型使用函式工具時，則發生伺服器錯誤，因此請勿依賴
該版本在此發行版中的本機工具呼叫功能。這些簡短測試並未
驗證 Large/與 Small 的比較，也未驗證完整的檢索練習。
[本機相容性矩陣](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
將這些功能與生命週期限制分別列出。

> **注意:** GitHub Models 已於 2026 年 7 月底停止服務，因此本課程改用 Microsoft Foundry Models。以下提供更多使用 [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) 進行 AI 模型原型設計的詳細資訊。 


## Mistral Large 3
Mistral Large 3 目前是 Mistral 的旗艦模型，專為企業用途設計。在 Microsoft Foundry 上，它提供的模型 ID 為 `Mistral-Large-3`.

> **注意:** 本課程先前的版本使用 Mistral Large 2 (`Mistral-large-2407`)。該模型及其後繼模型 `Mistral-large-2411` 已從 Microsoft Foundry 下架，因此範例現在改用 Mistral Large 3。

與先前的 Mistral Large 版本相比，此模型提供
-  更大的上下文視窗，最高可達 256k 個 token
-  採用稀疏混合專家架構，並以 Apache 2.0 授權公開權重 (MoE) 架構
-  強大的多語言效能——支援的語言包括：英文、法文、德文、西班牙文、義大利文、葡萄牙文、荷蘭文、俄文、中文、日文、韓文、阿拉伯文和印地文。

憑藉這些功能，Mistral Large 擅長處理 
- *檢索增強生成 (RAG)* ——受惠於較大的上下文視窗
- <em>函式呼叫</em> ——此模型原生支援函式呼叫，可整合外部工具和 API。這些呼叫可以平行執行，也可以依序逐一執行。 
- <em>程式碼生成</em> ——此模型擅長生成 Python、Java、TypeScript 和 C++ 程式碼。 

### 使用 Mistral Large 3 的 RAG 範例 

在此範例中，我們使用 Mistral Large 3，對文字文件執行 RAG 模式。問題以韓文撰寫，詢問作者上大學前的活動。 

它使用 `text-embedding-3-small` (Azure 版本 `1`) 來為文件和問題建立嵌入。 <strong>嵌入</strong> 是代表文字含義的一串數字；FAISS 會搜尋這些數列，找出相似的段落。這將取代代管的 Cohere `embed-v-4-0` 服務，該服務將於 **2027 年 6 月 1 日**, 到期，且不影響 Mistral 生成練習。

在相同的 Foundry 資源中部署嵌入模型，並將 `AZURE_INFERENCE_EMBEDDINGS_MODEL` 設為該模型的部署名稱。重新執行整個檢索儲存格，以重新生成 <strong>所有</strong> 文件與查詢向量，並重建索引。即使兩個模型產生相同數量的值，其向量也不能互換。變更嵌入模型並不能解決 Mistral 生成模型的生命週期阻礙。

範例透過 Foundry 資源的 OpenAI 相容 `openai` Python 套件 (`pip install openai`) 呼叫 Microsoft Foundry Models `/openai/v1/` 端點。 

傳送給 Mistral 模型的提示包含問題，以及與問題相似的檢索片段。接著，模型會以自然語言提供回應。 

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
Mistral Small 是 Mistral 系列中的另一個模型，隸屬於頂級/企業級類別。顧名思義，這是一種小型語言模型 (SLM)。使用 Mistral Small 的優點如下： 
- 相較於 Mistral Large 和 NeMo 等 Mistral 大型語言模型，成本更低——價格降低 80%
- 延遲低——回應速度比 Mistral 的大型語言模型更快
- 彈性高——可部署於不同環境，且對所需資源的限制較少。 


Mistral Small 很適合用於： 
- 以文字為主的工作，例如摘要、情感分析和翻譯。 
- 因成本效益高而需要頻繁提出要求的應用程式 
- 需要低延遲的程式碼工作，例如檢閱和程式碼建議 

> **生命週期阻礙:** `mistral-small-2503` 已於 **2026 年 10 月 9 日** 宣布淘汰，並將於 **2027 年 2 月 15 日**. 請勿為此練習開始新的部署。請查看 [Foundry 模型淘汰時程](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)；替代模型必須保留本比較的 Mistral 目標，且具有經驗證的 API 合約。

## 比較 Mistral Small 和 Mistral Large 

若要呈現 Mistral Small 和 Large 的延遲差異，請執行下方的儲存格。 

你應該會看到回應時間相差 3 到 5 秒。也請留意使用相同提示時，回應長度和風格的差異。  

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

Mistral NeMo 是以 Apache 2.0 授權發布的開放模型。 

它被視為 Mistral 先前開放原始碼大型語言模型 Mistral 7B 的升級版。 

NeMo 模型的其他特色包括： 

- *更有效率的 tokenization:* 此模型使用 Tekken tokenizer，取代較常用的 tiktoken。這能提升多種語言和程式碼的效能。 

- *微調:* 此基礎模型可供微調，讓需要微調的用途有更大的彈性。 

- *函式呼叫:* Mistral 使用函式呼叫資料訓練 NeMo，這表示模型可以要求你的程式碼執行工具。你的執行階段也必須支援工具呼叫。在本次檢視中，Foundry Local 拒絕了 NeMo CPU 版本的函式工具要求，因此請先測試自己的設定。


### 比較 Tokenizer 

在此範例中，我們將探討 Mistral NeMo 處理 tokenization 的方式，並與 Mistral Large 比較。 

兩個範例使用相同的提示。Mistral NeMo 採用 Tekken tokenizer，所需的 token 數量比先前 Mistral Large 版本使用的 SentencePiece tokenizer 更少。Mistral Large 3 現在也使用 Tekken，因此你應該會看到兩個範例傳回相同數量的 token。 

> **注意:** Microsoft Foundry 模型型錄已不再提供 Mistral NeMo。下方的 tokenizer 範例會在本機執行，使用 `mistral-common` 套件從 Hugging Face 下載各模型的 tokenizer 檔案，因此不需要模型部署或 API 金鑰。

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

## 學習之旅不會就此結束，繼續探索吧

完成本課程後，請參閱我們的 [生成式 AI 學習資源集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ，持續精進你的生成式 AI 知識！!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->