# 文字起こしデータの準備

文字起こしデータの準備スクリプトは、YouTube動画の文字起こしをダウンロードし、OpenAI EmbeddingsとFunctionsを使用したセマンティック検索のサンプルで利用できるように準備します。

文字起こしデータの準備スクリプトは、Windows 11、macOS Ventura、Ubuntu 22.04の最新リリースでテスト済みです (以降).

## 必要なAzure OpenAI Serviceリソースを作成する

> [!IMPORTANT]
> OpenAIとの互換性を確保するため、Azure CLIを最新バージョンに更新することをお勧めします。
> 詳細は [ドキュメント](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. リソースグループを作成する

> [!NOTE]
> この手順では、米国東部にある「semantic-video-search」という名前のリソースグループを使用します。
> リソースグループの名前は変更できますが、リソースの場所を変更する場合は、 
> 次の [モデルの利用可能状況一覧を](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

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
   - `gpt-5-mini` という名前の `gpt-5-mini`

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

YouTube文字起こしデータの準備スクリプトを実行するには、次の環境変数が必要です。

### Windowsの場合

変数をお使いの `user` 環境変数に追加することをお勧めします。
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` 用 [USER] > `New`.

```text
AZURE_OPENAI_API_KEY  \<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT \<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME \<your Azure OpenAI Service model deployment name>
GOOGLE_DEVELOPER_API_KEY = \<your Google developer API key>
```

<!-- You can add the environment variables to your PowerShell profile.

```powershell
$env:AZURE_OPENAI_API_KEY = "<your Azure OpenAI Service API key>"
$env:AZURE_OPENAI_ENDPOINT = "<your Azure OpenAI Service endpoint>"
$env:AZURE_OPENAI_MODEL_DEPLOYMENT_NAME = "<your Azure OpenAI Service model deployment name>"
$env:GOOGLE_DEVELOPER_API_KEY = "<your Google developer API key>"
``` -->

### LinuxおよびmacOSの場合

次のexportコマンドをお使いの `~/.bashrc` または `~/.zshrc` ファイルに追加することをお勧めします。

```bash
export AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
export AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your Azure OpenAI Service model deployment name>
export GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

## 必要なPythonライブラリをインストールする

1. 次の [gitクライアントをインストールします](https://git-scm.com/downloads?WT.mc_id=academic-105485-koreyst) まだインストールされていない場合。
1. ウィンドウから `Terminal` サンプルをお好みのリポジトリフォルダーにクローンします。

    ```bash
    git clone https://github.com/gloveboxes/semanic-search-openai-embeddings-functions.git
    ```

1. 次のフォルダーに移動します `data_prep` フォルダー。

   ```bash
   cd semanic-search-openai-embeddings-functions/src/data_prep
   ```

1. Python仮想環境を作成します。

    Windowsの場合：

    ```powershell
    python -m venv .venv
    ```

    macOSおよびLinuxの場合：

    ```bash
    python3 -m venv .venv
    ```

1. Python仮想環境を有効にします。

   Windowsの場合：

   ```powershell
   .venv\Scripts\activate
   ```

   macOSおよびLinuxの場合：

   ```bash
   source .venv/bin/activate
   ```

1. 必要なライブラリをインストールします。

   Windowsの場合：

   ```powershell
   pip install -r requirements.txt
   ```

   macOSおよびLinuxの場合：

   ```bash
   pip3 install -r requirements.txt
   ```

## YouTube文字起こしデータの準備スクリプトを実行する

### Windowsの場合

```powershell
.\transcripts_prepare.ps1
```

### macOSおよびLinuxの場合

```bash
./transcripts_prepare.sh
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->