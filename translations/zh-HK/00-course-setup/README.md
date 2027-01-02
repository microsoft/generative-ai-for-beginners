# 開始修讀本課程

我們非常期待你開始修讀本課程，並看看生成式 AI 能啟發你構建甚麼!

為確保你順利完成課程，本頁列出設定步驟、技術要求，以及有需要時可尋求協助的地方。

## 設定步驟

開始修讀本課程前，你需要完成以下步驟。

首先選擇你的 <strong>模型</strong> 要在哪裏執行。在手提電腦上執行 Python，並不
會自動令課堂可以離線使用：雲端範例仍會向
其設定的供應商發出要求。選擇模型或付費部署前，請先查看 [供應商及生命週期指南](./03-providers.md?WT.mc_id=academic-105485-koreyst)
。

| 你的目標 | 起點 |
| --- | --- |
| 使用 Microsoft Foundry 雲端模型 | 按照 [雲端供應商設定指南](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal)操作。每個模型都需要部署、獲准的驗證方法，以及生命週期檢查。 |
| 使用已停用 API 金鑰的 Foundry 資源 | 使用 [Lesson 06 的免金鑰 Python 範例](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) ，或按照 Lesson 17 自身的設定操作。其他使用金鑰的範例需要調整；單靠 CLI 登入不會改變其驗證方式。 |
| 在自己的裝置上檢查已下載的模型 | 按照 [Foundry Local 文字診斷](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)操作。這是可選的預覽檢查，並非獲准取代六個月雲端實驗課的方案。請在原生環境中執行，不要在 Codespaces 內執行。 |

### 1. 複製此 Repo

