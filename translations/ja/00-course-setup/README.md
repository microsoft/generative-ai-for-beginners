# このコースを始める

このコースを始めて、生成 AI を使って何を作りたいと思うかを見つけていただけることを、とても楽しみにしています!

確実に学習を進められるよう、このページではセットアップ手順、技術要件、必要な場合のサポート先をご案内します。

## セットアップ手順

このコースを始めるには、次の手順を完了してください。

まず、 <strong>モデル</strong> を実行する場所を選びます。ノート PC で Python を実行しても、
レッスンが自動的にオフラインになるわけではありません。クラウドのサンプルは引き続き
設定されたプロバイダーにリクエストを送信します。モデルやデプロイ先を選ぶ前に、 [プロバイダーとライフサイクルのガイド](./03-providers.md?WT.mc_id=academic-105485-koreyst)
を確認してください。

| 目的 | 最初に行うこと |
| --- | --- |
| Microsoft Foundry のクラウドモデルを使用する | 次の手順に従ってください: [クラウドプロバイダーのセットアップ](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal)。各モデルにはデプロイ、許可された認証方法、ライフサイクルの確認が必要です。 |
| API キーが無効になっている Foundry リソースを使用する | 次を使用してください: [キー不要の Lesson 06 Python サンプル](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) または Lesson 17 独自のセットアップ。他のキーを使用するサンプルは調整が必要です。CLI にサインインしただけでは、認証方法は変わりません。 |
| ダウンロードしたモデルを自分のデバイスで確認する | 次の手順に従ってください: [Foundry Local のテキスト診断](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)。これは任意のプレビュー確認であり、6 か月間承認されたクラウドラボの代替ではありません。Codespaces の外で、ネイティブに実行してください。 |

### 1. このリポジトリをフォークする

[このリポジトリ全体をフォークして](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) 自分の GitHub アカウントにコピーすると、コードを変更して課題に取り組めます。また、 [スターを付けて (🌟) このリポジトリ](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) おくと、このリポジトリや関連リポジトリを見つけやすくなります。

### 2. Codespace を作成する

