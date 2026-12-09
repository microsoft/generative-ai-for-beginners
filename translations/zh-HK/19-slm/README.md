# 生成式 AI 初學者：小型語言模型簡介
生成式 AI 是人工智能中一個引人入勝的領域，專注於建立能夠生成新內容的系統。這些內容可以涵蓋文字和圖像、音樂，甚至整個虛擬環境。生成式 AI 最令人振奮的應用之一，就是語言模型。

## 甚麼是小型語言模型？

小型語言模型 (SLM) 是大型語言模型 (LLM) 的精簡版本，運用許多 LLM 的架構原則和技術，同時大幅減少運算資源需求。

SLM 是一類用來生成類似人類文字的語言模型。與 GPT-4 等較大型的同類模型不同，SLM 更精簡、更有效率，因此非常適合運算資源有限的應用。即使規模較小，它們仍可執行各種任務。通常，SLM 是透過壓縮或蒸餾 LLM 建構而成，目標是保留原始模型大部分的功能和語言能力。模型規模縮小，整體複雜度亦隨之降低，令 SLM 在記憶體使用量和運算需求方面都更有效率。即使經過這些最佳化，SLM 仍可執行各種自然語言處理 (NLP) 任務：

- 文字生成：建立連貫且切合語境的句子或段落。
- 文字續寫：根據指定提示預測並完成句子。
- 翻譯：將文字由一種語言轉換成另一種語言。
- 摘要：將大篇幅文字濃縮成較短、較易理解的摘要。

不過，與較大型的同類模型相比，SLM 在效能或理解深度方面或會有所取捨。

## 小型語言模型如何運作？
SLM 以大量文字資料進行訓練。在訓練期間，它們會學習語言的模式和結構，從而生成語法正確且符合語境的文字。訓練過程包括：

- 資料收集：從不同來源收集大型文字資料集。
- 預處理：清理和整理資料，令其適合用於訓練。
- 訓練：使用機器學習演算法，教導模型理解和生成文字。
- 微調：調整模型，以提升其在特定任務上的效能。

SLM 的發展配合了市場對可在資源受限環境中部署的模型日益增加的需求，例如流動裝置或邊緣運算平台。在這些環境中，由於全面版 LLM 需要大量資源，可能並不實際可行。SLM 專注於效率，兼顧效能與易用性，令它們能在不同領域獲得更廣泛的應用。

