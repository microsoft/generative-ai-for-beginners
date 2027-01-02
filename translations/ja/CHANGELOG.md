# 変更履歴

Generative AI for Beginnersカリキュラムにおける重要な変更をすべてこのファイルに記録しています。

形式は [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)に基づいています。これは
バージョン管理されたソフトウェアパッケージではなく学習カリキュラムであるため、項目は日付ごとにまとめています。

## [2026-12-04] — レッスン17のエージェント開発を刷新

### 変更点

- レッスン17の主要フレームワークをMicrosoft Agent Frameworkに変更し、従来の
  executorおよび研究プロジェクトのチュートリアルを、Foundry Models、管理されたエージェントの
  ライフサイクル、ツールの権限、可観測性、教育系スタートアップのワークフローに置き換えました。
- Entra ID、型付きツール、永続化セッションを使用する、Python 3.11以降に固定したサンプルと.NET版を追加し、共通のセットアップガイダンスと画像の代替テキストを更新しました。
  生成された翻訳と画像メタデータにワークフローでの再生成が必要であることを明記しました。
- ワークフローで再生成する項目として明示しました。
  翻訳済みファイルは変更していません。

## [2026-11-03] — 廃止されたAzure AI Inference SDKから移行

### 変更点

- ベータ版の `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDKは
  [2026-08-26に廃止されました](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  レッスン04、06、07、08、11、21のMicrosoft Foundry Modelsサンプルは (`githubmodels-*` および
  `js-githubmodels`) 現在は安定版の `openai` Foundryエンドポイント向けSDKを使用します。 `/openai/v1/` エンドポイント:
  `client.responses.create()` 向け `gpt-5-mini`および `client.chat.completions.create()` 向けの
  Llama `temperature` デモとレッスン21のLlamaモデル。レッスン11のJSツール呼び出しサンプルは現在、
  Responses API `function_call` / `function_call_output` 項目を使用します。
- `AZURE_INFERENCE_ENDPOINT` がFoundryリソースのベースURLになりました
  (`https://<resource-name>.services.ai.azure.com`、 `/models` サフィックスは不要です)。サンプルでは追加します `/openai/v1/`.
- 削除しました `azure-ai-inference` から `requirements.txt`, `pyproject.toml`および開発コンテナーの
  環境、さらに `@azure-rest/ai-inference` / `@azure/core-auth` ルートおよび
  `js-githubmodels` `package.json` ファイルから。Pythonの `openai` 最低バージョンを `>=1.66.0` (Responses API).

## [2026-07-16] — コンテンツの検証とレッスン09の画像アセット

### 変更点

- **レッスン10の (ローコードAIアプリ):** で、廃止された2つの `docs.microsoft.com/powerapps/...` Dataverse
  リンクを現在の `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (有効性を確認済みのリンクに).
- **レッスン17の (AIエージェント):** 古くなったモデル例と (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) Agent Frameworkサンプルのプレースホルダーのデプロイ名を更新しました
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **ルートに `README.md`:** 不足していた `?WT.mc_id=academic-105485-koreyst` 追跡IDを
  *Microsoft for Startups* リンクに追加しました。
- **レッスン09の画像アセットを** 次のモデルで再生成しました: `gpt-image` モデル: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`、および
  `images/startup.png` (編集例の編集前/編集後の画像は実際の
  `client.images.edit` 呼び出しと生成したマスクを使って作成しました).

### 検証

- レッスン01、03、05、12、14、16のREADMEを監査しました。すべて最新です (正しいMicrosoft Foundryの
  名称とリンクを使用しています)。変更は不要です。
- リポジトリ内のMarkdownファイル41件すべてに対して完全な検証を実行しました (翻訳は除外) 対象は
  廃止されたドキュメントパス、 `/en-us/` Microsoftのロケール、古い製品名や/モデル名、不足している追跡
  ID、壊れた相対リンク、/画像です。唯一の *Microsoft for Startupsの* 追跡IDの不足は
  対応が必要でした。それ以外の指摘はすべて誤検知と確認しました (自動生成された翻訳リンク、
  コメントアウトされたプレースホルダー、サードパーティの `/en/` 構造用URLなどです).

