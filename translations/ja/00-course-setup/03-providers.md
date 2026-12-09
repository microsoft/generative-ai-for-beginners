# LLMプロバイダーの選択と設定 🔑

課題は <strong>必要に応じて</strong> 1つ以上の大規模言語モデル (LLM) のデプロイを、OpenAI、Azure、Hugging Faceなどの対応するサービスプロバイダー経由で利用するように設定できます。これらのプロバイダーは _ホスト型エンドポイント_ (API) を提供しており、適切な認証情報 (APIキーまたはトークン)があればプログラムからアクセスできます。このコースでは次のプロバイダーを扱います。

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) 主要なGPTシリーズを含む多様なモデルを提供します。
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) エンタープライズ対応を重視したOpenAIモデルを提供します。
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI、Meta、Mistral、Cohere、Microsoftなどのモデルを提供し、エンドポイントの対応状況に応じてMicrosoft Entra IDまたはリソースAPIキーによる認証を使用します。
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) オープンソースモデルと推論サーバーを提供します。
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) または [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) クラウドのサブスクリプションを使わず、自分のデバイス上でモデルを完全にオフラインで実行したい場合に利用できます。

<strong>これらの演習には自分のアカウントを使用する必要があります</strong>. 課題は任意なので、関心に応じてプロバイダーを1つ、すべて、またはまったく設定しないことも選べます。登録に関するガイドは次のとおりです。

