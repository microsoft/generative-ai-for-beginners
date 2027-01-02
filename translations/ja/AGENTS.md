# AGENTS.md

## プロジェクト概要

このリポジトリには、生成AIの基礎とアプリケーション開発を教える全21レッスンの包括的なカリキュラムが含まれています。このコースは初心者向けに設計されており、基本概念から本番環境に対応したアプリケーションの構築までを網羅しています。

**主要なテクノロジー:**
- Python 3.12以降 (Python 3.14.11を推奨) 次のライブラリを使用： `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/Node.jsとライブラリを使用したJavaScript： `openai` (Azure OpenAIとMicrosoft Foundry Models（どちらも次の `/openai/v1/` エンドポイント経由）)
- ベータ版の `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDKは2026-08-26に廃止されました。使用せず、代わりに次の `openai` Foundry `/openai/v1/` エンドポイントに対してSDKを使用してください
- Azure OpenAI Service、OpenAI API、Microsoft Foundry Models (GitHub Modelsは2026年7月末に廃止されました)
- 対話型学習用のJupyter Notebooks
- 一貫した開発環境を実現するDev Containers

**リポジトリの構成:**
- 番号付きの21個のレッスンディレクトリ (00-21) README、コード例、課題を含む
- 複数の実装：Python、TypeScript、場合によっては.NETの例
- 40以上の言語版を含むTranslationsディレクトリ
- 一元管理された設定（ `.env` ファイル） (テンプレートとして `.env.copy` 使用)

## セットアップコマンド

### リポジトリの初期セットアップ

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python環境のセットアップ

新しい環境にはPython 3.14.11を使用してください。サポート対象の最低バージョンはPython 3.12です。
独自のrequirementsファイルがあるレッスンには、個別の環境を作成してください。

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/TypeScriptのセットアップ

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Dev Containerのセットアップ (推奨)

このリポジトリには、GitHub CodespacesまたはVS Code Dev Containers用の `.devcontainer` 設定が含まれています：

1. GitHub Codespaces、またはDev Containers拡張機能を使ってVS Codeでリポジトリを開く
2. Dev Containerが自動的に次の処理を行います：
   - からPython依存関係をインストール `requirements.txt`
   - 作成後スクリプトを実行 (`.devcontainer/post-create.sh`)
   - Jupyterカーネルをセットアップ

## 開発ワークフロー

### 環境変数

APIアクセスが必要なすべてのレッスンでは、次の場所で定義された環境変数を使用します `.env`:

