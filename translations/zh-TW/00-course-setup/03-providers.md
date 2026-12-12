# 選擇及設定 LLM 提供者 🔑

作業 <strong>也可以</strong> 設定為透過支援的服務提供者（例如 OpenAI、Azure 或 Hugging Face）使用一或多個大型語言模型 (LLM) 部署。這些服務會提供 _託管端點_ (API) 讓我們可使用正確的憑證以程式方式存取 (API 金鑰或權杖)。本課程將介紹以下提供者：

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) 提供多種模型，包括核心 GPT 系列。
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) 以支援企業使用 OpenAI 模型為重點
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 提供 OpenAI、Meta、Mistral、Cohere、Microsoft 等公司的模型，並依端點支援情況使用 Microsoft Entra ID 或資源 API 金鑰進行驗證
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) 提供開放原始碼模型和推論伺服器
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 或 [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 如果你想直接在自己的裝置上完全離線執行模型，無須訂閱雲端服務

<strong>你需要使用自己的帳戶完成這些練習</strong>. 作業是選做的，因此你可以依興趣選擇設定一個、全部或完全不設定任何提供者。以下提供一些註冊指引：

| 註冊 | 費用 | API 金鑰 | 遊樂場 | 備註 |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [價格](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [以專案為基礎](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [免程式碼、網頁版](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | 提供多種模型 |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [價格](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK 快速入門](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio 快速入門](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [必須事先申請存取權](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [價格](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [專案設定](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry 遊樂場](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | 需要 Azure 訂用帳戶；請確認模型/工具費用、試用資格和配額 |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [價格](https://huggingface.co/pricing) | [存取權杖](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat 可用的模型有限](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | 免費 (在你的裝置上執行) | 不需要 | [本機 CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | 完全離線，並提供與 OpenAI 相容的端點 |
| | | | | |

請依照下方指示 _設定_ 此存放庫，以搭配不同的提供者使用。需要特定提供者的作業，其檔名會包含以下其中一個標籤：

- `aoai` - 需要 Azure OpenAI 端點和金鑰
- `oai` - 需要 OpenAI 端點和金鑰
- `hf` - 需要 Hugging Face 權杖
- `githubmodels` - 舊版檔名前綴；這些移轉過來的範例需要 Microsoft Foundry Models 端點和金鑰

你可以設定一個、零個或所有提供者。缺少憑證時，相關作業只會顯示錯誤。

## 建立 `.env` 檔案

我們假設你已閱讀上述指引、向相關提供者註冊，並取得所需的驗證憑證 (API_KEY 或權杖)。若使用 Azure OpenAI，我們也假設你已有有效的 Azure OpenAI Service 部署 (端點) 且至少部署了一個 GPT 聊天完成模型。

下一步是設定你的 <strong>本機環境變數</strong> 如下：

1. 在根資料夾中找到 `.env.copy` 檔案，其內容應類似如下：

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

2. 使用下方指令將該檔案複製到 `.env` 。此檔案已加入 _gitignore_, ，可保護機密資訊。

   ```bash
   cp .env.copy .env
   ```

3. 填入值 (取代右側的預留位置 `=`) ，詳情請參閱下一節。

4. (選項) 如果你使用 GitHub Codespaces，可以選擇將環境變數儲存為 _Codespaces 機密_ 並與此存放庫關聯。在此情況下，你就不需要設定本機 .env 檔案。 **不過請注意，只有使用 GitHub Codespaces 時才能使用此選項.** 如果改用 Docker Desktop，仍然需要設定 .env 檔案。

## 填入 `.env` 檔案

我們快速查看一下變數名稱，了解其代表的意義：

| 變數  | 說明  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | 這是你在個人檔案中設定的使用者存取權杖 |
| OPENAI_API_KEY | 這是用於非 Azure OpenAI 端點服務的授權金鑰 |
| AZURE_OPENAI_API_KEY | 這是用於該服務的授權金鑰 |
| AZURE_OPENAI_ENDPOINT | 這是 Azure OpenAI 資源的已部署端點 |
| AZURE_OPENAI_DEPLOYMENT | 這是 _文字生成_ 模型部署端點 |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | 這是 _文字嵌入_ 模型部署端點 |
| AZURE_INFERENCE_ENDPOINT | 這是 Microsoft Foundry 資源的基底端點 (例如 `https://<resource-name>.services.ai.azure.com`)，供 Microsoft Foundry Models 使用。範例會在其後附加 `/openai/v1/` 至此端點 |
| AZURE_INFERENCE_CREDENTIAL | 這是 Microsoft Foundry 專案的 API 金鑰 |
| | |

注意：最後兩個 Azure OpenAI 變數分別代表聊天完成的預設模型 (文字生成) 以及向量搜尋的 (嵌入) 模型。相關作業中會說明如何設定這些變數。

## 設定 Azure OpenAI：從入口網站操作

> **注意:** Azure OpenAI Service 現已納入 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)。資源和部署仍會顯示在 Azure 入口網站中，但日常的模型管理 (部署、遊樂場、監控) 現在改在 Foundry 入口網站中進行，而非舊版獨立的「Azure OpenAI Studio」。

Azure OpenAI 端點和金鑰的值可在 [Azure 入口網站](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) 中找到，因此我們先從這裡開始。

1. 前往 [Azure 入口網站](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. 按一下側邊欄中的 <strong>金鑰和端點</strong> 選項 (左側選單).
1. 按一下 <strong>顯示金鑰</strong> ，你應該會看到以下項目：KEY 1、KEY 2 和 Endpoint。
1. 將 KEY 1 的值用於 AZURE_OPENAI_API_KEY
1. 將 Endpoint 的值用於 AZURE_OPENAI_ENDPOINT

接下來，我們需要已部署特定模型的端點。

1. 按一下側邊欄中的 <strong>模型部署</strong> 選項 (左側選單) 前往 Azure OpenAI 資源。
1. 在目的頁面中，按一下 **前往 Microsoft Foundry 入口網站** (或 <strong>管理部署</strong>, 視你的資源類型而定)

這會帶你前往 Microsoft Foundry 入口網站，我們將在那裡找到下方所述的其他值。

## 設定 Azure OpenAI：從 Microsoft Foundry 入口網站操作

1. 前往 [Microsoft Foundry 入口網站](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **（從你的資源頁面前往）** 如上所述。
1. 按一下 <strong>部署</strong> 索引標籤 (（左側的側邊欄）) 即可查看目前已部署的模型。
1. 如果尚未部署所需的模型，請使用 <strong>部署模型</strong> ，從 [模型目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. 中部署 _文字生成_ 模型，我們建議使用： **gpt-5-mini**
1. 你需要一個 _文字嵌入_ 模型，建議使用 **text-embedding-3-small**

現在請更新環境變數，填入所使用的 _部署名稱_ 。除非你明確變更過，否則這通常會與模型名稱相同。因此，舉例來說，你可能會有：

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**完成後別忘了儲存 .env 檔案**. 現在可以關閉檔案，返回筆記本執行說明。

## 設定 OpenAI：從個人檔案操作

你可以在自己的 [OpenAI 帳戶](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)中找到 OpenAI API 金鑰。如果你還沒有帳戶，可以註冊並建立 API 金鑰。取得金鑰後，即可用它填入 `OPENAI_API_KEY` 變數（位於 `.env` 檔案中）。

## 設定 Hugging Face：從個人檔案操作

你可以在個人檔案中的 [存取權杖](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)頁面找到 Hugging Face 權杖。請勿公開發布或分享這些權杖。請改為針對此專案建立新權杖，並將其複製到 `.env` 檔案中的 `HUGGING_FACE_API_KEY` 變數。 _注意:_ 嚴格來說，這不是 API 金鑰，而是用於驗證，因此為保持一致，我們沿用此命名慣例。

## 設定 Microsoft Foundry Models：從入口網站操作

> **注意:** Microsoft Foundry Models 提供多提供者模型目錄。使用服務不一定免費：請確認訂用帳戶計費方式、模型價格和配額。現有課程範例透過資源的 `/openai/v1/` 端點使用標準 OpenAI SDK。

1. 前往 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) 並建立 (或開啟) Foundry 專案。
1. 瀏覽 [模型目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 並部署模型，例如 `gpt-5-mini`.
1. 在專案的 <strong>概觀</strong> 頁面中，複製 <strong>端點</strong> 和 **API 金鑰**.
1. 將金鑰值用於 `AZURE_INFERENCE_CREDENTIAL` 將資源的基底 URL 用於 `AZURE_INFERENCE_ENDPOINT` （位於你的 `.env` 檔案中）——只要填入 `https://<resource-name>.services.ai.azure.com`即可，不需要任何 `/models` 或 `/api/projects/...` 後綴。範例會在其後附加 `/openai/v1/` ，並使用 `openai` SDK，因此同一個端點可用於 OpenAI 模型 (例如 `gpt-5-mini`) 以及其他目錄中的模型 (例如 `Llama-3.3-70B-Instruct`).

### 第 17 課：無金鑰代理程式設定

[第 17 課](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 使用的是 **專案
端點**, ，而非上方的資源基底 URL。它需要 Python 3.12 以上版本 (或 .NET 8
SDK)、模型部署，以及具有 **Foundry 使用者** 角色的 Entra 身分識別
(（先前稱為 **Azure AI 使用者**) ），並具備
適當範圍的權限。建立資源/部署還需要額外權限。
請依照 [Foundry 資源快速入門](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

執行 `az login`，選取你的訂用帳戶，然後將第 17 課的
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 複製到 `.env` 該課程目錄中的對應位置：

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

請安裝該課程固定版本的相依套件，而非將 Agent Framework 加入
整個課程共用的環境。範例在 Python 中使用 `AzureCliCredential` ，在 .NET 中使用
`DefaultAzureCredential` 。部署應用程式時，請明確設定受控
識別。無須使用模型 API 金鑰或 GitHub 憑證。

## 離線 / 本機提供者

如果你完全不想使用雲端訂用帳戶，也可以直接在自己的裝置上執行相容的開放模型：

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft 的裝置端執行環境。它會自動選擇最佳的執行提供者 (NPU、GPU 或 CPU) 並提供與 OpenAI 相容的端點，因此只需少量修改，就能在本課程中重複使用大多數範例程式碼。請參閱 [Foundry Local 說明文件](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) 以開始使用，或透過以下方式安裝 `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - 可在本機執行 Llama、Phi、Mistral 和 Gemma 等開放模型的熱門替代方案。

請參閱 [第 19 課：使用 SLM 建置](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) ，了解使用這兩種選項的實作範例。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->