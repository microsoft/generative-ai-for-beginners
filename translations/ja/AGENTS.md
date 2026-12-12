# AGENTS.md

## プロジェクト概要

このリポジトリには、生成AIの基礎とアプリケーション開発を教える、全21レッスンの包括的なカリキュラムが含まれています。初心者向けに設計されており、基本概念から本番環境対応のアプリケーション構築までを扱います。

**主な技術:**
- Python 3.12以降 (Python 3.14.11を推奨) 使用するライブラリ: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/Node.jsとライブラリを使用したJavaScript: `openai` (Azure OpenAIとMicrosoft Foundry Modelsの両方で、次の `/openai/v1/` エンドポイントを使用)
- ベータ版 `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDKは2026年8月26日に廃止されました。使用せず、代わりに `openai` SDKをFoundryの `/openai/v1/` エンドポイントに対して使用してください
- Azure OpenAI Service、OpenAI API、Microsoft Foundry Models (GitHub Modelsは2026年7月末に廃止されました)
- 対話型学習向けのJupyter Notebooks
- 一貫した開発環境を実現するDev Containers

**リポジトリ構成:**
- 番号付きの21個のレッスンディレクトリ (00-21) README、コード例、課題を収録
- 複数の実装：Python、TypeScript、および場合によっては.NETの例
- 40以上の言語版を含むTranslationsディレクトリ
- 一元管理された設定ファイル： `.env` ファイル (テンプレートとして `.env.copy` 使用)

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

新しい環境では Python 3.14.11 を使用してください。サポートされる最小バージョンは Python 3.12 です。
独自の requirements ファイルを持つレッスン用に、別の環境を作成してください。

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

1. GitHub Codespaces、またはDev Containers拡張機能を導入したVS Codeでリポジトリを開く
2. Dev Containerは次の処理を自動的に行います：
   - からPython依存関係をインストール `requirements.txt`
   - 作成後スクリプトを実行 (`.devcontainer/post-create.sh`)
   - Jupyterカーネルをセットアップ

## 開発ワークフロー

### 環境変数

APIアクセスが必要なすべてのレッスンでは、 `.env`:

- `OPENAI_API_KEY` - OpenAI API 用
- `AZURE_OPENAI_API_KEY` - Microsoft Foundry の Azure OpenAI 用 (Azure OpenAI Service は現在 Microsoft Foundry の一部です: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI エンドポイント URL (Foundry リソースのエンドポイント)
- `AZURE_OPENAI_DEPLOYMENT` - チャット補完モデルのデプロイ名 (コースの既定値: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - 埋め込みモデルのデプロイ名 (コースの既定値: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - API バージョン (既定値: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face モデル用
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry リソースのベース URL (例: `https://<resource-name>.services.ai.azure.com`、末尾の `/models` サフィックスなし) マルチプロバイダー モデル カタログの場合。サンプルでは末尾に `/openai/v1/` を追加し、 `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API キー (廃止されたものに代わる `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - 非推論モデル (例: `Llama-3.3-70B-Instruct`) で使用される `temperature` サンプリング制御に対応していない推論モデルではなく、サンプルで使用されています

### モデルに関する規則 (重要)

- **既定のチャットモデルは `gpt-5-mini`** 現在サポートされている、非推奨ではない <strong>推論</strong> モデルです。2026年現在、温度パラメーターに対応する旧世代の「mini」モデルは (`gpt-4o-mini`, `gpt-4.1-mini`) です <em>非推奨化が進んでいる</em>, ため、カリキュラムではGPT-5ファミリーを標準として採用しています。
- **推論モデルでは `temperature` および `top_p`**, が拒否され、 `max_output_tokens` (を使用します) / `max_completion_tokens` (Responses API) Chat Completions `max_tokens`ではなく <strong>をサンプルに</strong> 追加しないでください `temperature`/`top_p`/`max_tokens` を呼び出すサンプルに `gpt-5-mini`.
- **実演するため、 `temperature`**, サンプルでは **Llama** モデルを (`Llama-3.3-70B-Instruct`) Microsoft Foundry Modelsエンドポイント経由で使用します (`AZURE_INFERENCE_CHAT_MODEL`)推論モデルはサンプリング設定ではなく、プロンプトエンジニアリングと推論制御で調整してください。
- **ファインチューニング (レッスン18)** では `gpt-4.1-mini`GPT-5がサポートするのは強化学習ファインチューニングのみです (RFT)であり、教師ありファインチューニングではありません (SFT) そこで紹介しているもの。
- レッスン20の (Mistral) とレッスン21の (Meta) では、 `temperature`/`max_tokens` を使用します。対象となるのはMistralモデルと/Llamaモデルで、どちらもこれらに対応しています。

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

