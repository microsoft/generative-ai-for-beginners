# 開始學習本課程

我們非常期待你開始學習本課程，並看看生成式 AI 能激發你打造出什麼作品!

為了確保你順利學習，本頁列出設定步驟、技術需求，以及需要協助時可尋求支援的管道。

## 設定步驟

若要開始學習本課程，請完成下列步驟。

首先，選擇你的 <strong>模型</strong> 要在哪裡執行。在筆記型電腦上執行 Python，並不會
自動讓課程離線：雲端範例仍會將要求傳送至
其設定的供應商。選擇模型或付費部署前，請先查看 [供應商與生命週期指南](./03-providers.md?WT.mc_id=academic-105485-koreyst)
。

| 你的目標 | 起點 |
| --- | --- |
| 使用 Microsoft Foundry 雲端模型 | 請依照 [雲端供應商設定指南](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal)操作。每個模型都需要部署、允許的驗證方式，以及生命週期檢查。 |
| 使用已停用 API 金鑰的 Foundry 資源 | 使用 [無金鑰的 Lesson 06 Python 範例](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) ，或依照 Lesson 17 自身的設定方式操作。其他使用金鑰的範例需要調整；僅登入 CLI 並不會改變這些範例的驗證方式。 |
| 在自己的裝置上檢查已下載的模型 | 請依照 [Foundry Local 文字診斷](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)操作。這是可選的預覽檢查，並非經過六個月核准、可取代雲端實驗課的方案。請在原生環境中執行，不要在 Codespaces 中執行。 |

### 1. Fork 此儲存庫

[Fork 整個儲存庫](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) 到你自己的 GitHub 帳戶，這樣你就能修改程式碼並完成挑戰。你也可以 [為此儲存庫加星號 (🌟) ，](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) 方便日後找到它及相關儲存庫。

### 2. 建立 codespace

