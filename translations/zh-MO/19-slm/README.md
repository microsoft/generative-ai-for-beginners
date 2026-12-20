# 生成式 AI 初學者必讀：小型語言模型簡介
生成式 AI 是人工智能中一個引人入勝的領域，專注於建立能夠生成新內容的系統。這些內容可以包括文字、圖像、音樂，甚至完整的虛擬環境。生成式 AI 最令人振奮的應用之一，就是語言模型。

## 甚麼是小型語言模型？

小型語言模型 (SLM) 是大型語言模型 (LLM)的縮小版本，採用許多 LLM 的架構原則和技術，同時大幅降低運算資源佔用。 

SLM 是一種旨在生成類似人類文字的語言模型。與 GPT-4 等較大型的模型相比，SLM 體積更小、效率更高，因此非常適合運算資源有限的應用場景。儘管規模較小，SLM 仍能執行各種任務。一般而言，SLM 透過壓縮或蒸餾 LLM 建構，目標是保留原始模型大部分的功能和語言能力。縮小模型規模可降低整體複雜度，令 SLM 在記憶體使用量和運算需求方面都更有效率。即使經過這些最佳化，SLM 仍能執行廣泛的自然語言處理 (NLP) 任務：

- 文字生成：建立連貫且符合上下文的句子或段落。
- 文字續寫：根據提供的提示預測並完成句子。
- 翻譯：將文字由一種語言轉換成另一種語言。
- 摘要：將長篇文字濃縮成較短、較易閱讀的摘要。

不過，與較大型的模型相比，效能或理解深度可能會有所取捨。 

## 小型語言模型如何運作？
SLM 以大量文字資料進行訓練。在訓練過程中，模型會學習語言的模式和結構，從而生成語法正確且符合上下文的文字。訓練過程包括：

- 資料收集：從各種來源收集大型文字資料集。
- 預處理：清理和整理資料，使其適合用於訓練。
- 訓練：使用機器學習演算法，教導模型理解和生成文字。
- 微調：調整模型，以提升其在特定任務上的效能。

SLM 的發展符合日益增長的需求：模型需要能夠部署在資源受限的環境中，例如流動裝置或邊緣運算平台；由於資源需求龐大，完整規模的 LLM 在這些環境中可能並不實用。SLM 專注於效率，在效能與易用性之間取得平衡，讓不同領域都能更廣泛地應用。

