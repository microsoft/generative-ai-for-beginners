# 開始本課程

我們非常期待您開始本課程，看看生成式 AI 能激發您打造出什麼!

為確保您順利完成課程，本頁說明設定步驟、技術需求，以及需要協助時可取得支援的管道。

## 設定步驟

開始本課程前，您需要完成以下步驟。

### 1. Fork 此 Repo

[Fork 整個 Repo](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) 到您自己的 GitHub 帳戶，這樣就能修改程式碼並完成挑戰。您也可以 [為 (🌟) 此 Repo 加星號](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ，以便更輕鬆地找到它和相關的 Repo。

### 2. 建立 codespace

為避免執行程式碼時發生相依性問題，我們建議您在 [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

在您的 fork 中： **Code -> Codespaces -> 在 main 上建立新的**

![建立 codespace 的對話框，顯示相關按鈕](../../../translated_images/zh-TW/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 為 OpenAI 範例新增密鑰

1. ⚙️ 齒輪圖示 -> 命令選擇區 -> Codespaces：管理使用者密鑰 -> 新增密鑰。
2. 名稱 OPENAI_API_KEY，貼上您的金鑰，然後按一下 Save。

若要進行 [第 17 課](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)，請略過此 API 金鑰步驟。其 Python 和 .NET 範例使用 Microsoft Entra ID 登入 Foundry 專案。請依照該課程本身的相依性和環境設定說明操作，包括 Python 3.12 以上版本 (建議使用 3.14.11) 或 .NET 8 SDK 以上版本。

### 3. 接下來呢？

| 我想要…          | 前往…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| 開始第 1 課      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| 離線作業        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| 設定 LLM 提供者 | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| 認識其他學員 | [加入我們的 Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 疑難排解


| 症狀                                   | 解決方法                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| 容器建置卡住 > 10 分鐘            | **Codespaces ➜「重新建置容器」”**                            |
| `python: command not found`               | 終端機未連線；請按一下 **+** ➜ *bash*                    |
| `401 Unauthorized` （來自 OpenAI）            | 錯誤或 / 已過期 `OPENAI_API_KEY`                                |
| VS Code 顯示「正在掛接開發容器…」   | 重新整理瀏覽器分頁—Codespaces 有時會失去連線   |
| 找不到筆記本核心                   | 筆記本功能表 ➜ **核心 ▸ 選取核心 ▸ Python 3**           |

   Unix 系統：

   ```bash
   touch .env
   ```

   Windows：

   ```cmd
   echo . > .env
   ```

3. **編輯 `.env` 檔案**: 開啟 `.env` 檔案並使用文字編輯器編輯 (例如 VS Code、Notepad++ 或任何其他編輯器)。將下列幾行新增至檔案，並將預留位置替換為您實際的 Microsoft Foundry Models 端點和金鑰 (請參閱 [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) 以了解如何取得這些資訊):

   > **注意:** 使用 [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 來使用代管模型。 [第 17 課](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 使用 Microsoft Entra ID，而非模型 API 金鑰；請依照該課程專屬的設定說明操作。

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. <strong>儲存檔案</strong>: 儲存變更並關閉文字編輯器。

5. **安裝 `python-dotenv`**: 如果您尚未安裝，則需要安裝 `python-dotenv` 套件，才能從 `.env` 檔案將環境變數載入 Python 應用程式。您可以使用以下指令安裝 `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **在 Python 指令碼中載入環境變數**: 在 Python 指令碼中，使用 `python-dotenv` 套件，從 `.env` 檔案載入環境變數：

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

就這麼簡單! 您已成功建立 `.env` 檔案，新增 Microsoft Foundry Models 認證資料，並將其載入 Python 應用程式。

## 如何在本機電腦上執行

若要在本機執行 Python 範例， [請安裝 Python 3.14.11](https://www.python.org/downloads/release/python-31411/) 並依照 [本機設定指南](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)操作。課程最低需求為 Python 3.12。第 17 課有自己的相依套件；其 .NET 替代方案需要 .NET 8 SDK 以上版本。

接著，若要使用此存放庫，您需要將它複製到本機：

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

完成所有檔案的複製後，就可以開始了!

## 選用步驟

### 安裝 Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) 是輕量級安裝程式，可用來安裝 [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)、Python 及一些套件。
Conda 本身是套件管理員，可讓您輕鬆設定和切換不同的 Python [<strong>虛擬環境</strong>](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) 與套件。它也能方便您安裝無法透過 `pip`.

您可以依照 [MiniConda 安裝指南](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) 完成設定。

安裝 Miniconda 後，您需要複製 [存放庫](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (（如果您尚未複製）)

使用提供的 `.devcontainer/environment.yml` 檔案。此檔案會選取 Conda
通道中可用的最新 Python 3.14 `defaults` 修補程式版本：

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda 發行版本可能會晚於 Python.org。若要使用確切的 Python 3.14.11 版本，
請依照 [本機設定指南](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
中的原生 Python 選項操作。若課程有自己的需求檔案，請建立個別環境，並
安裝該課程的需求，而不要混用不同的 SDK 堆疊。

完成後，您可以在命令列/終端機

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

中執行下列指令，建立 Conda 環境。 [如果遇到任何問題，請參閱](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) Conda 環境指南。

### 搭配 Python 支援擴充功能使用 Visual Studio Code

我們建議您在本課程中使用 [Visual Studio Code (（VS Code）)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) 編輯器，並安裝 [Python 支援擴充功能](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) 。不過，這只是建議，並非必要條件

> <strong>注意</strong>: 在 VS Code 中開啟課程存放庫時，您可以選擇在容器中設定專案。這是因為課程存放庫中包含 [特殊的 `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) 目錄。稍後會進一步說明。

> <strong>注意</strong>: 在 VS Code 中複製並開啟目錄後，系統會自動建議您安裝 Python 支援擴充功能。

> <strong>注意</strong>: 如果 VS Code 建議您在容器中重新開啟存放庫，請拒絕此要求，以便使用本機安裝的 Python。

### 在瀏覽器中使用 Jupyter

您也可以使用 [Jupyter 環境](https://jupyter.org?WT.mc_id=academic-105485-koreyst) 直接在瀏覽器中處理專案。傳統版 Jupyter 和 [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) 都提供相當便利的開發環境，具備自動完成、程式碼醒目提示等功能。

若要在本機啟動 Jupyter，請開啟終端機/命令列，前往課程目錄，然後執行：

```bash
jupyter notebook
```

或

```bash
jupyterhub
```

這會啟動 Jupyter 執行個體，並在命令列視窗中顯示其存取網址。

前往該網址後，您應該會看到課程大綱，並可瀏覽任何 `*.ipynb` 檔案。例如， `08-building-search-applications/python/oai-solution.ipynb`.

### 在容器中執行

除了在電腦或 Codespace 上完成所有設定之外，您也可以改用 [容器](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)。課程存放庫中的特殊 `.devcontainer` 資料夾可讓 VS Code 在容器中設定專案。在 Codespaces 以外的環境中，您需要安裝 Docker；坦白說，這需要花些工夫，因此我們只建議有容器使用經驗的使用者採用此方式。

在 GitHub Codespaces 中使用 API 金鑰時，保護金鑰安全的最佳方式之一是使用 Codespace Secrets。請參閱 [Codespaces 密鑰管理](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) 指南，進一步了解相關資訊。


## 課程與技術需求

本課程包含說明生成式 AI 概念的「學習」課程，以及提供實作程式碼範例的「建置」課程，並盡可能提供 **Python** 和 **TypeScript** 兩種語言的範例。

在程式設計課程中，我們會使用 Microsoft Foundry 中的 Azure OpenAI。您需要 Azure 訂用帳戶和 API 金鑰。此服務開放使用，不需申請，因此您可以 [建立 Microsoft Foundry 資源並部署模型](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) 以取得端點和金鑰。

每堂程式設計課也會附上 `README.md` 檔案，讓您不必執行任何程式，即可檢視程式碼和輸出結果。

## 初次使用 Azure OpenAI 服務

如果您是第一次使用 Azure OpenAI 服務，請參閱此指南，了解如何 [建立並部署 Azure OpenAI 服務資源。](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## 初次使用 OpenAI API

如果您是第一次使用 OpenAI API，請參閱指南，了解如何 [建立並使用介面。](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## 認識其他學員

我們已在官方 [AI Community Discord 伺服器](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) 建立交流頻道，讓學員彼此認識。這是與志同道合的創業者、建置者、學生，以及任何想精進生成式 AI 技能的人交流的絕佳方式。

[![加入 Discord 頻道](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

專案團隊也會在這個 Discord 伺服器上協助學員。

## 參與貢獻

本課程是開放原始碼計畫。如果您發現可改進之處或問題，請建立 [提取要求](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) 或回報一個 [GitHub 問題](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

專案團隊會追蹤所有貢獻。參與開放原始碼是拓展生成式 AI 職涯的絕佳方式。

大多數貢獻都需要您同意貢獻者授權協議 (（CLA）) ，聲明您有權授予我們使用您貢獻內容的權利，且確實授予了該權利。如需詳細資訊，請造訪 [CLA（貢獻者授權協議）網站](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

重要事項：翻譯此存放庫中的文字時，請勿使用機器翻譯。我們會透過社群驗證翻譯內容，因此請只認領您熟悉語言的翻譯工作。

提交提取要求時，CLA-bot 會自動判斷您是否需要提供 CLA，並適當標示 PR (（例如標籤、留言）)。只要依照機器人提供的指示操作即可。您只需在使用我們 CLA 的所有存放庫中完成一次。

本專案採用 [Microsoft 開放原始碼行為準則](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)。如需詳細資訊，請閱讀行為準則常見問題，或聯絡 [opencode 電子郵件](mailto:opencode@microsoft.com) 提出其他問題或意見。

## 開始吧

現在您已完成修讀本課程所需的步驟，接下來就讓我們開始 [認識生成式 AI 與 LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->