コードの実行時に依存関係の問題が起きないよう、このコースは [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

で実行することをおすすめします。フォークしたリポジトリで、次の操作を行います: **Code -> Codespaces -> New on main**

![Codespace を作成するボタンを示すダイアログ](../../../translated_images/ja/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI のサンプル用シークレットを追加する

1. ⚙️ 歯車アイコン -> コマンドパレット -> Codespaces : Manage user secret -> Add a new secret.
2. 名前 OPENAI_API_KEYを入力し、キーを貼り付けて、Save をクリックします。

については、 [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)この API キーの手順は省略してください。Python および .NET のサンプルでは、Foundry プロジェクトへの Microsoft Entra ID サインインを使用します。Python 3.12 以降を含め、レッスン独自の依存関係と環境のセットアップに従ってください (推奨は 3.14.11) または .NET 8 SDK 以降を使用してください。

### 3. 次のステップ

| やりたいこと…          | 移動先…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| レッスン 1 を始める      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| オフラインで作業する        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM プロバイダーをセットアップする | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| 他の受講者と交流する | [Discord に参加する](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## トラブルシューティング


| 症状                                   | 解決方法                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| コンテナーのビルドが停止する > 10 分            | **Codespaces ➜「Rebuild Container」”**                            |
| `python: command not found`               | ターミナルが接続されない場合は、クリックします: **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI の            | 間違った / 期限切れ `OPENAI_API_KEY`                                |
| VS Code に「Dev container mounting…」と表示される   | ブラウザーのタブを更新してください。Codespaces では接続が切れることがあります   |
| ノートブックのカーネルが見つからない                   | ノートブックのメニュー ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix 系システム:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ファイルを編集する `.env` ファイル**: 次のファイルを開きます: `.env` テキストエディターで (（例: VS Code、Notepad++、またはその他のエディター）)ファイルに次の行を追加し、プレースホルダーを実際の Microsoft Foundry Models エンドポイントとキーに置き換えます (取得方法については、 [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) こちらをご覧ください):

   > **注:** ホスト型モデルには [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) を使用してください。 [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ではモデル API キーではなく Microsoft Entra ID を使用します。レッスン内のセットアップ手順に従ってください。

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. <strong>ファイルを保存する</strong>: 変更を保存して、テキストエディターを閉じます。

5. **インストールする `python-dotenv`**: まだインストールしていない場合は、 `python-dotenv` パッケージが必要です。このパッケージを使うと、環境変数を `.env` ファイルから Python アプリケーションに読み込めます。次の方法でインストールできます: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Python スクリプトで環境変数を読み込む**: Python スクリプトで、 `python-dotenv` パッケージを使って、環境変数を `.env` ファイルから読み込みます:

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

これで完了です! これで `.env` ファイルを作成し、Microsoft Foundry Models の認証情報を追加して、Python アプリケーションに読み込めました。

## コンピューター上でローカル実行する方法

Python のサンプルをローカルで実行するには、 [Python 3.14.11 をインストールし、](https://www.python.org/downloads/release/python-31411/) 次の手順に従ってください: [ローカルセットアップガイド](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)。コースで必要な Python の最低バージョンは 3.12 です。Lesson 17 には独自の依存関係があり、.NET の代替手段には .NET 8 SDK 以降が必要です。

次に、リポジトリを使用するには、クローンする必要があります:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

すべてをチェックアウトしたら、始めることができます!

## 任意の手順

### Miniconda のインストール

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) は、 [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)、Python、およびいくつかのパッケージをインストールするための軽量インストーラーです。
Conda はパッケージマネージャーです。さまざまな Python の [<strong>仮想環境</strong>](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) やパッケージのセットアップと切り替えが簡単になります。また、次の方法では利用できないパッケージのインストールにも便利です: `pip`.

セットアップするには、 [MiniConda のインストールガイド](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) に従ってください。

Miniconda をインストールしたら、 [リポジトリ](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (まだクローンしていない場合は、クローンしてください)

用意されている `.devcontainer/environment.yml` ファイルを使用してください。このファイルは、Conda の
チャンネルで利用可能な最新の Python `defaults` 3.14 パッチバージョンを選択します:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda のリリースは Python.org より遅れることがあります。正確に Python 3.14.11 を使用するには、
次の [ローカルセットアップガイド](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
にあるネイティブ Python の手順に従ってください。独自の要件ファイルがあるレッスンでは、個別の環境を作成し、
SDK のスタックを混在させずに、その要件をインストールしてください。

これで準備ができたので、以下のコマンドをコマンドラインの/ターミナル

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

で実行して、Conda 環境を作成できます。問題が発生した場合は、 [Conda 環境ガイド](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) を参照してください。

### Python サポート拡張機能を使って Visual Studio Code を使用する

このコースでは、 [Visual Studio Code (（VS Code）)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) エディターに [Python サポート拡張機能](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) をインストールして使用することをおすすめします。ただし、これはあくまで推奨であり、必須ではありません。

> <strong>注</strong>: VS Code でコースのリポジトリを開くと、コンテナー内にプロジェクトをセットアップする選択肢が表示されます。これは、コースのリポジトリ内に [特別な `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ディレクトリがあるためです。詳細は後述します。

> <strong>注</strong>: VS Code でディレクトリをクローンして開くと、Python サポート拡張機能のインストールが自動的に提案されます。

> <strong>注</strong>: VS Code からリポジトリをコンテナーで再度開くよう提案された場合、ローカルにインストールされた Python を使用するには、その要求を拒否してください。

### ブラウザーで Jupyter を使用する

プロジェクトは、 [Jupyter 環境](https://jupyter.org?WT.mc_id=academic-105485-koreyst) を使ってブラウザー上で直接作業することもできます。クラシック Jupyter と [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) はどちらも、自動補完やコードのハイライト表示などの機能を備えた快適な開発環境です。

Jupyter をローカルで起動するには、ターミナルを開き、/コマンドラインでコースのディレクトリに移動して、次を実行します:

```bash
jupyter notebook
```

または

```bash
jupyterhub
```

これにより Jupyter が起動し、アクセス用 URL がコマンドラインのウィンドウに表示されます。

URL にアクセスすると、コースの概要が表示され、任意の `*.ipynb` ファイルを開いて確認できます。例: `08-building-search-applications/python/oai-solution.ipynb`.

### コンテナーで実行する

コンピューターや Codespace 上ですべてをセットアップする代わりに、 [コンテナー](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)を使用する方法もあります。コースのリポジトリ内の特別な `.devcontainer` フォルダーを使うと、VS Code でプロジェクトをコンテナー内にセットアップできます。Codespaces 以外では Docker のインストールが必要です。また、率直に言って多少の作業が伴うため、コンテナーの使用経験がある方にのみおすすめします。

GitHub Codespaces の使用時に API キーを安全に保つ最善の方法の 1 つは、Codespace Secrets を使うことです。詳細については、 [Codespaces のシークレット管理](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) ガイドをご覧ください。


## レッスンと技術要件

このコースには、生成 AI の概念を説明する「Learn」レッスンと、実践的なコード例を扱う「Build」レッスンがあり、可能な場合は **Python** と **TypeScript** の両方を使用します。

多くのコーディングレッスンでは、Microsoft Foundry の Azure OpenAI を使用します。Azure の
サブスクリプション、対象モデルのデプロイ、およびサンプルでサポートされている認証方法が必要です。モデルへのアクセス、リージョン、クォータ、ライフサイクルはそれぞれ異なります。
以下の
[プロバイダーのセットアップ](./03-providers.md?WT.mc_id=academic-105485-koreyst) に従い、
すべてのリソースで API キーが使用できる、あるいはカタログ内のすべてのモデルをデプロイできると決めつけないでください。

各コーディングレッスンには、 `README.md` 実行しなくてもコードと出力を確認できるファイルも含まれています。

## Azure OpenAI Service を初めて使用する

Azure OpenAI Service を初めて使用する場合は、次のガイドに従って [Azure OpenAI Service リソースを作成してデプロイしてください。](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API を初めて使用する

OpenAI API を初めて使用する場合は、次のガイドに従って [インターフェイスを作成して使用してください。](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## 他の受講者と交流する

公式の [AI Community Discord サーバー](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) に、他の受講者と交流するためのチャンネルを作成しました。生成 AI の分野で成長したい起業家、開発者、学生、その他の方々とネットワークを築く絶好の機会です。

[![Discord チャンネルに参加する](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

プロジェクトチームもこの Discord サーバーに参加し、受講者をサポートします。

## 貢献する

このコースはオープンソースの取り組みです。改善できる点や問題を見つけた場合は、 [プルリクエスト](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) を作成するか、 [GitHub イシュー](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

を登録してください。プロジェクトチームがすべての貢献を確認します。オープンソースへの貢献は、生成 AI の分野でキャリアを築く素晴らしい方法です。

ほとんどの貢献では、コントリビューターライセンス契約への同意が必要です (CLA) これは、あなたが貢献内容を使用する権利を有し、実際にその権利を私たちに許諾することを宣言するものです。詳細については、 [CLA（コントリビューターライセンス契約）のウェブサイト](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

重要: このリポジトリのテキストを翻訳する場合、機械翻訳を使用しないでください。コミュニティによる確認を行うため、十分な能力のある言語の翻訳にのみご協力ください。

プルリクエストを送信すると、CLA ボットが CLA の提出が必要かどうかを自動的に判定し、PR に適切な情報を付与します (（例: ラベル、コメント）)。ボットの指示に従ってください。CLA の利用対象となるすべてのリポジトリで必要な手続きは、一度だけです。

このプロジェクトでは、 [Microsoft オープンソース行動規範](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)を採用しています。詳細については、行動規範 FAQ を読むか、 [opencode にメール](mailto:opencode@microsoft.com) でお問い合わせください。

## 始めましょう

このコースの受講に必要な手順が完了したので、まずは [生成AIとLLMの概要を学びましょう](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->