# このコースを始める

このコースを始めて、生成 AI を使って何を作りたいと思うか、インスピレーションを得ていただけることをとても楽しみにしています!

確実に学習を進められるよう、このページではセットアップ手順、技術要件、必要に応じてサポートを受ける方法を説明します。

## セットアップ手順

このコースを始めるには、次の手順を完了してください。

### 1. このリポジトリをフォークする

[このリポジトリ全体をフォークして](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) 自分の GitHub アカウントにコピーすると、コードを変更して課題に取り組めます。また、 [このリポジトリにスターを付けると (🌟) このリポジトリ](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) や関連リポジトリを見つけやすくなります。

### 2. Codespace を作成する

コードの実行時に依存関係の問題が起きないよう、このコースは [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

フォークしたリポジトリで、 **コード -> Codespaces -> main で新規作成**

![Codespace を作成するボタンが表示されたダイアログ](../../../translated_images/ja/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI のサンプル用のシークレットを追加する

1. ⚙️ 歯車アイコン -> コマンド パレット -> Codespaces : ユーザー シークレットの管理 -> 新しいシークレットを追加。
2. 名前 OPENAI_API_KEY, キーを貼り付けて、保存します。

レッスン17では [レッスン17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), この API キーの手順はスキップしてください。Python と .NET のサンプルでは、Foundry プロジェクトで Microsoft Entra ID によるサインインを使用します。Python 3.12 以降（ (3.14.11 を推奨) ）、または .NET 8 SDK 以降を含め、レッスン独自の依存関係と環境のセットアップに従ってください。

### 3. 次は何をしますか？

| やりたいこと…          | 移動先…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| レッスン1を始める      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| オフラインで作業する        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM プロバイダーをセットアップする | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| ほかの受講者と交流する | [Discord に参加する](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## トラブルシューティング


| 症状                                   | 対処法                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| コンテナーのビルドが止まる > 10分            | **Codespaces ➜ 「コンテナーを再ビルド」”**                            |
| `python: command not found`               | ターミナルが接続されない場合は、クリック **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI の            | 間違った / 期限切れ `OPENAI_API_KEY`                                |
| VS Code に「開発コンテナーをマウントしています…」と表示される   | ブラウザーのタブを更新してください。Codespaces では接続が失われることがあります   |
| ノートブックのカーネルが見つからない                   | ノートブック メニュー ➜ **カーネル ▸ カーネルの選択 ▸ Python 3**           |

   Unix 系システムの場合：

   ```bash
   touch .env
   ```

   Windows の場合：

   ```cmd
   echo . > .env
   ```

3. **を編集します `.env` ファイル**: を開きます `.env` ファイルをテキスト エディターで開きます (例：VS Code、Notepad++、その他任意のエディター)。プレースホルダーを実際の Microsoft Foundry Models のエンドポイントとキーに置き換えて、次の行をファイルに追加します (取得方法については [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) を参照してください):

   > **注:** ホスト型モデルには [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) を使用してください。 [レッスン17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ではモデル API キーではなく Microsoft Entra ID を使用します。レッスン内のセットアップ手順に従ってください。

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. <strong>ファイルを保存する</strong>: 変更を保存し、テキスト エディターを閉じます。

5. **インストールする `python-dotenv`**: まだインストールしていない場合は、 `python-dotenv` パッケージをインストールして、環境変数を `.env` ファイルから Python アプリケーションに読み込む必要があります。次の方法でインストールできます `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Python スクリプトで環境変数を読み込む**: Python スクリプトで、 `python-dotenv` パッケージを使用して、 `.env` ファイルから環境変数を読み込みます：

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

これで完了です! 正常に `.env` ファイルを作成し、Microsoft Foundry Models の認証情報を追加して、Python アプリケーションに読み込めました。

## お使いのコンピューターでローカル実行する方法

Python のサンプルをローカルで実行するには、 [Python 3.14.11 をインストールし](https://www.python.org/downloads/release/python-31411/) 、 [ローカル セットアップ ガイド](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)に従ってください。コースで必要な Python の最低バージョンは 3.12 です。レッスン17には独自の依存関係があり、.NET を使う場合は .NET 8 SDK 以降が必要です。

次に、リポジトリを使うには、クローンする必要があります：

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

必要なものをすべてチェックアウトしたら、作業を始められます!

## 任意の手順

### Miniconda のインストール

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) は、 [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)や Python、およびいくつかのパッケージをインストールするための軽量インストーラーです。
Conda はパッケージ マネージャーで、複数の Python [<strong>仮想環境</strong>](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) やパッケージを簡単にセットアップして切り替えられます。また、通常の方法では入手できないパッケージをインストールする際にも便利です `pip`.

セットアップするには、 [MiniConda のインストール ガイド](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) に従ってください。

Miniconda をインストールしたら、まだの場合は [リポジトリ](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (をクローンする必要があります)

用意されている `.devcontainer/environment.yml` ファイルを使用してください。Conda の
チャネルで入手可能な最新の Python 3.14 パッチ バージョンが選択されます `defaults` ：

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda のリリースは Python.org より遅れる場合があります。Python 3.14.11 を正確に使用するには、
にあるネイティブ Python の手順に従ってください [ローカル セットアップ ガイド](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
独自の要件ファイルがあるレッスンでは、別の環境を作成し、
SDK の構成を混在させずに、その要件をインストールしてください。

準備ができたら、以下のコマンドをコマンド ライン/ターミナル

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

問題が発生した場合は、 [Conda 環境ガイド](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) を参照してください。

### Python サポート拡張機能を使用して Visual Studio Code を使う

このコースでは、 [Visual Studio Code (（VS Code）)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) エディターに [Python サポート拡張機能](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) をインストールして使用することをお勧めします。ただし、これは推奨事項であり、必須ではありません

> <strong>注</strong>: VS Code でコースのリポジトリを開くと、コンテナー内にプロジェクトをセットアップする選択肢が表示されます。これは、コースのリポジトリに [特殊な `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ディレクトリがあるためです。詳細は後述します。

> <strong>注</strong>: リポジトリをクローンして VS Code で開くと、Python サポート拡張機能のインストールが自動的に提案されます。

> <strong>注</strong>: VS Code からリポジトリをコンテナー内で再度開くよう提案された場合は、ローカルにインストールされた Python を使うため、この要求を拒否してください。

### ブラウザーで Jupyter を使う

プロジェクトは、 [Jupyter 環境](https://jupyter.org?WT.mc_id=academic-105485-koreyst) を使ってブラウザー上で直接作業することもできます。クラシック Jupyter と [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) はどちらも、オートコンプリートやコードのハイライトなどの機能を備えた、使いやすい開発環境を提供します。

Jupyter をローカルで起動するには、ターミナル/コマンド ラインを開き、コースのディレクトリに移動して、次を実行します：

```bash
jupyter notebook
```

または

```bash
jupyterhub
```

これにより Jupyter が起動し、アクセスするための URL がコマンド ライン ウィンドウに表示されます。

URL にアクセスすると、コースの概要が表示され、任意の `*.ipynb` ファイルに移動できます。例： `08-building-search-applications/python/oai-solution.ipynb`.

### コンテナーで実行する

コンピューターや Codespace ですべてをセットアップする代わりに、 [コンテナー](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)を使う方法があります。コースのリポジトリにある特殊な `.devcontainer` フォルダーを使うと、VS Code でプロジェクトをコンテナー内にセットアップできます。Codespaces 以外で利用するには Docker のインストールが必要で、率直に言って多少手間がかかるため、コンテナーの使用経験がある方にのみお勧めします。

GitHub Codespaces を使用する際に API キーを安全に保つ最良の方法の一つは、Codespace Secrets を使用することです。詳しくは、 [Codespaces シークレット管理](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) ガイドを参照してください。


## レッスンと技術要件

このコースには、生成 AI の概念を説明する「学ぶ」レッスンと、実践的なコード例に取り組む「作る」レッスンがあり、可能な場合は **Python** と **TypeScript** の両方を使用します。

コーディングのレッスンでは、Microsoft Foundry の Azure OpenAI を使用します。Azure サブスクリプションと API キーが必要です。申請不要で利用できるため、次の手順で [Microsoft Foundry リソースを作成してモデルをデプロイ](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) し、エンドポイントとキーを取得できます。

各コーディング レッスンには、 `README.md` ファイルも含まれており、実行しなくてもコードと出力を確認できます。

## Azure OpenAI サービスを初めて使う

Azure OpenAI サービスを初めて利用する場合は、次のガイドに従って [Azure OpenAI サービスのリソースを作成し、デプロイしてください。](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API を初めて使う

OpenAI API を初めて利用する場合は、次のガイドに従って [インターフェイスを作成して使用してください。](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## ほかの受講者と交流する

公式の [AI コミュニティ Discord サーバー](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) に、ほかの受講者と交流するためのチャンネルを作成しました。生成 AI のスキルを高めたい起業家、開発者、学生、その他の方々とつながる絶好の機会です。

[![Discord チャンネルに参加する](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

プロジェクト チームもこの Discord サーバーに参加し、受講者をサポートします。

## 貢献する

このコースはオープンソースの取り組みです。改善できる点や問題を見つけた場合は、 [プルリクエスト](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) を作成するか、 [GitHub の issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

を登録してください。プロジェクト チームがすべての貢献を確認します。オープンソースへの貢献は、生成 AI 分野でキャリアを築く素晴らしい方法です。

ほとんどの貢献では、コントリビューター ライセンス契約 (（CLA）) への同意が必要です。これは、貢献内容を使用する権利を当社に付与する権利をあなたが有しており、実際にその権利を付与することを宣言するものです。詳しくは、 [CLA（コントリビューター ライセンス契約）のウェブサイト](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

重要：このリポジトリのテキストを翻訳する際は、機械翻訳を使用しないでください。翻訳はコミュニティで確認しますので、十分な語学力のある言語の翻訳にのみご協力ください。

プルリクエストを送信すると、CLA ボットが CLA の提出が必要かどうかを自動的に判断し、適切な情報を PR に追加します (例：ラベル、コメント)。ボットの指示に従ってください。CLA への同意は、当社の CLA を採用しているすべてのリポジトリで一度行うだけです。

このプロジェクトでは、 [Microsoft オープンソース行動規範](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)を採用しています。詳しくは行動規範の FAQ を読むか、 [opencode にメールでお問い合わせください](mailto:opencode@microsoft.com) 追加の質問やコメントがある場合は、

## さあ、始めましょう

このコースを受講するために必要な手順が完了しました。では、 [生成 AI と LLM の概要](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->