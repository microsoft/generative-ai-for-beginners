# 機能強化と改善のロードマップ

このドキュメントでは、包括的なコードレビューと業界のベストプラクティスの分析に基づき、「Generative AI for Beginners」カリキュラムに推奨される機能強化と改善について説明します。

## エグゼクティブサマリー

セキュリティ、コード品質、教育効果の観点からコードベースを分析しました。このドキュメントでは、直ちに行う修正、短期的な改善、将来的な機能強化を提案します。

---

## 1. セキュリティの強化 (優先度：重大)

### 1.1 直ちに行う修正 (完了)

| 問題 | 影響を受けるファイル | ステータス |
|-------|----------------|--------|
| ハードコードされた SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | 修正済み |
| 環境変数の検証不足 | 複数のJS/TSファイル | 修正済み |
| 安全でない関数呼び出し | `11-integrating-with-function-calling/js-githubmodels/app.js` | 修正済み |
| ファイルハンドルのリーク | `08-building-search-applications/scripts/` | 修正済み |
| リクエストのタイムアウト不足 | `09-building-image-applications/python/` | 修正済み |

### 1.2 推奨する追加のセキュリティ機能

1. <strong>レート制限の例</strong>
   - API呼び出しにレート制限を実装する方法を示すサンプルコードを追加する
   - 指数バックオフのパターンを示す

2. **APIキーのローテーション**
   - APIキーのローテーションに関するベストプラクティスのドキュメントを追加する
   - Azure Key Vaultなどのサービスを使用する例を含める

3. <strong>コンテンツセーフティの統合</strong>
   - Azure Content Safety APIを使用する例を追加する
   - 入力と/出力のモデレーションパターンを示す

---

## 2. コード品質の改善

### 2.1 追加した構成ファイル

| ファイル | 目的 |
|------|---------|
| `.eslintrc.json` | JavaScript/TypeScriptのlintルール |
| `.prettierrc` | コードフォーマットの規約 |
| `pyproject.toml` | Pythonツールの構成 (Black、Ruff、mypy) |

### 2.2 作成した共通ユーティリティ

新しい `shared/python/` モジュールの内容：
- `env_utils.py` - 環境変数の処理
- `input_validation.py` - 入力の検証とサニタイズ
- `api_utils.py` - 安全なAPIリクエスト用ラッパー

### 2.3 推奨するコードの改善

1. <strong>型ヒントの適用範囲</strong>
   - すべてのPythonファイルに型ヒントを追加する
   - すべてのTSプロジェクトでTypeScriptのstrictモードを有効にする

2. <strong>ドキュメントの規約</strong>
   - すべてのPython関数にdocstringを追加する
   - すべてのJavaScript関数にJSDocコメントを追加する/TypeScript関数

3. <strong>テストフレームワーク</strong>
   - pytestの構成とサンプルテストを追加する _(完了：pytestの設定は `pyproject.toml`にあり、共通ユーティリティのサンプルテストは [`tests/`](../../../tests) CIで実行する)_
   - JavaScript用のJest構成を追加する/TypeScript

---

## 3. 教育内容の強化

### 3.1 新しいレッスンのトピック

1. **AIアプリケーションのセキュリティ** (レッスン22案)
   - プロンプトインジェクション攻撃と防御
   - APIキーの管理
   - コンテンツモデレーション
   - レート制限と不正利用の防止

2. <strong>本番環境へのデプロイ</strong> (レッスン23案)
   - Dockerによるコンテナ化
   - CI/CDパイプライン
   - 監視とログ記録
   - コスト管理

3. **高度なRAG手法** (レッスン24案)
   - ハイブリッド検索 (キーワード検索＋セマンティック検索)
   - 再ランキング手法
   - マルチモーダルRAG
   - 評価指標

### 3.2 既存レッスンの改善

| レッスン | 推奨する改善 |
|--------|------------------------|
| 06 - テキスト生成 | ストリーミング応答の例を追加する |
| 07 - チャットアプリケーション | 会話メモリのパターンを追加する |
| 08 - 検索アプリケーション | ベクトルデータベースの比較を追加する |
| 09 - 画像生成 | 画像編集と/バリエーションの例を追加する |
| 11 - 関数呼び出し | 並列関数呼び出しを追加する |
| 15 - RAG | チャンク分割手法の比較を追加する |
| 17 - AIエージェント | マルチエージェントのオーケストレーションを追加する |

---

## 4. APIの最新化

### 4.1 非推奨のAPIパターン (移行完了)

すべてのPythonおよびTypeScriptの **chat** サンプルをChat Completions APIから **Responses APIに移行しました** (`client.responses.create(...)` → `response.output_text`).

| 旧パターン | 新しいパターン | ステータス |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | 完了 |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | 完了 |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` パッケージ `client.responses.create()` → `response.output_text` | 完了 |
| `df.append()` (pandas) | `pd.concat()` | 完了 |

> **注:** ベータ版 `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) は2026-08-26に廃止されました。Microsoft Foundry Modelsのサンプルでは現在、Foundry `openai` エンドポイントに対してSDKを使用しています。 `/openai/v1/` ： `client.responses.create()` などのOpenAIモデル向けの `gpt-5-mini`および `client.chat.completions.create()` OpenAI以外のモデル向けの (Llamaなど) と `temperature` デモ。 `AzureOpenAI()` 引き続き有効な箇所では意図的にそのまま使用しています (埋め込みと画像生成).

### 4.2 デモで紹介する新しいAPI機能

1. <strong>構造化出力</strong> (OpenAI)
   - JSONモード
   - 厳格なスキーマを使った関数呼び出し

2. <strong>ビジョン機能</strong>
   - GPT-4oによる画像分析 (ビジョン)
   - マルチモーダルプロンプト

