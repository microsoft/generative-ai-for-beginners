# 變更記錄

本檔案記錄了 Generative AI for Beginners 課程中所有值得注意的變更。

格式以 [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)為基礎。由於這是
學習課程，而非有版本控制的軟件套件，因此按日期整理各項記錄。

## [2026-12-04] — 更新第 17 課的智能代理開發

### 變更

- 將 Microsoft Agent Framework 設為第 17 課的主要框架，取代舊有的
  executor 和研究項目教學，改為介紹 Foundry Models、受管理的智能代理
  生命週期、工具權限、可觀測性，以及教育初創企業工作流程。
- 新增固定使用 Python 3.11+ 的範例，以及使用 Entra ID、型別化工具
  和持續保存的工作階段的 .NET 對應版本；更新共用設定指南和圖片替代文字。
- 標示需要透過工作流程重新產生的自動翻譯和圖片中繼資料；
  已翻譯檔案維持不變。

## [2026-11-03] — 停用已退役的 Azure AI Inference SDK

### 變更

- Beta 版 `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK 已於
  [2026-08-26 退役](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  第 04、06、07、08、11 和 21 課中的 Microsoft Foundry Models 範例 (`githubmodels-*` 以及
  `js-githubmodels`) 現已改用穩定版 `openai` SDK，並使用 Foundry `/openai/v1/` 端點：
  `client.responses.create()` 用於 `gpt-5-mini`，以及 `client.chat.completions.create()` 用於
  Llama `temperature` 示範和第 21 課的 Llama 模型。第 11 課的 JS 工具呼叫範例現已使用
  Responses API `function_call` / `function_call_output` 項目。
- `AZURE_INFERENCE_ENDPOINT` 現為 Foundry 資源的基本 URL
  (`https://<resource-name>.services.ai.azure.com`，不再需要 `/models` 後綴)；範例會附加 `/openai/v1/`.
- 從 `azure-ai-inference` 移除 `requirements.txt`, `pyproject.toml`，並從開發容器
  環境中移除，也從根目錄和 `@azure-rest/ai-inference` / `@azure/core-auth` 檔案中移除。將 Python
  `js-githubmodels` `package.json` 最低版本要求提高至 `openai` 。 `>=1.66.0` (Responses API).

## [2026-07-16] — 內容驗證及第 09 課圖片素材

### 變更

- **第 10 課 (低程式碼 AI 應用程式):** 更新了兩個已退役的 `docs.microsoft.com/powerapps/...` Dataverse
  連結，改為目前有效的 `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (已確認可用).
- **第 17 課 (AI 智能代理):** 更新了過時的模型範例 (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) 及 Agent Framework 範例中的佔位部署名稱
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **根目錄 `README.md`:** 補上遺漏的 `?WT.mc_id=academic-105485-koreyst` 追蹤 ID 至
  *Microsoft for Startups* 連結。
- **第 09 課圖片素材** 使用此模型重新產生： `gpt-image` 模型： `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`，並且
  `images/startup.png` (編輯範例中的前後/對比圖片是透過實際
  `client.images.edit` 呼叫及生成的遮罩製作。).

### 已驗證

- 已審核第 01、03、05、12、14 和 16 課的 README — 全部均為最新內容 (採用正確的 Microsoft Foundry
  名稱及連結)；無需變更。
- 已對儲存庫內全部 41 個 Markdown 檔案執行完整驗證 (不包括翻譯檔) 檢查
  已棄用的文件路徑、 `/en-us/` Microsoft 地區設定、過時的產品/模型名稱、遺漏的追蹤
  ID 及失效的相對連結/和圖片。唯一 *Microsoft for Startups* 追蹤 ID 遺漏問題
  需要處理；其餘所有標示均確認為誤報 (自動產生的翻譯連結、
  已註解的佔位內容，以及第三方 `/en/` 結構網址).

## [2026-07-15] — 第 09 課 (圖片應用程式) 改寫以採用 GPT Image Models

### 變更

- **以目前的「Building Image Generation Applications」改寫第 09 課"** 系列 **`gpt-image`**
  模型 (預設 **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` 亦已正式推出)，並取代
  舊有的 DALL·E 2/3 內容。主要修正如下：
  - `gpt-image` 模型會以 **base64 (`b64_json`)**, 傳回圖片，而非 URL。所有範例均已更新為使用
    `base64.b64decode(...)` 而非下載 `url` ，並使用 `requests`.
  - 將圖片 API 版本更新至 `2025-04-01-preview`.
  - 移除虛構的「temperature」章節 (圖片模型不接受 `temperature`) ，並將
    僅限 DALL·E 2 的圖片 <strong>變化</strong> 內容改為 <strong>圖片編輯</strong> (遮罩/修補) 章節。
  - 已更新 `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`，包括
    作業筆記本 (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)以及 .NET `.dib` 筆記本。

