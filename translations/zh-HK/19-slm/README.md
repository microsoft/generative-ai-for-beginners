# 生成式 AI 初學者小型語言模型簡介
生成式 AI 是人工智能中一個引人入勝的領域，專注於建立能夠生成新內容的系統。內容可以包括文字和圖像、音樂，甚至完整的虛擬環境。生成式 AI 最令人興奮的應用之一，就是語言模型。

## 甚麼是小型語言模型？

小型語言模型 (SLM) 是大型語言模型 (LLM)的縮小版本，採用許多 LLM 的架構原則和技術，同時大幅減少所需的運算資源。 

SLM 是一類旨在生成類似人類文字的語言模型。與 GPT-4 等大型模型相比，SLM 體積較小、效率較高，適合運算資源有限的應用。雖然規模較小，但仍可執行多種工作。一般而言，SLM 是透過壓縮或蒸餾 LLM 建構而成，目標是在保留原始模型大部分功能及語言能力的同時，減少模型大小。模型縮小後，整體複雜度亦會降低，令 SLM 在記憶體使用量和運算需求方面都更有效率。即使經過這些最佳化，SLM 仍可執行多種自然語言處理 (NLP) 工作：

- 文字生成：建立連貫且切合語境的句子或段落。
- 文字補全：根據給定提示預測並補全句子。
- 翻譯：將文字由一種語言轉換成另一種語言。
- 摘要：將長篇文字濃縮成較短、更易理解的摘要。

不過，與較大型模型相比，效能或理解深度可能有所取捨。 

## 小型語言模型如何運作？
SLM 使用大量文字資料進行訓練。在訓練期間，模型會學習語言的模式和結構，從而生成文法正確且符合語境的文字。訓練過程包括：

- 資料收集：從不同來源收集大型文字資料集。
- 預處理：清理和整理資料，令其適合用於訓練。
- 訓練：使用機器學習演算法，教導模型理解和生成文字。
- 微調：調整模型，以提升其在特定工作上的效能。

SLM 的發展符合市場對可在資源受限環境中部署的模型日益增加的需求，例如流動裝置或邊緣運算平台。在這些環境中，由於 LLM 對資源的需求龐大，部署完整規模的 LLM 可能並不切實可行。SLM 著重效率，在效能與易用性之間取得平衡，令其能更廣泛地應用於不同領域。

