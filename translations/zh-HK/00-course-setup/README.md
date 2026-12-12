# 開始本課程

我們非常期待你開始本課程，看看生成式 AI 能啟發你打造甚麼!

為確保你順利完成課程，本頁會介紹設定步驟、技術要求，以及在有需要時如何尋求協助。

## 設定步驟

要開始修讀本課程，你需要完成以下步驟。

### 1. Fork 此 Repo

[Fork 整個 repo](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) 到你自己的 GitHub 帳戶，以便修改程式碼並完成各項挑戰。你也可以 [為此 repo 加星 (🌟) 此 repo](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) 以便更容易找到它和相關的 repo。

### 2. 建立 codespace

為避免執行程式碼時遇到相依性問題，我們建議你在 [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

在你的 fork 中： **Code -> Codespaces -> New on main**

![顯示建立 codespace 按鈕的對話方塊](../../../translated_images/zh-HK/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 為 OpenAI 範例新增密碼

1. ⚙️ 齒輪圖示 -> 命令選擇區 -> Codespaces：管理使用者密碼 -> 新增密碼。
2. 名稱 OPENAI_API_KEY，貼上你的金鑰，然後按「Save」。

至於 [第 17 課](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)，請略過此 API 金鑰步驟。其 Python 和 .NET 範例會使用 Microsoft Entra ID 登入 Foundry 專案。請依照該課程本身的相依項目和環境設定指示操作，包括 Python 3.12+ (建議使用 3.14.11) 或 .NET 8 SDK 或更新版本。

### 3. 接下來呢？

| 我想要……          | 前往……                                                                  |
|---------------------|-------------------------------------------------------------------------|
| 開始第 1 課      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| 離線工作        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| 設定 LLM 提供者 | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| 認識其他學員 | [加入我們的 Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 疑難排解


| 症狀                                   | 解決方法                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| 容器建置停滯 > 10 分鐘            | **Codespaces ➜「Rebuild Container」”**                            |
| `python: command not found`               | 終端機未連接；按一下 **+** ➜ *bash*                    |
| `401 Unauthorized` 來自 OpenAI            | 錯誤 / 已過期 `OPENAI_API_KEY`                                |
| VS Code 顯示「Dev container mounting…」   | 重新整理瀏覽器分頁 — Codespaces 有時會失去連線   |
| 找不到 Notebook 核心                   | Notebook 選單 ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix 系統：

   ```bash
   touch .env
   ```

   Windows：

   ```cmd
   echo . > .env
   ```

3. **編輯 `.env` 檔案**: 開啟 `.env` 文字編輯器中的檔案 (例如 VS Code、Notepad++ 或任何其他編輯器)。在檔案中加入以下幾行，並以你的 Microsoft Foundry Models 端點和金鑰取代佔位符 (請參閱 [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) 以了解如何取得這些資料):

   > **注意:** 使用 [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 來使用代管模型。 [第 17 課](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 會使用 Microsoft Entra ID，而非模型 API 金鑰；請按照該課程內的設定指示操作。

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. <strong>儲存檔案</strong>: 儲存變更並關閉文字編輯器。

5. **安裝 `python-dotenv`**: 如果你尚未安裝，便需要安裝 `python-dotenv` 套件，以便從 `.env` 檔案將環境變數載入 Python 應用程式。你可以使用以下方式安裝： `pip`:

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

## 如何在你的電腦上本機執行

若要在本機執行 Python 範例， [請安裝 Python 3.14.11](https://www.python.org/downloads/release/python-31411/) 並按照 [本機設定指南](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)操作。Python 3.12 是本課程的最低要求。第 17 課有自己的相依項目；其 .NET 替代方案需要 .NET 8 SDK 或更新版本。

接著要使用此 repo，你需要將它複製到本機：

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

完成所有檔案的下載後，就可以開始了!

## 選用步驟

### 安裝 Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) 是一個輕量級安裝程式，可用來安裝 [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)、Python 以及一些套件。
Conda 本身是套件管理程式，可讓你輕鬆設定及切換不同的 Python [<strong>虛擬環境</strong>](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) 和套件。它也方便你安裝無法透過 `pip`.

取得的套件。你可以按照 [MiniConda 安裝指南](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) 進行設定。

安裝 Miniconda 後，你需要複製 [repo](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (（如果你尚未複製）)

使用提供的 `.devcontainer/environment.yml` 檔案。它會選取 Conda 的
頻道中最新的 Python 3.14 `defaults` 修補版本：

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda 發佈版本可能會比 Python.org 慢。若要使用確切的 Python 3.14.11 版本，
請按照 [本機設定指南](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
中適用於該課程的原生 Python 選項操作。如課程有自己的需求檔案，請建立獨立環境，並
安裝該檔案中的需求，而不要混用不同的 SDK 堆疊。

完成後，你可以在命令列中執行以下指令，建立 Conda 環境/終端機

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

如遇到任何問題，請參閱 [Conda 環境指南](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) 。

### 使用 Visual Studio Code 和 Python 支援擴充功能

我們建議本課程使用已安裝 [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) 編輯器，並安裝 [Python 支援擴充功能](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) 。不過，這只是建議，並非必要要求

> <strong>注意</strong>: 在 VS Code 中開啟課程 repo 後，你可以選擇在容器中設定專案。這是因為課程 repo 中有 [特殊 `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) 目錄。稍後會再詳述。

> <strong>注意</strong>: 在 VS Code 中複製並開啟目錄後，VS Code 會自動建議你安裝 Python 支援擴充功能。

> <strong>注意</strong>: 如果 VS Code 建議你在容器中重新開啟 repo，請拒絕此要求，以便使用本機安裝的 Python 版本。

### 在瀏覽器中使用 Jupyter

你也可以使用 [Jupyter 環境](https://jupyter.org?WT.mc_id=academic-105485-koreyst) 直接在瀏覽器中處理專案。傳統版 Jupyter 和 [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) 都能提供相當舒適的開發環境，並具備自動完成、程式碼語法突顯等功能。

若要在本機啟動 Jupyter，請前往終端機/命令列，切換至課程目錄，然後執行：

```bash
jupyter notebook
```

或

```bash
jupyterhub
```

這會啟動 Jupyter 執行個體，並在命令列視窗中顯示存取網址。

存取該網址後，你應該會看到課程大綱，並可瀏覽任何 `*.ipynb` 檔案。例如， `08-building-search-applications/python/oai-solution.ipynb`.

### 在容器中執行

除了在電腦或 Codespace 上完成所有設定外，另一個選擇是使用 [容器](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)。課程 repo 中的特殊 `.devcontainer` 資料夾可讓 VS Code 在容器中設定專案。在 Codespaces 以外的環境中，這需要安裝 Docker；老實說，設定過程有點繁複，因此我們只建議有容器使用經驗的人採用此方法。

使用 GitHub Codespaces 時，保障 API 金鑰安全的最佳方法之一是使用 Codespace Secrets。請參閱 [Codespaces 密碼管理](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) 指南，了解更多資訊。


## 課程和技術要求

本課程包含講解生成式 AI 概念的「Learn」課程，以及提供實作程式碼範例的「Build」課程，並會在可行情況下使用 **Python** 和 **TypeScript** 。

在程式設計課程中，我們會在 Microsoft Foundry 中使用 Azure OpenAI。你需要 Azure 訂閱和 API 金鑰。任何人都可使用，無須申請，因此你可以 [建立 Microsoft Foundry 資源並部署模型](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) 以取得端點和金鑰。

每個程式設計課程亦附有一個 `README.md` 檔案，讓你無須執行任何程式便可檢視程式碼和輸出。

## 首次使用 Azure OpenAI Service

如果你是首次使用 Azure OpenAI service，請按照此指南了解如何 [建立並部署 Azure OpenAI Service 資源。](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## 首次使用 OpenAI API

如果你是首次使用 OpenAI API，請按照指南了解如何 [建立及使用介面。](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## 認識其他學員

我們在官方 [AI Community Discord 伺服器](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) 中建立了多個頻道，方便你認識其他學員。這是與志同道合的企業家、開發者、學生，以及任何希望提升生成式 AI 技能的人建立聯繫的好方法。

[![加入 Discord 頻道](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

專案團隊亦會在此 Discord 伺服器中協助學員。

## 作出貢獻

本課程是一項開源計劃。如果你發現有可改善之處或問題，請建立 [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) 或提交 [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

專案團隊會追蹤所有貢獻。參與開源是發展生成式 AI 事業的絕佳方法。

大部分貢獻都需要你同意貢獻者授權協議 (CLA) ，聲明你有權並確實授予我們使用你所作貢獻的權利。詳情請瀏覽 [CLA，貢獻者授權協議網站](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

重要提示：翻譯此 repo 中的文字時，請確保不要使用機器翻譯。我們會透過社群核實翻譯，因此請只自願翻譯你熟練掌握的語言。

提交 pull request 時，CLA-bot 會自動判斷你是否需要提供 CLA，並為 PR 加上適當標記 (例如標籤、留言)。只需按照機械人提供的指示操作即可。你只需要在所有使用我們 CLA 的 repo 中完成一次此程序。

此專案採用了 [Microsoft 開源行為守則](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)。如需更多資訊，請閱讀行為守則常見問題，或聯絡 [電郵 opencode](mailto:opencode@microsoft.com) 提出其他問題或意見。

## 開始吧

現在你已完成修讀本課程所需的步驟，讓我們開始 [認識生成式 AI 和 LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->