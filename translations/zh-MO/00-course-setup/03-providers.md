# 選擇及設定 LLM 供應商 🔑

作業 <strong>亦可</strong> 設定為使用一個或多個大型語言模型 (LLM) 部署，並透過 OpenAI、Azure 或 Hugging Face 等支援的服務供應商使用。這些供應商會提供一個 _託管端點_ (API) 我們可以使用適當的憑證以程式方式存取 (API 金鑰或權杖)。本課程會介紹以下供應商：

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) 提供多種模型，包括核心 GPT 系列。
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) 專為企業需求而設的 OpenAI 模型
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 提供 OpenAI、Meta、Mistral、Cohere、Microsoft 等公司的模型，並按照端點支援的方式透過 Microsoft Entra ID 或資源 API 金鑰進行驗證
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) 提供開放原始碼模型及推論伺服器
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 或 [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 如果你希望完全離線地在自己的裝置上執行模型，無須雲端訂閱

<strong>你需要使用自己的帳戶完成這些練習</strong>. 作業屬於選做項目，你可以按個人興趣選擇設定其中一個、全部或完全不設定。以下是一些註冊指引：

| 註冊 | 費用 | API 金鑰 | 試用平台 | 備註 |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [定價](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [以專案為基礎](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [免程式碼、網頁版](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | 提供多種模型 |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [定價](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK 快速入門](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio 快速入門](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [必須預先申請存取權限](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [定價](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [專案設定](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry 試用平台](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | 需要 Azure 訂閱；請查閱模型/工具費用、試用資格及配額 |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [定價](https://huggingface.co/pricing) | [存取權杖](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat 提供的模型有限](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | 免費 (在你的裝置上執行) | 毋須申請 | [本機 CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | 完全離線，提供與 OpenAI 相容的端點 |
| | | | | |

請按照以下指示 _設定_ 此儲存庫，以便使用不同的供應商。需要特定供應商的作業會在檔案名稱中包含以下其中一個標籤：

- `aoai` - 需要 Azure OpenAI 端點及金鑰
- `oai` - 需要 OpenAI 端點及金鑰
- `hf` - 需要 Hugging Face 權杖
- `githubmodels` - 舊版檔名前綴；這些已遷移的範例需要 Microsoft Foundry Models 端點及金鑰

你可以設定一個、完全不設定，或設定所有供應商。相關作業只會在缺少憑證時顯示錯誤。

## 建立 `.env` 檔案

我們假設你已閱讀以上指引、註冊相關供應商，並取得所需的驗證憑證 (API_KEY 或權杖)。如果使用 Azure OpenAI，我們亦假設你已在 Azure OpenAI Service 中部署有效的 (端點) ，並至少部署一個用於聊天完成的 GPT 模型。

下一步是設定你的 <strong>本機環境變數</strong> 如下：

1. 在根資料夾中尋找 `.env.copy` 檔案，其內容應類似以下內容：

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. 使用以下指令將該檔案複製至 `.env` 。此檔案已加入 _gitignore_, ，以保障機密安全。

   ```bash
   cp .env.copy .env
   ```

3. 填入各項值 (取代右側的 `=`) 佔位文字，詳情請參閱下一節。

4. (選項) 如果你使用 GitHub Codespaces，可以選擇將環境變數儲存為 _Codespaces 機密_ ，並與此儲存庫關聯。在這種情況下，你不需要設定本機 .env 檔案。 **不過請注意，此選項只有在使用 GitHub Codespaces 時才適用.** 如果改用 Docker Desktop，仍然需要設定 .env 檔案。

## 填寫 `.env` 檔案

我們先快速查看一下這些變數名稱，了解其代表的內容：

| 變數  | 說明  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | 這是你在個人資料中設定的使用者存取權杖 |
| OPENAI_API_KEY | 這是用於 Azure OpenAI 以外端點服務的授權金鑰 |
| AZURE_OPENAI_API_KEY | 這是使用該服務的授權金鑰 |
| AZURE_OPENAI_ENDPOINT | 這是 Azure OpenAI 資源的已部署端點 |
| AZURE_OPENAI_DEPLOYMENT | 這是 _文字生成_ 模型部署端點 |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | 這是 _文字嵌入_ 模型部署端點 |
| AZURE_INFERENCE_ENDPOINT | 這是 Microsoft Foundry 資源的基本端點 (例如 `https://<resource-name>.services.ai.azure.com`)，供 Microsoft Foundry Models 使用。範例會在其後附加 `/openai/v1/` 至該端點 |
| AZURE_INFERENCE_CREDENTIAL | 這是 Microsoft Foundry 專案的 API 金鑰 |
| | |

注意：最後兩個 Azure OpenAI 變數分別對應聊天完成的預設模型 (文字生成) 以及向量搜尋的 (嵌入) 模型。相關作業會說明如何設定這些變數。

## 設定 Azure OpenAI：從入口網站開始

> **注意:** Azure OpenAI Service 現已納入 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)。資源和部署仍會顯示在 Azure Portal 中，但日常模型管理 (部署、試用平台、監察) 現已改在 Foundry 入口網站進行，而非舊有的獨立「Azure OpenAI Studio」。

Azure OpenAI 端點和金鑰值可在 [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) 找到，因此我們先從這裡開始。

1. 前往 [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. 按一下側邊欄中的 <strong>金鑰和端點</strong> 選項 (左側選單).
1. 按一下 <strong>顯示金鑰</strong> ——你應該會看到以下項目：KEY 1、KEY 2 和 Endpoint。
1. 將 KEY 1 的值用於 AZURE_OPENAI_API_KEY
1. 將 Endpoint 的值用於 AZURE_OPENAI_ENDPOINT

接下來，我們需要取得已部署模型的專用端點。

1. 按一下側邊欄中的 <strong>模型部署</strong> 選項 (左側選單) ，適用於 Azure OpenAI 資源。
1. 在目標頁面上，按一下 **前往 Microsoft Foundry 入口網站** (或 <strong>管理部署</strong>, 視乎你的資源類型而定)

這會帶你前往 Microsoft Foundry 入口網站，我們會在那裡找到以下所述的其他值。

## 設定 Azure OpenAI：從 Microsoft Foundry 入口網站開始

1. 前往 [Microsoft Foundry 入口網站](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **，從你的資源進入** ，如上所述。
1. 按一下 <strong>部署</strong> 索引標籤 (左側邊欄) 以查看目前已部署的模型。
1. 如果尚未部署你想使用的模型，請使用 <strong>部署模型</strong> ，從 [模型目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. 部署模型。你需要一個 _文字生成_ 模型——我們建議使用： **gpt-5-mini**
1. 你需要一個 _文字嵌入_ 模型——我們建議使用 **text-embedding-3-small**

現在請更新環境變數，以反映所使用的 _部署名稱_ 。除非你另行變更，否則這通常會與模型名稱相同。例如，你可能會有以下設定：

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**完成後，別忘記儲存 .env 檔案**. 現在可以關閉檔案，並返回執行筆記本的指示。

## 設定 OpenAI：從個人資料開始

你可以在以下位置找到 OpenAI API 金鑰： [OpenAI 帳戶](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)。如果你還沒有帳戶，可以註冊並建立 API 金鑰。取得金鑰後，可以用它填入 `OPENAI_API_KEY` 變數（位於 `.env` 檔案中）。

## 設定 Hugging Face：從個人資料開始

你可以在個人資料的以下位置找到 Hugging Face 權杖： [存取權杖](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)。請勿公開發布或分享這些權杖。請改為為此專案建立新權杖，並將其複製到 `.env` 檔案中的 `HUGGING_FACE_API_KEY` 變數。 _注意:_ 嚴格來說，這並非 API 金鑰，而是用於驗證；為保持命名一致，我們沿用該命名慣例。

## 設定 Microsoft Foundry Models：從入口網站開始

> **注意:** Microsoft Foundry Models 提供多供應商模型目錄。使用服務未必免費：請查閱訂閱帳單、模型定價及配額。本課程現有範例會透過資源的 `/openai/v1/` 端點使用標準 OpenAI SDK。

1. 前往 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) 並建立 (或開啟) Foundry 專案。
1. 瀏覽 [模型目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 並部署模型，例如 `gpt-5-mini`.
1. 在專案的 <strong>概覽</strong> 頁面中，複製 <strong>端點</strong> 和 **API 金鑰**.
1. 將金鑰值用於 `AZURE_INFERENCE_CREDENTIAL` ，並將資源的基本 URL 用於 `AZURE_INFERENCE_ENDPOINT` （在你的 `.env` 檔案中）——只需 `https://<resource-name>.services.ai.azure.com`，不包括任何 `/models` 或 `/api/projects/...` 後綴。範例會在其後附加 `/openai/v1/` ，並使用 `openai` SDK，因此同一個端點可用於 OpenAI 模型 (例如 `gpt-5-mini`) 以及其他目錄模型 (例如 `Llama-3.3-70B-Instruct`).

### 課程 17：設定無金鑰代理程式

[課程 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 使用 **專案
端點**, ，而非上文所述的資源基本 URL。它需要 Python 3.12 或更新版本 (，或 .NET 8
SDK)、模型部署，以及具備以下角色的 Entra 身分： **Foundry User** 角色
(該角色以前稱為 **Azure AI User**) ，並須在
適當的範圍內。建立資源/部署則需要額外權限。
請按照 [Foundry 資源快速入門](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

執行 `az login`，選取你的訂閱，然後複製課程 17 的
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 至 `.env` 該課程目錄中：

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

請安裝課程指定版本的需求套件，不要將 Agent Framework 加入
整個課程共用的環境。範例會在 Python 中使用 `AzureCliCredential` ，並在 .NET 中使用
`DefaultAzureCredential` 。對於已部署的應用程式，請明確設定受控
身分識別。無須使用模型 API 金鑰或 GitHub 憑證。

## 離線 / 本機供應商

如果你完全不想使用雲端訂閱，也可以直接在自己的裝置上執行相容的開放模型：

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** ——Microsoft 的裝置端執行環境。它會自動選擇最佳的執行提供者 (NPU、GPU 或 CPU) ，並提供與 OpenAI 相容的端點，因此只需稍作修改，即可在本課程的大部分範例程式碼中沿用。請參閱 [Foundry Local 說明文件](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) 以開始使用，或透過以下方式安裝： `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** ——另一個熱門選擇，可在本機執行 Llama、Phi、Mistral 及 Gemma 等開放模型。

請參閱 [課程 19：以 SLM 建構應用程式](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) ，了解如何實際使用這兩種選項。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->