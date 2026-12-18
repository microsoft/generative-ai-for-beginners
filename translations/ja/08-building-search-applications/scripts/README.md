# 文字起こしデータの準備

文字起こしデータ準備スクリプトは、YouTube動画の文字起こしをダウンロードし、Semantic Search with OpenAI Embeddings and Functions サンプルで使用できるように準備します。

文字起こしデータ準備スクリプトは、Windows 11、macOS Ventura、Ubuntu 22.04の最新リリースでテストされています (以降).

## 必要なAzure OpenAI Serviceリソースを作成する

> [!IMPORTANT]
> OpenAIとの互換性を確保するため、Azure CLIを最新バージョンに更新することをおすすめします
> 詳細は [ドキュメントを参照してください](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. リソースグループを作成する

> [!NOTE]
> ここでは、East USに「semantic-video-search」という名前のリソースグループを使用します。
> リソースグループ名は変更できますが、リソースの場所を変更する場合は、 
> 確認してください： [モデルの利用可能状況の表](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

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
   - `text-embedding-3-small` バージョン `1`という名前の `text-embedding-3-small`
   - `gpt-6-luna` バージョン `2026-09-22`という名前の `gpt-6-luna`。まず [プロバイダーのライフサイクルレビュー](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) とリージョン別の利用可能状況を確認してください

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
    --deployment-name gpt-6-luna \
    --model-name gpt-6-luna \
    --model-version "2026-09-22" \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "GlobalStandard"
```

## 必要なソフトウェア

- [Python 3.12以降](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst)。新しい環境にはPython 3.14.11をおすすめします。

## 環境変数

YouTube文字起こしデータ準備スクリプトを実行するには、次の環境変数が必要です。

### Windowsの場合

次の変数を `user` の環境変数に追加することをおすすめします。
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` 対象ユーザー： [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### LinuxおよびmacOSの場合

次のexport文を `~/.bashrc` または `~/.zshrc` ファイルに追加することをおすすめします。

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## 必要なPythonライブラリをインストールする

データ準備スクリプトはこのリポジトリに含まれているため、別のサンプルリポジトリをクローンする必要はありません。リポジトリのルートからscriptsフォルダーに移動し、仮想環境を作成してください。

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

ご使用のオペレーティングシステムに対応するコマンドを、 `08-building-search-applications/scripts` フォルダーから実行してください。スクリプトはYouTube Data APIとAzure OpenAIを呼び出すため、料金が発生する場合があります。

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