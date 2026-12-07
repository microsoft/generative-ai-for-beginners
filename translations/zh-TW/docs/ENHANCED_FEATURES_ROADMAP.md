# 增強功能與改進路線圖

本文件根據全面的程式碼審查和業界最佳實務分析，列出 Generative AI for Beginners 課程的建議增強功能與改進項目。

## 執行摘要

我們已針對程式碼庫的安全性、程式碼品質和教學成效進行分析。本文件提出立即修正、近期改進及未來增強功能的建議。

---

## 1. 安全性增強 (優先級：重大)

### 1.1 立即修正 (已完成)

| 問題 | 受影響的檔案 | 狀態 |
|-------|----------------|--------|
| 硬式編碼的 SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | 已修正 |
| 缺少環境變數驗證 | 多個 JS/TS 檔案 | 已修正 |
| 不安全的函式呼叫 | `11-integrating-with-function-calling/js-githubmodels/app.js` | 已修正 |
| 檔案控制代碼洩漏 | `08-building-search-applications/scripts/` | 已修正 |
| 缺少要求逾時設定 | `09-building-image-applications/python/` | 已修正 |

### 1.2 建議新增的安全性功能

1. <strong>速率限制範例</strong>
   - 新增示範如何為 API 呼叫實作速率限制的範例程式碼
   - 示範指數退避模式

2. **API 金鑰輪替**
   - 新增 API 金鑰輪替最佳實務的文件
   - 加入使用 Azure Key Vault 或類似服務的範例

3. <strong>內容安全整合</strong>
   - 新增使用 Azure Content Safety API 的範例
   - 示範輸入/輸出的審核模式

---

## 2. 程式碼品質改進

### 2.1 新增的設定檔

| 檔案 | 用途 |
|------|---------|
| `.eslintrc.json` | JavaScript/TypeScript lint 規則 |
| `.prettierrc` | 程式碼格式標準 |
| `pyproject.toml` | Python 工具設定 (Black、Ruff、mypy) |

### 2.2 建立共用工具

新增 `shared/python/` 模組，包含：
- `env_utils.py` 環境變數處理
- `input_validation.py` 輸入驗證與清理
- `api_utils.py` 安全的 API 要求包裝函式

### 2.3 建議的程式碼改進

1. <strong>型別提示涵蓋範圍</strong>
   - 為所有 Python 檔案新增型別提示
   - 在所有 TS 專案中啟用嚴格 TypeScript 模式

2. <strong>文件標準</strong>
   - 為所有 Python 函式新增 docstring
   - 為所有 JavaScript 函式新增 JSDoc 註解/TypeScript 函式

3. <strong>測試架構</strong>
   - 新增 pytest 設定與範例測試 _(已完成：pytest 設定位於 `pyproject.toml`；共用工具的範例測試位於 [`tests/`](../../../tests) 在 CI 中執行)_
   - 為 JavaScript 新增 Jest 設定/TypeScript

---

## 3. 教學內容增強

### 3.1 新課程主題

1. **AI 應用程式中的安全性** (建議新增第 22 課)
   - 提示注入攻擊與防禦
   - API 金鑰管理
   - 內容審核
   - 速率限制與濫用防範

2. <strong>正式環境部署</strong> (建議新增第 23 課)
   - 使用 Docker 容器化
   - CI/CD 管線
   - 監控與記錄
   - 成本管理

3. **進階 RAG 技術** (建議新增第 24 課)
   - 混合式搜尋 (關鍵字 + 語意)
   - 重新排序策略
   - 多模態 RAG
   - 評估指標

### 3.2 現有課程改進

| 課程 | 建議改進項目 |
|--------|------------------------|
| 06 - 文字生成 | 新增串流回應範例 |
| 07 - 聊天應用程式 | 新增對話記憶模式 |
| 08 - 搜尋應用程式 | 新增向量資料庫比較 |
| 09 - 圖像生成 | 新增圖像編輯/和變化範例 |
| 11 - 函式呼叫 | 新增平行函式呼叫 |
| 15 - RAG | 新增分塊策略比較 |
| 17 - AI 代理程式 | 新增多代理程式協調 |