![slm](../../../translated_images/zh-MO/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## 學習目標

本課程將介紹 SLM 的相關知識，並結合 Microsoft Phi-3，學習文字內容、視覺和 MoE 的不同應用場景。

完成本課程後，你應能回答以下問題：

- 甚麼是 SLM？
- SLM 與 LLM 有甚麼分別？
- 甚麼是 Microsoft Phi-3/3.5 系列？
- 如何使用 Microsoft Phi-3/3.5 系列進行推論？

準備好了嗎？我們開始吧。以下 Phi-3/3.5 的比較內容仍屬於本課程的
學習目標。 [Foundry Local 文字診斷](#foundry-local-text-diagnostic)
會檢查另一個已快取的 Phi 模型；它不會完成視覺或
混合專家練習。

## 大型語言模型 (LLM) 與小型語言模型 (SLM)

LLM 和 SLM 均以機率式機器學習的基本原則為基礎，在架構設計、訓練方法、資料生成程序和模型評估技術方面採用相似的方法。不過，有幾個關鍵因素令這兩類模型有所不同。

## 小型語言模型的應用

SLM 的應用範圍廣泛，包括：

- 聊天機械人：以對話方式提供客戶支援並與使用者互動。
- 內容創作：協助作者構思，甚至草擬完整文章。
- 教育：協助學生完成寫作作業或學習新語言。
- 無障礙：為殘疾人士建立工具，例如文字轉語音系統。

<strong>規模</strong>
  
LLM 和 SLM 的主要分別之一在於模型規模。ChatGPT (GPT-4)等 LLM 據估計可包含 1.76 萬億個參數，而 Mistral 7B 等開源 SLM 的參數則少得多，約為 70 億個。這種差異主要源於模型架構和訓練程序的不同。例如，ChatGPT 在編碼器—解碼器架構中採用自注意力機制，而 Mistral 7B 則使用滑動視窗注意力，讓僅解碼器模型的訓練更有效率。這種架構差異會深刻影響模型的複雜度和效能。

<strong>理解能力</strong>

SLM 通常會針對特定領域的效能進行最佳化，因此專門化程度高，但在多個知識領域提供廣泛上下文理解的能力可能有限。相較之下，LLM 旨在更全面地模擬類似人類的智能。LLM 以大量且多元的資料集進行訓練，設計上能在各種領域表現良好，提供更高的通用性和適應能力。因此，LLM 更適合範圍較廣的下游任務，例如自然語言處理和程式設計。

<strong>運算</strong>

訓練和部署 LLM 都需要大量資源，通常需要龐大的運算基礎設施，包括大規模 GPU 叢集。例如，從零開始訓練 ChatGPT 之類的模型，可能需要數以千計的 GPU 長時間運作。相比之下，SLM 的參數較少，所需運算資源較易取得。Mistral 7B 等模型可在配備中等 GPU 運算能力的本機電腦上訓練和執行，不過訓練仍需多張 GPU 運作數小時。

<strong>偏差</strong>

偏差是 LLM 已知的問題，主要源於訓練資料的性質。這些模型通常依賴互聯網上原始且公開的資料，而這些資料可能低估或錯誤呈現某些群體、引入錯誤標籤，或反映受方言、地區差異和語法規則影響的語言偏差。此外，LLM 架構的複雜性可能會在不經意間加劇偏差，若未仔細微調，問題可能不易察覺。另一方面，SLM 以範圍較窄、特定領域的資料集訓練，因此本身較不容易受到這類偏差影響，但並非完全不受影響。

<strong>推論</strong>

SLM 規模較小，在推論速度方面具有顯著優勢，無需大量平行處理即可在本機硬件上高效生成輸出。相較之下，LLM 由於規模和複雜度較高，通常需要大量平行運算資源，才能達到可接受的推論時間。當多名使用者同時使用時，LLM 的回應速度會進一步減慢，尤其是在大規模部署時。

總括而言，LLM 和 SLM 雖然同樣以機器學習為基礎，但在模型規模、資源需求、上下文理解、受偏差影響的程度以及推論速度方面都有顯著差異。這些差異反映了兩者適用於不同用途：LLM 通用性較高但耗用資源較多，而 SLM 則在特定領域更有效率，運算需求也較低。

***注意：本課程會以 Microsoft Phi-3 / 3.5 為例介紹 SLM.***

## Phi-3 / Phi-3.5 系列簡介

Phi-3 / 3.5 系列主要針對文字、視覺和 Agent (MoE) 應用場景：

### Phi-3 / 3.5 Instruct

主要用於文字生成、聊天續寫、內容資訊擷取等。

**Phi-3-mini**

這款 3.8B 語言模型曾在 Microsoft Foundry 提供，並透過 Hugging Face 和 Ollama 發佈。Microsoft 託管的供應現已退役；可下載權重和本機執行環境需要另行核實。Phi-3 模型在重要基準測試上的表現，大幅超越參數量相同或更多的語言模型 (見下方基準測試數值，數值越高越好)。Phi-3-mini 的表現勝過其兩倍規模的模型，而 Phi-3-small 和 Phi-3-medium 的表現則勝過包括 GPT-3.5 在內的更大型模型。

**Phi-3-small 和 medium**

Phi-3-small 僅有 7B 個參數，卻在各種語言、推理、程式設計和數學基準測試中勝過 GPT-3.5T。

擁有 14B 個參數的 Phi-3-medium 延續了這個趨勢，表現勝過 Gemini 1.0 Pro。

**Phi-3.5-mini**

我們可以將它視為 Phi-3-mini 的升級版本。雖然參數量維持不變，但它提升了多語言支援能力 (支援 20 多種語言：阿拉伯語、中文、捷克語、丹麥語、荷蘭語、英語、芬蘭語、法語、德語、希伯來語、匈牙利語、意大利語、日語、韓語、挪威語、波蘭語、葡萄牙語、俄語、西班牙語、瑞典語、泰語、土耳其語和烏克蘭語) ，並加強了對長上下文的支援。

Phi-3.5-mini 擁有 3.8B 個參數，表現勝過同等規模的語言模型，並媲美規模達其兩倍的模型。

### Phi-3 / 3.5 Vision

我們可以將 Phi-3/3.5 的 Instruct 模型視為 Phi 的理解能力，而 Vision 則讓 Phi 擁有理解世界的眼睛。


**Phi-3-Vision**

Phi-3-vision 僅有 4.2B 個參數，卻延續了這個趨勢，在一般視覺推理、OCR、表格和圖表理解任務中，表現勝過 Claude-3 Haiku 和 Gemini 1.0 Pro V 等更大型模型。


**Phi-3.5-Vision**

Phi-3.5-Vision 也是 Phi-3-Vision 的升級版本，新增多圖像支援。你可以將它視為視覺能力的提升：它不但能看圖片，還能看影片。

在 OCR、表格和圖表理解任務中，Phi-3.5-vision 的表現勝過 Claude-3.5 Sonnet 和 Gemini 1.5 Flash 等更大型模型；在一般視覺知識推理任務中的表現則與它們相若。支援多影格輸入，即可對多張輸入圖像進行推理


### Phi-3.5-MoE

***混合專家(MoE)*** 讓模型能以少得多的運算資源進行預訓練，這表示在與密集模型相同的運算預算下，你可以大幅擴大模型或資料集的規模。具體而言，MoE 模型應能在預訓練期間快得多地達到與相應密集模型相同的品質。

Phi-3.5-MoE 由 16 個 3.8B 專家模組組成。Phi-3.5-MoE 僅有 6.6B 個啟用參數，便能在推理、語言理解和數學方面達到與規模大得多的模型相若的水平。

我們可以根據不同場景使用 Phi-3/3.5 系列模型。與 LLM 不同，你可以將 Phi-3/3.5-mini 或 Phi-3/3.5-Vision 部署在邊緣裝置上。


## 如何使用 Phi-3/3.5 系列模型

我們希望在不同場景中使用 Phi-3/3.5。接下來，我們會根據不同場景使用 Phi-3/3.5。

![phi3](../../../translated_images/zh-MO/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### 透過雲端 API 進行推論

**Microsoft Foundry Models**

> **注意:** GitHub Models 已於 2026 年 7 月底退役。 [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 是其直接替代方案。

> **生命週期阻礙 (於 2026 年 12 月 11 日核實):** Phi-3/3.5 託管服務已從 Microsoft Foundry 退役。託管版 Phi-4 後繼模型的退役日期為 **2027 年 1 月 17 日**, 因此不符合課程的 **2027 年 6 月 11 日** 檢視截止日期。請勿將其配置為為期六個月的替代方案。請參閱 [供應商生命週期檢視](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

以下比較展示的是原有的教學場景，而非目前的
部署建議。可下載權重、本機執行環境和第三方
託管服務各有不同的授權和支援政策；Microsoft 託管服務的退役日期
並不適用於上述任何一項。

- 示範：比較 Phi-3-mini 和 Phi-3.5-mini 在中文場景中的效果

![phi3](../../../translated_images/zh-MO/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/zh-MO/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

在確認有符合所需學習時段的受支援 Phi 託管方案之前，雲端文字、視覺和 MoE 練習仍無法進行。純文字模型
不能取代視覺模型，而密集模型推論也不能示範
MoE。
《 [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
》提供實作背景資料，但其範例亦需要按照上述生命週期
和能力檢查進行核實。


**NVIDIA NIM**

除了以雲端為基礎的 Microsoft Foundry Models 目錄外，你亦可以使用 [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) 完成相關呼叫。你可以前往 NVIDIA NIM，完成 Phi-3/3.5 系列的 API 呼叫。NVIDIA NIM (NVIDIA 推論微服務) 是一套經加速的推論微服務，旨在協助開發人員在不同環境（包括雲端、資料中心和工作站）高效部署 AI 模型。

以下是 NVIDIA NIM 的一些主要功能：

- **易於部署:** NIM 只需一個指令即可部署 AI 模型，方便整合至現有工作流程。
- **效能最佳化:** NIM 利用 NVIDIA 預先最佳化的推論引擎，例如 TensorRT 和 TensorRT-LLM，以確保低延遲和高輸送量。
- **可擴展性:** NIM 支援在 Kubernetes 上自動調整規模，能有效處理不同的工作負載。
- **安全性與控制:** 機構可在自行管理的基礎架構上自行託管 NIM 微服務，從而掌控自己的資料和應用程式。
- **標準 API:** NIM 提供業界標準 API，方便建置和整合聊天機械人、AI 助理等 AI 應用程式。

NIM 是 NVIDIA AI Enterprise 的一部分，旨在簡化 AI 模型的部署和營運，確保模型在 NVIDIA GPU 上高效執行。

- 示範：使用 NVIDIA NIM 呼叫 Phi-3.5-Vision-API  [[按此連結](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### 在本機執行 Phi-3/3.5
推論是指根據輸入內容產生回應或預測的過程，無論是 Phi-3，還是 GPT-3 等其他語言模型皆然。當你向 Phi-3 提供提示或問題時，它會利用經訓練的神經網絡，分析訓練資料中的模式和關聯，推斷出最可能且最相關的回應。

**Hugging Face Transformer**
Hugging Face Transformers 是一個功能強大的程式庫，專為自然語言處理 (NLP) 及其他機器學習工作而設。以下是一些要點：

1. <strong>預訓練模型</strong>: 它提供數以千計的預訓練模型，可用於文字分類、命名實體識別、問答、摘要、翻譯和文字生成等各種工作。

2. <strong>框架互通性</strong>: 此程式庫支援多種深度學習框架，包括 PyTorch、TensorFlow 和 JAX。這讓你可以在一個框架中訓練模型，並在另一個框架中使用。

3. <strong>多模態功能</strong>: 除了 NLP，Hugging Face Transformers 亦支援電腦視覺工作 (例如圖像分類、物件偵測) 以及音訊處理 (例如語音識別、音訊分類).

4. <strong>易於使用</strong>: 此程式庫提供 API 和工具，方便下載及微調模型，無論初學者還是專家都能輕鬆使用。

5. <strong>社群與資源</strong>: Hugging Face 擁有活躍的社群，並提供詳盡的文件、教學課程和指南，協助使用者入門並充分運用此程式庫。
[官方文件](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) 或其 [GitHub 儲存庫](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

這是最常用的方法，但同時需要 GPU 加速。畢竟，Vision 和 MoE 等情境需要大量計算；如果沒有量化，在 CPU 上執行會非常慢。


- 示範：使用 Transformer 呼叫 Phi-3.5-Instruct [按此連結](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- 示範：使用 Transformer 呼叫 Phi-3.5-Vision [按此連結](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- 示範：使用 Transformer 呼叫 Phi-3.5-MoE [按此連結](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 是一個旨在讓你更輕鬆地在自己的電腦上本機執行大型語言模型的平台 (LLM) 。除了其他模型外，它亦支援 Llama 3.1、Phi 3、Mistral 和 Gemma 2 等模型。此平台將模型權重、設定和資料整合至單一套件，簡化整個流程，讓使用者更容易自訂及建立自己的模型。Ollama 適用於 macOS、Linux 和 Windows。如果你想在不依賴雲端服務的情況下試用或部署 LLM，這是一個很好的工具。Ollama 是最直接的方法，只需執行以下指令即可。


```bash

ollama run phi3.5

```

### Foundry Local 文字診斷

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 會在
你自己的硬件上執行推論，無需雲端訂閱或模型 API 金鑰。
首次安裝、下載模型及下載執行提供者均需要
網絡連線和足夠的磁碟空間。 <strong>執行提供者</strong> 是
在 CPU、GPU 或 NPU 上執行模型的執行階段元件。

此可選診斷已使用 CLI **0.14.0** 和已快取的 CPU
版本進行檢查 **`Phi-4-mini-instruct-generic-cpu:5`**. CLI 和 OpenAI SDK 的要求
均傳回文字。 [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
和 [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
均為預覽版：其文件容許在不作通知的情況下進行重大變更。
**尚未核實六個月的支援期.** 請將此視為目前的文字
診斷結果，而非本課程的完成內容或雲端實驗的替代方案。

請按照 [Foundry Local 設定指南](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
在原生電腦上安裝執行階段，不要在 Codespaces 或開發
容器內安裝。在 CLI 0.14.0 中，檢查現有伺服器和已選取的模型：

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

如果沒有伺服器正在執行，請使用 `foundry server start`啟動伺服器。如果已選取的
模型尚未快取，請先查看其授權、下載大小和支援的
硬件。下載是另一項明確操作：

```shell
foundry model download phi-4-mini
```

模型快取完成後，試著發出一個簡短要求。這項操作只會檢查生成能力，並不代表
模型的準確度或支援期限：

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

接下來，使用已安裝 `openai` 套件的課程 Python 環境。
在儲存庫根目錄執行 [Python 診斷程式](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

指令碼會讀取伺服器目前的迴路位址，以及 CLI 實際選取的模型 ID。
它不會下載模型、啟動伺服器，亦不會使用雲端認證資料。連接埠可能會在每次執行時變更，因此不要複製舊的位址。
所選模型尚未快取，或伺服器尚未就緒時，
程式會停止並說明原因。
。

Foundry Local 使用 `/v1/chat/completions` 此處所述的本機方式，而非雲端
`/openai/v1/responses` 方式。佔位金鑰僅供 OpenAI
用戶端介面使用；它並非 Azure 密鑰。僅替換端點並不能移植本課程中的 Responses 歷史記錄、嵌入、圖像、託管代理程式或
微調練習。本診斷並未驗證任何本機視覺、MoE 或工具執行練習。
本診斷未有驗證任何本機視覺、MoE 或工具執行練習。
本診斷未有驗證任何本機視覺、MoE 或工具執行練習。

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) 是一個跨平台的推論和訓練機器學習加速器。ONNX Runtime for Generative AI (GENAI) 是一個功能強大的工具，可協助你在不同平台上高效執行生成式 AI 模型。 

## 甚麼是 ONNX Runtime？
ONNX Runtime 是一個開源專案，可對機器學習模型進行高效能推論。它支援以 Open Neural Network Exchange (ONNX) 格式表示的模型；此格式是表示機器學習模型的標準。ONNX Runtime 推論可提升客戶體驗速度並降低成本，支援來自 PyTorch 和 TensorFlow 等深度學習框架的模型/Keras，以及 scikit-learn、LightGBM、XGBoost 等傳統機器學習程式庫。ONNX Runtime 與不同硬件、驅動程式和作業系統相容，並會在適用的情況下運用硬件加速器，以及圖形最佳化和轉換，以提供最佳效能。

## 甚麼是生成式 AI？
生成式 AI 是指能根據訓練資料生成新內容（例如文字、圖像或音樂）的 AI 系統。GPT-3 等語言模型和 Stable Diffusion 等圖像生成模型便是例子。ONNX Runtime for GenAI 程式庫為 ONNX 模型提供生成式 AI 流程，包括使用 ONNX Runtime 進行推論、logits 處理、搜尋和取樣，以及 KV 快取管理。

## ONNX Runtime for GENAI
ONNX Runtime for GENAI 擴展了 ONNX Runtime 的功能，以支援生成式 AI 模型。以下是一些主要功能：

- **廣泛的平台支援:** 它適用於多種平台，包括 Windows、Linux、macOS、Android 和 iOS。
- **模型支援:** 它支援許多熱門的生成式 AI 模型，例如 LLaMA、GPT-Neo、BLOOM 等。
- **效能最佳化:** 它針對 NVIDIA GPU、AMD GPU 等不同硬件加速器提供最佳化。
- **易於使用:** 它提供 API，方便整合至應用程式，讓你只需編寫極少程式碼，即可生成文字、圖像及其他內容
- 使用者可以呼叫高階的 generate() 方法，或在迴圈中逐次執行模型，每次生成一個 token，並可選擇在迴圈內更新生成參數。
- ONNX Runtime 亦支援貪婪搜尋/beam search、TopP 和 TopK 取樣以生成 token 序列，並內置重複懲罰等 logits 處理功能。你亦可輕鬆加入自訂評分。

## 開始使用
如要開始使用 ONNX Runtime for GENAI，請按照以下步驟操作：

### 安裝 ONNX Runtime：
```Python
pip install onnxruntime
```
### 安裝 Generative AI 擴充功能：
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

除了 ONNX Runtime、Ollama 和 Foundry Local 參考方法外，我們亦可以根據不同廠商提供的模型參考方法，完成量化模型的參考實作。例如，使用 Apple Metal 的 Apple MLX 框架、配備 NPU 的 Qualcomm QNN、使用 CPU 的 Intel OpenVINO/GPU 等。你亦可從 [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## 更多內容

我們已學習 Phi-3/3.5 Family 的基礎知識；如要進一步了解 SLM，還需要掌握更多知識。你可以在 Phi-3 Cookbook 中找到答案。如想了解更多，請瀏覽 [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->