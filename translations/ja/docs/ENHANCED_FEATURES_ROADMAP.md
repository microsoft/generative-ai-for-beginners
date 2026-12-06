# 機能強化と改善のロードマップ

このドキュメントでは、包括的なコードレビューと業界のベストプラクティスの分析に基づき、Generative AI for Beginnersカリキュラムで推奨される機能強化と改善について説明します。

## 概要

コードベースをセキュリティ、コード品質、教育効果の観点から分析しました。このドキュメントでは、早急に対応すべき修正、短期的な改善、将来的な機能強化を提案します。

---

## 1. セキュリティの強化 (優先度: 緊急)

### 1.1 早急に対応する修正 (完了)

| 問題 | 影響を受けるファイル | ステータス |
|-------|----------------|--------|
| ハードコードされたSECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | 修正済み |
| 環境変数の検証不足 | 複数のJS/TSファイル | 修正済み |
| 安全でない関数呼び出し | `11-integrating-with-function-calling/js-githubmodels/app.js` | 修正済み |
| ファイルハンドルのリーク | `08-building-search-applications/scripts/` | 修正済み |
| リクエストタイムアウトの未設定 | `09-building-image-applications/python/` | 修正済み |

### 1.2 推奨する追加のセキュリティ機能

1. <strong>レート制限の例</strong>
   - API呼び出しにレート制限を実装するサンプルコードを追加する
   - 指数バックオフのパターンを紹介する

2. **APIキーのローテーション**
   - APIキーをローテーションする際のベストプラクティスに関するドキュメントを追加する
   - Azure Key Vaultなどのサービスを使用する例を含める

3. <strong>コンテンツセーフティの統合</strong>
   - Azure Content Safety APIを使用する例を追加する
   - 入力/出力のモデレーションパターンを紹介する

---

## 2. コード品質の改善

### 2.1 追加された構成ファイル

| ファイル | 目的 |
|------|---------|
| `.eslintrc.json` | JavaScript/TypeScriptのLintルール |
| `.prettierrc` | コードフォーマットの標準 |
| `pyproject.toml` | Pythonツールの構成 (Black、Ruff、mypy) |

### 2.2 作成した共有ユーティリティ

新しい `shared/python/` モジュールに含まれる機能:
- `env_utils.py` - 環境変数の処理
- `input_validation.py` - 入力の検証とサニタイズ
- `api_utils.py` - 安全なAPIリクエスト用ラッパー

### 2.3 推奨するコードの改善

1. <strong>型ヒントの適用範囲</strong>
   - すべてのPythonファイルに型ヒントを追加する
   - すべてのTSプロジェクトでTypeScriptの厳格モードを有効にする

2. <strong>ドキュメントの標準</strong>
   - すべてのPython関数にdocstringを追加する
   - すべてのJavaScript/TypeScript関数にJSDocコメントを追加する

3. <strong>テストフレームワーク</strong>
   - pytestの構成とテスト例を追加する _(完了: pytestの構成は `pyproject.toml`にあり、共有ユーティリティのテスト例は [`tests/`](../../../tests) CIで実行されます)_
   - JavaScript用のJest構成を追加する/TypeScript

---

## 3. 教育内容の強化

### 3.1 新しいレッスントピック

1. **AIアプリケーションのセキュリティ** (レッスン22の案)
   - プロンプトインジェクション攻撃とその防御
   - APIキーの管理
   - コンテンツモデレーション
   - レート制限と不正利用の防止

2. <strong>本番環境へのデプロイ</strong> (レッスン23の案)
   - Dockerによるコンテナ化
   - CI/CDパイプライン
   - 監視とログ記録
   - コスト管理

3. **高度なRAG技術** (レッスン24の案)
   - ハイブリッド検索 (キーワード検索 + セマンティック検索)
   - 再ランキングの手法
   - マルチモーダルRAG
   - 評価指標

### 3.2 既存レッスンの改善

| レッスン | 推奨する改善 |
|--------|------------------------|
| 06 - テキスト生成 | ストリーミング応答の例を追加する |
| 07 - チャットアプリケーション | 会話メモリのパターンを追加する |
| 08 - 検索アプリケーション | ベクトルデータベースの比較を追加する |
| 09 - 画像生成 | 画像編集の/バリエーションの例を追加する |
| 11 - 関数呼び出し | 並列関数呼び出しを追加する |
| 15 - RAG | チャンク分割戦略の比較を追加する |
| 17 - AIエージェント | マルチエージェントのオーケストレーションを追加する |

