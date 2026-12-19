# 選擇及設定 LLM 提供者 🔑

作業 <strong>也可以</strong> 設定為使用一個或多個大型語言模型 (LLM) 部署，透過 OpenAI、Azure 或 Hugging Face 等受支援的服務提供者存取。這些服務會提供 _代管端點_ (API) ，只要有正確的憑證，我們就能以程式方式存取 (API 金鑰或權杖)。在本課程中，我們會討論以下提供者：

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) 提供多種模型，包括核心 GPT 系列。
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) 專注於提供適合企業使用的 OpenAI 模型
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 提供來自 OpenAI、Meta、Mistral、Cohere、Microsoft 等公司的模型，並依端點支援情況使用 Microsoft Entra ID 或資源 API 金鑰驗證
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) 提供開放原始碼模型和推論伺服器
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 或 [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 供初次下載後在裝置上進行推論，另有模型/執行階段支援檢查

<strong>你需要使用自己的帳戶來完成這些練習</strong>. 作業為選擇性內容，因此你可以依興趣選擇設定一個、全部或不設定任何提供者。以下提供一些註冊指引：

| 註冊 | 費用 | API 金鑰 | 遊樂場 | 備註 |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [定價](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [以專案為基礎](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [免程式碼、網頁](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | 提供多種模型 |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [定價](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK 快速入門](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio 快速入門](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [必須事先申請存取權](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [定價](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [專案設定](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry 遊樂場](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | 需要 Azure 訂用帳戶；請查看模型/工具費用、試用資格和配額 |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [定價](https://huggingface.co/pricing) | [存取權杖](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat 提供的模型有限](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | 在你的裝置上執行；需要/儲存空間 | 不需要 | [本機 CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | 預覽版；下載後可離線推論，與雲端 API 不完全相同 |
| | | | | |

請依照下方指示 _設定_ 此儲存庫，以便搭配不同提供者使用。需要特定提供者的作業，其檔名會包含下列其中一個標記：

- `aoai` - 需要 Azure OpenAI 端點和金鑰
- `oai` - 需要 OpenAI 端點和金鑰
- `hf` - 需要 Hugging Face 權杖
- `githubmodels` - 舊版檔名前綴；這些範例使用 Microsoft Foundry Models。大多數範例需要金鑰；獨立的 Lesson 06 Python 配方指令碼也支援 Entra ID。

你可以設定一個、零個或全部提供者。若缺少憑證，相關作業只會發生錯誤。

## 模型生命週期檢視

部署前，請確認所選模型在你需要的期間內仍可使用。 <strong>淘汰</strong> 可能會讓新學員無法部署模型，即使現有部署仍可運作； <strong>退役</strong> 則會停止推論。此檢視已於 **2026 年 12 月 11 日** 針對學習期間至 **2027 年 6 月 11 日**.

進行檢查。以下選項依據目前已發布的資訊，並不保證提供者不會發布新公告。Azure 和直接使用 OpenAI 的時程不同。請確認確切的模型 <strong>版本</strong>, 代管服務、區域和部署類型 (即 Azure 提供和計費模型的方式)而不要只依賴模型名稱。

| 範例路徑 | 選項或現有限制 | 檢視結果 |
| --- | --- | --- |
| Azure/Foundry 文字、Responses API | `gpt-6-luna`，版本 `2026-09-22` | **符合一般政策生命週期範圍；有限範圍的即時文字檢查已通過.** 已驗證的正式推出日期為 **2026 年 9 月 22 日** 加上 Azure 的十二個月政策，得出 **依政策推算的淘汰界線：2027 年 9 月 22 日**. 此外，排定的退役日期為 **2028 年 3 月 11 日**, 此日期由排程和 Models API 確認。兩者都晚於檢視截止日期；生命週期日期並不能驗證整個實驗室。請參閱下方的冒煙測試範圍。 |
| 溫度參數練習，第 04 課/06 | `gpt-6-luna` 透過 Chat Completions | 設定 `reasoning_effort="none"` 並使用 `max_completion_tokens`。取樣控制仍是練習的一部分；這不是適用於所有推理模型的通用規則。 |
| 直接使用 OpenAI 文字、Responses API | `gpt-6-luna` | 目前仍在使用中，檢查的排程中沒有已公告的關閉日期；僅憑此項 <strong>不足以證明未來六個月內不會淘汰</strong>. 直接使用 OpenAI `gpt-5-mini` 將於 **2026 年 12 月 11 日**, 關閉，與 Azure 的時程不同。 |
| Azure 嵌入模型，包括第 20 課 | `text-embedding-3-small`，版本 `1` | 目前為 GA；排定的退役日期為 **2028 年 2 月 9 日** 對於在符合資格期間部署的訂用帳戶，足以涵蓋推論使用期間。 **在整個學習期間，新訂用帳戶是否都能使用尚未驗證.** 延後退役日期並不會延長新客戶的存取權。文件和查詢請使用同一個部署及相符的維度；變更模型時，請重新建立所有已儲存的向量和索引。 |
| 影像生成，第 09 課 | Python/TypeScript： `gpt-image-2.5-flare` 透過 v1 Images API | **不符合嚴格的生命週期範圍；僅可離線遷移.** Azure 的排程列出版本 `2026-09-09` 及退役日期 **2027 年 9 月 9 日**, 而 API 參考資料列出的快照為 `2026-09-08`；兩者不可互換。檢查的資源區域目錄中沒有 Flare 項目。直接使用 OpenAI 列出的快照為 `gpt-image-2.5-flare-2026-09-08` ，且未公告關閉日期，但影像模型的最低退役通知期只有三個月。.NET SDK 路徑尚未驗證。 |
| SFT 訓練，第 18 課 | 現有 `gpt-4.1-mini` 練習 | **不符合.** 直接使用 OpenAI 的自助微調服務將於 **2026 年 12 月 15 日**. Azure 列出的訓練退役日期不早於 **2027 年 4 月 14 日** (現有客戶) 以及微調部署退役日期 **2027 年 10 月 14 日**; 這些代表不同的承諾。僅供推論的模型無法取代 SFT。 |
| Mistral 生成，第 20 課 | 現有的 Mistral Small/Large 練習 | **不符合.** `mistral-small-2503` 已淘汰，並將於 **2027 年 2 月 15 日**. `Mistral-Large-3` 退役的版本目前為預覽版，且尚未發布退役日期。建議的 Small 替代方案使用受控運算，並非已驗證可直接替換的方案。 |
| Meta 代管推論，第 21 課 | 現有的 Llama 3.3/4 種方案 | **不符合.** 這些代管方案將於 **2027 年 2 月 3 日**. 退役。以其他發行者的模型取代 Meta 會改變本課程的目標。 |
| 其他代管型錄範例 | Phi-4 系列；Cohere v3 嵌入模型 | **不適用於此期間的替代方案.** 代管的 Phi-4 方案將於 **2027 年 1 月 17 日**; 退役；Cohere v3 嵌入方案將於 **2027 年 2 月 15 日**. 退役。這些日期不適用於已下載至本機的權重。 |
| 已下載的模型/tokenizer、第 19 課和第 20 課的本機部分/21 | 本機權重和 tokenizer 檔案 | 代管方案退役 <strong>不會</strong> 讓這些下載檔案退役。請另外確認授權、硬體和本機執行階段；此處未確認下載內容能否持續取得。 |
| Foundry Local，第 19 課診斷 | CLI `0.14.0`、快取的 `Phi-4-mini-instruct-generic-cpu:5` | CLI 和 OpenAI SDK 文字要求皆傳回非空白回應。 **六個月支援核准仍未通過:** CLI/REST API 為預覽版，其文件允許在未通知的情況下進行重大變更。這只能證明目前的文字處理路徑可用，並非生命週期承諾，也不代表已驗證整堂課。 |

作為比較，Azure 的 `gpt-5-mini` 版本 `2025-08-07` 目前為 GA，且
排定的推論退役日期為 **2027 年 7 月 13 日**. 此日期晚於截止日期，
但無法據此確認何時開始淘汰新客戶。直接使用 OpenAI 已
公告淘汰 `gpt-5-mini` / `gpt-5-mini-2025-08-07` ，日期為 **2026 年 6 月 11 日**
並列出關閉日期為 **2026 年 12 月 11 日**. 兩者的排程不可互相取代
。OpenAI 目前仍在使用中的通用模型，其最低退役通知期為六個月，
但安全性/合規例外情況除外；這並不保證
不會公告淘汰日期。

初次唯讀檢查未發現任何模型部署。經另行核准後，
**在有限範圍的即時檢查中，7 個文字要求和 4 個嵌入要求通過** ，使用的是暫時的
Azure `gpt-6-luna` 和 `text-embedding-3-small` 部署。一次 <strong>冒煙測試</strong> 是
針對所選行為進行的小型限時測試，並非完整執行整堂課。兩個
暫時部署在測試後都已刪除。

這些檢查測試了第 06 課的免金鑰配方、第 04 課的部分
輔助程式、第 08 課的嵌入比較，以及小型聊天/函式 API 探測。
這些檢查 <strong>並未</strong> 驗證範例中的所有路徑、整本筆記本、TypeScript
範例或完整課程。筆記本輔助程式檢查使用測試執行器提供的 Entra ID 用戶端
，而非其以金鑰為基礎的設定儲存格。若資源停用 API 金鑰，
以金鑰為基礎的設定仍不相容，除非另行
調整。分享結果時，請保護真實帳戶、資源和端點詳細資訊
，避免公開。

請一併參考 [Foundry 退役排程](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [生命週期政策](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)，以及 [直接使用 OpenAI 的淘汰公告](https://developers.openai.com/api/docs/deprecations) 。Azure 的標準政策會在 12 個月後開始淘汰，並在 18 個月後退役，但有發行者特定的例外。請勿根據模型版本字串計算確切的淘汰日期，也不要假設延後的退役日期會延長新客戶的存取權。

對於 Azure Luna， [正式推出公告](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) 確認其日期為 **2026 年 9 月 22 日** ，與版本字串無關。依政策加上十二個月後，日期為 **2027 年 9 月 22 日**. 這是依政策推算的界線，並非另行發布的特定模型淘汰日期。請將排定的退役日期 **2028 年 3 月 11 日** 分開看待，不要重新推算。一般政策承諾足以作為本次檢視的規劃依據；但不會消除區域容量限制，也不排除因特殊安全因素而提早退役。

Azure 將現有客戶定義為在 <strong>訂用帳戶和確切模型版本</strong> 層級：該訂用帳戶必須曾部署該版本。同一租用戶中的新訂用帳戶不會自動取得存取權。這對嵌入模型很重要：部署目前符合資格的版本，可確保持續使用至排定的退役日期，但無法確認未來學員的新訂用帳戶何時才能首次部署該版本。

• <strong>檢查你的部署</strong>: 請檢查 `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` 以及各 SKU 的 `deprecationDate` 中的 [Models API](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst)。 [完整生命週期政策的 API 對應](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) 明確定義 `GenerallyAvailable` 為 GA、 `Deprecating` 為已淘汰但現有客戶仍可使用，並將 `Deprecated` 定義為已退役。請一併查看狀態和日期： `deprecation.inference` 是推論退役界線，而非開始淘汰新客戶的日期。請對照目前的排程，並區分已發布日期、依政策推算的界線和尚未確定的日期。
• <strong>檢查要求</strong>: 請確認 [Responses 支援](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [推理和取樣參數](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)，以及 [GPT-6 遷移指引](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra)。我們的短篇、限制權杖數範例會停用推理，讓小型預算能產生可見文字。請勿以 `max_tokens` 取代 `max_output_tokens`.
• <strong>試用小型範例</strong>: 在執行整堂課之前，請先在自己的部署上測試具代表性的提示、函式呼叫、嵌入和影像輸出。本機語法或模擬要求測試無法證明服務可用性、回答品質或費用。 [GPT-6 Luna 模型卡](https://developers.openai.com/api/docs/models/gpt-6-luna) 將其描述為具成本效益的選項；請確認提供者實際的價格和配額。
• <strong>妥善保護設定資訊</strong>: 真實金鑰和端點僅可放在已忽略的 `.env`檔案中。在原始碼、螢幕截圖和筆記本輸出中請使用佔位文字。每次執行課程前都要重新確認生命週期日期，並留意提供者公告。

## 建立 `.env` 檔案

我們假設您已閱讀上述指南、向相關提供者註冊，並取得所需的驗證憑證 (API_KEY 或權杖)。若使用 Azure OpenAI，我們也假設您已部署有效的 Azure OpenAI Service (端點) ，且至少部署了一個用於聊天完成的 GPT 模型。

下一步是設定您的 <strong>本機環境變數</strong> 如下：

1. 請在根目錄中尋找 `.env.copy` 檔案，其內容應類似如下：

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

2. 使用下方的指令將該檔案複製到 `.env` 。此檔案已 _加入 gitignore_, 以保護機密資訊。

   ```bash
   cp .env.copy .env
   ```

3. 填入各項值 (替換 `=`) 右側的預留位置，詳情請參閱下一節。

4. (選項) 如果您使用 GitHub Codespaces，可以選擇將環境變數儲存為與此存放庫關聯的 _Codespaces secrets_ 。如此一來，您就不需要設定本機 .env 檔案。 **不過請注意，只有使用 GitHub Codespaces 時才能使用此選項.** 如果改用 Docker Desktop，仍須設定 .env 攔案。

## 填入 `.env` 檔案

先快速查看變數名稱，了解各自代表的內容：

| 變數  | 說明  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | 這是您在個人檔案中設定的使用者存取權杖 |
| OPENAI_API_KEY | 這是用於非 Azure OpenAI 端點服務的授權金鑰 |
| OPENAI_IMAGE_MODEL | 直接使用 OpenAI 指令碼時可選擇覆寫的映像快照；請另外確認其生命週期 |
| AZURE_OPENAI_API_KEY | 這是使用該服務的授權金鑰 |
| AZURE_OPENAI_ENDPOINT | 這是 Azure OpenAI 資源已部署的端點 |
| AZURE_OPENAI_DEPLOYMENT | 這是 _文字生成_ 模型部署端點 |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | 這是 _文字嵌入_ 模型部署端點 |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | 這是 lesson 09 使用的獨立 _映像生成_ 部署名稱 |
| AZURE_INFERENCE_ENDPOINT | 這是 Microsoft Foundry 資源的基底端點 (例如 `https://<resource-name>.services.ai.azure.com`)，供 Microsoft Foundry Models 使用。範例會在後面附加 `/openai/v1/` 至其後 |
| AZURE_INFERENCE_CREDENTIAL | 以金鑰驗證的 Microsoft Foundry 範例所用的資源 API 金鑰，僅限允許使用的情況 |
| AZURE_INFERENCE_AUTH | 只有獨立的 Lesson 06 Python 範例會讀取此選用設定： `key` (預設) 或 `entra`。這不會變更其他筆記本或應用程式。 |
| AZURE_INFERENCE_CHAT_MODEL | 溫度練習和獨立 Lesson 06 配方指令碼所用的部署名稱，使用 `gpt-6-luna` 並停用推理 |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Lesson 20 嵌入所用的部署名稱；文件和查詢請使用相同模型 |
| | |

注意：Azure OpenAI 部署變數會將文字、嵌入和映像模型分開。設定時請遵循各項作業對模型和生命週期的指引；文字部署無法生成映像。

## 設定 Azure OpenAI：透過入口網站

> **注意:** Azure OpenAI Service 現已納入 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)。資源和部署仍會顯示在 Azure 入口網站中，但日常模型管理 (（部署、遊樂場、監控）) 現在改在 Foundry 入口網站進行，而非舊版獨立的「Azure OpenAI Studio」。

您可以在 [Azure 入口網站](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) 找到 Azure OpenAI 端點和金鑰值，所以我們先從這裡開始。

1. 前往 [Azure 入口網站](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. 按一下左側功能表中的 <strong>金鑰和端點</strong> 選項 (。).
1. 按一下 <strong>顯示金鑰</strong> ，您應該會看到以下項目：KEY 1、KEY 2 和 Endpoint。
1. 將 KEY 1 的值用於 AZURE_OPENAI_API_KEY
1. 將 Endpoint 的值用於 AZURE_OPENAI_ENDPOINT

接著，我們需要已部署之特定模型的端點。

1. 按一下左側功能表中的 <strong>模型部署</strong> 選項 (。) Azure OpenAI 資源的左側功能表。
1. 在目的地頁面中，按一下 **前往 Microsoft Foundry 入口網站** (或 <strong>管理部署</strong>, ，視您的資源類型而定)

這會帶您前往 Microsoft Foundry 入口網站，我們將在其中找到下方說明的其他值。

## 設定 Azure OpenAI：透過 Microsoft Foundry 入口網站

1. 前往您資源的 [Microsoft Foundry 入口網站](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **，** 如上所述。
1. 按一下 <strong>部署</strong> 索引標籤 (（左側側邊欄）) 即可查看目前已部署的模型。
1. 如果尚未部署您想要的模型，請使用 <strong>部署模型</strong> ，從 [模型目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. 部署。您需要一個 _文字生成_ 模型，請使用 **gpt-6-luna**, 版本 **2026-09-22**, （完成上述生命週期檢查後）。
1. 您需要一個 _文字嵌入_ 模型；我們建議使用 **text-embedding-3-small**

現在請更新環境變數，填入所用的 _部署名稱_ 。通常部署名稱會與模型名稱相同，除非您明確變更過。因此，舉例來說，您可能會有：

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**完成後別忘了儲存 .env 檔案**. 現在可以關閉檔案，返回執行筆記本的指示。

## 設定 OpenAI：透過個人檔案

您可以在自己的 [OpenAI 帳戶](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)中找到 OpenAI API 金鑰。如果您還沒有帳戶，可以註冊並建立 API 金鑰。取得金鑰後，即可用它填入 `OPENAI_API_KEY` 變數，該變數位於 `.env` 檔案中。

## 設定 Hugging Face：透過個人檔案

您可以在個人檔案的 [存取權杖](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)區段中找到 Hugging Face 權杖。請勿公開發布或分享。請改為此專案建立新的權杖，並將其複製到 `.env` 檔案中的 `HUGGING_FACE_API_KEY` 變數。 _注意:_ 嚴格來說，這不是 API 金鑰，而是用於驗證；為保持命名慣例一致，我們仍使用此名稱。

## 設定 Microsoft Foundry Models：透過入口網站

> **注意:** Microsoft Foundry Models 提供多提供者模型目錄。使用服務不一定免費：請確認訂閱計費、模型定價和配額。現有課程範例透過資源的 `/openai/v1/` 端點使用標準 OpenAI SDK。

1. 前往 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) 並建立 (或開啟) Foundry 專案。
1. 瀏覽 [模型目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 並部署 `gpt-6-luna` 版本 `2026-09-22` 請選擇支援的區域和部署類型。
1. 複製 **資源基底 URL** ，用於 `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`，且不要包含 `/models` 或 `/api/projects/...`.
1. 若要使用以金鑰驗證的範例，只有在組織允許本機/金鑰驗證時才取得資源金鑰，並設定 `AZURE_INFERENCE_CREDENTIAL`。如果已停用金鑰，請改用下方的無金鑰範例，不要變更資源的安全性設定。範例會附加 `/openai/v1/`；每個模型仍須有自己的部署，並確認相容性。

### Lesson 06：無金鑰文字生成

此 [獨立配方範例](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
支援 **Microsoft Entra ID**, ，會使用您已登入的身分，而非
儲存的模型金鑰。如此一來，即使資源
已停用金鑰，仍能完成配方練習。其他 `githubmodels-*` 範例仍須使用文件所述的金鑰；
此設定不會在未告知的情況下將它們遷移。

請使用具有呼叫模型權限的身分，例如在適當的資源範圍內授予 **Cognitive Services
OpenAI User** 角色，並遵循
[無金鑰要求範例](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
登入 `az login` （如有需要），然後選取您的訂用帳戶。管理員
必須處理任何缺少的存取權；此範例不會建立角色、資源或
部署。

在存放庫中未納入版本控制的 `.env`中設定：

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

第一個值會選取驗證方式。第二個值是資源位址，而不是
專案位址。第三個值是 <strong>現有部署名稱</strong>, ，可能會與
目錄中的模型名稱不同。 `AZURE_INFERENCE_CREDENTIAL` 在 Entra 模式中會忽略。

依照本機設定
指南所述建立獨立的 Lesson 06 Python 環境，然後從存放庫根目錄執行以下指令：

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

此範例使用 `AzureCliCredential` 以及可重新整理的權杖提供者來取得
`https://cognitiveservices.azure.com/.default` 範圍。它會發出一個可計費的
Responses 要求，並限制輸出預算。若您已有可使用的金鑰設定，請保留以金鑰驗證為預設值。
無效的驗證選項會明確報錯，
而不會改用其他身分。

### Lesson 17：無金鑰代理程式設定

[Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 使用 **專案
端點**, 而非上述資源基底 URL。需要 Python 3.12+ (或 .NET 8
SDK)、模型部署，以及具有 **Foundry User** 角色的 Entra 身分
(（先前稱為 **Azure AI User**) ），且須具有
適當的範圍。資源/和部署的建立需要其他權限。
請遵循 [Foundry 資源快速入門](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

執行 `az login`，選取您的訂用帳戶，然後將 Lesson 17 的
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 複製到 `.env` 該課程目錄中的位置：

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

請安裝該課程固定版本的需求套件，不要將 Agent Framework 加入
全課程共用環境。範例在 Python 中使用 `AzureCliCredential` ，在 .NET 中使用
`DefaultAzureCredential` 。對於已部署的應用程式，請明確設定受控
身分識別。無須使用模型 API 金鑰或 GitHub 憑證。

## 離線 / 本機提供者

裝置端推論是指模型在您的電腦上處理提示，
而非將提示傳送至雲端資源。這有助於探索小型
語言模型，但安裝本機執行階段並不代表所有課程
作業都與其相容。

請先在原生電腦上執行 [Lesson 19 文字診斷](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
。Foundry Local 初次下載模型和執行提供者時需要網際網路。其
命令列介面 [和](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
REST API [目前仍為預覽版；尚未確立六個月的支援期限。](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
，

| 課程目標 | 本次檢視中的 Foundry Local 狀態 |
| --- | --- |
| 基本文字生成和簡單提示 | 透過 CLI 和 OpenAI Chat Completions 成功執行快取的 Phi 文字診斷；這僅是選用的預覽路徑。 |
| Lesson 04 的溫度比較/06 | 單次本機回應不等於比較練習，也不能驗證模型品質。雲端 GPT-6 抽樣路徑仍是獨立的。 |
| Lesson 07 的嵌入和 RAG/08/15/20 | 尚未在本機驗證。請確認實際的嵌入模型，並重新產生所有已儲存的向量；僅支援文字生成並不足夠。 |
| 映像生成/和 Lesson 09 的編輯 | 尚未驗證有相當的本機映像生成實驗。視覺模型的映像輸入不等於映像輸出。 |
| Lesson 11 的函式工具和代管代理程式/17 | 尚未在本機驗證。目錄中的 `supportsToolCalling` 旗標並不能證明工具呼叫可正常運作。在本次檢視中， `mistral-nemo-12b-instruct-generic-cpu:1` 雖有該旗標，但 Foundry Local 在要求中提供函式工具時傳回伺服器錯誤。本機工具迴圈、代管服務或狀態管理測試皆未通過。 |
| Lesson 18 的 SFT | 本機文字診斷未提供；請勿以推論取代訓練。 |
| Lesson 20 的 Mistral 生成 | 已下載的 `mistral-nemo-12b-instruct-generic-cpu:1` 版本 (約 7 GB) 成功回應一個簡短提示和一個西班牙文翻譯。其函式工具要求失敗。這些檢查無法證明 Large/與 Small 比較或 RAG 練習可行。 |
| Meta 工具/和 Lesson 21 的視覺功能 | 在已檢查的本機目錄中未傳回任何 Meta/Llama 項目。此處不宣稱 Foundry Local 有替代方案。 |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 是 Lesson 19 討論的另一種本機
執行階段。其模型支援和生命週期需要各自
確認；對於遭封鎖的 Foundry 實驗室，它並非自動核准的備用方案。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->