# ローカル環境のセットアップ 🖥️

**すべてを自分のノートPCで実行したい場合は、このガイドを使用してください.**   
選択肢は2つあります： **(A) ネイティブPython＋仮想環境** または **(B) Dockerを使ったVS Code Dev Container**.  
どちらが簡単そうかで選んでください。どちらも同じレッスンに進めます。

**ローカルコードとローカル推論は別物です.** 以下の選択肢では、コースの
ツールをお使いのマシンにインストールします。クラウドのサンプルでは、引き続き各プロバイダーが必要です。デバイス上で
推論するには、ネイティブ環境と [Foundry Localの診断](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
CodespacesからはノートPCのループバックアドレスにアクセスできません。また、コンテナー内の
`localhost` はホストマシンではなく、そのコンテナーを指します。

## 1. 前提条件

| ツール               | バージョン / 備考                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) 推奨。最低Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) レッスン6～9および11のTypeScriptサンプル用 |
| **Git**            | 最新版 (Xcodeに付属 / Git for Windows / Linuxのパッケージマネージャー)                   |
| **VS Code**        | 任意ですが、推奨 <https://code.visualstudio.com>                             |
| **Docker Desktop** | *オプションBの場合のみ* 無料でインストールできます： <https://docs.docker.com/desktop/>                |

> 💡 <strong>ヒント</strong> – ターミナルでツールを確認します：  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScriptのサンプルでは、依存関係をインストールする前に `node --version` を確認してください。各サンプルディレクトリで、次を実行します `npm ci`, `npm run build`。また、付属のTypeScript 5コンパイラーをそのまま使用してください。サンプルでは `npm start`を使用しており、TypeScript 7にはないコンパイラーAPIが必要です。 `ts-node`。