![slm](../../../translated_images/zh-HK/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## 學習目標

在本課程中，我們希望介紹 SLM 的相關知識，並配合 Microsoft Phi-3，了解文字內容、視覺和 MoE 的不同應用場景。

完成本課程後，你應該能夠回答以下問題：

- 甚麼是 SLM？
- SLM 和 LLM 有甚麼分別？
- 甚麼是 Microsoft Phi-3/3.5 系列？
- 如何使用 Microsoft Phi-3/3.5 系列進行推論？

準備好了嗎？我們開始吧。

## 大型語言模型 (LLM) 與小型語言模型 (SLM) 的分別

LLM 和 SLM 均以機率機器學習的基礎原則為基礎，在架構設計、訓練方法、資料生成流程和模型評估技術方面採用相似的方法。不過，有幾個關鍵因素令這兩類模型有所不同。

## 小型語言模型的應用

SLM 的應用範圍廣泛，包括：

- 聊天機械人：提供客戶支援，並以對話方式與用戶互動。
- 內容創作：協助作者構思，甚至起草完整文章。
- 教育：協助學生完成寫作作業或學習新語言。
- 無障礙：為殘疾人士建立工具，例如文字轉語音系統。

<strong>規模</strong>
  
LLM 和 SLM 的主要分別在於模型規模。ChatGPT (GPT-4) 等 LLM 據估計可包含 1.76 萬億個參數，而 Mistral 7B 等開源 SLM 的參數則少得多，約為 70 億個。這種差距主要源於模型架構和訓練流程的不同。例如，ChatGPT 在編碼器－解碼器架構中採用自注意力機制，而 Mistral 7B 則使用滑動視窗注意力，令僅解碼器模型的訓練更有效率。這種架構上的差異對模型的複雜度和效能有深遠影響。

<strong>理解能力</strong>

SLM 通常會針對特定領域的效能作最佳化，因此高度專門化，但在多個知識領域提供廣泛語境理解的能力或會受限。相較之下，LLM 致力於更全面地模擬類似人類的智能。LLM 以大量且多元的資料集進行訓練，旨在於各種領域中表現出色，因而更具通用性和適應力。因此，LLM 更適合用於範圍更廣的下游任務，例如自然語言處理和程式設計。

<strong>運算</strong>

訓練和部署 LLM 需要大量資源，往往需要大型 GPU 叢集等運算基礎設施。例如，從零開始訓練 ChatGPT 等模型，可能需要數千個 GPU，並耗費很長時間。相較之下，參數數量較少的 SLM 對運算資源的要求較低，更易於使用。Mistral 7B 等模型可在配備中階 GPU 的本機電腦上訓練和執行，不過訓練仍需要多個 GPU 運作數小時。

<strong>偏見</strong>

偏見是 LLM 的已知問題，主要源於訓練資料的特性。這些模型通常依賴互聯網上原始且公開可用的資料，可能會低估或錯誤呈現某些群體、引入錯誤標籤，或反映受方言、地域差異和語法規則影響的語言偏見。此外，LLM 架構的複雜性可能會在無意間加劇偏見，若不仔細微調，這些偏見可能不易察覺。另一方面，SLM 使用較受限制、特定領域的資料集進行訓練，因此本質上較不容易受到這類偏見影響，但並非完全不受影響。

<strong>推論</strong>

SLM 的規模較小，在推論速度方面具有顯著優勢，無需大量平行處理，便可在本機硬件上有效率地生成輸出。相較之下，LLM 由於規模和複雜度較高，通常需要大量平行運算資源，才能達到可接受的推論時間。多名用戶同時使用時，LLM 的回應速度會進一步減慢，尤其是在大規模部署時。

總括而言，雖然 LLM 和 SLM 同樣以機器學習為基礎，但兩者在模型規模、資源需求、語境理解能力、受偏見影響的程度和推論速度方面均有顯著差異。這些分別反映了兩者適用於不同用途：LLM 通用性較強，但耗用資源較多；SLM 則能以較低的運算需求，提供更符合特定領域需求的效率。

***注意：本課程會以 Microsoft Phi-3 / 3.5 為例，介紹 SLM。***

## Phi-3 / Phi-3.5 系列簡介

Phi-3 / 3.5 系列主要針對文字、視覺和 Agent (MoE) 應用場景：

### Phi-3 / 3.5 Instruct

主要用於文字生成、聊天補全和內容資訊擷取等。

**Phi-3-mini**

這款 3.8B 語言模型可在 Microsoft Foundry、Hugging Face 和 Ollama 上使用。Phi-3 模型在重要基準測試中的表現，大幅超越參數規模相同或更大的語言模型（以下列出基準測試分數；分數越高越好）。Phi-3-mini 的表現勝過其兩倍規模的模型，而 Phi-3-small 和 Phi-3-medium 的表現則勝過包括 GPT-3.5 在內的更大型模型。

**Phi-3-small & medium**

Phi-3-small 僅有 7B 個參數，卻在多種語言、推理、編碼和數學基準測試中勝過 GPT-3.5T。

有 14B 個參數的 Phi-3-medium 延續了這個趨勢，表現勝過 Gemini 1.0 Pro。

**Phi-3.5-mini**

我們可以將它視為 Phi-3-mini 的升級版。雖然參數數量保持不變，但它提升了多語言支援能力（支援 20 多種語言：阿拉伯文、中文、捷克文、丹麥文、荷蘭文、英文、芬蘭文、法文、德文、希伯來文、匈牙利文、意大利文、日文、韓文、挪威文、波蘭文、葡萄牙文、俄文、西班牙文、瑞典文、泰文、土耳其文、烏克蘭文），並加強了對長語境的支援。

有 3.8B 個參數的 Phi-3.5-mini，表現勝過同等規模的語言模型，並與其兩倍規模的模型相若。

### Phi-3 / 3.5 Vision

我們可以將 Phi-3/3.5 的 Instruct 模型視為 Phi 的理解能力，而 Vision 則讓 Phi 擁有理解世界的眼睛。


**Phi-3-Vision**

Phi-3-vision 僅有 4.2B 個參數，延續了這個趨勢，在一般視覺推理、OCR，以及表格和圖表理解任務方面，表現勝過 Claude-3 Haiku 和 Gemini 1.0 Pro V 等更大型模型。


**Phi-3.5-Vision**

Phi-3.5-Vision 亦是 Phi-3-Vision 的升級版，新增了多圖像支援。你可以將它視為視覺能力上的改進：它不但可以看圖片，也可以看影片。

Phi-3.5-vision 在 OCR、表格和圖表理解任務方面，表現勝過 Claude-3.5 Sonnet 和 Gemini 1.5 Flash 等更大型模型；在一般視覺知識推理任務方面則與它們相若。支援多影格輸入，即可對多張輸入圖像進行推理


### Phi-3.5-MoE

***專家混合模型 (MoE)*** 令模型能以少得多的運算資源進行預訓練，這代表你可以在相同於密集模型的運算預算下，大幅增加模型或資料集的規模。特別是，MoE 模型在預訓練期間應能以快得多的速度，達到與其密集模型同類版本相同的品質。

Phi-3.5-MoE 由 16 個 3.8B 專家模組組成。Phi-3.5-MoE 僅有 6.6B 個啟用參數，便能達到與大得多的模型相若的推理、語言理解和數學能力

我們可以根據不同場景使用 Phi-3/3.5 系列模型。與 LLM 不同，你可以將 Phi-3/3.5-mini 或 Phi-3/3.5-Vision 部署在邊緣裝置上。


## 如何使用 Phi-3/3.5 系列模型

我們希望在不同場景中使用 Phi-3/3.5。接下來，我們會根據不同場景使用 Phi-3/3.5。

![phi3](../../../translated_images/zh-HK/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### 透過雲端 API 進行推論

**Microsoft Foundry Models**

> **注意：** GitHub Models 已於 2026 年 7 月底停用。[Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 是其直接替代方案。

> <strong>注意：</strong>整個 Phi-3/3.5 系列（Instruct、Vision 和 MoE 版本）已於 2025-08-30 從 Microsoft Foundry Models 目錄中停用。請改用該目錄中的 `Phi-4`（Instruct）或 `Phi-4-mini-instruct`；以下 Phi-3/3.5 範例仍可透過 Hugging Face、Ollama、ONNX Runtime 和 NVIDIA NIM 使用。

Microsoft Foundry Models 現時提供 Phi-4 後續版本。參考雲端 API 範例時，請改用 `Phi-4` 或 `Phi-4-mini-instruct`，而非已停用的 Phi-3/3.5 模型。

- 示範：比較 Phi-3-mini 和 Phi-3.5-mini 在中文場景中的效果

![phi3](../../../translated_images/zh-HK/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/zh-HK/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

如果你想在雲端使用視覺（多模態）模型，請透過 Microsoft Foundry 使用目前可用的 `Phi-4-multimodal-instruct`，而非已停用的 Phi-3/3.5 Vision 模型；文字任務則請使用 `Phi-4` 或 `Phi-4-mini-instruct`。Phi-3.5 MoE 模型已從 Microsoft Foundry 停用，因此如果你想試用，請使用本課程介紹的其他選項（例如 Hugging Face）。如果你有興趣，可以閱讀 Phi Cookbook，了解如何透過 Microsoft Foundry 呼叫 Phi 模型。[按此連結](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

除了以雲端為基礎的 Microsoft Foundry Models 目錄外，你亦可以使用 [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) 執行相關呼叫。你可以前往 NVIDIA NIM，呼叫 Phi-3/3.5 系列的 API。NVIDIA NIM (NVIDIA Inference Microservices) 是一套加速推論微服務，旨在協助開發人員在雲端、資料中心和工作站等不同環境中有效率地部署 AI 模型。

以下是 NVIDIA NIM 的一些主要功能：

- **部署簡便：** NIM 只需一個命令即可部署 AI 模型，方便整合至現有工作流程。
- **效能最佳化：** NIM 採用 NVIDIA 預先最佳化的推論引擎，例如 TensorRT 和 TensorRT-LLM，以確保低延遲和高輸送量。
- **可擴充性：** NIM 支援在 Kubernetes 上自動調整規模，讓它能有效處理不同的工作負載。
- **安全性與控制：** 機構可以在自行管理的基礎架構上自行代管 NIM 微服務，從而掌控自己的資料和應用程式。
- **標準 API：** NIM 提供業界標準的 API，方便建置及整合聊天機械人、AI 助理等 AI 應用程式。

NIM 是 NVIDIA AI Enterprise 的一部分，旨在簡化 AI 模型的部署和營運，確保模型在 NVIDIA GPU 上高效運行。

- 示範：使用 NVIDIA NIM 呼叫 Phi-3.5-Vision-API  [[按此連結](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### 在本機執行 Phi-3/3.5
就 Phi-3 或 GPT-3 等任何語言模型而言，推論是指根據收到的輸入產生回應或預測的過程。當你向 Phi-3 提供提示或問題時，它會使用經訓練的神經網絡分析訓練資料中的模式和關係，推斷出最有可能且最相關的回應。

**Hugging Face Transformer**
Hugging Face Transformers 是一個功能強大的程式庫，專為自然語言處理（NLP）及其他機器學習工作而設。以下是它的一些主要特點：

1. <strong>預訓練模型</strong>：它提供數以千計的預訓練模型，可用於各種工作，例如文本分類、命名實體識別、問答、摘要、翻譯和文本生成。

2. <strong>框架互通性</strong>：程式庫支援多種深度學習框架，包括 PyTorch、TensorFlow 和 JAX。這讓你可以在一個框架中訓練模型，並在另一個框架中使用。

3. <strong>多模態功能</strong>：除了 NLP，Hugging Face Transformers 亦支援電腦視覺（例如圖像分類、物件偵測）和音訊處理（例如語音識別、音訊分類）等工作。

4. <strong>易於使用</strong>：程式庫提供 API 和工具，方便下載及微調模型，初學者和專家都能輕鬆使用。

5. <strong>社群與資源</strong>：Hugging Face 擁有活躍的社群，以及豐富的文件、教學和指南，協助使用者入門並充分運用程式庫。
[官方文件](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) 或其 [GitHub 儲存庫](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst)。

這是最常用的方法，但同時需要 GPU 加速。畢竟，Vision 和 MoE 等情境需要大量運算；如果沒有經過量化，在 CPU 上運行會非常緩慢。


- 示範：使用 Transformer 呼叫 Phi-3.5-Instruct [按此連結](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- 示範：使用 Transformer 呼叫 Phi-3.5-Vision [按此連結](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- 示範：使用 Transformer 呼叫 Phi-3.5-MoE [按此連結](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 是一個平台，旨在讓你更輕鬆地在自己的電腦上本機執行大型語言模型（LLM）。它支援多種模型，例如 Llama 3.1、Phi 3、Mistral 和 Gemma 2 等。此平台將模型權重、組態和資料整合至單一套件，簡化整個流程，讓使用者更容易自訂並建立自己的模型。Ollama 適用於 macOS、Linux 和 Windows。如果你想在不依賴雲端服務的情況下試用或部署 LLM，這是一個很好的工具。Ollama 是最直接的方法，只需執行以下命令即可。


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 是 Microsoft 提供的離線裝置端執行環境，可完全在你自己的硬件上執行 Phi 等模型——無需 Azure 訂閱、API 金鑰或網絡連線。它會自動選用可用的最佳執行提供者（NPU、GPU 或 CPU），並提供與 OpenAI 相容的端點，因此現有的 `openai`/Azure AI Inference SDK 程式碼只需作最少修改即可連接使用。請參閱 [Foundry Local 文件](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) 以開始使用。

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

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) 是一個跨平台的推論和訓練機器學習加速器。ONNX Runtime for Generative AI（GENAI）是一個功能強大的工具，可協助你在不同平台上高效執行生成式 AI 模型。

## 甚麼是 ONNX Runtime？
ONNX Runtime 是一個開放原始碼專案，可讓機器學習模型進行高效能推論。它支援 Open Neural Network Exchange（ONNX）格式的模型；ONNX 是表示機器學習模型的標準格式。ONNX Runtime 推論可提供更快捷的客戶體驗並降低成本，支援來自 PyTorch 和 TensorFlow/Keras 等深度學習框架，以及 scikit-learn、LightGBM、XGBoost 等傳統機器學習程式庫的模型。ONNX Runtime 兼容不同的硬件、驅動程式和作業系統，並透過在適用情況下運用硬件加速器，以及圖形最佳化和轉換，提供最佳效能。

## 甚麼是生成式 AI？
生成式 AI 是指可根據訓練資料產生新內容（例如文本、圖像或音樂）的 AI 系統。例子包括 GPT-3 等語言模型和 Stable Diffusion 等圖像生成模型。ONNX Runtime for GenAI 程式庫為 ONNX 模型提供生成式 AI 循環，包括使用 ONNX Runtime 進行推論、logits 處理、搜尋和抽樣，以及 KV 快取管理。

## ONNX Runtime for GENAI
ONNX Runtime for GENAI 擴展了 ONNX Runtime 的功能，以支援生成式 AI 模型。以下是一些主要功能：

- <strong>廣泛的平台支援：</strong>適用於多種平台，包括 Windows、Linux、macOS、Android 和 iOS。
- <strong>模型支援：</strong>支援多種熱門的生成式 AI 模型，例如 LLaMA、GPT-Neo、BLOOM 等。
- <strong>效能最佳化：</strong>針對 NVIDIA GPU、AMD GPU 等不同硬件加速器進行最佳化。
- <strong>易於使用：</strong>提供 API，方便整合至應用程式，讓你只需編寫極少程式碼即可生成文本、圖像和其他內容
- 使用者可以呼叫高階 generate() 方法，或在迴圈中逐次執行模型，每次生成一個 token，並可選擇在迴圈中更新生成參數。
- ONNX runtime 亦支援 greedy/beam search 和 TopP、TopK 抽樣，以生成 token 序列，並內置重複懲罰等 logits 處理功能。你亦可以輕鬆加入自訂評分。

## 開始使用
如要開始使用 ONNX Runtime for GENAI，請按照以下步驟操作：

### 安裝 ONNX Runtime：
```Python
pip install onnxruntime
```
### 安裝生成式 AI 擴充功能：
```Python
pip install onnxruntime-genai
```

### 執行模型：以下是 Python 中的一個簡單範例：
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

除了 ONNX Runtime、Ollama 和 Foundry Local 等參考方法外，我們亦可以根據不同製造商提供的模型參考方法，完成量化模型的參考實作。例如，採用 Apple Metal 的 Apple MLX 框架、搭配 NPU 的 Qualcomm QNN、搭配 CPU/GPU 的 Intel OpenVINO 等。你亦可以在 [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst) 找到更多內容


## 更多

我們已了解 Phi-3/3.5 Family 的基礎知識，但要進一步認識 SLM，還需要掌握更多知識。你可以在 Phi-3 Cookbook 找到答案。如要了解更多，請瀏覽 [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->