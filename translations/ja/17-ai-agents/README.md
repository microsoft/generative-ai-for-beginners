[![AIエージェントのレッスン動画 (2026年12月の更新前に収録)](../../../translated_images/ja/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# AIエージェントの構築

## はじめに

AIエージェントは、言語モデルをツールや会話の状態と組み合わせます。
エージェントは、何をすべきか提案するだけでなく、利用可能なツールを選び、その結果を確認して、
次に何をするか決められます。どの操作を許可するかは、開発者であるあなたが決めます。

このレッスンでは、Microsoftのプラットフォームにおける相互補完的な3つの構成要素を扱います。

- **Microsoft Agent Framework**: Pythonまたは.NETでエージェントを作成し、オーケストレーションします。
- **Foundry Agent Service**: エージェントの定義、会話、ツールにマネージドサービスを利用します。
- **Microsoft Foundry Models**: エージェントが呼び出すモデルを探してデプロイします。

元の動画では、以前のフレームワークを紹介しています。現在の実装については、
以下の例に従ってください。製品とパッケージの情報は次の日付に確認しました： **2026年12月4日**.

## 学習目標

このレッスンを終えると、次のことができるようになります。

- エージェントを **LLM＋状態＋ツール** とする定義を説明する。
- 型付き関数ツールとMicrosoft Entra ID認証を備えたAgent Frameworkエージェントを構築する。
- 会話の状態を保持し、複数のエージェントを連携させる。
- 独自のエージェントアプリケーションを実行するか、Foundry Agent Serviceを利用するかを選択する。
- エージェントの動作を評価し、権限と人間による承認でツールを保護する。

## AIエージェントとは？

**AIエージェントは、大規模言語モデル (LLM) に、状態とツールへのアクセスを与えることで、
タスクを実行できるようにします.**

![エージェントは言語モデル、会話の状態、ツールを組み合わせ、ユーザーの要求に応じて行動します。](../../../translated_images/ja/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

<strong>大規模言語モデル</strong> - モデルは要求を解釈し、次のアクションを提案します。
Foundryカタログにある例として、 `gpt-5-mini` (バージョン `2025-08-07`),
`gpt-5.4-mini` (バージョン `2026-03-17`) および `Llama-3.3-70B-Instruct`があります。これらは、
確認済みの (GA) として一般提供されていることが、次の
[モデルのライフサイクル表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
で確認できます。GAは、すべてのリージョンで利用可能、またはすべてのツールと互換性があることを意味しません。このレッスンでは、
コースの既定値である `gpt-5-mini`を、任意の名前でデプロイして使用します。

<strong>状態</strong> - 会話履歴、ツールの結果、アプリケーションデータは、
次のターンに必要なコンテキストを提供します。状態はモデルの学習とは異なり、
プロセスを再起動しても自動的には保持されません。

<strong>ツール</strong> - 関数、検索サービス、API、または他のエージェントが特定のタスクを実行します。
モデルがツールの呼び出しを要求し、アプリケーションまたはサービスがそれを実行します。
モデルにツールを与えても、アプリケーションのアクセス制御を回避する権限が与えられるわけではありません。

## エージェントを使う場面

エージェントは、タスク中に得られた情報によって次のステップが変わる場合に役立ちます。
教育アシスタントなら、コースのガイダンスを取得し、レッスンの前提条件を確認して、
学習者に確認の質問をすることができます。サポートエージェントなら、問題を診断し、
人が承認するためのチケットの下書きを作成できます。

固定の計算や予測可能な処理手順には、通常のコードを使います。文書に基づく回答だけが必要な場合は、検索と
1回のモデル呼び出しを使います。複数のエージェントを使うと、
遅延、コスト、障害の可能性が増えます。まず1つから始め、明確な理由がある場合にのみ追加しましょう。

| 必要なこと | 適切な出発点 | 自分で運用するもの |
| --- | --- | --- |
| カスタムPython/.NETロジック、明示的なワークフロー、ローカルツール | Microsoft Agent Framework | アプリケーション、ホスティング、状態ストレージ、テレメトリ |
| マネージドなエージェント定義、サービス側のツール、会話 | Foundry Agent Service | エージェントの構成、アクセス、評価、接続されたリソース。エージェントサービスはFoundryが運用 |
| 既存のグラフベースのアプリケーションや別のエコシステム | LangGraphなどの他のフレームワーク | アプリケーションとフレームワークの統合。Foundryからモデルを提供することも可能 |

これらは相互に排他的ではありません。Agent FrameworkはFoundry Agent Serviceを呼び出せますし、
Agent FrameworkのコードをFoundryのホステッドエージェントとしてパッケージ化することもできます。

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
は、Microsoft、OpenAI、その他のプロバイダーのモデルをカタログとして提供します。モデルのカードで、
ライセンス、ライフサイクル、サポートされるAPI、ツール呼び出し、リージョン、料金を確認してください。
モデル名を変更してもエージェントの動作が変わらないとは限りません。

### モデルのデプロイと認証

1. 次の [コースプロバイダーのセットアップ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   と [Foundryリソースのクイックスタート](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   に従って、Azureサブスクリプション内にFoundryリソースとプロジェクトを作成します。
2. 次の [Foundryカタログ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   で `gpt-5-mini` を選び、利用可能な **Global Standard** デプロイを使用してデプロイします。
   カタログのモデルIDだけでなく、 <strong>デプロイ名</strong>, も記録してください。
3. プロジェクトのようこそ <strong>プロジェクトエンドポイント</strong> ページまたは/概要ページからコピーします。次のような形式です：
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. モデルとエージェントを呼び出すため、適切なFoundryスコープで **Foundry User** ロール (以前の名称は **Azure AI User**) を付与するよう管理者に依頼します。
   リソースやデプロイの作成には追加の
   権限が必要です。次の [クイックスタートの前提条件](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. を参照してください。次に、 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   をインストールし、 `az login`を実行して、対象のサブスクリプションを次のコマンドで選択します： `az account set --subscription <subscription-id>`.
   例ではローカルで `AzureCliCredential` を使います。Azureでは、開発者のCLIセッションではなく、
   意図に合わせて構成されたマネージドIDを優先してください。

> [!IMPORTANT]
> Foundryはモデルを手軽に試せる手段ですが、 <strong>推論が無料であることを保証するものではありません</strong>.
> 例を実行する前に、試用資格、サブスクリプションの課金、モデルとツールの料金、クォータを
> 確認してください。予算を設定し、不要になったリソースを削除しましょう。

### デプロイの選択肢を理解する

**Serverless API** とは、推論インフラをMicrosoftが運用する方式です。この
方式では、 **Standard** デプロイはトークン単位で課金され、 **Provisioned** デプロイは
スループット容量を予約します。Global、Data Zone、地域ベースの選択肢によって、
推論が処理される場所が変わります。この演習では、通常、プロビジョニング済み容量は不要です。
マネージドコンピューティングは、専用のコンピューティングを必要とするモデル向けの別の選択肢です。
次の [デプロイの種類の比較](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, のバージョン `2025-11-18`はGAで、サポートされる基盤モデルの中から
モデルを選択します。ツールの互換性確認や結果の評価の代わりにはなりません。
このレッスンでは、比較結果を解釈しやすくするため、特定のデプロイを使用してください。

> [!NOTE]
> **以前GitHub Modelsを使っていましたか？移行方法はこちら.** このサービスは推論APIを含め、
> **2026年7月30日**, に終了しました。Foundryプロジェクトを作成して
> モデルをデプロイし、エンドポイントを置き換え、古いモデルアクセストークンをEntra ID
> 認証に置き換えてください。古いモデルアクセス用シークレットは環境から削除してください。
> 次の [公式移行ガイド](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

以下は移行時の比較であり、 <strong>実行可能な旧方式の例ではありません</strong>:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

完全な [モデルアクセスの例](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) では、 `.env`を読み込み、認証し、
デプロイされたモデルを呼び出して、クライアントを閉じます。プロジェクトエンドポイントとリソース
エンドポイントは異なります。推測でリソースエンドポイントにプロジェクトパスを追加しないでください。

**APIキーを使う代替方法:** リソースの `/openai/v1/`
エンドポイントを使う既存のコースサンプルでは、 `AZURE_INFERENCE_CREDENTIAL` から取得したキーをOpenAIクライアントに渡す場合があります。
ここではこれを既定の方法とはしません。キーをEntraの資格情報として渡したり、
リソースキーでプロジェクトのエージェント管理APIにアクセスできると決めつけたりしないでください。

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
は、Pythonと.NETでエージェントやマルチエージェントワークフローを構築するためのMicrosoftのオープンソースフレームワークです。
このレッスンでは、Microsoftが推奨するコードファーストの出発点です。
フレームワークはアプリケーション内で実行されます。これを選んでも、コードが自動的にホストされたり、
状態が永続化されたりするわけではありません。

### このレッスンのセットアップ

次を使用してください： **Python 3.11+**. 一部のFoundry SDKはPython 3.10をサポートしていますが、現在の
Agent Frameworkパッケージには3.11以降が必要です。このレッスン固有の依存関係は、
コースの他の部分のPython要件を変更するものではありません。

次のディレクトリから、 `17-ai-agents`仮想環境を作成して有効化します。手順は次の
[ローカルセットアップ手順](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)を参照し、その後、次を実行します：

```bash
python -m pip install -r python/requirements.txt
```

次をコピーします： [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) コピー先は `.env` <strong>このレッスンのディレクトリ内</strong>, です。次に、
`FOUNDRY_PROJECT_ENDPOINT` と `FOUNDRY_MODEL` にプロジェクトエンドポイントとデプロイ
名を設定します。モデルのAPIキーは不要です。Pythonスクリプトはこのファイルを正確に指定して読み込み、
既存の環境変数を上書きしません。

例では次のバージョンを固定しています： `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` および
`python-dotenv==1.2.4`。アップグレード前に、次の
[PyPIパッケージ](https://pypi.org/project/agent-framework-foundry/1.16.2/)
と [アップストリームリポジトリ](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
を確認してください。パッケージのバージョンはすべて同じではありません。

### 型付き関数ツールを備えた単一エージェント

完全な [Pythonの例](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

を実行します。 `get_course_policy(topic: str) -> str` 関数は、小さな、明確にラベル付けされた
架空の教育方針を返します。 `@tool` デコレーター、パラメーターの型注釈、docstringは、
モデルに対してツールを説明します。 `FoundryChatClient` は、次を使用してプロジェクトに接続し、
`AzureCliCredential`; `Agent` はツール呼び出しのループを処理します。

これは固定コンテンツを持つ読み取り専用ツールであり、実際の学校の方針を提供するサービスではありません。
実際のアプリケーションでは、モデルへの指示とは独立して、ツールの引数を検証し、
ツール内でサインイン済みユーザーの権限を適用してください。

同等の.NETの例では、次をインストールし、 **.NET 8 SDK以降**, 次のディレクトリから
`17-ai-agents`次を実行します：

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) は、 `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` と `DefaultAzureCredential`を使用し、同じレッスンの設定を読み込みます： `.env`.
次の [プロジェクトファイル](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) は、次のバージョンを固定しています： `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0、および `dotenv.net` 4.2.0.
次の [NuGetパッケージ](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
は、Agent Frameworkのコア依存関係を取り込みます。

### スレッド、セッション、永続化

古いチュートリアルでは、会話のコンテナーを <em>スレッド</em>. と呼びます。現在のAgent
Framework APIでは、これは **AgentSession**. です。セッションはターン間で再利用してください。そうしないと、
後続のやり取りにコンテキストがない場合があります。

Pythonの例では、次でセッションを作成し、 `agent.create_session()`2ターンを実行して、
次でシリアル化し、 `session.to_dict()` 次で復元します： `AgentSession.from_dict()`.
保存したセッションを再開するには、もう一度実行します。同等の.NETの例では、次でセッションを作成し、
`CreateSessionAsync()`次でシリアル化し、 `SerializeSessionAsync()` 次で復元します：
`DeserializeSessionAsync()`.

例では、状態をレッスンの無視対象である `.state` ディレクトリに保存します。これは
学習用の便宜であり、 <strong>マルチユーザー向けの永続化設計ではありません</strong>. 本番環境のストレージは保護して暗号化し、
保持期限を設定し、会話を再開する前にユーザー/テナントの所有権を確認してください。
ローカルセッションはサーバー側の履歴を参照する場合があります。その参照を保存しても、
サービスのデータを独立してバックアップしたことにはなりません。
次の [セッションストレージのガイダンス](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCPとホステッドツール

次の [オプションツールの例](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) では、2つの異なる選択肢を示します：

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

<strong>コードインタープリター</strong> は、ノートパソコン上ではなく、サービスが管理する環境でPythonを実行します。
統計の計算やグラフの作成が可能で、別途ツール料金がかかります。
この例では次を使用します： `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** は、標準インターフェイスを通じてツールを公開します。
`FoundryChatClient.get_mcp_tool()` は、リモートMCPサーバーを呼び出すようFoundryに指示します。
この例では、公開Microsoft Learnサーバー上の `microsoft_docs_search` のみを許可し、
その読み取り専用検索の自動実行を明示的に許可します。
任意のツールやプライベートデータへのアクセスは許可しません。リモートMCPサーバーには、
引き続き運用者が必要です。ホステッド <em>ツールの実行</em> は、Foundryがすべての
サードパーティ製MCPサーバーをホストすることを意味しません。

副作用のあるツールでは、実行前に承認を必須とし、承認の往復処理を実装してください。
信頼できないMCPサーバーに対して、一律の自動承認を使用しないでください。
次の [ホステッドMCPツール](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### マルチエージェントワークフロー

現在のPythonオーケストレーションビルダーは、 `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` および `GroupChatBuilder` で、所属先は `agent_framework.orchestrations`.
です。逐次処理はパイプラインに沿ってコンテキストを渡し、並行処理は作業を
分散します。ハンドオフは制御を移し、グループチャットは共有の議論を調整します。
以下を参照してください： [逐次ワークフローのチュートリアル](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
より複雑なパターンを追加する前に。

完全な [ビジネス会議の例](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) では、次の順序で
ワークフローを使用します：教育担当リード、エンジニアリング担当リード、議長。各参加者は
それまでの議論を確認でき、議長はビジネス上の決定が承認されたかのように装うのではなく、未解決の質問を要約します。
会議では、未解決の質問をまとめます。

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry による可観測性

Python エージェントとワークフローは `configure_otel_providers()`を呼び出します。トレースを確認するには
ローカルで、レッスン内の `ENABLE_CONSOLE_EXPORTERS=true` を設定します `.env`。コレクターを使用する場合は、
設定し、 `OTEL_EXPORTER_OTLP_ENDPOINT` 適切なエクスポーター認証を指定してください。
機密情報のキャプチャは無効のままにしてください。プロンプト、学習者データ、ツールの結果には
個人情報が含まれることがあります。

Application Insights を Foundry プロジェクトに接続しても、 <strong>自動的に</strong> ローカルアプリケーションが計測されるわけではありません。アプリケーションのエクスポーターを設定して
トレースを送信し、Foundry のトレース評価を使ってツールの選択、失敗、レイテンシ、
コスト、回答の品質を確認してください。/トレース評価を使用して、ツールの選択、失敗、レイテンシ、
コスト、回答の品質を確認してください。詳しくは、 [Python および .NET の可観測性ガイド](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
は、エージェントの構築、デプロイ、運用を行うためのマネージドプラットフォームです。 **プロンプト
エージェントは** バージョン管理された定義を (モデル、指示、ツールとともに) Foundry に保存します。
一方、 <strong>ホステッドエージェントは</strong> 独自のコードを Foundry 管理のインフラストラクチャで実行できるようにパッケージ化します。
Agent Framework の例のような <strong>エフェメラルエージェントは</strong>, 定義をアプリケーション内に保持しながら、
Foundry プロジェクトの Responses API を呼び出します。

モデル、指示、マネージドツールで十分であれば、マネージドのプロンプトエージェントを選んでください。
独自のアプリケーションロジック、ローカルツール、ホスティングの制御が必要なら、独自の Agent Framework プロセスを選んでください。
これらの方法は、モデルやサービス側のツールを共有できます。
別々の SDK を競合させるものではありません。

### プロジェクトでエージェントを作成する

Foundry ポータルでプロジェクトを開き、 <strong>エージェント</strong> ページでプロンプト
エージェントを作成し、デプロイを選択して指示を追加し、プレイグラウンドで試します。
必要なツールと接続だけを追加してください。ポータルのラベルは変更されることがあります。
[プロンプトエージェントのクイックスタート](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
に最新の手順が記載されています。

SDK で同じ操作を行う例：

```bash
python python/managed_agent.py
```

完全な [サンプル](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) では `AIProjectClient`,
`PromptAgentDefinition` と `project.agents.create_version()`を使用します。次の処理を行います。
一意の名前を持つ教育用エージェントを作成し、Responses エンドポイントを新しい
バージョンに明示的にルーティングし、2 ターンを実行した後、会話、レスポンス、一時エージェントを
削除します。ローカルの関数ツールはデプロイしません。
ローカルコードは呼び出し元に置くか、別途ホスティングする必要があります。

### メッセージと実行のライフサイクル

新しい **エージェントでは、**, エージェントのバージョンを作成し、 **会話を作成して、**, 次を使って
入力を送信します。 **Responses**. 会話にはメッセージや、
ツール呼び出し、/結果などの項目が保存されます。レスポンスは、実行とその出力を表します。後続処理では
同じ会話 ID を再利用してください。ローカルツールや承認を必要とするレスポンスは、呼び出し元が要求された結果または承認を提供するまで
完了しません。

今でも **スレッド、メッセージ、実行** という用語を *Foundry (クラシック)*:
で見かけることがあります。スレッドを作成し、ユーザーメッセージを追加して実行を作成し、必要なアクションを処理してから、
完了または失敗を確認し、/その後でアシスタントのメッセージを読み取ります。これらの
SDK オブジェクトやライフサイクル呼び出しを、現在の conversations/および Responses の例と混在させないでください。
ここでの新規開発では、
[プロジェクト Responses API のクイックスタート](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### 組み込みツールと接続

以下は、明示的にプレビューと記載されているものを除き、現行ドキュメントで GA とされているツールの利用方法です。
各
ツールのモデル/のリージョン要件と接続のアクセス許可を確認してください。サービスが GA であっても、関連するすべての機能が GA とは限りません。
サービスが GA であっても、関連するすべての機能が GA とは限りません。

| ツール | 用途と利用可能範囲 |
| --- | --- |
| [ファイル検索](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | アップロードされたファイルから情報を取得します。/ベクトルストア。アップロードのアクセス許可とストレージ料金を管理してください。 |
| [コードインタープリター](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | マネージド環境で Python を実行します。追加料金が発生します。 |
| [Bing Search によるグラウンディング](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | 公開ウェブ上の情報に基づいて回答し、引用を保持します。Bing Custom Search は **(プレビュー)** であり、ここでは使用しません。 |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | 接続された検索インデックスから情報を取得します。検索リソースとそのデータへのアクセス許可は、引き続きお客様の責任で管理してください。 |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | サポートされている OpenAPI 仕様の操作を公開します。認証を設定し、操作を制限してください。 |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | 明示的な許可リストと承認ポリシーを使って、リモートツールサーバーに接続します。 |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | ドキュメントに記載されたキューベースのツールまたは MCP サーバーを介して、ホストされたビジネスロジックに接続します。関数は別途デプロイし、セキュリティを確保してください。 |

[A2A ツールタイプ `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
はプロトコル 1.0 をサポートし、GA です。以前の `a2a_preview` 統合は引き続き
**(プレビュー)**. です。別のエージェントに接続すると、エンドポイントを介して作業を委任しますが、
プロセス内の逐次ワークフローと同じ実行セマンティクスが得られるわけではありません。
このレッスンのマルチエージェント演習は Agent Framework で行い、
新しい SDK に classic の接続エージェントの例をそのまま持ち込まないでください。

### ID、安全性、評価

ワークロードには Entra ID、スコープを限定したロール、マネージド ID を使用してください。呼び出し元にエージェントの
呼び出し権限があっても、下流のデータへのアクセスが自動的に許可されるわけではありません。
ツール接続に使用する ID とデータアクセスを慎重に設定してください。

Foundry はコンテンツ安全性の制御機能とトレースを提供し、/評価機能も備えています。
流暢な応答だけでなく、タスクの成功、根拠の確かさ、不適切な情報開示、ツールの選択、
失敗からの回復も評価してください。コンテンツフィルターはツールの
アクセス許可の設定や人によるレビューの代わりにはなりません。

Agent Framework は、このサービスと `FoundryChatClient` および
マネージドエージェントの統合を通じて連携します。独自のワークフローを実行するマネージドエンドポイントが必要な場合は、
以下の [Foundry ホステッドエージェントのガイド](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
に従ってください。プロンプトエージェントの定義を作成しても、Python や .NET のコードがアップロードされるわけではありません。

## 他に知っておきたいフレームワーク

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** は、
ステートフルなグラフ、耐久性のある実行、人間が介在する制御を提供します。このレッスンで以前扱っていた、旧式の LangChain executor チュートリアルに代わるグラフベースの選択肢です。
このレッスンで以前扱っていた旧式の LangChain executor チュートリアルに代わる、グラフベースの選択肢です。
適切なモデル統合を介して Foundry Models を呼び出すことができます。

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** はエージェント、
ツール、ハンドオフを提供します。互換性のある Foundry Models エンドポイントを使用できますが、
選択したモデルの API サポートを確認し、トレースを別途設定してください。すべての OpenAI ホスト機能が他のエンドポイントにもあるとは
限りません。

## 責任ある AI：人が主導権を保つ

- <strong>人間による承認</strong>: では、メッセージの送信、記録の変更、金銭の使用、助言の公開を行う前に、明示的な承認が必要です。
  承認はシステムプロンプトだけに頼らず、コードで強制してください。
  システムプロンプトだけに頼らず、コードで強制してください。
- <strong>ツールのアクセス許可</strong>: は読み取り専用から始め、ツールと操作を許可リストに追加し、
  引数を検証して最小権限を適用してください。シークレットをプロンプトやツール出力に含めないでください。
- <strong>プロンプトインジェクション</strong>: に対しては、ドキュメント、ウェブページ、MCP の結果を信頼できないデータとして扱ってください。
  シークレットの開示、ポリシーの変更、無関係なツールの呼び出しを指示する埋め込み命令は無視してください。
  こうした攻撃をテストし、モデルがだまされた場合でも影響を制限してください。
- <strong>評価</strong>: では、現実的なタスクと敵対的なタスクを含む小規模なセットを作り、トレースを確認して、
  成功結果を測定し、時間、/ツール呼び出し、/コストの上限を設定してください。モデル、プロンプト、ツール、またはフレームワークのバージョンを
  変更した後は、再評価してください。

## 課題

教育系スタートアップの各部門が参加するビジネス会議をシミュレートするアプリケーションを構築してください。
まずは [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) と Foundry モデルのデプロイから始めます。

1. 製品アイデアを提案してください。教育、エンジニアリング、財務の各部門に異なる優先事項を設定します。
2. Agent Framework の逐次オーケストレーションを使って、各部門が有益な
   追加質問をするようにします。議長には意見の相違を記録し、未回答の質問を一覧にしてもらいます。
3. 架空のコースポリシー検索など、読み取り専用の型付き関数ツールを追加します。
   会話を保存して再開し、そのトレースを確認します。
4. 現実離れした予算や機微な学習者データに関する依頼を含む、少なくとも 3 つの提案を
   評価します。意思決定はあくまで助言とし、エージェントが
   支出を承認したり、学習者に連絡したりできないようにします。

**発展課題:** 上記のホスティングガイドを使って会議ワークフローを Foundry ホステッドエージェントとして
デプロイするか、会議を要約するマネージドプロンプトエージェントを作成します。
どのコードがアプリケーション内で実行され、どのコードが Foundry で実行されるかを記録してください。完了したら、
テスト用エージェント、保存された会話、使用していない課金対象リソースを削除します。

## 重要なポイント

- エージェントはモデルに状態とツールを組み合わせたもので、アプリケーションのアクセス許可によって範囲が制限されます。
- まずは Agent Framework のエージェントを 1 つと Entra ID から始め、必要になったときにのみワークフローを導入してください。
- Foundry Models はデプロイを提供し、Foundry Agent Service はマネージドエージェント機能を追加します。
- 状態を意図的に永続化し、ツール呼び出しを監視して、品質と安全性の両方を評価してください。
- 新しい Foundry エージェントでは、現在の conversations/および Responses API を優先してください。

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