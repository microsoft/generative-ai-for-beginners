[![AIエージェントのレッスン動画 (2026年12月の今回の更新前に収録)](../../../translated_images/ja/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# AIエージェントの構築

## はじめに

AIエージェントは、言語モデルにツールと会話状態を組み合わせたものです。単に
次にすべきことを提案するだけでなく、エージェントは利用可能なツールを選び、その結果を確認して、
次に何をするかを決定できます。開発者であるあなたが、実行可能な操作を決めます。

このレッスンでは、Microsoftのプラットフォームにおける、相互に補完し合う3つの構成要素を取り上げます。

- **Microsoft Agent Framework**: Pythonまたは.NETでエージェントを作成し、オーケストレーションします。
- **Foundry Agent Service**: エージェントの定義、会話、ツールにマネージドサービスを利用します。
- **Microsoft Foundry Models**: エージェントが呼び出すモデルを見つけてデプロイします。

元の動画では以前のフレームワークを紹介しています。現在の実装については、以下の
例を参照してください。製品とパッケージの情報は **2026年12月4日**.

## 学習目標

このレッスンを終えると、次のことができるようになります。

- エージェントの定義である **LLM + 状態 + ツール** を説明する。
- 型指定された関数ツールとMicrosoft Entra ID認証を使って、Agent Frameworkエージェントを構築する。
- 会話状態を保持し、複数のエージェントを連携させる。
- 独自のエージェントアプリケーションを実行するか、Foundry Agent Serviceを利用するかを選択する。
- エージェントの動作を評価し、権限と人間による承認でツールを保護する。

## AIエージェントとは？

**AIエージェントを使うと、大規模言語モデルが (LLM) タスクを実行できるようになります。モデルにアクセス権を与えることで、
状態とツールを使えるようにします.**

![エージェントは、言語モデル、会話状態、ツールを組み合わせて、ユーザーの要求に基づいて動作します。](../../../translated_images/ja/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

<strong>大規模言語モデル</strong> - モデルは要求を解釈し、次のアクションを提案します。
Foundryカタログにある例には、 `gpt-5-mini` (バージョン `2025-08-07`),
`gpt-5.4-mini` (バージョン `2026-03-17`) および `Llama-3.3-70B-Instruct`があります。これらは、確認時点で
一般提供 (GA) されています。詳しくは、確認した
[モデルのライフサイクル表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GAであっても、すべてのリージョンで利用できることや、あらゆるツールと互換性があることを意味しません。このレッスンでは、
コースの既定のモデルを使用します。 `gpt-5-mini`任意の名前でデプロイします。

<strong>状態</strong> - 会話履歴、ツールの結果、アプリケーションデータが、次のターンの
コンテキストになります。状態はモデルのトレーニングとは異なり、
プロセスを再起動しても自動的に保持されるわけではありません。

<strong>ツール</strong> - 関数、検索サービス、API、その他のエージェントが、特定のタスクを実行します。
モデルはツール呼び出しを要求し、アプリケーションまたはサービスがそれを実行します。
モデルにツールを与えても、アプリケーションのアクセス制御を回避する権限を与えることにはなりません。

## エージェントを使う場面

タスクの途中で見つかった情報によって次のステップが変わる場合、エージェントが役立ちます。
教育アシスタントは、コースのガイダンスを取得し、レッスンの前提条件を確認して、
学習者に確認の質問をすることができます。サポートエージェントは、問題を診断し、
担当者の承認を得るためのチケットを作成できます。

固定された計算や予測可能な手順には、通常のコードを使いましょう。ドキュメントに基づく回答だけが必要なら、検索と
単一のモデル呼び出しを使います。複数のエージェントを使うと、遅延、コスト、障害要因が
増えます。まずは1つから始め、明確な理由がある場合にのみ追加しましょう。

| ニーズ | 適切な出発点 | 運用するもの |
| --- | --- | --- |
| カスタムPython/、.NETのロジック、明示的なワークフロー、ローカルツール | Microsoft Agent Framework | アプリケーション、ホスティング、状態ストレージ、テレメトリ |
| マネージドエージェント定義、サービス側のツール、会話 | Foundry Agent Service | エージェント構成、アクセス、評価、接続済みリソース。エージェントサービスはFoundryが運用 |
| 既存のグラフベースアプリケーション、または別のエコシステム | LangGraphなどのその他のフレームワーク | アプリケーションとフレームワークの統合。Foundryからモデルを提供することも可能 |

これらは相互に排他的ではありません。Agent FrameworkからFoundry Agent Serviceを呼び出せます。
また、Agent FrameworkのコードをFoundryのホステッドエージェントとしてパッケージ化できます。

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
では、Microsoft、OpenAIなどのプロバイダーのモデルカタログを利用できます。モデルの
カードで、ライセンス、ライフサイクル、サポートされるAPI、ツール呼び出し、リージョン、料金を確認してください。
モデル名を変更しても、エージェントの動作が変わらないとは限りません。

### モデルをデプロイして認証する

1. 次の手順に従って [コースのプロバイダー設定](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   と [Foundryリソースのクイックスタート](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   を参照し、AzureサブスクリプションにFoundryリソースとプロジェクトを作成します。
2. で [Foundryカタログ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   から `gpt-5-mini` を選択し、利用可能な **Global Standard** デプロイでデプロイします。
   記録するのは <strong>デプロイ名</strong>, であり、カタログのモデルIDだけではありません。
3. コピーするのは <strong>プロジェクトのエンドポイント</strong> です。プロジェクトのウェルカム/概要ページにあります。形式は次のようになります。
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. 管理者に依頼して、適切なFoundryスコープで **Foundry User** ロール (以前の名称は **Azure AI User**) を割り当ててもらいます。これにより、モデルとエージェントを呼び出せます。
   リソースやデプロイの作成には、追加の
   権限が必要です。 [クイックスタートの前提条件](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. を参照してください。 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   をインストールして、 `az login`を実行し、意図したサブスクリプションを選択します。 `az account set --subscription <subscription-id>`.
   例では、 `AzureCliCredential` をローカルで使用します。Azureでは、開発者のCLIセッションではなく、
   意図的に構成したマネージドIDを使用してください。

> [!IMPORTANT]
> Foundryは、手軽にモデルを試すためのものであり、 <strong>推論が無料であることを保証するものではありません</strong>.
> 例を実行する前に、トライアルの利用資格、サブスクリプションの課金、モデルとツールの料金、クォータを確認してください。
> 予算を設定し、不要になったリソースは削除してください。

### デプロイの選択肢を理解する

**サーバーレスAPI** では、Microsoftが推論インフラストラクチャを運用します。この
選択肢では、 **Standard** デプロイはトークン単位で課金され、 **Provisioned** デプロイはスループット容量を予約します。
Global、Data Zone、地理的な選択肢によって、推論の処理場所が変わります。
この演習では通常、Provisioned容量は必要ありません。
マネージドコンピューティングは別の選択肢で、専用コンピューティングが必要なモデル向けです。
詳しくは、 [デプロイの種類の比較](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model routerの**, バージョン `2025-11-18`はGAであり、サポートされる基盤
モデルから選択します。ツールとの互換性の確認や結果の評価に代わるものではありません。
このレッスンでは、比較を解釈しやすくするため、特定のデプロイを使用します。

> [!NOTE]
> **GitHub Modelsを以前使っていた方へ：移行方法.** サービスは
> **2026年7月30日**, に推論APIを含めて廃止されました。Foundryプロジェクトを作成し、
> モデルをデプロイして、エンドポイントを置き換え、古いモデルアクセス用トークンをEntra ID
> 認証に置き換えてください。古いモデルアクセス用シークレットは環境から削除してください。
> 詳しくは、 [公式の移行ガイド](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

以下は移行の比較であり、 <strong>実行可能な旧式の例ではありません</strong>:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

完全な [モデルアクセスの例](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) 読み込み、 `.env`認証し、
デプロイ済みモデルを呼び出して、クライアントを閉じます。プロジェクトのエンドポイントとリソースの
エンドポイントは異なります。推測でプロジェクトパスをリソースエンドポイントに追加しないでください。

**APIキーを使う場合:** リソースの `/openai/v1/`
エンドポイントを使う既存のコースサンプルでは、 `AZURE_INFERENCE_CREDENTIAL` から取得したキーをOpenAIクライアントに渡す場合があります。
ここではこれを既定の方法としていません。キーをEntraの資格情報として渡したり、
リソースキーでプロジェクトのエージェント管理APIにアクセスできると考えたりしないでください。

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
は、Pythonおよび.NETでエージェントやマルチエージェントのワークフローを構築するための、Microsoftのオープンソースフレームワークです。
このレッスンでは、Microsoftが推奨するコードファーストの出発点です。
フレームワークはアプリケーション内で実行されます。これを選んでも、コードが自動的にホストされたり、
状態が永続化されたりするわけではありません。

### このレッスンのセットアップ

新しい環境には **Python 3.14.11** を使用してください。 **Python 3.12** がコースの最低バージョンです。
このレッスンで固定されているAgent Frameworkパッケージは、ルートのコース依存関係に混ぜず、
専用の仮想環境にインストールしてください。

から `17-ai-agents`仮想環境を作成して有効化し、
[ローカルセットアップ手順](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)に従ってから、次を実行します。

```bash
python -m pip install -r python/requirements.txt
```

この内容を [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) にコピーして、 `.env` <strong>このレッスンのディレクトリに</strong>, を設定し、
`FOUNDRY_PROJECT_ENDPOINT` と `FOUNDRY_MODEL` をプロジェクトのエンドポイントとデプロイ名に設定します。
モデルAPIキーは不要です。Pythonスクリプトはこのファイルを読み込み、
既存の環境変数を上書きしません。

例では `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` と
`python-dotenv==1.2.4`を固定しています。アップグレードの前に、
[PyPIパッケージ](https://pypi.org/project/agent-framework-foundry/1.16.2/)
と [上流リポジトリ](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
を確認してください。パッケージのバージョンはすべて同じではありません。

### 型指定された関数ツールを使う単一エージェント

完全な [Pythonの例](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

を実行します。 `get_course_policy(topic: str) -> str` 関数は、明確にラベル付けされた簡単な
架空の教育方針を返します。 `@tool` デコレーター、パラメーターの型注釈、docstringが、
モデルにツールの内容を説明します。 `FoundryChatClient` を使ってプロジェクトに接続し、
`AzureCliCredential`; `Agent` がツール呼び出しのループを処理します。

これは読み取り専用で、内容が固定されたツールであり、実際の学校方針サービスではありません。
実際のアプリケーションでは、ツールの引数を検証し、モデルの指示とは独立して、
サインイン中のユーザーの権限をツール内で適用してください。

.NET版の例を使う場合は、 **.NET 8 SDK以降**, をインストールし、
`17-ai-agents`から次を実行します。

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) は `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` と `DefaultAzureCredential`を使用し、同じレッスンを読み込みます。 `.env`.
は [プロジェクトファイル](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) で `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0と `dotenv.net` 4.2.0.
を固定しています。 [NuGetパッケージ](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
には、Agent Frameworkのコア依存関係が含まれます。

### スレッド、セッション、永続化

以前のチュートリアルでは、会話のコンテナを <em>スレッド</em>. と呼んでいました。現在のAgent
Framework APIでは、 **AgentSession**. を使います。ターンをまたいでセッションを再利用しないと、
後続の会話でコンテキストが失われることがあります。

Pythonの例では、 `agent.create_session()`を使ってセッションを作成し、2回のターンを実行して、
でシリアル化し、 `session.to_dict()` で復元します。 `AgentSession.from_dict()`.
保存したセッションを再開するには、もう一度実行します。.NET版では、
`CreateSessionAsync()`を使ってセッションを作成し、 `SerializeSessionAsync()` でシリアル化して、
`DeserializeSessionAsync()`.

で復元します。例ではレッスンの無視対象 `.state` ディレクトリに状態を保存します。これは
学習上の便宜を図るためのものであり、 <strong>複数ユーザー向けの永続化設計ではありません</strong>. 保護と暗号化を行い、
本番環境のストレージに保持期間を設定し、会話を再開する前にユーザーの/テナントの所有権を確認してください。
ローカルセッションがサーバー側の履歴を参照している場合があります。その参照を保存しても、
サービスのデータを独立してバックアップしたことにはなりません。
詳しくは、 [セッションストレージのガイダンス](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCPとホステッドツール

この [オプションのツール例](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) では、異なる2つの選択肢を紹介します。

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

<strong>コードインタープリター</strong> は、サービスが管理する環境でPythonを実行します。あなたの
ノートPC上ではありません。統計の計算やグラフの作成ができ、ツール料金が別途発生します。
この例では `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (（MCP）)** を使って、標準インターフェース経由でツールを公開します。
`FoundryChatClient.get_mcp_tool()` により、FoundryにリモートMCPサーバーを呼び出すよう指示します。
この例で許可するのは、Microsoft Learnの公開サーバー上の `microsoft_docs_search` のみ
であり、読み取り専用の検索を自動実行することを明示的に許可しています。任意のツールや非公開データへのアクセスを
許可するものではありません。リモートMCPサーバーは、引き続き誰かが運用する必要があります。ホステッド
ツールの *実行は、* Foundryがあらゆる
サードパーティのMCPサーバーをホストすることを意味しません。

副作用のあるツールでは、実行前に承認を必須とし、承認の往復処理を実装してください。
信頼できないMCPサーバーに対して、無条件の自動承認を決して使用しないでください。
詳しくは、 [ホステッドMCPツール](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### マルチエージェントのワークフロー

現在のPythonオーケストレーションビルダーは `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` と `GroupChatBuilder` です。 `agent_framework.orchestrations`.
順次処理はパイプラインに沿ってコンテキストを渡し、並行処理は作業を分散し、
ハンドオフは制御を移し、グループチャットは共有の議論を調整します。
より複雑なパターンを追加する前に、 [順次ワークフローのチュートリアル](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
を参照してください。

完全な [ビジネス会議の例](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) では、次の順序で進む
ワークフローを使用します。教育担当リード、エンジニアリング担当リード、議長の順です。各参加者は
それまでの議論を確認でき、議長はビジネス上の決定が承認されたかのように装うのではなく、未解決の質問を要約します。
未解決の質問を要約します。

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry による可観測性

Python エージェントとワークフローでは `configure_otel_providers()`を呼び出します。トレースを
ローカルで調べるには、レッスンで `ENABLE_CONSOLE_EXPORTERS=true` を設定します `.env`。コレクターを使用する場合は、
を構成し、 `OTEL_EXPORTER_OTLP_ENDPOINT` 適切なエクスポーター認証を設定してください。
機密コンテンツのキャプチャは無効のままにしてください。プロンプト、学習者データ、ツールの結果には
個人情報が含まれることがあります。

Application Insights を Foundry プロジェクトに接続しても、 <strong>自動的に</strong> ローカル アプリケーションが計測されるわけではありません。アプリケーションのエクスポーターを構成して
トレースを送信し、Foundry のトレース
評価を使って、ツールの選択、失敗、レイテンシ、/コスト、回答の品質を調べます。
Python および .NET の可観測性ガイド [に従ってください](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
は、エージェントの構築、デプロイ、運用のためのマネージド プラットフォームです。 **プロンプト
エージェント** は、バージョン管理された定義（ (モデル、指示、ツール) ）を Foundry に保存します。
一方、 **ホステッド エージェント** は、独自のコードをパッケージ化し、Foundry が管理するインフラストラクチャ上で実行します。
また、 **エフェメラル エージェント**, は、Agent Framework の例のように、定義をアプリケーション内に保持し、
Foundry プロジェクトの Responses API を呼び出します。

モデル、指示、マネージド ツールで十分な場合は、マネージド プロンプト エージェントを選びます。
カスタムのアプリケーション ロジック、ローカル ツール、またはホスティングの制御が必要な場合は、独自の Agent Framework プロセスを選びます。
これらの方法では、モデルとサービス側のツールを共有できます。
異なる SDK を競合させるものではありません。

### プロジェクトでエージェントを作成する

Foundry ポータルでプロジェクトを開き、 <strong>エージェント</strong> ページでプロンプト
エージェントを作成し、デプロイを選択して指示を追加し、プレイグラウンドで試します。
必要なツールと接続だけを追加してください。ポータルのラベルは変更されることがあります。最新の手順は
[プロンプト エージェントのクイックスタート](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
を参照してください。

SDK を使う場合の同等の手順は次のとおりです。

```bash
python python/managed_agent.py
```

この [完全な例](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) では `AIProjectClient`,
`PromptAgentDefinition` と `project.agents.create_version()`を使用します。例では、
一意の名前を持つ教育用エージェントを作成し、その Responses エンドポイントを新しいバージョンに明示的にルーティングして、2 ターン実行した後、会話、応答、一時エージェントを削除します。
その後、会話、応答、一時エージェントを削除します。
ローカルの関数ツールをデプロイするものではありません。
ローカル コードは呼び出し元に残すか、別途ホストする必要があります。

### メッセージと実行のライフサイクル

新しい **エージェントでは、**, エージェントのバージョンを作成し、 <strong>会話</strong>, を作成して、
入力を **Responses に送信します。**. 会話には、
ツール呼び出し/や結果などのメッセージとその他の項目が保存されます。応答は実行とその出力を表します。後続の処理には同じ
会話 ID を再利用します。ローカル ツールまたは承認を必要とする応答は、呼び出し元が要求された結果または承認を提供するまで
完了しません。

Foundry <strong>クラシック</strong> では引き続き *スレッド、メッセージ、実行 (という用語を見かけることがあります。)*:
スレッドを作成し、ユーザー メッセージを追加して実行を作成し、必要なアクションを処理して、
完了または失敗を確認/してからアシスタントのメッセージを読み取ります。これらの
SDK オブジェクトやライフサイクル呼び出しを、現在の会話と/Responses の例と混在させないでください。
ここでの新規開発では、
[プロジェクト Responses API のクイックスタート](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### 組み込みツールと接続

以下は、明示的にプレビューと記載されているものを除き、現行ドキュメントに記載された一般提供（GA）のツール利用方法です。
各ツールの
モデル要件、/リージョン要件、接続のアクセス許可を確認してください。サービスが GA であっても、関連するすべての機能が GA とは限りません。
関連するすべての機能が GA とは限りません。

| ツール | 目的と提供状況の境界 |
| --- | --- |
| [ファイル検索](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | アップロードしたファイルから情報を取得/ベクター ストア。アップロードのアクセス許可とストレージ コストを管理します。 |
| [コード インタープリター](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | マネージド環境で Python を実行します。追加料金が適用されます。 |
| [Bing Search によるグラウンディング](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | 公開 Web 情報に基づいて回答を作成し、引用を保持します。Bing Custom Search は **(プレビュー)** であり、ここでは使用しません。 |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | 接続された検索インデックスから情報を取得します。検索リソースとそのデータへのアクセス許可は、引き続きユーザーの責任です。 |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | サポートされている OpenAPI 仕様から操作を公開します。認証を構成し、操作を制限してください。 |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | 明示的な許可リストと承認ポリシーを設定して、リモート ツール サーバーに接続します。 |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | ドキュメントに記載されたキュー ベースのツールまたは MCP サーバーを介して、ホストされたビジネス ロジックに接続します。関数は別途デプロイしてセキュリティを確保してください。 |

[A2A ツールの種類 `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
はプロトコル 1.0 をサポートしており、GA です。以前の `a2a_preview` 統合は引き続き
**(プレビュー)**. 別のエージェントに接続すると、エンドポイントを介して作業を委任しますが、
プロセス内の順次ワークフローと同じ実行セマンティクスが提供されるわけではありません。
このレッスンのマルチエージェント演習は Agent Framework で行い、
新しい SDK でクラシックな接続エージェントの例をそのまま使用しないでください。

### ID、安全性、評価

ワークロードには Entra ID、スコープを限定したロール、マネージド ID を使用してください。呼び出し元にエージェントの
呼び出し権限があっても、下流のデータへのアクセスが自動的に許可されるわけではありません。
ツール接続の ID とデータ アクセスを適切に構成してください。

Foundry にはコンテンツ安全性の制御とトレース/評価機能が用意されています。
流暢な応答だけでなく、タスクの成功、根拠の確かさ、不適切な情報開示、ツールの選択、
失敗からの回復を評価してください。コンテンツ フィルターはツールの認可や人によるレビューの代わりにはなりません。
人によるレビューの代わりにはなりません。

Agent Framework は、このサービスと `FoundryChatClient` およびその
マネージド エージェント統合を通じて連携します。独自のワークフローにマネージド エンドポイントが必要な場合は、
次の [Foundry ホステッド エージェント ガイド](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
に従ってください。プロンプト エージェントの定義を作成しても、Python または .NET のコードがアップロードされるわけではありません。

## 知っておくとよいその他のフレームワーク

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** は、
ステートフルなグラフ、永続的な実行、人間参加型の制御を提供します。このレッスンで以前扱っていた旧式の LangChain Executor チュートリアルに代わる、グラフベースの選択肢です。
グラフベースの選択肢です。
適切なモデル統合を使用して Foundry Models を呼び出すことができます。

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** はエージェント、
ツール、ハンドオフを提供します。互換性のある Foundry Models エンドポイントを使用できますが、
選択したモデルの API サポートを確認し、トレースを別途構成する必要があります。すべての OpenAI ホスト機能が別のエンドポイントにも存在すると
想定しないでください。

## 責任ある AI：人間が制御を維持する

- <strong>人間参加型の承認</strong>: では、メッセージの送信、レコードの変更、金銭の使用、助言の公開の前に明示的な承認が必要です。
  承認はシステム プロンプトだけでなく、コードで実施してください。
  コードで実施してください。
- <strong>ツールのアクセス許可</strong>: は読み取り専用から始め、ツールと操作を許可リストに登録し、
  引数を検証して最小権限を適用してください。プロンプトやツール出力にシークレットを含めないでください。
- **プロンプト インジェクション**: によって持ち込まれるドキュメント、Web ページ、MCP の結果は信頼できないデータです。
  シークレットの開示、ポリシーの変更、無関係な
  ツールの呼び出しを指示する埋め込み命令は無視してください。こうした攻撃をテストし、モデルがだまされた場合でも影響を制限してください。
- <strong>評価</strong>: では、現実的で敵対的なタスクを少数用意し、トレースを調べ、
  成功した結果を測定して、時間、/ツール呼び出し、/コストの上限を設定します。
  モデル、プロンプト、ツール、フレームワークのバージョンを変更した後は再評価してください。

## 課題

教育系スタートアップの各部門によるビジネス会議をシミュレートするアプリケーションを作成します。
まず [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) と Foundry モデルのデプロイを使用してください。

1. 製品のアイデアを提案します。教育、エンジニアリング、財務の担当者にそれぞれ異なる優先事項を設定してください。
2. Agent Framework の順次オーケストレーションを使い、各部門が有益な
   追加質問をするようにします。議長には意見の相違を保ち、未回答の質問を列挙させます。
3. 架空のコース ポリシー検索など、読み取り専用の型付き関数ツールを追加します。
   会話を保存して再開し、そのトレースを調べます。
4. 非現実的な予算や、機密性の高い学習者データを含む依頼を含めて、少なくとも 3 つの提案を評価します。
   意思決定は助言にとどめます。エージェントが支出を承認したり、学習者に連絡したりできないようにしてください。
   学習者に連絡したりできないようにしてください。

**発展課題:** 上記のホスティング ガイドを使って会議ワークフローを Foundry ホステッド エージェントとしてデプロイするか、
会議を要約するマネージド プロンプト エージェントを作成します。
どのコードがアプリケーションで実行され、どのコードが Foundry で実行されるかを記録してください。
完了後は、テスト エージェント、保存された会話、使用していない課金対象リソースを削除してください。

## 主なポイント

- エージェントとは、アプリケーションのアクセス許可によって制限された、状態とツールを備えたモデルです。
- まずは Agent Framework のエージェントを 1 つと Entra ID から始め、必要になったときにのみワークフローを導入します。
- Foundry Models はデプロイを提供し、Foundry Agent Service はマネージド エージェント機能を追加します。
- 状態を意図的に永続化し、ツール呼び出しを監視して、品質と安全性の両方を評価してください。
- 新しい Foundry エージェントには、現在の Conversations API と/Responses API を優先してください。

## 学習を続ける

- [初心者向け AI エージェント](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Microsoft Agent Framework のドキュメント](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Foundry Agent Service のドキュメント](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Microsoft Foundry Models のドキュメント](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->