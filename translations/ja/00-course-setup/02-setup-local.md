# ローカル環境のセットアップ 🖥️

**すべてを自分のノートパソコンで実行したい場合は、このガイドを使ってください.**   
方法は2つあります： **(A) ネイティブPython + 仮想環境** または **(B) Dockerを使ったVS Code Dev Container**.  
どちらでも使いやすい方を選んでください。どちらも同じレッスンを学べます。

## 1. 前提条件

| ツール               | バージョン / 備考                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) 推奨。最低でもPython 3.12が必要 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) レッスン6～9および11のTypeScriptサンプルで使用 |
| **Git**            | 最新版 (Xcodeに付属 / Git for Windows / Linuxのパッケージマネージャー)                   |
| **VS Code**        | 任意ですが、推奨 <https://code.visualstudio.com>                             |
| **Docker Desktop** | <em>のみ</em> オプションBで使用。無料でインストールできます： <https://docs.docker.com/desktop/>                |

> 💡 <strong>ヒント</strong> – ターミナルでツールを確認します：  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScriptのサンプルでは、依存関係をインストールする前に `node --version` を確認してください。各サンプルのディレクトリで、次を実行します `npm ci`, `npm run build`、そして `npm start`。付属のTypeScript 5コンパイラーをそのまま使ってください。サンプルでは `ts-node`を使用しており、TypeScript 7にはないコンパイラーAPIが必要です。

