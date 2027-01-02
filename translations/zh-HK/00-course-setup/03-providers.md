# 選擇及設定 LLM 提供者 🔑

課業 <strong>可以</strong> 亦可設定為使用一個或多個大型語言模型 (LLM) 部署，透過 OpenAI、Azure 或 Hugging Face 等支援的服務提供者存取。這些服務會提供 _託管端點_ (API) 讓我們使用正確的憑證，以程式方式存取 (API 金鑰或 Token)。在本課程中，我們會討論以下提供者：

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) 提供多款模型，包括核心 GPT 系列。
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) 提供以企業需求為重點的 OpenAI 模型
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 提供來自 OpenAI、Meta、Mistral、Cohere、Microsoft 等公司的模型，並按端點支援情況使用 Microsoft Entra ID 或資源 API 金鑰驗證
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) 提供開源模型及推論伺服器
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 或 [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 初次下載後可在裝置上進行推論，但需另行確認模型/執行階段支援情況

<strong>你需要使用自己的帳戶完成這些練習</strong>. 課業並非必做，你可以按興趣選擇設定其中一個、全部或完全不設定。以下是一些註冊指引：

| 註冊 | 費用 | API 金鑰 | 遊樂場 | 備註 |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [定價](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [以專案為本](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [無程式碼、網頁](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | 提供多款模型 |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [定價](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK 快速入門](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio 快速入門](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [必須預先申請存取權](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [定價](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [專案設定](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry 遊樂場](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | 需要 Azure 訂用帳戶；請查看模型/工具費用、試用資格及配額 |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [定價](https://huggingface.co/pricing) | [存取權杖](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat 提供的模型有限](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | 在你的裝置上執行；需要/儲存空間 | 不需要 | [本機 CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | 預覽版；下載後可離線推論，但與雲端 API 並不完全相同 |
| | | | | |

請按照以下指示 _設定_ 此儲存庫，以便配合不同的提供者使用。需要特定提供者的課業，檔案名稱會包含以下其中一個標籤：

- `aoai` - 需要 Azure OpenAI 端點及金鑰
- `oai` - 需要 OpenAI 端點及金鑰
- `hf` - 需要 Hugging Face 權杖
- `githubmodels` - 舊版檔案名稱前綴；這些範例使用 Microsoft Foundry Models。大部分需要金鑰；獨立的 Lesson 06 Python 配方指令碼亦支援 Entra ID。

你可以設定一個、完全不設定，或設定所有提供者。相關課業只會在缺少憑證時顯示錯誤。

## 模型生命週期檢視

部署前，請確認所選模型在你需要使用的期間內仍會提供。 <strong>棄用</strong> 可能會令新學員無法部署模型，即使現有部署仍可運作； <strong>停用</strong> 則會停止推論。此檢視於 **2026 年 12 月 11 日** 就截至 **2027 年 6 月 11 日**.

的學習期進行檢查。以下選擇根據目前已公布的資料，並不保證提供者不會再有新公布。Azure 與 OpenAI 直連服務的時間表並不相同。請檢查確切的模型 <strong>版本</strong>, 託管服務、區域及部署類型 (即 Azure 提供模型服務及計費的方式)而不要單靠模型名稱作判斷。

| 範例路徑 | 選擇或現有限制 | 檢視結果 |
| --- | --- | --- |
| Azure/Foundry 文字、Responses API | `gpt-6-luna`，版本 `2026-09-22` | **符合一般政策的生命週期時限；有限範圍的即時文字檢查已通過.** 已核實的正式推出日期為 **2026 年 9 月 22 日** ，加上 Azure 的十二個月政策，得出 **根據政策推算的棄用界限：2027 年 9 月 22 日**. 另外，排定的停用日期為 **2028 年 3 月 11 日**, ，時間表及 Models API 均已確認。兩個日期都晚於檢視截止日期；生命週期日期並不能驗證整個實驗室。請參閱下方的冒煙測試範圍。 |
| 溫度參數練習，Lesson 04/06 | `gpt-6-luna` 透過 Chat Completions | 設定 `reasoning_effort="none"` 並使用 `max_completion_tokens`。抽樣控制仍是練習的一部分；這並非適用於所有推理模型的一概規則。 |
| OpenAI 直連文字、Responses API | `gpt-6-luna` | 目前仍有效，已檢查的時間表中沒有公布停用日期；但單憑這點 <strong>不足以證明未來六個月不會棄用</strong>. OpenAI 直連服務 `gpt-5-mini` 會於 **2026 年 12 月 11 日**, 停用，與 Azure 的時間表不同。 |
| Azure 嵌入模型，包括 Lesson 20 | `text-embedding-3-small`，版本 `1` | 目前為 GA；排定的停用日期為 **2028 年 2 月 9 日** 對於在仍符合資格期間部署的訂用帳戶，此日期涵蓋推論所需的期間。 **在整個學習期間向新訂用帳戶提供服務的情況仍未核實.** 延後停用日期不代表延長新客戶的存取權。文件與查詢請使用同一個部署及相符的維度；更改模型時，請重建所有已儲存的向量及索引。 |
| 圖像生成，Lesson 09 | Python/TypeScript： `gpt-image-2.5-flare` 透過 v1 Images API | **未能符合嚴格的生命週期時限；只能離線遷移.** Azure 的時間表列出版本 `2026-09-09` ，停用日期為 **2027 年 9 月 9 日**, 而 API 參考資料列出的快照版本為 `2026-09-08`；兩者不可互換。已檢查資源的區域目錄中沒有 Flare 項目。OpenAI 直連服務列出的快照版本 `gpt-image-2.5-flare-2026-09-08` 尚未公布停用日期，但圖像模型的最低停用通知期只有三個月。 .NET SDK 路徑仍未經驗證。 |
| SFT 訓練，Lesson 18 | 現有 `gpt-4.1-mini` 練習 | **受阻.** OpenAI 直連服務的自助式微調將於 **2026 年 12 月 15 日**. Azure 列出的訓練停用日期不早於 **2027 年 4 月 14 日** (現有客戶) 以及微調部署的停用日期為 **2027 年 10 月 14 日**; 兩者代表不同的保證。只用於推論的模型不能取代 SFT。 |
| Mistral 文字生成，Lesson 20 | 現有 Mistral Small/及 Large 練習 | **受阻.** `mistral-small-2503` 已棄用，並將於 **2027 年 2 月 15 日**. `Mistral-Large-3` 停用，且為預覽版，尚未公布停用日期。建議的 Small 替代方案使用受管理的運算資源，並非經驗證的直接替代品。 |
| Meta 託管推論，Lesson 21 | 現有 Llama 3.3/及 4 Offers | **受阻.** 這些託管服務將於 **2027 年 2 月 3 日**. 停用。改用其他發布者的模型會改變該課的目標。 |
| 其他託管目錄範例 | Phi-4 系列；Cohere v3 嵌入模型 | **不適用於此時間範圍的替代方案.** 託管的 Phi-4 服務將於 **2027 年 1 月 17 日**; 停用；Cohere v3 嵌入服務將於 **2027 年 2 月 15 日**. 停用。這些日期不適用於本機下載的權重。 |
| 已下載的模型/tokenizer、Lesson 19 及 Lesson 20 的本機部分/21 | 本機權重及 tokenizer 檔案 | 託管服務的停用 <strong>不會</strong> 令這些下載內容停用。請另外核實授權、硬件及本機執行階段；此處並未認證下載內容會持續提供。 |
| Foundry Local，Lesson 19 診斷 | CLI `0.14.0`，已快取 `Phi-4-mini-instruct-generic-cpu:5` | CLI 及 OpenAI SDK 文字請求均傳回非空回應。 **六個月支援期限的核准仍未通過:** CLI/REST API 為預覽版，其文件容許在不另行通知的情況下作出重大變更。這只能證明目前的文字處理路徑可用，並非生命週期承諾，也未驗證整個課程。 |

作比較之用，Azure `gpt-5-mini` 版本 `2025-08-07` 目前為 GA，並且
推論停用日期已排定為 **2027 年 7 月 13 日**. 該日期晚於截止日期，
但未能確定新客戶何時開始無法使用。OpenAI 直連服務
已公布棄用 `gpt-5-mini` / `gpt-5-mini-2025-08-07` ，日期為 **2026 年 6 月 11 日**
，並列出停用日期為 **2026 年 12 月 11 日**. 兩個時間表不可互相替代
。OpenAI 目前仍有效的一般用途模型，最低
停用通知期為六個月，但安全及/合規例外情況除外；這並不保證
不會公布棄用日期。

初步的唯讀檢查沒有找到任何模型部署。另行獲得核准後，
**在有限範圍的即時檢查中，7 個文字請求及 4 個嵌入請求均通過** ，測試使用了臨時的
Azure `gpt-6-luna` 及 `text-embedding-3-small` 部署。 <strong>冒煙測試</strong> 是
針對所選行為進行的小型限時測試，並非完整執行課程。測試後已刪除兩個
臨時部署。

這些檢查測試了無需金鑰的 Lesson 06 配方、選定的 Lesson 04
輔助程式、Lesson 08 嵌入比較，以及小型聊天/函式 API 探測。
這些測試 <strong>並未</strong> 驗證範例中的所有路徑、完整筆記本、TypeScript
範例或整個課程。筆記本輔助程式檢查使用測試執行器提供的 Entra ID 用戶端，
而非其以金鑰為本的設定儲存格。若資源停用了 API 金鑰，
以金鑰為本的設定仍然無法使用，除非另行
調整。分享結果時，請將實際帳戶、資源及端點資料保密。
結果。

請一併參閱 [Foundry 停用時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [生命週期政策](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)，以及 [OpenAI 直連服務的棄用資訊](https://developers.openai.com/api/docs/deprecations) 。Azure 的標準政策會在 12 個月後開始棄用，並在 18 個月後停用，但發布者可有特定例外。不要根據模型版本字串計算確切的棄用日期，也不要假設延後停用日期會延長新客戶的存取權。

至於 Azure Luna， [官方 GA 推出公告](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) 確認了 **2026 年 9 月 22 日** ，這與版本字串無關。加上政策規定的十二個月後，日期為 **2027 年 9 月 22 日**. 這是根據政策推算的界限，而非另行公布的特定模型棄用日期。請將排定的停用日期 **2028 年 3 月 11 日** 分開處理，不要重新推算。一般政策承諾足以作為本次檢視的規劃依據；但不代表不受區域容量限制或因特殊安全原因而停用的影響。

Azure 將現有客戶界定為以 <strong>訂用帳戶及確切模型版本</strong> 為準：該訂用帳戶必須曾在之前部署該版本。同一租用戶中的新訂用帳戶不會自動繼承存取權。這對嵌入模型尤其重要：部署目前符合資格的版本，可支援持續使用至排定的停用日期，但不能確定未來學員的新訂用帳戶何時首次可以部署該版本。

• <strong>檢查你的部署</strong>: 檢查 `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` 及每個 SKU 的 `deprecationDate` 中的 [Models API](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst)。 [完整生命週期政策的 API 對照](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) 明確定義 `GenerallyAvailable` 為 GA， `Deprecating` 為已棄用但現有客戶仍可使用，並將 `Deprecated` 定義為已停用。請一併閱讀狀態及日期： `deprecation.inference` 是推論停用界限，而非新客戶開始無法使用的日期。請與目前時間表比較，並區分已公布日期、根據政策推算的界限及尚未確定的日期。
• <strong>檢查請求</strong>: 確認 [Responses 支援](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [推理及抽樣參數](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)，並參閱 [GPT-6 遷移指引](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra)。我們的簡短範例會限制 Token 數量並停用推理，讓小型預算亦能產生可見文字。請勿以 `max_tokens` 取代 `max_output_tokens`.
• <strong>試用小型範例</strong>: 在執行整個課程前，請在自己的部署上檢查具代表性的提示、函式呼叫、嵌入內容及圖像輸出。本機語法或模擬請求測試不能證明服務可用、答案品質或費用。 [GPT-6 Luna 模型卡](https://developers.openai.com/api/docs/models/gpt-6-luna) 將其描述為具成本效益的選項；請查看你所用提供者的實際價格及配額。
• <strong>妥善保護設定資料</strong>: 實際金鑰及端點只可放在已加入忽略清單的 `.env`之中。在原始碼、螢幕截圖及筆記本輸出中，請使用佔位文字。每次執行課程前重新檢查生命週期日期，並留意提供者的通知。

## 建立 `.env` 檔案

我們假設你已閱讀上述指引、已向相關供應商註冊，並取得所需的驗證憑證 (API_KEY 或權杖)。就 Azure OpenAI 而言，我們亦假設你已在 Azure OpenAI Service 部署有效的 (端點) ，並至少部署了一個用於聊天完成的 GPT 模型。

下一步是按以下方式設定你的 <strong>本機環境變數</strong> ：

1. 在根資料夾中尋找一個 `.env.copy` 檔案，內容應類似以下：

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

2. 使用以下指令將該檔案複製到 `.env` 。此檔案已加入 _gitignore_, ，以確保機密資料安全。

   ```bash
   cp .env.copy .env
   ```

3. 填寫各項值 (在右側替換 `=`) 中的佔位符，詳情請參閱下一節。

4. (選項) 如果你使用 GitHub Codespaces，可以選擇將環境變數儲存為與此儲存庫關聯的 _Codespaces 密碼_ 。在這種情況下，你無須設定本機 .env 檔案。 **不過請注意，只有使用 GitHub Codespaces 才能使用此選項.** 如果你改用 Docker Desktop，仍須設定 .env 檔案。

## 填寫 `.env` 檔案

先快速查看變數名稱，了解它們代表甚麼：

| 變數  | 說明  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | 這是你在個人檔案中設定的使用者存取權杖 |
| OPENAI_API_KEY | 這是使用非 Azure OpenAI 端點服務的授權金鑰 |
| OPENAI_IMAGE_MODEL | 供直接 OpenAI 指令碼使用的選用圖像快照覆寫值；請另行檢視其生命週期 |
| AZURE_OPENAI_API_KEY | 這是使用該服務的授權金鑰 |
| AZURE_OPENAI_ENDPOINT | 這是 Azure OpenAI 資源已部署的端點 |
| AZURE_OPENAI_DEPLOYMENT | 這是 _文字生成_ 模型部署端點 |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | 這是 _文字嵌入_ 模型部署端點 |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | 這是獨立的 _圖像生成_ 部署名稱，由第 09 課使用 |
| AZURE_INFERENCE_ENDPOINT | 這是 Microsoft Foundry 資源的基礎端點 (例如 `https://<resource-name>.services.ai.azure.com`)，供 Microsoft Foundry Models 使用。範例會在其後附加 `/openai/v1/` 至該端點 |
| AZURE_INFERENCE_CREDENTIAL | 供以金鑰驗證的 Microsoft Foundry 範例使用的資源 API 金鑰，僅限獲准使用的情況 |
| AZURE_INFERENCE_AUTH | 只有獨立的第 06 課 Python 範例會讀取此選用設定： `key` (預設值) 或 `entra`。這不會更改其他筆記本或應用程式。 |
| AZURE_INFERENCE_CHAT_MODEL | 供溫度練習及獨立第 06 課教學指令碼使用的部署名稱，會與 `gpt-6-luna` 並停用推理功能 |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | 第 20 課嵌入模型的部署名稱；文件和查詢請使用相同模型 |
| | |

注意：Azure OpenAI 部署變數會將文字、嵌入和圖像模型分開。設定時請遵循各項作業對模型和生命週期的指引；文字部署無法生成圖像。

## 設定 Azure OpenAI：從 Portal 設定

> **注意:** Azure OpenAI Service 現已成為 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)的一部分。資源和部署仍會顯示在 Azure Portal 中，但日常模型管理工作 (例如部署、遊樂場和監察) 現時會在 Foundry 入口網站進行，而非舊版獨立的「Azure OpenAI Studio」。

你可在 [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) 找到 Azure OpenAI 端點和金鑰值，因此先從這裏開始。

1. 前往 [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. 按一下左側側邊欄選單中的 <strong>金鑰和端點</strong> 選項 (。).
1. 按一下 <strong>顯示金鑰</strong> ，你應會看到以下項目：KEY 1、KEY 2 和 Endpoint。
1. 將 KEY 1 的值用於 AZURE_OPENAI_API_KEY
1. 將 Endpoint 的值用於 AZURE_OPENAI_ENDPOINT

接下來，我們需要已部署特定模型的端點。

1. 按一下 Azure OpenAI 資源左側選單中的 <strong>模型部署</strong> 選項 (。) 。
1. 在目的地頁面中，按一下 **前往 Microsoft Foundry 入口網站** (或 <strong>管理部署</strong>, ，視乎你的資源類型而定)

這會帶你前往 Microsoft Foundry 入口網站，我們會在下文找到其他所需值。

## 設定 Azure OpenAI：從 Microsoft Foundry 入口網站設定

1. 前往 [Microsoft Foundry 入口網站](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **，並從你的資源進入** ，如上所述。
1. 按一下側邊欄左側的 <strong>部署</strong> 索引標籤 (，) 即可查看目前已部署的模型。
1. 如果尚未部署你想要的模型，請使用 <strong>部署模型</strong> ，從 [模型目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. 你需要一個 _文字生成_ 模型，請使用 **gpt-6-luna**, 版本 **2026-09-22**, ，並先完成上述生命週期檢查。
1. 你需要一個 _文字嵌入_ 模型；我們建議使用 **text-embedding-3-small**

現在更新環境變數，以反映所用的 _部署名稱_ 。除非你曾明確更改，否則它通常會與模型名稱相同。例如，你可能會有以下設定：

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**完成後，別忘了儲存 .env 檔案**. 現在可以退出檔案，返回筆記本執行指示。

## 設定 OpenAI：從個人檔案設定

你可以在自己的 [OpenAI 帳戶](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)中找到 OpenAI API 金鑰。如果你尚未有帳戶，可以註冊並建立 API 金鑰。取得金鑰後，即可用它填寫 `OPENAI_API_KEY` 檔案中的 `.env` 變數。

## 設定 Hugging Face：從個人檔案設定

你可以在個人檔案的 [存取權杖](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)下找到 Hugging Face 權杖。請勿公開發布或分享。你應為此專案用途建立新的權杖，並將它複製到 `.env` 檔案中的 `HUGGING_FACE_API_KEY` 變數。 _注意:_ 嚴格來說，這並非 API 金鑰，而是用於驗證；為保持命名慣例一致，我們仍沿用此名稱。

## 設定 Microsoft Foundry Models：從 Portal 設定

> **注意:** Microsoft Foundry Models 提供多供應商模型目錄。使用服務不一定免費：請查看訂閱帳單、模型定價和配額。現有課程範例會透過資源的 `/openai/v1/` 端點使用標準 OpenAI SDK。

1. 前往 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) 並建立 (或開啟) Foundry 專案。
1. 瀏覽 [模型目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 並部署 `gpt-6-luna` 版本 `2026-09-22` ，請選擇受支援的區域和部署類型。
1. 複製 **資源基礎 URL** 以供 `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`使用，請勿包含 `/models` 或 `/api/projects/...`.
1. 對於使用金鑰的範例，只有在你的機構允許本機/金鑰驗證時，才取得資源金鑰並設定 `AZURE_INFERENCE_CREDENTIAL`。如果已停用金鑰，請使用下方的無金鑰範例，而不要更改資源的安全性設定。範例會附加 `/openai/v1/`；每個模型仍需要自己的部署和相容性檢查。

### 第 06 課：無金鑰文字生成

此 [獨立教學範例](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
支援 **Microsoft Entra ID**, ，使用你已登入的身分，而非
儲存的模型金鑰。如此一來，即使資源已
停用金鑰，食譜練習仍可照常進行。其他 `githubmodels-*` 範例仍需要文件所述的金鑰；
此設定不會在沒有提示的情況下將它們遷移。

使用具有模型呼叫權限的身分，例如在適當資源範圍內授予 **Cognitive Services
OpenAI User** 角色，並依照
[無金鑰要求範例](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
如有需要，請使用 `az login` 登入並選取你的訂閱。管理員
必須處理任何缺少的存取權；此範例不會建立角色、資源或
部署。

在儲存庫中已忽略的 `.env`檔案內設定：

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

第一個值用來選擇驗證方式。第二個是資源位址，而非
專案位址。第三個是 <strong>現有部署名稱</strong>, ，它可能與
目錄中的模型名稱不同。 `AZURE_INFERENCE_CREDENTIAL` 在 Entra 模式下會忽略。

建立本機設定指南中所述的獨立第 06 課 Python 環境，
然後在儲存庫根目錄執行以下指令：

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

此範例使用 `AzureCliCredential` 和可重新整理的權杖提供者來取得
`https://cognitiveservices.azure.com/.default` 範圍。它會發出一次可計費的
Responses 要求，並設有限定的輸出預算。若現有金鑰設定獲准使用，請保留以金鑰驗證為預設方式。
無效的驗證選項會明確報錯，
而不會改用其他身分。

### 第 17 課：無金鑰代理程式設定

[第 17 課](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 使用 **專案
端點**, ，而非上述資源基礎 URL。它需要 Python 3.12 或以上版本 (，或 .NET 8
SDK)、模型部署，以及具備 **Foundry User** 角色的 Entra 身分；
(先前提及的 **Azure AI User**) 角色須位於
適當範圍。建立資源/和部署需要額外權限。
請按照 [Foundry 資源快速入門指南](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

執行 `az login`，選取你的訂閱，然後將第 17 課的
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 複製到 `.env` 該課程的目錄中：

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

請安裝該課程指定版本的需求套件，不要將 Agent Framework 加入全課程共用環境。範例會在 Python 中使用
，並在 .NET 中使用 `AzureCliCredential` 。對於已部署的應用程式，請明確設定受控
`DefaultAzureCredential` 身分。無須使用模型 API 金鑰或 GitHub 憑證。
不需要。

## 離線 / 本機提供者

裝置端推理是指模型在你的電腦上處理提示，
而非將提示傳送至雲端資源。這有助於探索小型
語言模型，但安裝本機執行階段並不代表所有課程
作業都與之相容。

先在你的原生機器上執行 [第 19 課文字診斷](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
。Foundry Local 初次下載模型和執行提供者時需要互聯網連線。其
CLI [和](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
REST API [仍屬預覽版；目前尚未確立六個月的支援期。](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
。

| 課程目標 | 本次檢視中的 Foundry Local 狀態 |
| --- | --- |
| 基本文字生成和簡單提示 | 透過 CLI 和 OpenAI Chat Completions 成功完成快取的 Phi 文字診斷；這只是選用的預覽途徑。 |
| 第 04 課的溫度比較/06 | 單次本機回應並非比較練習，也不能驗證模型品質。雲端 GPT-6 抽樣途徑仍然獨立。 |
| 第 07 課的嵌入和 RAG/08/15/20 | 未在本機驗證。請檢查實際的嵌入模型，並重新生成所有已儲存的向量；僅支援文字生成並不足夠。 |
| 圖像生成/第 09 課中的編輯 | 尚未驗證可在本機進行同等的圖像生成實驗室。視覺模型的圖像輸入不等於圖像輸出。 |
| 第 11 課中的函式工具和託管代理程式/17 | 未在本機驗證。目錄中的 `supportsToolCalling` 旗標並不能證明工具呼叫正常運作。本次檢視中， `mistral-nemo-12b-instruct-generic-cpu:1` 雖有該旗標，但當要求包含函式工具時，Foundry Local 回傳了伺服器錯誤。本機工具迴圈、託管服務或狀態管理測試均未通過。 |
| 第 18 課的 SFT | 本機文字診斷未提供此功能；不可用推理取代訓練。 |
| 第 20 課的 Mistral 生成 | 已下載的 `mistral-nemo-12b-instruct-generic-cpu:1` 版本 (約 7 GB) 曾回答一個簡短提示和一個西班牙語翻譯要求，但函式工具要求失敗。這些檢查不足以證明 Large/Small 比較或 RAG 練習可行。 |
| Meta 工具/第 21 課中的視覺功能 | 沒有 Meta/在已檢查的本機目錄中找到 Llama 項目。此處不宣稱 Foundry Local 有替代方案。 |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 是另一個獨立的本機
執行階段，會在第 19 課討論。它的模型支援和生命週期需要各自
檢查；它並非 Foundry 實驗室受阻時自動核准的後備方案。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->