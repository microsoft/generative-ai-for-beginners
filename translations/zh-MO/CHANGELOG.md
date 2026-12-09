# 更新日誌

本文件記錄了 Generative AI for Beginners 課程的所有重要變更。

格式參照 [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)。由於這是一套
學習課程，而非按版本發佈的軟件套件，條目按日期分組。

## [2026-12-04] — 更新第 17 課的代理開發內容

### 變更

- 將 Microsoft Agent Framework 設為第 17 課的主要框架，以 Foundry Models、受管理的代理
  生命週期、工具權限、可觀測性及教育初創企業工作流程，取代舊有的
  執行器和研究專案教學。
- 新增鎖定版本的 Python 3.11+ 範例，以及使用 Entra ID、具型別工具
  和持久化會話的對應 .NET 範例；更新共用設定指引及圖片替代文字。
- 標記自動產生的翻譯和圖片中繼資料，以便透過工作流程重新產生；
  已翻譯的檔案維持不變。

## [2026-11-03] — 遷移離開已停用的 Azure AI Inference SDK

### 變更

- 測試版 `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK 已於
  [2026-08-26 停用](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  第 04、06、07、08、11 及 21 課的 Microsoft Foundry Models 範例 (`githubmodels-*` 及
  `js-githubmodels`) 現已透過 Foundry `openai` 端點使用穩定版 `/openai/v1/` SDK：
  `client.responses.create()` 用於 `gpt-5-mini`，以及 `client.chat.completions.create()` 用於
  Llama `temperature` 示範及第 21 課的 Llama 模型。第 11 課的 JS 工具呼叫範例現已使用
  Responses API `function_call` / `function_call_output` 項目。
- `AZURE_INFERENCE_ENDPOINT` 現為 Foundry 資源的基礎 URL
  (`https://<resource-name>.services.ai.azure.com`，不帶 `/models` 後綴)；範例會附加 `/openai/v1/`.
- 從 `azure-ai-inference` 移除 `requirements.txt`, `pyproject.toml`，以及開發容器的
  環境，並從根目錄及 `@azure-rest/ai-inference` / `@azure/core-auth` 檔案移除
  `js-githubmodels` `package.json` 。將 Python 的 `openai` 最低版本提高至 `>=1.66.0` (Responses API).

## [2026-07-16] — 內容驗證及第 09 課圖片素材

### 變更

- **第 10 課 (低程式碼 AI 應用程式):** 將兩條已停用的 `docs.microsoft.com/powerapps/...` Dataverse
  連結更新為現行連結 `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (已驗證可用).
- **第 17 課 (AI 代理):** 更新了過時的模型範例 (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) 及 Agent Framework 範例中的佔位部署名稱
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **根目錄 `README.md`:** 為 `?WT.mc_id=academic-105485-koreyst` 連結加入遺漏的
  *Microsoft for Startups* 追蹤 ID。
- **第 09 課圖片素材** 使用 `gpt-image` 模型重新產生： `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`及
  `images/startup.png` (編輯範例的前/後對照圖透過實際的
  `client.images.edit` 呼叫和產生的遮罩製作).

### 已驗證

- 審核了第 01、03、05、12、14 及 16 課的 README，全部均為最新 (Microsoft Foundry 名稱及連結
  均正確)；無須變更。
- 對儲存庫內全部 41 個 Markdown 檔案進行完整驗證 (不包括翻譯) ，檢查
  已棄用的文件路徑、 `/en-us/` Microsoft 地區設定、過時的產品/及模型名稱、遺漏的追蹤
  ID，以及失效的相對連結/及圖片。只有一處 *Microsoft for Startups* 追蹤 ID 遺漏需要
  處理；其他所有標記均確認為誤報 (自動產生的翻譯連結、
  已註解的佔位內容及第三方 `/en/` 結構性 URL).

## [2026-07-15] — 第 09 課 (圖片應用程式) 針對 GPT Image 模型重寫

### 變更

- **重寫第 09 課「建立圖片生成應用程式"** 」，以目前的 **`gpt-image`**
  模型系列為核心 (預設為 **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` 亦已正式推出)，取代
  舊版 DALL·E 2/3 的內容。主要修正：
  - `gpt-image` 模型以 **base64 (`b64_json`)**, 而非 URL 回傳圖片。更新所有範例，改用
    `base64.b64decode(...)` ，而不是使用 `url` 下載 `requests`.
  - 將圖片 API 版本提升至 `2025-04-01-preview`.
  - 以圖片編輯章節取代虛構的「temperature」章節 (圖片模型不接受 `temperature`) 以及
    僅適用於 DALL·E-2 的圖片 <strong>變體</strong> 內容；新增 <strong>圖片編輯</strong> (遮罩/局部重繪) 章節。
  - 更新 `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`、兩個
    習作 Notebook (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)及 .NET `.dib` Notebook。

