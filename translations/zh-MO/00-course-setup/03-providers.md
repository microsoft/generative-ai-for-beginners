# 選擇及設定 LLM 服務供應商 🔑

作業 <strong>可以</strong> 亦可設定為使用一個或多個大型語言模型 (LLM) 透過 OpenAI、Azure 或 Hugging Face 等受支援的服務供應商部署。這些供應商會提供一個 _代管端點_ (API) 讓我們可使用正確的憑證以程式方式存取 (API 金鑰或權杖)。在本課程中，我們會討論以下服務供應商：

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) 提供多款模型，包括核心 GPT 系列。
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) 專注於企業級應用的 OpenAI 模型
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 提供 OpenAI、Meta、Mistral、Cohere、Microsoft 等公司的模型，並按端點支援情況使用 Microsoft Entra ID 或資源 API 金鑰驗證
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) 提供開源模型及推理伺服器
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 或 [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 在首次下載模型後進行裝置端推理，並須另行檢查模型/執行環境支援情況

<strong>你需要使用自己的帳戶完成這些練習</strong>. 作業並非必做，因此你可按個人興趣選擇設定一個、全部或不設定任何服務供應商。註冊指引如下：

| 註冊 | 費用 | API 金鑰 | 互動平台 | 備註 |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [價格](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [以專案為基礎](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [無程式碼、網頁](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | 提供多款模型 |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [價格](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK 快速入門](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio 快速入門](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [須預先申請存取權](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [價格](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [專案設定](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry 互動平台](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | 須有 Azure 訂閱；請查閱模型/工具費用、試用資格及配額 |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [價格](https://huggingface.co/pricing) | [存取權杖](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat 提供的模型有限](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | 在你的裝置上執行；須預留硬件/及儲存空間 | 無須 | [本機 CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | 預覽版；下載後可離線推理，但不等同雲端 API |
| | | | | |

請按照以下指示 _設定_ 此儲存庫，以便配合不同的服務供應商使用。需要指定服務供應商的作業，其檔案名稱會包含以下其中一個標籤：

- `aoai` - 需要 Azure OpenAI 端點及金鑰
- `oai` - 需要 OpenAI 端點及金鑰
- `hf` - 需要 Hugging Face 權杖
- `githubmodels` - 舊版檔名前綴；這些範例使用 Microsoft Foundry Models。大部分範例需要金鑰；獨立的 Lesson 06 Python 配方指令碼亦支援 Entra ID。

你可設定一個、不設定任何或設定全部服務供應商。相關作業只會在缺少憑證時顯示錯誤。

## 模型生命週期檢視

部署前，請確認所選模型在你所需的期間內會繼續提供服務。 <strong>棄用</strong> 可能會令新學員無法部署模型，即使現有部署仍可正常運作； <strong>退役</strong> 則會停止推理。本次檢視於 **2026 年 12 月 11 日** 進行，所涵蓋的學習期間截至 **2027 年 6 月 11 日**.

以下選項根據目前已發布的資料，並不保證服務供應商不會發布新公告。Azure 與 OpenAI 直連服務的時間表並不相同。請確認確切的模型 <strong>版本</strong>, 託管服務、區域及部署類型 (即 Azure 提供模型服務及收費的方式)而不要單憑模型名稱作判斷。

| 範例路徑 | 選項或現有限制 | 檢視結果 |
| --- | --- | --- |
| Azure/Foundry 文字、Responses API | `gpt-6-luna`，版本 `2026-09-22` | **符合一般政策的生命週期期間；有限範圍內的即時文字測試已通過.** 其經核實的正式推出日期為 **2026 年 9 月 22 日** 加上 Azure 的十二個月政策後，得出 **按政策推算的棄用界限：2027 年 9 月 22 日**. 此外，排定的退役日期為 **2028 年 3 月 11 日**, 時間表及 Models API 均已確認此日期。兩個日期均晚於本次檢視的截止日期；生命週期日期並不能驗證整個實驗課程。請參閱下方的冒煙測試範圍。 |
| 溫度參數練習，Lessons 04/06 | `gpt-6-luna` 透過 Chat Completions | 設定 `reasoning_effort="none"` 並使用 `max_completion_tokens`。取樣控制仍是練習的一部分；這並非適用於所有推理模型的通用規則。 |
| OpenAI 直連文字、Responses API | `gpt-6-luna` | 目前仍有效，已檢查的時間表中沒有公布關閉日期；但這一點本身 <strong>並不能證明未來六個月不會棄用</strong>. OpenAI 直連服務 `gpt-5-mini` 將於 **2026 年 12 月 11 日**, 關閉，與 Azure 的時間表不同。 |
| Azure 嵌入模型，包括 Lesson 20 | `text-embedding-3-small`，版本 `1` | 目前為正式推出；排定退役日期為 **2028 年 2 月 9 日** 對於在符合資格期間部署的訂閱，此日期足以涵蓋推理使用期間。 **在整個學習期間內，是否仍向新訂閱提供服務尚未核實.** 延後退役日期並不代表延長新客戶的存取權。文件及查詢須使用同一個部署及相符的維度；更換模型時，須重建所有已儲存的向量及索引。 |
| 圖像生成，Lesson 09 | Python/TypeScript： `gpt-image-2.5-flare` 透過 v1 Images API | **不符合嚴格生命週期期間的要求；只可離線遷移.** Azure 的時間表列出版本 `2026-09-09` 及退役日期 **2027 年 9 月 9 日**, 而 API 參考資料列出快照版本 `2026-09-08`；兩者不可互換。在已檢查資源的區域目錄中找不到 Flare 項目。OpenAI 直連服務列出快照版本 `gpt-image-2.5-flare-2026-09-08` 但沒有公布關閉日期；不過，圖像模型的最低退役通知期只有三個月。.NET SDK 路徑尚未核實。 |
| SFT 訓練，Lesson 18 | 現有 `gpt-4.1-mini` 練習 | **不符合要求.** OpenAI 直連服務的自助式微調將於 **2026 年 12 月 15 日**. Azure 列出的訓練退役日期不早於 **2027 年 4 月 14 日** (現有客戶) 及微調部署退役日期為 **2027 年 10 月 14 日**; 這些是不同的保證。只支援推理的模型不能取代 SFT。 |
| Mistral 生成，Lesson 20 | 現有的 Mistral Small/及 Large 練習 | **不符合要求.** `mistral-small-2503` 已棄用，並將於 **2027 年 2 月 15 日**. `Mistral-Large-3` 為預覽版，尚未公布退役日期。建議的 Small 替代方案使用受管理的運算資源，並非已核實可直接替換的方案。 |
| Meta 託管推理，Lesson 21 | 現有的 Llama 3.3/及 4 項優惠 | **不符合要求.** 這些託管服務優惠將於 **2027 年 2 月 3 日**. 退役。改用其他發行商的模型會改變本課程的目標。 |
| 其他託管目錄範例 | Phi-4 系列；Cohere v3 嵌入模型 | **不適用於此期間的替代方案.** 託管 Phi-4 服務將於 **2027 年 1 月 17 日**; 退役；Cohere v3 嵌入模型服務將於 **2027 年 2 月 15 日**. 退役。這些日期不適用於已下載至本機的權重。 |
| 已下載的模型/分詞器，Lesson 19 及 Lesson 20 的本機部分/21 | 本機權重及分詞器檔案 | 託管服務的退役並不會 <strong>令</strong> 這些已下載項目退役。請另行核實授權、硬件及本機執行環境；本頁並未認證這些項目會持續提供下載。 |
| Foundry Local，Lesson 19 診斷 | CLI `0.14.0`，已快取 `Phi-4-mini-instruct-generic-cpu:5` | CLI 及 OpenAI SDK 文字請求均傳回非空回應。 **仍未批准六個月的支援期:** CLI/REST API 為預覽版，其文件允許在不另行通知的情況下作出破壞性變更。這只證明目前的文字處理路徑可用，並非生命週期保證，也未有驗證整個課程。 |

作比較之用，Azure `gpt-5-mini` 版本 `2025-08-07` 目前為正式推出，並已排定推理退役日期
退役日期 **2027 年 7 月 13 日**. 該日期晚於截止日期，
但未能確定新客戶何時開始無法使用。OpenAI 直連服務
已公布棄用 `gpt-5-mini` / `gpt-5-mini-2025-08-07` 的日期為 **2026 年 6 月 11 日**
，並列出關閉日期為 **2026 年 12 月 11 日**. 兩者的時間表不能互相取代。OpenAI 目前仍有效的通用模型有最少六個月的
退役通知期，但可能因合規
例外情況而有所不同；這並不保證/不會公布棄用消息。
最初的唯讀檢查未發現任何模型部署。經另行批准後，

使用臨時部署進行的有限範圍即時測試中，7 項文字請求及 4 項嵌入請求均已通過
**Azure** 及
部署完成。 `gpt-6-luna` 冒煙測試 `text-embedding-3-small` 是 **對特定行為進行的小規模、限時測試，並非完整執行整個課程。兩個** 臨時部署均於測試後刪除。
這些測試涵蓋不需金鑰的 Lesson 06 配方、部分 Lesson 04
輔助程式、Lesson 08 嵌入比較，以及小規模的聊天

函數 API 探測。
這些測試/並未
驗證範例中的所有路徑、整本筆記簿、TypeScript **範例或整個課程。筆記簿輔助程式測試使用的是測試執行程式提供的 Entra ID 用戶端，而非以金鑰為基礎的設定儲存格。以金鑰為基礎的設定** 在停用 API 金鑰的資源上仍不相容，除非另行調整。分享
結果時，請勿公開真實帳戶、資源及端點的詳細資料。
請一併參閱
Foundry 退役時間表
生命週期政策
以及

OpenAI 直連服務的棄用公告 [。Azure 的標準政策會在 12 個月時開始棄用，並於 18 個月時退役，但有發行商特定的例外情況。請勿根據模型版本字串推算確切的棄用日期，也不要假設延後退役日期會延長新客戶的存取權。](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [至於 Azure Luna，](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)官方正式推出公告 [確認](https://developers.openai.com/api/docs/deprecations) 2026 年 9 月 22 日

此日期獨立於版本字串。加上政策規定的十二個月後，得出 [2027 年 9 月 22 日](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) 這是按政策推算的界限，並非另行公布的特定模型棄用日期。請將排定的退役日期 **2028 年 3 月 11 日** 另行處理，不要重新推算。一般政策承諾足以作為本次檢視的規劃依據；但不代表不存在區域容量限制或因安全理由而提早退役的例外情況。 **Azure 對現有客戶的定義以**. 訂閱及確切模型版本 **為準：該訂閱必須曾在相關版本退役前部署該版本。同一租戶中的新訂閱不會自動獲得存取權。這對嵌入模型尤其重要：在目前符合資格的版本退役前部署，可確保持續使用至排定的退役日期；但無法確定未來學員的新訂閱何時首次可以部署該版本。** 檢查你的部署

檢視 **及各個 SKU 的** 內容

• <strong>中的</strong>: Models API `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` 。完整生命週期政策的 API 對照表 `deprecationDate` 明確定義 [為正式推出、](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst)為已棄用但仍向現有客戶提供服務，而 [為已退役。請一併查看狀態及日期：](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) 代表推理退役界限，並非新客戶開始無法部署的日期。請與最新時間表對照，並分辨已公布日期、按政策推算的界限及尚未確定的日期。 `GenerallyAvailable` 檢查請求 `Deprecating` 確認 `Deprecated` 支援 Responses `deprecation.inference` 推理及取樣參數
• **，並參閱**: GPT-6 遷移指引 [。我們的短小範例設有 token 上限，並停用推理功能，讓有限的預算足以產生可見文字。請勿以](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [取代](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)試用小型範例 [在執行整個課程前，請先在自己的部署中測試具代表性的提示、函數呼叫、嵌入及圖像輸出。本機語法或模擬請求測試無法證明服務可用、答案質素或成本。](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra)GPT-6 Luna 模型卡 `max_tokens` 將其描述為具成本效益的選項；請查閱服務供應商的實際價格及配額。 `max_output_tokens`.
• <strong>妥善保護設定資料</strong>: 只可將真實金鑰及端點放入已列入忽略清單的 [檔案](https://developers.openai.com/api/docs/models/gpt-6-luna) 。在原始碼、螢幕截圖及筆記簿輸出中，請使用佔位文字。每次開課前請重新檢查生命週期日期，並留意服務供應商的公告。
• <strong>建立</strong>: 檔案 `.env`（請勿分享真實資料）

## 建立 `.env` 檔案

我們假設你已閱讀上述指引，並已向相關提供者註冊及取得所需的身份驗證憑證 (API_KEY 或權杖)。對於 Azure OpenAI，我們亦假設你有一個有效的 Azure OpenAI Service 部署 (端點) ，且至少部署了一個用於聊天完成的 GPT 模型。

下一步是按以下方式設定你的 <strong>本機環境變數</strong> ：

1. 在根資料夾中找出 `.env.copy` 檔案，其內容應類似以下內容：

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. 使用以下命令將該檔案複製到 `.env` 。此檔案已加入 _gitignore_, 以保障機密資料安全。

   ```bash
   cp .env.copy .env
   ```

3. 填入各項值 (替換右側的佔位字元 `=`) ，詳情請參閱下一節。

4. (選項) 如果你使用 GitHub Codespaces，可以選擇將環境變數儲存為 _Codespaces secrets_ 並與此儲存庫關聯。在這種情況下，你無需設定本機 .env 檔案。 **不過請注意，只有使用 GitHub Codespaces 時才能使用此選項.** 如果改用 Docker Desktop，仍需設定 .env 檔案。

## 填寫 `.env` 檔案

先快速了解一下這些變數名稱所代表的意思：

| 變數  | 說明  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | 這是你在個人檔案中設定的使用者存取權杖 |
| OPENAI_API_KEY | 這是使用非 Azure OpenAI 端點的服務授權金鑰 |
| OPENAI_IMAGE_MODEL | 直接使用 OpenAI 的指令碼可選擇覆寫圖片快照；其生命週期請另行檢視，勿與 Azure 的設定混為一談 |
| AZURE_OPENAI_API_KEY | 這是使用該服務的授權金鑰 |
| AZURE_OPENAI_ENDPOINT | 這是 Azure OpenAI 資源已部署的端點 |
| AZURE_OPENAI_DEPLOYMENT | 這是 _文字生成_ 模型部署端點 |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | 這是 _文字嵌入_ 模型部署端點 |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | 這是獨立的 _圖片生成_ 部署名稱，供課程 09 使用 |
| AZURE_INFERENCE_ENDPOINT | 這是 Microsoft Foundry 資源的基本端點 (例如 `https://<resource-name>.services.ai.azure.com`)，供 Microsoft Foundry Models 使用。範例會在其後附加 `/openai/v1/` 至該端點 |
| AZURE_INFERENCE_CREDENTIAL | 以資源 API 金鑰作身份驗證的 Microsoft Foundry 範例所用的資源 API 金鑰；僅限獲准使用時 |
| AZURE_INFERENCE_AUTH | 只有獨立的課程 06 Python 範例會讀取這個可選設定： `key` (預設) 或 `entra`。這不會更改其他筆記本或應用程式。 |
| AZURE_INFERENCE_CHAT_MODEL | 課程 06 獨立配方指令碼及溫度練習所用的部署名稱，使用 `gpt-6-luna` 並停用推理功能 |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | 課程 20 嵌入所用的部署名稱；文件和查詢請使用相同模型 |
| | |

注意：Azure OpenAI 的部署變數會分開設定文字、嵌入和圖片模型。設定時請遵循各項作業的模型及生命週期指引；文字部署無法生成圖片。

## 設定 Azure OpenAI：透過入口網站

> **注意:** Azure OpenAI Service 現已成為 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)的一部分。資源和部署仍會顯示在 Azure Portal 中，但日常的模型管理 (部署、遊樂場、監察) 現已改在 Foundry 入口網站進行，而非舊版獨立的「Azure OpenAI Studio」。

你可以在 [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) 找到 Azure OpenAI 端點和金鑰值，因此先從這裡開始。

1. 前往 [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. 按一下左側選單中的 <strong>金鑰和端點</strong> 選項 (。).
1. 按一下 <strong>顯示金鑰</strong> —你應該會看到以下項目：KEY 1、KEY 2 和 Endpoint。
1. 將 KEY 1 的值用於 AZURE_OPENAI_API_KEY
1. 將 Endpoint 的值用於 AZURE_OPENAI_ENDPOINT

接下來，我們需要已部署特定模型的端點。

1. 在左側選單中按一下 <strong>模型部署</strong> 選項 (，即) Azure OpenAI 資源的左側選單。
1. 在目的地頁面中，按一下 **前往 Microsoft Foundry 入口網站** (或 <strong>管理部署</strong>, ，視乎你的資源類型而定)

這會帶你前往 Microsoft Foundry 入口網站，並可在其中找到以下所述的其他值。

## 設定 Azure OpenAI：透過 Microsoft Foundry 入口網站

1. 前往 [Microsoft Foundry 入口網站](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **，並從你的資源** 進入，詳情如上所述。
1. 按一下側邊欄中的 <strong>部署</strong> 索引標籤 (（左側）) 即可檢視目前已部署的模型。
1. 如果尚未部署所需模型，請使用 <strong>部署模型</strong> 從 [模型目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. 你需要一個 _文字生成_ 模型——請使用 **gpt-6-luna**, 版本 **2026-09-22**, ，並先完成上述生命週期檢查。
1. 你需要一個 _文字嵌入_ 模型——我們建議使用 **text-embedding-3-small**

現在請更新環境變數，以反映所使用的 _部署名稱_ 。除非你曾明確更改，否則通常會與模型名稱相同。例如，你可能會有以下設定：

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**完成後別忘記儲存 .env 檔案**. 現在可以退出檔案，並返回筆記本的執行指示。

## 設定 OpenAI：透過個人檔案

你可以在自己的 [OpenAI 帳戶](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)中找到 OpenAI API 金鑰。如果你尚未擁有帳戶，可以註冊並建立 API 金鑰。取得金鑰後，即可用來填入 `OPENAI_API_KEY` 變數，位置在 `.env` 檔案中。

## 設定 Hugging Face：透過個人檔案

你可以在個人檔案的 [存取權杖](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)中找到 Hugging Face 權杖。請勿公開發佈或分享。請改為為此專案建立新權杖，並將其複製到 `.env` 檔案中的 `HUGGING_FACE_API_KEY` 變數。 _注意:_ 嚴格來說，這並非 API 金鑰，而是用於身份驗證，因此為保持命名慣例一致，我們沿用該名稱。

## 設定 Microsoft Foundry Models：透過入口網站

> **注意:** Microsoft Foundry Models 提供多個供應商的模型目錄。使用服務不一定免費：請查閱訂閱帳單、模型定價及配額。現有課程範例會透過資源的 `/openai/v1/` 端點使用標準 OpenAI SDK。

1. 前往 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) 並建立 (或開啟) Foundry 專案。
1. 瀏覽 [模型目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 並部署 `gpt-6-luna` 版本 `2026-09-22` ，部署區域及類型須受支援。
1. 複製 **資源基本 URL** ，用於 `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`，不包括 `/models` 或 `/api/projects/...`.
1. 對於使用金鑰的範例，只有在機構允許本機/金鑰驗證時才取得資源金鑰，並設定 `AZURE_INFERENCE_CREDENTIAL`。如果已停用金鑰，請改用以下無金鑰範例，而非更改資源的安全性設定。範例會附加 `/openai/v1/`；每個模型仍須有自己的部署，並檢查相容性。

### 課程 06：無金鑰文字生成

這個 [獨立配方範例](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
支援 **Microsoft Entra ID**, ，使用你已登入的身份，而非
儲存的模型金鑰。即使資源已停用金鑰，這樣仍可繼續進行配方練習。其他
範例仍需要其文件中列明的金鑰； `githubmodels-*` 此設定不會在沒有提示的情況下將它們遷移。
使用具有呼叫模型權限的身份，例如

Cognitive Services **OpenAI User
角色** （須設於適當的資源範圍），並遵循
[無金鑰請求範例](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
如有需要，請使用 `az login` 登入並選擇你的訂閱。管理員
必須處理任何缺少的存取權；此範例不會建立角色、資源或
部署。

在儲存庫中已加入忽略清單的 `.env`檔案內設定：

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

第一個值會選擇驗證方式。第二個是資源地址，而非
專案地址。第三個是 <strong>現有部署名稱</strong>, ，可能與
目錄中的模型名稱不同。 `AZURE_INFERENCE_CREDENTIAL` 在 Entra 模式下會忽略。

建立本機設定指南所述的獨立課程 06 Python 環境
，然後在儲存庫根目錄執行以下命令：

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

此範例使用 `AzureCliCredential` 和可更新的權杖提供者，以取得
`https://cognitiveservices.azure.com/.default` 範圍。它會發出一次需付費的
Responses 請求，並限制輸出量。若現有金鑰設定已獲准，請保留以金鑰驗證為預設方式。無效的驗證選項會明確報錯
，不會改用其他身份作後備。
課程 17：無金鑰代理程式設定

### 課程 17

[使用](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 專案 **端點
，而非上述資源基本 URL。它需要 Python 3.12+**, 或 .NET 8 (SDK
、模型部署，以及具有)Foundry User **角色的 Entra 身份** （此前稱為
(Azure AI User **），並須設於**) 適當的範圍。建立資源
部署需要額外權限。/請遵循
Foundry 資源快速入門 [。](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

執行 `az login`，選擇你的訂閱，然後複製課程 17 的
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 並填入該課程目錄中的 `.env` ：

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

請安裝該課程固定版本的相依套件，而非將 Agent Framework 加入
全課程共用環境。範例在 Python 中使用 `AzureCliCredential` ，在 .NET 中使用
`DefaultAzureCredential` 。對於已部署的應用程式，請明確設定受管理的
身份。不需要模型 API 金鑰或 GitHub 憑證。

## 離線 / 本機提供者

裝置端推理是指模型在你的電腦上處理提示，
而不是將內容傳送至雲端資源。這有助於探索小型
語言模型，但安裝本機執行環境並不代表所有課程
作業都與之相容。

請先在你的原生電腦上執行 [課程 19 文字診斷](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
。Foundry Local 初次下載模型和執行提供者時需要網際網路連線。其
CLI [和](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
REST API [仍屬預覽版；目前尚未確立六個月的支援期限。](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
課程目標

| 本次檢視中 Foundry Local 的狀態 | 基本文字生成和簡單提示 |
| --- | --- |
| 透過 CLI 和 OpenAI Chat Completions 成功執行快取的 Phi 文字診斷；僅屬可選的預覽途徑。 | 課程 04 |
| 的溫度比較/06 | 單次本機回應並不構成比較練習，也不能驗證模型品質。雲端 GPT-6 取樣途徑仍然獨立。 |
| 課程 07/08/15/20 | 的嵌入和 RAG |
| 未在本機驗證。請檢查實際的嵌入模型，並重新生成所有已儲存的向量；支援文字生成並不足夠。/課程 09 的圖片生成 | 和編輯 |
| 沒有已驗證的同等本機圖片生成實驗。視覺模型的圖片輸入不等於圖片輸出。/17 | 課程 11 `supportsToolCalling` 中的函式工具和託管代理程式 `mistral-nemo-12b-instruct-generic-cpu:1` 未在本機驗證。目錄中的 |
| 旗標並不能證明工具呼叫可正常運作。在本次檢視中， | 雖有該旗標，但 Foundry Local 在請求提供函式工具時傳回伺服器錯誤。本機工具循環、託管服務或狀態管理測試均未通過。 |
| 課程 18 的 SFT | 本機文字診斷未提供；不要以推理取代訓練。 `mistral-nemo-12b-instruct-generic-cpu:1` 課程 20 的 Mistral 生成 (已下載的) 版本/（約 7 GB） |
| 回應了一個簡短提示和一個西班牙文翻譯請求，但其函式工具請求失敗。這些檢查不足以認證 Large/Small 比較或 RAG 練習。 | Meta 工具/課程 21 的視覺功能 |

[已檢查的本機目錄未傳回 Meta](https://ollama.com/?WT.mc_id=academic-105485-koreyst) Llama 項目，因此不會聲稱 Foundry Local 有可替代方案。
Ollama
是課程 19 討論的另一個本機執行環境。其模型支援及生命週期須另行檢查；它並非 Foundry 實驗遭封鎖時自動獲准的替代方案。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->