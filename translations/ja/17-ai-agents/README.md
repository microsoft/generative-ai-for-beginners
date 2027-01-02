[![AIエージェントのレッスン動画 (2026年12月のこの更新より前に収録)](../../../translated_images/ja/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# AIエージェントの構築

## はじめに

AIエージェントは、言語モデルにツールと会話状態を組み合わせたものです。単に
何をすべきか提案するだけでなく、エージェントは利用可能なツールを選び、その結果を調べ、
次に何をすべきかを決定できます。どの操作を許可するかは、開発者であるあなたが決めます。

このレッスンでは、Microsoftのプラットフォームにおける相互に補完する3つの構成要素を扱います。

- **Microsoft Agent Framework**: Pythonまたは.NETでエージェントを作成し、オーケストレーションします。
- **Foundry Agent Service**: エージェント定義、会話、ツールにマネージドサービスを使用します。
- **Microsoft Foundry Models**: エージェントが呼び出すモデルを見つけてデプロイします。

元の動画では以前のフレームワークを紹介しています。以下の例に従って、
現在の実装を確認してください。製品とパッケージの情報は **2026年12月4日**.

## 学習目標

このレッスンを受講すると、次のことができるようになります。

- エージェントの定義である **LLM + 状態 + ツール** を説明する。
- 型付き関数ツールとMicrosoft Entra ID認証を使用して、Agent Frameworkエージェントを構築する。
- 会話状態を保持し、複数のエージェントを連携させる。
- 独自のエージェントアプリケーションを実行する方法とFoundry Agent Serviceを使用する方法を選択する。
- エージェントの動作を評価し、アクセス許可と人間による承認でツールを保護する。

## AIエージェントとは？

**AIエージェントを使うと、大規模言語モデル（ (LLM) ）が、アクセス権を与えられた
状態とツールを使ってタスクを実行できます.**

![エージェントは言語モデル、会話状態、ツールを組み合わせて、ユーザーの要求に応じて動作します。](../../../translated_images/ja/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

<strong>大規模言語モデル</strong> - モデルは要求を解釈し、次のアクションを提案します。
このコースのテキストで既定としているのは `gpt-6-luna` (Azureバージョン `2026-09-22`)で、任意の名前でデプロイします。その公開済みの廃止日は
です。 **2028年3月11日**. GAという表示だけでは、すべてのリージョンでのアクセス、ツールとの互換性、または6か月間の保証は
確認できません。
に従って [プロバイダーのライフサイクルを確認し](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
そのうえで、このレッスンのエージェントツールと会話状態を自分のデプロイ環境で検証してください。
ツールを使った推論にはResponsesを使用します。このモデルでは、Chat Completionsの関数呼び出しには
`reasoning_effort="none"` が必要です。

<strong>状態</strong> - 会話履歴、ツールの結果、アプリケーションデータが、次のターンのコンテキストを提供します。
状態はモデルのトレーニングとは異なり、
プロセスを再起動しても自動的に保持されるわけではありません。

<strong>ツール</strong> - 関数、検索サービス、API、または他のエージェントが特定のタスクを実行します。
モデルがツール呼び出しを要求し、アプリケーションまたはサービスが実行します。
モデルにツールを与えても、アプリケーションのアクセス制御を回避する権限が与えられるわけではありません。

## エージェントを使うタイミング

タスクの途中で見つかった情報に応じて次の手順が決まる場合、エージェントが役立ちます。
教育アシスタントはコースのガイダンスを取得し、レッスンの前提条件を確認して、
学習者に確認の質問をすることができます。サポートエージェントは問題を診断し、
担当者の承認用にチケットの下書きを作成できます。

固定された計算や予測可能な手順には通常のコードを使いましょう。ドキュメントに基づいた回答だけが必要なら、検索と
1回のモデル呼び出しを使います。複数のエージェントは遅延、コスト、障害要因を増やします。
明確な理由がない限り、まず1つから始めて、必要な場合にのみ追加してください。

| ニーズ | 適切な開始点 | 運用するもの |
| --- | --- | --- |
| カスタムPython/または.NETのロジック、明示的なワークフロー、ローカルツール | Microsoft Agent Framework | アプリケーション、ホスティング、状態ストレージ、テレメトリ |
| マネージドエージェント定義、サービス側ツール、会話 | Foundry Agent Service | エージェントの構成、アクセス、評価、接続リソース。エージェントサービスはFoundryが運用 |
| 既存のグラフベースのアプリケーション、または別のエコシステム | LangGraphなどの他のフレームワーク | アプリケーションとフレームワークの統合。モデルには引き続きFoundryを利用可能 |

これらは相互に排他的ではありません。Agent FrameworkからFoundry Agent Serviceを呼び出すことも、
Agent FrameworkのコードをFoundryホステッドエージェントとしてパッケージ化することもできます。

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
は、Microsoft、OpenAI、その他のプロバイダーのモデルカタログを提供します。
モデルカードで、ライセンス、ライフサイクル、サポートされるAPI、ツール呼び出し、リージョン、価格を確認してください。
モデル名を変更してもエージェントの動作が維持されるとは限りません。

### モデルをデプロイして認証する

1. に従って [コースのプロバイダー設定手順](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   と [Foundryリソースのクイックスタート](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   を確認し、AzureサブスクリプションにFoundryリソースとプロジェクトを作成します。
2. の [Foundryカタログ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   で `gpt-6-luna` バージョンを選び `2026-09-22` 利用可能な **Global Standard** デプロイメントを使ってデプロイします。
   を記録してください。 <strong>デプロイ名</strong>, カタログのモデルIDだけでは不十分です。
3. プロジェクトの <strong>エンドポイントは</strong> プロジェクトのウェルカム画面の/概要ページにあります。次のような形式です。
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. 管理者に、適切なFoundryスコープで **Foundry User** ロールを (以前は **Azure AI User**) と呼ばれていました
   モデルとエージェントを呼び出すために割り当ててもらいます。リソースやデプロイメントの作成には追加の
   アクセス許可が必要です。 [クイックスタートの前提条件](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. を参照してください。 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   をインストールして `az login`を実行し、 `az account set --subscription <subscription-id>`.
   で対象のサブスクリプションを選択します。 `AzureCliCredential` この例ではローカルでの利用を想定しています。Azureでは、開発者のCLIセッションではなく、意図的に
   構成したマネージドIDを優先してください。

> [!IMPORTANT]
> Foundryはモデルを手軽に試す方法ですが、 <strong>推論が無料であることを保証するものではありません</strong>.
> 例を実行する前に、試用資格、サブスクリプションの課金、モデルとツールの料金、クォータを確認してください。
> 予算を設定し、不要になったリソースは削除しましょう。

### デプロイの選択肢を理解する

**サーバーレスAPI** ではMicrosoftが推論インフラストラクチャを運用します。この
選択肢の中で、 **Standard** デプロイメントはトークン単位で課金され、 **Provisioned** デプロイメントはスループット容量を
予約します。Global、Data Zone、地理的な選択肢によって、推論が処理される場所が変わります。
この演習では通常、Provisioned容量は必要ありません。
マネージドコンピューティングは、専用コンピューティングを必要とするモデル向けの別の選択肢です。
を参照してください。 [デプロイの種類の比較](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, バージョンは `2025-11-18`GAであり、サポートされている基盤の
モデルから選択します。ツールとの互換性の確認や結果の評価に代わるものではありません。
比較を解釈しやすくするため、このレッスンでは特定のデプロイメントを使用してください。

> [!NOTE]
> **以前GitHub Modelsを使っていた場合：切り替え方法.** サービスは
> **2026年7月30日**, に、推論APIを含めて終了しました。Foundryプロジェクトを作成し、
> モデルをデプロイして、エンドポイントを置き換え、古いモデルアクセス用トークンをEntra ID認証に
> 置き換えます。環境から古いモデルアクセス用シークレットを削除してください。
> を参照してください。 [公式の移行ガイド](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

以下は移行方法の比較であり、 <strong>実行可能なレガシーの例ではありません</strong>:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

完全な [モデルアクセスの例](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) は `.env`を読み込み、認証して、
デプロイ済みモデルを呼び出し、クライアントを閉じます。プロジェクトのエンドポイントとリソースの
エンドポイントは異なります。推測でリソースのエンドポイントにプロジェクトパスを追加しないでください。

**APIキーを使う代替方法:** リソースの `/openai/v1/`
エンドポイントを使用する既存のコースサンプルでは、キーを `AZURE_INFERENCE_CREDENTIAL` からOpenAIクライアントに渡すことができます。
ここではこれを既定の方法としていません。キーをEntra資格情報として渡したり、リソースキーで
プロジェクトのエージェント管理APIにアクセスできると考えたりしないでください。

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
は、Pythonと.NETでエージェントやマルチエージェントのワークフローを構築するための、Microsoftのオープンソースフレームワークです。
このレッスンでMicrosoftが推奨する、コードファーストの出発点です。
フレームワークはアプリケーション内で実行されます。これを選択しても、コードが自動的にホストされたり
状態が保持されたりするわけではありません。

### このレッスンのセットアップ

新しい環境では **Python 3.14.11** を使用してください。 **Python 3.12** がコースの最低要件です。
このレッスンで固定されているAgent Frameworkパッケージは、ルートのコース依存関係と混在させず、別の仮想
環境に保管してください。

から `17-ai-agents`仮想環境を作成して有効化します。
[ローカルセットアップ手順](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)に従ってから、次を実行します。

```bash
python -m pip install -r python/requirements.txt
```

をコピーして [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) に `.env` <strong>このレッスンのディレクトリで</strong>, を設定します。
`FOUNDRY_PROJECT_ENDPOINT` および `FOUNDRY_MODEL` には、プロジェクトのエンドポイントとデプロイメント名を指定します。
モデルAPIキーは不要です。Pythonスクリプトはこのファイルをそのまま読み込み、既存の環境変数を
上書きしません。

この例では以下を固定しています。 `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` と
`python-dotenv==1.2.4`。アップグレードする前に、
[PyPIパッケージ](https://pypi.org/project/agent-framework-foundry/1.16.2/)
と [上流リポジトリ](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
を確認してください。パッケージのバージョンはすべて同一ではありません。

### 型付き関数ツールを使う単一エージェント

完全な [Pythonの例](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

を実行します。 `get_course_policy(topic: str) -> str` 関数は、明確にラベル付けされた簡単な
架空の教育ポリシーを返します。 `@tool` デコレーター、パラメーターの型注釈、docstringが
モデルにツールの内容を説明します。 `FoundryChatClient` はプロジェクトに接続し、
`AzureCliCredential`; `Agent` がツール呼び出しのループを処理します。

これは固定コンテンツを返す読み取り専用ツールであり、実際の学校ポリシーサービスではありません。
実際のアプリケーションでは、ツールの引数を検証し、モデルの指示とは独立して、
ツール内でサインイン済みユーザーのアクセス許可を適用してください。

.NETの同等の例を実行するには、 **.NET 8 SDK以降**, をインストールし、
`17-ai-agents`から次を実行します。

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) は `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` と `DefaultAzureCredential`を使用し、同じレッスンを読み込みます。 `.env`.
は [プロジェクトファイル](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) で `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0と `dotenv.net` 4.2.0.
を固定します。 [NuGetパッケージ](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
には、Agent Frameworkのコア依存関係が含まれています。

### スレッド、セッション、永続化

以前のチュートリアルでは、会話コンテナーを <em>スレッド</em>. と呼んでいました。現在のAgent
Framework APIでは、これは **AgentSession**. です。ターン間でセッションを再利用してください。そうしないと、
後続のターンでコンテキストが失われることがあります。

Pythonの例では `agent.create_session()`を使ってセッションを作成し、2回のターンを実行して、
でシリアル化し、 `session.to_dict()` で復元します。 `AgentSession.from_dict()`.
保存したセッションを再開するには、もう一度実行します。.NETの同等の例では、セッションを
`CreateSessionAsync()`で作成し、 `SerializeSessionAsync()` でシリアル化して、
`DeserializeSessionAsync()`.

レッスンで無視される `.state` ディレクトリに状態を保存します。これは
学習の便宜のためのものであり、 <strong>複数ユーザー向けの永続化設計ではありません</strong>. 本番用ストレージは保護して暗号化し、
保持期間を設定し、会話を再開する前にユーザーの/テナント所有権を確認してください。ローカルセッションがサーバー側の履歴を参照している場合、
その参照を保存しても、サービスのデータを独立してバックアップしたことにはなりません。
を参照してください。
を参照 [セッションストレージのガイダンス](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCPとホステッドツール

の [オプションのツール例](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) では、2つの異なる選択肢を紹介します。

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** はサービス管理の環境でPythonを実行し、あなたの
ノートPC上では実行しません。統計の計算やグラフの作成ができ、ツールの利用料金が別途発生します。
この例では `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (（MCP）を使用します。)** は標準インターフェイスを通じてツールを公開します。
`FoundryChatClient.get_mcp_tool()` はFoundryにリモートMCPサーバーの呼び出しを指示します。
この例で許可するのは `microsoft_docs_search` 公開されているMicrosoft Learnサーバー上のものだけで
読み取り専用の検索を自動実行することを明示的に許可しています。任意のツールや非公開データへのアクセスを
許可するものではありません。リモートMCPサーバーも誰かが運用する必要があります。ホステッド
ツールの実行とは、 *Foundryがすべてのサードパーティ製MCPサーバーを* ホストする
という意味ではありません。

副作用のあるツールでは、承認を要求し、実行前に承認の往復処理を実装してください。
信頼できないMCPサーバーに対して、一律の自動承認を決して使わないでください。
を参照してください。 [ホステッドMCPツール](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### マルチエージェントのワークフロー

現在のPythonオーケストレーションビルダーは `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` と `GroupChatBuilder` です。 `agent_framework.orchestrations`.
逐次処理ではパイプラインに沿ってコンテキストを渡し、並行処理では複数に分岐します。
作業を実行し、ハンドオフで制御を移し、グループチャットで共同の議論を調整します。
以下を参照してください： [逐次ワークフローのチュートリアル](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
より複雑なパターンを追加する前に。

完全な [ビジネス会議の例](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) では、逐次
ワークフローを使用します。教育担当リード、エンジニアリング担当リード、議長の順です。各参加者には
それ以前の議論が共有され、議長はビジネス上の決定が承認されたかのように装うのではなく、未解決の質問を要約します。
とするのではなく、未解決の質問を要約します。

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetryによる可観測性

Pythonエージェントとワークフローでは `configure_otel_providers()`を呼び出します。トレースを
ローカルで確認するには、レッスンで `ENABLE_CONSOLE_EXPORTERS=true` を設定します `.env`。コレクターを使用する場合は、
設定し、 `OTEL_EXPORTER_OTLP_ENDPOINT` 適切なエクスポーター認証を指定します。
機密コンテンツのキャプチャは無効のままにしてください。プロンプト、学習者データ、ツールの結果には
個人情報が含まれる可能性があります。

Application InsightsをFoundryプロジェクトに接続しても、 <strong>しません</strong> ローカルアプリケーションを自動的に計測
。アプリケーションのエクスポーターを設定して、その
トレースを送信し、Foundryのトレース/評価を使って、ツールの選択、失敗、レイテンシ、
コスト、回答の品質を確認します。 [Pythonおよび.NETの可観測性ガイド](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
は、エージェントを構築、デプロイ、運用するためのマネージドプラットフォームです。 **プロンプト
エージェント** はバージョン管理された定義を保存します。 (モデル、指示、ツールを) Foundryに保存します。
一方、 <strong>ホステッドエージェント</strong> は、Foundryが管理するインフラストラクチャ上で実行する独自のコードをパッケージ化します。
また、 <strong>エフェメラルエージェント</strong>, は、Agent Frameworkの例のように、定義を
アプリケーション内に保持しつつ、FoundryプロジェクトのResponses APIを呼び出します。

モデル、指示、マネージドツールで
十分な場合は、マネージドプロンプトエージェントを選びます。カスタムのアプリケーション
ロジック、ローカルツール、ホスティングの制御が必要な場合は、独自のAgent Frameworkプロセスを選びます。これらの方法ではモデルと
サービス側のツールを共有できます。競合するSDKではありません。

### プロジェクトでエージェントを作成する

Foundryポータルでプロジェクトを開き、 **Agents** ページからプロンプト
エージェントを作成し、デプロイを選択して指示を追加し、プレイグラウンドで試します。
必要なツールと接続だけを追加してください。ポータルのラベルは変更される場合があります。
[プロンプトエージェントのクイックスタート](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
に最新の手順があります。

SDKで同じ操作を行う場合：

```bash
python python/managed_agent.py
```

この [完全な例](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) では `AIProjectClient`,
`PromptAgentDefinition` と `project.agents.create_version()`を使用します。これにより、
一意の名前を持つ教育用エージェントを作成し、そのエンドポイントを新しいResponsesに明示的にルーティングし、2ターンを実行した後、会話、応答、一時的なエージェントを削除します。
最後に、一時的なエージェント、会話、応答を削除します。ローカルの関数ツールはデプロイしません。
ローカルコードは呼び出し元に置くか、別途ホストする必要があります。
ローカルコードは呼び出し元に置くか、別途ホストする必要があります。

### メッセージと実行のライフサイクル

新しい **エージェントでは、**, エージェントのバージョンを作成し、 <strong>会話を</strong>, 作成して、
入力を送信します。 **Responsesを**. 使用します。会話には、
ツール呼び出しや/結果などのメッセージやその他の項目が保存されます。応答は実行とその出力を表します。後続のやり取りには、
会話IDを再利用します。ローカルツールまたは承認が必要な応答は、呼び出し元が要求された結果または承認を提供するまで完了しません。
呼び出し元が要求された結果または承認を提供するまで完了しません。

現在も、 **スレッド、メッセージ、実行という用語を** Foundry *の (クラシックで)*:
目にすることがあります。スレッドを作成し、ユーザーメッセージを追加し、実行を作成して、必要なアクションに対処し、完了を確認してから
アシスタントのメッセージを読み取ります。/これらの
SDKオブジェクトやライフサイクル呼び出しを、現在の会話および/Responsesの例と混在させないでください。
ここでの新規開発では、
[プロジェクトのResponses APIクイックスタート](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### 組み込みツールと接続

以下は、明示的にプレビューと記載されているものを除き、現行ドキュメントに記載されたGAのツールの利用方法です。
各
ツールのモデル要件、/リージョン要件、接続のアクセス許可を確認してください。サービスがGAでも、関連するすべての機能がGAとは限りません。
関連するすべての機能がGAとは限りません。

| ツール | 用途と利用上の制限 |
| --- | --- |
| [ファイル検索](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | アップロードされたファイルから情報を取得します。/ベクターストアを使用します。アップロードのアクセス許可とストレージコストを管理してください。 |
| [コードインタープリター](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | マネージド環境でPythonを実行します。追加料金が発生します。 |
| [Bing Searchによるグラウンディング](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | 公開ウェブ情報に基づいて回答をグラウンディングし、引用を保持します。Bing Custom Searchは **(プレビュー)** であり、ここでは使用しません。 |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | 接続された検索インデックスから情報を取得します。検索リソースとそのデータへのアクセス許可は、引き続き利用者の責任です。 |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | サポートされるOpenAPI仕様の操作を公開します。認証を構成し、操作を制限してください。 |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | 明示的な許可リストと承認ポリシーを使って、リモートツールサーバーに接続します。 |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | 文書化されたキューベースのツールまたはMCPサーバーを介して、ホストされたビジネスロジックに接続します。関数は別途デプロイし、セキュリティを確保してください。 |

[A2Aツールの種類 `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
はプロトコル1.0をサポートし、GAです。以前の `a2a_preview` 統合は引き続き
**(プレビュー)**. です。別のエージェントに接続すると、エンドポイントを介して作業を委任できますが、
プロセス内の逐次ワークフローと同じ実行セマンティクスが提供されるわけではありません。
このレッスンのマルチエージェント演習はAgent Frameworkで行い、
クラシックな接続エージェントの例を新しいSDKにそのままコピーしないでください。

### ID、安全性、評価

ワークロードには、Entra ID、スコープを限定したロール、マネージドIDを使用してください。呼び出し元にエージェントの
実行権限があっても、下流のデータへのアクセスが自動的に許可されるわけではありません。
ツール接続のIDとデータアクセスを慎重に構成してください。

Foundryにはコンテンツ安全性の制御機能とトレース機能があり、/評価機能も利用できます。
流暢な応答だけでなく、タスクの成功、グラウンディング、不適切な情報開示、ツールの選択、
失敗からの回復を評価してください。コンテンツフィルターは、ツールの認可や人による確認の代わりにはなりません。
ツールの認可や人による確認の代わりにはなりません。

Agent Frameworkは、 `FoundryChatClient` と、その
マネージドエージェント統合を通じてこのサービスと連携します。独自のワークフロー用にマネージドエンドポイントが必要な場合は、
次の [Foundryホステッドエージェントガイド](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
に従ってください。プロンプトエージェントの定義を作成しても、Pythonや.NETのコードがアップロードされるわけではありません。

## ほかに利用する可能性のあるフレームワーク

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** は、
ステートフルなグラフ、耐久性のある実行、人間参加型の制御を提供します。このレッスンで以前扱っていた、非推奨のLangChain Executorチュートリアルに代わる、グラフベースの選択肢です。
このレッスンで以前扱っていた、非推奨のLangChain Executorチュートリアルに代わるグラフベースの選択肢です。
適切なモデル統合を通じてFoundry Modelsを呼び出すことができます。

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** はエージェント、
ツール、ハンドオフを提供します。互換性のあるFoundry Modelsエンドポイントを使用できますが、
選択したモデルのAPIサポートを確認し、トレースは別途構成する必要があります。
OpenAIがホストするすべての機能が別のエンドポイントにも存在すると想定しないでください。

## 責任あるAI：人が主導権を保つ

- **人間参加型の承認では、**: メッセージの送信、
  レコードの変更、金銭の支出、助言の公開の前に、明示的な承認を求めます。承認は、システムプロンプトだけでなく、
  コードで強制してください。
- **ツールのアクセス許可は、**: 読み取り専用から始め、ツールと操作を許可リストに登録し、
  引数を検証して最小権限を適用してください。シークレットをプロンプトやツール出力に含めないでください。
- **プロンプトインジェクションでは、**: 文書、ウェブページ、MCPの結果は信頼できないデータです。
  シークレットの開示、ポリシーの変更、無関係なツールの呼び出しを指示する埋め込み命令は無視してください。
  こうした攻撃をテストし、モデルがだまされた場合でも影響を抑えられるようにしてください。
- **評価では、**: 現実的なタスクや敵対的なタスクを少数用意し、トレースを確認し、
  成功した結果を測定して、時間、/ツール呼び出し、/コストの上限を設定します。
  モデル、プロンプト、ツール、フレームワークのバージョンを変更した後は、再評価してください。

## 課題

教育系スタートアップの各部門が参加するビジネス会議をシミュレートするアプリケーションを構築します。
まず、 [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) とFoundryモデルのデプロイを使用します。

1. 製品アイデアを提案します。教育、エンジニアリング、財務の各部門に異なる優先事項を設定します。
2. Agent Frameworkの逐次オーケストレーションを使い、各部門が有益な
   追加質問をするようにします。議長には意見の相違を維持し、未回答の質問を列挙させます。
3. 架空のコースポリシーの照会など、読み取り専用の型付き関数ツールを追加します。
   会話を保存して再開し、そのトレースを確認します。
4. 少なくとも3件の提案を評価します。非現実的な予算や、
   機密性の高い学習者データを扱う要求を含めてください。判断は助言にとどめ、エージェントが支出を
   承認したり、学習者に連絡したりできないようにします。

**発展課題:** 上記のホスティングガイドを使って会議のワークフローをFoundryホステッドエージェントとして
デプロイするか、会議を要約するマネージドプロンプトエージェントを作成します。
どのコードがアプリケーションで実行され、どのコードがFoundryで実行されるかを文書化します。
完了したら、テスト用エージェント、保存された会話、使用していない課金対象リソースを削除します。

## 重要なポイント

- エージェントとは、アプリケーションのアクセス許可によって制限された、状態とツールを備えたモデルです。
- まずはAgent Frameworkのエージェント1つとEntra IDから始め、必要になった場合にのみワークフローを導入します。
- Foundry Modelsはデプロイを提供し、Foundry Agent Serviceはマネージドエージェント機能を追加します。
- 状態を意図的に永続化し、ツール呼び出しを観察して、品質と安全性の両方を評価します。
- 新しいFoundryエージェントでは、/現行のConversationsおよびResponses APIを優先してください。

## さらに学ぶ

- [初心者のためのAIエージェント](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Microsoft Agent Frameworkのドキュメント](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Foundry Agent Serviceのドキュメント](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Microsoft Foundry Modelsのドキュメント](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->