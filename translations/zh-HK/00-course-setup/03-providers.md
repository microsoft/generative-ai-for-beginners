# 選擇及設定 LLM 供應商 🔑

作業 <strong>亦可</strong> 設定為透過支援的服務供應商（例如 OpenAI、Azure 或 Hugging Face）使用一個或多個大型語言模型 (LLM) 部署。這些服務會提供 _託管端點_ (API) 讓我們可使用正確的憑證以程式方式存取 (API 金鑰或權杖)。本課程會討論以下供應商：

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) 提供多種模型，包括核心 GPT 系列。
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) 專注於企業級 OpenAI 模型
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 提供 OpenAI、Meta、Mistral、Cohere、Microsoft 等公司的模型，並按端點支援情況使用 Microsoft Entra ID 或資源 API 金鑰進行驗證
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) 提供開源模型及推論伺服器
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 或 [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 如果你想在自己的裝置上完全離線執行模型，則無需雲端訂閱

<strong>你需要使用自己的帳戶完成這些練習</strong>. 作業並非必做，你可按興趣選擇設定一個、全部或不設定任何供應商。以下提供一些註冊指引：

| 註冊 | 費用 | API 金鑰 | 遊樂場 | 備註 |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [定價](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [以專案為本](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [無需編碼，使用網頁介面](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | 提供多種模型 |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [定價](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK 快速入門](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio 快速入門](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [必須預先申請存取權](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [定價](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [專案設定](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | 需要 Azure 訂閱；請查看模型/工具費用、試用資格及配額 |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [定價](https://huggingface.co/pricing) | [存取權杖](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat 提供的模型有限](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | 免費 (在你的裝置上執行) | 不需要 | [本機 CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | 完全離線，並提供與 OpenAI 相容的端點 |
| | | | | |

請按照以下指示 _設定_ 此存放庫，以便使用不同的供應商。需要特定供應商的作業，會在檔案名稱中包含以下其中一個標籤：

- `aoai` - 需要 Azure OpenAI 端點及金鑰
- `oai` - 需要 OpenAI 端點及金鑰
- `hf` - 需要 Hugging Face 權杖
- `githubmodels` - 舊有檔名前綴；這些已遷移的範例需要 Microsoft Foundry Models 端點及金鑰

你可以設定一個、完全不設定，或設定所有供應商。相關作業只會在缺少憑證時出錯。

## 建立 `.env` 檔案

我們假設你已閱讀上述指引，並已向相關供應商註冊及取得所需的驗證憑證 (API_KEY 或權杖)。至於 Azure OpenAI，我們假設你亦已部署有效的 Azure OpenAI Service (端點) 並至少部署一個用於聊天完成的 GPT 模型。

下一步是設定你的 <strong>本機環境變數</strong> 如下：

1. 在根資料夾中尋找 `.env.copy` 檔案，其內容應類似如下：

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

2. 使用以下指令將該檔案複製到 `.env` 。此檔案已加入 _gitignore_, ，以確保機密資料安全。

   ```bash
   cp .env.copy .env
   ```

3. 填寫各項數值 (替換 `=`) 右側的佔位值，詳情請參閱下一節。

4. (選項) 如果你使用 GitHub Codespaces，可以選擇將環境變數儲存為 _Codespaces 機密資料_ 並與此存放庫關聯。在這種情況下，你便無需設定本機 .env 檔案。 **不過請注意，只有使用 GitHub Codespaces 時才能使用此選項.** 如果改用 Docker Desktop，仍需設定 .env 檔案。

## 填入 `.env` 檔案

讓我們快速看看變數名稱，了解它們的用途：

| 變數  | 說明  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | 這是你在個人檔案中設定的使用者存取權杖 |
| OPENAI_API_KEY | 這是使用非 Azure OpenAI 端點之服務時所需的授權金鑰 |
| AZURE_OPENAI_API_KEY | 這是使用該服務時所需的授權金鑰 |
| AZURE_OPENAI_ENDPOINT | 這是 Azure OpenAI 資源已部署的端點 |
| AZURE_OPENAI_DEPLOYMENT | 這是 _文字生成_ 模型部署端點 |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | 這是 _文字嵌入_ 模型部署端點 |
| AZURE_INFERENCE_ENDPOINT | 這是 Microsoft Foundry 資源的基礎端點 (例如 `https://<resource-name>.services.ai.azure.com`)，供 Microsoft Foundry Models 使用。範例會在其後附加 `/openai/v1/` 到端點 |
| AZURE_INFERENCE_CREDENTIAL | 這是 Microsoft Foundry 專案的 API 金鑰 |
| | |

注意：最後兩個 Azure OpenAI 變數分別代表聊天完成所用的預設模型 (文字生成) 以及向量搜尋 (嵌入) 。相關作業會說明如何設定這些變數。

## 設定 Azure OpenAI：透過入口網站

> **注意:** Azure OpenAI Service 現已成為 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)的一部分。資源及部署仍會顯示在 Azure Portal 中，但日常模型管理 (部署、遊樂場及監控) 現時會在 Foundry 入口網站進行，而非舊版獨立的「Azure OpenAI Studio」。

你可以在 [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) 找到 Azure OpenAI 端點及金鑰值，我們就從這裏開始。

1. 前往 [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. 按一下左側邊欄中的 <strong>金鑰與端點</strong> 選項 (功能表).
1. 按一下 <strong>顯示金鑰</strong> ，你應該會看到以下項目：KEY 1、KEY 2 和 Endpoint。
1. 使用 KEY 1 的值作為 AZURE_OPENAI_API_KEY
1. 使用 Endpoint 的值作為 AZURE_OPENAI_ENDPOINT

接下來，我們需要已部署之特定模型的端點。

1. 按一下左側邊欄中的 <strong>模型部署</strong> 選項 (左側功能表) ，以開啟 Azure OpenAI 資源。
1. 在目的地頁面中，按一下 **前往 Microsoft Foundry 入口網站** (或 <strong>管理部署</strong>, （視乎你的資源類型而定）)

這會帶你前往 Microsoft Foundry 入口網站，我們會在那裏找出下文所述的其他值。

## 設定 Azure OpenAI：透過 Microsoft Foundry 入口網站

1. 前往 [Microsoft Foundry 入口網站](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **（從你的資源進入）** ，如上文所述。
1. 按一下 <strong>部署</strong> 索引標籤 (左側邊欄) 以查看目前已部署的模型。
1. 如果尚未部署你想要的模型，請使用 <strong>部署模型</strong> 從 [模型目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. 中部署。 _你需要一個_ 文字生成 **模型，我們建議使用：**
1. 你需要一個 _文字嵌入_ 模型，我們建議使用 **text-embedding-3-small**

現在請更新環境變數，以反映所使用的 _部署名稱_ 。除非你有明確更改，否則通常會與模型名稱相同。例如，你可能會有以下設定：

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**完成後，別忘了儲存 .env 檔案**. 現在可以離開檔案，返回執行筆記本的指示。

## 設定 OpenAI：從個人檔案取得

你可以在以下位置找到 OpenAI API 金鑰： [OpenAI 帳戶](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)。如果你還沒有帳戶，可以註冊並建立 API 金鑰。取得金鑰後，便可用它填入 `OPENAI_API_KEY` 變數 `.env` 檔案中。

## 設定 Hugging Face：從個人檔案取得

你可以在個人檔案的以下位置找到 Hugging Face 權杖： [存取權杖](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)。切勿公開發布或分享這些權杖。請改為為此專案建立新權杖，並將其複製到 `.env` 檔案中的 `HUGGING_FACE_API_KEY` 變數。 _注意:_ 嚴格來說，這並非 API 金鑰，而是用於驗證，因此為求一致，我們沿用該命名慣例。

## 設定 Microsoft Foundry Models：透過入口網站

> **注意:** Microsoft Foundry Models 提供多供應商模型目錄。使用服務不一定免費：請查看訂閱帳單、模型定價及配額。現有課程範例會透過資源的 `/openai/v1/` 端點，使用標準 OpenAI SDK。

1. 前往 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) 並建立 (或開啟) Foundry 專案。
1. 瀏覽 [模型目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 並部署模型，例如 `gpt-5-mini`.
1. 在專案的 <strong>概觀</strong> 頁面中，複製 <strong>端點</strong> 及 **API 金鑰**.
1. 使用金鑰值作為 `AZURE_INFERENCE_CREDENTIAL` 並使用資源的基礎 URL 作為 `AZURE_INFERENCE_ENDPOINT` ，填入你的 `.env` 檔案；只需 `https://<resource-name>.services.ai.azure.com`，不要加上任何 `/models` 或 `/api/projects/...` 後綴。範例會在其後附加 `/openai/v1/` ，並使用 `openai` SDK，因此同一端點可用於 OpenAI 模型 (例如 `gpt-5-mini`) 以及其他目錄中的模型 (例如 `Llama-3.3-70B-Instruct`).

### 課程 17：設定無金鑰代理程式

[課程 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 使用的是 **專案
端點**, 而非上述資源基礎 URL。這需要 Python 3.12+ (或 .NET 8
SDK)、模型部署，以及具備以下角色的 Entra 身分識別： **Foundry User** 角色
(（先前稱為 **Azure AI User**) ），並指派至
適當的範圍。建立資源/及部署模型需要額外權限。
請按照 [Foundry 資源快速入門](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

執行 `az login`，選擇你的訂閱，然後複製課程 17 的
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 到 `.env` 該課程目錄中的檔案：

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

請安裝課程指定版本的依賴套件，不要將 Agent Framework 加入
整個課程共用的環境。範例會在 Python 中使用 `AzureCliCredential` ，並在 .NET 中使用
`DefaultAzureCredential` 。對於已部署的應用程式，請明確設定受控
身分識別。無需模型 API 金鑰或 GitHub 憑證。

## 離線 / 本機供應商

如果你完全不想使用雲端訂閱，可以直接在自己的裝置上執行相容的開放模型：

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft 的裝置端執行環境。它會自動選擇最佳的執行提供者 (NPU、GPU 或 CPU) ，並提供與 OpenAI 相容的端點，因此只需作少量修改，便可重用本課程中的大部分範例程式碼。請參閱 [Foundry Local 說明文件](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) 以開始使用，或透過以下方式安裝： `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - 另一個熱門選擇，可在本機執行 Llama、Phi、Mistral 和 Gemma 等開放模型。

請參閱 [課程 19：使用 SLM 建置](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) ，了解使用這兩種選項的實作範例。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->