---

## 4. APIの最新化

### 4.1 非推奨APIパターン (移行完了)

すべてのPythonおよびTypeScriptの <strong>チャット</strong> サンプルをChat Completions APIから **Responses APIに移行しました** (`client.responses.create(...)` → `response.output_text`).

| 旧パターン | 新パターン | ステータス |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (チャット) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | 完了 |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | 完了 |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` パッケージ `client.responses.create()` → `response.output_text` | 完了 |
| `df.append()` (pandas) | `pd.concat()` | 完了 |

> **注:** ベータ版 `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) は2026-08-26に廃止されました。Microsoft Foundry Modelsのサンプルでは、Foundry `openai` エンドポイントに対してSDKを使用するようになりました。 `/openai/v1/` エンドポイント: `client.responses.create()` 次のようなOpenAIモデルの場合 `gpt-5-mini`、また、 `client.chat.completions.create()` 次のようなOpenAI以外のモデルの場合 (例: Llama) および `temperature` デモ。 `AzureOpenAI()` 引き続き有効な場合は、意図的にそのまま残しています (埋め込みと画像生成).

### 4.2 デモで紹介する新しいAPI機能

1. <strong>構造化出力</strong> (OpenAI)
   - JSONモード
   - 厳格なスキーマを使用した関数呼び出し

2. <strong>ビジョン機能</strong>
   - GPT-4oによる画像分析 (ビジョン)
   - マルチモーダルプロンプト

3. **Responses APIの組み込みツール** (従来のAssistants APIに代わるもの)
   - コードインタープリター
   - ファイル検索
   - ウェブ検索とカスタムツール

---

## 5. インフラストラクチャの改善

### 5.1 CI/CDの強化

次の場所に実装済み [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): PythonのLint/フォーマット (Ruff + Black) は <strong>必須として適用されます</strong> 保守対象の `shared/` ユーティリティモジュールに対して実行され、 <strong>参考情報として</strong> カリキュラムの他の部分にも適用されます。また、JavaScript/TypeScriptには参考用のESLintチェックも適用されます。基準の例は次のとおりです:

```yaml
# .github/workflows/code-quality.yml
name: Code Quality

on: [push, pull_request]

jobs:
  python-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.10'
      - run: pip install ruff black mypy
      - run: ruff check .
      - run: black --check .

  js-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npx eslint .
```

### 5.2 セキュリティスキャン

次の場所に実装済み [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): PythonとJavaScriptのCodeQL分析/TypeScript (プッシュ、プルリクエスト、および週次スケジュールで実行) さらに、プルリクエストでは依存関係のレビューも行います。基準の例は次のとおりです:

```yaml
# .github/workflows/security.yml
name: Security Scan

on: [push, pull_request]

jobs:
  codeql:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with:
          languages: javascript, python
      - uses: github/codeql-action/analyze@v3

  dependency-review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/dependency-review-action@v4
```

---

## 6. 開発者エクスペリエンスの改善

### 6.1 DevContainerの強化

次の場所に実装済み [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) および [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): コンテナーにはPylance、Blackフォーマッター、Ruff、ESLint、Prettier、Copilot拡張機能が含まれています。また、リポジトリのBlack/Prettier設定に基づく保存時フォーマットが有効になり、開発ツールもインストールされます (`ruff`, `black`, `mypy`, `pytest`) これにより、 [コード品質ワークフロー](../../../.github/workflows/code-quality.yml) をローカルで再現できます。 `mcr.microsoft.com/devcontainers/universal` ベースイメージにはPythonとNodeがすでに含まれているため、追加機能は不要です。基準の例は次のとおりです:

```json
{
  "name": "Generative AI for Beginners",
  "image": "mcr.microsoft.com/devcontainers/universal:2",
  "features": {
    "ghcr.io/devcontainers/features/python:1": {
      "version": "3.11"
    },
    "ghcr.io/devcontainers/features/node:1": {
      "version": "20"
    }
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.vscode-pylance",
        "ms-toolsai.jupyter",
        "dbaeumer.vscode-eslint",
        "esbenp.prettier-vscode",
        "github.copilot"
      ],
      "settings": {
        "python.formatting.provider": "black",
        "editor.formatOnSave": true
      }
    }
  },
  "postCreateCommand": "pip install -e .[dev] && npm install"
}
```

