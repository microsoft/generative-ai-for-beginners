# 變更紀錄

本檔案記錄了 Generative AI for Beginners 課程的所有重要變更。

格式依據 [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)。由於這是
學習課程，而非採用版本管理的軟體套件，因此項目依日期分組。

## [2026-12-04] — 更新第 17 課：代理程式開發

### 變更

- 將 Microsoft Agent Framework 設為第 17 課的主要框架，取代舊版
  executor 和研究專案教學，改採 Foundry Models、受管理的代理程式
  生命週期、工具權限、可觀測性，以及教育新創公司的工作流程。
- 新增固定使用 Python 3.11+ 的範例，以及使用 Entra ID、具型別的工具
  和持續儲存工作階段的 .NET 對應範例；更新共用設定指南和圖片替代文字。
- 標示需要重新產生工作流程的翻譯內容和圖片中繼資料；
  翻譯檔案維持不變。

## [2026-11-03] — 停用已退役的 Azure AI Inference SDK

### 變更

- beta 版 `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK 已於
  [2026-08-26 退役](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  第 04、06、07、08、11 和 21 課中的 Microsoft Foundry Models 範例 (`githubmodels-*` 和
  `js-githubmodels`) 現在改用穩定版 `openai` SDK，並以 Foundry `/openai/v1/` 端點：
  `client.responses.create()` 用於 `gpt-5-mini`，以及 `client.chat.completions.create()` 用於
  Llama `temperature` 示範和第 21 課的 Llama 模型。第 11 課的 JS 工具呼叫範例現在使用
  Responses API `function_call` / `function_call_output` 項目。
- `AZURE_INFERENCE_ENDPOINT` 現在是 Foundry 資源的基底 URL
  (`https://<resource-name>.services.ai.azure.com`，不含 `/models` 尾碼)；範例會附加 `/openai/v1/`.
- 移除 `azure-ai-inference` 自 `requirements.txt`, `pyproject.toml`和開發容器
  環境中移除，並從根目錄的 `@azure-rest/ai-inference` / `@azure/core-auth` 和
  `js-githubmodels` `package.json` 檔案中移除。將 Python `openai` 最低版本提高至 `>=1.66.0` (Responses API).

## [2026-07-16] — 內容驗證與第 09 課圖片素材

### 變更

- **第 10 課 (低程式碼 AI 應用程式):** 更新了兩個已退役的 `docs.microsoft.com/powerapps/...` Dataverse
  連結，改為目前有效的 `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (已確認可正常使用的).
- **第 17 課 (AI 代理程式):** 更新過時的模型範例 (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) 以及 Agent Framework 範例中的佔位部署名稱
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **根目錄 `README.md`:** 補上缺少的 `?WT.mc_id=academic-105485-koreyst` 追蹤 ID 至
  *Microsoft for Startups* 連結。
- **第 09 課圖片素材** 使用以下 `gpt-image` 模型重新產生： `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`，以及
  `images/startup.png` (編輯範例中的修改前/修改後圖片組是透過實際
  `client.images.edit` 呼叫搭配產生的遮罩製作).

### 已驗證

- 稽核第 01、03、05、12、14 和 16 課的 README——內容皆為最新 (Microsoft Foundry 名稱和連結均正確
  命名和連結)；無須變更。
- 對儲存庫內全部 41 個 Markdown 檔案執行完整驗證 (不含翻譯檔) 檢查是否有
  已淘汰的文件路徑、 `/en-us/` Microsoft 地區設定、過時的產品/模型名稱、缺少的追蹤
  ID，以及損壞的相對連結和/圖片。只有一處 *Microsoft for Startups* 追蹤 ID 遺漏需要處理；
  其餘標記均確認為誤判 (自動產生的翻譯連結、
  註解掉的佔位內容，以及第三方 `/en/` 結構性 URL).

## [2026-07-15] — 第 09 課 (圖片應用程式) 改寫為 GPT Image 模型

### 變更

- **改寫第 09 課〈建置影像生成應用程式"** ，改用目前的 **`gpt-image`**
  模型系列 (預設模型 **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` 也已正式推出)，並取代
  舊版 DALL·E 2/和 3 的內容。主要修正：
  - `gpt-image` 模型會以 base64 傳回圖片， **base64 (`b64_json`)**, 而非 URL。所有範例均已更新，改用
    `base64.b64decode(...)` 而不是下載 `url` 搭配 `requests`.
  - 將影像 API 版本更新為 `2025-04-01-preview`.
  - 移除虛構的「temperature」章節 (影像模型不接受此參數 `temperature`) 並將
    僅適用於 DALL·E-2 的影像 <strong>變化</strong> 內容改為 <strong>影像編輯</strong> (遮罩/修補) 章節。
  - 已更新 `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`、兩份
    作業筆記本 (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)以及 .NET `.dib` 筆記本。

