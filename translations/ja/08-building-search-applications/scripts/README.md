# 文字起こしデータの準備

文字起こしデータ準備スクリプトは、YouTube動画の文字起こしをダウンロードし、OpenAI EmbeddingsとFunctionsを使用したセマンティック検索のサンプルで利用できるように準備します。

文字起こしデータ準備スクリプトは、Windows 11、macOS Ventura、Ubuntu 22.04の最新リリースでテストされています (およびそれ以降のバージョン).

## 必要なAzure OpenAI Serviceリソースを作成する

> [!IMPORTANT]
> OpenAIとの互換性を確保するため、Azure CLIを最新バージョンに更新することをお勧めします
> 参照： [ドキュメント](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. リソースグループを作成する

> [!NOTE]
> ここでは、East USにある「semantic-video-search」という名前のリソースグループを使用します。
> リソースグループの名前は変更できますが、リソースの場所を変更する場合は、 
> 以下の [モデルの利用可能性テーブル](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Azure OpenAI Serviceリソースを作成します。

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. このアプリケーションで使用するエンドポイントとキーを取得します

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. 次のモデルをデプロイします：
   - `text-embedding-3-small` バージョン `1`、次の名前で `text-embedding-3-small`
   - `gpt-5-mini` という名前で `gpt-5-mini`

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

## 必要なソフトウェア

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) 以上

## 環境変数

YouTube文字起こしデータ準備スクリプトを実行するには、次の環境変数が必要です。

### Windowsの場合

変数は次の `user` 環境変数に追加することをお勧めします。
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` で [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### LinuxおよびmacOSの場合

次のexport文を `~/.bashrc` または `~/.zshrc` ファイルに追加することをお勧めします。

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## 必要なPythonライブラリをインストールする

データ準備スクリプトはこのリポジトリに含まれているため、別のサンプルリポジトリをクローンする必要はありません。リポジトリのルートからscriptsフォルダーに移動し、仮想環境を作成します。

Windowsの場合：

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOSおよびLinuxの場合：

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## YouTube文字起こしデータ準備スクリプトを実行する

ご利用のオペレーティングシステムに応じたコマンドを `08-building-search-applications/scripts` フォルダーから実行します。スクリプトはYouTube Data APIとAzure OpenAIを呼び出すため、料金が発生する場合があります。

### Windowsの場合

```powershell
.\prepare_transcripts_ai_show.ps1
```

### macOSおよびLinuxの場合

```bash
./prepare_transcripts_ai_show.sh
```

3分間の検索インデックスは次の場所に書き込まれます `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->