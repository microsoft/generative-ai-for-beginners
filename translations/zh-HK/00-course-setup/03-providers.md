# 選擇及設定 LLM 供應商 🔑

習作 <strong>亦可</strong> 設定為透過 OpenAI、Azure 或 Hugging Face 等受支援的服務供應商，使用一個或多個大型語言模型 (LLM) 部署。這些供應商提供 _託管端點_ (API) 只要有正確的憑證，我們便可透過程式存取 (API 金鑰或權杖)。本課程會介紹以下供應商：

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) 提供多種模型，包括核心 GPT 系列。
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) 提供注重企業級功能的 OpenAI 模型
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 提供 OpenAI、Meta、Mistral、Cohere、Microsoft 等供應商的模型，並按端點支援情況使用 Microsoft Entra ID 或資源 API 金鑰進行驗證
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) 提供開源模型及推論伺服器
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 或 [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 適合希望在自己裝置上完全離線執行模型的使用者，毋須雲端訂閱

<strong>這些練習需要使用你自己的帳戶</strong>. 習作屬自選性質，你可按興趣選擇設定一個、全部或不設定任何供應商。以下是一些註冊指引：

| 註冊 | 費用 | API 金鑰 | 試驗場 | 備註 |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [定價](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [以項目為單位](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [免編碼、網頁版](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | 提供多種模型 |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [定價](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK 快速入門](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio 快速入門](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [必須預先申請存取權](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [定價](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [項目設定](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry 試驗場](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | 需要 Azure 訂閱；請查閱模型/工具收費、試用資格及配額 |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [定價](https://huggingface.co/pricing) | [存取權杖](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat 的模型選擇有限](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | 免費 (在你的裝置上執行) | 不需要 | [本機 CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | 完全離線，提供相容 OpenAI 的端點 |
| | | | | |

按照以下指示 _設定_ 此儲存庫以使用不同供應商。需要特定供應商的習作，其檔案名稱會包含以下其中一個標籤：

- `aoai` - 需要 Azure OpenAI 端點及金鑰
- `oai` - 需要 OpenAI 端點及金鑰
- `hf` - 需要 Hugging Face 權杖
- `githubmodels` - 舊版檔案名稱前綴；這些已遷移的範例需要 Microsoft Foundry Models 端點及金鑰

你可以設定一個、全部或不設定任何供應商。缺少憑證時，相關習作只會報錯。

## 建立 `.env` 檔案

我們假設你已閱讀上述指引、向相關供應商註冊，並取得所需的驗證憑證 (API_KEY 或權杖)。使用 Azure OpenAI 時，我們亦假設你已有有效的 Azure OpenAI Service 部署 (端點) 並已部署至少一個用於聊天補全的 GPT 模型。

下一步是按以下方式設定你的 <strong>本機環境變數</strong> ：

1. 在根目錄中尋找 `.env.copy` 檔案，其內容應如下所示：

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

2. 使用以下指令將該檔案複製到 `.env` 。此檔案已 _加入 gitignore_, 以保護機密資料。

   ```bash
   cp .env.copy .env
   ```

3. 填入數值 (取代以下符號右邊的預留位置： `=`) ，詳情見下一節。

4. (選項) 如果使用 GitHub Codespaces，你可以將環境變數儲存為與此儲存庫相關聯的 _Codespaces 機密_ 。在這種情況下，你便毋須設定本機 .env 檔案。 **但請注意，此選項只適用於 GitHub Codespaces.** 如果改用 Docker Desktop，仍然需要設定 .env 檔案。

## 填寫 `.env` 檔案

讓我們快速看看各個變數名稱，了解它們代表甚麼：

| 變數  | 說明  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | 這是你在個人檔案中設定的使用者存取權杖 |
| OPENAI_API_KEY | 這是使用非 Azure OpenAI 端點服務的授權金鑰 |
| AZURE_OPENAI_API_KEY | 這是使用該服務的授權金鑰 |
| AZURE_OPENAI_ENDPOINT | 這是 Azure OpenAI 資源的已部署端點 |
| AZURE_OPENAI_DEPLOYMENT | 這是 _文字生成_ 模型部署端點 |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | 這是 _文字嵌入_ 模型部署端點 |
| AZURE_INFERENCE_ENDPOINT | 這是 Microsoft Foundry 資源的基礎端點 (例如 `https://<resource-name>.services.ai.azure.com`)，用於 Microsoft Foundry Models。範例會在其後附加 `/openai/v1/` 。 |
| AZURE_INFERENCE_CREDENTIAL | 這是 Microsoft Foundry 項目的 API 金鑰 |
| | |

注意：最後兩個 Azure OpenAI 變數分別代表聊天補全 (文字生成) 及向量搜尋 (嵌入) 的預設模型。設定指示會在相關習作中提供。

## 設定 Azure OpenAI：透過入口網站

> **注意:** Azure OpenAI Service 現已成為 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)的一部分。資源及部署仍會顯示在 Azure Portal，但日常模型管理 (部署、試驗場、監察) 現已改在 Foundry 入口網站進行，而非舊有的獨立「Azure OpenAI Studio」。

Azure OpenAI 端點及金鑰值可在 [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) 找到，所以我們由此開始。

1. 前往 [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. 點擊側邊欄中的 **Keys and Endpoint** 選項 (左側選單).
1. 點擊 **Show Keys** - 你應會看到：KEY 1、KEY 2 及 Endpoint。
1. 將 KEY 1 的值用於 AZURE_OPENAI_API_KEY
1. 將 Endpoint 的值用於 AZURE_OPENAI_ENDPOINT

接着，我們需要已部署的特定模型的端點。

1. 點擊 Azure OpenAI 資源側邊欄中的 **Model deployments** 選項 (左側選單) 。
1. 在目標頁面中，點擊 **Go to Microsoft Foundry portal** (或 **Manage Deployments**, 視乎你的資源類型)

這會帶你前往 Microsoft Foundry 入口網站，讓我們按以下說明尋找其他數值。

## 設定 Azure OpenAI：透過 Microsoft Foundry 入口網站

1. 按上述說明， [前往 Microsoft Foundry 入口網站](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) <strong>從你的資源</strong> 。
1. 點擊 **Deployments** 分頁 (左側邊欄) 以查看目前已部署的模型。
1. 如果所需模型尚未部署，請使用 **Deploy model** 從以下位置部署： [模型目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. 你需要一個 _文字生成_ 模型 - 我們推薦： **gpt-5-mini**
1. 你需要一個 _文字嵌入_ 模型 - 我們推薦 **text-embedding-3-small**

現在更新環境變數，使其反映所使用的 _部署名稱_ 。除非你明確更改過，否則這通常與模型名稱相同。例如，你可能會有：

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**完成後別忘了儲存 .env 檔案**. 現在你可以退出檔案，返回執行 Notebook 的指示。

## 設定 OpenAI：透過個人檔案

你的 OpenAI API 金鑰可在你的 [OpenAI 帳戶](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)中找到。如果你沒有帳戶，可以註冊並建立 API 金鑰。取得金鑰後，可以用它填寫 `OPENAI_API_KEY` 變數，位於 `.env` 檔案中。

## 設定 Hugging Face：透過個人檔案

你的 Hugging Face 權杖可在個人檔案的以下位置找到： [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)。不要公開發布或分享這些權杖。請改為建立一個供此項目使用的新權杖，並將其複製到 `.env` 檔案中的 `HUGGING_FACE_API_KEY` 變數。 _注意:_ 嚴格來說，這不是 API 金鑰，但由於它用於驗證，我們為保持一致而沿用此命名慣例。

## 設定 Microsoft Foundry Models：透過入口網站

> **注意:** Microsoft Foundry Models 提供多供應商模型目錄。使用時未必免費：請查閱訂閱帳單、模型定價及配額。現有課程範例透過資源的以下端點使用標準 OpenAI SDK： `/openai/v1/` 端點。

1. 前往 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) 並建立 (或開啟) 一個 Foundry 項目。
1. 瀏覽 [模型目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 並部署模型，例如 `gpt-5-mini`.
1. 在項目的 **Overview** 頁面，複製 <strong>端點</strong> 及 **API 金鑰**.
1. 將金鑰值用於 `AZURE_INFERENCE_CREDENTIAL` ，並將資源的基礎 URL 用於 `AZURE_INFERENCE_ENDPOINT` ，兩者均位於你的 `.env` 檔案中 - 只需填寫 `https://<resource-name>.services.ai.azure.com`，不要包含任何 `/models` 或 `/api/projects/...` 後綴。範例會在其後附加 `/openai/v1/` 並使用 `openai` SDK，因此同一端點適用於 OpenAI 模型 (例如 `gpt-5-mini`) 及其他目錄模型 (例如 `Llama-3.3-70B-Instruct`).

### 第 17 課：無金鑰代理設定

[第 17 課](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 使用 **項目
端點**, 而非上述資源基礎 URL。此課需要 Python 3.11 或以上版本 (或 .NET 8
SDK)、模型部署，以及具備以下角色的 Entra 身分： **Foundry User** 角色
(以前稱為 **Azure AI User**) ，角色須設於
適當的範圍。建立資源/部署需要額外權限。
請按照 [Foundry 資源快速入門](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

執行 `az login`，選擇你的訂閱，然後將第 17 課的
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 複製至 `.env` ，兩者均位於該課目錄中：

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

請安裝該課指定版本的相依套件，而非將 Agent Framework 加入
整個課程共用的環境。範例在 Python 中使用 `AzureCliCredential` ，在 .NET 中使用
`DefaultAzureCredential` 。對於已部署的應用程式，請明確設定受管理
身分。毋須模型 API 金鑰或 GitHub 憑證。

## 離線 / 本機供應商

如果你完全不想使用雲端訂閱，可以直接在自己的裝置上執行相容的開放模型：

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft 的裝置端執行環境。它會自動選擇最佳執行提供者 (NPU、GPU 或 CPU) 並提供相容 OpenAI 的端點，因此你只需作出少量修改，便可重用本課程大部分範例程式碼。請參閱 [Foundry Local 文件](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) 開始使用，或使用以下指令安裝： `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - 在本機執行 Llama、Phi、Mistral 及 Gemma 等開放模型的熱門替代方案。

請參閱 [第 19 課：使用 SLM 建構](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) 以取得使用這兩個選項的實作範例。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->