### Jupyter Notebookを実行する

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### レッスンの種類別の取り組み方

- **"「Learn」レッスン**: README.mdのドキュメントと概念の理解に重点を置きます
- **"「Build」レッスン**: PythonとTypeScriptの実行可能なコード例を含みます
- 各レッスンには、理論、コードの解説、動画コンテンツへのリンクを含むREADME.mdがあります

## コードスタイルのガイドライン

### Python

- を使用 `python-dotenv` して環境変数を管理
- API操作には `openai` ライブラリをインポート
- リンティングには `pylint` を使用 (簡潔さを優先して、いくつかの例では `# pylint: disable=all` を含めています)
- PEP 8の命名規則に従う
- API認証情報は `.env` ファイルに保存し、コードには記述しない

### TypeScript

- 使用する `dotenv` 環境変数用パッケージ
- 各アプリの TypeScript 設定を `tsconfig.json` に
- 使用する `openai` Azure OpenAI と Microsoft Foundry Models の両方に対応したパッケージ (クライアントの接続先を `/openai/v1/` エンドポイントに設定する)呼び出す `client.responses.create` OpenAI モデル向けには、たとえば `gpt-5-mini`には `client.chat.completions.create` OpenAI 以外のモデル向け (例: Llama、Mistral) および `temperature` デモ
- 使用する `nodemon` 自動リロードを有効にした開発用
- 実行前にビルドする: `npm run build` 次に `npm start`

### 一般的な規則

- コード例はシンプルで学習に役立つものにする
- 重要な概念を説明するコメントを含める
- 各レッスンのコードは単独で実行できるようにする
- 一貫した命名を使用： `aoai-` Azure OpenAIには接頭辞 `oai-` OpenAI APIには `githubmodels-` Microsoft Foundry Modelsには (を使用（GitHub Models時代から引き継いだ旧接頭辞）)

## ドキュメントのガイドライン

### Markdownのスタイル

- リンクテキストを角括弧で囲み、URLを丸括弧で囲んだ、内容がわかるMarkdownリンクを使用する
- 相対リンクは次で始める必要があります `./` または `../`
- Microsoft ドメインへのすべてのリンクには、トラッキング ID を含める必要があります： `?WT.mc_id=academic-105485-koreyst`
- 生成された `translations/` ディレクトリへのリンクにはトラッキング ID は不要ですが、リンク先のファイルは引き続き存在している必要があります
- URL では国別ロケールを使用しない (使用を避ける： `/en-us/`)
- 画像は `./images` という、説明的な名前のフォルダーに保存する
- ファイル名には英字、数字、ハイフンを使用する

### ファイル名には英字、数字、ハイフンを使用

- 翻訳への対応
- リポジトリはGitHub Actionsによる自動化で40以上の言語に対応 `translations/` 翻訳は
- ディレクトリに保存
- 不完全な翻訳を提出しない
- 機械翻訳は受け付けない `translated_images/` 翻訳済み画像は

## ディレクトリに保存

### テストと検証

提出前の確認

1. **このリポジトリでは検証にGitHub Actionsを使用しています。PRを提出する前に、次を確認してください：**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Markdownリンクを確認**:
   - 手動テスト
   - Pythonの例をテスト：venvを有効にしてスクリプトを実行 `npm install`, `npm run build`, `npm start`
   - TypeScriptの例をテスト：
   - 環境変数が正しく設定されていることを確認

3. **APIキーがコード例で機能することを確認**:
   - コード例
   - すべてのコードがエラーなく実行されることを確認
   - 該当する場合はAzure OpenAIとOpenAI APIの両方でテスト

### 自動テスト

リポジトリのルートから、共有ユーティリティのテストと科学サンプルの回帰チェックを実行します:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

科学的なチェックでは、実際の数値ライブラリと合成された
プロバイダー応答を使ってノートブックのコードを実行します。ライブモデルの利用可否、認証情報、または
サービスの動作は検証しません。ライブプロバイダーのチェックは分けて行い、その秘密情報を決してコミットしないでください。

## 教育コンテンツに対するコミュニティレビュー

### プルリクエストのガイドライン