## [2026-07-15] — レッスン09 (画像アプリケーション) GPT Imageモデル向けに書き換え

### 変更点

- **レッスン09「画像生成アプリケーションの構築」を、"** 現在の **`gpt-image`**
  モデルファミリーを中心に (既定として **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` 一般提供も開始された)内容に書き換え、
  従来のDALL·E 2/および3の内容を置き換えました。主な修正点:
  - `gpt-image` モデルは画像を **base64形式で返し、 (`b64_json`)**, URLではありません。すべてのサンプルを更新し、
    `base64.b64decode(...)` 画像をダウンロードする代わりに `url` を使用するようにしました。 `requests`.
  - 画像APIのバージョンを次に更新しました: `2025-04-01-preview`.
  - 架空の「temperature」セクションを、 (画像モデルでは使用できないため、 `temperature`) と
    DALL·E-2専用の画像 <strong>バリエーション</strong> の内容を、 <strong>画像編集</strong> (マスク/インペインティング) セクションに置き換えました。
  - 更新しました `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`、両方の
    課題用ノートブック (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)、および.NETの `.dib` ノートブック。

### 削除

- 古くなった `python/aoai-app-variation.py` および `python/oai-app-variation.py` サンプルを削除しました
  (`images.create_variation` はDALL·E-2専用であり、サポートされていません `gpt-image`).
- 削除した温度比較セクションに関連する孤立した画像アセット4件を削除しました
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- 不要な `requests` 依存関係を、レッスンのPythonサンプルとrequirementsから削除しました。

### 検証

- デプロイ済みの `aoai-app.py` モデルに対してエンドツーエンドで実行し、base64の `gpt-image-1.5` デコードと
  保存のフローでPNGが生成されることを確認しました。ノートブックが有効なJSONであることも確認しました。/を確認しました。

## [2026-07-14] — 既定モデルの更新と推論モデルに関するガイダンス

### 変更点

- **既定のチャットモデルを `gpt-4o-mini` → `gpt-5-mini`** カリキュラム内の実行可能なサンプル全体で変更し、
  ドキュメントと設定も更新しました。モデルのライフサイクル状況を踏まえた変更です。Microsoft Foundryでは、
  `gpt-4o-mini` (は2026-10-01に廃止され、) ファミリー全体も `gpt-4.1` ファミリー (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`は2026-10-14に廃止されます) が、 **非推奨となる一方で、**, は **GPT-5ファミリー
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) は一般提供されています** (は2027-02-06に廃止されます)。次を更新しました:
  - `.env.copy`, `00-course-setup/03-providers.md` (推奨デプロイと `az cognitiveservices`
    デプロイコマンド)、およびレッスン04、06、07、15のREADME。
  - レッスン06のPythonサンプル (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) とレッスン08のスクリプト。
  - TypeScriptと / レッスン06、07、11のJavaScriptサンプル、および `.dib` .NETノートブックの
    レッスン06と07。
  - レッスン04、06、07、11の課題用ノートブック (のコードセル)に加えて、 `shared/python/api_utils.py`
    docstringの例。
- **推論モデルのパラメーターに関するガイダンス (新しい).** `gpt-5-mini` は <em>推論</em> モデルであり、 <strong>には対応して</strong>
  いません `temperature`/`top_p`。また、 `max_completion_tokens` (チャット補完ではなく) /
  `max_output_tokens` (Responses APIを) 使用します。 `max_tokens`そのため、次のようにしました:
  - から削除しました `temperature`/`top_p`/`max_tokens` 現在は既定で次を使用するサンプルから `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`レッスン15のRAG README).
  - 次の **"推論モデルでは `temperature`"** を使用しないという注意書きをレッスン06に追加し、
    推論モデルは次を使って調整すること、 <strong>プロンプトエンジニアリングと推論制御</strong> であり、
    サンプリングの調整機能ではないことを説明しました。一方、 `temperature`/`top_p` は非推論モデルで引き続き有効です
    (GPT-4.x、Mistral、Llama、Phi、オープンモデル).
