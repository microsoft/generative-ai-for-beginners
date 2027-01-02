# 本機設定 🖥️

**如果你偏好在自己的手提電腦上執行所有內容，請使用本指南.**   
你有兩個選擇： **(A) 原生 Python + 虛擬環境** 或 **(B) 使用 Docker 的 VS Code Dev Container**.  
選擇你覺得較容易的一種，兩者都能完成相同的課程。

**本機程式碼與本機推論是兩回事.** 以下選項會在你的電腦安裝課程
工具；雲端範例仍需使用相應的服務供應商。若要在裝置上進行
推論，請使用原生環境和 [Foundry Local 診斷](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces 無法連線至你手提電腦的 loopback 位址，而容器中的
`localhost` 則指該容器，而非主機電腦。

## 1. 先決條件

| 工具               | 版本 / 備註                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) 建議使用；最低版本為 Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) 適用於第 6 至 9 課及第 11 課的 TypeScript 範例 |
| **Git**            | 最新版本 (隨 Xcode 提供 / Git for Windows / Linux 套件管理員)                   |
| **VS Code**        | 可選，但建議安裝 <https://code.visualstudio.com>                             |
| **Docker Desktop** | <em>只</em> 適用於選項 B。免費安裝： <https://docs.docker.com/desktop/>                |

> 💡 <strong>提示</strong> – 在終端機中驗證工具：  
> `python --version`, `git --version`, `docker --version`, `code --version`  

如要使用 TypeScript 範例，請在安裝相依項目前檢查 `node --version` 。在每個範例目錄中執行 `npm ci`, `npm run build`，以及 `npm start`。請保留隨附的 TypeScript 5 編譯器：範例使用 `ts-node`，這需要 TypeScript 7 不提供的編譯器 API。