Python 3.14は、Pythonプロジェクトからバグ修正とセキュリティ修正が提供されます。Python
3.12および3.13はセキュリティ修正のサポートが継続されますが、新しい環境の
推奨開始バージョンではありません。インタープリターを選ぶ際は、 [Pythonバージョンのサポート状況](https://devguide.python.org/versions/)
を確認してください。

新しいPythonリリースであれば何でもレッスン用のパッケージがあると考えず、まず推奨バージョンを使ってください。
特に、レッスン20で使うFAISSライブラリは、PythonのバージョンとOSに対応したビルドが
必要です。

## 2. オプションA – ネイティブPython (最速)

### ステップ1 このリポジトリをクローンする

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### ステップ2 仮想環境を作成して有効化する

まず、次を実行して `python --version` ターミナルで使用されているインタープリターを確認します。
既存の環境をアップグレードする場合は、古い環境をコピーするのではなく、新しいPython
インストールで新しい環境を作成してください。仮想環境を使うと、このコースのパッケージを
他のプロジェクトから分離できます。

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ プロンプトの先頭が (.venv)になっていれば、環境内に入っています。

### ステップ3 依存関係をインストールする

```bash
python -m pip install -r requirements.txt
python -m pip check
```

レッスンに専用の `requirements.txt`がある場合は、そのレッスン用に別の仮想環境を作成し、
代わりにそのファイルをインストールしてください。これによりSDKのバージョンをまとめて管理できます。
たとえば、レッスン17では個別にバージョンが固定されたAgent Frameworkスタックを使用します。

APIキーについてはセクション3に進んでください： [APIキー](#3-add-your-api-keys)

## 2. オプションB – VS Code Dev Container (Docker)

このリポジトリとコースは、 [開発コンテナー](https://containers.dev?WT.mc_id=academic-105485-koreyst) を使ってセットアップされています。Universalイメージの.NET、Node.js、Javaツールを利用し、Python 3.14.11を選択します。設定は `.devcontainer/devcontainer.json`にあります。ノートブックを開くときは、 **Python (GenAIコース)** カーネルを選択してください。

>**これを選ぶ理由?**
>Codespacesと同一の環境で、依存関係のずれがありません。

### ステップ0 追加機能をインストールする

Docker Desktopが ```docker --version``` 動作することを確認してください。
VS Code Remote – Containers拡張機能 (ID: ms-vscode-remote.remote-containers).

### ステップ1 VS Codeでリポジトリを開く

ファイル ▸ フォルダーを開く… → generative-ai-for-beginners

VS Codeが.devcontainerを検出し、/ プロンプトを表示します。

### ステップ2 コンテナーで再度開く

「コンテナーで再度開く」をクリックします。最初のビルドでは、Pythonとコースのパッケージがインストールされるまで数分かかる場合があります。
ターミナルのプロンプトが表示されたら、コンテナー内に入っています。

## 2. オプションC – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) は、 [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)やPython、およびいくつかのパッケージをインストールするための軽量インストーラーです。
Condaはパッケージマネージャーで、複数のPython仮想環境を簡単にセットアップしたり切り替えたりできます。 [<strong>仮想環境</strong>](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) やパッケージを管理できます。また、次から入手できないパッケージのインストールにも便利です `pip`.

### ステップ0 Minicondaをインストールする

次の [MiniCondaインストールガイド](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) に従ってセットアップしてください。

```bash
conda --version
```

### ステップ1 仮想環境を作成する

リポジトリのルートにある `.devcontainer/environment.yml` ファイルを使います。

### ステップ2 環境ファイルを設定する

このファイルは、Condaの `defaults`
チャネルで利用できる最新のPython 3.14パッチを選択します。CondaパッケージはPython.orgのリリースより遅れて公開されることがあります。すぐにPython 3.14.11のインタープリターを正確に使う必要がある場合は、オプションAを利用してください。
」

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### ステップ3 Conda環境を作成する

以下のコマンドをコマンドラインの/ターミナル

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

で実行してください。問題が発生した場合は、 [Conda環境ガイド](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) を参照してください。

## 2. オプションD – 従来のJupyter / Jupyter Lab (をブラウザーで使う)

> **対象となる人?**  
> 従来のJupyterインターフェースが好きな方、またはVS Codeを使わずにノートブックを実行したい方におすすめです。  

### ステップ1 Jupyterがインストールされていることを確認する

Jupyterをローカルで起動するには、ターミナルを開き、/コマンドラインでコースのディレクトリに移動して、次を実行します：

```bash
jupyter notebook
```

または

```bash
jupyterhub
```

これによりJupyterが起動し、アクセス用URLがコマンドラインのウィンドウに表示されます。

URLにアクセスすると、コースの概要が表示され、任意の `*.ipynb` ファイルに移動できます。たとえば、 `08-building-search-applications/python/oai-solution.ipynb`.

## 3. APIキーを追加する

あらゆる種類のアプリケーションを開発する際、APIキーを安全に保管することが重要です。APIキーをコードに直接保存しないことをおすすめします。キーを公開リポジトリにコミットすると、セキュリティ上の問題が発生したり、悪意のある第三者に利用されて予期しない費用が発生したりする可能性があります。
Python用の `.env` ファイルを作成し、Microsoft Foundry Modelsの認証情報を追加する手順を以下に説明します：

> **注:** このガイドでは [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [を使用します。レッスン17では同じPythonの最小バージョンを使用しますが、モデルAPIキーではなくMicrosoft Entra ID認証を使用します。レッスン内のセットアップ手順に従ってください。完全にオフラインで作業したい場合は、](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) を参照してください。 [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. <strong>プロジェクトのディレクトリに移動する</strong>: ターミナルまたはコマンドプロンプトを開き、 `.env` ファイルを作成するプロジェクトのルートディレクトリに移動します。

   ```bash
   cd path/to/your/project
   ```

2. **作成する `.env` ファイル**: お好みのテキストエディターを使って、次の名前のファイルを新規作成します `.env`。コマンドラインを使う場合は、次のコマンドを使えます `touch` (Unix系システムの場合) または `echo` (Windowsの場合):

   Unix系システム：

   ```bash
   touch .env
   ```

   Windows：

   ```cmd
   echo . > .env
   ```

3. **ファイルを編集する `.env` ファイル**: ファイルを開きます `.env` テキストエディターで (（例：VS Code、Notepad++、その他のエディター）。ファイルに次の行を追加し、プレースホルダーを実際のMicrosoft FoundryプロジェクトのエンドポイントとAPIキーに置き換えます：)」

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. <strong>ファイルを保存する</strong>: 変更を保存して、テキストエディターを閉じます。

5. **インストールする `python-dotenv`**: まだインストールしていない場合は、 `python-dotenv` ファイルから環境変数を読み込むためのパッケージを、Pythonアプリケーションに `.env` インストールする必要があります。次のコマンドでインストールできます `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Pythonスクリプトで環境変数を読み込む**: Pythonスクリプトで、 `python-dotenv` ファイルから環境変数を読み込むために、次のパッケージを使います `.env` ファイル：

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

これで完了です! の作成に成功し、Microsoft Foundry Modelsの認証情報を追加して、 `.env` Pythonアプリケーションに読み込みました。

🔐 .envをコミットしないでください。.gitignoreにすでに追加されています。
プロバイダーごとの詳しい手順は、 [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. 次のステップ

| やりたいこと…          | 移動先…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| レッスン1を始める      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLMプロバイダーをセットアップする | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| 他の学習者と交流する | [Discordに参加する](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. トラブルシューティング

| 症状                                   | 解決方法                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | PythonをPATHに追加するか、インストール後にターミナルを再度開いてください            |
| `pip` wheelをビルドできない (Windows)       | `pip install --upgrade pip setuptools wheel` その後、もう一度試してください。        |
| `ModuleNotFoundError: dotenv`             | 実行する `pip install -r requirements.txt` (環境がインストールされていない).   |
| Dockerのビルドに失敗する <em>空き容量がありません</em>        | Docker Desktop ▸ <em>設定</em> ▸ <em>リソース</em> → ディスクサイズを増やしてください。 |
| VS Codeが再度開くよう何度も求める         | 両方のオプションが有効になっている可能性があります。どちらか一方を選んでください (venv <strong>または</strong> コンテナー)|
| OpenAIの401エラー / 429エラー                   | を確認してください `OPENAI_API_KEY` 値 / リクエストのレート制限。             |
| Condaで指定したPythonが見つからない    | 選択したチャネルで利用可能なバージョンを確認するか、Python.orgのリリースを使う場合はオプションAを利用してください。 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->