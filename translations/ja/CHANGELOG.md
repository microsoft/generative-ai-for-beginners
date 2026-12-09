# 変更履歴

Generative AI for Beginnersカリキュラムの主な変更はすべてこのファイルに記録されています。

形式は [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)に基づいています。これは
バージョン管理されたソフトウェアパッケージではなく学習カリキュラムであるため、項目は日付ごとにまとめています。

## [2026-12-04] — レッスン17のエージェント開発を刷新

### 変更

- Microsoft Agent Frameworkをレッスン17の主要フレームワークとし、従来の
  executorおよび研究プロジェクトのチュートリアルを、Foundry Models、管理されたエージェントの
  ライフサイクル、ツールの権限、オブザーバビリティ、教育スタートアップのワークフローに置き換えました。
- バージョンを固定したPython 3.11以降のサンプルと、Entra ID、型付きツール、
  永続化されたセッションを使用する同等の.NETサンプルを追加し、共通のセットアップガイドと画像の代替テキストを更新しました。
- 生成された翻訳と画像メタデータを、ワークフローで再生成する対象としてマークしました。
  翻訳済みファイルは変更していません。

## [2026-11-03] — 提供終了したAzure AI Inference SDKからの移行

### 変更

- ベータ版の `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDKは
  [2026年8月26日に提供終了しました](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  レッスン04、06、07、08、11、21のMicrosoft Foundry Modelsサンプル (`githubmodels-*` および
  `js-githubmodels`) は、現在、安定版の `openai` SDKをFoundryの `/openai/v1/` エンドポイントに対して使用しています。
  `client.responses.create()` は `gpt-5-mini`用、 `client.chat.completions.create()` は
  Llamaの `temperature` デモおよびレッスン21のLlamaモデル用です。レッスン11のJSツール呼び出しサンプルでは、
  Responses APIの `function_call` / `function_call_output` 項目を使用するようになりました。
- `AZURE_INFERENCE_ENDPOINT` はFoundryリソースのベースURLになりました
  (`https://<resource-name>.services.ai.azure.com`で、 `/models` サフィックスは不要です)。サンプルでは次を追加します： `/openai/v1/`.
- 次を削除しました： `azure-ai-inference` から `requirements.txt`, `pyproject.toml`、および開発コンテナーの
  環境から。また、次を削除しました： `@azure-rest/ai-inference` / `@azure/core-auth` ルートと
  `js-githubmodels` `package.json` のファイルから。Pythonの `openai` の最低バージョンを次に引き上げました： `>=1.66.0` (Responses API).

## [2026-07-16] — コンテンツ検証とレッスン09の画像アセット

### 変更