- **`gpt-5-mini` ファインチューニングのチュートリアルでは使用しません (レッスン18では).** GPT-5がサポートするのは
  強化学習ファインチューニング (RFT)のみです。レッスン18の教師ありファインチューニング (SFT) の手順では、引き続き
  `gpt-4.1-mini`SFTをサポートする/DPOを使用します。
- **temperatureのデモではLlamaモデルを使用します.** 推論モデルが `temperature` (どのようなものを
  拒否するかを教えるため、)Foundry Modelsエンドポイント経由で `Llama-3.3-70B-Instruct` モデルを使用します。新しい
  `AZURE_INFERENCE_CHAT_MODEL` 変数を次に追加しました `.env.copy`。レッスン04の/06 `githubmodels` ノートブックと
  の `06` `js-githubmodels` サンプルで読み取るようにし、 (にフォールバックして、 `Llama-3.3-70B-Instruct`) デモを維持しています。
  `temperature`/`top_p`/`max_tokens` を維持しています。
- **JS / および.NETのサンプルをGPT-5向けに更新.** GPT-5のサンプルから `temperature`/`top_p`/`max_tokens` 削除しました
  サンプルでは (`06` `recipe-app` TypeScriptと `06` `.dib` .NETでも同様に変更し、 `MaxOutputTokenCount`
  推論の出力が途中で切れないようにしました)。 `06` `js-githubmodels` サンプルでは、
  temperatureのデモを維持するためLlamaを使用します。 `.dib` では次のように説明しています。 `Azure.AI.Inference` + Llamaモデルが、
  を.NETで実演する方法です。 `Temperature` を.NETで実演する方法です。
- 正確さが保たれている箇所は `gpt-4o-mini` / `gpt-5-mini` そのまま残しました: `tiktoken` トークンエンコーディングの
  参照、モデルカタログの利用可能モデル一覧、レッスン02の音声モデル。 (`gpt-4o-transcribe`).
- レッスン20の (Mistral) および21の (Meta) サンプルは `temperature`/`max_tokens` 引き続き使用します。対象が
  Mistral/と、これらのパラメーターをサポートするLlamaモデルだからです。

## [2026-07-06] — コンテンツの大規模刷新

2026年に向けてカリキュラムの正確さを保つため、幅広く刷新しました。最新のAPI、現在の製品名と
モデル名、更新されたプロバイダーのガイダンス、新しい開発者向けツールを反映しています。

### 追加