### 已移除

- 刪除過時的 `python/aoai-app-variation.py` 和 `python/oai-app-variation.py` 範例
  (`images.create_variation` 僅適用於 DALL·E-2，且不受 `gpt-image`).
- 刪除與已移除的 temperature 比較章節相關的 4 個孤立圖片素材
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- 移除不必要的 `requests` 依賴項，並從本課的 Python 範例和 requirements 中刪除。

### 已驗證

- 使用已部署的 `aoai-app.py` 模型進行端對端測試，並確認 base64 `gpt-image-1.5` 解碼
  和/儲存流程會產生 PNG。並確認筆記本是有效的 JSON。

## [2026-07-14] — 更新預設模型與推理模型指南

### 變更

- **預設聊天模型 `gpt-4o-mini` → `gpt-5-mini`** 已套用至課程中可執行的範例、
  文件和設定。這項調整是根據模型生命週期狀態而進行：在 Microsoft Foundry 上，
  `gpt-4o-mini` (將於 2026-10-01 退役) 而整個 `gpt-4.1` 系列 (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`將於 2026-10-14 退役) ；這些模型正 <strong>逐步淘汰</strong>, ，而 **GPT-5 系列
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) 已正式推出** (將於 2027-02-06 退役)。更新項目：
  - `.env.copy`, `00-course-setup/03-providers.md` (建議的部署名稱和 `az cognitiveservices`
    部署命令)，以及第 04、06、07 和 15 課的 README。
  - 第 06 課的 Python 範例 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) 以及第 08 課的指令碼。
  - TypeScript / 第 06、07 和 11 課的 JavaScript 範例，以及 `.dib` .NET 筆記本
    第 06 和 07 課。
  - 第 04、06、07 和 11 課的作業筆記本 (程式碼儲存格)以及 `shared/python/api_utils.py`
    文件字串範例。
- **推理模型參數指南 (新).** `gpt-5-mini` 是 <em>推理</em> 模型：不 <strong>支援</strong>
  此參數 `temperature`/`top_p`，而是使用 `max_completion_tokens` (聊天完成 API) /
  `max_output_tokens` (Responses API) 來取代 `max_tokens`。因此：
  - 從範例中移除 `temperature`/`top_p`/`max_tokens` 這些範例現在預設使用 `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`，以及第 15 課的 RAG README).
  - 新增 **"推理模型不使用 `temperature`"** 說明至第 06 課，解釋
    推理模型是透過 <strong>提示工程與推理控制</strong> 來引導，而不是
    取樣參數；但 `temperature`/`top_p` 仍適用於非推理模型
    (GPT-4.x、Mistral、Llama、Phi、開放模型).
- **`gpt-5-mini` 未用於微調教學 (第 18 課).** GPT-5 僅支援
  強化微調 (RFT)；第 18 課的監督式微調 (SFT) 教學仍使用
  `gpt-4.1-mini`，因為它支援 SFT/和 DPO。
- **Temperature 示範使用 Llama 模型.** 為了繼續示範 `temperature` (推理模型
  拒絕的內容)，使用 `Llama-3.3-70B-Instruct` 模型透過 Foundry Models 端點進行呼叫。新增了
  `AZURE_INFERENCE_CHAT_MODEL` 環境變數至 `.env.copy`；第 04 課的/06 `githubmodels` 筆記本和
  該 `06` `js-githubmodels` 範例會讀取此變數 (並在沒有設定時使用 `Llama-3.3-70B-Instruct`) ，且保留其
  `temperature`/`top_p`/`max_tokens` 示範。
- **JS / 已更新 .NET 範例以使用 GPT-5.** 移除 `temperature`/`top_p`/`max_tokens` GPT-5 範例中的
  部分 (`06` `recipe-app` TypeScript、 `06` `.dib` .NET 範例——這也提高了 `MaxOutputTokenCount`
  確保推理輸出不會遭到截斷)。 `06` `js-githubmodels` 範例現在改用 Llama，以保留其
  temperature 示範。 `.dib` 說明 `Azure.AI.Inference` 搭配 Llama 模型是
  示範 `Temperature` 在 .NET 中的做法。
- 保留 `gpt-4o-mini` / `gpt-5-mini` 仍然正確的內容： `tiktoken` Token 編碼
  參考資料、模型目錄可用性清單，以及第 02 課的語音模型 (`gpt-4o-transcribe`).
- 第 20 課的 (Mistral) 和第 21 課的 (Meta) 範例保留 `temperature`/`max_tokens` ，因為目標模型是
  Mistral/和 Llama 模型，這些模型支援這些參數。

## [2026-07-06] — 內容現代化更新

全面更新課程內容，確保符合 2026 年的現況：採用現代化 API、目前的產品與
模型名稱、更新提供者指南，並加入全新的開發者體驗工具。

### 新增

- **Microsoft Agent Framework** 章節至第 `17-ai-agents` 課，涵蓋單一聊天代理程式、
  工具/函式呼叫、Azure OpenAI (和 Microsoft Foundry) 設定，以及多代理程式
  工作流程協調 (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** 說明為離線 / 裝置端提供者 (，與 Ollama 並列) 於
  `00-course-setup/03-providers.md` 和第 `19-slm`.
- <strong>持續整合工作流程</strong>:
  - `.github/workflows/code-quality.yml` — 強制使用 Ruff + Black (套用於維護中的 `shared/`
    模組，並在課程其餘部分採用建議性檢查)，另加入建議性的 ESLint 檢查，以及 pytest 工作。
  - `.github/workflows/security.yml` — CodeQL 分析 (Python + JavaScript/和 TypeScript) 程式碼
    與提取要求中的相依性檢查。
- <strong>測試套件</strong> 採用 `tests/` — 41 個 pytest 測試，涵蓋共用公用程式模組。
- **Azure OpenAI → Responses API 移轉技能** 採用
  `.github/skills/azure-openai-to-responses/` 協助進行 API 移轉。

### 變更

- **Chat Completions API → Responses API** 已套用至所有 Python 和 TypeScript 聊天範例
  (`client.responses.create(...)` → `response.output_text`)，包括第 04、06、07、11 課，
  以及第 15 和 18 課及其 README。
- **GitHub Models → Microsoft Foundry Models** ，涵蓋內文、連結和範例。GitHub Models
  將於 2026 年 7 月底停用；範例現在指向 Microsoft Foundry 模型目錄，並使用
  以下 `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` 環境變數。
- **`.env.copy`, `AGENTS.md`，以及供應商文件** 已更新，反映 Azure OpenAI 現為
  Microsoft Foundry 的一部分，且預設 API 版本已升至 `2024-10-21`.
- **TypeScript 範例** (第 06、07、08、11 課) 已從已淘汰的 `@azure/openai`
  Beta SDK 遷移至 `openai` 套件 (聊天應用程式使用 Responses API；搜尋應用程式使用
  嵌入用戶端).
- **.NET 筆記本** (`dotnet/*.dib`) 統一使用 `Azure.AI.OpenAI` **2.1.0**: 第 06 和 07 課
  使用 `ChatClient` API，第 08 課使用 `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)，而
  第 09 課使用 `ImageClient` (`GenerateImage`) 搭配 `gpt-image-1`，取代舊版的
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` ，原本來自 `1.0.0-beta.9`.
- <strong>產品名稱現代化</strong>: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (第 14、16、17 課) ，以及「Bing」→ **Microsoft Copilot** (第 12 課)，適用於這些名稱指的是
  目前產品的情況。
- **DevContainer** (`.devcontainer/`) 現在隨附 Pylance、Black、Ruff、ESLint、Prettier 和 Copilot
  擴充功能，啟用儲存時格式化，並安裝 `ruff`, `black`, `mypy`，以及 `pytest` ，讓 CI
  檢查可以在本機重現。
- <strong>影像生成</strong> (第 09 課) 建議在 Azure 上使用 `gpt-image-1` ， (Azure 目錄已移除
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** 已更新，以反映已完成的工作 (API 遷移、CI、
  DevContainer、測試) 以及目前的狀況 (翻譯由
  Azure Co-op Translator 自動產生；Assistants API 已由 Responses API 取代).

### 已修正

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` 現在會針對
  僅含空白字元的輸入傳回空字串，而不會引發「太短」錯誤 (與
  `None` 的情況一致)。此問題由新測試套件發現並納入測試。
- **第 09 課影像範例** — 修正了實際的錯誤： `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  以及一個會遮蔽 `openai` 模組的變數。
- **第 15 課 RAG 筆記本** — 修復用戶端設定，將已移除的 `DataFrame.append`
  替換為 `pd.concat`，並更新舊版 SDK 的使用方式。
- 已淘汰 / 停用的模型名稱 (`gpt-3.5-turbo`, `gpt-35-turbo`) 已替換為 `gpt-4o-mini`
  ，適用於目前使用中的範例；第 18 課的歷史微調輸出則予以保留並加註說明，
  而非重新改寫。

### 已淘汰 / 備註

- **Microsoft Foundry Models 範例** 使用 `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — 其中 `githubmodels-*` 和 `js-githubmodels` 範例及第 19、20、
  21 課——仍使用 Model Inference API，該 API <strong>不</strong> 支援 Responses API。這些範例
  刻意保留使用該 SDK。
- `AzureOpenAI()` 在仍適用的情況下刻意保留 (嵌入和影像生成),
  因為這些工作流程不屬於 Responses API 遷移的範圍。
- `text-embedding-ada-002` 的參照在預先計算的嵌入索引依賴這些參照時予以保留。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->