| 登録 | 料金 | APIキー | プレイグラウンド | 備考 |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [料金](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [プロジェクト単位](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [ノーコード、Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | 複数のモデルを利用可能 |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [料金](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDKクイックスタート](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studioクイックスタート](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [アクセスには事前申請が必要](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [料金](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [プロジェクトの設定](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundryプレイグラウンド](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azureサブスクリプションが必要。モデルの/ツール料金、試用資格、クォータを確認 |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [料金](https://huggingface.co/pricing) | [アクセストークン](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chatのモデルは限定的](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | 無料 (自分のデバイスで実行) | 不要 | [ローカルCLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | 完全オフライン、OpenAI互換エンドポイント |
| | | | | |

以下の手順に従って、このリポジトリをさまざまなプロバイダーで使用できるように _設定_ してください。特定のプロバイダーを必要とする課題のファイル名には、次のいずれかのタグが含まれます。

- `aoai` - Azure OpenAIのエンドポイントとキーが必要
- `oai` - OpenAIのエンドポイントとキーが必要
- `hf` - Hugging Faceトークンが必要
- `githubmodels` - 従来のファイル名プレフィックス。移行済みのこれらのサンプルにはMicrosoft Foundry Modelsのエンドポイントとキーが必要

プロバイダーは1つ、すべて、またはまったく設定しなくてもかまいません。認証情報がない場合、関連する課題はエラーになります。

## 次のファイルを作成： `.env` ファイル

上記のガイドをすでに読み、該当するプロバイダーに登録して、必要な認証情報 (API_KEY またはトークン)を取得済みであることを前提とします。Azure OpenAIの場合は、有効なAzure OpenAI Serviceのデプロイ (エンドポイント) があり、チャット補完用に少なくとも1つのGPTモデルがデプロイされていることも前提とします。

次に、 <strong>ローカル環境変数</strong> を以下のように設定します。

1. ルートフォルダーで次のファイルを探します： `.env.copy` このファイルの内容は次のようになっているはずです。

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. 以下のコマンドでファイルを次の場所にコピーします： `.env` このファイルは _gitignoreの対象_, となるため、秘密情報を安全に保てます。

   ```bash
   cp .env.copy .env
   ```

3. 値を入力します (次の記号の右側にあるプレースホルダーを置き換えます： `=`) 詳細は次のセクションを参照してください。

4. (オプション) GitHub Codespacesを使用する場合、環境変数をこのリポジトリに関連付けられた _Codespacesシークレット_ として保存することもできます。その場合、ローカルの.envファイルを設定する必要はありません。 **ただし、この方法はGitHub Codespacesを使用する場合にのみ機能します.** 代わりにDocker Desktopを使用する場合は、.envファイルを設定する必要があります。

## 次のファイルに値を入力： `.env` ファイル

変数名が何を表すか、簡単に確認しましょう。

| 変数  | 説明  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | プロフィールで設定したユーザーアクセストークン |
| OPENAI_API_KEY | Azure以外のOpenAIエンドポイントでサービスを使用するための認証キー |
| AZURE_OPENAI_API_KEY | このサービスを使用するための認証キー |
| AZURE_OPENAI_ENDPOINT | Azure OpenAIリソースにデプロイされたエンドポイント |
| AZURE_OPENAI_DEPLOYMENT | これは _テキスト生成_ モデルのデプロイエンドポイントです。 |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | これは _テキスト埋め込み_ モデルのデプロイエンドポイントです。 |
| AZURE_INFERENCE_ENDPOINT | Microsoft Foundryリソースのベースエンドポイント (例： `https://<resource-name>.services.ai.azure.com`)。Microsoft Foundry Modelsで使用します。サンプルでは末尾に `/openai/v1/` を追加します。 |
| AZURE_INFERENCE_CREDENTIAL | Microsoft FoundryプロジェクトのAPIキー |
| | |

注：最後の2つのAzure OpenAI変数は、それぞれチャット補完 (テキスト生成) とベクトル検索 (埋め込み) のデフォルトモデルを表します。設定手順は関連する課題で説明します。

## Azure OpenAIの設定：ポータルから

> **注:** Azure OpenAI Serviceは現在、 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)の一部です。リソースとデプロイは引き続きAzure Portalに表示されますが、日常的なモデル管理 (デプロイ、プレイグラウンド、監視) は、従来の独立した「Azure OpenAI Studio」ではなくFoundryポータルで行います。

Azure OpenAIのエンドポイントとキーの値は [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) にあるので、そこから始めましょう。

1. 次のポータルにアクセスします： [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. サイドバーの **Keys and Endpoint** をクリックします (左側のメニュー).
1. 次をクリックします： **Show Keys** すると、KEY 1、KEY 2、Endpointが表示されます。
1. KEY 1の値を次に使用します： AZURE_OPENAI_API_KEY
1. Endpointの値を次に使用します： AZURE_OPENAI_ENDPOINT

次に、デプロイした各モデルのエンドポイントが必要です。

1. Azure OpenAIリソースのサイドバーにある **Model deployments** をクリックします (左側のメニュー) 。
1. 移動先のページで次をクリックします： **Go to Microsoft Foundry portal** (または **Manage Deployments**, リソースの種類によって異なります)

Microsoft Foundryポータルに移動し、以下の手順で残りの値を確認します。

## Azure OpenAIの設定：Microsoft Foundryポータルから

1. 上記の手順に従って、 [Microsoft Foundryポータル](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) <strong>にリソースから</strong> 移動します。
1. 現在デプロイされているモデルを確認するには、 **Deployments** タブ (左側のサイドバー) をクリックします。
1. 目的のモデルがデプロイされていない場合は、 **Deploy model** を使って次の場所からデプロイします： [モデルカタログ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. 次の種類のモデルが必要です： _テキスト生成_ 推奨モデル： **gpt-5-mini**
1. 次の種類のモデルが必要です： _テキスト埋め込み_ 推奨モデル： **text-embedding-3-small**

次に、使用する _デプロイ名_ を環境変数に設定します。明示的に変更していなければ、通常はモデル名と同じです。たとえば、次のようになります。

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**完了したら.envファイルを忘れずに保存してください**. これでファイルを閉じ、ノートブックの実行手順に戻ることができます。

## OpenAIの設定：プロフィールから

OpenAI APIキーは、 [OpenAIアカウント](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)で確認できます。アカウントがない場合は、登録してAPIキーを作成できます。キーを取得したら、次の変数に設定します： `OPENAI_API_KEY` 変数。対象ファイル： `.env` ファイル。

## Hugging Faceの設定：プロフィールから

Hugging Faceトークンはプロフィールの次の場所で確認できます： [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)。トークンを公開したり共有したりしないでください。代わりに、このプロジェクト用に新しいトークンを作成し、次のファイルにコピーします： `.env` ファイル。設定する変数： `HUGGING_FACE_API_KEY` 変数。 _注：:_ これは厳密にはAPIキーではありませんが、認証に使用するため、一貫性を保つ目的で同じ命名規則を使用しています。

## Microsoft Foundry Modelsの設定：ポータルから

> **注:** Microsoft Foundry Modelsは、複数のプロバイダーのモデルカタログを提供します。利用は必ずしも無料ではありません。サブスクリプションの課金、モデルの料金、クォータを確認してください。既存のコースサンプルは、リソースの次のエンドポイントを通じて標準のOpenAI SDKを使用します： `/openai/v1/` エンドポイント。

1. 次にアクセスします： [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) Foundryプロジェクトを作成 (または開く) します。
1. 次を参照し、 [モデルカタログ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) モデルをデプロイします。例： `gpt-5-mini`.
1. プロジェクトの **Overview** ページで、 <strong>エンドポイント</strong> と **APIキーをコピーします**.
1. キーの値を次に使用します： `AZURE_INFERENCE_CREDENTIAL` リソースのベースURLを次に使用します： `AZURE_INFERENCE_ENDPOINT` 設定先ファイル： `.env` ファイル。値は次の形式のみとし、 `https://<resource-name>.services.ai.azure.com`、末尾に `/models` や `/api/projects/...` を付けないでください。サンプルは末尾に `/openai/v1/` を追加し、次のSDKを使用します： `openai` SDK。そのため、同じエンドポイントをOpenAIモデル (例： `gpt-5-mini`) と、その他のカタログモデル (例： `Llama-3.3-70B-Instruct`).

### レッスン17：キーレスエージェントの設定

[レッスン17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) では、上記のリソースのベースURLではなく、 **プロジェクトの
エンドポイント**, を使用します。Python 3.11以降 (または.NET 8の
SDK)、モデルのデプロイ、および **Foundry User** ロール
(旧称： **Azure AI User**) が
適切なスコープで付与されたEntra IDが必要です。リソース/デプロイの作成には追加の権限が必要です。
次の手順に従ってください： [Foundryリソースのクイックスタート](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

次を実行し、 `az login`サブスクリプションを選択してから、レッスン17の次のファイルを
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 次の場所にコピーします： `.env` レッスンのディレクトリ内：

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

コース全体の環境にAgent Frameworkを追加するのではなく、レッスンでバージョンが固定された依存パッケージをインストールしてください。
サンプルではPythonで `AzureCliCredential` を使用し、
`DefaultAzureCredential` .NETで使用します。デプロイ済みのアプリケーションでは、マネージド
IDを明示的に設定してください。モデルのAPIキーやGitHubの認証情報は不要です。

## オフライン / ローカルプロバイダー

クラウドのサブスクリプションをまったく使用したくない場合は、互換性のあるオープンモデルを自分のデバイス上で直接実行できます。

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoftのオンデバイスランタイムです。最適な実行プロバイダー (NPU、GPU、CPU) を自動的に選択し、OpenAI互換エンドポイントを公開するため、このコースのサンプルコードの大部分を最小限の変更で再利用できます。使用を開始するには、次を参照してください： [Foundry Localのドキュメント](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) または次のコマンドでインストールします： `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama、Phi、Mistral、Gemmaなどのオープンモデルをローカルで実行するための人気のある代替手段です。

両方の方法を使った実践的な例については、 [レッスン19：SLMを使った構築](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) を参照してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->