為避免執行程式碼時發生相依性問題，我們建議在 [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

中學習本課程。 **在你的分支中，依序選擇 Code -> Codespaces -> New on main**

![顯示用來建立 codespace 的按鈕的對話方塊](../../../translated_images/zh-TW/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 為 OpenAI 範例新增密碼

1. ⚙️ 齒輪圖示 -> 命令選擇區 -> Codespaces：管理使用者密碼 -> 新增密碼。
2. 名稱 OPENAI_API_KEY，貼上你的金鑰，然後按一下 Save。

若要執行 [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)，請略過此 API 金鑰步驟。其 Python 和 .NET 範例會使用 Microsoft Entra ID 登入 Foundry 專案。請依照該課程自己的相依性與環境設定操作，包括 Python 3.12 以上版本 (建議使用 3.14.11) 或 .NET 8 SDK 以上版本。

### 3. 接下來呢？

| 我想要……          | 前往……                                                                  |
|---------------------|-------------------------------------------------------------------------|
| 開始 Lesson 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| 離線作業        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| 設定 LLM 供應商 | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| 認識其他學員 | [加入我們的 Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 疑難排解


| 症狀                                   | 修正方式                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| 容器建置卡住 > 10 分鐘            | **Codespaces ➜「重新建置容器」”**                            |
| `python: command not found`               | 終端機未連線；請按一下 **+** ➜ *bash*                    |
| `401 Unauthorized` （來自 OpenAI）            | 錯誤 / 已過期 `OPENAI_API_KEY`                                |
| VS Code 顯示「正在掛接開發容器……」   | 重新整理瀏覽器分頁——Codespaces 有時會失去連線   |
| 找不到 Notebook 核心                   | Notebook 選單 ➜ **核心 ▸ 選取核心 ▸ Python 3**           |

   Unix 系統：

   ```bash
   touch .env
   ```

   Windows：

   ```cmd
   echo . > .env
   ```

3. **編輯 `.env` 檔案**: 以文字編輯器開啟 `.env` 檔案 (例如 VS Code、Notepad++ 或任何其他編輯器)。將下列幾行加入檔案，並以你實際的 Microsoft Foundry Models 端點和金鑰取代預留位置 (請參閱 [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) 以瞭解如何取得這些資訊):

   > **注意:** 請使用 [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 來使用代管模型。 [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 使用 Microsoft Entra ID，而非模型 API 金鑰；請依照該課程內的設定指示操作。

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. <strong>儲存檔案</strong>: 儲存變更並關閉文字編輯器。

5. **安裝 `python-dotenv`**: 如果你尚未安裝，請先安裝 `python-dotenv` 套件，以便從 `.env` 檔案將環境變數載入 Python 應用程式。你可以使用以下方式安裝 `pip`:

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

## 如何在本機電腦上執行

若要在本機執行 Python 範例， [請安裝 Python 3.14.11](https://www.python.org/downloads/release/python-31411/) 並依照 [本機設定指南](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)操作。課程最低需求為 Python 3.12。Lesson 17 有自己的相依套件；其 .NET 替代方案需要 .NET 8 SDK 以上版本。

接著，若要使用此儲存庫，你需要複製它：

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

完成所有檔案的複製後，就可以開始了!

## 選用步驟

### 安裝 Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) 是一個輕量級安裝程式，可用來安裝 [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)、Python 以及一些套件。
Conda 本身是套件管理員，可讓你輕鬆設定及切換不同的 Python [<strong>虛擬環境</strong>](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) 和套件。它也方便你安裝無法透過 `pip`.

取得的套件。你可以依照 [MiniConda 安裝指南](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) 完成設定。

安裝 Miniconda 後，你需要複製 [儲存庫](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (（如果你尚未複製）)

使用提供的 `.devcontainer/environment.yml` 檔案。它會選擇 Conda
通道中可用的最新 Python `defaults` 3.14 修補版本：

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda 的版本更新可能會落後於 Python.org。若要使用確切的 Python 3.14.11 版本，
請依照 [本機設定指南](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
中的原生 Python 選項操作。對於有專屬需求檔案的課程，請建立個別的環境，並
安裝該課程的需求套件，不要混用不同的 SDK 堆疊。

完成後，你可以在命令列中執行下列命令，建立 Conda 環境/終端機

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

如遇到任何問題，請參閱 [Conda 環境指南](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) 。

### 搭配 Python 支援擴充功能使用 Visual Studio Code

我們建議在本課程中使用 [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) 編輯器，並安裝 [Python 支援擴充功能](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) 。不過，這只是建議，並非必要條件

> <strong>注意</strong>: 在 VS Code 中開啟課程儲存庫時，你可以選擇在容器中設定專案。這是因為課程儲存庫中有 [特殊的 `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) 目錄。稍後會再詳細說明。

> <strong>注意</strong>: 在 VS Code 中複製並開啟目錄後，系統會自動建議你安裝 Python 支援擴充功能。

> <strong>注意</strong>: 如果 VS Code 建議你在容器中重新開啟儲存庫，請拒絕此要求，以便使用本機安裝的 Python 版本。

### 在瀏覽器中使用 Jupyter

你也可以使用 [Jupyter 環境](https://jupyter.org?WT.mc_id=academic-105485-koreyst) 直接在瀏覽器中進行專案作業。傳統版 Jupyter 和 [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) 都提供相當便利的開發環境，具備自動完成、程式碼醒目提示等功能。

若要在本機啟動 Jupyter，請前往終端機/命令列，切換至課程目錄，然後執行：

```bash
jupyter notebook
```

或

```bash
jupyterhub
```

這會啟動 Jupyter 執行個體，並在命令列視窗中顯示存取網址。

開啟網址後，你應該會看到課程大綱，並能瀏覽任何 `*.ipynb` 檔案。例如， `08-building-search-applications/python/oai-solution.ipynb`.

### 在容器中執行

除了在電腦或 Codespace 上完成所有設定之外，另一個選擇是使用 [容器](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)。儲存庫中的特殊 `.devcontainer` 資料夾可讓 VS Code 在容器中設定專案。在 Codespaces 以外的環境中，你需要安裝 Docker；坦白說，這需要花一些功夫，因此我們只建議有容器使用經驗的人採用此方式。

在 GitHub Codespaces 中使用 API 金鑰時，保護金鑰安全的最佳方式之一是使用 Codespace Secrets。請參閱 [Codespaces 密碼管理](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) 指南，瞭解更多資訊。


## 課程與技術需求

本課程包含介紹生成式 AI 概念的「學習」課程，以及提供實作程式碼範例的「實作」課程，並盡可能使用 **Python** 和 **TypeScript** 。

許多程式設計課程會使用 Microsoft Foundry 中的 Azure OpenAI。你需要 Azure
訂用帳戶、符合資格的模型部署，以及該範例支援的驗證方式。
模型存取權、區域、配額和生命週期各不相同。請依照
[供應商設定指南](./03-providers.md?WT.mc_id=academic-105485-koreyst) 操作，而不要
假設每個資源都允許使用 API 金鑰，或每個目錄中的模型都能部署。

每個程式設計課程也都包含一個 `README.md` 檔案，你可以在其中查看程式碼和輸出結果，而不必執行任何內容。

## 第一次使用 Azure OpenAI 服務

如果你是第一次使用 Azure OpenAI 服務，請依照本指南瞭解如何 [建立並部署 Azure OpenAI 服務資源。](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## 第一次使用 OpenAI API

如果你是第一次使用 OpenAI API，請依照指南瞭解如何 [建立並使用介面。](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## 認識其他學員

我們在官方 [AI Community Discord 伺服器](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) 中建立了頻道，供學員彼此交流。這是與志同道合的創業者、開發者、學生，以及任何想提升生成式 AI 能力的人建立人脈的絕佳方式。

[![加入 Discord 頻道](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

專案團隊也會在這個 Discord 伺服器中協助學員。

## 參與貢獻

本課程為開放原始碼計畫。如果你發現可改進之處或問題，請建立 [提取要求](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) 或回報一個 [GitHub 問題](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

專案團隊會追蹤所有貢獻。參與開放原始碼是建立生成式 AI 職涯的絕佳方式。

大多數貢獻都需要你同意貢獻者授權協議 (CLA) ，聲明你有權授予我們使用你所提交貢獻的權利，且確實同意授予此權利。如需詳細資訊，請造訪 [CLA（貢獻者授權協議）網站](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

重要：翻譯此儲存庫中的文字時，請勿使用機器翻譯。我們會透過社群驗證翻譯，因此請只自願翻譯你精通的語言。

提交提取要求時，CLA 機器人會自動判斷你是否需要提供 CLA，並適當標示 PR (例如標籤、留言)。只要依照機器人提供的指示操作即可。你只需在所有使用我們 CLA 的儲存庫中完成一次。

本專案採用 [Microsoft 開放原始碼行為準則](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)。如需更多資訊，請閱讀行為準則常見問題，或聯絡 [寄送電子郵件給 opencode](mailto:opencode@microsoft.com) 提出其他問題或意見。

## 開始吧

既然你已完成本課程所需的步驟，讓我們開始認識 [生成式 AI 與大型語言模型](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->