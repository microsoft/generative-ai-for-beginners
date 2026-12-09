# 變更記錄

本檔案記錄了 Generative AI for Beginners 課程所有值得注意的變更。

格式以 [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)為基礎。由於這是
學習課程，而非有版本控制的軟件套件，因此項目按日期分組。

## [2026-12-04] — 更新第 17 課：代理程式開發

### 變更

- 將 Microsoft Agent Framework 設為第 17 課的主要框架，取代舊有的
  executor 和研究專案教學內容，改用 Foundry Models、受管理的代理程式
  生命週期、工具權限、可觀測性，以及教育初創公司的工作流程。
- 新增固定使用 Python 3.11+ 的範例，以及採用 Entra ID、具型別工具
  和持久化工作階段的 .NET 對應版本；更新共用設定指引和圖片替代文字。
- 已標示需要重新產生翻譯和圖片中繼資料的內容，以便重新執行工作流程；
  已翻譯的檔案維持不變。

## [2026-11-03] — 遷移離開已退役的 Azure AI Inference SDK

### 變更

- beta 版 `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK 已於
  [2026-08-26 退役](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  第 04、06、07、08、11 和 21 課的 Microsoft Foundry Models 範例 (`githubmodels-*` 和
  `js-githubmodels`) 現已改用穩定版 `openai` SDK，並以 Foundry `/openai/v1/` 端點：
  `client.responses.create()` 用於 `gpt-5-mini`，以及 `client.chat.completions.create()` 用於
  Llama `temperature` 示範和第 21 課的 Llama 模型。第 11 課的 JS 工具呼叫範例現已使用
  Responses API `function_call` / `function_call_output` 項目。
- `AZURE_INFERENCE_ENDPOINT` 現為 Foundry 資源基底 URL
  (`https://<resource-name>.services.ai.azure.com`，不再需要 `/models` 後綴)；範例會加上 `/openai/v1/`.
- 移除了 `azure-ai-inference` 和 `requirements.txt`, `pyproject.toml`，以及開發容器
  環境中的設定，並從根目錄的 `@azure-rest/ai-inference` / `@azure/core-auth` 和
  `js-githubmodels` `package.json` 檔案中移除。將 Python `openai` 最低版本提高至 `>=1.66.0` (Responses API).

## [2026-07-16] — 內容驗證 + 第 09 課圖片素材

### 變更

- **第 10 課 (低程式碼 AI 應用程式):** 更新了兩個已失效的 `docs.microsoft.com/powerapps/...` Dataverse
  連結，改為目前 `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (已驗證有效的連結).
- **第 17 課 (AI 代理程式):** 更新了一個過時的模型範例 (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) 和 Agent Framework 範例中的佔位部署名稱
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **根目錄 `README.md`:** 補上遺漏的 `?WT.mc_id=academic-105485-koreyst` 追蹤 ID 至
  *Microsoft for Startups* 連結。
- **第 09 課圖片素材** 使用 `gpt-image` 模型重新產生： `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`，以及
  `images/startup.png` (編輯範例的前後對照圖片，透過真實的/呼叫，配合產生的遮罩製作
  `client.images.edit` 呼叫).

### 已驗證

- 審核了第 01、03、05、12、14 和 16 課的 README——全部內容均為最新 (Microsoft Foundry 名稱和連結正確
  ；無需變更。)。
- 對儲存庫中全部 41 個 Markdown 檔案執行完整驗證 (不包括翻譯) 檢查
  已棄用的文件路徑、 `/en-us/` Microsoft 地區設定、過時的產品/模型名稱、缺少的追蹤
  ID 和失效的相對連結/圖片。只有一項 *Microsoft for Startups* 追蹤 ID 缺漏需要處理；
  其餘所有標示均確認為誤報 (自動產生的翻譯連結、
  已註解的佔位內容，以及第三方 `/en/` 結構性 URL).

## [2026-07-15] — 第 09 課 (圖片應用程式) GPT Image Models 改寫

### 變更

- **改寫了第 09 課「建構圖像生成應用程式」"** 以配合目前的 **`gpt-image`**
  模型系列 (預設值 **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` 亦已正式推出 (GA))，並取代
  舊有的 DALL·E 2/和 3 內容。主要修正：
  - `gpt-image` 模型會以 **base64 (`b64_json`)**, 格式傳回圖片，而非 URL。已更新所有範例，改為
    `base64.b64decode(...)` 而非下載 `url` 。 `requests`.
  - 將圖片 API 版本提升至 `2025-04-01-preview`.
  - 移除了虛構的「temperature」章節 (圖像模型不接受此參數 `temperature`) ，並將
    只適用於 DALL·E-2 的圖像 <strong>變體</strong> 內容改為 <strong>圖像編輯</strong> (遮罩/修補) 章節。
  - 已更新 `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`，包括兩個
    作業筆記本 (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)，以及 .NET `.dib` 筆記本。