- **Microsoft Agent Frameworkの** セクションをレッスンに追加しました。内容は `17-ai-agents` 単一のチャットエージェント、
  ツール、/関数呼び出し、Azure OpenAI、 (Microsoft Foundryの) 設定、およびマルチエージェントの
  ワークフローオーケストレーションです。 (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Localを** オフラインの / デバイス上プロバイダーとして (Ollamaと並べて) に記載しました
  `00-course-setup/03-providers.md` およびレッスン `19-slm`.
- <strong>継続的インテグレーションのワークフロー</strong>:
  - `.github/workflows/code-quality.yml` — RuffとBlackを (保守対象の `shared/`
    モジュールでは必須とし、カリキュラムのその他の部分では推奨に設定しました)。さらに、推奨設定のESLintチェックとpytestジョブを追加しました。
  - `.github/workflows/security.yml` — CodeQL解析 (PythonとJavaScript/TypeScript) および
    プルリクエストの依存関係レビュー。
- <strong>テストスイート</strong> を使用した `tests/` — 共通ユーティリティモジュールを対象とするpytestテスト41件。
- **Azure OpenAIからResponses APIへの移行スキルを** に追加し、
  `.github/skills/azure-openai-to-responses/` API移行のガイドとして使用しました。

### 変更点

- **Chat Completions APIからResponses APIへの移行を** PythonおよびTypeScriptのすべてのチャットサンプルに適用しました
  (`client.responses.create(...)` → `response.output_text`)。レッスン04、06、07、11、
  15、18と、それぞれのREADMEも対象です。
- **GitHub Models → Microsoft Foundry Models** 本文、リンク、サンプル全体で。GitHub Models
  2026年7月末に提供終了となるため、サンプルは現在 Microsoft Foundry のモデルカタログを参照し、
  以下の `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` 環境変数を使用します。
- **`.env.copy`, `AGENTS.md`、およびプロバイダーのドキュメント** Azure OpenAI が Microsoft Foundry の一部になったことを反映して更新され、既定の API バージョンが
  引き上げられた `2024-10-21`.
- **TypeScript サンプル** (レッスン06、07、08、11) 非推奨のものから移行 `@azure/openai`
  ベータ SDK から `openai` パッケージへ (チャットアプリでは Responses API を使用し、検索アプリでは
  embeddings client).
- **..NET ノートブック** (`dotnet/*.dib`) を標準化 `Azure.AI.OpenAI` **2.1.0**: レッスン06と07
  は次を使用し、 `ChatClient` API `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)を使用し、
  レッスン09では `ImageClient` (`GenerateImage`) を使用して `gpt-image-1`従来の
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` を置き換えます。 `1.0.0-beta.9`.
- <strong>製品名の最新化</strong>: "Azure AI Studio」 / 「Azure AI Foundry」→ **Microsoft Foundry**
  (レッスン14、16、17) および「Bing」→ **Microsoft Copilot** (レッスン12)はいずれも
  現在の製品を指すようにしました。
- **DevContainer** (`.devcontainer/`) に Pylance、Black、Ruff、ESLint、Prettier、Copilot が含まれるようになりました
  拡張機能を有効にし、 `ruff`, `black`, `mypy`もインストールするようにしました。 `pytest` これにより CI
  チェックをローカルで再現できます。
- <strong>画像生成</strong> (レッスン09) 推奨 `gpt-image-1` Azure 向けに (Azure カタログから削除された
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** 完了した作業を反映するよう更新 (API 移行、CI、
  DevContainer、テスト) および最新情報 (翻訳は次によって自動的に生成されます：
  Azure Co-op Translator。Assistants API は Responses API に置き換えられました).

### 修正

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` 現在は
  空白のみの入力に対して「短すぎる」というエラーを発生させる代わりに、空文字列を返します (次のケースと一致しており、
  `None` ケース)です。新しいテストスイートで検出され、テスト対象になりました。
- **レッスン09の画像サンプル** — 実際の不具合を修正： `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  および次の変数をシャドーイングしていた変数： `openai` モジュール。
- **レッスン15の RAG ノートブック** クライアントのセットアップを修正し、削除された `DataFrame.append`
  を `pd.concat`に置き換え、従来の SDK の使用方法を最新化しました。
- 非推奨の / 廃止されたモデル名 (`gpt-3.5-turbo`, `gpt-35-turbo`) を次のものに置き換え `gpt-4o-mini`
  アクティブなサンプルで使用しています。レッスン18の過去のファインチューニング出力はそのまま残し、注釈を付けました
  書き換えは行っていません。

### 非推奨 / に関する注意事項

- **Microsoft Foundry Models のサンプル** 次の `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK を使用するもの — (`client.complete()`) および `githubmodels-*` サンプルとレッスン19、20、 `js-githubmodels` 21 — は引き続き Model Inference API を使用しており、この API は
  対応していません **。** Responses API をサポートしていません。これらは
  意図的にその SDK を引き続き使用しています。
- `AzureOpenAI()` 引き続き適切な場合は、意図的に保持しています (embeddings と画像生成),
  これらのワークフローは Responses API への移行対象ではないためです。
- `text-embedding-ada-002` 事前計算済みの埋め込みインデックスが依存している箇所では、参照を維持しています。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->