Python 專案會為 Python 3.14 提供錯誤修正和安全性修正。Python
3.12 和 3.13 仍會獲得安全性修正，但並非新環境的建議
起點。選擇直譯器時，請查看 [Python 版本狀態](https://devguide.python.org/versions/)
。

請從建議版本開始，而不要假設較新的 Python 版本
一定有適用於每課的套件。尤其是第 20 課使用的 FAISS 程式庫
需要有適用於你的 Python 版本和作業系統的建置版本。

## 2. 選項 A – 原生 Python (（最快）)

### 步驟 1  複製此 repo

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 步驟 2 建立並啟用虛擬環境

首先，執行 `python --version` 以查看終端機正在使用哪個直譯器。
如果你要升級現有環境，請使用較新的
Python 安裝版本建立新環境，而不要複製舊環境。虛擬環境
可將本課程的套件與其他專案分開。

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ 提示字元現在應以 (.venv)開頭，這表示你已進入該環境。

### 步驟 3 安裝相依項目

```bash
python -m pip install -r requirements.txt
python -m pip check
```

如果某課有自己的 `requirements.txt`，請為該課建立獨立的虛擬環境
並改為安裝該檔案。這樣可讓該課所用的 SDK 版本保持一致；
例如，第 17 課使用獨立固定版本的 Agent Framework 堆疊。

跳至第 3 節了解 [API 金鑰](#3-add-your-api-keys)

## 2. 選項 B – VS Code Dev Container (（Docker）)

我們已為此 repo 和課程設定好 [開發容器](https://containers.dev?WT.mc_id=academic-105485-koreyst) ，它保留 Universal 映像檔中的 .NET、Node.js 和 Java 工具，並選用 Python 3.14.11。設定位於 `.devcontainer/devcontainer.json`。開啟筆記本時，請選擇 **Python (GenAI 課程)** 核心。

>**為何選擇此方案?**
>與 Codespaces 環境一致；不會出現相依項目版本漂移。

### 步驟 0 安裝額外元件

Docker Desktop – 確認 ```docker --version``` 正常運作。
VS Code Remote – Containers 擴充功能 (ID：ms-vscode-remote.remote-containers).

### 步驟 1 在 VS Code 中開啟 repo

檔案 ▸ 開啟資料夾… → generative-ai-for-beginners

VS Code 會偵測到 .devcontainer/ 並顯示提示。

### 步驟 2 在容器中重新開啟

按一下「在容器中重新開啟」。首次建置可能需要幾分鐘，期間會安裝 Python 和課程套件。
終端機提示字元出現時，你便已進入容器。

## 2. 選項 C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) 是一款輕量安裝程式，可用來安裝 [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)、Python，以及一些套件。
Conda 本身是套件管理員，方便你設定及切換不同的 Python [<strong>虛擬環境</strong>](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) 和套件。它亦方便你安裝未能透過 `pip`.

### 步驟 0 安裝 Miniconda

按照 [MiniConda 安裝指南](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) 完成設定。

```bash
conda --version
```

### 步驟 1 建立虛擬環境

使用 repo 根目錄中提供的 `.devcontainer/environment.yml` 檔案。

### 步驟 2 填寫環境檔案

該檔案會選用 Conda 的 `defaults`
channel 中可用的最新 Python 3.14 修補版本。Conda 套件的推出時間可能遲於 Python.org 發行版；如果你需要立即使用準確的 Python 3.14.11 直譯器，請使用選項 A。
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

在命令列/終端機中執行以下指令

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

如遇到任何問題，請參閱 [Conda 環境指南](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) 。

## 2 選項 D – 傳統 Jupyter / Jupyter Lab (（在瀏覽器中使用）)

> **適合哪些人?**  
> 適合喜歡傳統 Jupyter 介面，或想在不使用 VS Code 的情況下執行筆記本的人。  

### 步驟 1 確認已安裝 Jupyter

如要在本機啟動 Jupyter，請開啟終端機/命令列，前往課程目錄，然後執行：

```bash
jupyter notebook
```

或

```bash
jupyterhub
```

這會啟動 Jupyter 執行個體，並在命令列視窗中顯示存取網址。

存取該網址後，你應會看到課程大綱，並可瀏覽任何 `*.ipynb` 檔案。例如， `08-building-search-applications/python/oai-solution.ipynb`.

## 3. 加入 API 金鑰

建置任何類型的應用程式時，妥善保管 API 金鑰非常重要。我們建議不要將任何 API 金鑰直接儲存在程式碼中。將這些資料提交至公開 repo 可能會造成安全問題，甚至可能被不法分子利用而產生意料之外的費用。
以下是建立 `.env` 檔案並加入 Microsoft Foundry Models 認證資料的逐步指南，適用於 Python：

> **注意:** 本節會設定使用金鑰的 [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 範例。如果你的資源停用了 API 金鑰，請勿為了本課程而啟用金鑰：請改用 [第 06 課的免金鑰設定](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) 或 [第 17 課](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)。Foundry Local 不需要雲端金鑰，但首次下載模型/執行階段時需要網絡連線，而其預覽支援期限仍未經確認。

1. <strong>前往你的專案目錄</strong>: 開啟終端機或命令提示字元，並前往你想建立 `.env` 檔案的專案根目錄。

   ```bash
   cd path/to/your/project
   ```

2. **建立 `.env` 檔案**: 使用你偏好的文字編輯器建立一個名為 `.env`的新檔案。如果你使用命令列，可在 `touch` (Unix 系統) 或 `echo` (Windows):

   上使用

   ```bash
   touch .env
   ```

   。

   ```cmd
   echo . > .env
   ```

3. **編輯 `.env` 檔案**: 在文字編輯器中開啟 `.env` 檔案 (（例如 VS Code、Notepad++ 或任何其他編輯器）。在檔案中加入以下幾行，並以你實際的 Microsoft Foundry 專案端點和 API 金鑰取代佔位文字：)。

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. <strong>儲存檔案</strong>: 儲存變更並關閉文字編輯器。

5. **安裝 `python-dotenv`**: 如果你尚未安裝，便需要安裝 `python-dotenv` 套件，以便將環境變數從 `.env` 檔案載入 Python 應用程式。你可以使用以下指令安裝： `pip`:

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

完成了! 你已成功建立 `.env` 檔案、加入 Microsoft Foundry Models 認證資料，並將其載入 Python 應用程式。

🔐 切勿提交 .env；它已列入 .gitignore。
各服務供應商的完整指示請參閱 [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. 接下來做甚麼？

| 我想要…          | 前往…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| 開始第 1 課      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| 設定 LLM 服務供應商 | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| 認識其他學員 | [加入我們的 Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. 疑難排解

| 症狀                                   | 解決方法                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | 將 Python 加入 PATH，或安裝後重新開啟終端機            |
| `pip` 無法建置 wheels (Windows)       | `pip install --upgrade pip setuptools wheel` ，然後重試。        |
| `ModuleNotFoundError: dotenv`             | 執行 `pip install -r requirements.txt` (未安裝 env).   |
| Docker 建置失敗 <em>磁碟空間不足</em>        | Docker Desktop ▸ <em>設定</em> ▸ <em>資源</em> → 增加磁碟大小。 |
| VS Code 不斷提示重新開啟         | 你可能同時啟用了兩個選項；請選擇一個 (venv <strong>或</strong> 容器)|
| OpenAI 401 / 429 錯誤                   | 檢查 `OPENAI_API_KEY` 值 / 請求速率限制。             |
| Conda 找不到所要求的 Python 版本    | 檢查所選 channel 中可用的版本，或使用選項 A 安裝 Python.org 發行版。 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->