### 已移除

- 刪除了已過時的 `python/aoai-app-variation.py` 及 `python/oai-app-variation.py` 範例
  (`images.create_variation` 只適用於 DALL·E 2，且不受 `gpt-image`).
- 刪除了與已移除的 temperature 比較章節相關的 4 個孤立圖片素材
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- 移除了不必要的 `requests` 相依項目，涵蓋課程中的 Python 範例和 requirements。

### 已驗證

- 已在已部署的 `aoai-app.py` 模型上完成端對端測試 `gpt-image-1.5` ，並確認 base64
  解碼/和儲存流程可產生 PNG。已確認筆記本為有效的 JSON。

## [2026-07-14] — 預設模型更新及推理模型指南

### 變更

- **預設聊天模型 `gpt-4o-mini` → `gpt-5-mini`** 已更新課程中可執行的範例，
  文件及設定。這是根據模型生命週期狀態作出的調整：在 Microsoft Foundry 上，
  `gpt-4o-mini` (將於 2026-10-01 退役) 而整個 `gpt-4.1` 系列 (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`將於 2026-10-14 退役) 即將 <strong>淘汰</strong>, ；而 **GPT-5 系列
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) 則已正式推出** (將於 2027-02-06 退役)。已更新：
  - `.env.copy`, `00-course-setup/03-providers.md` (建議的部署方式及 `az cognitiveservices`
    部署命令)，以及第 04、06、07 和 15 課的 README。
  - 第 06 課的 Python 範例 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) 及第 08 課的指令碼。
  - TypeScript / 第 06、07 和 11 課的 JavaScript 範例，以及 `.dib` 以下 .NET 筆記本：
    第 06 和 07 課。
  - 第 04、06、07 和 11 課的作業筆記本 (程式碼儲存格)，以及 `shared/python/api_utils.py`
    文件字串範例。
- **推理模型參數指南 (新).** `gpt-5-mini` 屬於 <em>推理</em> 模型：它 <strong>不</strong>
  支援 `temperature`/`top_p`，而是使用 `max_completion_tokens` (聊天完成) /
  `max_output_tokens` (Responses API) 代替 `max_tokens`。因此：
  - 已移除 `temperature`/`top_p`/`max_tokens` 這些參數，現時預設使用 `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`的範例，以及第 15 課 RAG README).
  - 新增了 **"推理模型不使用 `temperature`"** 說明至第 06 課，解釋
    推理模型透過 <strong>提示工程及推理控制</strong> 而非
    取樣參數來引導，而 `temperature`/`top_p` 在非推理模型上仍然有效
    (GPT-4.x、Mistral、Llama、Phi、開放模型).
- **`gpt-5-mini` 不會用於微調教學 (第 18 課).** GPT-5 只支援
  強化微調 (RFT)；第 18 課的監督式微調 (SFT) 教學仍保留
  `gpt-4.1-mini`，它支援 SFT/DPO。
- **Temperature 示範使用 Llama 模型.** 為了繼續示範 `temperature` (哪些推理模型
  會拒絕)，範例透過 Foundry Models 端點使用 `Llama-3.3-70B-Instruct` 模型。新增了變數
  `AZURE_INFERENCE_CHAT_MODEL` 至 `.env.copy`；第 04 課的/06 `githubmodels` 筆記本和
  範例會讀取該變數 `06` `js-githubmodels` ，並 (回退至 `Llama-3.3-70B-Instruct`) ，同時保留其
  `temperature`/`top_p`/`max_tokens` 示範。
- **JS / 及 .NET 範例已更新為 GPT-5.** 已從 GPT-5 範例中 `temperature`/`top_p`/`max_tokens` 移除
  這些參數 (`06` `recipe-app` TypeScript、 `06` `.dib` .NET 範例也提高了 `MaxOutputTokenCount`
  ，以免推理輸出遭截斷)。 `06` `js-githubmodels` 範例現改用 Llama，以保留其
  temperature 示範。 `.dib` 說明指出， `Azure.AI.Inference` 配合 Llama 模型是
  示範 `Temperature` 在 .NET 中的做法。
- 保留 `gpt-4o-mini` / `gpt-5-mini` 仍然準確的內容： `tiktoken` token 編碼
  參考資料、模型目錄的可用性清單，以及第 02 課的語音模型 (`gpt-4o-transcribe`).
- 第 20 課的 (Mistral) 和第 21 課的 (Meta) 範例仍使用 `temperature`/`max_tokens` ，因為它們使用
  Mistral/Llama 模型，這些模型支援相關參數。

## [2026-07-06] — 內容現代化更新

全面更新課程，確保內容符合 2026 年的最新情況：採用現代 API、目前的產品和
模型名稱、更新供應商指南，以及全新的開發人員體驗工具。

### 新增

- **Microsoft Agent Framework** 章節至第 `17-ai-agents` 課，內容涵蓋單一聊天智能代理、
  工具、/函式呼叫、Azure OpenAI (Microsoft Foundry) 設定，以及多智能代理
  工作流程協調 (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** 說明為可離線使用的 / 裝置端供應商 (，與 Ollama 並列) 於
  `00-course-setup/03-providers.md` 及第 `19-slm`.
- <strong>持續整合工作流程</strong>:
  - `.github/workflows/code-quality.yml` — 強制使用 Ruff + Black (檢查受維護的 `shared/`
    模組，並對課程其餘部分提供建議)，另執行建議性 ESLint 檢查及 pytest 工作。
  - `.github/workflows/security.yml` — CodeQL 分析 (Python + JavaScript/TypeScript) 以及
    在提取要求中進行相依項目審查。
- <strong>測試套件</strong> 使用 `tests/` — 41 個 pytest 測試，涵蓋共用工具模組。
- **Azure OpenAI → Responses API 遷移技能** 在
  `.github/skills/azure-openai-to-responses/` 下使用，以指引 API 遷移。

### 變更

- **Chat Completions API → Responses API** 已套用於所有 Python 和 TypeScript 聊天範例
  (`client.responses.create(...)` → `response.output_text`)，包括第 04、06、07、11 課，
  以及第 15 和 18 課，連同相關 README。
- **GitHub Models → Microsoft Foundry Models** 在正文、連結和範例中。GitHub Models
  將於 2026 年 7 月底退役；範例現改為指向 Microsoft Foundry 模型目錄，並使用
  以下 `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` 環境變數。
- **`.env.copy`, `AGENTS.md`，以及供應商文件** 已更新，以反映 Azure OpenAI 現已成為 Microsoft Foundry 的一部分
  ，而預設 API 版本已升級至 `2024-10-21`.
- **TypeScript 範例** (課程 06、07、08、11) 已不再使用已棄用的 `@azure/openai`
  beta SDK，改用 `openai` 套件 (聊天應用程式使用 Responses API；搜尋應用程式使用
  embeddings 用戶端).
- **..NET 筆記本** (`dotnet/*.dib`) 統一使用 `Azure.AI.OpenAI` **2.1.0**: 課程 06 和 07
  使用 `ChatClient` API，課程 08 使用 `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)，而
  課程 09 使用 `ImageClient` (`GenerateImage`) 搭配 `gpt-image-1`，取代舊版
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` 的 `1.0.0-beta.9`.
- <strong>產品名稱現代化</strong>: "Azure AI Studio / Azure AI Foundry」→ **Microsoft Foundry**
  (課程 14、16、17) 和「Bing」→ **Microsoft Copilot** (課程 12)，上述名稱所指的是
  現有產品。
- **DevContainer** (`.devcontainer/`) 現隨附 Pylance、Black、Ruff、ESLint、Prettier 和 Copilot
  擴充功能，啟用儲存時格式化，並安裝 `ruff`, `black`, `mypy`，以及 `pytest` 因此 CI
  檢查可在本機重現。
- <strong>映像生成</strong> (課程 09) 建議 `gpt-image-1` 用於 Azure (Azure 目錄已下架
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** 已更新，以反映已完成的工作 (API 遷移、CI、
  DevContainer、測試) 及最新資訊 (翻譯由
  Azure Co-op Translator 自動產生；Assistants API 已由 Responses API 取代).

### 修正

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` 現在會為
  只包含空格的輸入傳回空字串，而不會引發「過短」錯誤 (與
  `None` 情況一致)。新測試套件已找到並涵蓋此問題。
- **課程 09 的映像範例** — 修正了實際存在的錯誤： `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  以及一個遮蔽了 `openai` 模組的變數。
- **課程 15 的 RAG 筆記本** — 修復用戶端設定，將已移除的 `DataFrame.append`
  替換為 `pd.concat`，並更新舊版 SDK 的用法。
- 已棄用的 / 已退役模型名稱 (`gpt-3.5-turbo`, `gpt-35-turbo`) 已替換為 `gpt-4o-mini`
  目前使用的範例；課程 18 中歷史上的微調輸出則予以保留並加上註釋
  而非改寫。

### 已棄用 / 備註

- **Microsoft Foundry Models 範例** 使用 `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` 以及 `js-githubmodels` 範例和課程 19、20、
  和 21 仍使用 Model Inference API，該 API <strong>不</strong> 支援 Responses API。這些範例
  刻意保留使用該 SDK。
- `AzureOpenAI()` 仍適用時會刻意保留 (embeddings 和映像生成),
  ，因為這些工作流程不屬於 Responses API 遷移的範圍。
- `text-embedding-ada-002` 若預先計算的 embedding 索引仍依賴相關參照，便會予以保留。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->