---

## 4. API 現代化

### 4.1 已淘汰的 API 模式 (已完成遷移)

所有 Python 與 TypeScript <strong>聊天</strong> 範例已從 Chat Completions API 遷移至 **Responses API** (`client.responses.create(...)` → `response.output_text`).

| 舊模式 | 新模式 | 狀態 |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (聊天) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | 已完成 |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | 已完成 |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` 套件 `client.responses.create()` → `response.output_text` | 已完成 |
| `df.append()` (pandas) | `pd.concat()` | 已完成 |

> **注意:** Beta 版 `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) 已於 2026-08-26 退役。Microsoft Foundry Models 範例現在使用 `openai` SDK，透過 Foundry `/openai/v1/` 端點： `client.responses.create()` 適用於 OpenAI 模型，例如 `gpt-5-mini`，以及 `client.chat.completions.create()` 適用於非 OpenAI 模型 (例如 Llama) 以及 `temperature` 示範。 `AzureOpenAI()` 在仍適用的情況下刻意保留 (嵌入和圖像生成).

### 4.2 示範新的 API 功能

1. <strong>結構化輸出</strong> (OpenAI)
   - JSON 模式
   - 使用嚴格結構描述的函式呼叫

2. <strong>視覺功能</strong>
   - 使用 GPT-4o 進行圖像分析 (視覺)
   - 多模態提示

3. **Responses API 內建工具** (取代舊版 Assistants API)
   - 程式碼解譯器
   - 檔案搜尋
   - 網頁搜尋與自訂工具

---

## 5. 基礎架構改進

### 5.1 CI/CD 增強

已在 [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml)中實作：Python lint/與格式化 (Ruff + Black) 已 <strong>強制執行</strong> 於維護中的 `shared/` utilities 模組，並以 <strong>建議性檢查方式</strong> 套用至課程其餘部分，此外也對 JavaScript/TypeScript 執行建議性的 ESLint 檢查。範例基準設定如下：

```yaml
# .github/workflows/code-quality.yml
name: Code Quality

on: [push, pull_request]

jobs:
  python-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.10'
      - run: pip install ruff black mypy
      - run: ruff check .
      - run: black --check .

  js-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npx eslint .
```

### 5.2 安全性掃描

已在 [`.github/workflows/security.yml`](../../../.github/workflows/security.yml)中實作：對 Python 和 JavaScript 執行 CodeQL 分析/TypeScript (於推送、提取要求及每週排程時執行) 此外，也會在提取要求上執行相依性檢閱。範例基準設定如下：

```yaml
# .github/workflows/security.yml
name: Security Scan

on: [push, pull_request]

jobs:
  codeql:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with:
          languages: javascript, python
      - uses: github/codeql-action/analyze@v3

  dependency-review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/dependency-review-action@v4
```

---

## 6. 開發人員體驗改進

### 6.1 DevContainer 增強

已在 [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) 和 [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh)中實作：容器現在包含 Pylance、Black 格式器、Ruff、ESLint、Prettier 和 Copilot 擴充功能，並啟用存檔時格式化，使用存放庫的 Black/和 Prettier 設定，且安裝開發工具 (`ruff`, `black`, `mypy`, `pytest`) 以便 [程式碼品質工作流程](../../../.github/workflows/code-quality.yml) 可在本機重現。 `mcr.microsoft.com/devcontainers/universal` 基礎映像已包含 Python 和 Node，因此不需要額外功能。範例基準設定如下：

```json
{
  "name": "Generative AI for Beginners",
  "image": "mcr.microsoft.com/devcontainers/universal:2",
  "features": {
    "ghcr.io/devcontainers/features/python:1": {
      "version": "3.11"
    },
    "ghcr.io/devcontainers/features/node:1": {
      "version": "20"
    }
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.vscode-pylance",
        "ms-toolsai.jupyter",
        "dbaeumer.vscode-eslint",
        "esbenp.prettier-vscode",
        "github.copilot"
      ],
      "settings": {
        "python.formatting.provider": "black",
        "editor.formatOnSave": true
      }
    }
  },
  "postCreateCommand": "pip install -e .[dev] && npm install"
}
```

