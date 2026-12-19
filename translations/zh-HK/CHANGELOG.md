# 變更記錄

本檔案記錄 Generative AI for Beginners 課程中所有值得注意的變更。

格式以 [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)為基礎。由於這是
學習課程，而非採用版本管理的軟件套件，因此項目按日期分組。

## [2026-12-04] — 更新第 17 課代理程式開發

### 已變更

- 將 Microsoft Agent Framework 設為第 17 課的主要框架，取代舊有的
  executor 和研究項目教學，改用 Foundry Models、受管理的代理程式
  生命週期、工具權限、可觀測性，以及教育初創公司的工作流程。
- 新增固定使用 Python 3.11+ 的範例，以及採用 Entra ID、具型別工具
  和持續性工作階段的 .NET 對應範例；更新共用設定指引和圖片替代文字。
- 標示需要重新產生工作流程的機器翻譯和圖片中繼資料；
  已翻譯的檔案維持不變。

## [2026-11-03] — 停用已退役的 Azure AI Inference SDK

### 已變更

- 測試版 `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK 已於
  [2026-08-26 退役](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  第 04、06、07、08、11 和 21 課中的 Microsoft Foundry Models 範例 (`githubmodels-*` 和
  `js-githubmodels`) 現已改用穩定版 `openai` SDK，並連接至 Foundry `/openai/v1/` 端點：
  `client.responses.create()` 適用於 `gpt-5-mini`，以及 `client.chat.completions.create()` 適用於
  Llama `temperature` 示範和第 21 課的 Llama 模型。第 11 課的 JS 工具呼叫範例現改用
  Responses API `function_call` / `function_call_output` 項目。
- `AZURE_INFERENCE_ENDPOINT` 現為 Foundry 資源的基底 URL
  (`https://<resource-name>.services.ai.azure.com`，不再有 `/models` 後綴)；範例會附加 `/openai/v1/`.
- 移除了 `azure-ai-inference` （由） `requirements.txt`, `pyproject.toml`，以及開發容器
  環境中的項目，並從根目錄和 `@azure-rest/ai-inference` / `@azure/core-auth` 檔案中移除。將 Python
  `js-githubmodels` `package.json` 最低版本要求提高至 `openai` Responses API `>=1.66.0` (— 內容驗證及第 09 課圖片素材).

## [2026-07-16] — 內容驗證及第 09 課圖片素材

### 已變更

- **第 10 課 (低程式碼 AI 應用程式):** 更新了兩個已停用的 `docs.microsoft.com/powerapps/...` Dataverse
  連結，改為現行且 `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (已確認可用的連結).
- **第 17 課 (AI 代理程式):** 更新了過時的模型範例 (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) 和 Agent Framework 範例中的佔位部署名稱
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **根目錄 `README.md`:** 加入缺少的 `?WT.mc_id=academic-105485-koreyst` 追蹤 ID 至
  *Microsoft for Startups* 連結。
- **第 09 課圖片素材** 使用以下模型重新產生： `gpt-image` 模型： `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`，以及
  `images/startup.png` (編輯範例中的前後對照圖片，是透過實際/呼叫並使用生成的遮罩製作
  `client.images.edit` 呼叫並使用生成的遮罩).

### 已驗證

- 檢查了第 01、03、05、12、14 和 16 課的 README——全部均為最新版本， (使用正確的 Microsoft Foundry
  名稱和連結)；無需變更。
- 對儲存庫內全部 41 個 Markdown 檔案進行完整驗證 (不包括翻譯版本) 以檢查
  已棄用的文件路徑、 `/en-us/` Microsoft 地區設定、過時的產品/模型名稱、缺少的追蹤
  ID，以及失效的相對連結和/圖片。只有一項 *Microsoft for Startups* 追蹤 ID 遺漏問題
  需要處理；其餘所有提示均確認為誤報 (自動產生的翻譯連結、
  已註解的佔位項目，以及第三方 `/en/` 結構網址).

## [2026-07-15] — 第 09 課 (圖像應用程式) 改寫為 GPT Image Models

### 已變更

- **重寫第 09 課「建構圖像生成應用程式」，"** 改用現行 **`gpt-image`**
  模型系列 (預設模型 **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` 亦已正式推出)，並取代
  舊有的 DALL·E 2/和 3 內容。主要修正：
  - `gpt-image` 模型會以 **base64 (`b64_json`)**, 格式傳回圖像，而非 URL。所有範例均已更新，改為使用
    `base64.b64decode(...)` 而非下載 `url` 與 `requests`.
  - 將圖像 API 版本更新至 `2025-04-01-preview`.
  - 移除虛構的「temperature」章節 (圖像模型不接受 `temperature`) 以及將僅適用於 DALL·E 2 的圖像
    變化 <strong>內容替換為</strong> 圖像編輯 <strong>遮罩</strong> (遮罩/修補) 章節。
  - 已更新 `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`，包括兩個
    作業筆記本 (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)，以及 .NET `.dib` 筆記本。

