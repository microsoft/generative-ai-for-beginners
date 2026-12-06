# ローカル環境のセットアップ 🖥️

**自分のノート PC ですべてを実行したい場合は、このガイドを使ってください。**   
方法は 2 つあります： **(A) ネイティブ Python + 仮想環境** または **(B) Docker を使った VS Code Dev Container**.  
どちらが簡単そうか選んでください。どちらも同じレッスンに進めます。

## 1. 前提条件

| ツール               | バージョン / 備考                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (こちらから入手 <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) レッスン 6～9 および 11 の TypeScript サンプル用 |
| **Git**            | 最新版 (Xcode に付属 / Git for Windows / Linux のパッケージマネージャー)                   |
| **VS Code**        | 任意ですが、推奨 <https://code.visualstudio.com>                             |
| **Docker Desktop** | *オプション B の場合* のみ。無料でインストールできます： <https://docs.docker.com/desktop/>                |

> 💡 <strong>ヒント</strong> – ターミナルでツールを確認します：  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript のサンプルでは、 `node --version` 依存関係をインストールする前に確認してください。各サンプルのディレクトリで、次を実行します `npm ci`, `npm run build`、 `npm start`同梱の TypeScript 5 コンパイラを使い続けてください。サンプルでは `ts-node`を使用しており、TypeScript 7 では提供されないコンパイラ API が必要です。

## 2. オプション A – ネイティブ Python (最速)

### ステップ 1 このリポジトリをクローンする

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### ステップ 2 仮想環境を作成して有効化する

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ プロンプトの先頭が (.venv)になっていれば、仮想環境に入っています。

### ステップ 3 依存関係をインストールする

```bash
pip install -r requirements.txt
```

