# 轉錄資料準備

轉錄資料準備指令碼會下載 YouTube 影片的逐字稿，並為 Semantic Search with OpenAI Embeddings and Functions 範例做好準備。

轉錄資料準備指令碼已在最新版本的 Windows 11、macOS Ventura 和 Ubuntu 22.04 (及以上版本上測試).

## 建立所需的 Azure OpenAI Service 資源

> [!IMPORTANT]
> 建議你將 Azure CLI 更新至最新版本，以確保與 OpenAI 相容
> 請參閱 [文件](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. 建立資源群組

> [!NOTE]
> 在以下指示中，我們會使用位於美國東部的「semantic-video-search」資源群組。
> 你可以更改資源群組的名稱，但若要更改資源的位置， 
> 請查看 [模型可用性表格](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. 建立 Azure OpenAI Service 資源。

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. 取得此應用程式所需的端點和金鑰

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. 部署以下模型：
   - `text-embedding-3-small` 版本 `1`，名稱為 `text-embedding-3-small`
   - `gpt-5-mini` 名稱為 `gpt-5-mini`

```console
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --scale-settings-scale-type "Standard"
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name gpt-5-mini \
    --model-name gpt-5-mini \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "Standard"
```

## 所需軟件

- [Python 3.12 或更新版本](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst)；建議在新環境中使用 Python 3.14.11。

## 環境變數

執行 YouTube 轉錄資料準備指令碼需要以下環境變數。

### 在 Windows 上

建議將變數新增至你的 `user` 環境變數。
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` 供 [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### 在 Linux 和 macOS 上

建議將以下匯出指令新增至你的 `~/.bashrc` 或 `~/.zshrc` 檔案。

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## 安裝所需的 Python 程式庫

資料準備指令碼已包含在此存放庫中；你無需複製另一個範例存放庫。在存放庫根目錄中，進入 scripts 資料夾並建立虛擬環境。

在 Windows 上：

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 和 Linux 上：

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## 執行 YouTube 轉錄資料準備指令碼

在 `08-building-search-applications/scripts` 資料夾中，執行適用於你作業系統的指令。指令碼會呼叫 YouTube Data API 和 Azure OpenAI，可能會產生費用。

### 在 Windows 上

```powershell
.\prepare_transcripts_ai_show.ps1
```

### 在 macOS 和 Linux 上

```bash
./prepare_transcripts_ai_show.sh
```

三分鐘搜尋索引會寫入 `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->