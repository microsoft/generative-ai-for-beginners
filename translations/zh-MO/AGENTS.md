# AGENTS.md

## 專案概覽

此儲存庫包含一套全面的 21 課程式，教授生成式 AI 基礎知識及應用程式開發。課程為初學者而設，涵蓋從基本概念到建置可投入正式環境的應用程式等內容。

**主要技術:**
- Python 3.12+ (建議使用 Python 3.14.11) 及以下程式庫： `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript（搭配 Node.js 及以下程式庫）： `openai` (Azure OpenAI 和 Microsoft Foundry Models，兩者均透過 `/openai/v1/` 端點)
- beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK 已於 2026-08-26 停用；請勿使用，改用 `openai` SDK 連接至 Foundry `/openai/v1/` 端點
- Azure OpenAI Service、OpenAI API 和 Microsoft Foundry Models (GitHub Models 已於 2026 年 7 月底停用)
- 用於互動式學習的 Jupyter Notebooks
- 用於保持開發環境一致的 Dev Containers

**儲存庫結構:**
- 21 個編號課程目錄 (00-21) 內含 README、程式碼範例及作業
- 多種實作：Python、TypeScript，有時亦提供 .NET 範例
- 包含 40 多種語言版本的翻譯目錄
- 透過 `.env` 檔案集中設定 (使用 `.env.copy` 作為範本)

## 設定指令

### 初始儲存庫設定

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python 環境設定

建立新環境時請使用 Python 3.14.11。最低支援版本為 Python 3.12。
如課程有自己的 requirements 檔案，請為其建立獨立環境。

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/TypeScript 設定

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Dev Container 設定 (建議)

此儲存庫包含 `.devcontainer` GitHub Codespaces 或 VS Code Dev Containers 的設定：

1. 在 GitHub Codespaces 中開啟儲存庫，或在已安裝 Dev Containers 擴充功能的 VS Code 中開啟
2. Dev Container 會自動：
   - 從 `requirements.txt`
   - 執行建立後指令碼 (`.devcontainer/post-create.sh`)
   - 設定 Jupyter 核心

## 開發工作流程

### 環境變數

所有需要 API 存取權的課程均使用在 `.env`:

- `OPENAI_API_KEY` 適用於 OpenAI API
- `OPENAI_IMAGE_MODEL` 可選的 OpenAI 直接影像快照覆寫 (預設值： `gpt-image-2.5-flare-2026-09-08`；生命週期閘門仍保持開啟)
- `AZURE_OPENAI_API_KEY` 適用於 Microsoft Foundry 中的 Azure OpenAI (Azure OpenAI Service 現已納入 Microsoft Foundry： https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` Azure OpenAI 端點 URL (Foundry 資源端點)
- `AZURE_OPENAI_DEPLOYMENT` 文字模型部署名稱 (課程候選項目： `gpt-6-luna`，Azure 版本 `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` 嵌入模型部署名稱 (課程預設值： `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` 課程 09 使用的獨立影像部署；切勿使用文字部署
- `AZURE_OPENAI_API_VERSION` API 版本 (預設值： `2024-10-21`)
- `HUGGING_FACE_API_KEY` 適用於 Hugging Face 模型
- `AZURE_INFERENCE_ENDPOINT` Microsoft Foundry 資源基底 URL (例如 `https://<resource-name>.services.ai.azure.com`，不含 `/models` 後綴) 適用於多提供者模型目錄；範例會附加 `/openai/v1/` 並使用 `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` Microsoft Foundry Models API 金鑰 (取代已停用的 `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` 僅供獨立課程 06 Python 範例使用： `key` (預設值) 或 `entra` 使用 Azure CLI 認證。其他使用金鑰的範例不會讀取此開關。
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` 獨立課程 06 範例所用的部署，以及 `temperature` 停用推理功能的範例
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` 課程 20 中用於文件和查詢嵌入的部署

### 模型慣例 (重要)

- **分別檢視棄用和停用事項.** 日期為 **2026-12-11** 的檢視以 **2027-06-11**. 為目標。請記錄提供者、託管方式、確切版本、部署類型、生命週期階段及日期。GA 標籤或缺少日期並不代表保證支援。請參閱 [提供者生命週期檢查清單](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **文字遷移候選項目為 `gpt-6-luna`**, 使用 Responses API。其已核實的 Azure GA 發佈日期為 `2026-09-22` 加上一般十二個月政策，得出的政策推算棄用界線為 `2027-09-22`；預定停用日期則另行標示為 `2028-03-11`。這足以支持檢視時段，但不代表已完成即時實驗室驗證。請勿單憑版本字串推斷日期。嵌入版本 1 的停用日期，並不能證明整段時期內新訂閱均可使用。Direct OpenAI 有獨立的生命週期。
- **取樣支援因模型而異.** 課程 04/和 06 的練習使用 `gpt-6-luna` 透過 Chat Completions，搭配 `reasoning_effort="none"`, `temperature`/`top_p` 和 `max_completion_tokens`。請勿傳送 `max_tokens` ，亦不要假設其他推理模型接受這些設定。
- **確保較小的輸出預算仍然可用.** 輸出 token 上限較低的簡單文字練習會停用 Responses 的推理功能 (`reasoning={"effort": "none"}` 適用於 Responses)。需要推理的練習亦須為推理 token 預留預算，而不只計算可見輸出。傳回函數結果時，請保留所有回應輸出項目。
- **保留受阻的學習目標.** 課程 18 的 SFT 練習，以及課程 20/和 21 的 Mistral/和 Meta 生成，在檢視時段內仍受阻。推理支援或 RFT 並不能取代 SFT；其他發佈者的模型亦不等同 Mistral/或 Meta 實驗室。課程 20 會使用相同的嵌入部署，重新產生所有文件/和查詢向量及其 FAISS 索引。
- **影像使用獨立部署和 API.** 課程 09 的候選 Python/和 TypeScript 遷移使用 `gpt-image-2.5-flare` 以及 v1 Images API，採用 medium 品質和 PNG/base64 輸出，不使用附有日期的 API 版本或舊版 `response_format`。確切生命週期和即時影像驗證仍受阻；.NET 路徑尚未驗證。
- **Foundry Local 並非可直接替換的雲端端點.** 已核實的 CLI 0.14.0 文字診斷使用 `/v1/chat/completions`，而非雲端 `/openai/v1/responses`。其預覽版支援期限尚未確定。快取的 Phi 文字回應不能驗證嵌入、影像、託管代理程式、SFT、Mistral 或 Meta。切勿將 Azure 託管服務的停用日期套用至已下載的權重。
- **限制本機診斷範圍.** `19-slm/python/foundrylocal-chat.py` 會找出現有伺服器的動態連接埠和已快取的模型 ID，不會啟動伺服器或下載模型。請使用原生主機，而非 Codespace 或容器的 loopback 介面。

### 執行 Python 範例

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### 執行 TypeScript 範例

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### 執行 Jupyter Notebooks

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### 處理不同類型的課程

- **"學習**: 著重於 README.md 文件和概念
- **"建置**: 包含可執行的 Python 和 TypeScript 程式碼範例
- 每個課程均有 README.md，內含理論、程式碼講解及影片內容連結

## 程式碼風格指南

### Python

- 使用 `python-dotenv` 管理環境變數
- 匯入 `openai` 程式庫以進行 API 互動
- 使用 `pylint` 進行程式碼檢查 (部分範例為簡便起見會使用 `# pylint: disable=all` 」)
- 遵循 PEP 8 命名慣例
- 將 API 認證資料儲存在 `.env` 檔案中，絕不可寫入程式碼

### TypeScript

- 使用 `dotenv` 套件處理環境變數
- 為每個應用程式在 `tsconfig.json` 中設定 TypeScript
- 使用 `openai` 套件處理 Azure OpenAI 和 Microsoft Foundry Models (將用戶端指向 `/openai/v1/` 端點)。呼叫 `client.responses.create` 以搭配 `gpt-6-luna`用於文字和函數呼叫範例；使用 `client.chat.completions.create` 處理提供者專屬模型，以及明確設定 temperature 的示範
- 使用 `nodemon` 進行自動重新載入的開發
- 執行前先建置： `npm run build` 然後 `npm start`

### 一般慣例

- 保持程式碼範例簡單易學
- 加入註解以解釋重要概念
- 每個課程的程式碼都應可獨立執行
- 使用一致的命名： `aoai-` Azure OpenAI 使用此前綴， `oai-` OpenAI API 使用此名稱， `githubmodels-` Microsoft Foundry Models 使用此名稱 (沿用自 GitHub Models 時期的舊前綴)

## 文件撰寫指南

### Markdown 風格

- 使用具描述性的 Markdown 連結，連結文字放在方括號內，URL 放在圓括號內
- 相對連結必須以 `./` 或 `../`
- 所有指向 Microsoft 網域的連結均須包含追蹤 ID： `?WT.mc_id=academic-105485-koreyst`
- 連結至產生的 `translations/` 目錄不需要追蹤 ID；但目標檔案仍必須存在
- URL 不使用特定國家／地區的地區設定 (避免使用 `/en-us/`)
- 影像儲存於 `./images` 資料夾，並使用具描述性的名稱
- 檔案名稱使用英文字元、數字和連字號

### 翻譯支援

- 儲存庫透過自動化 GitHub Actions 支援 40 多種語言
- 翻譯儲存於 `translations/` 目錄
- 請勿提交未完成的翻譯
- 不接受機器翻譯
- 翻譯後的影像儲存於 `translated_images/` 目錄

## 測試與驗證

### 提交前檢查

此儲存庫使用 GitHub Actions 進行驗證。提交 PR 前：

1. **檢查 Markdown 連結**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. <strong>手動測試</strong>:
   - 測試 Python 範例：啟用 venv 並執行指令碼
   - 測試 TypeScript 範例： `npm install`, `npm run build`, `npm start`
   - 確認環境變數設定正確
   - 檢查 API 金鑰是否可用於程式碼範例

3. <strong>程式碼範例</strong>:
   - 確保所有程式碼均可順利執行
   - 如適用，分別使用 Azure OpenAI 和 OpenAI API 進行測試
   - 在支援的情況下，確認範例可搭配 Microsoft Foundry Models 使用

### 自動化測試

在儲存庫根目錄執行共用工具測試和科學範例回歸檢查：

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

科學檢查會使用實際數值程式庫執行 notebook 程式碼，並使用合成的
提供者回應。這些檢查不會驗證即時模型的可用性、認證資料或
服務行為。即時提供者檢查應分開進行，亦絕不可提交其密碼資料。
模型請求測試會使用真實的 Python OpenAI SDK，並搭配模擬 HTTP 傳輸；
這些測試驗證請求序列化和回應處理，而非託管推理。

## 拉取請求指南

### 提交前

1. 如適用，請分別在 Python 和 TypeScript 中測試程式碼變更
2. 執行 Markdown 驗證 (會在 PR 上自動觸發)
3. 確保所有 Microsoft URL 均有追蹤 ID
4. 檢查相對連結是否有效
5. 確認影像引用正確

### PR 標題格式

- 使用具描述性的標題： `[Lesson 06] Fix Python example typo` 或 `Update README for lesson 08`
- 如適用，請參照問題編號： `Fixes #123`

### PR 描述

- 說明變更內容及原因
- 連結至相關問題
- 如有程式碼變更，請指出測試過哪些範例
- 翻譯 PR 須包含完整翻譯所需的所有檔案

### 貢獻要求

- 簽署 Microsoft CLA (會在首次 PR 時自動處理)
- 作出變更前，先將儲存庫 fork 至你的帳戶
- 每項邏輯變更提交一個 PR (不要合併無關的修正)
- 盡可能讓 PR 保持精簡並聚焦於特定內容

## 常見工作流程

### 新增程式碼範例

1. 前往適當的課程目錄
2. 在 `python/` 或 `typescript/` 子目錄中建立範例
3. 遵循命名慣例： `{provider}-{example-name}.{py|ts|js}`
4. 使用實際 API 認證資料進行測試
5. 在課程 README 中記錄任何新增的環境變數

### 更新文件

1. 編輯課程目錄中的 README.md
2. 遵循 Markdown 指南 (追蹤 ID、相對連結)
3. 翻譯更新由 GitHub Actions 處理 (請勿手動編輯)
4. 測試所有連結是否有效

### 使用 Dev Containers

1. 儲存庫包含 `.devcontainer/devcontainer.json`
2. 建立後指令碼會自動安裝 Python 相依套件
3. 已預先設定 Python 和 Jupyter 擴充功能
4. 環境基於 `mcr.microsoft.com/devcontainers/universal:2.13`，並由 Python 功能選用 Python 3.14.11

## 部署和發佈

這是一個學習用儲存庫，不設部署流程。課程內容供以下用途使用：

1. **GitHub 儲存庫**: 直接存取程式碼和文件
2. **GitHub Codespaces**: 已預先設定的即時開發環境
3. **Microsoft Learn**: 內容可能會同步至官方學習平台
4. **docsify**: 以 Markdown 建立的文件網站 (請參閱 `docsifytopdf.js` 及 `package.json`)

### 建立文件網站

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## 疑難排解

### 常見問題

**Python 匯入錯誤**:
- 確保已啟用虛擬環境
- 執行 `pip install -r requirements.txt`
- 確認 Python 版本為 3.12 或更新版本 (建議使用 3.14.11)

**TypeScript 建置錯誤**:
- 在指定的應用程式目錄中執行 `npm install` 在指定的應用程式目錄中
- 確認 Node.js 版本相容
- 清除 `node_modules` 並在需要時重新安裝

**API 驗證錯誤**:
- 確認 `.env` 檔案存在且包含正確的值
- 確認 API 金鑰有效且未過期
- 確保端點 URL 適用於您的地區

<strong>缺少環境變數</strong>:
- 複製 `.env.copy` 至 `.env`
- 填寫您正在處理的課程所需的所有值
- 更新後重新啟動應用程式 `.env`

## 其他資源

- [課程設定指南](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [貢獻指南](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [行為守則](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [安全政策](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [進階程式碼範例集](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## 專案注意事項

- 這是一個 <strong>教育用途的程式碼儲存庫</strong> 以學習為重點，而非用於正式環境的程式碼
- 範例刻意保持簡單，並以教授概念為重點
- 在程式碼品質與教學清晰度之間取得平衡
- 每節課均可獨立完成，內容自成一體
- 此儲存庫支援多個 API 提供者：Azure OpenAI、OpenAI、Microsoft Foundry Models，以及 Foundry Local 和 Ollama 等離線提供者
- 內容提供多種語言，並採用自動化翻譯工作流程
- Discord 上有活躍的社群，可提供解答及支援

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->