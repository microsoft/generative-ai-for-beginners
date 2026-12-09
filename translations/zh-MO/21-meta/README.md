# 使用 Meta 系列模型進行建構

## 介紹

本課程將涵蓋：

- 探索 Meta 家族的兩個主要模型——Llama 3.1 和 Llama 3.2，以及程式碼範例中使用的目前可用替代模型（Llama 3.3 和 Llama 4） 
- 了解各個模型的用途和適用情境 
- 展示各個模型獨特功能的程式碼範例 


## Meta 系列模型

在本課程中，我們將探索 Meta 系列（或「Llama 羊群」）中的兩個模型——Llama 3.1 和 Llama 3.2。可執行的程式碼範例使用 Llama 3.3 和 Llama 4，這兩個模型目前是 Microsoft Foundry 模型目錄中的可用替代選項。

這些模型有不同的版本，可在 [Microsoft Foundry Models catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 中取得。

> **注意：** GitHub Models 已於 2026 年 7 月底停止服務。請參閱有關使用 [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) 以 AI 模型進行原型設計的更多詳情。

> **注意：** 本課程最初編寫時所依據的特定模型版本（Llama 3.1 70B/405B Instruct、Llama 3.2 11B/90B Vision Instruct）已從 Microsoft Foundry Models 目錄中移除。以下程式碼範例使用 `Llama-3.3-70B-Instruct` 和 `Llama-4-Scout-17B-16E-Instruct` 作為 Microsoft Foundry Models 目錄中目前可用的替代選項，因此目前仍可執行。

模型變體（如本課程原先所涵蓋）： 
- Llama 3.1 - 70B Instruct (已退役) 
- Llama 3.1 - 405B Instruct (已退役) 
- Llama 3.2 - 11B Vision Instruct (已退役) 
- Llama 3.2 - 90B Vision Instruct (已退役) 

目前程式碼範例中使用的可用替代方案： 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*注意：上述討論的 Llama 3 變體保留作歷史參考，現已不再於 Microsoft Foundry Models 提供。*

## Llama 3.1

Llama 3.1 擁有 4050 億參數，屬於開源大型語言模型類別。

該模型是先前版本 Llama 3 的升級版，提供以下改進：

- 更大的上下文視窗 - 128k 代幣，較之前的 8k 代幣大幅提升
- 更大的最大輸出代幣數 - 4096，相較之前的 2048 增加一倍
- 更佳的多語言支援 - 由於訓練代幣數增加

這些改進使 Llama 3.1 能夠處理更複雜的生成式 AI 應用案例，包括：
- 本地函數呼叫 - 能夠在大型語言模型流程之外調用外部工具與函數
- 更優的 RAG 表現 - 受益於更大的上下文視窗
- 合成數據生成 - 能產生有效數據以用於微調等任務

### 本地函數呼叫

Llama 3.1 經過微調，於函數或工具呼叫方面更為高效。它內建兩個工具，模型能根據使用者提示判斷是否應使用這些工具。這些工具包括：

- **Brave Search** - 可用於通過網絡搜索獲取如天氣等即時資訊
- **Wolfram Alpha** - 可用於較複雜的數學計算，無須編寫自訂函數

你也可以建立自定義工具讓大型語言模型調用。

在以下的程式碼示例中：

- 在系統提示中定義可用的工具（brave_search, wolfram_alpha）。
- 傳送詢問某城市天氣的用戶提示。
- 大型語言模型將回應一個工具呼叫給 Brave Search，格式類似 `<|python_tag|>brave_search.call(query="Stockholm weather")`

*注意：此範例僅示範工具呼叫，若想取得結果，需於 Brave API 頁面創建免費帳號並定義函數本體。*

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

Llama 3.1 作為大型語言模型的缺點之一是缺乏多模態支援，即無法使用圖片等不同類型輸入作為提示並提供回應。而 Llama 3.2 的主要功能之一就是具備這項能力。其他特點還包括：

- 多模態能力 - 同時能處理文本與影像提示
- 小型至中型版本（11B 與 90B）- 提供彈性的部署選項
- 僅文字版本（1B 與 3B）- 允許模型部署於邊緣或行動裝置，且延遲低

多模態支援代表開源模型領域的一大步。以下程式碼範例同時使用圖像和文字提示，以獲取對圖像的分析。由於 Llama 3.2 90B Vision Instruct 已停止提供，此範例改用 `Llama-4-Scout-17B-16E-Instruct`，這是一個目前可用的原生多模態替代方案。 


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

## 學習不止於此，繼續旅程

完成本課程後，歡迎瀏覽我們的 [生成式 AI 學習收藏](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)，持續提升你的生成式 AI 知識！

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->