- **レッスン10 (ローコードAIアプリ):** 提供終了した2つの `docs.microsoft.com/powerapps/...` Dataverse
  リンクを現在のものに更新しました： `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (有効であることを確認済み).
- **レッスン17 (AIエージェント):** 古くなったモデルの例 (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) と、Agent Frameworkサンプルのプレースホルダーのデプロイ名を最新化しました
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **ルートの `README.md`:** 不足していた `?WT.mc_id=academic-105485-koreyst` トラッキングIDを次の
  *Microsoft for Startups* リンクに追加しました。
- **レッスン09の画像アセット** 次のモデルで再生成しました： `gpt-image` モデル： `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`、および
  `images/startup.png` (編集例の編集前/編集後の画像ペアは、生成したマスクを使用した実際の
  `client.images.edit` 呼び出しで作成しました).

### 検証

- レッスン01、03、05、12、14、16のREADMEを確認し、すべて最新であることを確認しました (Microsoft Foundryの名称とリンクが
  正確)。変更は不要でした。
- リポジトリ内のMarkdownファイル全41件について完全な検証を実行しました (翻訳を除く) 。確認対象は
  廃止されたドキュメントパス、 `/en-us/` Microsoftのロケール、古い製品名/モデル名、欠落したトラッキング
  ID、壊れた相対リンク/画像です。対応が必要だったのは *Microsoft for Startups* のトラッキングIDの欠落1件のみでした。
  その他のフラグはすべて誤検出と確認しました (自動生成された翻訳リンク、
  コメントアウトされたプレースホルダー、サードパーティの `/en/` 構造用URL).

## [2026-07-15] — レッスン09 (画像アプリケーション) GPT Image Models向けに書き直し

### 変更

- **レッスン09「画像生成アプリケーションの構築」を書き直しました** 現在の **`gpt-image`**
  モデルファミリーを中心に (デフォルトは **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` も一般提供済み)。従来の
  DALL·E 2/3の内容を置き換えました。主な修正点：
  - `gpt-image` モデルは画像を次の形式で返します： **base64 (`b64_json`)**。URLではありません。すべてのサンプルを次のように更新しました：
    `base64.b64decode(...)` 次をダウンロードする代わりに `url` 次を使用 `requests`.
  - 画像APIのバージョンを次に引き上げました： `2025-04-01-preview`.
  - 事実に基づかない「temperature」セクション (画像モデルは次を受け付けません： `temperature`) および
    DALL·E 2専用の画像 <strong>バリエーション</strong> の内容を <strong>画像編集</strong> (マスク/インペインティング) のセクションに置き換えました。
  - 次を更新しました： `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`、両方の
    課題ノートブック (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)、および.NETの `.dib` ノートブック。

### 削除

- 廃止された `python/aoai-app-variation.py` および `python/oai-app-variation.py` のサンプルを削除しました
  (`images.create_variation` はDALL·E 2専用で、次ではサポートされていません： `gpt-image`).
- 削除したtemperature比較セクションに関連する、参照されなくなった画像アセット4件を削除しました
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- 不要な `requests` 依存関係をレッスンのPythonサンプルと要件から削除しました。

### 検証

- 次を実行しました： `aoai-app.py` デプロイ済みの `gpt-image-1.5` モデルに対してエンドツーエンドで実行し、base64の
  デコード/保存のフローでPNGが生成されることを確認しました。ノートブックが有効なJSONであることも確認しました。

## [2026-07-14] — デフォルトモデルの更新と推論モデルに関するガイダンス

### 変更

