# 生成式 AI 初學者必讀：小型語言模型簡介
生成式 AI 是人工智慧中令人著迷的領域，著重於建立能夠產生新內容的系統。這些內容涵蓋文字、影像、音樂，甚至完整的虛擬環境。生成式 AI 最令人興奮的應用之一，就是語言模型。

## 什麼是小型語言模型？

小型語言模型 (SLM) 是大型語言模型 (LLM)的縮小版，運用許多 LLM 的架構原則與技術，同時大幅降低所需的運算資源。 

SLM 是一種語言模型，專為生成近似人類撰寫的文字而設計。與 GPT-4 等較大型的模型相比，SLM 更精簡、效率更高，因此非常適合運算資源有限的應用情境。儘管規模較小，SLM 仍能執行各種任務。SLM 通常是透過壓縮或蒸餾 LLM 建構而成，目標是在保留原始模型大部分功能與語言能力的同時，降低模型規模。模型規模縮小會降低整體複雜度，讓 SLM 在記憶體用量與運算需求方面都更有效率。即使經過這些最佳化，SLM 仍能執行各種自然語言處理 (NLP) 任務：

- 文字生成：建立連貫且符合上下文的句子或段落。
- 文字補全：根據指定提示預測並補完句子。
- 翻譯：將文字從一種語言轉換成另一種語言。
- 摘要：將長篇文字濃縮成較短、更易理解的摘要。

不過，與規模較大的模型相比，效能或理解深度可能會有所取捨。 

## 小型語言模型如何運作？
SLM 使用大量文字資料進行訓練。在訓練過程中，模型會學習語言的模式與結構，進而生成文法正確且符合上下文的文字。訓練流程包括：

- 資料蒐集：從各種來源收集大型文字資料集。
- 前處理：清理並整理資料，使其適合用於訓練。
- 訓練：使用機器學習演算法，教導模型如何理解並生成文字。
- 微調：調整模型，以提升其在特定任務上的效能。

SLM 的發展符合日益增加的需求：模型必須能部署在資源受限的環境中，例如行動裝置或邊緣運算平台。在這些環境中，由於完整規模的 LLM 會消耗大量資源，因此可能不切實際。SLM 著重於效率，讓效能與易於使用之間取得平衡，進而擴大模型在各個領域的應用範圍。

