# 本機設定 🖥️

**如果你偏好在自己的筆記型電腦上執行所有內容，請使用本指南.**   
你有兩種選擇： **(A) 原生 Python + 虛擬環境** 或 **(B) 使用 Docker 的 VS Code 開發容器**.  
選擇你覺得較簡單的方式即可——兩者都能學習相同的課程內容。

**本機程式碼與本機推論是兩回事.** 以下選項會在你的電腦上安裝課程
工具；雲端範例仍需要使用其服務提供者。若要在裝置上進行
推論，請使用原生環境和 [Foundry Local 診斷工具](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces 無法連線到筆記型電腦的 loopback 位址，而容器中的
`localhost` 指的是該容器，不是主機。

## 1. 先決條件

| 工具               | 版本 / 備註                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) 建議使用；最低需求為 Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) 適用於第 6–9 課和第 11 課的 TypeScript 範例 |
| **Git**            | 最新版本 (隨 Xcode 一併提供 / Git for Windows / Linux 套件管理員)                   |
| **VS Code**        | 選用，但建議安裝 <https://code.visualstudio.com>                             |
| **Docker Desktop** | <em>僅</em> 供選項 B 使用。免費安裝： <https://docs.docker.com/desktop/>                |

> 💡 <strong>提示</strong> – 在終端機中確認工具：  
> `python --version`, `git --version`, `docker --version`, `code --version`  

使用 TypeScript 範例時，請在安裝相依套件前 `node --version` 確認。請在各範例目錄中執行 `npm ci`, `npm run build`，以及 `npm start`。請保留隨附的 TypeScript 5 編譯器：範例使用 `ts-node`，需要 TypeScript 7 未提供的編譯器 API。

