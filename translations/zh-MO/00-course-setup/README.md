# 開始本課程

我們非常期待您開始本課程，並看看生成式 AI 會啟發您構建甚麼!

為確保您順利完成課程，本頁列出設定步驟、技術要求，以及在需要時可尋求協助的途徑。

## 設定步驟

要開始本課程，您需要完成以下步驟。

首先選擇您的 <strong>模型</strong> 將在哪裡執行。在手提電腦上執行 Python 並不
會自動令課程離線：雲端範例仍會向
其已設定的供應商發出請求。選擇模型或付費部署前，請查看 [供應商及生命週期指南](./03-providers.md?WT.mc_id=academic-105485-koreyst)
。

| 您的目標 | 起點 |
| --- | --- |
| 使用 Microsoft Foundry 雲端模型 | 請按照 [雲端供應商設定指南](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal)操作。每個模型都需要部署、獲允許的驗證方法，以及生命週期檢查。 |
| 使用已停用 API 金鑰的 Foundry 資源 | 使用 [Lesson 06 無金鑰 Python 範例](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) 或 Lesson 17 專屬的設定。其他依賴金鑰的範例需要調整；只登入 CLI 並不會改變其驗證方式。 |
| 在自己的裝置上檢視已下載的模型 | 請按照 [Foundry Local 文字診斷](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)操作。這是可選的預覽檢查，並非已獲准取代雲端實驗課程六個月的方案。請在原生環境中執行，勿在 Codespaces 內執行。 |

### 1. 分叉此專案庫

[分叉整個專案庫](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) 至您自己的 GitHub 帳戶，以便修改程式碼並完成挑戰。您也可以 [為此專案加星標 (🌟) 此專案庫](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) 以便更容易找到它及相關專案庫。

### 2. 建立 codespace