### 6.2 インタラクティブなプレイグラウンド

追加を検討する項目:
- APIキーを事前入力したJupyterノートブック (環境変数経由)
- Gradio/視覚的に学べるStreamlitデモ
- 知識評価用のインタラクティブなクイズ

---

## 7. 多言語サポート

### 7.1 現在の言語カバレッジ

| テクノロジー | 対象レッスン | ステータス |
|------------|-----------------|--------|
| Python | すべて | 完了 |
| TypeScript | 06-09, 11 | 一部 |
| JavaScript | 06-08, 11 | 一部 |
| .NET/C# | 一部 | 一部 |

### 7.2 推奨する追加

1. **Go** - AI分野で成長中/MLツール
2. **Rust** - 高いパフォーマンスが求められるアプリケーション
3. **Java/Kotlin** - エンタープライズアプリケーション

---

## 8. パフォーマンスの最適化

### 8.1 コードレベルの最適化

1. **非同期/Awaitパターン**
   - バッチ処理の非同期処理例を追加する
   - 並行API呼び出しを紹介する

2. <strong>キャッシュ戦略</strong>
   - 埋め込みのキャッシュ例を追加する
   - 応答キャッシュのパターンを紹介する

3. <strong>トークンの最適化</strong>
   - tiktokenの使用例を追加する
   - プロンプト圧縮の手法を紹介する

### 8.2 コスト最適化の例

次の内容を示す例を追加する:
- タスクの複雑さに基づくモデル選択
- トークン効率を高めるプロンプトエンジニアリング
- 一括処理向けのバッチ処理

---

## 9. アクセシビリティと国際化

### 9.1 現在の翻訳状況

すべての翻訳は <strong>完了しており</strong> 次のツールによって自動生成されています: [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst)。このツールはカリキュラムの50以上の言語版を作成し、英語の原文との同期を保ちます。翻訳コンテンツは `translations/` に、ローカライズされた画像は `translated_images/`にあります。利用可能な言語の一覧は、リポジトリのREADMEの冒頭に掲載されています。

| 項目 | ステータス |
|--------|--------|
| 翻訳のカバレッジ | 完了 — 50以上の言語、すべてのレッスン |
| 翻訳方法 | 自動化（ [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| 英語の原文との同期 | はい — 自動的に再生成 |

### 9.2 アクセシビリティの改善

1. すべての画像に代替テキストを追加する
2. コードサンプルに適切な構文強調表示を適用する
3. すべての動画コンテンツに文字起こしを追加する
4. 色のコントラストがWCAGガイドラインを満たすようにする

---

## 10. 実装の優先順位

### フェーズ1: 直ちに実施 (第1～2週)
- [x] 重大なセキュリティ問題を修正する
- [x] コード品質の構成を追加する
- [x] 共有ユーティリティを作成する
- [x] セキュリティガイドラインを文書化する

### フェーズ2: 短期 (第3～4週)
- [x] 非推奨のAPIパターンを更新する (Chat Completions → Responses API、Python + TypeScript)
- [ ] すべてのPythonファイルに型ヒントを追加する (保守対象の `shared/` モジュールでは完了済み。レッスンのサンプルはシンプルなままにする)
- [x] CI/コード品質のCDワークフローを追加する
- [x] セキュリティスキャンのワークフローを作成する

### フェーズ3: 中期 (2～3か月目)
- [ ] 新しいセキュリティレッスンを追加する
- [ ] 本番環境へのデプロイに関するレッスンを追加する
- [x] DevContainerの設定を改善する
- [ ] インタラクティブなデモを追加する

### フェーズ4: 長期 (4か月目以降)
- [ ] 高度なRAGのレッスンを追加する
- [ ] 対応言語を拡充する
- [ ] 包括的なテストスイートを追加する
- [ ] 認定プログラムを作成する

---

## 結論

このロードマップでは、Generative AI for Beginnersカリキュラムを改善するための体系的な取り組みを示しています。セキュリティ上の懸念に対処し、APIを最新化して教育コンテンツを追加することで、実社会でのAIアプリケーション開発に向けて、受講者をより効果的に準備させることができます。

質問や貢献がある場合は、GitHubリポジトリでIssueを作成してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->