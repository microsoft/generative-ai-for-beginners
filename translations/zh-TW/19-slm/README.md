# 適合初學者的生成式 AI 小型語言模型簡介
生成式 AI 是人工智慧中一個引人入勝的領域，專注於建立能夠產生新內容的系統。這些內容範圍廣泛，從文字和影像到音樂，甚至完整的虛擬環境。生成式 AI 最令人振奮的應用之一，就是語言模型。

## 什麼是小型語言模型？

小型語言模型（SLM）是大型語言模型（LLM）的精簡版本，運用許多 LLM 的架構原則和技術，同時大幅降低運算資源需求。 

SLM 是一種旨在產生近似人類文字的語言模型。與 GPT-4 等較大型的模型相比，SLM 更精簡、效率更高，因此非常適合運算資源有限的應用情境。儘管規模較小，它們仍能執行各種任務。SLM 通常透過壓縮或蒸餾 LLM 建構而成，目標是保留原始模型大部分的功能和語言能力。縮小模型規模能降低整體複雜度，讓 SLM 在記憶體使用量和運算需求方面都更有效率。即使經過這些最佳化，SLM 仍能執行各種自然語言處理（NLP）任務：

- 文字生成：建立連貫且符合上下文的句子或段落。
- 文字補全：根據指定的提示預測並補完句子。
- 翻譯：將文字從一種語言轉換成另一種語言。
- 摘要：將篇幅較長的文字濃縮成較短、較易理解的摘要。

不過，與較大型的模型相比，效能或理解深度可能會有所取捨。 

## 小型語言模型如何運作？
SLM 使用大量文字資料進行訓練。在訓練過程中，它們會學習語言的模式和結構，進而產生文法正確且符合上下文的文字。訓練流程包括：

- 資料收集：從各種來源蒐集大型文字資料集。
- 前處理：清理並整理資料，使其適合用於訓練。
- 訓練：使用機器學習演算法教導模型如何理解和產生文字。
- 微調：調整模型，以提升其在特定任務上的效能。

SLM 的發展符合日益增加的需求：模型必須能部署在資源受限的環境中，例如行動裝置或邊緣運算平台。在這些環境中，由於完整規模的 LLM 資源需求龐大，可能不切實際。SLM 著重於效率，在效能與可及性之間取得平衡，讓它們能更廣泛地應用於各種領域。