![slm](../../../translated_images/zh-TW/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## 學習目標

本課程將介紹 SLM 的相關知識，並結合 Microsoft Phi-3，了解文字內容、視覺與 MoE 的不同情境。

完成本課程後，你應該能夠回答以下問題：

- 什麼是 SLM？
- SLM 和 LLM 有何不同？
- 什麼是 Microsoft Phi-3/3.5 系列？
- 如何使用 Microsoft Phi-3/3.5 系列執行推論？

準備好了嗎？讓我們開始吧。以下 Phi-3/3.5 的比較仍是本課程的
學習目標。 [Foundry Local 文字診斷](#foundry-local-text-diagnostic)
會檢查另一個已快取的 Phi 模型；不會完成視覺或
專家混合模型練習。

## 大型語言模型 (LLM) 與小型語言模型 (SLM)

LLM 和 SLM 都以機率式機器學習的基本原則為基礎，在架構設計、訓練方法、資料生成流程及模型評估技術方面採用相似的方法。不過，有幾個關鍵因素使這兩類模型有所不同。

## 小型語言模型的應用

SLM 有各種應用情境，包括：

- 聊天機器人：以對話方式提供客戶支援並與使用者互動。
- 內容創作：協助作者發想，甚至撰寫完整文章草稿。
- 教育：協助學生完成寫作作業或學習新語言。
- 無障礙應用：為身心障礙者建立工具，例如文字轉語音系統。

<strong>規模</strong>
  
LLM 與 SLM 的主要差異之一在於模型規模。LLM（例如 ChatGPT (GPT-4)）的參數數量估計可達 1.76 兆，而 Mistral 7B 等開放原始碼 SLM 的參數數量則少得多，約為 70 億。這種差異主要來自模型架構與訓練流程的不同。例如，ChatGPT 在編碼器－解碼器架構中採用自注意力機制，而 Mistral 7B 使用滑動視窗注意力，讓僅含解碼器的模型能更有效率地訓練。這些架構差異對模型的複雜度與效能有深遠影響。

<strong>理解能力</strong>

SLM 通常針對特定領域的效能進行最佳化，因此專業性高，但可能較難跨越多個知識領域，提供廣泛的上下文理解能力。相較之下，LLM 致力於更全面地模擬類似人類的智慧。LLM 使用大量且多元的資料集進行訓練，旨在各種領域中展現良好效能，並提供更高的多功能性與適應力。因此，LLM 更適合應用於範圍廣泛的下游任務，例如自然語言處理與程式設計。

<strong>運算</strong>

LLM 的訓練與部署需要大量資源，通常必須仰賴大規模 GPU 叢集等運算基礎架構。例如，從頭開始訓練 ChatGPT 這類模型，可能需要數千個 GPU 長時間運作。相較之下，SLM 的參數數量較少，所需的運算資源也較容易取得。Mistral 7B 等模型可在配備中階 GPU 的本機電腦上訓練與執行，不過訓練仍需要多個 GPU 運作數小時。

<strong>偏誤</strong>

偏誤是 LLM 已知的問題，主要源自訓練資料的性質。這些模型通常依賴網路上原始且公開的資料，而這些資料可能低估或錯誤呈現某些群體、包含錯誤標籤，或反映受方言、地理差異與文法規則影響的語言偏誤。此外，LLM 架構的複雜性可能會在不經意間加劇偏誤；若沒有仔細微調，這些偏誤可能不易察覺。另一方面，SLM 使用範圍較受限、專屬領域的資料集訓練，因此本質上較不容易受到這類偏誤影響，但也無法完全避免。

<strong>推論</strong>

SLM 規模較小，在推論速度方面具有顯著優勢，無須大量平行處理，就能在本機硬體上有效率地產生輸出。相較之下，LLM 由於規模與複雜度較高，通常需要大量平行運算資源，才能達到可接受的推論時間。多位使用者同時使用時，LLM 的回應速度會進一步降低，尤其是在大規模部署時。

總而言之，LLM 與 SLM 雖然同樣以機器學習為基礎，但在模型規模、資源需求、上下文理解能力、易受偏誤影響的程度及推論速度方面，都有顯著差異。這些差異反映出它們分別適用於不同情境：LLM 功能更多元，但資源需求較高；SLM 則能以較低的運算需求，提供更符合特定領域需求的高效率表現。

***注意：本課程將以 Microsoft Phi-3 / 3.5 為例介紹 SLM.***

## Phi-3 / Phi-3.5 系列簡介

Phi-3 / 3.5 系列主要針對文字、視覺與 Agent (MoE) 應用情境：

### Phi-3 / 3.5 Instruct

主要用於文字生成、聊天補全及內容資訊擷取等。

**Phi-3-mini**

這款 3.8B 語言模型曾於 Microsoft Foundry 提供，並透過 Hugging Face 和 Ollama 發佈。Microsoft 託管的版本目前已停止提供；可下載的權重與本機執行環境需要另外確認。Phi-3 模型在重要基準測試中的表現，大幅優於參數數量相同或更多的語言模型 (請參閱下方的基準測試數據；數值越高越好)。Phi-3-mini 的表現勝過規模大兩倍的模型，而 Phi-3-small 與 Phi-3-medium 的表現則優於包括 GPT-3.5 在內的更大型模型。

**Phi-3-small 與 medium**

Phi-3-small 僅有 7B 個參數，卻在各種語言、推理、程式設計及數學基準測試中勝過 GPT-3.5T。

擁有 14B 個參數的 Phi-3-medium 延續了這項趨勢，表現勝過 Gemini 1.0 Pro。

**Phi-3.5-mini**

我們可以將它視為 Phi-3-mini 的升級版。雖然參數數量維持不變，但它提升了多語言支援能力 (支援 20 多種語言：阿拉伯文、中文、捷克文、丹麥文、荷蘭文、英文、芬蘭文、法文、德文、希伯來文、匈牙利文、義大利文、日文、韓文、挪威文、波蘭文、葡萄牙文、俄文、西班牙文、瑞典文、泰文、土耳其文、烏克蘭文) ，並進一步強化了對長上下文的支援。

Phi-3.5-mini 擁有 3.8B 個參數，表現勝過規模相同的語言模型，並可媲美規模大兩倍的模型。

### Phi-3 / 3.5 Vision

我們可以將 Phi-3/3.5 Instruct 模型視為 Phi 的理解能力，而 Vision 則讓 Phi 擁有理解世界的眼睛。


**Phi-3-Vision**

Phi-3-vision 僅有 4.2B 個參數，卻延續了這項趨勢，在一般視覺推理、OCR、表格理解及圖表理解任務中，表現勝過 Claude-3 Haiku 和 Gemini 1.0 Pro V 等更大型模型。


**Phi-3.5-Vision**

Phi-3.5-Vision 也是 Phi-3-Vision 的升級版，新增了多張影像支援。你可以將它視為視覺能力的提升：它不只能辨識圖片，也能辨識影片。

在 OCR、表格理解及圖表理解任務中，Phi-3.5-vision 的表現勝過 Claude-3.5 Sonnet 和 Gemini 1.5 Flash 等更大型模型；在一般視覺知識推理任務中則不相上下。支援多影格輸入，也就是能對多張輸入影像進行推理


### Phi-3.5-MoE

***專家混合模型(MoE)*** 讓模型能以少得多的運算資源進行預訓練，這代表在與密集模型相同的運算預算下，你可以大幅擴大模型或資料集的規模。尤其是 MoE 模型在預訓練期間，應能以快得多的速度達到與相應密集模型相同的品質。

Phi-3.5-MoE 由 16 個 3.8B 專家模組組成。Phi-3.5-MoE 僅啟用 6.6B 個參數，就能在推理、語言理解與數學方面達到與規模大得多的模型相近的水準

我們可以根據不同情境使用 Phi-3/3.5 系列模型。不同於 LLM，你可以將 Phi-3/3.5-mini 或 Phi-3/3.5-Vision 部署在邊緣裝置上。


## 如何使用 Phi-3/3.5 系列模型

我們希望在不同情境中使用 Phi-3/3.5。接下來，我們將根據不同情境使用 Phi-3/3.5。

![phi3](../../../translated_images/zh-TW/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### 透過雲端 API 執行推論

**Microsoft Foundry Models**

> **注意:** GitHub Models 已於 2026 年 7 月底停止服務。 [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 是其直接替代方案。

> **生命週期阻礙 (查核日期：2026 年 12 月 11 日):** Phi-3/3.5 託管服務已從 Microsoft Foundry 停止提供。託管版 Phi-4 的後繼模型將於 **2027 年 1 月 17 日**, 停止服務，因此不符合課程的 **2027 年 6 月 11 日** 審查期限。請勿將其作為可使用六個月的替代方案進行佈建。請參閱 [供應商生命週期審查](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

以下比較呈現的是原始教學情境，而非目前的
部署建議。可下載的權重、本機執行環境及第三方
託管服務有各自的授權與支援政策；Microsoft 託管服務的停止日期
不代表這些項目均已通過認證。

- 示範：比較 Phi-3-mini 與 Phi-3.5-mini 在中文情境中的效果

![phi3](../../../translated_images/zh-TW/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/zh-TW/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

在確認有支援的 Phi 託管方式符合所需學習期間之前，雲端文字、視覺與 MoE 練習仍無法進行。純文字模型
無法取代視覺模型，而密集模型的推論也不能示範
MoE。
《 [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
》提供實作背景資訊，但其中的範例也需要依據上述生命週期
與功能檢查進行確認。


**NVIDIA NIM**

除了雲端式 Microsoft Foundry Models 目錄之外，你也可以使用 [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) 完成相關呼叫。你可以前往 NVIDIA NIM，執行 Phi-3/3.5 系列的 API 呼叫。NVIDIA NIM (NVIDIA 推論微服務) 是一套加速推論微服務，旨在協助開發人員在各種環境中有效率地部署 AI 模型，包括雲端、資料中心與工作站。

以下是 NVIDIA NIM 的一些主要特色：

- **部署簡便:** NIM 只需一個命令即可部署 AI 模型，讓您輕鬆整合至現有工作流程。
- **效能最佳化:** NIM 運用 NVIDIA 預先最佳化的推論引擎，例如 TensorRT 和 TensorRT-LLM，以確保低延遲和高輸送量。
- **可擴充性:** NIM 支援在 Kubernetes 上自動調整規模，能有效處理不同的工作負載。
- **安全性與控制:** 組織可以在自行管理的基礎架構上代管 NIM 微服務，藉此掌控自己的資料和應用程式。
- **標準 API:** NIM 提供業界標準 API，讓您輕鬆建置和整合 AI 應用程式，例如聊天機器人、AI 助理等。

NIM 是 NVIDIA AI Enterprise 的一部分，旨在簡化 AI 模型的部署和營運化，確保模型在 NVIDIA GPU 上有效率地執行。

- 示範：使用 NVIDIA NIM 呼叫 Phi-3.5-Vision-API  [[點選此連結](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### 在本機執行 Phi-3/3.5
對 Phi-3 或 GPT-3 等任何語言模型而言，推論是指根據模型接收到的輸入產生回應或預測的過程。當您向 Phi-3 提供提示或問題時，它會運用訓練過的神經網路分析訓練資料中的模式和關聯性，推斷出最可能且最相關的回應。

**Hugging Face Transformer**
Hugging Face Transformers 是一個功能強大的程式庫，專為自然語言處理 (NLP) 及其他機器學習工作所設計。以下是一些重點：

1. <strong>預訓練模型</strong>: 程式庫提供數千個預訓練模型，可用於各種工作，例如文字分類、命名實體辨識、問答、摘要、翻譯和文字生成。

2. <strong>架構互通性</strong>: 程式庫支援多種深度學習架構，包括 PyTorch、TensorFlow 和 JAX。這讓您能在一種架構中訓練模型，並在另一種架構中使用。

3. <strong>多模態功能</strong>: 除了 NLP 之外，Hugging Face Transformers 也支援電腦視覺工作 (例如影像分類、物件偵測) 以及音訊處理 (例如語音辨識、音訊分類).

4. <strong>易於使用</strong>: 程式庫提供 API 和工具，方便下載和微調模型，無論是初學者或專家都能輕鬆上手。

5. <strong>社群與資源</strong>: Hugging Face 擁有活躍的社群和豐富的文件、教學課程與指南，協助使用者開始使用並充分發揮程式庫的效用。
[官方文件](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) 或其 [GitHub 存放庫](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

這是最常用的方法，但也需要 GPU 加速。畢竟，Vision 和 MoE 等情境需要大量運算；若未經量化，在 CPU 上執行會非常緩慢。


- 示範：使用 Transformer 呼叫 Phi-3.5-Instruct [點選此連結](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- 示範：使用 Transformer 呼叫 Phi-3.5-Vision [點選此連結](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- 示範：使用 Transformer 呼叫 Phi-3.5-MoE [點選此連結](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 是一個旨在讓您更輕鬆地在自己的電腦上執行大型語言模型的平台 (LLM) 。它支援多種模型，例如 Llama 3.1、Phi 3、Mistral 和 Gemma 2 等。此平台將模型權重、設定和資料整合成單一套件，簡化整個流程，讓使用者更容易自訂並建立自己的模型。Ollama 適用於 macOS、Linux 和 Windows。如果您想在不依賴雲端服務的情況下試用或部署 LLM，這是很棒的工具。Ollama 是最直接的方法，只要執行以下命令即可。


```bash

ollama run phi3.5

```

### Foundry Local 文字診斷

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 可在您自己的硬體上執行
推論，不需要雲端訂閱或模型 API 金鑰。
初次安裝、下載模型和下載執行提供者都需要
網路連線和足夠的磁碟空間。 <strong>執行提供者</strong> 是
在 CPU、GPU 或 NPU 上執行模型的執行階段元件。

此選用診斷已使用 CLI **0.14.0** 和快取的 CPU
版本 **`Phi-4-mini-instruct-generic-cpu:5`**. CLI 和 OpenAI SDK 的請求都
傳回了文字。 [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
和 [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
目前為預覽版：其文件說明，可能會在不另行通知的情況下進行重大變更。
**尚未確認六個月的支援期限.** 請將此視為目前的文字
診斷結果，而非本課程的完成內容或雲端實驗的替代方案。

請依照 [Foundry Local 設定指南](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
在您的原生機器上執行以下操作，不要在 Codespaces 或開發
容器內執行。在 CLI 0.14.0 中，檢查現有伺服器和選取的模型：

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

如果沒有伺服器正在執行，請使用 `foundry server start`啟動伺服器。如果選取的
模型尚未快取，請先查看其授權、下載大小和支援的
硬體。下載是獨立且明確的操作：

```shell
foundry model download phi-4-mini
```

模型快取完成後，試著送出一個簡短的請求。這項操作會檢查文字生成，不會檢查模型的
準確度或支援期限：

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

接著，使用已安裝 `openai` 套件的課程 Python 環境。
在存放庫根目錄中，執行 [Python 診斷](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

指令碼會讀取伺服器目前的迴路位址，以及 CLI 所選取的實際模型 ID。
它不會下載模型、啟動伺服器或使用雲端認證。連接埠可能會在不同執行間變更，因此不要複製舊位址。
如果所選模型尚未快取，或伺服器尚未就緒，指令碼會停止並提供
說明。
Foundry Local 在此使用

，而不是雲端 `/v1/chat/completions` 路徑。OpenAI
`/openai/v1/responses` 用戶端介面需要佔位金鑰；它不是 Azure 密鑰。
僅替換端點，無法移植本課程中的 Responses 歷程記錄、嵌入、影像、代管代理程式或
微調練習。此診斷未驗證任何本機 Vision、MoE 或工具執行練習。
ONNX Runtime for GenAI
ONNX Runtime

**是一種跨平台的推論和訓練機器學習加速器。ONNX Runtime for Generative AI**

[GENAI](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) 是一項功能強大的工具，可協助您在各種平台上有效率地執行生成式 AI 模型。 (什麼是 ONNX Runtime？) ONNX Runtime 是一個開放原始碼專案，可讓機器學習模型進行高效能推論。它支援 Open Neural Network Exchange 

## ONNX
格式的模型。此格式是表示機器學習模型的標準。ONNX Runtime 推論可提升客戶體驗並降低成本，支援 PyTorch 和 TensorFlow 等深度學習架構的模型 (以及 scikit-learn、LightGBM、XGBoost 等傳統機器學習程式庫的模型。ONNX Runtime 相容於不同的硬體、驅動程式和作業系統，並透過運用適用的硬體加速器，以及圖形最佳化和轉換，提供最佳效能。) 什麼是生成式 AI？/生成式 AI 是指能根據訓練資料產生新內容（例如文字、影像或音樂）的 AI 系統。範例包括 GPT-3 等語言模型，以及 Stable Diffusion 等影像生成模型。ONNX Runtime for GenAI 程式庫為 ONNX 模型提供生成式 AI 迴圈，包括使用 ONNX Runtime 進行推論、logits 處理、搜尋與取樣，以及 KV 快取管理。

## ONNX Runtime for GENAI
ONNX Runtime for GENAI 擴充了 ONNX Runtime 的功能，以支援生成式 AI 模型。以下是一些主要特色：

## 廣泛的平台支援
可在多種平台上運作，包括 Windows、Linux、macOS、Android 和 iOS。

- **模型支援:** 支援許多熱門的生成式 AI 模型，例如 LLaMA、GPT-Neo、BLOOM 等。
- **效能最佳化:** 包含適用於不同硬體加速器的最佳化，例如 NVIDIA GPU、AMD GPU 等。
- **易於使用:** 提供 API，方便整合至應用程式，讓您只需少量程式碼即可生成文字、影像和其他內容
- **使用者可以呼叫高階的 generate:** 方法，或在迴圈中逐次執行模型，每次生成一個詞元，並可選擇在迴圈中更新生成參數。
- ONNX runtime 也支援貪婪() 束狀搜尋和 TopP、TopK 取樣來生成詞元序列，並內建 logits 處理功能，例如重複懲罰。您也可以輕鬆新增自訂評分。
- 開始使用/若要開始使用 ONNX Runtime for GENAI，您可以按照以下步驟操作：

## 安裝 ONNX Runtime：
安裝生成式 AI 擴充功能：

### 執行模型：以下是簡單的 Python 範例：
```Python
pip install onnxruntime
```
### 示範：使用 ONNX Runtime GenAI 呼叫 Phi-3.5-Vision
```Python
pip install onnxruntime-genai
```

### 其他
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
### 除了 ONNX Runtime、Ollama 和 Foundry Local 參考方法之外，我們也可以依據不同製造商提供的模型參考方法，完成量化模型的參考實作。例如，使用 Apple Metal 的 Apple MLX 架構、搭配 NPU 的 Qualcomm QNN、搭配 CPU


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


**GPU 等。您也可以從**

Phi-3 Cookbook/取得更多內容 [更多](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## 我們已學習 Phi-3

3.5 Family 的基礎知識，但若要進一步了解 SLM，還需要更多知識。您可以在 Phi-3 Cookbook 中找到答案。若想深入了解，請造訪/Phi-3 Cookbook [。](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->