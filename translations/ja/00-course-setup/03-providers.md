# LLMプロバイダーの選択と設定 🔑

課題 <strong>は</strong> 1つ以上の大規模言語モデルに接続して動作するよう設定することも (LLM) デプロイメントを、OpenAI、Azure、Hugging Faceなどの対応サービスプロバイダー経由で利用できます。これらは _ホスト型エンドポイント_ (API) 適切な認証情報を使ってプログラムからアクセスできる (APIキーまたはトークン)です。このコースでは、以下のプロバイダーを扱います。

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) 中核となるGPTシリーズを含む多様なモデルを提供
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) エンタープライズ向けの対応に重点を置いたOpenAIモデル
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI、Meta、Mistral、Cohere、Microsoftなどのモデルに対応。エンドポイントがサポートする場合は、Microsoft Entra IDまたはリソースAPIキーで認証
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) オープンソースモデルと推論サーバー向け
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) または [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) クラウドサブスクリプションなしで、自分のデバイス上で完全にオフラインでモデルを実行したい場合

**これらの演習では、ご自身のアカウントを使用する必要があります**. 課題は任意です。興味に応じて、プロバイダーを1つ、すべて、またはどれも設定しないことを選べます。登録に関する参考情報：

| 登録 | 料金 | APIキー | プレイグラウンド | コメント |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [料金](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [プロジェクトベース](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [ノーコード、Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | 複数のモデルを利用可能 |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [料金](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDKクイックスタート](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studioクイックスタート](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [事前にアクセスを申請する必要があります](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [料金](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [プロジェクトのセットアップ](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundryプレイグラウンド](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azureサブスクリプションが必要です。モデル/ツールの料金、トライアルの適用条件、クォータを確認してください |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [料金](https://huggingface.co/pricing) | [アクセストークン](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chatで利用できるモデルは限られています](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | 無料 (デバイス上で実行) | 不要 | [ローカルCLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | 完全オフライン、OpenAI互換エンドポイント |
| | | | | |

以下の手順に従って、この _リポジトリを_ さまざまなプロバイダーで使えるように設定してください。特定のプロバイダーが必要な課題には、ファイル名に次のタグのいずれかが含まれます。

- `aoai` - Azure OpenAIのエンドポイントとキーが必要
- `oai` - OpenAIのエンドポイントとキーが必要
- `hf` - Hugging Faceのトークンが必要
- `githubmodels` - 以前のファイル名プレフィックス。この移行済みサンプルにはMicrosoft Foundry Modelsのエンドポイントとキーが必要

プロバイダーは1つ、なし、またはすべて設定できます。認証情報がない場合、関連する課題を実行するとエラーになります。

## 作成する `.env` ファイル

上記の案内をすでに読み、該当するプロバイダーに登録して必要な認証情報を取得済みであることを前提とします (API_KEY またはトークン)。Azure OpenAIの場合は、有効なAzure OpenAI Serviceのデプロイメントもあるものとします (エンドポイント) 少なくとも1つのGPTモデルがチャット補完用にデプロイされていることが条件です。

次に、以下のように <strong>ローカル環境変数</strong> を設定します。

1. ルートフォルダーにある `.env.copy` ファイルを探してください。内容は次のようになります。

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

2. そのファイルを次の場所にコピーします `.env` 以下のコマンドを使用してください。このファイルは _gitignoreの対象になっているため_, シークレットを安全に保てます。

   ```bash
   cp .env.copy .env
   ```

3. 値を入力します (右側のプレースホルダーを置き換えて `=`) 次のセクションの説明に従ってください。

4. (選択肢) GitHub Codespacesを使う場合、環境変数を _Codespacesシークレットとして_ このリポジトリに関連付けて保存できます。その場合、ローカルの.envファイルを設定する必要はありません。 **ただし、この方法が使えるのはGitHub Codespacesを使用する場合のみです.** 代わりにDocker Desktopを使用する場合は、引き続き.envファイルを設定する必要があります。

## 入力する `.env` ファイル

変数名が何を表すのか、簡単に確認しましょう。

| 変数  | 説明  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | プロフィールで設定したユーザーアクセストークンです |
| OPENAI_API_KEY | Azure以外のOpenAIエンドポイントでサービスを利用するための認証キーです |
| AZURE_OPENAI_API_KEY | そのサービスを利用するための認証キーです |
| AZURE_OPENAI_ENDPOINT | Azure OpenAIリソースにデプロイされたエンドポイントです |
| AZURE_OPENAI_DEPLOYMENT | これは _テキスト生成_ モデルのデプロイメントエンドポイントです |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | これは _テキスト埋め込み_ モデルのデプロイメントエンドポイントです |
| AZURE_INFERENCE_ENDPOINT | Microsoft Foundryリソースのベースエンドポイントです (例： `https://<resource-name>.services.ai.azure.com`)Microsoft Foundry Modelsで使用します。サンプルではこれに `/openai/v1/` を追加します |
| AZURE_INFERENCE_CREDENTIAL | Microsoft FoundryプロジェクトのAPIキーです |
| | |

注：Azure OpenAIの最後の2つの変数は、チャット補完用の既定モデルを示します (テキスト生成) およびベクトル検索用の (埋め込み) です。それぞれの設定方法は、該当する課題で説明します。

## Azure OpenAIの設定：ポータルから

> **注:** Azure OpenAI Serviceは現在、 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)の一部です。リソースとデプロイメントは引き続きAzure Portalに表示されますが、日常的なモデル管理、 (デプロイメント、プレイグラウンド、監視は) 以前の単独の「Azure OpenAI Studio」ではなく、Foundryポータルで行います。

Azure OpenAIのエンドポイントとキーの値は [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) で確認できます。まずはそこから始めましょう。

1. 移動先： [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. 左側のサイドバーにある **「キーとエンドポイント」** オプションをクリックします (左側のメニュー).
1. 「キーの表示」を <strong>クリックします</strong> - 次の値が表示されます：KEY 1、KEY 2、Endpoint。
1. KEY 1の値を次に使用します AZURE_OPENAI_API_KEY
1. Endpointの値を次に使用します AZURE_OPENAI_ENDPOINT

次に、デプロイした個々のモデルのエンドポイントが必要です。

1. 左側のサイドバーにある **「モデルのデプロイメント」** オプションをクリックします (左側のメニューから) Azure OpenAIリソースを開きます。
1. 移動先のページで、 **「Microsoft Foundryポータルに移動」** (または **「デプロイメントの管理」**, をクリックします。リソースの種類によって異なります。)

Microsoft Foundryポータルに移動します。そこで、以下の説明に従って他の値を確認します。

## Azure OpenAIの設定：Microsoft Foundryポータルから

1. 次の場所に移動します： [Microsoft Foundryポータル](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) <strong>ご自身のリソースから</strong> 上記の説明に従ってください。
1. 「デプロイメント」 <strong>をクリックします</strong> タブ (左側のサイドバーにある) 現在デプロイされているモデルを表示します。
1. 使用したいモデルがデプロイされていない場合は、 **「モデルのデプロイ」** を使って [モデルカタログ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. からデプロイしてください。 _テキスト生成_ モデルが必要です。次をおすすめします： **gpt-5-mini**
1. テキスト埋め込み _モデルが必要です。おすすめは_ です： **text-embedding-3-small**

次に環境変数を更新し、使用する _デプロイ名_ を反映します。通常、明示的に変更していなければモデル名と同じです。たとえば、次のようになります。

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**.envファイルを編集したら、忘れずに保存してください**. これでファイルを閉じ、ノートブックの実行手順に戻れます。

## OpenAIの設定：プロフィールから

OpenAIのAPIキーは、 [OpenAIアカウント](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)で確認できます。アカウントをお持ちでない場合は、登録してAPIキーを作成してください。キーを取得したら、それを使って `OPENAI_API_KEY` 変数に値を設定し、 `.env` ファイルに記入します。

## Hugging Faceの設定：プロフィールから

Hugging Faceのトークンは、プロフィールの [アクセストークン](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)にあります。公開したり共有したりしないでください。このプロジェクト用に新しいトークンを作成し、それをコピーして `.env` ファイルの `HUGGING_FACE_API_KEY` 変数に設定してください。 _注:_ 厳密にはAPIキーではありませんが、認証に使用するため、一貫性を保つ目的でこの命名規則を使用しています。

## Microsoft Foundry Modelsの設定：ポータルから

> **注:** Microsoft Foundry Modelsは、複数のプロバイダーのモデルカタログを提供します。必ずしも無料ではありません。サブスクリプションの請求、モデル料金、クォータを確認してください。既存のコースサンプルでは、リソースの `/openai/v1/` エンドポイントを通じて標準のOpenAI SDKを使用します。

1. 次の場所に移動します： [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) プロジェクトを作成する (または開く) Foundryプロジェクト。
1. 「モデルカタログ」を [参照し](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) モデルをデプロイします。例： `gpt-5-mini`.
1. プロジェクトの **「概要」** ページで、 <strong>エンドポイント</strong> と **APIキー**.
1. の値を次に使用し `AZURE_INFERENCE_CREDENTIAL` リソースのベースURLを次に使用します `AZURE_INFERENCE_ENDPOINT` を `.env` ファイルに設定します。ただし、 `https://<resource-name>.services.ai.azure.com`を含めず、 `/models` も付けないでください。サンプルでは `/api/projects/...` を追加し、 `/openai/v1/` を使用するため、OpenAIモデルでも同じエンドポイントが使えます `openai` SDK (など `gpt-5-mini`) 他のカタログモデルでも同様です (例： `Llama-3.3-70B-Instruct`).

### レッスン17：キー不要のエージェント設定

[レッスン17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) では、 **プロジェクトの
エンドポイントを使用します**, 上記のリソースベースURLではありません。Python 3.12以降、 (または.NET 8の
SDK)と、モデルのデプロイメント、および **Foundryユーザー** ロールが割り当てられたEntra IDのIDが必要です
(以前の名称は **Azure AIユーザー**) で、適切なスコープの
リソースまたは/デプロイメントの作成には追加のアクセス許可が必要です。
次の手順に従ってください： [Foundryリソースのクイックスタート](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

を実行し `az login`サブスクリプションを選択してから、レッスン17の
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) を `.env` そのレッスンのディレクトリに設定します。

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

コース全体の環境にAgent Frameworkを追加するのではなく、レッスンで指定されたバージョンの要件をインストールしてください。サンプルでは
Pythonで `AzureCliCredential` を、.NETで
`DefaultAzureCredential` を使用します。デプロイ済みアプリケーションでは、マネージド
IDを明示的に設定してください。モデルAPIキーもGitHub認証情報も必要ありません。

## オフライン / ローカルプロバイダー

クラウドサブスクリプションをまったく使わずに、互換性のあるオープンモデルを自分のデバイス上で直接実行することもできます。

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoftのオンデバイスランタイムです。最適な実行プロバイダーを自動的に選択します (NPU、GPU、またはCPU) さらにOpenAI互換エンドポイントを公開するため、変更を最小限に抑えて、このコースのサンプルコードの大部分を再利用できます。使い始めるには、 [Foundry Localのドキュメント](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) を参照するか、次の方法でインストールしてください： `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama、Phi、Mistral、Gemmaなどのオープンモデルをローカルで実行するための、広く使われている代替手段です。

詳細は [レッスン19：SLMを使った構築](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) をご覧ください。両方のオプションを使った実践例を紹介しています。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->