![slm](../../../translated_images/zh-HK/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## 學習目標

在本課中，我們希望介紹 SLM 的相關知識，並結合 Microsoft Phi-3，學習文字內容、視覺和 MoE 的不同應用情境。

完成本課後，你應該能夠回答以下問題：

- 甚麼是 SLM？
- SLM 與 LLM 有甚麼分別？
- 甚麼是 Microsoft Phi-3/3.5 系列？
- 如何使用 Microsoft Phi-3/3.5 系列執行推論？

準備好了嗎？我們開始吧。以下的 Phi-3/3.5 比較仍然是本課的
學習目標。 [Foundry Local 文字診斷](#foundry-local-text-diagnostic)
會檢查另一個已快取的 Phi 模型；它不會完成視覺或
混合專家練習。

## 大型語言模型 (LLM) 與小型語言模型 (SLM)

LLM 和 SLM 都以機率機器學習的基本原則為基礎，在架構設計、訓練方法、資料生成流程和模型評估技術方面採用相近的方法。不過，有幾個關鍵因素令這兩類模型有所不同。

## 小型語言模型的應用

SLM 有廣泛的應用，包括：

- 聊天機械人：提供客戶支援，並以對話方式與用戶互動。
- 內容創作：協助作者構思，甚至撰寫完整文章。
- 教育：協助學生完成寫作作業或學習新語言。
- 無障礙服務：為殘疾人士建立工具，例如文字轉語音系統。

<strong>規模</strong>
  
LLM 和 SLM 的主要分別之一，在於模型規模。ChatGPT 等 LLM (GPT-4)估計可包含 1.76 萬億個參數，而 Mistral 7B 等開源 SLM 的參數則大幅減少，約為 70 億個。這種差異主要源於模型架構和訓練流程各有不同。例如，ChatGPT 在編碼器－解碼器架構中採用自注意力機制，而 Mistral 7B 則使用滑動視窗注意力，令其在純解碼器模型中能更有效率地訓練。這種架構差異對模型的複雜度和效能有深遠影響。

<strong>理解能力</strong>

SLM 通常針對特定領域的效能進行最佳化，因此具有高度專業性，但在跨多個知識領域提供廣泛語境理解方面可能有所限制。相比之下，LLM 致力於更全面地模擬人類智能。LLM 以大量且多元的資料集訓練，旨在不同領域都有良好表現，提供更高的通用性和適應能力。因此，LLM 更適合用於範圍較廣的下游工作，例如自然語言處理和程式設計。

<strong>運算</strong>

LLM 的訓練和部署都需要大量資源，通常需要大型 GPU 叢集等運算基礎設施。例如，從零開始訓練 ChatGPT 這類模型，可能需要數以千計的 GPU 長時間運作。相比之下，SLM 的參數數量較少，所需的運算資源亦較容易取得。Mistral 7B 等模型可在配備中等 GPU 運算能力的本機電腦上訓練和執行，不過訓練仍需多張 GPU 運作數小時。

<strong>偏見</strong>

偏見是 LLM 的已知問題，主要源於訓練資料的特性。這些模型往往依賴互聯網上未經整理、可公開取得的資料，而這些資料可能對某些群體代表不足或失實，包含錯誤標籤，或反映受方言、地域差異和文法規則影響的語言偏見。此外，若沒有仔細微調，LLM 架構的複雜性可能會無意間加劇偏見，且不易察覺。另一方面，SLM 使用範圍較受限制、特定領域的資料集訓練，因此先天較不容易受到這類偏見影響，但並非完全不受影響。

<strong>推論</strong>

SLM 的規模較小，因此在推論速度方面有顯著優勢，能夠在本機硬件上有效率地生成輸出，而無需大量平行處理。相比之下，LLM 由於規模和複雜度較高，往往需要大量平行運算資源，才能達到可接受的推論時間。多名用戶同時使用，亦會進一步拖慢 LLM 的回應速度，尤其是在大規模部署時。

總括而言，雖然 LLM 和 SLM 都以機器學習為基礎，但在模型規模、資源需求、語境理解、受偏見影響的程度和推論速度方面有明顯差異。這些分別反映出兩者適合不同的應用情境：LLM 通用性較高但耗用資源較多；SLM 則更適合特定領域，並能以較低運算需求提供高效率。

***注意：本課會以 Microsoft Phi-3 / 3.5 為例介紹 SLM.***

## 介紹 Phi-3 / Phi-3.5 系列

Phi-3 / 3.5 系列主要針對文字、視覺和 Agent (MoE) 應用情境：

### Phi-3 / 3.5 Instruct

主要用於文字生成、聊天補全和內容資訊擷取等。

**Phi-3-mini**

這款 3.8B 語言模型曾於 Microsoft Foundry 提供，並透過 Hugging Face 和 Ollama 發佈。Microsoft 託管的版本現已退役；可下載的權重和本機執行環境需要另行確認。Phi-3 模型在多項重要基準測試中的表現，大幅超越參數量相同或更多的語言模型 (以下列出基準測試數值，數值越高越好)。Phi-3-mini 的表現勝過規模大一倍的模型，而 Phi-3-small 和 Phi-3-medium 的表現亦勝過包括 GPT-3.5 在內的更大型模型。

**Phi-3-small 和 medium**

Phi-3-small 只有 7B 個參數，卻在多項語言、推理、程式編寫和數學基準測試中勝過 GPT-3.5T。

有 14B 個參數的 Phi-3-medium 延續這個趨勢，表現勝過 Gemini 1.0 Pro。

**Phi-3.5-mini**

我們可以將它視為 Phi-3-mini 的升級版。雖然參數數量維持不變，但它提升了支援多種語言的能力 (支援 20 多種語言：阿拉伯文、中文、捷克文、丹麥文、荷蘭文、英文、芬蘭文、法文、德文、希伯來文、匈牙利文、意大利文、日文、韓文、挪威文、波蘭文、葡萄牙文、俄文、西班牙文、瑞典文、泰文、土耳其文、烏克蘭文) ，並加強對長篇語境的支援。

只有 3.8B 個參數的 Phi-3.5-mini，表現勝過同等規模的語言模型，並可媲美規模大一倍的模型。

### Phi-3 / 3.5 Vision

我們可以將 Phi-3/3.5 的 Instruct 模型視為 Phi 的理解能力，而 Vision 則賦予 Phi 眼睛，讓它能理解世界。


**Phi-3-Vision**

只有 4.2B 個參數的 Phi-3-vision 延續這個趨勢，在一般視覺推理、OCR、表格和圖表理解工作方面，表現勝過 Claude-3 Haiku 和 Gemini 1.0 Pro V 等更大型模型。


**Phi-3.5-Vision**

Phi-3.5-Vision 也是 Phi-3-Vision 的升級版，新增多圖像支援。你可以將它視為視覺能力的提升：不但能看圖片，也能看影片。

在 OCR、表格和圖表理解工作方面，Phi-3.5-vision 的表現勝過 Claude-3.5 Sonnet 和 Gemini 1.5 Flash 等更大型模型；在一般視覺知識推理工作方面，則與它們相若。支援多影格輸入，即可對多張輸入圖像進行推理


### Phi-3.5-MoE

***混合專家(MoE)*** 可讓模型以大幅較少的運算資源進行預訓練，這表示你可以在與密集模型相同的運算預算下，大幅增加模型或資料集的規模。尤其是 MoE 模型在預訓練期間，應能以快得多的速度達到與相應密集模型相同的品質。

Phi-3.5-MoE 由 16 個 3.8B 專家模組組成。Phi-3.5-MoE 只有 6.6B 個啟用參數，卻能在推理、語言理解和數學方面達到與大得多的模型相若的水平

我們可以根據不同情境使用 Phi-3/3.5 系列模型。與 LLM 不同，你可以在邊緣裝置上部署 Phi-3/3.5-mini 或 Phi-3/3.5-Vision。


## 如何使用 Phi-3/3.5 系列模型

我們希望在不同情境中使用 Phi-3/3.5。接下來，我們會根據不同情境使用 Phi-3/3.5。

![phi3](../../../translated_images/zh-HK/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### 透過雲端 API 執行推論

**Microsoft Foundry Models**

> **注意:** GitHub Models 已於 2026 年 7 月底退役。 [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 是其直接替代方案。

> **生命週期限制 (於 2026 年 12 月 11 日確認):** Phi-3/3.5 的託管版本已從 Microsoft Foundry 退役。託管的 Phi-4 後繼版本將於 **2027 年 1 月 17 日**, 退役，因此不符合課程的 **2027 年 6 月 11 日** 審核期限。請勿將其部署為可用六個月的替代方案。請參閱 [供應商生命週期審查](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

以下比較展示的是原有的教學情境，而非現時的
部署建議。可下載的權重、本機執行環境和第三方
託管服務各有不同的授權和支援政策；Microsoft 託管版本的退役日期
並不適用於當中的任何一項。

- 示範：比較 Phi-3-mini 和 Phi-3.5-mini 在中文情境中的效果

![phi3](../../../translated_images/zh-HK/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/zh-HK/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

雲端文字、視覺和 MoE 練習仍然受阻，直至確認有受支援的 Phi
託管途徑可涵蓋所需的學習時段為止。純文字模型
不能取代視覺模型，而密集模型推論亦不能展示
MoE。 [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
提供實作背景資料，但其中的範例亦須通過上述生命週期
和功能檢查。


**NVIDIA NIM**

除了雲端 Microsoft Foundry Models 目錄之外，你亦可以使用 [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) 完成相關呼叫。你可以透過 NVIDIA NIM 完成 Phi-3/3.5 系列的 API 呼叫。NVIDIA NIM (NVIDIA 推論微服務) 是一套加速推論微服務，旨在協助開發人員在不同環境中有效率地部署 AI 模型，包括雲端、資料中心和工作站。

以下是 NVIDIA NIM 的一些主要功能：

- **部署簡便:** NIM 只需一個命令即可部署 AI 模型，讓你輕鬆將其整合至現有工作流程。
- **效能最佳化:** 它採用 NVIDIA 預先最佳化的推論引擎，例如 TensorRT 和 TensorRT-LLM，確保低延遲和高吞吐量。
- **可擴展性:** NIM 支援在 Kubernetes 上自動擴展，能有效處理不同的工作負載。
- **安全性和控制:** 機構可在自行管理的基礎架構上自行託管 NIM 微服務，從而保有對其資料和應用程式的控制權。
- **標準 API:** NIM 提供業界標準的 API，讓你輕鬆建立和整合聊天機械人、AI 助理等 AI 應用程式。

NIM 是 NVIDIA AI Enterprise 的一部分，旨在簡化 AI 模型的部署和營運，確保模型在 NVIDIA GPU 上高效執行。

- 示範：使用 NVIDIA NIM 呼叫 Phi-3.5-Vision-API  [[按此連結](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### 執行 Phi-3/3.5 本機版
推論是指根據輸入內容產生回應或預測的過程，適用於 Phi-3 或任何語言模型，例如 GPT-3。當你向 Phi-3 提供提示或問題時，它會使用經訓練的神經網絡，分析訓練資料中的模式和關係，推斷出最有可能且最相關的回應。

**Hugging Face Transformers**
Hugging Face Transformers 是一個功能強大的程式庫，專為自然語言處理 (NLP) 及其他機器學習工作而設。以下是一些主要特點：

1. <strong>預訓練模型</strong>: 它提供數以千計的預訓練模型，可用於文字分類、命名實體識別、問答、摘要、翻譯和文字生成等不同工作。

2. <strong>框架互通性</strong>: 此程式庫支援多種深度學習框架，包括 PyTorch、TensorFlow 和 JAX。這讓你可以在一個框架中訓練模型，並在另一個框架中使用。

3. <strong>多模態功能</strong>: 除了 NLP 之外，Hugging Face Transformers 亦支援電腦視覺工作 (例如圖像分類、物件偵測) 以及音訊處理 (例如語音識別、音訊分類).

4. <strong>易於使用</strong>: 此程式庫提供 API 和工具，方便下載和微調模型，無論初學者還是專家都能輕鬆使用。

5. <strong>社群和資源</strong>: Hugging Face 擁有活躍的社群，以及詳盡的文件、教學和指南，協助使用者入門並充分運用此程式庫。
[官方文件](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) 或其 [GitHub 儲存庫](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

這是最常用的方法，但亦需要 GPU 加速。畢竟，Vision 和 MoE 等情境需要大量計算；如果沒有量化，在 CPU 上執行會非常緩慢。


- 示範：使用 Transformer 呼叫 Phi-3.5-Instruct [按此連結](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- 示範：使用 Transformer 呼叫 Phi-3.5-Vision [按此連結](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- 示範：使用 Transformer 呼叫 Phi-3.5-MoE [按此連結](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 是一個旨在讓你更輕鬆地在自己的電腦上執行大型語言模型的平台 (LLM) 。它支援多種模型，例如 Llama 3.1、Phi 3、Mistral 和 Gemma 2 等。此平台將模型權重、設定和資料整合成單一套件，簡化整個流程，讓使用者更容易自訂和建立自己的模型。Ollama 適用於 macOS、Linux 和 Windows。如果你想在不依賴雲端服務的情況下試用或部署 LLM，Ollama 是個很好的工具。Ollama 是最直接的方法，只需執行以下命令即可。


```bash

ollama run phi3.5

```

### Foundry Local 文字診斷

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 會在
你自己的硬件上執行推論，無需雲端訂閱或模型 API 金鑰。
初次安裝、下載模型和下載執行提供者均需要
網絡連線和足夠的磁碟空間。 <strong>執行提供者</strong> 是
在 CPU、GPU 或 NPU 上執行模型的執行階段元件。

此可選診斷已使用 CLI **0.14.0** 及快取中的 CPU
版本 **`Phi-4-mini-instruct-generic-cpu:5`**. 進行檢查。CLI 和 OpenAI SDK 要求均
傳回了文字。 [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
和 [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
目前均為預覽版：其文件容許在不作通知的情況下作出破壞性變更。
**尚未核實六個月的支援期限.** 請將此視為目前的文字
診斷，而非本課程的完成步驟或雲端實驗的替代方案。

請使用 [Foundry Local 設定指南](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
在原生電腦上執行以下操作，不要在 Codespaces 或開發
容器內執行。在 CLI 0.14.0 中，檢查現有伺服器和所選模型：

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

如果沒有伺服器正在執行，請使用 `foundry server start`啟動伺服器。如果所選
模型尚未快取，請先查看其授權、下載大小和支援的
硬件。下載是獨立且明確的操作：

```shell
foundry model download phi-4-mini
```

模型快取完成後，試著發出一個簡短的要求。這可檢查文字生成，但不能檢查
模型的準確度或支援期限：

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

接着，在課程的 Python 環境中使用已安裝 `openai` 套件的環境。
在儲存庫根目錄執行 [Python 診斷](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

指令碼會讀取伺服器目前的迴路位址，以及 CLI 所選的實際模型 ID。
它不會下載模型、啟動伺服器或使用雲端認證。埠號可能會在不同次執行之間變更，因此不要複製舊位址。
如果所選模型尚未快取，或伺服器尚未就緒，指令碼會停止並提供
說明。
Foundry Local 在此使用

，而非雲端 `/v1/chat/completions` 途徑。OpenAI
`/openai/v1/responses` 用戶端介面要求使用佔位金鑰；它並非 Azure 密碼。單靠替換端點
無法移植課程中的 Responses 對話記錄、嵌入向量、圖像、託管代理或
微調練習。此診斷並未驗證任何本機視覺、MoE 或工具執行練習。
ONNX Runtime for GenAI
ONNX Runtime

**是一款跨平台的推論和訓練機器學習加速器。ONNX Runtime for Generative AI**

[GENAI](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) 是一款功能強大的工具，可協助你在不同平台上高效執行生成式 AI 模型。 (什麼是 ONNX Runtime？) ONNX Runtime 是一個開源專案，可讓機器學習模型進行高效能推論。它支援以 Open Neural Network Exchange 

## ONNX
格式表示的模型；這是表示機器學習模型的標準格式。ONNX Runtime 推論可提升客戶體驗速度並降低成本，支援來自 PyTorch 和 TensorFlow 等深度學習框架的模型， (Keras，以及 scikit-learn、LightGBM、XGBoost 等傳統機器學習程式庫。ONNX Runtime 與不同硬件、驅動程式和作業系統相容，並會在適用情況下運用硬件加速器，以及圖形最佳化和轉換，提供最佳效能。) 甚麼是生成式 AI？/生成式 AI 是指能根據訓練資料產生新內容（例如文字、圖像或音樂）的 AI 系統。例子包括 GPT-3 等語言模型，以及 Stable Diffusion 等圖像生成模型。ONNX Runtime for GenAI 程式庫為 ONNX 模型提供生成式 AI 迴圈，包括使用 ONNX Runtime 進行推論、logits 處理、搜尋和抽樣，以及 KV 快取管理。

## ONNX Runtime for GENAI
ONNX Runtime for GENAI 擴展了 ONNX Runtime 的功能，支援生成式 AI 模型。以下是一些主要功能：

## 廣泛的平台支援
它適用於多種平台，包括 Windows、Linux、macOS、Android 和 iOS。

- **模型支援:** 它支援許多熱門生成式 AI 模型，例如 LLaMA、GPT-Neo、BLOOM 等。
- **效能最佳化:** 它針對不同硬件加速器進行最佳化，例如 NVIDIA GPU、AMD GPU 等2。
- **易於使用:** 它提供 API，方便整合至應用程式，讓你只需編寫少量程式碼，便能生成文字、圖像和其他內容
- **使用者可以呼叫高階 generate:** 方法，或在迴圈中逐次執行模型，每次生成一個 token，並可選擇在迴圈內更新生成參數。
- ONNX Runtime 亦支援貪婪() 搜尋、Beam Search，以及 TopP 和 TopK 抽樣以生成 token 序列，並內置重複懲罰等 logits 處理功能。你亦可以輕鬆加入自訂評分。
- 快速入門/如要開始使用 ONNX Runtime for GENAI，可以按照以下步驟操作：

## 安裝 ONNX Runtime：
安裝生成式 AI 擴充套件：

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
### 除了 ONNX Runtime、Ollama 和 Foundry Local 參考方法外，我們亦可根據不同製造商提供的模型參考方法，完成量化模型的參考實作。例如採用 Apple Metal 的 Apple MLX 框架、搭配 NPU 的 Qualcomm QNN、搭配 CPU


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


**GPU 等。你亦可從**

Phi-3 Cookbook/取得更多內容 [更多](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## 我們已學習 Phi-3

3.5 系列的基礎知識，但要進一步了解 SLM，還需要掌握更多知識。你可以在 Phi-3 Cookbook 中找到答案。如想了解更多，請瀏覽/Phi-3 Cookbook [。](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->