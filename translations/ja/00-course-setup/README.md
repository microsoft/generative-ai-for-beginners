# このコースを始める

このコースを始め、生成AIを使って何を作るか皆さんがひらめくのを楽しみにしています!

このページでは、コースを円滑に進められるよう、セットアップ手順、技術要件、必要なときにサポートを受ける方法を説明します。

## セットアップ手順

このコースを始めるには、以下の手順を完了する必要があります。

### 1. このリポジトリをフォークする

[このリポジトリ全体をフォーク](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) して自分のGitHubアカウントにコピーすると、コードを変更したり、課題に取り組んだりできます。また、 [スター (🌟) をこのリポジトリに付ける](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) と、このリポジトリや関連するリポジトリを見つけやすくなります。

### 2. codespaceを作成する

コード実行時の依存関係の問題を避けるため、このコースは次の環境で実行することをおすすめします： [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

フォークしたリポジトリで次を選択します： **Code -> Codespaces -> New on main**

![codespaceを作成するボタンが表示されたダイアログ](../../../translated_images/ja/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAIのサンプル用にシークレットを追加する

1. ⚙️ 歯車アイコン -> Command Pallete -> Codespaces : Manage user secret -> Add a new secretを選択します。
2. 名前をOPENAI_API_KEYにし、キーを貼り付けて保存します。

次のレッスンでは、 [レッスン17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)のAPIキー設定手順をスキップしてください。このレッスンのPythonおよび.NETサンプルでは、FoundryプロジェクトでMicrosoft Entra IDによるサインインを使用します。Python 3.11以降または.NET 8 SDK以降を含め、レッスン固有の依存関係と環境のセットアップに従ってください。

### 3. 次のステップ

| やりたいこと          | 移動先                                                                  |
|---------------------|-------------------------------------------------------------------------|
| レッスン1を始める      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| オフラインで作業する        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLMプロバイダーをセットアップする | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| 他の学習者と交流する | [Discordに参加する](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## トラブルシューティング


| 症状                                   | 対処法                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| コンテナのビルドが停止している > 10分            | **Codespaces ➜ 「Rebuild Container」**                            |
| `python: command not found`               | ターミナルが接続されていません。次をクリックしてください： **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAIからのエラー            | 誤っている / 期限切れ `OPENAI_API_KEY`                                |
| VS Codeに「Dev container mounting…」と表示される   | ブラウザーのタブを更新してください。Codespacesの接続が切れることがあります。   |
| Notebookのカーネルが見つからない                   | Notebookメニュー ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix系システムの場合：

   ```bash
   touch .env
   ```

   Windowsの場合：

   ```cmd
   echo . > .env
   ```

3. **次のファイルを編集する： `.env` ファイル**：テキストエディターで `.env` ファイルを開きます (VS Code、Notepad++、またはその他のエディターなど)。次の行をファイルに追加し、プレースホルダーを実際のMicrosoft Foundry Modelsのエンドポイントとキーに置き換えてください (取得方法については [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) を参照してください):

   > **注：** ホストされたモデルには [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) を使用してください。 [レッスン17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ではモデルのAPIキーではなくMicrosoft Entra IDを使用します。レッスン固有のセットアップに従ってください。

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. <strong>ファイルを保存する</strong>：変更を保存し、テキストエディターを閉じます。

5. **インストール： `python-dotenv`**：まだインストールしていない場合は、 `python-dotenv` パッケージをインストールする必要があります。これにより、次のファイルから環境変数をPythonアプリケーションに読み込めます： `.env` 。インストールには次を使用できます： `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Pythonスクリプトで環境変数を読み込む**：Pythonスクリプトで、次のパッケージを使用して `python-dotenv` 環境変数を次のファイルから読み込みます： `.env` 。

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

以上です! 次のファイルを作成し、 `.env` Microsoft Foundry Modelsの認証情報を追加して、Pythonアプリケーションに読み込むことができました。

## 自分のコンピューターでローカルに実行する方法

Pythonのサンプルをローカルで実行するには、 [Pythonをインストール](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) し、各レッスンの要件を確認してください。レッスン17にはPython 3.11以降とレッスン固有の依存パッケージが必要です。.NET版を使う場合は、.NET 8 SDK以降が必要です。

次に、リポジトリを使用するためにクローンします：

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

すべてをチェックアウトしたら、始めることができます!

## 任意の手順

### Minicondaのインストール

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) は、次のツールやPython、およびいくつかのパッケージをインストールするための軽量なインストーラーです： [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)。
Conda自体はパッケージマネージャーで、Pythonのさまざまな [<strong>仮想環境</strong>](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) やパッケージを簡単にセットアップし、切り替えることができます。また、次の方法では入手できないパッケージのインストールにも便利です： `pip`.

セットアップには、 [MiniCondaインストールガイド](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) を参照してください。

Minicondaをインストールしたら、次をクローンする必要があります： [リポジトリ](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (まだクローンしていない場合)

次に、仮想環境を作成する必要があります。Condaで作成するには、新しい環境ファイルを作成します (_environment.yml_)。Codespacesを使用している場合は、このファイルを次のディレクトリ内に作成します： `.devcontainer` 。つまり、 `.devcontainer/environment.yml`.

環境ファイルに以下の内容を記述してください：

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

condaの使用時にエラーが発生する場合は、ターミナルで次のコマンドを実行してMicrosoft AI Librariesを手動でインストールできます。

```
conda install -c microsoft azure-ai-ml
```

環境ファイルには必要な依存パッケージを指定します。 `<environment-name>` はConda環境に付ける名前を表し、 `<python-version>` は使用するPythonのバージョンを表します。レッスン17では、 `3.11` 以降を選択し、この汎用環境だけに頼らず、レッスン固有の要件をインストールしてください。

設定が完了したら、コマンドライン/ターミナルで以下のコマンドを実行してConda環境を作成できます

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

問題が発生した場合は、 [Conda環境ガイド](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) を参照してください。

### Pythonサポート拡張機能を使用したVisual Studio Codeの利用

このコースでは、 [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) エディターに、 [Pythonサポート拡張機能](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) をインストールして使用することをおすすめします。ただし、これは推奨事項であり、必須ではありません。

> <strong>注</strong>：VS Codeでコースのリポジトリを開くと、プロジェクトをコンテナ内にセットアップすることもできます。これは、コースのリポジトリ内にある [特別な `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ディレクトリによるものです。詳しくは後述します。

> <strong>注</strong>：ディレクトリをクローンしてVS Codeで開くと、Pythonサポート拡張機能のインストールが自動的に提案されます。

> <strong>注</strong>：VS Codeがリポジトリをコンテナ内で開き直すよう提案した場合は、ローカルにインストールされたPythonを使用するために、この提案を断ってください。

### ブラウザーでJupyterを使用する

ブラウザー内の [Jupyter環境](https://jupyter.org?WT.mc_id=academic-105485-koreyst) を使ってプロジェクトに取り組むこともできます。クラシックJupyterと [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) はいずれも、自動補完やコードのハイライトなどの機能を備えた快適な開発環境を提供します。

Jupyterをローカルで起動するには、ターミナル/コマンドラインでコースのディレクトリに移動し、次を実行します：

```bash
jupyter notebook
```

または

```bash
jupyterhub
```

これによりJupyterインスタンスが起動し、アクセス用のURLがコマンドラインウィンドウに表示されます。

URLにアクセスすると、コースの概要が表示され、任意の `*.ipynb` ファイルに移動できます。例えば、 `08-building-search-applications/python/oai-solution.ipynb`.

### コンテナ内での実行

コンピューターやCodespaceにすべてをセットアップする代わりに、次を使用する方法もあります： [コンテナ](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)。コースリポジトリ内の特別な `.devcontainer` フォルダーにより、VS Codeはプロジェクトをコンテナ内にセットアップできます。Codespaces以外ではDockerのインストールが必要で、多少の作業も伴うため、コンテナの使用経験がある方にのみおすすめします。

GitHub Codespacesの使用時にAPIキーを安全に管理する最良の方法の一つは、Codespace Secretsを使用することです。詳しくは、 [Codespacesのシークレット管理](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) ガイドを参照してください。


## レッスンと技術要件

このコースには、生成AIの概念を説明する「Learn」レッスンと、可能な限り **Python** および **TypeScript** の両方で実践的なコード例を紹介する「Build」レッスンがあります。

コーディングのレッスンでは、Microsoft FoundryのAzure OpenAIを使用します。AzureサブスクリプションとAPIキーが必要です。アクセスは開放されており、申請は不要です。次の操作を行い、 [Microsoft Foundryリソースを作成してモデルをデプロイ](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) すると、エンドポイントとキーを取得できます。

各コーディングレッスンには、 `README.md` ファイルも含まれており、何も実行せずにコードと出力を確認できます。

## Azure OpenAI Serviceを初めて使用する場合

Azure OpenAI Serviceを初めて使用する場合は、次のガイドに従ってください： [Azure OpenAI Serviceリソースの作成とデプロイ。](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI APIを初めて使用する場合

OpenAI APIを初めて使用する場合は、次のガイドに従ってください： [インターフェースの作成と使用。](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## 他の学習者と交流する

公式の [AI Community Discordサーバー](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) には、他の学習者と交流するためのチャンネルがあります。同じ志を持つ起業家、開発者、学生、生成AIのスキルアップを目指す人々とつながる絶好の機会です。

[![Discordチャンネルに参加する](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

プロジェクトチームもこのDiscordサーバーに参加し、学習者をサポートします。

## 貢献する

このコースはオープンソースの取り組みです。改善できる箇所や問題を見つけた場合は、次を作成するか、 [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) 次に報告してください： [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

プロジェクトチームはすべての貢献を確認します。オープンソースへの貢献は、生成AI分野でのキャリアを築く素晴らしい方法です。

ほとんどの貢献では、貢献者ライセンス契約 (CLA) への同意が必要です。これは、貢献内容を使用する権利を当方に付与する権限があり、実際に付与することを宣言するものです。詳しくは次をご覧ください： [CLA（貢献者ライセンス契約）のウェブサイト](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

重要：このリポジトリのテキストを翻訳する際は、機械翻訳を使用しないでください。翻訳はコミュニティで検証するため、十分に習熟している言語の翻訳にのみご協力ください。

プルリクエストを送信すると、CLA-botがCLAの提出が必要かどうかを自動的に判断し、PRに適切な情報を付けます (ラベルやコメントなど)。botの指示に従ってください。この手続きは、当方のCLAを使用するすべてのリポジトリを通じて一度だけ必要です。

このプロジェクトは、 [Microsoftオープンソース行動規範](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)を採用しています。詳しくは行動規範のFAQを読むか、追加の質問や意見を次の宛先にお送りください： [opencodeへのメール](mailto:opencode@microsoft.com) 。

## さあ、始めましょう

コースを進めるために必要な手順が完了したので、まずは次の内容から始めましょう： [生成AIとLLMの紹介](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->