### 已移除

- 刪除已過時的 `python/aoai-app-variation.py` 和 `python/oai-app-variation.py` 範例
  (`images.create_variation` 僅適用於 DALL·E 2，且不受 `gpt-image`).
- 刪除與已移除的 temperature 比較章節相關的 4 個孤立圖片素材
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- 移除了不必要的 `requests` 相依性，涵蓋課程的 Python 範例和 requirements。

### 已驗證

- 針對已部署的 `aoai-app.py` 模型進行端對端測試，並確認 base64 `gpt-image-1.5` 解碼
  儲存流程會產生 PNG。已確認筆記本為有效的 JSON。/儲存流程會產生 PNG。已確認筆記本為有效的 JSON。

## [2026-07-14] — 預設模型更新及推理模型指引

### 已變更

- **預設聊天模型 `gpt-4o-mini` → `gpt-5-mini`** 適用於課程中可執行的範例，
  文件和設定。這是根據模型生命週期狀態作出的調整：在 Microsoft Foundry 上，
  `gpt-4o-mini` (將於 2026-10-01 退役) 而整個 `gpt-4.1` 系列 (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`將於 2026-10-14 退役) 正處於 <strong>淘汰</strong>, 階段；而 **GPT-5 系列
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) 已正式推出** (將於 2027-02-06 退役)。已更新：
  - `.env.copy`, `00-course-setup/03-providers.md` (建議的部署和 `az cognitiveservices`
    部署指令)，以及第 04、06、07 和 15 課的 README。
  - 第 06 課的 Python 範例 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) 和第 08 課的指令碼。
  - TypeScript / 第 06、07 和 11 課的 JavaScript 範例，以及 `.dib` 適用於第 06 和 07 課的 .NET 筆記本。
    適用於第 06 和 07 課的 .NET 筆記本。
  - 第 04、06、07 和 11 課的作業筆記本 (程式碼儲存格)，以及 `shared/python/api_utils.py`
    文件字串範例。
- **推理模型參數指引 (新).** `gpt-5-mini` 是一種 <em>推理</em> 模型：它 <strong>不</strong>
  支援 `temperature`/`top_p`，而是使用 `max_completion_tokens` (聊天完成) /
  `max_output_tokens` (Responses API) 取代 `max_tokens`。因此：
  - 移除了 `temperature`/`top_p`/`max_tokens` 來自現時預設使用 `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`的範例，以及第 15 課 RAG README).
  - 新增了 **"推理模型不使用 `temperature`"** 備註至第 06 課，說明
    推理模型會透過以下方式引導： **提示工程 + 推理控制** 而非
    取樣參數；不過 `temperature`/`top_p` 仍適用於非推理模型
    (GPT-4.x、Mistral、Llama、Phi、開放模型).
- **`gpt-5-mini` 不會用於微調教學 (第 18 課).** GPT-5 僅支援
  強化微調 (RFT)；第 18 課的監督式微調 (SFT) 教學仍使用
  `gpt-4.1-mini`，其支援 SFT/DPO。
- **Temperature 示範使用 Llama 模型.** 為了繼續示範 `temperature` (推理模型
  不接受)的內容，透過 Foundry Models 端點使用一個 `Llama-3.3-70B-Instruct` 模型。新增了變數
  `AZURE_INFERENCE_CHAT_MODEL` 至 `.env.copy`；第 04 課的/06 `githubmodels` 筆記本和
  中的 `06` `js-githubmodels` 範例會讀取該變數 (並在未設定時改用 `Llama-3.3-70B-Instruct`) ，同時保留其
  `temperature`/`top_p`/`max_tokens` 示範。
- **JS / .NET 範例已更新為使用 GPT-5.** 已移除 `temperature`/`top_p`/`max_tokens` 來自 GPT-5
  範例 (`06` `recipe-app` TypeScript、 `06` `.dib` .NET 範例——亦提高了 `MaxOutputTokenCount`
  的上限，避免推理輸出遭截斷)。 `06` `js-githubmodels` 範例現改用 Llama，以保留其
  temperature 示範。 `.dib` 備註指出 `Azure.AI.Inference` + Llama 模型是用於
  示範 `Temperature` 的方式。
- 保留 `gpt-4o-mini` / `gpt-5-mini` 仍然準確的內容： `tiktoken` token 編碼
  參考資料、模型目錄中的可用模型清單，以及第 02 課的語音模型 (`gpt-4o-transcribe`).
- 第 20 課的 (Mistral) 和第 21 課的 (Meta) 範例仍使用 `temperature`/`max_tokens` ，因為它們的目標是
  Mistral/Llama 模型，這些模型支援相關參數。

## [2026-07-06] — 內容現代化更新

全面更新，確保課程內容符合 2026 年的現況：採用現代化 API、現行產品名稱和
模型名稱、更新供應商指引，以及新的開發人員體驗工具。

### 新增

- **Microsoft Agent Framework** 章節至第 `17-ai-agents` 課，涵蓋單一聊天代理程式、
  工具、/函式呼叫、Azure OpenAI (Microsoft Foundry) 設定，以及多代理程式
  工作流程協調 (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** 記錄為離線 / 裝置端供應商 (，與 Ollama 並列) 於
  `00-course-setup/03-providers.md` 和第 `19-slm`.
- <strong>課</strong>:
  - `.github/workflows/code-quality.yml` — 在維護中的 (模組強制執行 Ruff + Black `shared/`
    規則，在課程其他部分提供建議)，並加入建議性 ESLint 檢查和 pytest 工作。
  - `.github/workflows/security.yml` — CodeQL 分析 (Python + JavaScript/TypeScript) 和
    對提取要求執行相依性檢查。
- <strong>測試套件</strong> 採用 `tests/` — 41 項 pytest 測試，涵蓋共用工具模組。
- **Azure OpenAI → Responses API 遷移技能** 位於
  `.github/skills/azure-openai-to-responses/` ，用作 API 遷移指引。

### 已變更

- **Chat Completions API → Responses API** 適用於所有 Python 和 TypeScript 聊天範例
  (`client.responses.create(...)` → `response.output_text`)，包括第 04、06、07、11 課，
  以及第 15 和 18 課及其 README。
- **GitHub Models → Microsoft Foundry Models** 已在內文、連結及範例中全面替換。GitHub Models
  將於 2026 年 7 月底停止服務；範例現已指向 Microsoft Foundry 模型目錄，並使用
  以下 `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` 環境變數。
- **`.env.copy`, `AGENTS.md`，而供應商文件** 已更新，以反映 Azure OpenAI 現已成為 Microsoft Foundry 的一部分
  ，而預設 API 版本亦已升級至 `2024-10-21`.
- **TypeScript 範例** (第 06、07、08、11 課) 已從已棄用的 `@azure/openai`
  Beta SDK 遷移至 `openai` 套件 (聊天應用程式使用 Responses API；搜尋應用程式則使用
  embeddings 用戶端).
- **..NET 筆記本** (`dotnet/*.dib`) 統一使用 `Azure.AI.OpenAI` **2.1.0**: 第 06 和 07 課
  使用 `ChatClient` API，第 08 課使用 `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)，而
  第 09 課使用 `ImageClient` (`GenerateImage`) 配合 `gpt-image-1`，取代舊有的
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` 自 `1.0.0-beta.9`.
- <strong>產品名稱更新</strong>: "Azure AI Studio」 / 「Azure AI Foundry」→ **Microsoft Foundry**
  (第 14、16、17 課) 及「Bing」→ **Microsoft Copilot** (第 12 課)，當中所指的是
  目前的產品。
- **DevContainer** (`.devcontainer/`) 現已隨附 Pylance、Black、Ruff、ESLint、Prettier 和 Copilot
  擴充功能、啟用儲存時自動格式化，並安裝 `ruff`, `black`, `mypy`，而 `pytest` CI 檢查亦可在本機重現。
  CI 檢查可以在本機重現。
- <strong>圖像生成</strong> (第 09 課) 建議使用 `gpt-image-1` 作為 Azure 的選項 (Azure 目錄已移除
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** 已更新，以反映已完成的工作 (API 遷移、CI、
  DevContainer、測試) 及目前資訊 (翻譯由
  Azure Co-op Translator 自動產生；Assistants API 已由 Responses API 取代).

### 修正

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` 現在會傳回
  空字串，不會再因輸入只包含空白字元而觸發「太短」錯誤 (與
  `None` 情況一致)。新測試套件已找到並涵蓋此問題。
- **第 09 課圖像範例** — 修正實際錯誤： `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  以及一個與 `openai` 模組同名的變數。
- **第 15 課 RAG 筆記本** — 修復用戶端設定、以 `DataFrame.append`
  取代已移除的 `pd.concat`，並更新舊版 SDK 的用法。
- 已棄用及 / 已退役的模型名稱 (`gpt-3.5-turbo`, `gpt-35-turbo`) 已替換為 `gpt-4o-mini`
  現行範例中使用的名稱；第 18 課的歷史微調輸出則予以保留並加上註解
  而非改寫。

### 已棄用 / 備註

- **Microsoft Foundry Models 範例** 使用 `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — 而 `githubmodels-*` 和 `js-githubmodels` 範例以及第 19、20
  和 21 課 — 仍使用 Model Inference API，該 API <strong>不</strong> 支援 Responses API。這些內容
  特意保留使用該 SDK。
- `AzureOpenAI()` 在仍然適用的地方特意保留 (embeddings 和圖像生成),
  ，因為這些工作流程並非 Responses API 遷移的一部分。
- `text-embedding-ada-002` 若預先計算的 embedding 索引依賴這些參照，便會予以保留。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->