- `OPENAI_API_KEY` OpenAI API用
- `OPENAI_IMAGE_MODEL` 必要に応じてOpenAI画像スナップショットを直接指定するオーバーライド (既定値： `gpt-image-2.5-flare-2026-09-08`。ライフサイクル上のゲートは引き続きオープン)
- `AZURE_OPENAI_API_KEY` Microsoft Foundry上のAzure OpenAI用 (Azure OpenAI Serviceは現在、Microsoft Foundryの一部です： https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` Azure OpenAIエンドポイントURL (Foundryリソースのエンドポイント)
- `AZURE_OPENAI_DEPLOYMENT` テキストモデルのデプロイ名 (コースでの候補： `gpt-6-luna`、Azureバージョン `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` 埋め込みモデルのデプロイ名 (コースの既定値： `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` レッスン09用の独立した画像デプロイ。テキスト用デプロイは使用しないでください
- `AZURE_OPENAI_API_VERSION` APIバージョン (既定値： `2024-10-21`)
- `HUGGING_FACE_API_KEY` Hugging Faceモデル用
- `AZURE_INFERENCE_ENDPOINT` Microsoft FoundryリソースのベースURL (例： `https://<resource-name>.services.ai.azure.com`なし `/models` サフィックス) 複数プロバイダー対応のモデルカタログ用。サンプルでは `/openai/v1/` を追加して `openai` SDKを使用
- `AZURE_INFERENCE_CREDENTIAL` Microsoft Foundry Models APIキー (廃止されたものの代わりに使用 `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` 単独のLesson 06 Pythonレシピサンプルのみ： `key` (既定値) または `entra` Azure CLIの資格情報を使用。その他のキー認証サンプルでは、このスイッチを読み取りません。
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` 単独のLesson 06レシピで使用するデプロイと `temperature` 推論機能を無効にした例
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` Lesson 20で文書とクエリの両方の埋め込みに使用するデプロイ

### モデルに関する規約 (重要)

- **非推奨化と廃止は個別に確認する.** レビューの日付は **2026-12-11** を対象としています **2027-06-11**. プロバイダー、ホスティング経路、正確なバージョン、デプロイの種類、ライフサイクル段階、日付を記録してください。GAの表示や日付がないことは、サポートを保証するものではありません。詳しくは [プロバイダーのライフサイクルチェックリスト](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **テキスト移行の候補は `gpt-6-luna`**, Responses APIを使用します。AzureでのGA提供開始日は確認済みで、 `2026-09-22` に始まり、通常の12か月ポリシーを適用すると、ポリシーに基づく非推奨化の境界は `2027-09-22`となります。予定されている廃止日は別途 `2028-03-11`です。これはレビュー期間の根拠であり、ライブ環境での演習完了を意味するものではありません。バージョン文字列だけから日付を推測しないでください。埋め込みバージョン1の廃止日は、期間中に新しいサブスクリプションで利用可能であることを示すものではありません。OpenAI APIには別個のライフサイクルがあります。
- **サンプリングのサポートはモデルごとに異なる.** Lesson 04と/06の演習では `gpt-6-luna` Chat Completions経由で使用し、 `reasoning_effort="none"`, `temperature`/`top_p` および `max_completion_tokens`を使用します。 `max_tokens` を送信したり、他の推論モデルがこれらの設定を受け付けると想定したりしないでください。
- **少ない出力トークン上限でも使えるようにする.** トークン上限の厳しい単純なテキスト演習では、推論を無効にします (`reasoning={"effort": "none"}` Responsesでは)。推論が必要な演習では、表示される出力だけでなく推論トークンも考慮して予算を確保してください。関数の結果を返す際は、すべての応答出力項目を保持してください。
- **実施できない学習目標を維持する.** Lesson 18のSFT演習と、Lesson 20、/21のMistral、/Metaの生成演習は、レビュー期間中は引き続き実施不可です。推論サポートやRFTはSFTの代わりにはなりません。また、別の提供元のモデルは同等のMistral/Meta演習の代わりにはなりません。Lesson 20では、すべての文書/クエリベクトルとFAISSインデックスを同じ埋め込みデプロイで再生成します。
- **画像には個別のデプロイとAPIを使用する.** Lesson 09の候補となるPython、/TypeScriptの移行では `gpt-image-2.5-flare` v1 Images APIを使い、品質をmedium、出力をPNGの/base64形式とします。日付指定のAPIバージョンや従来の `response_format`は使用しません。正確なライフサイクルと実画像での検証は引き続き未解決です。.NETの経路は検証されていません。
- **Foundry Localはクラウドエンドポイントとそのまま置き換えられるものではない.** 確認済みのCLI 0.14.0によるテキスト診断では `/v1/chat/completions`を使用し、クラウドの `/openai/v1/responses`は使用しません。プレビューのサポート期間は未解決です。キャッシュされたPhiのテキスト応答は、埋め込み、画像、ホスト型エージェント、SFT、Mistral、Metaの検証にはなりません。ダウンロード済みの重みにAzureホスト版の廃止日を適用しないでください。
- **ローカル診断の範囲を限定する.** `19-slm/python/foundrylocal-chat.py` 既存サーバーの動的ポートとキャッシュ済みモデルIDを検出します。サーバーの起動やモデルのダウンロードは行いません。Codespaceやコンテナのループバックインターフェイスではなく、ネイティブホストを使用してください。

### Pythonの例を実行する

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### TypeScriptの例を実行する

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Jupyter Notebooksを実行する

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### レッスンの種類ごとの進め方

- **"「学ぶ」レッスン**: README.mdのドキュメントと概念の理解に重点を置く
- **"「構築する」レッスン**: PythonとTypeScriptの動作するコード例を含める
- 各レッスンには、理論、コードの解説、動画コンテンツへのリンクを含むREADME.mdがあります

## コードスタイルガイドライン

### Python

- を使用 `python-dotenv` して環境変数を管理
- をインポート `openai` してAPIを操作
- を使用 `pylint` してリント (簡潔さのために `# pylint: disable=all` を使用する例もあります)
- PEP 8の命名規則に従う
- API資格情報は `.env` ファイルに保存し、コードには絶対に記述しない

### TypeScript

- を使用 `dotenv` して環境変数を管理
- 各アプリのTypeScript設定は `tsconfig.json` に記述
- を使用 `openai` してAzure OpenAIとMicrosoft Foundry Modelsを利用 (クライアントの接続先を `/openai/v1/` エンドポイントに設定)を呼び出す `client.responses.create` を使用するテキストおよび関数呼び出しのサンプルでは `gpt-6-luna`を使用。 `client.chat.completions.create` プロバイダー固有のモデルと、温度を明示的に設定するデモでは
- を使用 `nodemon` して自動リロードで開発
- 実行前にビルド： `npm run build` 次に `npm start`

### 一般的な規約

- コード例はシンプルで教育的なものにする
- 重要な概念を説明するコメントを含める
- 各レッスンのコードは単独で実行できるようにする
- 一貫した命名を使用： `aoai-` Azure OpenAI用のプレフィックスは `oai-` OpenAI API用は `githubmodels-` Microsoft Foundry Models用は (GitHub Models時代から引き継いだ旧プレフィックス)

## ドキュメント作成ガイドライン

### Markdownのスタイル

- 説明的なMarkdownリンクを使用し、リンクテキストは角括弧、URLは丸括弧で囲む
- 相対リンクは `./` または `../`
- MicrosoftドメインへのすべてのリンクにトラッキングIDを含める： `?WT.mc_id=academic-105485-koreyst`
- 生成された `translations/` ディレクトリ内のリンクにはトラッキングIDは不要ですが、リンク先のファイルが存在することを確認してください
- URLに特定の国向けロケールを含めない (（例： `/en-us/`)
- に画像を保存 `./images` フォルダーに、内容がわかる名前を付けて保存
- ファイル名には英字、数字、ハイフンを使用

### 翻訳のサポート

- リポジトリはGitHub Actionsによる自動化で40以上の言語に対応
- 翻訳は `translations/` ディレクトリに保存
- 一部のみの翻訳を提出しない
- 機械翻訳は受け付けません
- 翻訳済み画像は `translated_images/` ディレクトリに保存

## テストと検証

### 提出前の確認

このリポジトリではGitHub Actionsによる検証を行います。PRを提出する前に、次を確認してください：

1. **Markdownリンクを確認する**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. <strong>手動テスト</strong>:
   - Pythonの例をテストする：venvを有効にしてスクリプトを実行
   - TypeScriptの例をテストする： `npm install`, `npm run build`, `npm start`
   - 環境変数が正しく設定されていることを確認
   - コード例でAPIキーが機能することを確認

3. <strong>コード例</strong>:
   - すべてのコードがエラーなく実行できることを確認
   - 該当する場合は、Azure OpenAIとOpenAI APIの両方でテスト
   - サポート対象の場合は、Microsoft Foundry Modelsで例が動作することを確認

### 自動テスト

リポジトリのルートから共通ユーティリティのテストと科学計算サンプルの回帰チェックを実行します：

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

科学計算チェックでは、実際の数値計算ライブラリと合成された
プロバイダー応答を使ってノートブックのコードを実行します。これらは、ライブモデルの利用可否、資格情報、
サービスの動作を検証するものではありません。ライブプロバイダーのチェックは分けて実施し、シークレットをコミットしないでください。
モデルリクエストのテストでは、モックHTTPトランスポートを使って実際のPython OpenAI SDKを使用します。
リクエストのシリアライズと応答処理を検証しますが、ホストされた推論は検証しません。

## プルリクエストのガイドライン

### 提出前に

1. 該当する場合は、PythonとTypeScriptの両方でコード変更をテスト
2. Markdownの検証を実行 (PRで自動的に実行)
3. すべてのMicrosoft URLにトラッキングIDがあることを確認
4. 相対リンクが有効であることを確認
5. 画像が正しく参照されていることを確認

### PRタイトルの形式

- 説明的なタイトルを使用： `[Lesson 06] Fix Python example typo` または `Update README for lesson 08`
- 該当する場合は課題番号を記載： `Fixes #123`

### PRの説明

- 変更内容とその理由を説明
- 関連する課題へのリンクを記載
- コード変更の場合は、テストした例を明記
- 翻訳PRには、翻訳を完了するためのすべてのファイルを含める

### コントリビューションの要件

- Microsoft CLAに署名 (初回PR時に自動的に実行)
- 変更を加える前に、リポジトリを自分のアカウントにフォーク
- 論理的な変更ごとにPRを1つ作成 (関係のない修正をまとめない)
- 可能な限り、PRの範囲を絞り小さく保つ

## 一般的なワークフロー

### 新しいコード例を追加する

1. 該当するレッスンのディレクトリに移動
2. 次の場所に例を作成： `python/` または `typescript/` サブディレクトリ
3. 命名規則に従う： `{provider}-{example-name}.{py|ts|js}`
4. 実際のAPI資格情報を使ってテスト
5. 新しい環境変数があれば、レッスンのREADMEに記載

### ドキュメントを更新する

1. レッスンディレクトリのREADME.mdを編集
2. Markdownのガイドラインに従う (トラッキングID、相対リンク)
3. 翻訳の更新はGitHub Actionsで処理 (手動で編集しない)
4. すべてのリンクが有効であることを確認

### Dev Containersを使用する

1. リポジトリには `.devcontainer/devcontainer.json`
2. 作成後スクリプトがPythonの依存関係を自動的にインストール
3. PythonとJupyterの拡張機能は事前設定済み
4. 環境のベースは `mcr.microsoft.com/devcontainers/universal:2.13`で、Python機能によってPython 3.14.11が選択されています

## デプロイと公開

これは学習用リポジトリであり、デプロイプロセスはありません。カリキュラムの利用方法：

1. **GitHubリポジトリ**: コードとドキュメントに直接アクセス
2. **GitHub Codespaces**: 事前構成済みの環境ですぐに開発を始められます
3. **Microsoft Learn**: コンテンツは公式の学習プラットフォームに転載される場合があります
4. **docsify**: Markdownで構築されたドキュメントサイト (参照： `docsifytopdf.js` および `package.json`)

### ドキュメントサイトの構築

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## トラブルシューティング

### よくある問題

**Pythonのインポートエラー**:
- 仮想環境が有効になっていることを確認してください
- 実行 `pip install -r requirements.txt`
- Pythonのバージョンが3.12以降であることを確認してください (3.14.11を推奨)

**TypeScriptのビルドエラー**:
- 実行 `npm install` 該当するアプリのディレクトリで
- Node.jsのバージョンに互換性があることを確認してください
- クリア `node_modules` 必要に応じて再インストールしてください

**API認証エラー**:
- 確認してください `.env` ファイルが存在し、値が正しく設定されていることを
- APIキーが有効で、期限切れでないことを確認してください
- エンドポイントURLがご利用のリージョンに対応していることを確認してください

<strong>環境変数が見つからない</strong>:
- コピー `.env.copy` に `.env`
- 作業中のレッスンで必要な値をすべて入力してください
- 更新後にアプリケーションを再起動してください `.env`

## その他のリソース

- [コースのセットアップガイド](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [コントリビューションガイドライン](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [行動規範](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [セキュリティポリシー](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [高度なコードサンプル集](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## プロジェクト固有の注意事項

- これは <strong>教育用リポジトリ</strong> であり、本番用コードではなく学習に重点を置いています
- 例は、概念を教えることに重点を置き、意図的にシンプルにしています
- コード品質と学習しやすさのバランスを取っています
- 各レッスンは独立しており、個別に完了できます
- このリポジトリは、Azure OpenAI、OpenAI、Microsoft Foundry Models、およびFoundry LocalやOllamaなどのオフラインプロバイダーを含む、複数のAPIプロバイダーに対応しています
- コンテンツは多言語対応で、自動翻訳ワークフローを備えています
- 質問やサポートを受けられる活発なDiscordコミュニティがあります

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->