3. **Responses API組み込みツール** (従来のAssistants APIに代わるもの)
   - コードインタープリター
   - ファイル検索
   - ウェブ検索とカスタムツール

---

## 5. インフラストラクチャの改善

### 5.1 CI/CDの強化

次の場所に実装済み： [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml)Pythonのlint/フォーマット (Ruff + Black) は <strong>必須として適用</strong> 保守対象の `shared/` ユーティリティモジュールで実行し、 <strong>参考扱いとして</strong> カリキュラムの残り全体に適用しています。また、JavaScript/TypeScriptに対しても参考扱いのESLintチェックを実行します。参考用のベースラインは次のとおりです：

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

次の場所に実装済み： [`.github/workflows/security.yml`](../../../.github/workflows/security.yml)：PythonおよびJavaScriptのCodeQL分析/TypeScript (プッシュ、プルリクエスト、および週次スケジュールで実行) さらに、プルリクエストでは依存関係レビューも実行します。参考用のベースラインは次のとおりです：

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

次の場所に実装済み： [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) および [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh)：コンテナーにPylance、Blackフォーマッター、Ruff、ESLint、Prettier、Copilot拡張機能が含まれるようになりました。また、リポジトリのBlack/Prettierの設定に連動した保存時フォーマットを有効にし、開発ツールをインストールします (`ruff`, `black`, `mypy`, `pytest`) これにより [コード品質ワークフロー](../../../.github/workflows/code-quality.yml) をローカルで再現できます。 `mcr.microsoft.com/devcontainers/universal` ベースイメージにはすでにPythonとNodeが含まれているため、追加機能は必要ありません。参考用のベースラインは次のとおりです：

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

追加を検討する項目：
- APIキーを事前入力したJupyterノートブック (環境変数を使用)
- Gradio/視覚的に学ぶ人向けのStreamlitデモ
- 理解度を確認するインタラクティブなクイズ

---

## 7. 多言語サポート

### 7.1 現在の言語対応状況

| 技術 | 対象レッスン | ステータス |
|------------|-----------------|--------|
| Python | すべて | 完了 |
| TypeScript | 06-09, 11 | 一部 |
| JavaScript | 06-08, 11 | 一部 |
| .NET/C# | 一部 | 一部 |

### 7.2 推奨する追加

1. **Go** - AI分野で成長中の/MLツール
2. **Rust** - パフォーマンスが重要なアプリケーション
3. **Java/Kotlin** - エンタープライズアプリケーション

---

## 8. パフォーマンスの最適化

### 8.1 コードレベルの最適化

1. **非同期/Awaitパターン**
   - バッチ処理の非同期処理例を追加する
   - API呼び出しの並行実行を示す

2. <strong>キャッシュ戦略</strong>
   - 埋め込みのキャッシュ例を追加する
   - 応答をキャッシュするパターンを示す

3. <strong>トークンの最適化</strong>
   - tiktokenの使用例を追加する
   - プロンプト圧縮の手法を示す

### 8.2 コスト最適化の例

次の内容を示す例を追加する：
- タスクの複雑さに基づくモデル選択
- トークン効率を高めるプロンプトエンジニアリング
- 大量の処理に対するバッチ処理

---

## 9. アクセシビリティと国際化

### 9.1 現在の翻訳状況

すべての翻訳は **完了しており、** を使用して自動生成されています。 [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst)このツールはカリキュラムの50以上の言語版を作成し、英語のソースと同期した状態に保ちます。翻訳コンテンツは `translations/` に、ローカライズされた画像は `translated_images/`に格納されています。利用可能な言語の一覧は、リポジトリのREADMEの先頭に掲載されています。

| 項目 | ステータス |
|--------|--------|
| 翻訳の対応範囲 | 完了 — 50以上の言語、すべてのレッスン |
| 翻訳方法 | 自動化： [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| 英語のソースとの同期 | はい — 自動で再生成 |

### 9.2 アクセシビリティの改善

1. すべての画像に代替テキストを追加する
2. コードサンプルに適切な構文強調表示が適用されていることを確認する
3. すべての動画コンテンツに字幕起こしを追加する
4. 色のコントラストがWCAGガイドラインを満たすようにする

---

## 10. 実施の優先順位

### フェーズ1：直ちに実施 (第1～2週)
- [x] 重大なセキュリティ問題を修正する
- [x] コード品質の構成を追加する
- [x] 共通ユーティリティを作成する
- [x] セキュリティガイドラインを文書化する

### フェーズ2：短期 (第3～4週)
- [x] 非推奨のAPIパターンを更新する (Chat Completions → Responses API、Python + TypeScript)
- [ ] すべてのPythonファイルに型ヒントを追加する (保守対象の `shared/` モジュールでは完了済み。レッスンのサンプルはシンプルなままにする)
- [x] CI/コード品質のCDワークフローを追加する
- [x] セキュリティスキャンのワークフローを作成する

### フェーズ3：中期 (2～3か月目)
- [ ] 新しいセキュリティレッスンを追加する
- [ ] 本番環境へのデプロイに関するレッスンを追加する
- [x] DevContainerのセットアップを改善する
- [ ] インタラクティブなデモを追加する

### フェーズ4：長期 (4か月目以降)
- [ ] 高度なRAGのレッスンを追加する
- [ ] 言語対応を拡大する
- [ ] 包括的なテストスイートを追加する
- [ ] 認定プログラムを作成する

---

## 結論

このロードマップでは、「Generative AI for Beginners」カリキュラムを改善するための体系的な取り組みを示しています。セキュリティ上の懸念への対処、APIの最新化、教育コンテンツの追加により、実社会でのAIアプリケーション開発に向けて受講者をより効果的に準備できます。

質問や貢献がある場合は、GitHubリポジトリでissueを作成してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->