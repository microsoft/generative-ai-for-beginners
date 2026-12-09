# テキスト生成アプリケーションの構築

[![テキスト生成アプリケーションの構築](../../../translated_images/ja/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(上の画像をクリックして、このレッスンの動画を見る)_

このカリキュラムではこれまで、プロンプトのような中核的な概念や、「プロンプトエンジニアリング」という一つの分野があることを見てきました。ChatGPT、Office 365、Microsoft Power Platformなど、利用できる多くのツールは、プロンプトを使って目的を達成することをサポートしています。

このような体験をアプリに追加するには、プロンプトや補完などの概念を理解し、使用するライブラリを選ぶ必要があります。この章では、まさにそれを学びます。

## はじめに

この章では、以下を学びます。

- openaiライブラリとその中核的な概念を学びます。
- openaiを使ってテキスト生成アプリを構築します。
- プロンプト、温度、トークンなどの概念をテキスト生成アプリの構築にどう活用するかを理解します。

## 学習目標

このレッスンの終了時には、以下ができるようになります。

- テキスト生成アプリとは何かを説明する。
- openaiを使ってテキスト生成アプリを構築する。
- アプリが使用するトークン数を増減し、温度を変更して、さまざまな出力を得られるように設定する。

## テキスト生成アプリとは？

通常、アプリを構築するときには、以下のような何らかのインターフェイスを用意します。

- コマンドベース。コンソールアプリは、コマンドを入力してタスクを実行する典型的なアプリです。例えば、 `git` はコマンドベースのアプリです。
- ユーザーインターフェイス (UI)。アプリによってはグラフィカルユーザーインターフェイス (GUI) を備えており、ボタンのクリック、テキストの入力、オプションの選択などができます。

### コンソールアプリとUIアプリの制限

コマンドを入力するコマンドベースのアプリと比較してみましょう。

- <strong>制限がある</strong>。任意のコマンドを入力できるわけではなく、アプリがサポートするコマンドしか使えません。
- <strong>言語が限定される</strong>。多くの言語をサポートするアプリもありますが、言語のサポートを追加できる場合でも、アプリは通常、特定の言語向けに構築されています。

### テキスト生成アプリの利点

では、テキスト生成アプリはどのように違うのでしょうか？

テキスト生成アプリはより柔軟で、決まったコマンドや特定の入力言語に制限されません。代わりに、自然言語を使ってアプリとやり取りできます。もう一つの利点は、膨大な情報コーパスで学習されたデータソースとやり取りできることです。一方、従来のアプリでは、データベース内の情報に制限されることがあります。

### テキスト生成アプリで何を構築できる？

さまざまなものを構築できます。例えば、以下のようなものです。

- <strong>チャットボット</strong>。自社やその製品などに関する質問に答えるチャットボットは、適した活用例です。
- <strong>ヘルパー</strong>。LLMは、テキストの要約、テキストからの洞察の抽出、履歴書などのテキストの作成を得意としています。
- <strong>コードアシスタント</strong>。使用する言語モデルに応じて、コードの作成を支援するコードアシスタントを構築できます。例えば、GitHub CopilotやChatGPTのような製品を使って、コードの作成を支援してもらえます。

## どう始めればよい？

まず、LLMと連携する方法を見つける必要があります。通常、以下の2つの方法があります。

- APIを使う。プロンプトを含むWebリクエストを作成し、生成されたテキストを受け取ります。
- ライブラリを使う。ライブラリはAPI呼び出しをカプセル化し、使いやすくします。

## ライブラリ/SDK

LLMを扱うためのよく知られたライブラリには、次のようなものがあります。

- **openai**。このライブラリを使うと、モデルへの接続とプロンプトの送信が簡単になります。

また、より高いレベルで動作するライブラリには、次のようなものがあります。

- **Langchain**。Langchainはよく知られており、Pythonをサポートしています。
- **Semantic Kernel**。Semantic KernelはMicrosoftのライブラリで、C#、Python、Javaをサポートしています。

## openaiを使った最初のアプリ

最初のアプリをどのように構築するか、どのライブラリが必要か、どれくらいの作業が必要かなどを見ていきましょう。

### openaiのインストール

OpenAIやAzure OpenAIとやり取りするためのライブラリは数多くあります。また、C#、Python、JavaScript、Javaなど、多くのプログラミング言語を使用できます。今回は `openai` というPythonライブラリを使うことにしたので、 `pip` を使ってインストールします。

```bash
pip install openai
```

### リソースの作成

以下の手順を実行する必要があります。

- Azureでアカウントを作成します。 [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAIへのアクセス権を取得します。次の場所にアクセスし、 [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) アクセスを申請します。

  > [!NOTE]
  > 執筆時点では、Azure OpenAIへのアクセスを申請する必要があります。

- Pythonをインストールします。 <https://www.python.org/>
- Azure OpenAI Serviceリソースを作成しておきます。方法については、次のガイドを参照してください。 [リソースの作成](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### APIキーとエンドポイントの確認

ここで、 `openai` ライブラリに使用するAPIキーを指定する必要があります。APIキーを確認するには、Azure OpenAIリソースの「Keys and Endpoint」セクションに移動し、「Key 1」の値をコピーします。

![Azure PortalのKeys and Endpointリソースブレード](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

この情報をコピーしたので、ライブラリにこれを使用するよう指示しましょう。

> [!NOTE]
> APIキーはコードから分離しておくことをお勧めします。環境変数を使えば分離できます。
>
> - 環境変数 `OPENAI_API_KEY` にAPIキーを設定します。
>   `export OPENAI_API_KEY='sk-...'`

### Azureの構成設定

Azure OpenAI (現在はMicrosoft Foundryの一部)を使用している場合、以下のように構成を設定します。標準の `OpenAI` クライアントをAzure OpenAIの `/openai/v1/` エンドポイントに向けます。これはResponses APIで動作し、次のものを必要としません。 `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

上記では以下を設定しています。

- `api_key`。これはAzure PortalまたはMicrosoft Foundryポータルで確認できるAPIキーです。
- `base_url`。これはFoundryリソースのエンドポイントに `/openai/v1/` を追加したものです。安定版のv1エンドポイントはOpenAIとAzure OpenAIの両方で動作し、次の管理は不要です。 `api_version` 。

> [!NOTE] > `os.environ` は環境変数を読み取ります。これを使って、 `AZURE_OPENAI_API_KEY` や `AZURE_OPENAI_ENDPOINT`などの環境変数を読み取れます。これらの環境変数は、ターミナルで設定するか、次のようなライブラリを使って設定してください。 `dotenv`.

## テキストの生成

テキストを生成するには、Responses APIを `responses.create` メソッド経由で使用します。以下はその例です。

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

上記のコードでは、レスポンスを作成し、使用するモデルとプロンプトを渡しています。その後、生成されたテキストを次のプロパティを通じて出力します。 `response.output_text`.

### 複数ターンの会話

Responses APIは、単一ターンのテキスト生成にも、複数ターンのチャットボットにも適しています。会話を組み立てるには、メッセージのリストを `input` に指定します。

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

この機能については、後の章で詳しく説明します。

## 演習 - 最初のテキスト生成アプリ

openaiのセットアップと構成の方法を学んだので、最初のテキスト生成アプリを構築しましょう。以下の手順に従ってください。

1. 仮想環境を作成し、openaiをインストールします。

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Windowsを使用している場合は、 `venv\Scripts\activate` の代わりに次を入力してください。 `source venv/bin/activate`.

   > [!NOTE]
   > Azure OpenAIキーを確認するには、次の場所に移動し、 [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) を検索して、 `Open AI` を選択し、 `Open AI resource` を選択して、 `Keys and Endpoint` の値をコピーします。 `Key 1` を確認してください。

1. 新しい _app.py_ ファイルを作成し、以下のコードを記述します。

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
   > 通常のOpenAIを使用している場合 (Azureではない場合)は、 `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (次を含まない `base_url`) を使用し、デプロイ名の代わりに次のようなモデル名を渡します。 `gpt-5-mini` 。

   次のような出力が表示されるはずです。

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## 用途に応じたさまざまな種類のプロンプト

ここまで、プロンプトを使ってテキストを生成する方法を見てきました。変更を加えることでさまざまな種類のテキストを生成できるプログラムも、すでに実行できています。

プロンプトはさまざまなタスクに使用できます。例えば、以下のようなものです。

- <strong>特定の種類のテキストを生成する</strong>。例えば、詩やクイズの問題などを生成できます。
- <strong>情報を調べる</strong>。例えば「Web開発におけるCORSとは何ですか？」のように、プロンプトを使って情報を調べることができます。
- <strong>コードを生成する</strong>。プロンプトを使ってコードを生成できます。例えば、メールアドレスの検証に使う正規表現を作成したり、Webアプリのようなプログラム全体を生成したりできます。

## より実用的なユースケース：レシピジェネレーター

家にある食材で何かを作りたいと想像してください。そのためにはレシピが必要です。レシピを探すには検索エンジンを使う方法もありますが、LLMを使うこともできます。

例えば、次のようなプロンプトを書けます。

> 「鶏肉、ジャガイモ、ニンジンを使った料理のレシピを5つ教えてください。各レシピについて、使用する食材をすべて挙げてください」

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

これで何を作るか分かりました。ここで役立つ改善点としては、次のようなものがあります。

- 嫌いな食材やアレルギーのある食材を除外する。
- 家にすべての食材がそろっていない場合に備えて、買い物リストを作成する。

上記に対応するため、追加のプロンプトを入力してみましょう。

> 「ニンニクにアレルギーがあるので、ニンニクを使うレシピを除外し、別のものに置き換えてください。また、鶏肉、ジャガイモ、ニンジンはすでに家にあることを考慮して、レシピの買い物リストを作成してください」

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

ニンニクを含まない5つのレシピに加え、家にすでにある食材を考慮した買い物リストも得られました。

## 演習 - レシピジェネレーターの構築

シナリオを試したので、実演した内容に合わせてコードを書いてみましょう。以下の手順に従ってください。

1. 既存の _app.py_ ファイルを出発点として使用します。
1. 次の変数を探し、 `prompt` そのコードを以下のように変更します。

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   ここでコードを実行すると、次のような出力が表示されるはずです。

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > 注：LLMは非決定的なため、プログラムを実行するたびに異なる結果が得られることがあります。

   では、どのように改善できるか見てみましょう。食材やレシピの数を調整・変更できるように、コードを柔軟にする必要があります。

1. コードを次のように変更しましょう。

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   コードを試しに実行すると、次のようになるでしょう。

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### フィルターと買い物リストを追加して改善する

レシピを生成できるアプリが完成しました。レシピの数と使用する食材の両方をユーザーが入力できるため、柔軟に利用できます。

さらに改善するために、以下を追加します。

- <strong>食材を除外する</strong>。嫌いな食材やアレルギーのある食材を除外できるようにします。そのために、既存のプロンプトを編集し、末尾に次のようなフィルター条件を追加します。

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  上記では、プロンプトの末尾に `{filter}` を追加し、ユーザーからフィルターの値を受け取っています。

  プログラム実行時の入力例は次のようになります。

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

  ご覧のとおり、牛乳を含むレシピはすべて除外されています。ただし、乳糖不耐症の場合は、チーズを含むレシピも除外したいかもしれないので、明確に指定する必要があります。

- <strong>買い物リストを作成する</strong>。家にすでにある食材を考慮して、買い物リストを作成します。

  この機能については、1つのプロンプトですべてを解決するか、2つのプロンプトに分ける方法があります。後者を試してみましょう。ここではプロンプトを追加しますが、機能させるには、最初のプロンプトの結果を後のプロンプトにコンテキストとして追加する必要があります。

  最初のプロンプトの結果を出力するコードの部分を探し、その下に次のコードを追加します。

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  以下の点に注目してください。

  1. 最初のプロンプトの結果を新しいプロンプトに追加して、新たなプロンプトを組み立てています。

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. 新しいリクエストを作成しますが、最初のプロンプトで要求したトークン数も考慮し、今回は `max_output_tokens` を1200に設定します。

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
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

ここまでで動作するコードができましたが、さらに改善するためにいくつか調整すべき点があります。たとえば、次のようなことができます。

- <strong>シークレットをコードから分離する</strong>。API キーなどがその例です。シークレットをコードに含めるべきではなく、安全な場所に保存する必要があります。シークレットをコードから分離するには、環境変数や、 `python-dotenv` ファイルから環境変数を読み込むためのライブラリを使えます。コードでは次のようになります。

  1. 次の内容を記述した `.env` ファイルを作成します。

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > なお、Microsoft Foundry の Azure OpenAI では、代わりに次の環境変数を設定する必要があります。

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

- <strong>トークン数について</strong>。生成するテキストに必要なトークン数を考慮する必要があります。トークンは有料なので、できる限り使用するトークン数を抑えるようにしましょう。たとえば、プロンプトの表現を工夫してトークン数を減らせるでしょうか。

  使用するトークン数を変更するには、 `max_output_tokens` パラメーターを使います。たとえば、100 トークンを使う場合は次のようにします。

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **temperature を試す**。これまで触れていませんでしたが、temperature はプログラムの動作にとって重要な要素です。temperature の値が高いほど、出力はランダムになります。逆に、値が低いほど、出力は予測しやすくなります。出力に多様性を持たせたいかどうかを検討しましょう。

  temperature を変更するには、 `temperature` パラメーターを使います。たとえば、temperature を 0.5 にする場合は次のようにします。

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > なお、値が 1.0 に近いほど、出力の多様性が高まります。

- **推論モデルでは使わない `temperature`**。これは 2026 年の重要な変化です。Microsoft Foundry で現在利用できる、非推奨ではないモデルは <strong>推論モデル</strong> (（GPT-5 ファミリーや o シリーズ）) で、 **次のパラメーターには対応していません： `temperature` や `top_p`** (、 `max_tokens`。代わりに `max_output_tokens`)もし `temperature` を `gpt-5-mini` に送ると、「parameter not supported」というエラーが返されます。したがって、上記の temperature の例を試すには、サンプリング制御にまだ対応しているモデルを指定してください。たとえば、Microsoft Foundry モデル カタログにあるオープンな **Llama** モデル、たとえば `Llama-3.3-70B-Instruct` の [Microsoft Foundry モデル カタログ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)から利用できる Foundry Models の / Azure AI Inference エンドポイント (を使って、 `githubmodels-*` サンプル)と同じ方法で呼び出せます。GPT-5 のような推論モデルでは、出力を別の方法で調整します。
  - <strong>プロンプトエンジニアリング</strong> — 明確な指示、例、構造化された出力 (についてはレッスン [04 - Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) が、かつてサンプリングの調整項目が担っていた役割を果たします。
  - <strong>推論制御</strong> — reasoning effort や/verbosity などのパラメーターで、推論の深さ、レイテンシ、コストのバランスを取ります。

  要するに、 `temperature`/`top_p` は多くのモデルで引き続き使用できます (（Llama、Mistral、Phi、GPT-4.x ファミリー。ただし GPT-4.x は非推奨になりつつあります）)が、推論モデルでは GPT-5 のように、プロンプトエンジニアリングと推論制御を使う方向に進んでいます。

## 課題

この課題では、自由に作るものを選べます。

アイデアをいくつか紹介します。

- レシピ生成アプリをさらに改善してみましょう。temperature の値やプロンプトをいろいろ試し、どんなことができるか見てみましょう。
- 「学習パートナー」を作りましょう。このアプリは、たとえば Python などのトピックに関する質問に答えられるようにします。「Python のあるトピックについて教えて」のようなプロンプトや、「あるトピックのコードを見せて」といったプロンプトを用意できます。
- 歴史ボットを作り、歴史上の人物を演じるようにボットに指示して、その人物の生涯や時代について質問し、歴史を生き生きと感じられるようにしましょう。

## 解答例

### 学習パートナー

以下は最初のプロンプト例です。使ってみて、自分の好みに合わせて調整してみましょう。

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### 歴史ボット

使えるプロンプトの例をいくつか紹介します。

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

課題に取り組む際は、temperature を変えて、0、0.5、1 に設定してみましょう。0 は最も多様性が低く、1 は最も高いことを覚えておいてください。アプリにはどの値が最適でしょうか？

## よくできました! 学習を続ける

このレッスンを終えたら、こちらをご覧ください。 [生成 AI 学習コレクション](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 生成 AI の知識をさらに深めましょう!

レッスン 7 に進み、次の内容を見てみましょう。 [チャットアプリケーションの構築](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->