[複製整個 repo](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) 到你自己的 GitHub 帳戶，這樣你便可以修改任何程式碼並完成挑戰。你也可以 [為此 repo 加星 (🌟) 標記](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ，以便更容易找到它及相關 repo。

### 2. 建立 codespace

為避免執行程式碼時遇上相依性問題，我們建議你在 [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

中修讀本課程 **程式碼 -> Codespaces -> 在 main 上新增**

![顯示建立 codespace 按鈕的對話方塊](../../../translated_images/zh-HK/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 為 OpenAI 範例新增秘密

1. ⚙️ 齒輪圖示 -> 命令面板 -> Codespaces：管理使用者秘密 -> 新增秘密。
2. 名稱 OPENAI_API_KEY，貼上你的金鑰，然後按「儲存」。

至於 [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)，請略過此 API 金鑰步驟。其 Python 和 .NET 範例會使用 Microsoft Entra ID 登入 Foundry 專案。請按照課堂本身的相依性及環境設定指示操作，包括 Python 3.12 或以上版本 (建議使用 3.14.11) ，或 .NET 8 SDK 或更新版本。

### 3. 接下來做甚麼？

| 我想要…          | 前往…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| 開始 Lesson 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| 離線工作        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| 設定 LLM 供應商 | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| 認識其他學員 | [加入我們的 Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 疑難排解


| 症狀                                   | 解決方法                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| 容器建置卡住 > 10 分鐘            | **Codespaces ➜「重建容器”**                            |
| `python: command not found`               | 終端機未連接；按一下 **+** ➜ *bash*                    |
| `401 Unauthorized` 來自 OpenAI            | 錯誤 / 已過期 `OPENAI_API_KEY`                                |
| VS Code 顯示「Dev container mounting…」   | 重新整理瀏覽器分頁 — Codespaces 有時會失去連線   |
| 找不到 Notebook 核心                   | Notebook 功能表 ➜ **核心 ▸ 選取核心 ▸ Python 3**           |

   Unix 系統：

   ```bash
   touch .env
   ```

   Windows：

   ```cmd
   echo . > .env
   ```

3. **編輯 `.env` 檔案**: 開啟 `.env` 文字編輯器中的檔案 (例如 VS Code、Notepad++ 或任何其他編輯器)。在檔案中加入以下幾行，並以你實際的 Microsoft Foundry Models 端點和金鑰取代佔位符 (請參閱 [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) 了解如何取得這些資料):

   > **注意:** 使用 [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 以使用代管模型。 [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 會使用 Microsoft Entra ID，而非模型 API 金鑰；請按照該課堂本身的設定指示操作。

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. <strong>儲存檔案</strong>: 儲存變更並關閉文字編輯器。

5. **安裝 `python-dotenv`**: 如果你尚未安裝，便需要安裝 `python-dotenv` 套件，以便從 `.env` 檔案將環境變數載入 Python 應用程式。你可以使用以下指令安裝： `pip`:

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

就是這樣! 你已成功建立 `.env` 檔案、加入 Microsoft Foundry Models 認證資料，並將它們載入 Python 應用程式。

## 如何在本機電腦執行

若要在本機執行 Python 範例， [請安裝 Python 3.14.11](https://www.python.org/downloads/release/python-31411/) 並按照 [本機設定指南](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)操作。Python 3.12 是本課程的最低要求。Lesson 17 有自己的相依性；其 .NET 替代方案需要 .NET 8 SDK 或更新版本。

然後若要使用此 repository，你需要將它複製到本機：

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

完成所有項目的複製後，你便可以開始!

## 可選步驟

### 安裝 Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) 是一款輕量級安裝程式，可用來安裝 [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)、Python 以及一些套件。
Conda 本身是一個套件管理器，方便你設定和切換不同的 Python [<strong>虛擬環境</strong>](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) 及套件。它亦有助安裝無法透過 `pip`.

取得的套件。你可以按照 [MiniConda 安裝指南](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) 進行設定。

安裝 Miniconda 後，你需要複製 [repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (（如果你尚未複製的話）)

使用提供的 `.devcontainer/environment.yml` 檔案。它會選取 Conda 的
channel 中可用的最新 Python 3.14 `defaults` 修補版本：

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda 發行版本可能會比 Python.org 滯後。若要使用確切的 Python 3.14.11 版本，
請按照 [本機設定指南](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
中的原生 Python 選項操作。若某課堂有自己的 requirements 檔案，請建立獨立環境，並
安裝該課堂所需的套件，而不要混合不同的 SDK 堆疊。

完成後，你可以在命令列/終端機

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

執行以下指令，建立 Conda 環境。遇到任何問題，請參閱 [Conda 環境指南](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) 。

### 使用 Visual Studio Code 和 Python 支援擴充功能

我們建議本課程使用 [Visual Studio Code (（VS Code）)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) 編輯器，並安裝 [Python 支援擴充功能](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) 。不過，這只是建議，並非硬性要求

> <strong>注意</strong>: 在 VS Code 中開啟課程 repository，即可選擇在容器內設定專案。這是因為課程 repository 中有 [特別的 `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) 目錄。稍後會再詳細介紹。

> <strong>注意</strong>: 在 VS Code 中複製並開啟目錄後，系統會自動建議你安裝 Python 支援擴充功能。

> <strong>注意</strong>: 如果 VS Code 建議你在容器中重新開啟 repository，請拒絕此要求，以便使用本機安裝的 Python 版本。

### 在瀏覽器中使用 Jupyter

你亦可以直接在瀏覽器中使用 [Jupyter 環境](https://jupyter.org?WT.mc_id=academic-105485-koreyst) 處理專案。傳統版 Jupyter 和 [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) 都提供相當方便的開發環境，具備自動完成、程式碼突顯等功能。

若要在本機啟動 Jupyter，請前往終端機/命令列，切換至課程目錄，然後執行：

```bash
jupyter notebook
```

或

```bash
jupyterhub
```

這會啟動一個 Jupyter 執行個體，而存取網址會顯示在命令列視窗中。

前往該網址後，你應該會看到課程大綱，並可瀏覽任何 `*.ipynb` 檔案。例如， `08-building-search-applications/python/oai-solution.ipynb`.

### 在容器中執行

除了在電腦或 Codespace 上完成所有設定外，另一個方法是使用 [容器](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)。課程 repository 中的特別 `.devcontainer` 資料夾讓 VS Code 可以在容器內設定專案。若不是在 Codespaces 中使用，便需要安裝 Docker。坦白說，這需要花點工夫，因此我們只建議有容器使用經驗的人採用此方法。

使用 GitHub Codespaces 時，確保 API 金鑰安全的最佳方法之一是使用 Codespace Secrets。請參閱 [Codespaces 秘密管理](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) 指南了解詳情。


## 課堂及技術要求

本課程設有講解生成式 AI 概念的「學習」課堂，以及提供實作程式碼範例的「構建」課堂，並會盡可能使用 **Python** 和 **TypeScript** 。

許多程式設計課堂會使用 Microsoft Foundry 中的 Azure OpenAI。你需要 Azure
訂閱、符合資格的模型部署，以及該範例支援的驗證方法。
模型存取權、區域、配額和生命週期各有不同。請按照
[供應商設定指南](./03-providers.md?WT.mc_id=academic-105485-koreyst) 操作，而不要
假設每個資源都允許使用 API 金鑰，或目錄中的每個模型都可以部署。

每個程式設計課堂亦包含一個 `README.md` 檔案，你可以在當中查看程式碼和輸出，而無須執行任何內容。

## 首次使用 Azure OpenAI 服務

如果你是第一次使用 Azure OpenAI 服務，請按照本指南了解如何 [建立及部署 Azure OpenAI 服務資源。](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## 首次使用 OpenAI API

如果你是第一次使用 OpenAI API，請按照指南了解如何 [建立及使用介面。](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## 認識其他學員

我們在官方 [AI Community Discord 伺服器](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) 建立了多個頻道，讓學員互相認識。這是與志同道合的創業者、開發者、學生，以及任何希望提升生成式 AI 能力的人交流的好方法。

[![加入 Discord 頻道](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

專案團隊亦會在此 Discord 伺服器上協助學員。

## 參與貢獻

本課程是一項開源計劃。如果你發現有可改善之處或問題，請建立 [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) 或提交 [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

。專案團隊會跟進所有貢獻。參與開源項目是拓展生成式 AI 事業的絕佳方式。

大部分貢獻都需要你同意貢獻者授權協議 (（CLA）) ，聲明你有權授予我們使用你的貢獻的權利，並確實作出此授權。詳情請瀏覽 [CLA（貢獻者授權協議）網站](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

重要提示：翻譯此 repo 的文字時，請勿使用機器翻譯。我們會透過社群核實譯文，因此請只為自己精通的語言提供翻譯。

提交 pull request 時，CLA-bot 會自動判斷你是否需要提供 CLA，並為 PR 加上適當標記 (例如標籤、留言)。只需按照機械人提供的指示操作即可。使用我們 CLA 的所有 repository，你只需完成此程序一次。

本專案採用 [Microsoft 開源行為守則](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)。如欲了解更多資訊，請閱讀行為守則常見問題，或聯絡 [電郵 opencode](mailto:opencode@microsoft.com) ，提出任何其他問題或意見。

## 立即開始

既然你已完成修讀本課程所需的步驟，現在就讓我們開始，先來看看 [生成式 AI 和大型語言模型的簡介](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->