### 6.2 互動式 Playground

可考慮新增：
- 預先填入 API 金鑰的 Jupyter notebooks (透過環境變數)
- Gradio/供視覺型學習者使用的 Streamlit 示範
- 用於知識評量的互動式測驗

---

## 7. 多語言支援

### 7.1 目前的語言涵蓋範圍

| 技術 | 涵蓋課程 | 狀態 |
|------------|-----------------|--------|
| Python | 全部 | 完整 |
| TypeScript | 06-09, 11 | 部分 |
| JavaScript | 06-08, 11 | 部分 |
| .NET/C# | 部分 | 部分 |

### 7.2 建議新增

1. **Go** — AI 領域日益普及/ML 工具
2. **Rust** — 效能關鍵應用程式
3. **Java/Kotlin** — 企業應用程式

---

## 8. 效能最佳化

### 8.1 程式碼層級最佳化

1. **非同步/Await 模式**
   - 新增批次處理的非同步範例
   - 示範並行 API 呼叫

2. <strong>快取策略</strong>
   - 新增嵌入快取範例
   - 示範回應快取模式

3. **Token 最佳化**
   - 新增 tiktoken 使用範例
   - 示範提示壓縮技巧

### 8.2 成本最佳化範例

新增範例，示範：
- 根據任務複雜度選擇模型
- 以 Token 效率為目標的提示工程
- 用於大量作業的批次處理

---

## 9. 無障礙功能與國際化

### 9.1 目前的翻譯狀態

所有翻譯皆已 <strong>完成</strong> 並由 [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst)自動產生，並讓 50 多種語言版本的課程與英文原文保持同步。翻譯內容位於 `translations/` 在地化圖片則位於 `translated_images/`；所有可用語言的完整清單刊載於存放庫 README 頂端。

| 項目 | 狀態 |
|--------|--------|
| 翻譯涵蓋範圍 | 完整 — 50 多種語言，涵蓋所有課程 |
| 翻譯方式 | 使用 [Azure Co-op Translator 自動翻譯](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| 與英文原文保持同步 | 是 — 自動重新產生 |

### 9.2 無障礙功能改進

1. 為所有圖片新增替代文字
2. 確保程式碼範例具有適當的語法醒目提示
3. 為所有影片內容新增影片逐字稿
4. 確保色彩對比符合 WCAG 指引

---

## 10. 實作優先順序

### 階段 1：立即處理 (第 1 至 2 週)
- [x] 修正重大安全性問題
- [x] 新增程式碼品質設定
- [x] 建立共用工具
- [x] 記錄安全性指引

### 階段 2：短期 (第 3 至 4 週)
- [x] 更新已淘汰的 API 模式 (Chat Completions → Responses API，Python + TypeScript)
- [ ] 為所有 Python 檔案新增型別提示 (已在維護中的 `shared/` 模組中完成；課程範例則維持簡潔)
- [x] 新增 CI/CD 程式碼品質工作流程
- [x] 建立安全性掃描工作流程

### 階段 3：中期 (第 2 至 3 個月)
- [ ] 新增安全性課程
- [ ] 新增正式環境部署課程
- [x] 改進 DevContainer 設定
- [ ] 新增互動式示範

### 階段 4：長期 (第 4 個月起)
- [ ] 新增進階 RAG 課程
- [ ] 擴大語言涵蓋範圍
- [ ] 新增完整測試套件
- [ ] 建立認證計畫

---

## 結論

本路線圖為改進 Generative AI for Beginners 課程提供了有條理的方法。透過處理安全性疑慮、更新 API 並新增教學內容，本課程將能更完善地培養學生，使其具備開發實際 AI 應用程式的能力。

如有問題或想貢獻內容，請在 GitHub 存放庫中提出 issue。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->