- **デフォルトのチャットモデル `gpt-4o-mini` → `gpt-5-mini`** カリキュラムの実行可能なサンプル、
  ドキュメント、構成全体で変更しました。これはモデルのライフサイクル状況によるものです。Microsoft Foundryでは、
  `gpt-4o-mini` (2026年10月1日に提供終了) および `gpt-4.1` ファミリー全体 (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`、2026年10月14日に提供終了) が <strong>非推奨</strong>である一方、 **GPT-5ファミリー
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) は一般提供されています** (2027年2月6日に提供終了)。更新対象：
  - `.env.copy`, `00-course-setup/03-providers.md` (推奨デプロイと `az cognitiveservices`
    デプロイコマンド)、およびレッスン04、06、07、15のREADME。
  - レッスン06のPythonサンプル (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) およびレッスン08のスクリプト。
  - TypeScript / レッスン06、07、11のJavaScriptサンプル、および `.dib` .NETノートブック：
    レッスン06、07。
  - レッスン04、06、07、11の課題ノートブック (コードセル)、および `shared/python/api_utils.py`
    docstringの例。
- **推論モデルのパラメーターに関するガイダンス (新規).** `gpt-5-mini` は <em>推論</em> モデルであり、次をサポート <strong>しません</strong>
  ： `temperature`/`top_p`。また、次を使用します： `max_completion_tokens` (チャット補完) /
  `max_output_tokens` (Responses API) 次の代わりに： `max_tokens`。これに伴い、次の変更を行いました：
  - 次を削除しました： `temperature`/`top_p`/`max_tokens` デフォルトで次を使用するようになったサンプルから： `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`、レッスン15のRAG README).
  - 次の注記を追加しました： **「推論モデルは次を使用しません： `temperature`"** 。レッスン06に追加し、
    推論モデルは次によって制御されることを説明しています： <strong>プロンプトエンジニアリングと推論制御</strong> 。次ではなく、
    サンプリングパラメーターです。一方、 `temperature`/`top_p` は非推論モデルでは引き続き有効です
    (GPT-4.x、Mistral、Llama、Phi、オープンモデル).
- **`gpt-5-mini` はファインチューニングのチュートリアルでは使用しません (レッスン18).** GPT-5がサポートするのは
  強化ファインチューニング (RFT)のみです。レッスン18の教師ありファインチューニング (SFT) の手順では、引き続き次を使用します：
  `gpt-4.1-mini`。これはSFT/DPOをサポートしています。
- **TemperatureのデモではLlamaモデルを使用します。** 引き続き次を教えるために： `temperature` (推論モデルが
  受け付けないもの)、次の `Llama-3.3-70B-Instruct` モデルをFoundry Modelsエンドポイント経由で使用します。新しい
  `AZURE_INFERENCE_CHAT_MODEL` 変数を次に追加しました： `.env.copy`。レッスン04の/06 `githubmodels` ノートブックと
  次の `06` `js-githubmodels` サンプルがこの変数を読み取り (次にフォールバック `Llama-3.3-70B-Instruct`) 、引き続き次のデモを維持します：
  `temperature`/`top_p`/`max_tokens` 。
- **JS / .NETサンプルをGPT-5向けに更新。** 次を削除しました： `temperature`/`top_p`/`max_tokens` GPT-5の
  サンプルから (`06` `recipe-app` TypeScript、 `06` `.dib` .NET。こちらでは次も引き上げています： `MaxOutputTokenCount`
  推論出力が切り詰められないようにするため)。 `06` `js-githubmodels` サンプルでは、次のtemperatureデモを維持するためにLlamaを使用するようになりました：
  。 `.dib` には、次が `Azure.AI.Inference` とLlamaモデルを組み合わせることが、次を実演する方法であると記載しています：
  次を実演： `Temperature` .NETで。
- 次はそのまま残しました： `gpt-4o-mini` / `gpt-5-mini` 引き続き正確である箇所： `tiktoken` トークンエンコーディングの
  参照、モデルカタログの提供状況リスト、レッスン02の音声モデル (`gpt-4o-transcribe`).
- レッスン20 (Mistral) およびレッスン21 (Meta) のサンプルでは次を維持しています： `temperature`/`max_tokens` 。対象が
  Mistral/Llamaモデルであり、これらのパラメーターをサポートしているためです。

## [2026-07-06] — コンテンツの最新化

2026年に向けてカリキュラムの正確性を維持するための広範な刷新：最新のAPI、現在の製品名と
モデル名、更新されたプロバイダーガイダンス、新しい開発者エクスペリエンスツール。

### 追加

- **Microsoft Agent Framework** のセクションを次のレッスンに追加： `17-ai-agents` 単一のチャットエージェント、
  ツール/関数呼び出し、Azure OpenAI (Microsoft Foundry) の構成、マルチエージェントの
  ワークフローオーケストレーションを解説 (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** オフライン / オンデバイスのプロバイダーとして文書化 (Ollamaと併記) 対象：
  `00-course-setup/03-providers.md` およびレッスン `19-slm`.
- <strong>継続的インテグレーションのワークフロー</strong>:
  - `.github/workflows/code-quality.yml` — Ruff + Black (保守対象の `shared/`
    モジュールでは必須、カリキュラムの残りでは参考情報として実行)、参考情報としてのESLintチェック、およびpytestジョブ。
  - `.github/workflows/security.yml` — CodeQL分析 (Python + JavaScript/TypeScript) および
    プルリクエストでの依存関係レビュー。
- <strong>テストスイート</strong> 配置先： `tests/` — 共通ユーティリティモジュールを対象とする41件のpytestテスト。
- **Azure OpenAI → Responses API移行スキル** 配置先：
  `.github/skills/azure-openai-to-responses/` API移行のガイドとして使用。

### 変更

- **Chat Completions API → Responses API** すべてのPythonおよびTypeScriptのチャットサンプルで移行
  (`client.responses.create(...)` → `response.output_text`)。レッスン04、06、07、11、
  15、18、およびそれぞれのREADMEを含みます。
- **GitHub Models → Microsoft Foundry Models** 本文、リンク、サンプル全体で表記を変更。GitHub Models
  は2026年7月末に提供終了となるため、サンプルは現在 Microsoft Foundry のモデルカタログを参照し、
  以下の `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` 環境変数を使用します。
- **`.env.copy`, `AGENTS.md`、プロバイダーのドキュメント** も、Azure OpenAI が現在
  Microsoft Foundry の一部であることを反映するよう更新され、既定の API バージョンも `2024-10-21`.
- **TypeScript サンプル** (レッスン06、07、08、11) 非推奨の `@azure/openai`
  ベータ SDK から `openai` パッケージへ移行しました (（チャットアプリでは Responses API を使用し、検索アプリでは
  embeddings クライアントを使用します).
- **.NET ノートブック** (`dotnet/*.dib`) を `Azure.AI.OpenAI` <strong>2.1.0</strong>に統一しました。レッスン06と07では
  を使用し、 `ChatClient` API を使用し、レッスン08では `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)、また
  レッスン09では `ImageClient` (`GenerateImage`) を使用し、 `gpt-image-1`従来の
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` に代えました。 `1.0.0-beta.9`.
- <strong>製品名の最新化</strong>：「Azure AI Studio」 / 「Azure AI Foundry」から **Microsoft Foundry**
  (レッスン14、16、17) および「Bing」から **Microsoft Copilot** (レッスン12)では、これらの名称が
  現在の製品を指していました。
- **DevContainer** (`.devcontainer/`) には Pylance、Black、Ruff、ESLint、Prettier、Copilot が標準搭載され、
  拡張機能を追加し、保存時のフォーマットを有効にして、 `ruff`, `black`, `mypy`、さらに `pytest` そのため CI の
  チェックをローカルで再現できます。
- <strong>画像生成</strong> (レッスン09) では `gpt-image-1` Azure 向けに (Azure のカタログから削除されたため
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** 完了した作業を反映するよう更新しました (API 移行、CI、
  DevContainer、テスト) および最新情報 (翻訳は次によって自動生成されます：
  Azure Co-op Translator。Assistants API は Responses API に置き換えられました).

### 修正

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` は現在、
  空白のみの入力に対して「短すぎる」というエラーを発生させず、空文字列を返すようになりました (次の
  `None` ケースと一致しています)。新しいテストスイートで確認し、テスト対象に含めました。
- **レッスン09の画像サンプル** — 実際のバグを修正： `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  および次の名前を隠していた変数 `openai` モジュール。
- **レッスン15の RAG ノートブック** — クライアントのセットアップを修復し、削除された `DataFrame.append`
  を `pd.concat`に置き換え、従来の SDK の使用方法を最新化しました。
- 非推奨または / 提供終了となったモデル名は (`gpt-3.5-turbo`, `gpt-35-turbo`) 次の名称に置き換えました： `gpt-4o-mini`
  現行のサンプルでは。レッスン18の過去のファインチューニング出力は書き換えずに保持し、注記を追加しました
  書き換えるのではなく。

### 非推奨の / 注記

- **Microsoft Foundry Models のサンプル** 次を使用するもの `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — 以下の `githubmodels-*` および `js-githubmodels` サンプルとレッスン19、20、
  および21は、Responses API を **サポートしていない Model Inference API を引き続き使用します。これらは** Responses API をサポートしていません。これらは
  意図的にその SDK を使い続けています。
- `AzureOpenAI()` 引き続き適切な場合は、意図的に保持しています (埋め込みと画像生成),
  これらのワークフローは Responses API への移行対象ではないためです。
- `text-embedding-ada-002` 事前計算済みの埋め込みインデックスが依存している参照はそのまま残しています。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->