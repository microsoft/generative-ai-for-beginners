# 使用 Meta 系列模型進行開發 

## 簡介 

本課程將涵蓋： 

- 探索 Meta 系列的兩款主要模型——Llama 3.1 和 Llama 3.2，以及程式碼範例中使用的目前可用替代方案 (Llama 3.3 和 Llama 4) 
- 了解各款模型的用途和適用情境 
- 展示各款模型獨特功能的程式碼範例 


## Meta 系列模型 

本課程將探索 Meta 系列（或「Llama Herd」）的兩款模型——Llama 3.1 和 Llama 3.2。現有程式碼範例使用託管版 Llama 3.3 和 Llama 4 服務，但在下文所述的六個月學習期限內仍無法使用。

這些模型有不同版本，並可在 [Microsoft Foundry Models 目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **注意:** GitHub Models 已於 2026 年 7 月底停止服務。以下是有關使用 [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) 進行 AI 模型原型開發的更多詳情。

> **生命週期限制 (於 2026 年 12 月 11 日核實):** 託管版 `Llama-3.3-70B-Instruct` 及 `Llama-4-Scout-17B-16E-Instruct` 下文使用的服務將於 **2027 年 2 月 3 日**, 即 **2027 年 6 月 11 日** 期限之前停止服務。由於尚未核實有符合所需期限的相容 Meta 替代方案，因此這些世代選項維持不變。請參閱 [供應商生命週期審查](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)。這不代表可下載的 Llama 權重停止提供，也不代表其他發佈者的產品可視為本 Meta 課程的同等替代品。

要解除託管實驗室的限制，維護人員需要選擇具備明確生命週期說明、由同一發佈者提供的託管方式：已核准的受管理運算部署，或另行支援的本機執行環境。在變更程式碼前，請先確認 Llama 授權、加速器或本機硬件要求、成本，以及下文使用的工具呼叫和圖像輸入行為。經核實的時間表中沒有列出這些託管服務的替代方案；請勿改用其他發佈者的產品，也不要假設下載權重就能證明託管實驗室仍然可用。

沒有 Meta/Llama 項目出現在本次審查所查閱的 Foundry Local 目錄中。本課程不聲稱有 Foundry Local 替代方案，亦不聲稱有可運作的本機工具
視覺實驗室替代方案，亦不聲稱有可運作的本機工具/視覺實驗室。
請參閱 [本機相容性矩陣](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

模型版本 (本課程原先涵蓋的版本): 
- Llama 3.1 - 70B Instruct (已停止服務) 
- Llama 3.1 - 405B Instruct (已停止服務) 
- Llama 3.2 - 11B Vision Instruct (已停止服務) 
- Llama 3.2 - 90B Vision Instruct (已停止服務) 

程式碼範例中使用的目前可用替代方案： 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*注意：上文討論的 Llama 3 版本僅供了解歷史背景，現已無法在 Microsoft Foundry Models 中使用.*

## Llama 3.1 

Llama 3.1 擁有 4050 億個參數，屬於開源大型語言模型。 

這款模型在先前推出的 Llama 3 基礎上升級，帶來以下改進： 

- 更大的上下文視窗——128k 個 token，而非 8k 個 token 
- 更大的最大輸出 token 數——4096，而非 2048 
- 更佳的多語言支援——源於訓練 token 數量增加 

這些改進令 Llama 3.1 能夠處理更複雜的用途，適用於建立生成式 AI 應用程式，包括： 
- 原生函式呼叫——能夠呼叫大型語言模型工作流程以外的外部工具和函式
- 更佳的 RAG 效能——得益於更大的上下文視窗 
- 合成資料生成——能夠為微調等任務建立有效資料 

### 原生函式呼叫 

Llama 3.1 經過微調，能更有效地進行函式或工具呼叫。它亦內置兩種工具，模型可根據使用者提示判斷是否需要使用。這些工具是： 

- **Brave Search** - 可透過網絡搜尋取得天氣等最新資訊 
- **Wolfram Alpha** - 可用於較複雜的數學計算，因此毋須自行編寫函式。 

你亦可以建立自己的自訂工具，供大型語言模型呼叫。 

在以下程式碼範例中： 

- 我們會定義可用工具 (brave_search, wolfram_alpha) 並放在系統提示中。 
- 傳送一則詢問某個城市天氣的使用者提示。 
- 大型語言模型會回應並呼叫 Brave Search 工具，內容會類似以下 `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*注意：此範例只會進行工具呼叫。如要取得結果，你需要在 Brave API 網頁建立免費帳戶，並自行定義函式。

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

雖然 Llama 3.1 是大型語言模型，但其中一項限制是缺乏多模態能力，即無法使用圖像等不同類型的輸入作為提示並提供回應。這正是 Llama 3.2 的主要功能之一。其他功能包括： 

- 多模態能力——能夠評估文字和圖像提示 
- 小型至中型版本 (11B 和 90B) - 提供靈活的部署選項， 
- 純文字版本 (1B 和 3B) - 可讓模型部署於邊緣裝置 / 和流動裝置，並提供低延遲 

多模態支援是開源模型領域的一大突破。以下程式碼範例會同時使用圖像和文字提示來分析圖像。由於 Llama 3.2 90B Vision Instruct 已停止服務，範例改用 `Llama-4-Scout-17B-16E-Instruct`，這是目前可用、原生支援多模態的替代方案。 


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

完成本課程後，請瀏覽我們的 [生成式 AI 學習合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ，繼續提升你的生成式 AI 知識！!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->