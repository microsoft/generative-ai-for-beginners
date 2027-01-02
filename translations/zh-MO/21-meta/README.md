# 使用 Meta 家族模型進行建置 

## 簡介 

本課程將涵蓋： 

- 探索 Meta 家族的兩個主要模型——Llama 3.1 和 Llama 3.2，以及程式碼範例中使用的目前可用替代方案 (Llama 3.3 和 Llama 4) 
- 了解各模型的適用用途和情境 
- 展示各模型獨特功能的程式碼範例 


## Meta 模型家族 

本課程將探索 Meta 家族（或「Llama 羊駝群」）中的兩個模型——Llama 3.1 和 Llama 3.2。現有程式碼範例使用託管的 Llama 3.3 和 Llama 4 服務，但在下文所述的六個月學習期限內仍受阻。

這些模型有不同的變體，可於 [Microsoft Foundry Models 目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **注意:** GitHub Models 已於 2026 年 7 月底退役。以下是有關如何使用 [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) 透過 AI 模型製作原型的更多詳情。

> **生命週期障礙 (於 2026 年 12 月 11 日核查):** 以下使用的託管 `Llama-3.3-70B-Instruct` 和 `Llama-4-Scout-17B-16E-Instruct` 服務將於 **2027 年 2 月 3 日**, 之前退役，早於 **2027 年 6 月 11 日** 截止日期。由於尚未驗證有符合所需期限的 Meta 相容替代方案，因此其生成選項維持不變。請參閱 [供應商生命週期檢視](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)。這並不代表可下載的 Llama 權重也會退役，亦不表示其他發佈者的產品是本 Meta 課程的同等替代方案。

要解除託管實驗室的阻礙，維護人員需要選擇具有已記錄生命週期的同一發佈者託管途徑：經核准的受管理運算部署，或另行支援的本機執行階段。在變更程式碼前，請確認 Llama 授權、加速器或本機硬件要求、成本，以及下文使用的工具呼叫和圖像輸入行為。經核查的時間表中沒有列出這些託管服務的替代方案；請勿改用其他發佈者的產品，亦不要假設下載權重就能證明託管實驗室仍可運作。

在為本次/檢視而核查的 Foundry Local 目錄中，沒有列出 Meta
Llama 項目。本文不宣稱有 Foundry Local 替代方案，亦不宣稱有可運作的本機工具/與視覺實驗室。
請參閱 [本機相容性矩陣](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

模型變體 (本課程原先涵蓋的內容): 
- Llama 3.1 - 70B Instruct (已退役) 
- Llama 3.1 - 405B Instruct (已退役) 
- Llama 3.2 - 11B Vision Instruct (已退役) 
- Llama 3.2 - 90B Vision Instruct (已退役) 

程式碼範例中使用的目前可用替代方案： 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*注意：上述討論的 Llama 3 變體僅供歷史參考，現已無法在 Microsoft Foundry Models 中使用.*

## Llama 3.1 

Llama 3.1 擁有 4050 億個參數，屬於開放原始碼 LLM 類別。 

此模型是較早推出的 Llama 3 的升級版，提供以下改進： 

- 更大的上下文視窗——128k 個 token，而非 8k 個 token 
- 更大的最大輸出 token 數——4096，而非 2048 
- 更好的多語言支援——因訓練 token 數量增加 

這些改進讓 Llama 3.1 能夠處理更複雜的用途情境，適用於建置生成式 AI 應用程式，包括： 
- 原生函數呼叫——在 LLM 工作流程之外呼叫外部工具和函數的能力
- 更佳的 RAG 效能——得益於更大的上下文視窗 
- 合成資料生成——為微調等任務建立有效資料的能力 

### 原生函數呼叫 

Llama 3.1 經過微調，能更有效地進行函數或工具呼叫。它亦內建兩種工具，模型可根據使用者提示判斷是否需要使用這些工具。這些工具是： 

- **Brave Search** - 可透過網絡搜尋取得最新資訊，例如天氣 
- **Wolfram Alpha** - 可用於更複雜的數學計算，因此無須自行編寫函數。 

你亦可以建立 LLM 可呼叫的自訂工具。 

在以下程式碼範例中： 

- 我們會定義可用工具 (brave_search, wolfram_alpha) 並將其放在 system prompt 中。 
- 傳送一個詢問某個城市天氣的使用者提示。 
- LLM 將透過工具呼叫回應，呼叫 Brave Search 工具，結果會如下所示 `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*注意：此範例只會進行工具呼叫；如要取得結果，你需要在 Brave API 頁面建立免費帳戶，並自行定義函數。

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

儘管 Llama 3.1 是 LLM，但其一項限制是缺乏多模態能力。也就是說，它無法使用圖像等不同類型的輸入作為提示並提供回應。這項能力是 Llama 3.2 的主要功能之一。其他功能還包括： 

- 多模態——能夠評估文字和圖像提示 
- 小型至中型的尺寸變體 (11B 和 90B) - 這提供靈活的部署選項， 
- 純文字變體 (1B 和 3B) - 這讓模型可以部署於邊緣裝置 / 和流動裝置，並提供低延遲 

多模態支援是開放原始碼模型領域的一大進步。以下程式碼範例同時使用圖像和文字提示來分析圖像。由於 Llama 3.2 90B Vision Instruct 已退役，此範例改用 `Llama-4-Scout-17B-16E-Instruct`，這是一個目前可用且原生支援多模態的替代方案。 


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

## 學習之旅尚未完結，繼續探索

完成本課程後，請瀏覽我們的 [生成式 AI 學習專輯](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 以繼續提升你的生成式 AI 知識！!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->