為避免執行程式碼時遇到相依性問題，我們建議您在 [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

在您的分叉版本中： **Code -> Codespaces -> New on main**

![顯示用於建立 codespace 的按鈕的對話方塊](../../../translated_images/zh-MO/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 為 OpenAI 範例新增密碼

1. ⚙️ 齒輪圖示 -> Command Pallete-> Codespaces : Manage user secret -> 新增密碼。
2. 名稱 OPENAI_API_KEY，貼上您的金鑰，然後按 Save。

至於 [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)，請略過此 API 金鑰步驟。其 Python 和 .NET 範例會使用 Microsoft Entra ID 登入 Foundry 專案。請按照該課程專屬的相依項目和環境設定操作，包括 Python 3.12+ (建議使用 3.14.11) 或 .NET 8 SDK 或更新版本。

### 3. 接下來呢？

| 我想要……          | 前往……                                                                  |
|---------------------|-------------------------------------------------------------------------|
| 開始 Lesson 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| 離線工作        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| 設定 LLM 供應商 | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| 認識其他學員 | [加入我們的 Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 疑難排解


| 症狀                                   | 解決方法                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| 容器建置卡住 > 10 分鐘            | **Codespaces ➜「重新建置容器」”**                            |
| `python: command not found`               | 終端機未連接；請按一下 **+** ➜ *bash*                    |
| `401 Unauthorized` 來自 OpenAI 的            | 錯誤 / 已過期 `OPENAI_API_KEY`                                |
| VS Code 顯示「Dev container mounting…」   | 重新整理瀏覽器分頁——Codespaces 有時會失去連線   |
| 找不到 Notebook 核心                   | Notebook 功能表 ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   以 Unix 為基礎的系統：

   ```bash
   touch .env
   ```

   Windows：

   ```cmd
   echo . > .env
   ```

3. **編輯 `.env` 檔案**: 開啟 `.env` 文字編輯器中的檔案 (例如 VS Code、Notepad++ 或任何其他編輯器)。在檔案中加入以下幾行，並以您實際的 Microsoft Foundry Models 端點和金鑰取代佔位文字 (請參閱 [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) 了解如何取得這些資料):

   > **注意:** 使用 [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 來使用託管模型。 [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 使用 Microsoft Entra ID，而非模型 API 金鑰；請按照該課程專屬的設定操作。

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. <strong>儲存檔案</strong>: 儲存變更並關閉文字編輯器。

5. **安裝 `python-dotenv`**: 如果您尚未安裝，便需要安裝 `python-dotenv` 套件，以便從 `.env` 檔案將環境變數載入 Python 應用程式。您可以使用以下指令安裝： `pip`:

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

就是這樣！! 您已成功建立 `.env` 檔案、加入 Microsoft Foundry Models 認證資料，並將其載入 Python 應用程式。

## 如何在本機電腦上執行

若要在本機執行 Python 範例，請 [安裝 Python 3.14.11](https://www.python.org/downloads/release/python-31411/) 並按照 [本機設定指南](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)操作。Python 3.12 是本課程要求的最低版本。Lesson 17 有其專屬的相依項目；其 .NET 替代方案需要 .NET 8 SDK 或更新版本。

然後，若要使用此專案庫，您需要將它複製到本機：

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

完成所有內容的簽出後，便可以開始!

## 可選步驟

### 安裝 Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) 是一個輕量安裝程式，可用於安裝 [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)、Python 及一些套件。
Conda 本身是一個套件管理程式，方便您設定及切換不同的 Python [<strong>虛擬環境</strong>](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) 和套件。它也很適合用來安裝無法透過 `pip`.

取得的套件。您可以按照 [MiniConda 安裝指南](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) 完成設定。

安裝 Miniconda 後，您需要複製 [專案庫](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (（如果您尚未複製）)

使用提供的 `.devcontainer/environment.yml` 檔案。它會選取 Conda
channel 中最新的 Python `defaults` 3.14 修補版本：

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda 的發行版本可能會落後於 Python.org。若要使用確切的 Python 3.14.11 版本，
請按照 [本機設定指南](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
中的原生 Python 方案操作。若課程有自己的需求檔案，請建立獨立環境，並
安裝該檔案所列的需求，而不要混用不同的 SDK 堆疊。

完成上述步驟後，您可以在命令列中執行以下指令，建立 Conda 環境/終端機

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

如遇到任何問題，請參閱 [Conda 環境指南](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) 。

### 使用配備 Python 支援擴充功能的 Visual Studio Code

我們建議本課程使用 [Visual Studio Code (（VS Code）)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) 編輯器，並安裝 [Python 支援擴充功能](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) 。不過，這只是建議，並非硬性要求

> <strong>注意</strong>: 在 VS Code 中開啟課程專案庫時，您可以選擇在容器內設定專案。這是因為課程專案庫中有 [特殊 `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) 目錄。稍後會再詳細說明。

> <strong>注意</strong>: 在 VS Code 中複製並開啟目錄後，系統會自動建議您安裝 Python 支援擴充功能。

> <strong>注意</strong>: 如果 VS Code 建議您在容器中重新開啟專案庫，請拒絕此要求，以便使用本機已安裝的 Python 版本。

### 在瀏覽器中使用 Jupyter

您亦可使用 [Jupyter 環境](https://jupyter.org?WT.mc_id=academic-105485-koreyst) 直接在瀏覽器中處理專案。傳統版 Jupyter 和 [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) 都提供相當完善的開發環境，具備自動完成、程式碼醒目顯示等功能。

若要在本機啟動 Jupyter，請前往終端機/命令列，瀏覽至課程目錄，然後執行：

```bash
jupyter notebook
```

或

```bash
jupyterhub
```

這會啟動 Jupyter 執行個體，並在命令列視窗中顯示存取網址。

存取該網址後，您應會看到課程大綱，並可瀏覽任何 `*.ipynb` 檔案。例如， `08-building-search-applications/python/oai-solution.ipynb`.

### 在容器中執行

除了在電腦或 Codespace 上完成所有設定外，另一個選擇是使用 [容器](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)。課程專案庫中的特殊 `.devcontainer` 資料夾可讓 VS Code 在容器內設定專案。在 Codespaces 以外的環境中，您需要安裝 Docker；坦白說，這需要花些功夫，因此我們只建議有容器使用經驗的人採用此方法。

在 GitHub Codespaces 中使用 API 金鑰時，保護金鑰安全的最佳方法之一是使用 Codespace Secrets。請參閱 [Codespaces 密碼管理](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) 指南，了解更多資訊。


## 課程及技術要求

本課程包括講解生成式 AI 概念的「Learn」課程，以及提供實作程式碼範例的「Build」課程；在可行情況下，範例會使用 **Python** 和 **TypeScript** 。

許多程式設計課程會使用 Microsoft Foundry 中的 Azure OpenAI。您需要 Azure
訂閱、符合資格的模型部署，以及範例所支援的驗證方法。
模型存取權、地區、配額和生命週期各有不同。請按照
[供應商設定指南](./03-providers.md?WT.mc_id=academic-105485-koreyst) 操作，而不要
假設每項資源都允許使用 API 金鑰，或目錄中的每個模型都能部署。

每個程式設計課程亦附有 `README.md` 檔案，您可以在不執行任何內容的情況下查看程式碼和輸出。

## 首次使用 Azure OpenAI 服務

如果您是首次使用 Azure OpenAI 服務，請按照此指南了解如何 [建立及部署 Azure OpenAI 服務資源。](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## 首次使用 OpenAI API

如果您是首次使用 OpenAI API，請按照指南了解如何 [建立及使用介面。](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## 認識其他學員

我們已在官方 [AI Community Discord 伺服器](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) 建立頻道，讓大家認識其他學員。這是與志同道合的企業家、建構者、學生，以及任何希望提升生成式 AI 能力的人交流的好方法。

[![加入 Discord 頻道](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

專案團隊亦會在此 Discord 伺服器上協助學員。

## 參與貢獻

本課程是一項開放原始碼計劃。如果您發現可改善之處或問題，請建立 [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) 或提交一項 [GitHub 問題](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

專案團隊會追蹤所有貢獻。參與開放原始碼是發展生成式 AI 職涯的絕佳方式。

大部分貢獻都需要您同意貢獻者授權協議 (CLA) ，聲明您有權授予我們使用您所作貢獻的權利，並確實作出此授權。詳情請瀏覽 [CLA（貢獻者授權協議）網站](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

重要提示：翻譯此專案庫中的文字時，請確保不要使用機器翻譯。我們會透過社群核實翻譯，因此請只為您精通的語言提供翻譯。

提交 pull request 時，CLA-bot 會自動判斷您是否需要提供 CLA，並為 PR 加上適當標記 (例如標籤、留言)。只需按照機器人提供的指示操作即可。您只需在所有使用我們 CLA 的專案庫中完成此步驟一次。

本專案已採用 [Microsoft 開放原始碼行為守則](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)。如需更多資訊，請閱讀《行為守則》常見問題，或聯絡 [電郵 opencode](mailto:opencode@microsoft.com) 提出其他問題或意見。

## 立即開始吧

現在你已完成修讀本課程所需的步驟，讓我們開始認識 [生成式人工智能和大型語言模型](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->