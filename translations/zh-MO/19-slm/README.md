# 初學者生成式人工智能小型語言模型簡介
生成式人工智能是人工智能中一個引人入勝的領域，專注於建立能夠生成新內容的系統。這些內容涵蓋範圍甚廣，可以是文字、圖像、音樂，甚至是完整的虛擬環境。生成式人工智能最令人興奮的應用之一，就是語言模型。

## 甚麼是小型語言模型？

小型語言模型（SLM）是大型語言模型（LLM）的縮小版本，採用許多 LLM 的架構原則和技術，同時大幅減少計算資源佔用。

SLM 是一類旨在生成類似人類文字的語言模型。與 GPT-4 等較大型模型相比，SLM 更精簡、效率更高，因此非常適合計算資源有限的應用場景。儘管規模較小，它們仍能執行各種任務。一般而言，SLM 是透過壓縮或蒸餾 LLM 建構而成，目的是保留原始模型的大部分功能和語言能力。模型規模縮小後，整體複雜度也會降低，令 SLM 在記憶體使用量和計算需求方面更有效率。即使經過這些最佳化，SLM 仍能執行各種自然語言處理（NLP）任務：

- 文字生成：建立連貫且符合上下文的句子或段落。
- 文字補全：根據給定的提示預測並補全句子。
- 翻譯：將文字從一種語言轉換成另一種語言。
- 摘要：將較長的文字濃縮成較短、更易理解的摘要。

不過，與較大型模型相比，其效能或理解深度可能會有所取捨。

## 小型語言模型如何運作？
SLM 以大量文字資料進行訓練。在訓練期間，它們會學習語言的模式和結構，從而生成文法正確且符合上下文的文字。訓練過程包括：

- 資料收集：從不同來源收集大型文字資料集。
- 預處理：清理和整理資料，使其適合用於訓練。
- 訓練：使用機器學習演算法教導模型理解和生成文字。
- 微調：調整模型，以提升其在特定任務上的效能。

SLM 的發展符合市場對可部署於資源受限環境的模型日益增加的需求，例如流動裝置或邊緣運算平台。在這些環境中，由於 LLM 資源需求龐大，部署完整規模的 LLM 可能並不切實可行。SLM 著重效率，在效能與可及性之間取得平衡，讓它們能在不同領域獲得更廣泛的應用。

