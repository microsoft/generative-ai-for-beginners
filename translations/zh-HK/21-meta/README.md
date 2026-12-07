# 使用 Meta 家族模型構建

## 介紹

本課程將涵蓋：

- 探索 Meta 家族的兩款主要模型——Llama 3.1 和 Llama 3.2，以及程式碼範例中使用的現有替代模型（Llama 3.3 和 Llama 4）
- 了解各個模型的用途和適用情境
- 展示各個模型獨特功能的程式碼範例 


## Meta 家族模型

在本課程中，我們會探索 Meta 系列（或稱「Llama Herd」）中的 2 個模型——Llama 3.1 和 Llama 3.2。可執行的程式碼範例使用 Llama 3.3 和 Llama 4，這兩個模型目前是 Microsoft Foundry Models 目錄中可用的替代選項。

這些模型有不同變體，並且可在[Microsoft Foundry Models 目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)中獲得。

> **注意：**GitHub Models 已於 2026 年 7 月底停止服務。以下提供更多有關如何使用 [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) 以 AI 模型進行原型設計的詳情。

> **注意：** 此課程最初撰寫時所使用的特定模型版本（Llama 3.1 70B/405B Instruct、Llama 3.2 11B/90B Vision Instruct）現已從 Microsoft Foundry Models 目錄中退役。以下程式碼範例使用 `Llama-3.3-70B-Instruct` 和 `Llama-4-Scout-17B-16E-Instruct` 作為 Microsoft Foundry Models 目錄中目前可用的替代方案，因此現時仍可執行。

模型變體（如本課程原先所涵蓋）： 
- Llama 3.1 - 70B Instruct (已退役) 
- Llama 3.1 - 405B Instruct (已退役) 
- Llama 3.2 - 11B Vision Instruct (已退役) 
- Llama 3.2 - 90B Vision Instruct (已退役) 

程式碼範例中目前可用的替代方案： 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*注意：上述討論的 Llama 3 版本僅供歷史參考，現已無法在 Microsoft Foundry Models 中使用。*

## Llama 3.1

以 4050 億參數計，Llama 3.1 屬於開源大型語言模型（LLM）類別。

這個模型是早期版本 Llama 3 的升級，提供：

- 更大的上下文窗口 - 128k 字元對比 8k 字元
- 更大的最大輸出字元數 - 4096 對比 2048
- 更佳的多語言支援 - 由於訓練字元數增加

這些功能讓 Llama 3.1 在建立生成式 AI 應用時能處理更複雜的用例，包括：
- 原生函數調用 - 能夠呼叫 LLM 工作流程外的外部工具和函數
- 更好的檢索增強生成（RAG）性能 - 由於更大的上下文窗口
- 合成數據生成 - 能夠為微調等任務創造有效數據

### 原生函數調用

Llama 3.1 已微調以更有效進行函數或工具調用。它還有兩個內建工具，模型可以根據用戶提示判斷需要使用的工具。這些工具有：

- **Brave Search** - 可用於進行網絡搜尋以獲取最新資訊，如天氣
- **Wolfram Alpha** - 可用於更複雜的數學計算，無需自行編寫函數

你也可以建立自己的自定義工具，供 LLM 呼叫。

在下面的程式碼範例中：

- 我們在系統提示中定義可用工具（brave_search, wolfram_alpha）。
- 發送一個詢問特定城市天氣的使用者提示。
- LLM 將以對 Brave Search 工具的調用回應，形式如 `<|python_tag|>brave_search.call(query="Stockholm weather")`

*注意：此範例僅進行工具調用，如欲獲得結果，你需在 Brave API 頁面創建免費帳號並定義函數本身。*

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

儘管是 LLM，Llama 3.1 的一個限制是缺乏多模態能力。也就是無法使用不同類型輸入（例如影像）作為提示並提供回應。Llama 3.2 的一大特點便是具備這種能力。其他功能還包括：

- 多模態支持 - 能評估文字和影像提示
- 小到中型規模變體（11B 和 90B） - 提供靈活的部署選擇，
- 僅文字變體（1B 和 3B） - 允許模型部署於邊緣/移動裝置並提供低延遲

多模態支援是開源模型領域的一大進步。以下程式碼範例會同時使用圖像和文字提示詞，以取得對圖像的分析。由於 Llama 3.2 90B Vision Instruct 已停止提供，範例改用 `Llama-4-Scout-17B-16E-Instruct`，這是一個目前可用的原生多模態替代方案。 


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

完成本課程後，請查看我們的[生成式 AI 學習合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)，持續提升你的生成式 AI 知識！

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->