Python 3.14は、Pythonプロジェクトからバグ修正とセキュリティ修正を受け取ります。Python
3.12と3.13もセキュリティ修正の対象ですが、新しい環境の開始時に推奨されるバージョンではありません。インタープリターを選ぶ際は、
を確認してください。 [Pythonのバージョン状況](https://devguide.python.org/versions/)
。

新しいPythonリリースならどのレッスンのパッケージにも対応していると考えず、推奨バージョンから始めてください。特に、レッスン20で使用するFAISSライブラリには、
お使いのPythonバージョンとオペレーティングシステムに対応したビルドが必要です。
。

## 2. オプションA – ネイティブPython (最速)

### ステップ1 このリポジトリをクローンする

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### ステップ2 仮想環境を作成して有効化する

まず、次を実行して `python --version` ターミナルがどのインタープリターを使用しているか確認します。
既存の環境をアップグレードする場合は、古い環境をコピーせず、新しいPythonインストールで新しい環境を作成してください。仮想環境を使うと、
このコースのパッケージを他のプロジェクトから分離できます。
。

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ プロンプトの先頭が (.venv)になっていれば、環境内にいます。

### ステップ3 依存関係をインストールする

```bash
python -m pip install -r requirements.txt
python -m pip check
```

レッスンに独自の `requirements.txt`がある場合は、そのレッスン用に別の仮想環境を作成し、代わりにそのファイルをインストールしてください。
これにより、そのレッスンのSDKバージョンをまとめて管理できます。
たとえば、レッスン17では、バージョンを個別に固定したAgent Frameworkスタックを使用します。

「セクション3： [APIキー」へ進む](#3-add-your-api-keys)

## 2. オプションB – VS Code Dev Container (Docker)

このリポジトリとコースは、 [開発コンテナー](https://containers.dev?WT.mc_id=academic-105485-koreyst) を使ってセットアップされています。Universalイメージの.NET、Node.js、Javaツールを保持し、Python 3.14.11を選択します。構成は `.devcontainer/devcontainer.json`にあります。ノートブックを開いたら、 **Python (GenAIコース)** カーネルを選択します。

>**これを選ぶ理由?**
>Codespacesと同一の環境で、依存関係のずれがありません。

### ステップ0 追加コンポーネントをインストールする

Docker Desktopで ```docker --version``` 動作することを確認してください。
VS Code Remote – Containers拡張機能 (ID：ms-vscode-remote.remote-containers).

### ステップ1 VS Codeでリポジトリを開く

ファイル ▸ フォルダーを開く… → generative-ai-for-beginners

VS Codeが.devcontainerを検出し、/ プロンプトを表示します。

### ステップ2 コンテナーで再度開く

「コンテナーで再度開く」をクリックします。最初のビルドでは、Pythonとコースのパッケージのインストールに数分かかることがあります。
ターミナルプロンプトが表示されたら、コンテナー内にいます。

## 2. オプションC – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) は、 [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)、Python、およびいくつかのパッケージをインストールするための軽量インストーラーです。
Condaはパッケージマネージャーで、複数のPython [<strong>仮想環境</strong>](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) やパッケージのセットアップと切り替えを簡単に行えます。また、次の方法では利用できないパッケージをインストールする際にも便利です： `pip`.

### ステップ0 Minicondaをインストールする

「 [MiniCondaインストールガイド](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) 」に従ってセットアップしてください。

```bash
conda --version
```

### ステップ1 仮想環境を作成する

用意されている `.devcontainer/environment.yml` ファイルを、リポジトリのルートから使用します。

### ステップ2 環境ファイルに内容を追加する

このファイルでは、Condaの `defaults`
チャネルで利用可能な最新のPython 3.14パッチを選択します。Condaパッケージの提供は、Python.orgのリリースより遅れる場合があります。すぐに正確なPython 3.14.11インタープリターが必要な場合は、オプションAを使用してください。
。

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### ステップ3 Conda環境を作成する

以下のコマンドをコマンドライン/ターミナル

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

で実行します。問題が発生した場合は、 [Conda環境ガイド](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) を参照してください。

## 2 オプションD – 従来型Jupyter / Jupyter Lab (をブラウザーで使用)

> **対象となる方?**  
> 従来型のJupyterインターフェイスを好む方、またはVS Codeを使わずにノートブックを実行したい方。  

### ステップ1 Jupyterがインストールされていることを確認する

Jupyterをローカルで起動するには、ターミナル/コマンドラインを開いてコースディレクトリに移動し、次を実行します：

```bash
jupyter notebook
```

または

```bash
jupyterhub
```

これによりJupyterのインスタンスが起動し、アクセス用のURLがコマンドラインウィンドウに表示されます。

URLにアクセスすると、コースの概要が表示され、任意の `*.ipynb` ファイルに移動できます。たとえば、 `08-building-search-applications/python/oai-solution.ipynb`.

## 3. APIキーを追加する

あらゆる種類のアプリケーションを構築する際は、APIキーを安全に保管することが重要です。APIキーをコードに直接保存しないことをお勧めします。これらの情報を公開リポジトリにコミットすると、セキュリティ上の問題が生じたり、悪意ある第三者に使用されて予期しない費用が発生したりする可能性があります。
Python用の `.env` ファイルを作成し、Microsoft Foundry Modelsの認証情報を追加する手順を説明します：

> **注意:** このセクションでは、キーを使う [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) の例を設定します。お使いのリソースでAPIキーが無効になっている場合は、このコースのためだけにキーを有効にしないでください。代わりに [キー不要のレッスン06のセットアップ](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) または [レッスン17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)を使用してください。Foundry Localにはクラウドキーは不要ですが、モデルの初回/ランタイムのダウンロードにはネットワーク接続が必要であり、プレビューサポートの期間は未確認です。

1. <strong>プロジェクトディレクトリに移動する</strong>: ターミナルまたはコマンドプロンプトを開き、 `.env` ファイルを作成するプロジェクトのルートディレクトリに移動します。

   ```bash
   cd path/to/your/project
   ```

2. **ファイルを `.env` 作成する**: 使い慣れたテキストエディターで、次の名前の新しいファイルを作成します： `.env`。コマンドラインを使う場合は、 `touch` (Unix系システムでは) を、 `echo` (Windowsでは):

   を使用できます。

   ```bash
   touch .env
   ```

   Windowsの場合：

   ```cmd
   echo . > .env
   ```

3. **ファイルを `.env` 編集する**: ファイルを `.env` テキストエディターで開きます (（例：VS Code、Notepad++、その他のエディター）)。以下の行をファイルに追加し、プレースホルダーを実際のMicrosoft FoundryプロジェクトのエンドポイントとAPIキーに置き換えてください：

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. <strong>ファイルを保存する</strong>: 変更を保存して、テキストエディターを閉じます。

5. **インストール `python-dotenv`**: まだインストールしていない場合は、 `python-dotenv` パッケージをインストールして、環境変数を `.env` ファイルからPythonアプリケーションに読み込む必要があります。次のコマンドでインストールできます。 `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Pythonスクリプトで環境変数を読み込む**: Pythonスクリプトでは、 `python-dotenv` パッケージを使って環境変数を `.env` ファイルから読み込みます：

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

以上です! これで `.env` ファイルを作成し、Microsoft Foundry Modelsの認証情報を追加して、Pythonアプリケーションに読み込めました。

🔐 .envは絶対にコミットしないでください。.gitignoreにすでに含まれています。
プロバイダーごとの詳しい手順は、 [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. 次のステップ

| やりたいこと          | 移動先                                                                  |
|---------------------|-------------------------------------------------------------------------|
| レッスン1を始める      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLMプロバイダーをセットアップする | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| 他の学習者と交流する | [Discordに参加する](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. トラブルシューティング

| 症状                                   | 対処方法                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | PythonをPATHに追加するか、インストール後にターミナルを開き直してください            |
| `pip` wheelをビルドできない (Windows)       | `pip install --upgrade pip setuptools wheel` の場合は、その後もう一度試してください。        |
| `ModuleNotFoundError: dotenv`             | を実行してください `pip install -r requirements.txt` (環境がインストールされていない).   |
| Dockerのビルドに失敗する <em>空き容量がありません</em>        | Docker Desktop ▸ <em>設定</em> ▸ <em>リソース</em> → ディスクサイズを増やしてください。 |
| VS Codeで再度開くよう繰り返し求められる         | 両方のオプションが有効になっている可能性があります。どちらか一方を選んでください： (venv <strong>または</strong> コンテナー)|
| OpenAIの401エラー / 429エラー                   | を確認してください `OPENAI_API_KEY` の値と / リクエストのレート制限を確認してください。             |
| Condaで指定したPythonが見つからない    | 選択したチャネルで利用可能なバージョンを確認するか、Python.orgのリリースを使う場合はオプションAを選んでください。 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->