![slm](../../../translated_images/zh-TW/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## 學習目標

在本課程中，我們希望介紹 SLM 的相關知識，並結合 Microsoft Phi-3，了解其在文字內容、視覺和 MoE 等不同情境中的應用。

完成本課程後，你應該能夠回答以下問題：

- 什麼是 SLM？
- SLM 和 LLM 有什麼差異？
- 什麼是 Microsoft Phi-3/3.5 系列？
- 如何使用 Microsoft Phi-3/3.5 系列進行推論？

準備好了嗎？讓我們開始吧。

## 大型語言模型（LLM）與小型語言模型（SLM）的差異

LLM 和 SLM 都以機率式機器學習的基本原理為基礎，在架構設計、訓練方法、資料生成流程和模型評估技術方面採用類似的方法。然而，有幾個關鍵因素使這兩類模型有所不同。

## 小型語言模型的應用

SLM 的應用範圍相當廣泛，包括：

- 聊天機器人：提供客戶支援，並以對話方式與使用者互動。
- 內容創作：協助作者產生想法，甚至撰寫完整文章草稿。
- 教育：協助學生完成寫作作業或學習新語言。
- 無障礙：為身心障礙者建立工具，例如文字轉語音系統。

<strong>規模</strong>
  
LLM 和 SLM 的主要差異在於模型規模。ChatGPT（GPT-4）等 LLM 據估計可包含 1.76 兆個參數，而 Mistral 7B 等開放原始碼 SLM 的設計參數則少得多，約為 70 億個。這種差異主要來自模型架構和訓練流程的不同。例如，ChatGPT 在編碼器－解碼器架構中採用自我注意力機制，而 Mistral 7B 使用滑動視窗注意力，讓僅含解碼器的模型能更有效率地訓練。這種架構差異對模型的複雜度和效能有深遠影響。

<strong>理解能力</strong>

SLM 通常針對特定領域的效能進行最佳化，因此具有高度專業性，但跨多個知識領域提供廣泛脈絡理解的能力可能有限。相較之下，LLM 致力於更全面地模擬類似人類的智慧。LLM 使用大量且多元的資料集進行訓練，旨在各種領域中表現出色，具有更高的多功能性和適應性。因此，LLM 更適合應用於範圍更廣的下游任務，例如自然語言處理和程式設計。

<strong>運算</strong>

LLM 的訓練和部署都需要大量資源，通常必須具備充足的運算基礎架構，包括大型 GPU 叢集。例如，從頭開始訓練 ChatGPT 之類的模型，可能需要數千個 GPU 長時間運作。相較之下，SLM 的參數數量較少，所需的運算資源也更容易取得。Mistral 7B 等模型可以在配備中等 GPU 運算能力的本機電腦上訓練和執行，不過訓練仍需使用多個 GPU，耗時數小時。

<strong>偏見</strong>

偏見是 LLM 已知的問題，主要源自訓練資料的性質。這些模型通常依賴網路上未經篩選且公開可用的資料，這些資料可能對某些群體的呈現不足或失真、導入錯誤標註，或反映受方言、地理差異和文法規則影響的語言偏見。此外，LLM 架構的複雜性可能在無意間加劇偏見，若未經仔細微調，便可能不易察覺。另一方面，SLM 使用範圍較受限且特定領域的資料集進行訓練，因此本質上較不容易受到這類偏見影響，但並非完全不受影響。

<strong>推論</strong>

SLM 的規模較小，因此在推論速度方面具有顯著優勢，無須大量平行處理，就能在本機硬體上有效率地產生輸出。相較之下，LLM 因為規模龐大且複雜，通常需要大量平行運算資源，才能達到可接受的推論時間。多位使用者同時使用時，LLM 的回應速度會進一步降低，尤其是在大規模部署時。

總而言之，LLM 和 SLM 雖然同樣以機器學習為基礎，但在模型規模、資源需求、脈絡理解能力、受偏見影響的程度和推論速度方面都存在顯著差異。這些差異反映出它們各自適用於不同情境：LLM 的多功能性較高，但需要大量資源；SLM 則能以較低的運算需求，提供更符合特定領域需求的效率。

***注意：在本課程中，我們將以 Microsoft Phi-3 / 3.5 為例介紹 SLM。***

## Phi-3 / Phi-3.5 系列簡介

Phi-3 / 3.5 系列主要針對文字、視覺和 Agent（MoE）應用情境：

### Phi-3 / 3.5 Instruct

主要用於文字生成、聊天補全和內容資訊擷取等。

**Phi-3-mini**

這款 3.8B 語言模型可於 Microsoft Foundry、Hugging Face 和 Ollama 取得。Phi-3 模型在重要基準測試上的表現，大幅優於規模相同或更大的語言模型（請參閱下方的基準測試數據，數值越高越好）。Phi-3-mini 的表現勝過規模為其兩倍的模型，而 Phi-3-small 和 Phi-3-medium 的表現則勝過包括 GPT-3.5 在內的更大型模型。

**Phi-3-small 與 medium**

Phi-3-small 僅有 7B 個參數，卻在各種語言、推理、程式設計和數學基準測試中勝過 GPT-3.5T。

擁有 14B 個參數的 Phi-3-medium 延續了這項趨勢，表現勝過 Gemini 1.0 Pro。

**Phi-3.5-mini**

我們可以將它視為 Phi-3-mini 的升級版。雖然參數數量維持不變，但它提升了多語言支援能力（支援 20 多種語言：阿拉伯文、中文、捷克文、丹麥文、荷蘭文、英文、芬蘭文、法文、德文、希伯來文、匈牙利文、義大利文、日文、韓文、挪威文、波蘭文、葡萄牙文、俄文、西班牙文、瑞典文、泰文、土耳其文、烏克蘭文），並進一步強化了長上下文支援。

Phi-3.5-mini 擁有 3.8B 個參數，表現優於同等規模的語言模型，並與規模為其兩倍的模型不相上下。

### Phi-3 / 3.5 Vision

我們可以將 Phi-3/3.5 的 Instruct 模型視為 Phi 的理解能力，而 Vision 則賦予 Phi 眼睛，讓它能理解這個世界。


**Phi-3-Vision**

Phi-3-vision 僅有 4.2B 個參數，卻延續了這項趨勢，在一般視覺推理、OCR、表格理解和圖表理解任務上的表現，勝過 Claude-3 Haiku 和 Gemini 1.0 Pro V 等更大型模型。


**Phi-3.5-Vision**

Phi-3.5-Vision 同樣是 Phi-3-Vision 的升級版，新增了多張影像支援。你可以將它視為視覺能力的提升：不只能看圖片，也能看影片。

Phi-3.5-vision 在 OCR、表格與圖表理解任務上的表現勝過 Claude-3.5 Sonnet 和 Gemini 1.5 Flash 等更大型模型，在一般視覺知識推理任務上的表現則不相上下。支援多影格輸入，也就是能對多張輸入影像進行推理


### Phi-3.5-MoE

***專家混合模型（MoE）*** 可讓模型以少得多的運算資源進行預先訓練，這表示在相同的運算預算下，你可以大幅擴展模型或資料集的規模。尤其是，MoE 模型在預先訓練期間，應能以快得多的速度達到與其密集模型對應版本相同的品質。

Phi-3.5-MoE 由 16 個 3.8B 專家模組組成。Phi-3.5-MoE 僅有 6.6B 個啟用參數，卻能達到與大型得多的模型相近的推理、語言理解和數學能力

我們可以根據不同情境使用 Phi-3/3.5 系列模型。與 LLM 不同，你可以將 Phi-3/3.5-mini 或 Phi-3/3.5-Vision 部署在邊緣裝置上。


## 如何使用 Phi-3/3.5 系列模型

我們希望在不同情境中使用 Phi-3/3.5。接下來，我們將根據不同情境使用 Phi-3/3.5。

![phi3](../../../translated_images/zh-TW/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### 透過雲端 API 進行推論

**Microsoft Foundry Models**

> **注意：** GitHub Models 已於 2026 年 7 月底停止服務。[Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 是其直接替代方案。

> <strong>注意：</strong>整個 Phi-3/3.5 系列（Instruct、Vision 和 MoE 版本）已於 2025-08-30 從 Microsoft Foundry Models 目錄中下架。請改用該平台上的 `Phi-4`（Instruct）或 `Phi-4-mini-instruct`；下方的 Phi-3/3.5 範例仍可透過 Hugging Face、Ollama、ONNX Runtime 和 NVIDIA NIM 使用。

Microsoft Foundry Models 現在提供後續的 Phi-4 模型。參考雲端 API 範例時，請改用 `Phi-4` 或 `Phi-4-mini-instruct`，而非已下架的 Phi-3/3.5 模型。

- 示範：比較 Phi-3-mini 與 Phi-3.5-mini 在中文情境中的效果

![phi3](../../../translated_images/zh-TW/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/zh-TW/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

如果你想在雲端使用視覺（多模態）模型，請透過 Microsoft Foundry 使用目前可用的 `Phi-4-multimodal-instruct`，而非已下架的 Phi-3/3.5 Vision 模型；文字任務則請使用 `Phi-4` 或 `Phi-4-mini-instruct`。Phi-3.5 MoE 模型已從 Microsoft Foundry 下架，因此如果你想試用，請使用本課程介紹的其他選項（例如 Hugging Face）。如果你有興趣，可以閱讀 Phi Cookbook，了解如何透過 Microsoft Foundry 呼叫 Phi 模型。[點擊此連結](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

除了雲端 Microsoft Foundry Models 目錄之外，你也可以使用 [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) 執行相關呼叫。你可以前往 NVIDIA NIM，呼叫 Phi-3/3.5 系列的 API。NVIDIA NIM（NVIDIA 推論微服務）是一組加速推論微服務，旨在協助開發人員於雲端、資料中心和工作站等各種環境中有效率地部署 AI 模型。

以下是 NVIDIA NIM 的一些主要功能：

- **易於部署：** NIM 只需一個命令即可部署 AI 模型，讓您輕鬆整合至現有工作流程。
- **最佳化效能：** NIM 利用 NVIDIA 預先最佳化的推論引擎，例如 TensorRT 和 TensorRT-LLM，確保低延遲與高輸送量。
- **可擴充性：** NIM 支援在 Kubernetes 上自動調整規模，讓它能有效處理不同的工作負載。
- **安全性與控制：** 組織可以在自行管理的基礎架構上自行託管 NIM 微服務，以維持對資料和應用程式的控制。
- **標準 API：** NIM 提供業界標準的 API，讓您輕鬆建置和整合聊天機器人、AI 助理等 AI 應用程式。

NIM 是 NVIDIA AI Enterprise 的一部分，旨在簡化 AI 模型的部署與營運化，確保模型在 NVIDIA GPU 上高效執行。

- 示範：使用 NVIDIA NIM 呼叫 Phi-3.5-Vision-API  [[按一下此連結](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### 在本機執行 Phi-3/3.5
對 Phi-3 或 GPT-3 等任何語言模型而言，推論是指根據模型收到的輸入產生回應或預測的過程。當您向 Phi-3 提供提示或問題時，它會使用經過訓練的神經網路，分析訓練資料中的模式與關係，推斷出最可能且相關的回應。

**Hugging Face Transformer**
Hugging Face Transformers 是一個功能強大的程式庫，專為自然語言處理 (NLP) 和其他機器學習工作而設計。以下是一些重要特色：

1. <strong>預訓練模型</strong>：它提供數千個預訓練模型，可用於各種工作，例如文字分類、命名實體辨識、問答、摘要、翻譯和文字生成。

2. <strong>架構互通性</strong>：此程式庫支援多種深度學習架構，包括 PyTorch、TensorFlow 和 JAX。這讓您能在一種架構中訓練模型，並在另一種架構中使用。

3. <strong>多模態功能</strong>：除了 NLP，Hugging Face Transformers 也支援電腦視覺（例如影像分類、物件偵測）和音訊處理（例如語音辨識、音訊分類）工作。

4. <strong>易於使用</strong>：此程式庫提供 API 和工具，讓您輕鬆下載及微調模型，初學者和專家都能輕鬆上手。

5. <strong>社群與資源</strong>：Hugging Face 擁有活躍的社群，以及詳盡的文件、教學課程和指南，協助使用者開始使用並充分運用此程式庫。
[官方文件](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst)或其 [GitHub 存放庫](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst)。

這是最常用的方法，但也需要 GPU 加速。畢竟，Vision 和 MoE 等情境需要大量運算，若未經量化，在 CPU 上執行會非常緩慢。


- 示範：使用 Transformer 呼叫 Phi-3.5-Instruct [按一下此連結](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- 示範：使用 Transformer 呼叫 Phi-3.5-Vision [按一下此連結](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- 示範：使用 Transformer 呼叫 Phi-3.5-MoE [按一下此連結](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 是一個平台，旨在讓您更輕鬆地在自己的電腦上本機執行大型語言模型 (LLM)。它支援多種模型，例如 Llama 3.1、Phi 3、Mistral 和 Gemma 2 等。此平台會將模型權重、設定和資料整合成單一套件，簡化整個流程，讓使用者更容易自訂並建立自己的模型。Ollama 適用於 macOS、Linux 和 Windows。如果您想在不依賴雲端服務的情況下試用或部署 LLM，這是很棒的工具。Ollama 是最直接的方式，只需執行下列命令即可。


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 是 Microsoft 提供的離線裝置端執行階段，可完全在您自己的硬體上執行 Phi 等模型，不需要 Azure 訂閱、API 金鑰或網路連線。它會自動選擇可用的最佳執行提供者（NPU、GPU 或 CPU），並提供與 OpenAI 相容的端點，因此現有的 `openai`/Azure AI Inference SDK 程式碼只需進行極少的修改即可連接至該端點。請參閱 [Foundry Local 文件](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst)以開始使用。

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

或直接在 Python 中使用 SDK：

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) 是跨平台的推論與訓練機器學習加速器。ONNX Runtime for Generative AI (GENAI) 是一項功能強大的工具，可協助您在各種平台上高效執行生成式 AI 模型。

## 什麼是 ONNX Runtime？
ONNX Runtime 是一個開放原始碼專案，可讓機器學習模型進行高效能推論。它支援 Open Neural Network Exchange (ONNX) 格式的模型，此格式是表示機器學習模型的標準。ONNX Runtime 推論可帶來更快速的客戶體驗並降低成本，支援 PyTorch 和 TensorFlow/Keras 等深度學習架構的模型，以及 scikit-learn、LightGBM、XGBoost 等傳統機器學習程式庫的模型。ONNX Runtime 相容於不同的硬體、驅動程式和作業系統，並可在適用時利用硬體加速器，以及圖形最佳化和轉換，提供最佳效能。

## 什麼是生成式 AI？
生成式 AI 是指能根據受訓資料產生新內容（例如文字、影像或音樂）的 AI 系統。例如 GPT-3 這類語言模型，以及 Stable Diffusion 這類影像生成模型。ONNX Runtime for GenAI 程式庫為 ONNX 模型提供生成式 AI 迴圈，包括使用 ONNX Runtime 進行推論、logits 處理、搜尋與取樣，以及 KV 快取管理。

## ONNX Runtime for GENAI
ONNX Runtime for GENAI 擴充了 ONNX Runtime 的功能，以支援生成式 AI 模型。以下是幾項重要功能：

- <strong>廣泛的平台支援：</strong>適用於各種平台，包括 Windows、Linux、macOS、Android 和 iOS。
- <strong>模型支援：</strong>支援許多熱門的生成式 AI 模型，例如 LLaMA、GPT-Neo、BLOOM 等。
- <strong>效能最佳化：</strong>包含針對各種硬體加速器的最佳化，例如 NVIDIA GPU、AMD GPU 等。
- <strong>易於使用：</strong>提供 API，方便整合至應用程式，讓您只需編寫少量程式碼即可產生文字、影像和其他內容
- 使用者可以呼叫高階 generate() 方法，或在迴圈中逐次執行模型，每次產生一個權杖，並可選擇在迴圈內更新生成參數。
- ONNX Runtime 也支援貪婪搜尋／光束搜尋，以及 TopP、TopK 取樣來產生權杖序列，並內建重複懲罰等 logits 處理功能。您也可以輕鬆新增自訂評分。

## 開始使用
若要開始使用 ONNX Runtime for GENAI，請依照下列步驟操作：

### 安裝 ONNX Runtime：
```Python
pip install onnxruntime
```
### 安裝生成式 AI 擴充功能：
```Python
pip install onnxruntime-genai
```

### 執行模型：以下是簡單的 Python 範例：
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

除了 ONNX Runtime、Ollama 和 Foundry Local 等參考方法之外，我們也可以根據不同製造商提供的模型參考方法，完成量化模型的參考實作。例如搭配 Apple Metal 的 Apple MLX 架構、搭配 NPU 的 Qualcomm QNN、搭配 CPU/GPU 的 Intel OpenVINO 等。您也可以在 [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst) 中取得更多內容


## 更多資訊

我們已了解 Phi-3/3.5 系列的基礎知識，但若要深入了解 SLM，還需要更多知識。您可以在 Phi-3 Cookbook 中找到答案。若想進一步了解，請造訪 [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->