1. 提出前
2. 該当する場合はPythonとTypeScriptの両方でコード変更をテスト (Markdown検証を実行)
3. PRで自動的に実行
4. すべてのMicrosoft URLにトラッキングIDが含まれていることを確認
5. 相対リンクが有効であることを確認

### 画像が正しく参照されていることを確認

- PRタイトルの形式 `[Lesson 06] Fix Python example typo` 内容がわかるタイトルを使用： `Update README for lesson 08`
- または `Fixes #123`

### 該当する場合はイシュー番号を記載：

- PRの説明
- 変更内容とその理由を説明
- 関連するイシューへのリンクを記載
- コード変更の場合、テストした例を明記

### 翻訳PRの場合、翻訳を完成させるために必要なすべてのファイルを含める

- コントリビューションの要件 (Microsoft CLAに署名)
- 初回PR時に自動で実施
- 変更を加える前にリポジトリを自分のアカウントにフォーク (論理的に関連する変更ごとにPRを1つ作成)
- 無関係な修正をまとめない

## 可能な限り、PRの対象を絞り小規模に保つ

### 一般的なワークフロー

1. 新しいコード例を追加する
2. 該当するレッスンのディレクトリに移動 `python/` 例を `typescript/` または
3. サブディレクトリに作成 `{provider}-{example-name}.{py|ts|js}`
4. 命名規則に従う：
5. 実際のAPI認証情報を使ってテスト

### 新しい環境変数はレッスンのREADMEに記載

1. ドキュメントを更新する
2. レッスンディレクトリのREADME.mdを編集 (Markdownのガイドラインに従う)
3. トラッキングID、相対リンク (翻訳の更新はGitHub Actionsで処理されます)
4. 手動で編集しない

### すべてのリンクが有効であることをテスト

1. リポジトリには以下が含まれています `.devcontainer/devcontainer.json`
2. 作成後スクリプトがPythonの依存関係を自動的にインストールします
3. PythonおよびJupyter用の拡張機能は事前設定済みです
4. 環境は次をベースとしており `mcr.microsoft.com/devcontainers/universal:2.13`で、Python featureによってPython 3.14.11が選択されています

## PythonとJupyterの拡張機能は事前設定済み

環境のベースは

1. <strong>デプロイと公開</strong>: これは学習用リポジトリであり、デプロイプロセスはありません。カリキュラムの利用先は次のとおりです：
2. **GitHubリポジトリ**: コードとドキュメントに直接アクセス
3. **GitHub Codespaces**: 事前設定済みの環境をすぐに利用可能
4. **Microsoft Learn**: コンテンツは公式の学習プラットフォームに再掲載される場合があります (docsify `docsifytopdf.js` Markdownから構築されたドキュメントサイト `package.json`)

### 「Building Documentation Site」を参照：

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## ドキュメントサイトの構築

### トラブルシューティング

<strong>よくある問題</strong>:
- 仮想環境が有効になっていることを確認する
- 実行 `pip install -r requirements.txt`
- Pythonのバージョンが3.12以降であることを確認する (3.14.11を推奨)

**Pythonのバージョンが3.9以降であることを確認**:
- TypeScriptのビルドエラー `npm install` を実行
- 該当するアプリのディレクトリで
- Node.jsのバージョンに互換性があることを確認 `node_modules` をクリア

<strong>必要に応じて再インストール</strong>:
- API認証エラー `.env` が存在し、正しい値が設定されていることを確認
- APIキーが有効で、期限切れでないことを確認
- エンドポイントURLがリージョンに合っていることを確認

<strong>環境変数が見つからない</strong>:
- をコピー `.env.copy` して `.env`
- 作業中のレッスンで必要な値をすべて入力
- 更新後にアプリケーションを再起動 `.env`

## 追加リソース

- [コース設定ガイド](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [コントリビューションガイドライン](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [行動規範](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [セキュリティポリシー](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [高度なコードサンプル集](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## プロジェクト固有の注意事項

- これは <strong>教育用リポジトリ</strong> であり、本番コードではなく学習を目的としています
- 例は概念を教えることに重点を置き、意図的にシンプルにしています
- コード品質と学習しやすさのバランスを取っています
- 各レッスンは独立しており、単独で完了できます
- このリポジトリは複数のAPIプロバイダーに対応しています：Azure OpenAI、OpenAI、Microsoft Foundry Models、およびFoundry LocalやOllamaなどのオフラインプロバイダー
- コンテンツは多言語に対応しており、翻訳ワークフローは自動化されています
- 質問やサポートを受けられる、Discord上の活発なコミュニティ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->