![slm](../../../translated_images/zh-MO/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## 學習目標

在本課程中，我們希望介紹 SLM 的相關知識，並結合 Microsoft Phi-3，了解其在文字內容、視覺和 MoE 方面的不同應用場景。

完成本課程後，你應能回答以下問題：

- 甚麼是 SLM？
- SLM 和 LLM 有甚麼分別？
- 甚麼是 Microsoft Phi-3/3.5 系列？
- 如何使用 Microsoft Phi-3/3.5 系列進行推理？

準備好了嗎？讓我們開始吧。

## 大型語言模型（LLM）與小型語言模型（SLM）的分別

LLM 和 SLM 均建基於機率機器學習的基本原則，在架構設計、訓練方法、資料生成過程和模型評估技術方面採用相似的方法。然而，有幾個關鍵因素令這兩類模型有所不同。

## 小型語言模型的應用

SLM 有廣泛的應用，包括：

- 聊天機械人：提供客戶支援，並以對話方式與用戶互動。
- 內容創作：協助作者構思，甚至撰寫完整文章。
- 教育：協助學生完成寫作作業或學習新語言。
- 無障礙服務：為殘疾人士建立工具，例如文字轉語音系統。

<strong>規模</strong>
  
LLM 與 SLM 的主要分別之一，在於模型規模。ChatGPT（GPT-4）等 LLM 據估計可包含 1.76 萬億個參數，而 Mistral 7B 等開源 SLM 的參數則少得多，約為 70 億個。這種差異主要源於模型架構和訓練過程的不同。例如，ChatGPT 在編碼器—解碼器架構中採用自注意力機制，而 Mistral 7B 則使用滑動視窗注意力，令其在僅含解碼器的模型中能更有效率地訓練。這種架構差異對模型的複雜度和效能有重大影響。

<strong>理解能力</strong>

SLM 通常針對特定領域的效能作最佳化，因此專業度高，但在多個知識領域提供廣泛上下文理解的能力可能有限。相比之下，LLM 旨在更全面地模擬類似人類的智能。LLM 以大量且多元的資料集進行訓練，設計上能在各種領域取得良好表現，具備更高的多用途性和適應能力。因此，LLM 更適合各種下游任務，例如自然語言處理和程式設計。

<strong>計算資源</strong>

訓練和部署 LLM 需要大量資源，通常需要重大的計算基礎設施支援，包括大規模 GPU 叢集。例如，從零開始訓練 ChatGPT 這類模型，可能需要數千個 GPU，並耗時甚長。相比之下，SLM 的參數數量較少，所需的計算資源更容易取得。Mistral 7B 等模型可在配備中等 GPU 效能的本機電腦上訓練和執行，不過訓練仍需在多個 GPU 上進行數小時。

<strong>偏見</strong>

偏見是 LLM 的已知問題，主要源於訓練資料的性質。這些模型往往依賴互聯網上未經篩選且公開可用的資料，而這些資料可能對某些群體著墨不足或描述失實、包含錯誤標籤，或反映受方言、地區差異和文法規則影響的語言偏見。此外，LLM 架構的複雜性可能會無意中加劇偏見，若不仔細微調，這些偏見可能不易察覺。另一方面，SLM 使用限制較多且針對特定領域的資料集進行訓練，先天較不容易受到這類偏見影響，但仍無法完全免疫。

<strong>推理</strong>

SLM 規模較小，在推理速度方面具有明顯優勢，無需大量平行處理，便能在本機硬件上有效率地生成輸出。相比之下，LLM 因規模和複雜度較高，通常需要大量平行計算資源，才能達到可接受的推理時間。多位用戶同時使用時，LLM 的回應速度會進一步降低，尤其是在大規模部署時。

總括而言，LLM 和 SLM 雖然同樣建基於機器學習，但在模型規模、資源需求、上下文理解、受偏見影響的程度和推理速度方面有顯著差異。這些分別反映了它們各自適用於不同的使用場景：LLM 用途較廣但耗用資源較多；SLM 則以較低的計算需求提供更高效率的特定領域方案。

***備註：本課程將以 Microsoft Phi-3 / 3.5 為例，介紹 SLM。***

## Phi-3 / Phi-3.5 系列簡介

Phi-3 / 3.5 系列主要針對文字、視覺和 Agent（MoE）應用場景：

### Phi-3 / 3.5 Instruct

主要用於文字生成、聊天補全和內容資訊擷取等。

**Phi-3-mini**

這款 3.8B 語言模型可在 Microsoft Foundry、Hugging Face 和 Ollama 上使用。Phi-3 模型在重要基準測試中大幅勝過同等或更大型的語言模型（見下方基準測試數據，數字越高越好）。Phi-3-mini 的表現勝過規模為其兩倍的模型，而 Phi-3-small 和 Phi-3-medium 的表現則勝過更大型的模型，包括 GPT-3.5。

**Phi-3-small 和 medium**

Phi-3-small 僅有 7B 個參數，在多項語言、推理、程式編寫和數學基準測試中的表現均勝過 GPT-3.5T。

擁有 14B 個參數的 Phi-3-medium 延續這個趨勢，表現勝過 Gemini 1.0 Pro。

**Phi-3.5-mini**

我們可以將它視為 Phi-3-mini 的升級版。雖然參數數量保持不變，但它提升了多語言支援能力（支援 20 多種語言：阿拉伯語、中文、捷克語、丹麥語、荷蘭語、英語、芬蘭語、法語、德語、希伯來語、匈牙利語、意大利語、日語、韓語、挪威語、波蘭語、葡萄牙語、俄語、西班牙語、瑞典語、泰語、土耳其語、烏克蘭語），並加強了對長上下文的支援。

擁有 3.8B 個參數的 Phi-3.5-mini，表現勝過同等規模的語言模型，並可媲美規模為其兩倍的模型。

### Phi-3 / 3.5 Vision

我們可以將 Phi-3/3.5 的 Instruct 模型視為 Phi 的理解能力，而 Vision 則賦予 Phi 眼睛，讓它能理解世界。


**Phi-3-Vision**

Phi-3-vision 僅有 4.2B 個參數，延續了這個趨勢，在一般視覺推理任務、OCR，以及表格和圖表理解任務上的表現，均勝過 Claude-3 Haiku 和 Gemini 1.0 Pro V 等更大型模型。


**Phi-3.5-Vision**

Phi-3.5-Vision 也是 Phi-3-Vision 的升級版，新增了多圖像支援。你可以將它視為視覺能力的提升：它不但能看圖片，還能看影片。

Phi-3.5-vision 在 OCR、表格和圖表理解任務方面，表現勝過 Claude-3.5 Sonnet 和 Gemini 1.5 Flash 等更大型模型；在一般視覺知識推理任務方面，則與它們表現相若。支援多影格輸入，即可對多張輸入圖像進行推理。


### Phi-3.5-MoE

***專家混合模型（MoE）*** 能以少得多的計算資源預訓練模型，這表示只需與密集模型相同的計算預算，你便能大幅擴大模型或資料集的規模。尤其是，MoE 模型在預訓練期間應能快得多達到與其密集模型對應版本相同的品質。

Phi-3.5-MoE 由 16 個 3.8B 專家模組組成。Phi-3.5-MoE 僅有 6.6B 個啟用參數，便能達到與規模大得多的模型相若的推理、語言理解和數學能力。

我們可以根據不同場景使用 Phi-3/3.5 系列模型。與 LLM 不同，你可以將 Phi-3/3.5-mini 或 Phi-3/3.5-Vision 部署在邊緣裝置上。


## 如何使用 Phi-3/3.5 系列模型

我們希望在不同場景中使用 Phi-3/3.5。接下來，我們會根據不同場景使用 Phi-3/3.5。

![phi3](../../../translated_images/zh-MO/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### 透過雲端 API 進行推理

**Microsoft Foundry Models**

> **備註：** GitHub Models 已於 2026 年 7 月底停止服務。[Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 是其直接替代方案。

> **備註：** 整個 Phi-3/3.5 系列（Instruct、Vision 和 MoE 版本）已於 2025-08-30 從 Microsoft Foundry Models 目錄中下架。請改用 `Phi-4`（Instruct）或 `Phi-4-mini-instruct`；以下 Phi-3/3.5 範例仍可透過 Hugging Face、Ollama、ONNX Runtime 和 NVIDIA NIM 使用。

Microsoft Foundry Models 現在提供 Phi-4 後繼模型。按照雲端 API 範例操作時，請改用 `Phi-4` 或 `Phi-4-mini-instruct`，而非已下架的 Phi-3/3.5 模型。

- 示範：比較 Phi-3-mini 和 Phi-3.5-mini 在中文場景中的效果

![phi3](../../../translated_images/zh-MO/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/zh-MO/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

如果你想在雲端使用視覺（多模態）模型，請透過 Microsoft Foundry 使用目前可用的 `Phi-4-multimodal-instruct`，而非已下架的 Phi-3/3.5 Vision 模型；文字任務則請使用 `Phi-4` 或 `Phi-4-mini-instruct`。Phi-3.5 MoE 模型已從 Microsoft Foundry 下架，因此如果你想試用，請使用本課程介紹的其他選項（例如 Hugging Face）。如有興趣，你可以閱讀 Phi Cookbook，了解如何透過 Microsoft Foundry 呼叫 Phi 模型。[按此連結](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

除了雲端 Microsoft Foundry Models 目錄外，你也可以使用 [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) 完成相關呼叫。你可以前往 NVIDIA NIM，呼叫 Phi-3/3.5 系列的 API。NVIDIA NIM（NVIDIA Inference Microservices）是一套加速推理微服務，旨在協助開發人員在各種環境中有效率地部署 AI 模型，包括雲端、資料中心和工作站。

以下是 NVIDIA NIM 的一些主要功能：

- **易於部署：** NIM 允許透過單一命令部署 AI 模型，讓它能輕鬆整合至現有工作流程。
- **最佳化效能：** 它利用 NVIDIA 預先最佳化的推論引擎，例如 TensorRT 和 TensorRT-LLM，以確保低延遲和高輸送量。
- **可擴展性：** NIM 支援在 Kubernetes 上自動調整規模，讓它能有效處理不同的工作負載。
- **安全性與控制：** 機構可以透過在自行管理的基礎架構上自行託管 NIM 微服務，繼續掌控其資料和應用程式。
- **標準 API：** NIM 提供業界標準 API，讓您輕鬆建置和整合聊天機械人、AI 助理等 AI 應用程式。

NIM 是 NVIDIA AI Enterprise 的一部分，旨在簡化 AI 模型的部署和營運化，確保它們在 NVIDIA GPU 上有效執行。

- 示範：使用 NVIDIA NIM 呼叫 Phi-3.5-Vision-API  [[按此連結](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### 在本機執行 Phi-3/3.5
推論是指根據所接收的輸入產生回應或預測的過程，這適用於 Phi-3 或任何語言模型（例如 GPT-3）。當您向 Phi-3 提供提示或問題時，它會使用經訓練的神經網絡，分析訓練資料中的模式和關係，推斷出最可能且相關的回應。

**Hugging Face Transformer**
Hugging Face Transformers 是專為自然語言處理 (NLP) 和其他機器學習工作而設計的強大程式庫。以下是它的一些要點：

1. <strong>預訓練模型</strong>：它提供數以千計的預訓練模型，可用於各種工作，例如文字分類、命名實體識別、問答、摘要、翻譯和文字生成。

2. <strong>框架互通性</strong>：此程式庫支援多種深度學習框架，包括 PyTorch、TensorFlow 和 JAX。這讓您可以在一個框架中訓練模型，並在另一個框架中使用。

3. <strong>多模態功能</strong>：除了 NLP，Hugging Face Transformers 亦支援電腦視覺（例如影像分類、物件偵測）和音訊處理（例如語音識別、音訊分類）工作。

4. <strong>易於使用</strong>：此程式庫提供 API 和工具，讓您輕鬆下載和微調模型，初學者和專家均可使用。

5. <strong>社群和資源</strong>：Hugging Face 擁有活躍的社群，以及詳盡的文件、教學課程和指南，協助使用者入門並充分利用此程式庫。
[官方文件](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst)或其 [GitHub 儲存庫](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst)。

這是最常用的方法，但同樣需要 GPU 加速。畢竟，Vision 和 MoE 等情境需要大量運算，如果沒有量化，在 CPU 上執行會非常緩慢。


- 示範：使用 Transformer 呼叫 Phi-3.5-Instruct [按此連結](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- 示範：使用 Transformer 呼叫 Phi-3.5-Vision [按此連結](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- 示範：使用 Transformer 呼叫 Phi-3.5-MoE [按此連結](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 是一個平台，旨在讓您更輕鬆地在自己的電腦上本機執行大型語言模型 (LLM)。它支援多種模型，例如 Llama 3.1、Phi 3、Mistral 和 Gemma 2 等。此平台將模型權重、組態和資料封裝成單一套件，簡化整個流程，讓使用者更容易自訂並建立自己的模型。Ollama 適用於 macOS、Linux 和 Windows。如果您想在不依賴雲端服務的情況下試用或部署 LLM，這是個很好的工具。Ollama 是最直接的方法，您只需執行以下命令即可。


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 是 Microsoft 的離線裝置端執行階段，可完全在您自己的硬件上執行 Phi 等模型，不需要 Azure 訂閱、API 金鑰或網絡連線。它會自動選擇可用的最佳執行提供者（NPU、GPU 或 CPU），並公開與 OpenAI 相容的端點，因此現有的 `openai`/Azure AI Inference SDK 程式碼只需作最少修改即可使用。請參閱 [Foundry Local 文件](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst)以開始使用。

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

或在 Python 中直接使用 SDK：

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**適用於 GenAI 的 ONNX Runtime**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) 是跨平台的推論和訓練機器學習加速器。適用於生成式 AI (GENAI) 的 ONNX Runtime 是一款強大的工具，可協助您在各種平台上有效執行生成式 AI 模型。 

## 甚麼是 ONNX Runtime？
ONNX Runtime 是一個開源專案，可對機器學習模型進行高效能推論。它支援 Open Neural Network Exchange (ONNX) 格式的模型，而此格式是表示機器學習模型的標準。ONNX Runtime 推論可提升客戶體驗速度並降低成本，支援來自 PyTorch 和 TensorFlow/Keras 等深度學習框架的模型，以及 scikit-learn、LightGBM、XGBoost 等傳統機器學習程式庫。ONNX Runtime 相容於不同硬件、驅動程式和作業系統，並會在適用時利用硬件加速器，以及圖形最佳化和轉換，提供最佳效能。

## 甚麼是生成式 AI？
生成式 AI 是指根據訓練資料產生新內容（例如文字、影像或音樂）的 AI 系統。範例包括 GPT-3 等語言模型，以及 Stable Diffusion 等影像生成模型。適用於 GenAI 的 ONNX Runtime 程式庫為 ONNX 模型提供生成式 AI 循環，包括使用 ONNX Runtime 進行推論、logits 處理、搜尋和取樣，以及 KV 快取管理。

## 適用於 GENAI 的 ONNX Runtime
適用於 GENAI 的 ONNX Runtime 擴展了 ONNX Runtime 的功能，以支援生成式 AI 模型。以下是一些主要功能：

- <strong>廣泛的平台支援：</strong>它可在多種平台上運作，包括 Windows、Linux、macOS、Android 和 iOS。
- <strong>模型支援：</strong>它支援許多熱門的生成式 AI 模型，例如 LLaMA、GPT-Neo、BLOOM 等。
- <strong>效能最佳化：</strong>它包含針對不同硬件加速器（例如 NVIDIA GPU、AMD GPU 等）的最佳化功能。
- <strong>易於使用：</strong>它提供 API，方便整合至應用程式，讓您只需編寫極少程式碼即可生成文字、影像和其他內容
- 使用者可以呼叫高階 generate() 方法，或在迴圈中逐次執行模型，每次生成一個 Token，並可選擇在迴圈內更新生成參數。
- ONNX runtime 亦支援貪婪搜尋／束搜尋和 TopP、TopK 取樣，以生成 Token 序列，並內建重複懲罰等 logits 處理功能。您亦可輕鬆加入自訂評分。

## 開始使用
若要開始使用適用於 GENAI 的 ONNX Runtime，您可以按照以下步驟操作：

### 安裝 ONNX Runtime：
```Python
pip install onnxruntime
```
### 安裝生成式 AI 擴充功能：
```Python
pip install onnxruntime-genai
```

### 執行模型：以下是 Python 中的簡單範例：
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### 示範：使用 ONNX Runtime GenAI 呼叫 Phi-3.5-Vision


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


<strong>其他</strong>

除了 ONNX Runtime、Ollama 和 Foundry Local 參考方法之外，我們亦可以根據不同廠商提供的模型參考方法，完成量化模型的參考。例如搭配 Apple Metal 的 Apple MLX 框架、搭配 NPU 的 Qualcomm QNN、搭配 CPU/GPU 的 Intel OpenVINO 等。您亦可在 [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst) 中取得更多內容


## 更多

我們已學習 Phi-3/3.5 系列的基礎知識，但若要進一步了解 SLM，還需要更多知識。您可以在 Phi-3 Cookbook 中找到答案。若想深入了解，請瀏覽 [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->