Python 專案會為 Python 3.14 提供錯誤修正和安全性修正。Python
3.12 和 3.13 仍會獲得安全性修正，但不建議將它們作為新環境的
起始版本。選擇直譯器時，請查看 [Python 版本狀態](https://devguide.python.org/versions/)
。

請從建議的版本開始，而不要假設較新的 Python 版本
一定有適用於每堂課的套件。尤其是第 20 課使用的 FAISS 函式庫，
需要有適用於你的 Python 版本和作業系統的建置版本。

## 2. 選項 A – 原生 Python (最快速)

### 步驟 1 複製此儲存庫

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 步驟 2 建立並啟用虛擬環境

首先，執行 `python --version` 以確認終端機使用哪個直譯器。
如果你要升級現有環境，請使用較新的
Python 安裝版本建立新環境，而不要複製舊環境。虛擬環境
可讓本課程的套件與其他專案分開。

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ 提示字元現在應以 (.venv)開頭——這表示你已進入環境。

### 步驟 3 安裝相依套件

```bash
python -m pip install -r requirements.txt
python -m pip check
```

如果某堂課有自己的 `requirements.txt`，請為該課程建立獨立的虛擬環境
並改為安裝該檔案。如此可讓該課使用的 SDK 版本保持一致；
例如，第 17 課使用獨立固定版本的 Agent Framework 技術堆疊。

跳至第 3 節，了解 [API 金鑰](#3-add-your-api-keys)

## 2. 選項 B – VS Code 開發容器 (Docker)

我們已為此儲存庫和課程設定 [開發容器](https://containers.dev?WT.mc_id=academic-105485-koreyst) ，其中包含 Universal 映像檔的 .NET、Node.js 和 Java 工具，並選用 Python 3.14.11。設定位於 `.devcontainer/devcontainer.json`。開啟筆記本時，請選取 **Python (GenAI 課程)** 核心。

>**為什麼選這個選項?**
>環境與 Codespaces 完全相同；相依套件不會漂移。

### 步驟 0 安裝其他項目

Docker Desktop – 確認 ```docker --version``` 能正常運作。
VS Code Remote – Containers 擴充功能 (ID：ms-vscode-remote.remote-containers).

### 步驟 1 在 VS Code 中開啟儲存庫

檔案 ▸ 開啟資料夾… → generative-ai-for-beginners

VS Code 會偵測到 .devcontainer/ 並彈出提示。

### 步驟 2 在容器中重新開啟

按一下「在容器中重新開啟」。第一次建置可能需要幾分鐘，因為系統會安裝 Python 和課程套件。
終端機提示字元出現時，你就已進入容器。

## 2. 選項 C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) 是輕量級安裝程式，可用來安裝 [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)、Python，以及一些套件。
Conda 本身是套件管理員，可讓你輕鬆設定及切換不同的 Python [<strong>虛擬環境</strong>](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) 和套件。它也方便用來安裝無法透過 `pip`.

### 步驟 0 安裝 Miniconda

請依照 [MiniConda 安裝指南](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) 進行設定。

```bash
conda --version
```

### 步驟 1 建立虛擬環境

使用儲存庫根目錄中提供的 `.devcontainer/environment.yml` 檔案。

### 步驟 2 填寫環境檔案

此檔案會選用 Conda 的 `defaults`
通道中可用的最新 Python 3.14 修補版本。Conda 套件可能會晚於 Python.org 發行版本推出；若你需要立即使用確切的 Python 3.14.11 直譯器，請使用選項 A。
。

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### 步驟 3 建立 Conda 環境

在命令列/終端機中執行以下命令

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

如果遇到問題，請參閱 [Conda 環境指南](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) 。

## 2. 選項 D – 傳統 Jupyter / Jupyter Lab (在瀏覽器中)

> **適合哪些人?**  
> 適合喜歡傳統 Jupyter 介面，或想在不使用 VS Code 的情況下執行筆記本的人。  

### 步驟 1 確認已安裝 Jupyter

若要在本機啟動 Jupyter，請前往終端機/命令列，切換至課程目錄，然後執行：

```bash
jupyter notebook
```

或

```bash
jupyterhub
```

這會啟動 Jupyter 執行個體，命令列視窗中會顯示存取網址。

存取該網址後，你應該會看到課程大綱，並能瀏覽任何 `*.ipynb` 檔案。例如， `08-building-search-applications/python/oai-solution.ipynb`.

## 3. 新增 API 金鑰

建置任何類型的應用程式時，妥善保護 API 金鑰都很重要。我們建議不要將 API 金鑰直接儲存在程式碼中。將這些資訊提交到公開儲存庫可能會造成安全性問題，甚至可能被不肖人士利用而產生非預期費用。
以下是建立 `.env` 檔案，並加入 Microsoft Foundry Models 認證資訊的逐步指南：

> **注意:** 本節將設定以金鑰為基礎的 [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 範例。如果你的資源停用了 API 金鑰，請勿為了本課程而啟用金鑰：請使用 [第 06 課的無金鑰設定](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) 或 [第 17 課](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)。Foundry Local 不需要雲端金鑰，但初次下載模型/執行階段需要網路連線，其預覽版支援期限目前尚未確認。

1. <strong>前往專案目錄</strong>: 開啟終端機或命令提示字元，並切換至你要建立 `.env` 檔案的專案根目錄。

   ```bash
   cd path/to/your/project
   ```

2. **建立 `.env` 檔案**: 使用你慣用的文字編輯器，建立一個名為 `.env`的新檔案。如果使用命令列，可以在 `touch` (Unix 系統上使用) ，或在 `echo` (Windows 上使用):

   Unix 系統：

   ```bash
   touch .env
   ```

   Windows：

   ```cmd
   echo . > .env
   ```

3. **編輯 `.env` 檔案**: 使用文字編輯器開啟 `.env` 檔案 (（例如 VS Code、Notepad++ 或其他編輯器）)。在檔案中加入以下幾行，並以實際的 Microsoft Foundry 專案端點和 API 金鑰取代預留位置：

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. <strong>儲存檔案</strong>: 儲存變更並關閉文字編輯器。

5. **安裝 `python-dotenv`**: 如果你尚未安裝，請安裝 `python-dotenv` 套件，以便從 `.env` 檔案將環境變數載入 Python 應用程式。你可以使用以下方式安裝： `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **在 Python 指令碼中載入環境變數**: 在 Python 指令碼中，使用 `python-dotenv` 套件從 `.env` 檔案載入環境變數：

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

完成了! 你已成功建立 `.env` 檔案、加入 Microsoft Foundry Models 認證資訊，並將其載入 Python 應用程式。

🔐 絕不要提交 .env——它已列在 .gitignore 中。
各服務提供者的完整指示請參閱 [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. 接下來呢？

| 我想要……          | 前往……                                                                  |
|---------------------|-------------------------------------------------------------------------|
| 開始第 1 課      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| 設定 LLM 服務提供者 | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| 認識其他學習者 | [加入我們的 Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. 疑難排解

| 症狀                                   | 解決方法                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | 將 Python 加入 PATH，或安裝後重新開啟終端機            |
| `pip` 無法建置 wheels (Windows)       | `pip install --upgrade pip setuptools wheel` 然後重試。        |
| `ModuleNotFoundError: dotenv`             | 執行 `pip install -r requirements.txt` (未安裝環境).   |
| Docker 建置失敗 <em>磁碟空間不足</em>        | Docker Desktop ▸ <em>設定</em> ▸ <em>資源</em> → 增加磁碟大小。 |
| VS Code 不斷提示重新開啟         | 你可能同時啟用了兩種選項；請選擇一種 (虛擬環境 <strong>或</strong> 容器)|
| OpenAI 401 / 429 錯誤                   | 檢查 `OPENAI_API_KEY` 值 / 請求速率限制。             |
| Conda 找不到要求的 Python 版本    | 檢查所選通道提供的版本，或使用選項 A 安裝 Python.org 的版本。 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->