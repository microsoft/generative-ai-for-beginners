# テキスト生成アプリケーションの構築

[![テキスト生成アプリケーションの構築](../../../translated_images/ja/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(上の画像をクリックすると、このレッスンの動画を視聴できます)_

これまでのカリキュラムで、プロンプトのような基本概念や、「プロンプトエンジニアリング」と呼ばれる専門分野について学びました。ChatGPT、Office 365、Microsoft Power Platformなど、対話できる多くのツールでは、プロンプトを使って目的を達成できます。

このような体験をアプリに追加するには、プロンプトや補完などの概念を理解し、使用するライブラリを選ぶ必要があります。この章ではまさにそれを学びます。

## はじめに

この章では、次のことを学びます。

- openaiライブラリとその基本概念について学ぶ。
- openaiを使ってテキスト生成アプリを構築する。
- プロンプト、temperature、トークンなどの概念を使ってテキスト生成アプリを構築する方法を理解する。

## 学習目標

このレッスンを終えると、次のことができるようになります。

- テキスト生成アプリとは何かを説明する。
- openaiを使ってテキスト生成アプリを構築する。
- 使用するトークン数やtemperatureをアプリで設定し、出力に変化を持たせる。

## テキスト生成アプリとは

通常、アプリを構築する際には、次のような何らかのインターフェイスを設けます。

- コマンドベース。コンソールアプリはその典型で、コマンドを入力するとタスクが実行されます。例えば、 `git` はコマンドベースのアプリです。
- ユーザーインターフェイス (UI)。一部のアプリにはグラフィカルユーザーインターフェイス (GUI) があり、ボタンのクリック、テキストの入力、選択肢の選択などができます。

### コンソールアプリとUIアプリの制約

コマンドを入力するコマンドベースのアプリと比較してみましょう。

- <strong>制約がある</strong>. どんなコマンドでも入力できるわけではなく、アプリがサポートするコマンドしか使えません。
- <strong>言語が限定される</strong>. 多くの言語をサポートするアプリもありますが、言語のサポートを追加できる場合でも、通常は特定の言語向けに構築されています。

### テキスト生成アプリの利点

では、テキスト生成アプリはどう違うのでしょうか。

テキスト生成アプリは柔軟性が高く、決まったコマンドや特定の入力言語に制限されません。代わりに、自然言語を使ってアプリと対話できます。また、従来のアプリではデータベース内の情報に制限されることがありますが、テキスト生成アプリでは、膨大な情報で学習されたデータソースと対話できるという利点もあります。

### テキスト生成アプリで何を構築できるか

さまざまなものを構築できます。例えば次のようなものです。

- <strong>チャットボット</strong>. 自社やその製品などのトピックに関する質問に答えるチャットボットは、適した用途です。
- <strong>ヘルパー</strong>. LLMは、テキストの要約、テキストからの知見の抽出、履歴書などの文章の生成を得意としています。
- <strong>コードアシスタント</strong>. 使用する言語モデルによっては、コードの記述を支援するコードアシスタントを構築できます。例えば、GitHub CopilotやChatGPTなどの製品を使って、コードの記述を支援してもらえます。

## 始めるには

まずLLMと連携する方法を選ぶ必要があります。通常、次の2つのアプローチがあります。

- APIを使う。プロンプトを含むWebリクエストを作成し、生成されたテキストを受け取ります。
- ライブラリを使う。ライブラリはAPI呼び出しをカプセル化し、使いやすくします。

Microsoft Foundryでは、デプロイ前に次の手順に従ってください。 [プロバイダーとライフサイクルのセットアップ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
次の [スタンドアロンのPythonレシピサンプル](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
は、許可されたリソースキーまたは [キーレスのMicrosoft Entra ID認証をサポートします](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
この認証方式の切り替えは、このスクリプトにのみ適用されます。ノートブックと
TypeScriptの例では、引き続き文書化されたキーによる設定を使用します。

## ライブラリ/SDK

LLMを扱うためのよく知られたライブラリには、次のようなものがあります。

- **openai**, このライブラリを使うと、モデルへの接続とプロンプトの送信を簡単に行えます。

さらに、より高いレベルで動作するライブラリもあります。

- **Langchain**. Langchainはよく知られており、Pythonをサポートしています。
- **Semantic Kernel**. Semantic KernelはMicrosoftのライブラリで、C#、Python、Javaをサポートしています。

## openaiを使った最初のアプリ

最初のアプリの構築方法、必要なライブラリ、作業量などを見ていきましょう。

### openaiのインストール

OpenAIやAzure OpenAIと対話するためのライブラリは多数あります。また、C#、Python、JavaScript、Javaなど、多くのプログラミング言語を使用できます。ここでは次の `openai` Pythonライブラリを選んだので、インストールには `pip` を使います。

```bash
pip install openai
```

### リソースの作成

次の手順を実行する必要があります。

- Azureでアカウントを作成します。 [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAIへのアクセス権を取得します。次の場所にアクセスして、 [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) アクセスを申請します。

  > [!NOTE]
  > 執筆時点では、Azure OpenAIへのアクセスには申請が必要です。

- Pythonをインストールします。 <https://www.python.org/>
- Azure OpenAI Serviceリソースを作成します。方法については次のガイドを参照してください。 [リソースの作成](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### APIキーとエンドポイントの確認

ここで、使用するAPIキーを `openai` ライブラリに指定する必要があります。APIキーを確認するには、Azure OpenAIリソースの「Keys and Endpoint」セクションに移動し、「Key 1」の値をコピーします。

![Azure PortalのKeys and Endpointリソース画面](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

この情報をコピーしたので、ライブラリがそれを使用するように設定しましょう。

> [!NOTE]
> APIキーはコードから分離しておくことをおすすめします。環境変数を使うことで分離できます。
>
> - 環境変数 `OPENAI_API_KEY` にAPIキーを設定します。
>   `export OPENAI_API_KEY='sk-...'`

### Azureの設定

Azure OpenAI (現在はMicrosoft Foundryの一部)を使用している場合の設定方法は次のとおりです。標準の `OpenAI` クライアントをAzure OpenAIの `/openai/v1/` エンドポイントに向けて使用します。これはResponses APIで動作し、次のものは必要ありません。 `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

上記では次の項目を設定しています。

- `api_key`：Azure PortalまたはMicrosoft Foundryポータルで確認できるAPIキーです。
- `base_url`：末尾に `/openai/v1/` を追加したFoundryリソースのエンドポイントです。安定版のv1エンドポイントはOpenAIとAzure OpenAIの両方で動作し、次の管理は不要です。 `api_version` の管理。

> [!NOTE] > `os.environ` は環境変数を読み取ります。次のような環境変数を読み取るために使用できます。 `AZURE_OPENAI_API_KEY` および `AZURE_OPENAI_ENDPOINT`。これらの環境変数は、ターミナルで設定するか、次のようなライブラリを使用して設定します。 `dotenv`.

## テキストの生成

テキストを生成するには、Responses APIを次の `responses.create` メソッド経由で使用します。次に例を示します。

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

上記のコードでは、使用するモデルとプロンプトを渡してレスポンスを作成します。次に、生成されたテキストを次の方法で出力します。 `response.output_text`.

### 複数ターンの会話

Responses APIは、単一ターンのテキスト生成にも複数ターンのチャットボットにも適しています。メッセージのリストを次の項目に渡して、 `input` 会話を組み立てます。

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

この機能については後の章で詳しく説明します。

## 演習 - 最初のテキスト生成アプリ

openaiのセットアップと設定を学んだので、最初のテキスト生成アプリを構築しましょう。次の手順に従ってください。

1. 仮想環境を作成し、openaiをインストールします。

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Windowsを使用している場合は、次のコマンドを入力します。 `venv\Scripts\activate` 次のコマンドの代わりに使用します。 `source venv/bin/activate`.

   > [!NOTE]
   > 次の場所にアクセスしてAzure OpenAIキーを確認します。 [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) で次を検索し、 `Open AI` 次を選択して、 `Open AI resource` さらに次を選択し、 `Keys and Endpoint` 次の値をコピーします。 `Key 1` の値。

1. 次の _app.py_ ファイルを作成し、以下のコードを記述します。

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > 通常のOpenAIを使用している場合 (Azureではない場合)は、次を使用します。 `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (次は不要です。 `base_url`) また、デプロイ名の代わりに次のようなモデル名を渡します。 `gpt-6-luna` 次を確認してください。 [プロバイダー固有のライフサイクルの確認](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)。Azureと直接利用するOpenAIではスケジュールが異なります。

   次のような出力が表示されるはずです。

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## 用途に応じたさまざまな種類のプロンプト

ここまでで、プロンプトを使ってテキストを生成する方法を学びました。また、変更を加えてさまざまな種類のテキストを生成できるプログラムも実行できました。

プロンプトはあらゆる種類のタスクに使用できます。例えば次のようなものです。

- <strong>特定の種類のテキストの生成</strong>. 例えば、詩やクイズの問題などを生成できます。
- <strong>情報の検索</strong>. プロンプトを使って、例えば「Web開発でCORSとは何を意味しますか？」のように情報を調べることができます。
- <strong>コードの生成</strong>. プロンプトを使って、メールアドレスの検証に使う正規表現などのコードを生成できます。Webアプリのようなプログラム全体を生成することもできます。

## より実用的なユースケース：レシピジェネレーター

家にある食材で何か料理を作りたいと想像してください。そのためにはレシピが必要です。レシピを探すには、検索エンジンを使う方法もあれば、LLMを使う方法もあります。

次のようなプロンプトを書くことができます。

> 「次の食材を使った料理のレシピを5つ教えてください：鶏肉、じゃがいも、にんじん。各レシピに使用する材料をすべて列挙してください」

上記のプロンプトに対して、次のような回答が得られるかもしれません。

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

これで何を作るか分かりました。さらに次のような改善を加えると便利です。

- 嫌いな食材やアレルギーのある食材を除外する。
- すべての材料が家にそろっていない場合に備えて、買い物リストを作成する。

これらに対応するため、次の追加プロンプトを入力してみましょう。

> 「にんにくにアレルギーがあるので、にんにくを使ったレシピを除外し、別のものに置き換えてください。また、鶏肉、じゃがいも、にんじんはすでに家にあることを考慮して、レシピの買い物リストを作成してください」

すると、次のような新しい結果が得られます。

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

にんにくを使わない5つのレシピと、家にある食材を考慮した買い物リストが得られました。

## 演習 - レシピジェネレーターの構築

シナリオを試したので、その内容に合ったコードを書いてみましょう。次の手順に従ってください。

1. 既存の _app.py_ ファイルを出発点として使用します。
1. 次の `prompt` 変数を探し、そのコードを以下のように変更します。

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   コードを実行すると、次のような出力が表示されるはずです。

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > 注：LLMは非決定的であるため、プログラムを実行するたびに異なる結果が得られる場合があります。

   では、さらに改善する方法を見てみましょう。食材やレシピの数を調整・変更できるよう、コードに柔軟性を持たせます。

1. 次のようにコードを変更しましょう。

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   コードのテスト実行は次のようになります。

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### フィルターと買い物リストを追加して改善する

これでレシピを生成できるアプリが動作するようになりました。レシピの数と使用する食材の両方をユーザーから入力できるため、柔軟性もあります。

さらに改善するために、次の機能を追加します。

- <strong>食材の除外</strong>. 嫌いな食材やアレルギーのある食材を除外できるようにします。そのために、既存のプロンプトを編集し、次のように末尾にフィルター条件を追加します。

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  上記では、次の項目を `{filter}` プロンプトの末尾に追加し、ユーザーからフィルターの値も受け取っています。

  プログラム実行時の入力例は、次のようになります。

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  このように、牛乳を含むレシピはすべて除外されています。ただし、乳糖不耐症の場合はチーズを含むレシピも除外したいかもしれないので、明確に指定する必要があります。

- <strong>買い物リストの作成</strong>. 家にすでにある食材を考慮した買い物リストを作成します。

  この機能については、1つのプロンプトですべてを処理する方法と、2つのプロンプトに分ける方法があります。後者を試してみましょう。ここではプロンプトを追加しますが、それを機能させるには、前のプロンプトの結果を後のプロンプトのコンテキストとして追加する必要があります。

  最初のプロンプトの結果を出力するコードの部分を探し、その下に次のコードを追加します。

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  次の点に注目してください。

  1. 最初のプロンプトの結果を新しいプロンプトに追加して、新しいプロンプトを作成します。

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. 新しいリクエストを作成しますが、最初のプロンプトで指定したトークン数も考慮します。今回は次のように指定します `max_output_tokens` は1200です。

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     このコードを実行すると、次のような出力が得られます。

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## セットアップを改善する

ここまでで、動作するコードはできましたが、さらに改善するために調整したい点がいくつかあります。たとえば、次のようなことを行います。

- <strong>シークレットをコードから分離する</strong>, APIキーなどです。シークレットをコードに含めるべきではありません。安全な場所に保管する必要があります。シークレットをコードから分離するには、環境変数や、 `python-dotenv` ファイルから読み込むためのライブラリを使用できます。コードでは次のようになります。

  1. 次の内容の `.env` ファイルを作成します。

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Microsoft Foundry の Azure OpenAI を使用する場合は、代わりに次の環境変数を設定する必要があります。

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     コードでは、次のように環境変数を読み込みます。

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- <strong>トークンの長さについて</strong>. 必要なテキストを生成するために、トークンをいくつ使う必要があるかを考えるべきです。トークンには費用がかかるため、可能な限り使用するトークン数を節約しましょう。たとえば、プロンプトを工夫してトークン数を減らせないでしょうか。

  使用するトークン数を変更するには、 `max_output_tokens` パラメーターを使います。たとえば、100トークンを使いたい場合は、次のようにします。

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **temperature を試してみる**. これまで説明していませんでしたが、temperature はプログラムの動作を左右する重要な要素です。temperature の値が高いほど、出力はランダムになります。反対に、値が低いほど、出力は予測しやすくなります。出力に変化を持たせたいかどうかを考えてみましょう。

  temperature を変更するには、 `temperature` パラメーターを使います。たとえば、temperature を0.5にしたい場合は、次のようにします。

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > 値が1.0に近いほど、出力のばらつきが大きくなることに注意してください。

- <strong>サンプリングの設定はモデルと推論設定によって異なる</strong>. これらの例では `gpt-6-luna` を使い、推論を無効にしています。 `githubmodels-*` temperature のノートブックと JavaScript のサンプルでは Chat Completions を使うため、代わりに `reasoning_effort="none"` と `max_completion_tokens` を設定します。temperature を比較するときは、この設定を使ってください。以前の `gpt-5-mini` サンプルではこれらのサンプリング制御に対応しておらず、以前ホストされていた Llama の選択肢は、今回のレビュー対象期間より前に提供終了となります。推論を有効にしてモデルを実行する場合は、次の設定を使ってください。
  - <strong>プロンプトエンジニアリング</strong> 明確な指示、例、構造化された出力 (レッスンを参照 [04 - Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) は、以前サンプリング設定が担っていた役割を果たします。
  - <strong>推論の制御</strong> 推論の強度などのパラメーターや、/推論の深さとレイテンシー、コストとのバランスを取る詳細度を調整します。

  モデルを切り替える前に、 [GPT-6 のパラメーターに関するガイダンス](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) と [Azure の推論サポート](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) を確認してください。推論に対応したモデルが、必ずしもサンプリング制御を受け付けるとは限りません。トークン数の上限には推論トークンも含まれるため、目に見える出力のための余地を確保できるよう、これらの短い演習では推論を無効にしています。

## 課題

この課題では、自由に作るものを選べます。

次のようなアイデアがあります。

- レシピ生成アプリをさらに改善してみましょう。temperature の値やプロンプトをいろいろ試して、どんなものができるか確かめてください。
- 「学習仲間」を作ってみましょう。このアプリは、たとえば Python などのトピックについて質問に答えられるものにします。「Python のあるトピックとは何ですか？」のようなプロンプトを使ったり、特定のトピックのコードを見せるよう指示したりできます。
- 歴史ボットを作って歴史を生き生きとしたものにしましょう。ボットに特定の歴史上の人物を演じるよう指示し、その人物の生涯や時代について質問します。

## 解答例

### 学習仲間

以下はプロンプトのひな形です。これを使って、自分の好みに合わせて調整してみましょう。

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### 歴史ボット

次のようなプロンプトを使えます。

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## 理解度チェック

temperature の概念は何をするものですか？

1. 出力のランダムさを制御します。
1. 応答の長さを制御します。
1. 使用するトークン数を制御します。

## 🚀 チャレンジ

課題に取り組むときは、temperature を変えて、0、0.5、1に設定してみましょう。0が最も変化が少なく、1が最も変化が大きいことを覚えておいてください。あなたのアプリには、どの値が最適でしょうか？

## よくできました! 学習を続ける

このレッスンを終えたら、 [Generative AI Learning コレクション](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) を確認して、生成 AI に関する知識をさらに深めましょう!

レッスン7に進み、 [チャットアプリケーションの構築](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->