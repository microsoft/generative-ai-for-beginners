# 使用 Meta 家族模型構建

## 介紹

本課程將涵蓋：

- 探索 Meta 家族的兩個主要模型 — Llama 3.1 和 Llama 3.2，以及程式碼範例中目前可用的替代方案（Llama 3.3 和 Llama 4） 
- 了解各模型的用途和適用情境 
- 展示各模型獨特功能的程式碼範例 


## Meta 家族模型

在本課程中，我們將探索 Meta 系列或「Llama Herd」中的 2 個模型——Llama 3.1 和 Llama 3.2。可執行的程式碼範例使用 Llama 3.3 和 Llama 4，這些是目前 Microsoft Foundry Models 目錄中可用的替代選項。

這些模型有不同的變體，並可在 [Microsoft Foundry Models catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 中取得。

> **注意：** GitHub Models 已於 2026 年 7 月底停止服務。深入了解如何使用 [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) 以 AI 模型進行原型設計。

> **注意：** 撰寫本課程時所使用的特定模型版本（Llama 3.1 70B/405B Instruct、Llama 3.2 11B/90B Vision Instruct）已從 Microsoft Foundry Models 型錄中下架。以下程式碼範例使用 `Llama-3.3-70B-Instruct` 和 `Llama-4-Scout-17B-16E-Instruct` 作為 Microsoft Foundry Models 型錄中目前可用的替代方案，因此現在仍可執行。

模型變體（如本課程原先所涵蓋）： 
- Llama 3.1 - 70B Instruct (已退役) 
- Llama 3.1 - 405B Instruct (已退役) 
- Llama 3.2 - 11B Vision Instruct (已退役) 
- Llama 3.2 - 90B Vision Instruct (已退役) 

目前程式碼範例中使用的可用替代方案： 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*注意：上述討論的 Llama 3 變體僅供歷史參考，目前已無法在 Microsoft Foundry Models 中使用。*

## Llama 3.1

Llama 3.1 以 4050 億參數，屬於開源大型語言模型（LLM）類別。

此模型是早期版本 Llama 3 的升級版本，具備：

- 更大的上下文視窗 - 128k 令牌，相較於 8k 令牌
- 更大的最大輸出令牌數 - 4096，相較於 2048
- 更好的多語言支援 - 由於訓練令牌增加

這些功能使 Llama 3.1 能夠處理更複雜的生成式 AI 應用場景，包括：
- 原生函式呼叫 - 能從 LLM 工作流之外呼叫外部工具和函式
- 更佳的 RAG 性能 - 基於更大的上下文視窗
- 合成數據生成 - 能為細調等任務創建有效數據

### 原生函式呼叫

Llama 3.1 已被微調以更有效地進行函式或工具呼叫。它還有兩個內建工具，模型可以根據使用者的提示判斷需要使用這些工具。這些工具是：

- **Brave Search** - 可用於通過網路搜尋獲取最新資訊，如天氣
- **Wolfram Alpha** - 可用於進行較複雜的數學計算，因此不需自行撰寫函式

你也可以創建自己的自訂工具供 LLM 呼叫。

在下面的程式碼範例中：

- 我們在系統提示中定義可用工具 (brave_search, wolfram_alpha)。
- 發送要求特定城市天氣的使用者提示。
- LLM 將回應帶有對 Brave Search 工具的呼叫，格式如下 `<|python_tag|>brave_search.call(query="Stockholm weather")`

*注意：此範例僅示範工具呼叫，若想取得結果，你需在 Brave API 頁面創建免費帳號並定義該函式。*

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

儘管 Llama 3.1 屬於大型語言模型，但其無法多模態輸入，即無法使用影像等不同類型輸入作為提示並提供回應，這是其一大限制。Llama 3.2 則提供了這項能力。其他功能包括：

- 多模態 - 能同時評估文字與影像提示
- 小至中型變體 (11B 和 90B) - 提供彈性的部署選擇
- 純文字變體 (1B 和 3B) - 允許模型部署於邊緣或行動裝置，並提供低延遲

多模態支援代表開源模型領域的一大進展。以下程式碼範例會同時使用圖片和文字提示，分析圖片。由於 Llama 3.2 90B Vision Instruct 已停止提供，範例改用 `Llama-4-Scout-17B-16E-Instruct`，這是目前可用的原生多模態替代方案。 


### 多模態支援（Llama 3.2 概念；範例使用 `Llama-4-Scout-17B-16E-Instruct`）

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

## 學習不止於此，繼續前行

完成本課程後，請查看我們的 [生成式 AI 學習合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)，持續提升你的生成式 AI 知識！

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->