セクション 3 の [API キー](#3-add-your-api-keys)

## 2. オプション B – VS Code Dev Container (Docker)

このリポジトリとコースは、 [開発コンテナー](https://containers.dev?WT.mc_id=academic-105485-koreyst) を使ってセットアップされています。Python 3、.NET、Node.js、Java の開発に対応する Universal ランタイムを備えています。関連する設定は `devcontainer.json` このファイルで定義されており、リポジトリのルートにある `.devcontainer/` フォルダーに配置されています。

>**これを選ぶ理由は？**
>Codespaces と同じ環境で、依存関係のずれがありません。

### ステップ 0 追加のものをインストールする

Docker Desktop で ```docker --version``` 動作することを確認します。
VS Code Remote – Containers 拡張機能 (ID: ms-vscode-remote.remote-containers).

### ステップ 1 VS Code でリポジトリを開く

ファイル ▸ フォルダーを開く… → generative-ai-for-beginners

VS Code が .devcontainer を検出し、/ 確認プロンプトを表示します。

### ステップ 2 コンテナーで再度開く

「コンテナーで再度開く」をクリックします。Docker がイメージをビルドします (初回は約 3 分).
ターミナルのプロンプトが表示されたら、コンテナー内にいます。

## 2. オプション C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) は、インストール用の軽量インストーラーです。 [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)や Python、その他いくつかのパッケージをインストールできます。
Conda 自体はパッケージマネージャーで、異なる Python [<strong>仮想環境</strong>](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) やパッケージを簡単にセットアップして切り替えられます。また、次の方法では利用できないパッケージのインストールにも便利です。 `pip`.

### ステップ 0 Miniconda をインストールする

こちらの [MiniConda インストールガイド](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) に従ってセットアップしてください。

```bash
conda --version
```

### ステップ 1 仮想環境を作成する

新しい環境ファイルを作成します (*environment.yml*)。Codespaces を使って進める場合は、 `.devcontainer` ディレクトリ内に作成します。つまり、 `.devcontainer/environment.yml`.

### ステップ 2 環境ファイルに内容を記入する

次の内容を追加します  `environment.yml`

```yml
name: <environment-name>
channels:
 - defaults
 - microsoft
dependencies:
- python=<python-version>
- openai
- python-dotenv
- pip
- pip:
    - azure-ai-ml

```

### ステップ 3 Conda 環境を作成する

以下のコマンドを/ターミナル

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

で実行してください。問題が起きた場合は、 [Conda 環境ガイド](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) を参照してください。

## 2 オプション D – 従来型 Jupyter / Jupyter Lab (をブラウザーで使う)

> <strong>対象となる方</strong>  
> 従来の Jupyter インターフェースが好きな方、または VS Code を使わずにノートブックを実行したい方。  

### ステップ 1 Jupyter がインストールされていることを確認する

Jupyter をローカルで起動するには、ターミナルを開き、/コマンドラインでコースのディレクトリに移動して、次を実行します：

```bash
jupyter notebook
```

または

```bash
jupyterhub
```

これにより Jupyter が起動し、アクセス用 URL がコマンドラインのウィンドウに表示されます。

URL にアクセスすると、コースの概要が表示され、任意の `*.ipynb` ファイルに移動できます。たとえば、 `08-building-search-applications/python/oai-solution.ipynb`.

## 3. API キーを追加する

あらゆる種類のアプリケーションを構築する際、API キーを安全に保管することが重要です。API キーをコードに直接保存しないことをおすすめします。公開リポジトリにこれらの情報をコミットすると、セキュリティ上の問題が発生したり、悪意のある人物に利用されて予期しない費用が発生したりするおそれがあります。
以下に、 `.env` ファイルを作成し、Python 用の Microsoft Foundry Models の認証情報を追加する手順を説明します：

> **注意：** このガイドでは [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [を使用します。](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) レッスン 17 では Python 3.11 以降が必要で、モデル API キーの代わりに Microsoft Entra ID 認証を使います。レッスン内のセットアップ手順に従ってください。完全にオフラインで作業したい場合は、 [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. <strong>プロジェクトのディレクトリに移動する</strong>：ターミナルまたはコマンドプロンプトを開き、 `.env` ファイルを作成するプロジェクトのルートディレクトリに移動します。

   ```bash
   cd path/to/your/project
   ```

2. **ファイルを `.env` 作成する**：好みのテキストエディターで、次の名前の新しいファイルを作成します： `.env`。コマンドラインを使う場合は、 `touch` (Unix ベースのシステムでは) または `echo` (Windows では):

   Unix ベースのシステム：

   ```bash
   touch .env
   ```

   Windows：

   ```cmd
   echo . > .env
   ```

3. **ファイルを `.env` 編集する**：テキストエディターで `.env` ファイルを開きます (（例：VS Code、Notepad++、その他のエディター）)。次の行を追加し、プレースホルダーを実際の Microsoft Foundry プロジェクトのエンドポイントと API キーに置き換えます：

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. <strong>ファイルを保存する</strong>：変更を保存し、テキストエディターを閉じます。

5. **インストールする `python-dotenv`**：まだの場合は、 `python-dotenv` パッケージをインストールして、環境変数を `.env` ファイルから Python アプリケーションに読み込めるようにします。次のコマンドでインストールできます `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Python スクリプトで環境変数を読み込む**：Python スクリプトで、 `python-dotenv` パッケージを使って、環境変数を `.env` ファイルから読み込みます：

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

これで完了! これで `.env` ファイルを作成し、Microsoft Foundry Models の認証情報を追加して、Python アプリケーションに読み込めました。

🔐 .env を絶対にコミットしないでください。.gitignore にすでに追加されています。
プロバイダーごとの詳しい手順は、 [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. 次のステップ

| やりたいこと          | 移動先                                                                  |
|---------------------|-------------------------------------------------------------------------|
| レッスン 1 を始める      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM プロバイダーをセットアップする | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| ほかの学習者と交流する | [Discord に参加する](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. トラブルシューティング

| 症状                                   | 対処法                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python を PATH に追加するか、インストール後にターミナルを開き直してください            |
| `pip` ホイールをビルドできない (Windows の場合)       | `pip install --upgrade pip setuptools wheel` その後、再試行してください。        |
| `ModuleNotFoundError: dotenv`             | 実行してください `pip install -r requirements.txt` (env がインストールされていません).   |
| Docker のビルドに失敗する <em>空き容量がありません</em>        | Docker Desktop ▸ <em>設定</em> ▸ <em>リソース</em> ▸ ディスクサイズを増やします。 |
| VS Code が何度も再度開くよう促す         | 両方のオプションが有効になっている可能性があります。どちらか一方を選んでください (venv <strong>または</strong> コンテナー)|
| OpenAI の 401 エラー / 429 エラー                   | 確認してください： `OPENAI_API_KEY` 値 / リクエストのレート制限。             |
| Conda の使用中にエラーが発生する                        | Microsoft AI ライブラリをインストールしてください `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->