### 已移除

- 刪除了過時的 `python/aoai-app-variation.py` 和 `python/oai-app-variation.py` 範例
  (`images.create_variation` 只適用於 DALL·E-2，且不受 `gpt-image`).
- 刪除了與已移除的 temperature 比較章節相關的 4 個孤立圖片素材
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- 移除了不必要的 `requests` 相依性，並從課程的 Python 範例和 requirements 中移除。

### 已驗證

- 已對已部署的 `aoai-app.py` 模型執行端對端測試，並確認 base64 `gpt-image-1.5` 解碼
  儲存流程會產生 PNG。已確認筆記本是有效的 JSON。/。

## [2026-07-14] — 預設模型更新 + 推理模型指引

### 變更

- **預設聊天模型 `gpt-4o-mini` → `gpt-5-mini`** 已在課程中可執行的範例、
  文件和設定中全面更新。此變更是基於模型生命週期狀態：在 Microsoft Foundry 上，
  `gpt-4o-mini` (將於 2026-10-01 退役) 而整個 `gpt-4.1` 系列 (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`將於 2026-10-14 退役) 正處於 <strong>棄用中</strong>, ；而 **GPT-5 系列
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) 已正式推出 (GA)** (，並將於 2027-02-06 退役)。已更新：
  - `.env.copy`, `00-course-setup/03-providers.md` (建議的部署設定和 `az cognitiveservices`
    部署命令)，以及第 04、06、07 和 15 課的 README。
  - 第 06 課的 Python 範例 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) 和第 08 課的指令碼。
  - TypeScript / 第 06、07 和 11 課的 JavaScript 範例，以及 `.dib` .NET 筆記本，涵蓋
    第 06 和 07 課。
  - 第 04、06、07 和 11 課的作業筆記本 (程式碼儲存格)，以及 `shared/python/api_utils.py`
    docstring 範例。
- **推理模型參數指引 (新).** `gpt-5-mini` 屬於 <em>推理</em> 模型：它 <strong>不</strong>
  支援 `temperature`/`top_p`，而是使用 `max_completion_tokens` (聊天完成) /
  `max_output_tokens` (Responses API) 取代 `max_tokens`。因此：
  - 已移除 `temperature`/`top_p`/`max_tokens` 這些參數，相關範例現已預設使用 `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`；以及第 15 課 RAG README).
  - 新增了 **"推理模型不使用 `temperature`"** 備註至第 06 課，說明
    推理模型透過以下方式引導： **提示工程 + 推理控制** 而非
    取樣參數，而 `temperature`/`top_p` 對非推理模型仍然有效
    (GPT-4.x、Mistral、Llama、Phi、開放模型).
- **`gpt-5-mini` 不會用於微調教學 (第 18 課).** GPT-5 只支援
  強化微調 (RFT)；第 18 課的監督式微調 (SFT) 教學流程仍使用
  `gpt-4.1-mini`，此方法支援 SFT/和 DPO。
- **Temperature 示範使用 Llama 模型.** 為了教學示範 `temperature` (推理模型
  會拒絕哪些內容)，我們透過 Foundry Models 端點使用 `Llama-3.3-70B-Instruct` 模型。新增了變數
  `AZURE_INFERENCE_CHAT_MODEL` 至 `.env.copy`；第 04 課的/06 `githubmodels` 筆記本和
  範例會讀取該變數 `06` `js-githubmodels` ，並在未設定時 (回退至 `Llama-3.3-70B-Instruct`) ，同時保留其
  `temperature`/`top_p`/`max_tokens` 示範。
- **JS / 和 .NET 範例已更新至 GPT-5.** 已移除 `temperature`/`top_p`/`max_tokens` GPT-5 範例中的
  樣本 (`06` `recipe-app` TypeScript、 `06` `.dib` .NET——此變更亦提升了 `MaxOutputTokenCount`
  以免推理輸出遭到截斷)。 `06` `js-githubmodels` 範例現改用 Llama，以保留其
  temperature 示範。 `.dib` 備註指出 `Azure.AI.Inference` + Llama 模型是
  在 .NET 中示範 `Temperature` 的做法。
- 保留 `gpt-4o-mini` / `gpt-5-mini` 仍然準確的內容： `tiktoken` token 編碼
  參考資料、模型目錄可用性清單，以及第 02 課的語音模型 (`gpt-4o-transcribe`).
- 第 20 課的 (Mistral) 和第 21 課的 (Meta) 範例保留 `temperature`/`max_tokens` ，因為它們使用
  Mistral/和 Llama 模型，這些模型支援相關參數。

## [2026-07-06] — 內容現代化更新

全面更新課程內容，確保其符合 2026 年的最新情況：採用現代 API、目前的產品名稱和
模型名稱、更新供應商指引，以及新的開發人員體驗工具。

### 新增

- **Microsoft Agent Framework** 章節至第 `17-ai-agents` 課，涵蓋單一聊天代理程式、
  工具/函式呼叫、Azure OpenAI (Microsoft Foundry) 設定，以及多代理程式
  工作流程協調 (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** 列為離線 / 裝置端供應商 (，與 Ollama 並列) 於
  `00-course-setup/03-providers.md` 和第 `19-slm`.
- <strong>持續整合工作流程</strong>:
  - `.github/workflows/code-quality.yml` — 強制執行 Ruff + Black (於受維護的 `shared/`
    模組，並以建議方式套用至課程其餘部分)；另加入建議性 ESLint 檢查，以及 pytest 工作。
  - `.github/workflows/security.yml` — CodeQL 分析 (Python + JavaScript/TypeScript) 以及
    在提取要求中進行相依性審查。
- <strong>測試套件</strong> 使用 `tests/` — 41 個 pytest 測試，涵蓋共用公用程式模組。
- **Azure OpenAI → Responses API 遷移技能** 已在
  `.github/skills/azure-openai-to-responses/` 使用，以協助 API 遷移。

### 變更

- **Chat Completions API → Responses API** 已套用至所有 Python 和 TypeScript 聊天範例
  (`client.responses.create(...)` → `response.output_text`)，包括第 04、06、07、11 課，
  15 和 18 課，以及其 README。
- **GitHub Models → Microsoft Foundry Models** 在正文、連結及範例中。GitHub Models
  將於 2026 年 7 月底停止服務；範例現已指向 Microsoft Foundry 模型目錄，並使用
  以下 `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` 環境變數。
- **`.env.copy`, `AGENTS.md`及提供者文件** 已更新，以反映 Azure OpenAI 現已成為 Microsoft Foundry 的一部分
  ，而預設 API 版本亦已升級至 `2024-10-21`.
- **TypeScript 範例** (課程 06、07、08、11) 已從已棄用的 `@azure/openai`
  Beta SDK 遷移至 `openai` 套件 (聊天應用程式使用 Responses API；搜尋應用程式則使用
  嵌入向量用戶端).
- **.NET 筆記本** (`dotnet/*.dib`) 已統一使用 `Azure.AI.OpenAI` **2.1.0**: 課程 06 和 07
  使用 `ChatClient` API，課程 08 使用 `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)，而
  課程 09 使用 `ImageClient` (`GenerateImage`) 搭配 `gpt-image-1`，取代舊有的
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` 。 `1.0.0-beta.9`.
- <strong>產品名稱更新</strong>: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (課程 14、16、17) 及「Bing」→ **Microsoft Copilot** (課程 12)，用以指稱
  現有產品。
- **DevContainer** (`.devcontainer/`) 現已隨附 Pylance、Black、Ruff、ESLint、Prettier 和 Copilot
  擴充功能，啟用儲存時格式化，並安裝 `ruff`, `black`, `mypy`，以及 `pytest` 以便 CI
  檢查可在本機重現。
- <strong>圖像生成</strong> (課程 09) 建議使用 `gpt-image-1` 以配合 Azure (Azure 目錄已移除
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** 已更新，以反映已完成的工作 (API 遷移、CI、
  DevContainer、測試) 及最新資訊 (翻譯由 Azure Co-op Translator 自動產生；Assistants API 已由 Responses API 取代
  ；翻譯由 Azure Co-op Translator 自動產生；Assistants API 已由 Responses API 取代).

### 修正

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` 現會傳回一個
  空字串作為僅包含空白字元的輸入結果，而不會引發「太短」錯誤 (與該
  `None` 情況一致)。新測試套件已發現並涵蓋此問題。
- **課程 09 的圖像範例** — 修正了實際錯誤： `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  以及一個遮蔽了 `openai` 模組的變數
- **課程 15 的 RAG 筆記本** — 修復用戶端設定，並以 `DataFrame.append`
  取代已移除的 `pd.concat`，以及更新舊版 SDK 的用法。
- 已棄用的 / 已退役模型名稱 (`gpt-3.5-turbo`, `gpt-35-turbo`) 已在現行範例中替換為 `gpt-4o-mini`
  ；課程 18 中歷史性的微調輸出則予以保留並加上註釋
  ，而非改寫。

### 已棄用 / 備註

- **Microsoft Foundry Models 範例** 使用 `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) 的 `githubmodels-*` 及 `js-githubmodels` 範例和課程 19、20
  和 21 — 仍使用 Model Inference API，該 API <strong>不</strong> 支援 Responses API。這些範例
  刻意繼續使用該 SDK。
- `AzureOpenAI()` 在仍然適用的情況下會刻意保留 (嵌入向量和圖像生成),
  ，因為這些工作流程不屬於 Responses API 遷移的範圍。
- `text-embedding-ada-002` 若預先計算的嵌入向量索引依賴這些參照，便會予以保留。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->