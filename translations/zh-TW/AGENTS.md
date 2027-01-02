# AGENTS.md

## 專案概覽

此儲存庫包含一套完整的 21 堂課程，教授生成式 AI 基礎與應用程式開發。課程專為初學者設計，涵蓋從基本概念到建置可供正式環境使用的應用程式。

**主要技術:**
- Python 3.12 以上版本 (建議使用 Python 3.14.11) 搭配下列程式庫： `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript 搭配 Node.js 和下列程式庫： `openai` (Azure OpenAI 和 Microsoft Foundry Models，兩者皆透過 `/openai/v1/` 端點)
- beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK 已於 2026-08-26 停用；請勿使用，改用 `openai` SDK 搭配 Foundry `/openai/v1/` 端點
- Azure OpenAI Service、OpenAI API 和 Microsoft Foundry Models (GitHub Models 已於 2026 年 7 月底停用)
- 用於互動式學習的 Jupyter Notebooks
- 用於建立一致開發環境的 Dev Containers

**儲存庫結構:**
- 21 個編號課程目錄 (00-21) 內含 README、程式碼範例和作業
- 多種實作：Python、TypeScript，有時也包含 .NET 範例
- 包含 40 多種語言版本的翻譯目錄
- 透過以下項目集中管理設定： `.env` 檔案 (使用 `.env.copy` 作為範本)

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
若課程有各自的 requirements 檔案，請為其建立獨立環境。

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

儲存庫包含 `.devcontainer` 設定，可用於 GitHub Codespaces 或 VS Code Dev Containers：

1. 在 GitHub Codespaces 或安裝 Dev Containers 擴充功能的 VS Code 中開啟儲存庫
2. Dev Container 會自動：
   - 從以下位置安裝 Python 相依套件： `requirements.txt`
   - 執行建立後指令碼 (`.devcontainer/post-create.sh`)
   - 設定 Jupyter 核心

## 開發工作流程

### 環境變數

所有需要 API 存取權的課程都會使用在以下位置定義的環境變數： `.env`:

- `OPENAI_API_KEY` - 用於 OpenAI API
- `OPENAI_IMAGE_MODEL` - 選用的 OpenAI 影像快照直接覆寫設定 (預設值： `gpt-image-2.5-flare-2026-09-08`；生命週期閘門仍保持開啟)
- `AZURE_OPENAI_API_KEY` - 用於 Microsoft Foundry 中的 Azure OpenAI (Azure OpenAI Service 現已納入 Microsoft Foundry： https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI 端點 URL (Foundry 資源端點)
- `AZURE_OPENAI_DEPLOYMENT` - 文字模型部署名稱 (課程候選項目： `gpt-6-luna`，Azure 版本 `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - 嵌入模型部署名稱 (課程預設值： `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - 課程 09 使用獨立的影像部署；絕不可使用文字部署
- `AZURE_OPENAI_API_VERSION` - API 版本 (預設值： `2024-10-21`)
- `HUGGING_FACE_API_KEY` - 用於 Hugging Face 模型
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry 資源基底 URL (例如 `https://<resource-name>.services.ai.azure.com`，不含 `/models` 後綴) 用於多供應者模型目錄；範例會附加 `/openai/v1/` 並使用 `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API 金鑰 (取代已停用的 `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - 僅供課程 06 獨立 Python 範例使用： `key` (預設) 或 `entra` 使用 Azure CLI 憑證。其他使用金鑰的範例不會讀取此設定。
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` 供課程 06 獨立範例使用的部署，以及 `temperature` 停用推理功能的範例
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` 課程 20 中，文件和查詢嵌入都使用的部署

### 模型慣例 (重要)

- **請分別檢視棄用與停用狀態.** 日期為 **2026-12-11** 的檢視目標為 **2027-06-11**. 請記錄供應者、託管方式、確切版本、部署類型、生命週期階段和日期。GA 標籤或缺少日期都不代表保證支援。請參閱 [供應者生命週期檢查清單](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **文字遷移候選項目為 `gpt-6-luna`**, 使用 Responses API。其 Azure GA 上線日期已確認為 `2026-09-22` 加上一般的十二個月政策，得出的政策推定棄用界線為 `2027-09-22`；預定停用時間則另行 `2028-03-11`。這只代表檢視期間，不代表即時實驗已完成。請勿僅根據版本字串推斷日期。嵌入版本 1 的停用日期，並不能證明該期間內新訂閱都能使用。Direct OpenAI 有獨立的生命週期。
- **取樣支援依模型而異.** 課程 04/和 06 的練習使用 `gpt-6-luna` 透過 Chat Completions 搭配 `reasoning_effort="none"`, `temperature`/`top_p` 和 `max_completion_tokens`。請勿傳送 `max_tokens` ，也不要假設其他推理模型接受這些設定。
- **維持小型輸出預算的可用性.** 令牌上限較低的簡易文字練習會停用推理 (`reasoning={"effort": "none"}` （適用於 Responses）)。需要推理的練習也須為推理令牌編列預算，而不只是可見輸出。傳回函式結果時，請保留所有回應輸出項目。
- **保留受阻的目標.** 課程 18 的 SFT 練習，以及課程 20 和/21 的 Mistral/Meta 生成在檢視期間仍受阻。推論支援或 RFT 不能取代 SFT；其他發行者的模型也不等同於 Mistral/Meta 實驗。課程 20 會使用相同的嵌入部署，重新產生所有文件/查詢向量及其 FAISS 索引。
- **影像使用獨立部署和 API.** 課程 09 的候選 Python/TypeScript 遷移使用 `gpt-image-2.5-flare` 搭配 v1 Images API、中等品質和 PNG/base64 輸出，不指定有日期的 API 版本，也不使用舊版 `response_format`。確切生命週期和即時影像驗證仍受阻；.NET 路徑尚未驗證。
- **Foundry Local 不能直接取代雲端端點.** 已驗證的 CLI 0.14.0 文字診斷使用 `/v1/chat/completions`，而非雲端 `/openai/v1/responses`。其預覽版支援期限尚未確定。快取的 Phi 文字回應無法驗證嵌入、影像、託管代理程式、SFT、Mistral 或 Meta。絕不可將 Azure 託管服務的停用日期套用於下載的權重。
- **限制本機診斷的範圍.** `19-slm/python/foundrylocal-chat.py` 會找出現有伺服器的動態連接埠和快取的模型 ID，而不啟動伺服器或下載模型。請使用原生主機，不要使用 Codespace 或容器的迴路介面。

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

### 使用不同類型的課程

- **"Learn" 課程**: 著重於 README.md 文件和概念
- **"Build" 課程**: 包含可運作的 Python 和 TypeScript 程式碼範例
- 每堂課都有 README.md，內含理論、程式碼導覽和影片內容連結

## 程式碼風格指南

### Python

- 使用 `python-dotenv` 管理環境變數
- 匯入 `openai` 程式庫以進行 API 互動
- 使用 `pylint` 進行程式碼檢查 (部分範例為求簡潔會包含 `# pylint: disable=all` 用法)
- 遵循 PEP 8 命名慣例
- 將 API 憑證儲存在 `.env` 檔案中，絕不可寫在程式碼中

### TypeScript

- 使用 `dotenv` 套件管理環境變數
- 每個應用程式的 TypeScript 設定位於 `tsconfig.json` 中
- 使用 `openai` 套件搭配 Azure OpenAI 和 Microsoft Foundry Models (將用戶端指向 `/openai/v1/` 端點)。呼叫 `client.responses.create` ，以執行使用 `gpt-6-luna`的文字和函式呼叫範例；使用 `client.chat.completions.create` 來執行供應者專用模型，以及明確設定溫度的示範
- 使用 `nodemon` 進行開發並啟用自動重新載入
- 執行前先建置： `npm run build` 接著 `npm start`

### 一般慣例

- 保持程式碼範例簡單且具教學性
- 加入說明重要概念的註解
- 每堂課的程式碼都應自成一體且可執行
- 使用一致的命名方式： `aoai-` Azure OpenAI 使用此前綴， `oai-` OpenAI API 使用此名稱， `githubmodels-` Microsoft Foundry Models 使用此名稱 (沿用自 GitHub Models 時期的舊前綴)

## 文件撰寫指南

### Markdown 樣式

- 使用描述性 Markdown 連結，連結文字置於方括號中，URL 置於圓括號中
- 相對連結必須以 `./` 或 `../`
- 開頭 `?WT.mc_id=academic-105485-koreyst`
- 所有指向 Microsoft 網域的連結都必須包含追蹤 ID： `translations/` 連至產生的
- 目錄中的連結不需要追蹤 ID；但目標檔案仍必須存在 (URL 中不得使用特定國家的地區設定 `/en-us/`)
- 避免使用 `./images` 將影像儲存在
- 資料夾中，並使用描述性名稱

### 檔案名稱請使用英文字元、數字和連字號

- 翻譯支援
- 儲存庫透過自動化 GitHub Actions 支援 40 多種語言 `translations/` 翻譯內容儲存在
- 目錄中
- 請勿提交未完成的翻譯
- 不接受機器翻譯 `translated_images/` 翻譯後的影像儲存在

## 目錄中

### 測試與驗證

提交前檢查

1. **此儲存庫使用 GitHub Actions 進行驗證。提交 PR 前：**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **檢查 Markdown 連結**:
   - 手動測試
   - 測試 Python 範例：啟用 venv 並執行指令碼 `npm install`, `npm run build`, `npm start`
   - 測試 TypeScript 範例：
   - 確認環境變數設定正確

3. **確認 API 金鑰可搭配程式碼範例使用**:
   - 程式碼範例
   - 確保所有程式碼都能無錯誤執行
   - 適用時，使用 Azure OpenAI 和 OpenAI API 進行測試

### 確認 Microsoft Foundry Models 支援的範例都能正常運作

自動化測試

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

從儲存庫根目錄執行共用工具測試和科學範例迴歸檢查：
科學檢查會使用真實數值程式庫和合成的
供應者回應來執行 Notebook 程式碼。這些檢查不會驗證即時模型的可用性、憑證或
服務行為。請將即時供應者檢查分開執行，絕不可提交其祕密資訊。
模型請求測試使用搭配模擬 HTTP 傳輸的真實 Python OpenAI SDK；

## 它們驗證的是請求序列化和回應處理，而非託管推論。

### 提取要求

1. 提交前
2. 適用時，請在 Python 和 TypeScript 中測試程式碼變更 (執行 Markdown 驗證)
3. PR 會自動觸發
4. 確認所有 Microsoft URL 都包含追蹤 ID
5. 確認相對連結有效

### 確認影像引用正確

- PR 標題格式 `[Lesson 06] Fix Python example typo` 使用描述性標題： `Update README for lesson 08`
- 或 `Fixes #123`

### 適用時請參照問題編號：

- PR 說明
- 說明變更內容及原因
- 連結至相關問題
- 若有程式碼變更，請註明測試過哪些範例

### 若為翻譯 PR，請包含完整翻譯所需的所有檔案

- 貢獻要求 (簽署 Microsoft CLA)
- 首次 PR 時自動處理
- 變更前先將儲存庫分岔至自己的帳戶 (每個 PR 僅包含一項邏輯變更)
- 不要合併無關的修正

## 盡可能讓 PR 聚焦且精簡

### 常見工作流程

1. 新增程式碼範例
2. 前往適當的課程目錄 `python/` 在 `typescript/` 或
3. 子目錄中建立範例 `{provider}-{example-name}.{py|ts|js}`
4. 遵循命名慣例：
5. 使用實際 API 憑證進行測試

### 在課程 README 中記錄任何新增的環境變數

1. 更新文件
2. 編輯課程目錄中的 README.md (遵循 Markdown 指南)
3. 追蹤 ID、相對連結 (翻譯更新由 GitHub Actions 處理)
4. 請勿手動編輯

### 確認所有連結都有效

1. 使用 Dev Containers `.devcontainer/devcontainer.json`
2. 此儲存庫包含
3. 建立後指令碼會自動安裝 Python 相依套件
4. 已預先設定 Python 和 Jupyter 擴充功能 `mcr.microsoft.com/devcontainers/universal:2.13`環境以

## 為基礎，並由 Python 功能選取 Python 3.14.11

部署與發佈

1. **這是一個學習用儲存庫，沒有部署流程。課程內容由以下方式使用：**: GitHub 儲存庫：可直接存取程式碼和文件
2. **GitHub Codespaces**: 具備預先設定環境的即時開發環境
3. **Microsoft Learn**: 內容可能會同步至官方學習平台
4. **docsify**: 以 Markdown 建置的文件網站 (請參閱 `docsifytopdf.js` 和 `package.json`)

### 建置文件網站

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## 疑難排解

### 常見問題

**Python 匯入錯誤**:
- 確認已啟用虛擬環境
- 執行 `pip install -r requirements.txt`
- 確認 Python 版本為 3.12 或更新版本 (建議使用 3.14.11)

**TypeScript 建置錯誤**:
- 執行 `npm install` 於特定應用程式目錄中
- 確認 Node.js 版本相容
- 清除 `node_modules` 並視需要重新安裝

**API 驗證錯誤**:
- 確認 `.env` 檔案存在且包含正確的值
- 確認 API 金鑰有效且尚未過期
- 確認端點 URL 符合您所在區域

<strong>缺少環境變數</strong>:
- 複製 `.env.copy` 到 `.env`
- 填入您正在學習的課程所需的所有值
- 更新後重新啟動應用程式 `.env`

## 其他資源

- [課程設定指南](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [參與貢獻指南](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [行為準則](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [安全性政策](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [進階程式碼範例集](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## 專案備註

- 這是一個 <strong>教育用途的儲存庫</strong> 著重於學習，而非正式環境程式碼
- 範例刻意保持簡單，並著重於教學概念
- 程式碼品質與教學上的清晰易懂之間取得平衡
- 每堂課皆可獨立學習並完成
- 此儲存庫支援多個 API 提供者：Azure OpenAI、OpenAI、Microsoft Foundry Models，以及 Foundry Local 和 Ollama 等離線提供者
- 內容提供多種語言，並採用自動化翻譯工作流程
- Discord 上有活躍的社群，可提供問題解答與支援

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->