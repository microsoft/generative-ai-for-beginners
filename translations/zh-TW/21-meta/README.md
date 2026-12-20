# 使用 Meta 家族模型進行建置 

## 簡介 

本課程將涵蓋： 

- 探索 Meta 家族的兩款主要模型——Llama 3.1 和 Llama 3.2，以及程式碼範例中目前可用的替代方案 (Llama 3.3 和 Llama 4) 
- 了解各模型的使用案例和適用情境 
- 展示各模型獨特功能的程式碼範例 


## Meta 家族模型 

本課程將探索 Meta 家族或「Llama Herd」中的兩款模型——Llama 3.1 和 Llama 3.2。現有程式碼範例使用代管的 Llama 3.3 和 Llama 4 方案，但在下文所述的六個月學習期間內，這些方案仍無法使用。

這些模型有不同的變體，並可在 [Microsoft Foundry Models 目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **注意:** GitHub Models 已於 2026 年 7 月底退役。以下提供使用 [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) 進行 AI 模型原型設計的更多詳細資訊。

> **生命週期阻礙 (已於 2026 年 12 月 11 日確認):** 下文使用的代管 `Llama-3.3-70B-Instruct` 和 `Llama-4-Scout-17B-16E-Instruct` 方案將於 2027 年 2 月 3 日退役 **2027 年 2 月 3 日**, 早於 **2027 年 6 月 11 日** 截止日期。由於尚未驗證有符合所需期限的 Meta 相容替代方案，因此保留原本的生成選項。請參閱 [供應商生命週期審查](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)。這不代表可下載的 Llama 權重也將退役，也不表示其他發行者的產品可作為本 Meta 課程的等效替代方案。

若要解除代管實驗室的使用限制，維護者需要選擇具備明確生命週期文件且由同一發行者提供的代管方式：經核准的受控運算部署，或另有支援的本機執行環境。變更程式碼之前，請確認 Llama 授權、加速器或本機硬體需求、成本，以及下文使用的工具呼叫和影像輸入行為。經查核的時程表中，這些代管方案沒有列出替代選項；請勿改用其他發行者的產品，也不要假設下載權重就能證明代管實驗室仍可運作。

沒有任何 Meta/Llama 項目出現在本次審查所查詢的 Foundry Local 目錄中。
本次審查未宣稱有 Foundry Local 替代方案或可運作的本機工具/與視覺實驗室。
請參閱 [本機相容性矩陣](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

模型變體 (本課程原先涵蓋的內容): 
- Llama 3.1 - 70B Instruct (已退役) 
- Llama 3.1 - 405B Instruct (已退役) 
- Llama 3.2 - 11B Vision Instruct (已退役) 
- Llama 3.2 - 90B Vision Instruct (已退役) 

程式碼範例中使用的目前可用替代方案： 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*注意：上文討論的 Llama 3 變體僅為歷史背景而保留，且已不再於 Microsoft Foundry Models 中提供。.*

## Llama 3.1 

Llama 3.1 擁有 4050 億個參數，屬於開放原始碼 LLM 類別。 

此模型在先前發布的 Llama 3 基礎上升級，提供： 

- 更大的內容視窗——128k 個 token，而非 8k 個 token 
- 更大的最大輸出 token 數——4096，而非 2048 
- 更好的多語言支援——受惠於訓練 token 數量增加 

這些改進讓 Llama 3.1 能在建置 GenAI 應用程式時處理更複雜的使用案例，包括： 
- 原生函式呼叫——能夠在 LLM 工作流程之外呼叫外部工具和函式
- 更好的 RAG 效能——得益於更大的內容視窗 
- 合成資料生成——能夠為微調等任務建立有效資料 

### 原生函式呼叫 

Llama 3.1 經過微調，更擅長進行函式或工具呼叫。它也內建了兩種工具，模型可根據使用者提示判斷是否需要使用。這些工具是： 

- **Brave Search** - 可透過網路搜尋取得天氣等最新資訊 
- **Wolfram Alpha** - 可用於較複雜的數學計算，因此不必自行撰寫函式。 

您也可以建立自己的自訂工具，供 LLM 呼叫。 

在下方的程式碼範例中： 

- 我們定義可用的工具 (brave_search, wolfram_alpha) 於 system prompt 中。 
- 傳送一則詢問特定城市天氣的使用者提示。 
- LLM 會以對 Brave Search 工具的呼叫作為回應，格式如下 `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*注意：此範例只會進行工具呼叫。若要取得結果，您需要在 Brave API 網頁建立免費帳戶，並自行定義該函式。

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

儘管 Llama 3.1 是 LLM，但它的一項限制是缺乏多模態能力。也就是說，它無法使用不同類型的輸入（例如影像）作為提示並提供回應。這是 Llama 3.2 的主要功能之一。其他功能還包括： 

- 多模態——能夠分析文字和影像提示 
- 中小型尺寸變體 (11B 和 90B) ——提供彈性的部署選項， 
- 純文字變體 (1B 和 3B) ——可將模型部署於邊緣裝置 / 和行動裝置，並提供低延遲 

多模態支援是開放原始碼模型領域的一大進展。下方的程式碼範例會同時使用影像和文字提示來分析影像。由於 Llama 3.2 90B Vision Instruct 已退役，此範例改用 `Llama-4-Scout-17B-16E-Instruct`，這是目前可用且原生支援多模態的替代方案。 


### 多模態支援 (Llama 3.2 的概念；範例使用 `Llama-4-Scout-17B-16E-Instruct`)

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

## 學習之旅尚未結束，繼續探索吧

完成本課程後，請參閱我們的 [生成式 AI 學習系列](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 繼續精進您的生成式 AI 知識！!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->