### 移除

- 刪除過時的 `python/aoai-app-variation.py` 及 `python/oai-app-variation.py` 範例
  (`images.create_variation` 僅適用於 DALL·E-2，且不受以下項目支援： `gpt-image`).
- 刪除與已移除的 temperature 比較章節相關的 4 個孤立圖片素材
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- 從本課的 Python 範例及需求清單中移除不必要的 `requests` 依賴套件。

### 已驗證

- 針對已部署的 `aoai-app.py` 模型端到端執行 `gpt-image-1.5` ，並確認 base64
  解碼/儲存流程會產生 PNG。已確認 Notebook 為有效的 JSON。

## [2026-07-14] — 更新預設模型及推理模型指引

### 變更

- **預設聊天模型由 `gpt-4o-mini` → `gpt-5-mini`** ，適用於整套課程的可執行範例、
  文件及設定。此變更源於模型生命週期狀態：在 Microsoft Foundry 上，
  `gpt-4o-mini` (於 2026-10-01 停用) 而整個 `gpt-4.1` 系列 (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`於 2026-10-14 停用) 均處於 <strong>淘汰中</strong>, 狀態，而 **GPT-5 系列
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) 已正式推出** (於 2027-02-06 停用)。已更新：
  - `.env.copy`, `00-course-setup/03-providers.md` (建議的部署及 `az cognitiveservices`
    部署指令)，以及第 04、06、07 及 15 課的 README。
  - 第 06 課的 Python 範例 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) 及第 08 課的指令碼。
  - 第 06、07 及 11 課的 TypeScript / JavaScript 範例，以及 `.dib` 第 06 及 07 課的 .NET Notebook。
    上述內容均已更新。
  - 第 04、06、07 及 11 課的習作 Notebook (程式碼儲存格)，以及 `shared/python/api_utils.py`
    文件字串範例。
- **推理模型參數指引 (新增).** `gpt-5-mini` 是 <em>推理</em> 模型：它 <strong>不</strong>
  支援 `temperature`/`top_p`，並使用 `max_completion_tokens` (聊天補全) /
  `max_output_tokens` (Responses API) 取代 `max_tokens`。因此：
  - 從現已預設使用 `temperature`/`top_p`/`max_tokens` 的範例中移除 `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`、第 15 課 RAG README).
  - 在第 06 課新增 **"推理模型不使用 `temperature`"** 的註記，說明
    推理模型是透過 <strong>提示工程及推理控制</strong> 而非
    取樣參數來引導，而 `temperature`/`top_p` 仍適用於非推理模型
    (GPT-4.x、Mistral、Llama、Phi、開放模型).
- **`gpt-5-mini` 不用於微調教學 (第 18 課).** GPT-5 僅支援
  強化微調 (RFT)；第 18 課的監督式微調 (SFT) 教學保留
  `gpt-4.1-mini`，因其支援 SFT/DPO。
- **Temperature 示範使用 Llama 模型.** 為繼續教授 `temperature` (推理模型會
  拒絕此參數)，改為透過 Foundry Models 端點使用 `Llama-3.3-70B-Instruct` 模型。新增
  `AZURE_INFERENCE_CHAT_MODEL` 變數至 `.env.copy`；第 04 課的/06 `githubmodels` Notebook 及
  以下 `06` `js-githubmodels` 範例會讀取該變數 (後備值為 `Llama-3.3-70B-Instruct`) 並保留其
  `temperature`/`top_p`/`max_tokens` 示範。
- **JS / 已針對 GPT-5 更新 .NET 範例.** 從 GPT-5 `temperature`/`top_p`/`max_tokens` 範例中移除
  參數 (`06` `recipe-app` TypeScript、 `06` `.dib` .NET——亦提高了 `MaxOutputTokenCount`
  ，以免推理輸出被截斷)。 `06` `js-githubmodels` 範例現已使用 Llama，以保留其
  temperature 示範。 `.dib` 註明 `Azure.AI.Inference` 加上 Llama 模型是在 .NET 中
  示範 `Temperature` 的方式。
- 在仍然準確的地方保留 `gpt-4o-mini` / `gpt-5-mini` ： `tiktoken` token 編碼
  參考資料、模型目錄可用性清單，以及第 02 課的語音模型 (`gpt-4o-transcribe`).
- 第 20 課 (Mistral) 及第 21 課 (Meta) 範例保留 `temperature`/`max_tokens` ，因為其目標為
  Mistral/Llama 模型，這些模型支援上述參數。

## [2026-07-06] — 內容現代化更新

全面更新課程，確保內容在 2026 年仍然準確：採用現代 API、現行產品名稱和
模型名稱、更新供應商指引，並加入新的開發者體驗工具。

### 新增

- **Microsoft Agent Framework** 章節，位於第 `17-ai-agents` 課，涵蓋單一聊天代理、
  工具/函式呼叫、Azure OpenAI (Microsoft Foundry) 設定，以及多代理
  工作流程編排 (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** 在以下位置記錄為離線 / 裝置端供應方案 (與 Ollama 並列) ：
  `00-course-setup/03-providers.md` 及第 `19-slm`.
- <strong>持續整合工作流程</strong>:
  - `.github/workflows/code-quality.yml` — Ruff + Black (在受維護的 `shared/`
    模組中強制執行，在課程其餘部分作提示)、提供提示的 ESLint 檢查及 pytest 工作。
  - `.github/workflows/security.yml` — CodeQL 分析 (Python + JavaScript/TypeScript) 及
    對拉取請求進行依賴項審查。
- <strong>測試套件</strong> 位於 `tests/` — 41 個 pytest 測試，涵蓋共用工具模組。
- **Azure OpenAI → Responses API 遷移技能** 位於
  `.github/skills/azure-openai-to-responses/` ，用於指導 API 遷移。

### 變更

- **Chat Completions API → Responses API** 適用於所有 Python 及 TypeScript 聊天範例
  (`client.responses.create(...)` → `response.output_text`)，包括第 04、06、07、11、
  15 及 18 課，以及相關 README。
- **GitHub Models → Microsoft Foundry Models** 已在內文、連結及範例中全面更新。GitHub Models
  將於 2026 年 7 月底停用；範例現已指向 Microsoft Foundry 模型目錄並
  使用 `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` 環境變數。
- **`.env.copy`, `AGENTS.md`，以及供應商文件** 已更新，以反映 Azure OpenAI 現已成為
  Microsoft Foundry 的一部分，預設 API 版本亦已提升至 `2024-10-21`.
- **TypeScript 範例** (第 06、07、08、11 課) 已由棄用的 `@azure/openai`
  測試版 SDK 遷移至 `openai` 套件 (聊天應用程式使用 Responses API；搜尋應用程式使用
  嵌入用戶端).
- **.NET 筆記本** (`dotnet/*.dib`) 已統一使用 `Azure.AI.OpenAI` **2.1.0**: 第 06 及 07 課
  使用 `ChatClient` API，第 08 課使用 `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)，而
  第 09 課使用 `ImageClient` (`GenerateImage`) 搭配 `gpt-image-1`，取代舊版
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` ，原先來自 `1.0.0-beta.9`.
- <strong>產品名稱更新</strong>: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (第 14、16、17 課) 以及 "Bing" → **Microsoft Copilot** (第 12 課)，上述名稱原本指的是
  現行產品。
- **DevContainer** (`.devcontainer/`) 現已附帶 Pylance、Black、Ruff、ESLint、Prettier 及 Copilot
  擴充套件，啟用儲存時格式化，並安裝 `ruff`, `black`, `mypy`及 `pytest` ，以便在本機
  重現 CI 檢查。
- <strong>圖像生成</strong> (第 09 課) 建議使用 `gpt-image-1` 於 Azure (Azure 目錄已移除
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** 已更新，以反映已完成的工作 (API 遷移、CI、
  DevContainer、測試) 以及目前的情況 (翻譯由
  Azure Co-op Translator 自動產生；Assistants API 已由 Responses API 取代).

### 已修正

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` 現會在輸入僅含空白字元時
  回傳空字串，而非引發「太短」錯誤 (與
  `None` 的情況一致)。此問題由新增的測試套件發現並納入測試。
- **第 09 課圖像範例** — 修正了實際錯誤： `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  以及一個遮蔽了 `openai` 模組的變數。
- **第 15 課 RAG 筆記本** — 修復了用戶端設定，將已移除的 `DataFrame.append`
  替換為 `pd.concat`，並更新了舊版 SDK 的用法。
- 已棄用 / 已停用的模型名稱 (`gpt-3.5-turbo`, `gpt-35-turbo`) 已替換為 `gpt-4o-mini`
  ，適用於目前使用的範例；第 18 課過往的微調輸出則予以保留並加註說明，
  而非重新編寫。

### 已棄用 / 備註

- **Microsoft Foundry Models 範例** 使用 `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK 的 (`client.complete()`) — 即 `githubmodels-*` 及 `js-githubmodels` 範例以及第 19、20
  及 21 課 — 仍使用 Model Inference API，該 API <strong>不</strong> 支援 Responses API。這些範例
  刻意保留在該 SDK 上。
- `AzureOpenAI()` 在仍然適用的情況下刻意保留 (嵌入及圖像生成),
  因為這些工作流程不屬於 Responses API 遷移的一部分。
- `text-embedding-ada-002` 的參照在預先計算的嵌入索引依賴它們時予以保留。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->